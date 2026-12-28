import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch
from importlib.util import find_spec


def entry(key, preview=None) -> dict:
    return dict(id=key, title='Отчёт <X> & Y', kind='research_report',
                topics=['example'], files=[], preview=preview)


class ReaderTests(unittest.TestCase):
    def setUp(self):
        self.out = Path(self.enterContext(TemporaryDirectory())) / 'издание'
        self.assertIsNotNone(find_spec('catalog.violet_reader'))
        from catalog.violet_reader import build
        self.build = build

    def page(self, key='index'):
        return (self.out / (key + '.html')).read_text(encoding='utf8')

    def test_catalog(self):
        self.build(self.out, [entry('A0001')])
        html = self.page()
        for token in ('data-id="A0001"', 'href="A0001.html"',
                      '../previews/REGISTER.md', 'Отчёт &lt;X&gt; &amp; Y', 'type="search"'):
            self.assertIn(token, html)
        self.assertTrue((self.out / 'A0001.html').exists())
        self.assertIn('Иллюстрации не подготовлены', self.page('A0001'))
        self.assertIn('../artifacts/A0001/card.md', self.page('A0001'))
        self.assertNotIn('<figure>', self.page('A0001'))

    def test_reader_navigation_and_methods(self):
        item = entry('A0054', dict(title='Цикл', lead='Вопрос', check='16 моделей',
                     figures=[dict(title='Пары', alt='A', caption='B', source='§1')]))
        item['labels'] = ['Теория групп']
        self.build(self.out, [item])
        for token in ('Теория групп', 'id="topic"', 'id="labs-only"', 'data-lab="1"'):
            self.assertIn(token, self.page())
        body = self.page('A0054')
        for token in ('href="#materials"', 'id="materials"', '<summary>', '16 моделей'):
            self.assertIn(token, body)

    def test_nonlocal_input(self):
        for key, href in [('A0001', 'https://example.invalid'), ('A0002', 'javascript:x'),
                          ('../bad', '../a.md'), ('A0003', '//host/path')]:
            item = entry(key)
            item['files'] = [dict(label='Файл', href=href, download=False)]
            with self.assertRaises(ValueError):
                self.build(self.out, [item])


    def test_article_and_rebuild(self):
        fig = dict(title='Расстояния', alt='a "<" b', caption='Длины', source='Таблица 3')
        preview = dict(title='Два пути', lead='Маршруты', method='Измерения',
                       figures=[fig, fig], result='Равенство', limits='Границы',
                       reading='Глава 1', check='Сверка', open='</script>')
        item = entry('A0002', preview)
        item['files'] = [dict(label='Текст', href='../a%20b.md', download=False),
                         dict(label='Архив', href='../c.zip', download=True)]
        self.build(self.out, [item, entry('A0003'), entry('A0004', preview)])
        page = self.page('A0002')
        self.assertEqual(page.count('<figure>'), 2)
        self.assertEqual(page.count('<figcaption>'), 2)
        self.assertLess(page.index('<figure>'), page.index('Измерения'))
        for text in ('<main><article>', 'alt="a &quot;&lt;&quot; b"', 'A0004.html',
                     '../previews/A0002/figure-2.svg', 'href="../a%20b.md">',
                     'href="../c.zip" download', '&lt;/script&gt;', 'Таблица 3',
                     'Глава 1', 'Сверка', 'Границы', 'Равенство', '<dialog', '100%'):
            self.assertIn(text, page)
        self.assertNotRegex(page, r'https?:|fetch\(|maximum-scale')
        self.assertIn('href="A0002.html"', self.page())
        self.build(self.out, [])
        self.assertEqual(list(self.out.glob('*.html')), [self.out / 'index.html'])

    def test_experiment_belongs_to_its_source_and_preserves_static_figures(self):
        assets = self.out.parent / 'assets'
        (assets / 'labs').mkdir(parents=True)
        for name in ('reader.css', 'reader.js'):
            (assets / name).write_text('', encoding='utf8')
        (assets / 'labs/A0002.js').write_text('const probe = 1;', encoding='utf8')
        fig = dict(title='A', alt='B', caption='C', source='D')
        material = dict(title='Задача', lead='Ответ', figures=[fig, fig])
        with patch('catalog.violet_reader.ASSETS', assets):
            self.build(self.out, [entry(k, material) for k in ('A0002', 'A0003')])
        html = self.page('A0002')
        self.assertIn('id="lab"', html)
        self.assertLess(html.index('</figure>'), html.index('id="lab"'))
        self.assertLess(html.index('id="lab"'), html.rindex('<figure>'))
        self.assertIn('const probe = 1;', html)
        for name in ('index', 'A0003'):
            self.assertNotIn('const probe = 1;', self.page(name))
            self.assertNotIn('id="lab"', self.page(name))

