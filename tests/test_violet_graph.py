import unittest
from itertools import combinations
from math import dist
from xml.etree import ElementTree as ET


def draw(**fig):
    from catalog.violet_graph import render
    return ET.fromstring(render(fig))


def points(element):
    return [tuple(map(float, pair.split(','))) for pair in element.get('points').split()]


class GraphTest(unittest.TestCase):
    def test_cycle_geometry(self):
        for n in range(3, 11):
            for reverse in (False, True):
                labels = ['А<&'] + [str(i) for i in range(1, n)]
                svg = draw(kind='cycle', labels=labels, reverse=reverse, title='IGNORE')
                self.assertEqual(svg.get('width'), '800')
                h = int(svg.get('height'))
                self.assertEqual(svg.get('viewBox'), f'0 0 800 {h}')
                self.assertLessEqual(h, 320)
                nodes = svg.findall('.//{*}text')
                self.assertEqual([a.text for a in nodes], labels)
                centers = [(float(a.get('x')), float(a.get('y'))) for a in nodes]
                heads = svg.findall('.//{*}polygon')
                self.assertEqual(len(heads), n)
                for i, head in enumerate(heads):
                    tip, a, b = points(head)
                    j = (i + (-1 if reverse else 1)) % n
                    self.assertEqual(min(range(n), key=lambda k: dist(tip, centers[k])), j)
                    self.assertGreater(dist(tip, centers[j]), 26)
                    for p in (a, b):
                        self.assertGreater(dist(p, centers[j]), dist(tip, centers[j]))

    def test_permutation_crossings_and_clear_approach(self):
        for n in range(2, 17):
            labels = [str(i) for i in range(n)]
            for mapping in (list(range(n)), list(reversed(range(n))), list(range(1, n))+[0]):
                svg = draw(kind='permutation', labels=labels, targets=labels, mapping=mapping,
                           left='Вход', right='Выход', groups=['cyan']*n)
                text = svg.findall('.//{*}text')
                self.assertEqual([el.text for el in text], ['Вход', 'Выход']+labels*2)
                ys = [float(el.attrib['y']) for el in text[2:n+2]]
                self.assertTrue(24 <= int(svg.attrib['height'])-ys[-1] <= 48)
                arrows = svg.findall('.//{*}polygon')
                self.assertEqual(len(arrows), n)
                shafts = [points(p) for p in svg.findall('.//{*}polyline')[1::2]]
                for i, head in enumerate(arrows):
                    self.assertEqual(head.get('fill'), '#82DFEC')
                    tip, a, b = points(head)
                    start, before, after, end = shafts[i]
                    self.assertEqual(start[1], ys[i])
                    self.assertEqual(tip[1], ys[mapping[i]])
                    self.assertEqual(after[1], tip[1])
                    self.assertLess(after[0]+10, min(a[0], b[0]))
                    self.assertLess(max(a[0], b[0]), tip[0])
                    self.assertGreater(before[0], start[0])
                    self.assertGreater(after[0], before[0])
                for i, j in combinations(range(n), 2):
                    self.assertEqual(shafts[i][1][0], shafts[j][1][0])
                    self.assertEqual(shafts[i][2][0], shafts[j][2][0])
                    self.assertEqual(shafts[i][2][1] > shafts[j][2][1], mapping[i] > mapping[j])

    def test_reject_invalid_data(self):
        perm = dict(kind='permutation', labels=['a', 'b'], targets=['x', 'y'],
                    left='L', right='R', mapping=[1, 0])
        cycle = dict(kind='cycle', labels=['x', 'y', 'z'])
        for fig in [{}, perm | {'mapping': [True, 0]}, perm | {'mapping': [1, 1]},
                    perm | {'mapping': [0, 2]}, perm | {'targets': ['x']}, perm | {'left': ''},
                    perm | {'groups': ['cyan', 'bad']}, cycle | {'reverse': 1},
                    cycle | {'groups': []}, cycle | {'labels': ['a']*11},
                    cycle | {'labels': ['a', 'b']}, cycle | {'labels': ['x', ' ', 'y']},
                    cycle | {'labels': ['x', 'y', 'z\x00']}]:
            with self.subTest(fig=fig), self.assertRaises(ValueError):
                draw(**fig)
