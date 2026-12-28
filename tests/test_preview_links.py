import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

CLI = Path(__file__).resolve().parents[1] / 'tools/preview_links.py'


class PreviewLinks(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name) / 'репо'
        self.put('registry.json', '{"artifacts":[{"id":"A0001"},{"id":"A0002"}]}')
        self.put('previews/REGISTER.md')
        for key in ('A0001', 'A0002'):
            self.put(f'artifacts/{key}/card.md')
        self.preview('A0001', 1)
        self.index = ('<a href="../previews/REGISTER.md">Реестр</a>'
                      '<div data-id="A0001"><a href="A0001.html#%D1%8F">1</a></div>'
                      '<a data-id="A0002" href="../artifacts/A0002/card.md">2</a>')
        self.put('reader/index.html', self.index)

    def put(self, name, text='x'):
        path = self.root / 'catalog' / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding='utf8')
        return path

    def preview(self, key, count):
        self.put(f'previews/{key}/content.json', json.dumps({'id': key, 'figures': [{}]*count}))
        html = f'<main><article id="я"><a href="../artifacts/{key}/card.md">old</a>'
        for i in range(1, count + 1):
            name = f'previews/{key}/figure-{i}.svg'
            self.put(name, '<svg/>')
            html += f'<figure><img src="../{name}"><figcaption>X</figcaption></figure>'
        return self.put(f'reader/{key}.html', html + '</article></main>')

    def check(self, *errors, mode='--partial'):
        result = subprocess.run([sys.executable, '-X', 'utf8', CLI, '--root', self.root, mode],
                                capture_output=True, encoding='utf8', cwd=self.root)
        output = result.stdout + result.stderr
        self.assertNotIn('Traceback', output)
        self.assertEqual(result.returncode, int(bool(errors)), output)
        for error in errors:
            self.assertIn(error, output)
        return output

    def test_resources_and_fragments(self):
        self.put('../я +#.zip')
        self.put('reader/index.html', self.index + '<a href="../../%D1%8F%20+%23.zip?q=a&amp;b">ф</a>')
        self.check()
        self.put('reader/index.html', self.index + '<img srcset="a.png 1x, b.png 2x">'
                 '<a href="#нет">x</a><link href="style.css"><a href="A0001.html#wrong">x</a>')
        self.put('reader/stale.html', '<script src="bad.js"></script><style>p{background:url(bg.png)}</style>')
        self.check('a.png', 'b.png', '#нет', 'style.css', '#wrong', 'bad.js', 'bg.png')

    def test_unsafe(self):
        self.put('../../outside.txt')
        urls = ['../../%2e%2e/outside.txt', 'file:///x', '//server/share', 'D:/tmp',
                '%FF', '%00', '%zz', '/absolute', r'..\..\..\outside.txt']
        self.put('reader/index.html', self.index + ''.join(f'<a href="{u}">x</a>' for u in urls))
        self.check(*urls)

    def test_missing_files(self):
        for name in ['artifacts/A0001/card.md', 'artifacts/A0002/card.md',
                     'previews/A0001/figure-1.svg', 'previews/REGISTER.md']:
            (self.root / 'catalog' / name).unlink()
        self.check('A0001/card.md', 'A0002/card.md', 'figure-1.svg', 'REGISTER.md')

    def test_index_identity(self):
        self.put('reader/index.html', self.index.replace('data-id="A0002"', 'data-id="A0001"'))
        self.check('A0001', 'A0002')
        self.put('reader/index.html', self.index.replace('A0001.html#%D1%8F', '../artifacts/A0002/card.md'))
        self.check('A0001.html')

    def test_card_identity(self):
        path = self.preview('A0001', 1)
        path.write_text(path.read_text('utf8').replace('artifacts/A0001', 'artifacts/A0002'), 'utf8')
        self.put('reader/A0099.html', '<p>old</p>')
        self.check('A0001/card.md', 'A0099.html')

    def test_figure_count_and_order(self):
        path = self.preview('A0001', 2)
        path.write_text(path.read_text('utf8').replace('figure-2', 'figure-1'), 'utf8')
        self.check('figure-2.svg')
        self.put('previews/A0001/content.json', '{"id":"A0001","figures":[{}]}')
        self.check('figures')

    def test_content_identity(self):
        self.put('previews/A0001/content.json', '{"id":"A0002","figures":[{}]}')
        self.check('A0001', 'content.json')

    def test_missing_page_without_incoming_link(self):
        (self.root / 'catalog/reader/A0001.html').unlink()
        self.put('reader/index.html', '')
        self.check('A0001.html')

    def test_extra_image_and_svg(self):
        self.put('previews/A0001/figure-2.svg', '<svg/>')
        self.check('figure-2.svg')
        (self.root / 'catalog/previews/A0001/figure-2.svg').unlink()
        path = self.preview('A0001', 1)
        self.put('reader/A0001.html', path.read_text('utf8') + '<img src="../previews/A0001/figure-1.svg">')
        self.check('images')

    def test_refresh_and_duplicate_anchor(self):
        self.put('reader/index.html', self.index + '<meta http-equiv="refresh" content="0;url=x.html">'
                 '<p id="dup"></p><p id="dup"></p>')
        self.check('x.html', 'dup')

    def test_coverage(self):
        self.assertIn('1/2', self.check())
        self.check('A0002', mode='--final')
        self.preview('A0002', 2)
        self.put('reader/index.html', self.index.replace('../artifacts/A0002/card.md', 'A0002.html'))
        self.assertIn('2/2', self.check(mode='--final'))
