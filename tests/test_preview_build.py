"""Integration boundary between registry, editorial data and generated cards."""
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from catalog import build_catalog


class PreviewBuild(unittest.TestCase):
    def setUp(self):
        self.temp = TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.folder = self.root / 'previews' / 'A0001'
        self.folder.mkdir(parents=True)
        self.record = dict(id='A0001', title='Источник', kind='research_report', topics=[],
                           source_files=[dict(path='agent-researches/Текст #1.md')],
                           relations=[dict(id='A0002', type='accompanies'),
                                      dict(id='A0003', type='possibly_related')])
        self.records = [self.record] + [dict(id=i, kind='research_package', title=i,
                        source_files=[dict(path=i+'.zip')]) for i in ('A0002', 'A0003')]
        self.data: dict = dict(id='A0001', title='Модель', lead='Что меняется?', method='Явное действие.',
                         result='Итог.', limits='Условия.', check='Сверка.', reading='Раздел 1.', open='',
                         figures=[dict(kind='custom', title='Цикл', alt='Порядок', caption='Образ', source='§1')])
        self.img = self.folder / 'figure-1.svg'
        self.img.write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 220"><circle r="2"/></svg>')

    def prepare(self):
        (self.folder / 'content.json').write_text(json.dumps(self.data), encoding='utf-8')
        self.assertTrue(hasattr(build_catalog, 'preview_build'), 'No preview integration in the existing builder')
        return build_catalog.preview_build.prepare(self.root, self.records)

    def test_card_links_to_svg_and_only_established_companions(self):
        entries = self.prepare()
        self.assertEqual([e['id'] for e in entries], ['A0001', 'A0002', 'A0003'])
        self.assertIsNone(entries[1]['preview'])
        block = build_catalog.preview_build.markdown(entries[0])
        for expected in ('Модель', 'figure-1.svg', 'A0002.zip', '%231.md', 'A0001.html', '§1'):
            self.assertIn(expected, block)
        self.assertNotIn('A0003.zip', block)

    def test_numeric_discrepancies_are_linked_from_their_own_cards(self):
        for key in ('A0170', 'A0189', 'A0171'):
            record = dict(self.record, id=key, relations=[])
            links = build_catalog.preview_build.sources(record, {key: record})
            self.assertEqual(any(f['href'] == '../previews/evidence/README.md' for f in links),
                             key != 'A0171')

    def test_rejects_unbound_content(self):
        self.data['id'] = 'A0002'
        with self.assertRaises(ValueError):
            self.prepare()

    def test_requires_evidence(self):
        self.data['figures'][0]['source'] = ''
        with self.assertRaises(ValueError):
            self.prepare()

    def test_failed_preflight_preserves_custom_svg(self):
        custom = self.data['figures'][0]
        generated = dict(custom, kind='matrix')
        original = self.img.read_bytes()
        second = self.folder / 'figure-2.svg'
        for case in ('missing', 'invalid', 'stale'):
            with self.subTest(case=case):
                self.img.write_bytes(original)
                self.data['figures'] = [generated, custom]
                if case == 'invalid':
                    second.write_text('<svg/>')
                elif case == 'stale':
                    self.data['figures'] = [generated]
                    second.write_bytes(original)
                with patch.object(build_catalog.preview_build, 'module') as module:
                    module.return_value.render.return_value = (
                        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1 1"><rect/></svg>')
                    with self.assertRaises(ValueError):
                        self.prepare()
                self.assertEqual(self.img.read_bytes(), original)

    def test_rejects_active_svg(self):
        self.img.write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 220"><script/></svg>')
        with self.assertRaises(ValueError):
            self.prepare()
