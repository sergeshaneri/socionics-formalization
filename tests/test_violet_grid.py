import unittest
from xml.etree import ElementTree as ET

from catalog import violet_grid


class GridTests(unittest.TestCase):
    def setUp(self):
        self.fig = dict(kind="matrix", rows=["А&Б"], cols=["<В>"], cells=[["≤&"]],
                        palette={"≤&": "cyan"}, title="Матрица", caption="≤& — связь")

    def test_labels_and_values_without_caption(self):
        svg = ET.fromstring(violet_grid.render(self.fig))
        self.assertEqual(svg.attrib["width"], "800")
        self.assertEqual(svg.attrib["viewBox"], f'0 0 800 {svg.attrib["height"]}')
        self.assertEqual(list(svg.itertext()), ["<В>", "А&Б", "≤&"])

    def test_dense_layout(self):
        labels = [f"Широкая {i}" for i in range(16)]
        values = [[f"{i:02}{j:02}" for j in range(16)] for i in range(16)]
        palette = {v: "white" for row in values for v in row}
        svg = ET.fromstring(violet_grid.render(dict(self.fig, rows=labels, cols=labels,
                                                   cells=values, palette=palette)))
        self.assertGreaterEqual(int(svg.attrib["font-size"]), 18)
        boxes = svg.findall("{*}rect")[1:]
        self.assertEqual(len(boxes), 256)
        for box in boxes:
            self.assertGreaterEqual(int(box.attrib["width"]), 48)
            self.assertLess(int(box.attrib["x"]) + int(box.attrib["width"]), 800)
            self.assertLess(int(box.attrib["y"]) + int(box.attrib["height"]), int(svg.attrib["height"]))
        self.assertCountEqual([v for v in svg.itertext() if v and v.isdigit()], list(palette))

    def test_palette_contrast(self):
        def luminance(color):
            rgb = [int(color[i:i+2], 16) / 255 for i in (1, 3, 5)]
            linear = [v / 12.92 if v <= .04045 else ((v + .055) / 1.055)**2.4 for v in rgb]
            return sum(c*w for c, w in zip(linear, (.2126, .7152, .0722)))

        palette = dict(zip("1234567", "violet cyan muted white rose gold green".split()))
        fig = dict(self.fig, cols=list("ABCDEFG"), palette=palette, cells=[list(palette)])
        svg = ET.fromstring(violet_grid.render(fig))
        texts = [e for e in svg.findall("{*}text") if e.text in palette]
        self.assertEqual(len({e.attrib["fill"] for e in texts}), 7)
        for box, text in zip(svg.findall("{*}rect")[1:], texts, strict=True):
            ratio = (luminance(text.attrib["fill"]) + .05) / (luminance(box.attrib["fill"]) + .05)
            self.assertGreaterEqual(ratio, 7)

    def test_invalid_data(self):
        for change in [dict(kind="table"), dict(rows=[]), dict(cols=["x"] * 17),
                       dict(rows=[" "]), dict(cols=["a\x00"]), dict(rows="A"),
                       dict(cells=[]), dict(cells=[[1]]), dict(cells=[["x", "y"]]),
                       dict(cells=[["12345"]], palette={"12345": "green"}),
                       dict(cells=[[""]], palette={"": "gold"}), dict(palette={}),
                       dict(palette={"≤&": []}), dict(palette={"≤&": "red"})]:
            with self.subTest(change=change), self.assertRaises(ValueError):
                violet_grid.render(self.fig | change)
