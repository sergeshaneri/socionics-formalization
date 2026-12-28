"""Offline Chromium SVG audit. Exit 0: clean, 1: findings, 2: incomplete run."""
import argparse
import hashlib
import json
import math
from pathlib import Path
import re
import xml.etree.ElementTree as ET

from playwright.sync_api import Error, sync_playwright


MEASURE = r'''async minimum => {
  const svg = document.documentElement;
  svg.pauseAnimations();
  await document.fonts.ready;
  const labels = [], overlaps = [], out_of_bounds = [], small_fonts = [];
  const eps = 0.01;
  // Separate direct text runs only in mixed content; never count a parent
  // bounding box as a label in addition to its children.
  for (const el of svg.querySelectorAll('text,tspan')) {
    if (!el.querySelector('tspan')) continue;
    for (const node of [...el.childNodes]) {
      if (node.nodeType !== Node.TEXT_NODE || !node.data.trim()) continue;
      const span = document.createElementNS(svg.namespaceURI, 'tspan');
      node.replaceWith(span);
      span.append(node);
    }
  }
  // Separating axes of both transformed rectangles, not their screen AABBs.
  function intersects(a, b) {
    for (const q of [a,b]) for (const i of [1,3]) {
      const dx = q[i][0]-q[0][0], dy = q[i][1]-q[0][1];
      const project = ([x,y]) => (x*dy-y*dx)/Math.hypot(dx,dy);
      const u = a.map(project), v = b.map(project);
      if (Math.min(Math.max(...u),Math.max(...v)) -
          Math.max(Math.min(...u),Math.min(...v)) <= eps) return false;
    }
    return true;
  }
  for (const el of svg.querySelectorAll('text,tspan')) {
    if (el.querySelector('tspan') || !el.textContent.trim() ||
        el.closest('defs,symbol,clipPath,mask,pattern,marker')) continue;
    const style = getComputedStyle(el);
    if (style.visibility !== 'visible') continue;
    let hidden = false;
    for (let p = el; p; p = p.parentElement) {
      const s = getComputedStyle(p);
      if (s.display === 'none' || +s.opacity === 0) hidden = true;
    }
    if (hidden) continue;
    const m = el.getScreenCTM();
    const {x,y,width:w,height:h} = el.getBBox();
    if (!m || !w || !h || m.a*m.d === m.b*m.c) continue;
    const quad = [[x,y],[x+w,y],[x+w,y+h],[x,y+h]].map(([u,v]) => {
      const p = new DOMPoint(u,v).matrixTransform(m);
      return [p.x,p.y];
    });
    const font_px = parseFloat(style.fontSize)*Math.hypot(m.c,m.d);
    const id = labels.length;
    if (font_px < minimum - eps) small_fonts.push(id);
    if (quad.some(([u,v]) => u < -eps || v < -eps ||
        u > innerWidth+eps || v > innerHeight+eps)) out_of_bounds.push(id);
    for (const other of labels) {
      if (intersects(other.quad,quad)) overlaps.push([other.id,id]);
    }
    labels.push({id, text:el.textContent.trim(), font_px, quad});
  }
  return {labels, overlaps, out_of_bounds, small_fonts};
}'''


def audit(context, source, root, out, minimum):
    relative = source.relative_to(root)
    target = out / relative
    target.parent.mkdir(parents=True, exist_ok=True)
    png = target.with_suffix('.png')
    blocked = []
    report: dict = dict(source=relative.as_posix(), min_font_px=minimum, blocked_requests=blocked)
    page = None
    try:
        data = source.read_bytes()
        report['sha256'] = hashlib.sha256(data).hexdigest()
        svg = ET.fromstring(data)
        if svg.tag != '{http://www.w3.org/2000/svg}svg':
            raise ValueError('Expected an SVG root')
        size = {key: math.ceil(float(svg.attrib[key].removesuffix('px')))
                for key in ('width', 'height')}
        if min(size.values()) <= 0:
            raise ValueError('Expected positive SVG dimensions')
        report['viewport'] = size
        page = context.new_page()
        page.set_viewport_size(size)
        url = 'https://preview.invalid/figure.svg'

        def intercept(route):
            request = route.request
            if request.url == url and request.is_navigation_request() and request.frame == page.main_frame:
                route.fulfill(body=data, content_type='image/svg+xml', headers={
                    'Content-Security-Policy': "script-src 'none'; object-src 'none'; frame-src 'none'; base-uri 'none'"})
            else:
                blocked.append(request.url)
                route.abort()

        page.route('**/*', intercept)
        page.goto(url, wait_until='load')
        page.evaluate('document.fonts.ready.then(() => true)')
        page.screenshot(path=png, animations='disabled')
        report['screenshot'] = png.relative_to(out).as_posix()
        report.update(page.evaluate(MEASURE, minimum))
        report['ok'] = not any(report[k] for k in (
            'overlaps', 'out_of_bounds', 'small_fonts', 'blocked_requests'))
    except (Error, ET.ParseError, KeyError, ValueError, OverflowError, OSError) as exc:
        report.update(ok=False, error=str(exc))
    finally:
        if page:
            page.close()
    target.with_suffix('.json').write_text(
        json.dumps(report, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, required=True, help='previews directory')
    parser.add_argument('--out', type=Path, required=True)
    parser.add_argument('--browser', choices=['chrome', 'edge', 'msedge', 'chromium'], default='chrome')
    parser.add_argument('--min-font', type=float, default=17, help='CSS px: 17 brief, 18 strict contract')
    args = parser.parse_args()
    if not math.isfinite(args.min_font) or args.min_font <= 0:
        parser.error('Expected a positive finite font threshold')
    files = sorted(p for p in args.root.glob('*/figure-*.svg')
                   if re.fullmatch(r'figure-[1-9][0-9]*\.svg', p.name) and p.is_file())
    if not files:
        parser.error('No id/figure-N.svg files found')
    issues = errors = 0
    channel = {'edge': 'msedge', 'chromium': None}.get(args.browser, args.browser)
    try:
        with sync_playwright() as pw:
            browser = pw.chromium.launch(channel=channel)
            context = browser.new_context(offline=True, service_workers='block', java_script_enabled=False)
            for source in files:
                result = audit(context, source, args.root, args.out, args.min_font)
                if not result['ok']:
                    print(result['source'], result.get('error', 'see JSON'))
                    if 'error' in result:
                        errors += 1
                    else:
                        issues += 1
            context.close()
            browser.close()
    except (Error, OSError) as exc:
        parser.error(str(exc))
    print(f'SVG: {len(files)}, findings: {issues}, errors: {errors}')
    return 2 if errors else int(bool(issues))


if __name__ == '__main__':
    raise SystemExit(main())
