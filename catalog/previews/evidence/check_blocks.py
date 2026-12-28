#!/usr/bin/env python3
"""Read-only numerical audit; optional argument: directory of R27 results."""
import argparse
import hashlib
import json
import re
from itertools import combinations
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
DOCS = ROOT / 'agent-researches/vospolnenie_issledovaniy_2026-12-13'
CASES = {
    'A0170': ('4-svezhak.md', 4, 140, 704, 132,
              '37fe6fd18c7c79f096b3234cda0c111ffcc19cfdd6731bf1c162064a338e6019'),
    'A0189': ('oktohotomii.md', 2, 103, 1016, 90,
              '5ab9ffda5bb417b42eab4e41128ae918ae5400041c7a66751131e0181b975ebf'),
}


def require(ok, where):
    if not ok:
        raise ValueError(where)


def models():
    result = {}
    table = ROOT / 'sources/primary/markdown таблицы.md'
    for line in table.read_text('utf8').splitlines()[5:24]:
        cells = re.findall('[А-Я]{2,3}', line)
        if cells:
            name, *aspects = cells
            require(name not in result and len(aspects) == len(set(aspects)) == 8, line)
            result[name] = dict(zip(aspects, '12345678'))
    require(len(result) == 16 and all(m.keys() == result['ИЛЭ'].keys() for m in result.values()), 'models')
    return result


def accepts(image, target, op):
    if op == '=':
        return set(image) <= set(target)
    def pairs(seq):
        return [frozenset(seq[i:i+2]) for i in range(0, 8, 2)]
    a, b = pairs(image), pairs(target)
    if op == '~':
        return set(a) == set(b)
    return any(a == b[k:] + b[:k] for k in range(4))


def parse(path, size, maps):
    blocks = {}
    current: dict = {}
    section = 0
    for n, line in enumerate(path.read_text('utf8').splitlines(), 1):
        if re.match(r'\d+\. #|27\. \*\*|## ир ', line):
            section, current = n, {}
        if re.match('^[ #]*—', line.replace('*', '')):
            names = re.findall('|'.join(maps), line)
            require(section and len(names) == len(set(names)) == size, n)
            current = blocks[str(n)] = dict(section=section, wanted=names, rows={})
        if '→' not in line or not line.strip().startswith(r'\['):
            continue
        left, right = line.split('→')
        aspects = re.findall('[ЧБ][ИЛЭС]', left)
        positions = re.findall('[1-8]', re.sub('мерность [1-8]', '', right))
        if not positions:
            continue
        op = '>' if '>' in left else '~' if '~' in left else '='
        if op != '=':
            for side, token in ((left, '[ЧБ][ИЛЭС]'), (right, '[1-8]')):
                require([len(re.findall(token, s)) for s in side.split(op)] == [2]*4, n)
        require(current and aspects and len(set(aspects)) == len(aspects)
                and len(set(positions)) == len(positions), n)
        images = {t: ''.join(m[a] for a in aspects) for t, m in maps.items()}
        hits = [t for t, image in images.items() if accepts(image, positions, op)]
        current['rows'][str(n)] = [aspects, positions, op, hits,
                                   {t: images[t] for t in current['wanted']}]
    return blocks


def classify(block, maps):
    truth = {int(n): set(row[3]) for n, row in block['rows'].items()}
    require(truth, block['wanted'])
    wanted = set(block['wanted'])
    hits = set.intersection(*truth.values())
    block['hits'] = [t for t in maps if t in hits]
    block['bad'] = [n for n, s in truth.items() if not wanted <= s]
    if hits == wanted:
        return True
    block['disjoint'] = next(([i, j] for i, j in combinations(truth, 2)
                              if truth[i].isdisjoint(truth[j])), None)
    if not hits:
        block['empty_core'] = next(list(c) for k in range(1, len(truth)+1)
                                   for c in combinations(truth, k)
                                   if not set.intersection(*(truth[i] for i in c)))
    return False


def compare(a, b, key):
    require(type(a) is type(b), key)
    if isinstance(a, dict):
        require(a.keys() == b.keys(), (key, a.keys() ^ b.keys()))
        for k in a:
            compare(a[k], b[k], key + '/' + k)
    else:
        require(a == b, (key, a, b))


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('r27', nargs='?', type=Path)
    args = cli.parse_args()
    maps = models()
    for code, (name, size, count, rows, exact, digest) in CASES.items():
        path = DOCS / name
        require(hashlib.sha256(path.read_text('utf8').encode()).hexdigest() == digest, name)
        blocks = parse(path, size, maps)
        total = sum(len(x['rows']) for x in blocks.values())
        good = 0
        for n, block in blocks.items():
            if classify(block, maps):
                good += 1
            else:
                print(code, n, *block['wanted'], '=>', ' '.join(block['hits']) or '∅',
                      'bad', block['bad'], 'core', block.get('empty_core', '-'))
        print(code, f'{good}/{len(blocks)} exact; {total} rows x {len(maps)} models')
        require((len(blocks), total, good) == (count, rows, exact), code)
        expected = {'A0170': '94398c667ce8377bda7b005f6ca61a7d63d60914ba3fe7d4a29a456f2382a995',
                    'A0189': 'f2ad686e01fb3751d4ed35cbf402cba6752e57647ba5b415ffa7cb4c843102ac'}
        payload = json.dumps(blocks, ensure_ascii=False, sort_keys=True).encode()
        require(hashlib.sha256(payload).hexdigest() == expected[code], code + ': R27 blocks')
        if args.r27:
            saved = json.loads((args.r27 / (code + '.json')).read_bytes())
            compare(maps, saved['models'], code + '/models')
            compare(blocks, saved['blocks'], code + '/blocks')
            print(code, 'R27 OK')


if __name__ == '__main__':
    main()
