/* Markdown document renderer. Original source files are never modified. */
(function (global) {
  'use strict';

  const allowedRoots = /^(?:agent-researches|catalog|audits|formalization|sources|provenance)\//u;
  function validPath(path) {
    return typeof path === 'string' && path.length > 0 && path.length < 2048 &&
      !/[\\\x00-\x1f\x7f]/u.test(path) &&
      !path.split('/').some(part => part === '' || part === '.' || part === '..' || part.startsWith('.')) &&
      /\.md$/iu.test(path) && (allowedRoots.test(path) || /^[^/]+\.md$/iu.test(path));
  }

  function encodePath(path) { return path.split('/').map(encodeURIComponent).join('/'); }
  function sourceURL(path, root) {
    if (!validPath(path)) throw new Error('Invalid Markdown path');
    const url = new URL(encodePath(path), root);
    if (url.origin !== root.origin || !url.pathname.startsWith(root.pathname))
      throw new Error('Source outside repository');
    return url;
  }

  function viewerURL(file, viewer, lang, back, hash = '') {
    const url = new URL(viewer);
    url.search = '';
    url.hash = '';
    url.searchParams.set('file', file);
    url.searchParams.set('lang', lang === 'en' ? 'en' : 'ru');
    if (/^A\d+$/u.test(back || '')) url.searchParams.set('back', back);
    if (hash) url.hash = hash;
    return url.href;
  }

  // Interpret links in the ORIGINAL report's directory, not relative to the viewer.
  function resolveLink(value, source, root, files, viewer, lang, back) {
    if (!value) return null;
    if (value.startsWith('#')) return { href: value, local: true, image: false };
    let url;
    try { url = new URL(value, source); }
    catch (_) { return null; }
    if (!['http:', 'https:'].includes(url.protocol)) return null;
    const inRepo = url.origin === root.origin && url.pathname.startsWith(root.pathname);
    if (!inRepo) return { href: url.href, local: false, image: false };
    let rel;
    try { rel = decodeURIComponent(url.pathname.slice(root.pathname.length)); }
    catch (_) { return null; }
    if (/[\\\x00-\x1f\x7f]/u.test(rel) || rel.split('/').some(p => p === '.' || p === '..')) return null;
    if (files.has(rel) && validPath(rel))
      return { href: viewerURL(rel, viewer, lang, back, url.hash), local: true, image: false };
    return { href: url.href, local: true, image: /\.(?:png|jpe?g|gif|svg|webp|avif)$/iu.test(rel) };
  }

  function slug(text) {
    return text.normalize('NFC').toLocaleLowerCase()
      .trim().replace(/[^\p{L}\p{N}\p{M}_\-\s]/gu, '').replace(/\s+/gu, '-') || 'section';
  }

  function renderMarkdown(input, mdFactory, texmathPlugin, katexEngine) {
    const md = mdFactory({ html: false, linkify: true, typographer: false, breaks: false });
    md.validateLink = url => !/^(?:javascript|vbscript|file|data|blob|codex):/iu.test(url.trim()) &&
      !/[\x00-\x1f\x7f]/u.test(url);
    const mathOptions = { trust: false, throwOnError: false, strict: 'ignore', maxExpand: 1000, maxSize: 100 };
    md.use(texmathPlugin, { engine: katexEngine, delimiters: ['dollars', 'brackets', 'beg_end'], katexOptions: mathOptions });
    const fence = md.renderer.rules.fence;
    md.renderer.rules.fence = (tokens, idx, options, env, self) => {
      if (tokens[idx].info.trim().toLowerCase() !== 'math') return fence(tokens, idx, options, env, self);
      return '<div class="math-fence">' + katexEngine.renderToString(tokens[idx].content, { ...mathOptions, displayMode: true }) + '</div>\n';
    };
    const tokens = md.parse(input.replace(/^\uFEFF/u, ''), {});
    const used = new Set();
    for (let i = 0; i < tokens.length; i++) {
      const t = tokens[i];
      if (t.map && t.nesting === 1) {
        t.attrSet('data-md-start', String(t.map[0] + 1));
        t.attrSet('data-md-end', String(t.map[1]));
      }
      if (t.type === 'heading_open' && tokens[i+1]) {
        const inline = tokens[i+1];
        const plain = (inline.children || []).map(c => c.content || '').join('');
        const base = slug(plain || inline.content || 'section');
        let id = base, suffix = 1;
        while (used.has(id)) id = base + '-' + suffix++;
        used.add(id);
        t.attrSet('id', id);
      }
    }
    return md.renderer.render(tokens, md.options, {});
  }

  function updateLinks(article, source, root, files, viewer, lang, back, ui) {
    for (const a of article.querySelectorAll('a[href]')) {
      const link = resolveLink(a.getAttribute('href'), source, root, files, viewer, lang, back);
      if (!link) { a.removeAttribute('href'); continue; }
      a.href = link.href;
      if (!link.local) { a.target = '_blank'; a.rel = 'noopener noreferrer'; }
      if (link.local && /\.(?:zip|csv|json|py|7z)$/iu.test(new URL(a.href, viewer).pathname)) a.download = '';
    }
    for (const img of article.querySelectorAll('img[src]')) {
      const link = resolveLink(img.getAttribute('src'), source, root, files, viewer, lang, back);
      if (!link || !link.image) {
        const note = document.createElement('span');
        note.textContent = img.alt || ui.image;
        if (link && !link.local) {
          const a = document.createElement('a');
          a.href = link.href; a.target = '_blank'; a.rel = 'noopener noreferrer';
          a.textContent = ui.openImage; note.append(' · ', a);
        }
        img.replaceWith(note);
      } else { img.src = link.href; img.loading = 'lazy'; }
    }
    for (const table of article.querySelectorAll('table')) {
      const div = document.createElement('div'); div.className = 'table-scroll'; div.tabIndex = 0;
      table.replaceWith(div); div.append(table);
    }
  }

  function scrollToHash() {
    let fragment;
    try { fragment = decodeURIComponent(location.hash.slice(1)); }
    catch (_) { return; }
    if (!fragment) return;
    let target = document.getElementById(fragment) || document.getElementById(slug(fragment));
    const line = /^L(\d+)(?:-L\d+)?$/u.exec(fragment);
    if (!target && line) {
      const n = Number(line[1]);
      const blocks = [...document.querySelectorAll('[data-md-start]')].filter(el => Number(el.dataset.mdStart) <= n);
      target = blocks.sort((a,b) => Number(b.dataset.mdStart) - Number(a.dataset.mdStart))[0];
    }
    if (target) {
      document.querySelectorAll('.line-target').forEach(el => el.classList.remove('line-target'));
      if (line) target.classList.add('line-target');
      target.scrollIntoView({ block: 'start' });
    }
  }

  const dictionary = {
    ru: {
      back: '← Каталог исследований', raw: 'Исходный MD', download: 'Скачать MD', toggle: 'EN',
      loading: 'Загрузка документа…', invalid: 'Документ не входит в опубликованный каталог.',
      failed: 'Не удалось загрузить документ. Попробуйте открыть исходный MD.',
      original: '', contents: 'Оглавление', image: 'Изображение', openImage: 'Открыть',
      fileProtocol: 'Локальный браузер блокирует загрузку Markdown из file://. Откройте опубликованный каталог или запустите локальный HTTP-сервер.',
      title:'Чтение исследования'
    },
    en: {
      back: '← Research catalog', raw: 'Original MD', download: 'Download MD', toggle: 'RU',
      loading: 'Loading document…', invalid: 'This document is not in the published catalog.',
      failed: 'The document could not be loaded. Try opening the original Markdown file.',
      original: 'Original document. The language and content of the source have not been changed.',
      contents:'Contents', image:'Image', openImage:'Open image',
      fileProtocol:'Local browsers block Markdown loading from file://. Open the published catalog or launch a local HTTP server.',
      title:'Read research'
    }
  };

  async function start() {
    const params = new URLSearchParams(location.search);
    const lang = params.get('lang') === 'en' ? 'en' : 'ru';
    const ui = dictionary[lang];
    const file = params.get('file');
    const suppliedBack = params.get('back');
    const back = /^A\d+$/u.test(suppliedBack || '') ? suppliedBack : '';
    document.documentElement.lang = lang;
    document.title = ui.title + ' · Obsidian Violet';
    const get = id => document.getElementById(id);
    const status = get('status');
    get('back').textContent = ui.back;
    get('back').href = (lang === 'en' ? 'reader-en/' : 'reader/') + (back ? back + '.html' : 'index.html');
    get('original').textContent = ui.raw;
    get('download').textContent = ui.download;
    get('toc').querySelector('summary').textContent = ui.contents;
    get('toc-links').setAttribute('aria-label', ui.contents);
    get('language').textContent = ui.toggle;
    const toggle = new URL(location.href);
    toggle.searchParams.set('lang', lang === 'en' ? 'ru' : 'en');
    get('language').href = toggle.href;
    status.textContent = ui.loading;
    function fail(message) {
      status.hidden = false;
      status.className = 'error';
      status.textContent = message;
    }
    const root = new URL('../', location.href);
    if (!validPath(file)) { fail(ui.invalid); return; }
    const source = sourceURL(file, root);
    if (location.protocol === 'file:') {
      get('original').href = source.href; get('original').hidden = false;
      get('download').href = source.href; get('download').hidden = false;
      fail(ui.fileProtocol); return;
    }
    try {
      const response = await fetch(new URL('markdown-manifest.json', location.href), {
        credentials: 'omit', mode: 'same-origin', redirect: 'error', cache: 'no-cache'
      });
      if (!response.ok) throw new Error('manifest ' + response.status);
      const manifest = await response.json();
      const files = new Set(manifest.files.filter(validPath));
      if (!files.has(file)) { fail(ui.invalid); return; }
      get('original').href = source.href; get('original').hidden = false;
      get('download').href = source.href; get('download').download = file.split('/').pop();
      get('download').hidden = false;
      get('file-label').textContent = file; get('file-label').hidden = false;
      if (ui.original) { get('original-notice').textContent = ui.original; get('original-notice').hidden = false; }
      const response2 = await fetch(source, { credentials:'omit', mode:'same-origin', redirect:'error' });
      if (!response2.ok) throw new Error('source ' + response2.status);
      const markdown = await response2.text();
      const article = get('document');
      article.innerHTML = renderMarkdown(markdown, global.markdownit, global.texmath, global.katex);
      updateLinks(article, source, root, files, new URL(location.href), lang, back, ui);
      const h1 = article.querySelector('h1');
      if (h1) document.title = h1.textContent + ' · Obsidian Violet';
      const headings = article.querySelectorAll('h2[id],h3[id]');
      if (headings.length > 1) {
        for (const heading of headings) {
          const a = document.createElement('a');
          a.href = '#' + encodeURIComponent(heading.id);
          const clone = heading.cloneNode(true);
          clone.querySelectorAll('.katex-html').forEach(el => el.remove());
          a.textContent = clone.textContent;
          a.dataset.level = heading.tagName.slice(1);
          get('toc-links').append(a);
        }
        get('toc').hidden = false;
      }
      status.hidden = true;
      requestAnimationFrame(scrollToHash);
      window.addEventListener('hashchange', scrollToHash);
    } catch (error) {
      console.error(error);
      fail(ui.failed);
    }
  }

  const exports = { validPath, encodePath, sourceURL, viewerURL, resolveLink, slug, renderMarkdown };
  if (typeof module === 'object' && module.exports) module.exports = exports;
  else if (typeof document !== 'undefined') {
    if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start);
    else start();
  }
})(typeof globalThis === 'undefined' ? this : globalThis);
