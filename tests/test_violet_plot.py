import math
import unittest
from xml.etree import ElementTree as ET


def plot(**kwargs):
    from catalog.violet_plot import render
    fig = dict(kind="bars", labels=["А", "Б"], values=[1, 2], unit="")
    return ET.fromstring(render(fig | kwargs))


class PlotTests(unittest.TestCase):
    def test_common_scale_from_zero(self):
        root = plot(values=[0, 0.000001], other=[25, 100], names=["До", "После"])
        bars = root.findall(".//{*}rect[@class='bar']")
        self.assertEqual(len(bars), 4)
        self.assertEqual(len({r.get("x") for r in bars}), 1)
        widths = [float(r.attrib["width"]) for r in bars]
        self.assertGreater(widths[-1], 300)
        for w, ratio in zip(widths, [0, .25, 1e-8, 1]):
            self.assertTrue(math.isclose(w / widths[-1], ratio))
        self.assertNotEqual(bars[0].get("fill"), bars[1].get("fill"))

    def test_exact_numbers_and_zeros(self):
        nums = [9007199254740993, 0.12345678901234566, 1e-12, 2.0, -0.0]
        root = plot(labels=list("АБВГД"), values=nums, unit="мс")
        texts = [e.text for e in root.findall(".//{*}text")]
        for token in ["9007199254740993", "0.12345678901234566", "1e-12", "2", "0", "мс"]:
            self.assertIn(token, texts)
        zero = plot(values=[0, 0])
        self.assertEqual([float(b.attrib["width"]) for b in
                          zero.findall(".//{*}rect[@class='bar']")], [0, 0])

    def test_wrap_and_escape(self):
        long = "Щ" * 103
        root = plot(labels=["А & <Б>\nВ", long], unit=long, names=[long, "Юг"],
                    other=[3, 4], title="Заголовок", caption="Подпись")
        lines = root.findall(".//{*}text")
        text = [e.text or "" for e in lines]
        self.assertIn("А & <Б>", text)
        self.assertIn("В", text)
        self.assertIn("Юг", text)
        self.assertNotIn("Заголовок", text)
        self.assertNotIn("Подпись", text)
        self.assertEqual("".join(text).count("Щ"), 309)
        self.assertLessEqual(max(map(len, text)), 36)
        height = int(root.attrib["height"])
        self.assertEqual(root.get("viewBox"), f"0 0 800 {height}")
        self.assertGreater(height, int(plot(other=[3, 4], names=["А", "Б"]).attrib["height"]))
        ys = [int(e.attrib["y"]) for e in lines]
        self.assertTrue(all(18 <= y < height - 5 for y in ys))
        self.assertTrue(all(b - a >= 23 for a, b in zip(ys, ys[1:])))

    def test_invalid_data(self):
        for changes in [dict(kind="pie"), dict(labels="АБ"), dict(labels=["", "Б"]),
                        dict(unit=None), dict(unit="\0"), dict(other=[1, 2]),
                        dict(other=None), dict(other=[1, 2], names=["А"]),
                        dict(labels=["А"] * 17, values=list(range(17))),
                        dict(labels=["А"], values=[1]), dict(values=[1]),
                        *(dict(values=[1, x]) for x in (True, -1, math.inf, math.nan, "2"))]:
            with self.subTest(changes=changes), self.assertRaises(ValueError):
                plot(**changes)
