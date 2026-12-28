import unittest
from xml.etree import ElementTree as ET

from catalog.violet_table import render


BASE = dict(kind="table", headers=["Вход", "Образ"], rows=[["α₁", "β²"]])


def svg(**kwargs):
    return ET.fromstring(render(BASE | kwargs))


class TableTests(unittest.TestCase):
    def test_leading_operator(self):
        for headers, rows in [(["A", "B"], [["= 1", "x"]]), (["= 1", "B"], [["a", "x"]])]:
            with self.subTest(headers=headers):
                root = svg(headers=headers, rows=rows)
                self.assertEqual([e.text for e in root.findall(".//{*}text")], headers + rows[0])

    def test_svg(self):
        root = svg(title="Не выводить", caption="Подпись", rows=[["∂₅ᵀ", "a < b & c > d"]])
        self.assertEqual(root.tag, "{http://www.w3.org/2000/svg}svg")
        self.assertEqual(root.get("width"), "800")
        self.assertEqual(root.get("viewBox"), "0 0 800 " + root.attrib["height"])
        self.assertEqual(root.get("font-family"), "Segoe UI, sans-serif")
        self.assertGreaterEqual(int(root.attrib["font-size"]), 18)
        self.assertEqual([e.text for e in root.findall(".//{*}text")],
                         ["Вход", "Образ", "∂₅ᵀ", "a < b & c > d"])

    def test_layout(self):
        phrase = "Проверка соответствия для всех типов в модели А при условии t(I) = F и n = 16."
        root = svg(widths=[1, 3], highlight=[0], rows=[["α₁", phrase], ["β", "Итог"]])
        texts = root.findall(".//{*}text")
        self.assertEqual(int(texts[1].attrib["x"]) - int(texts[0].attrib["x"]), 192)
        self.assertNotEqual(texts[2].get("fill"), texts[-2].get("fill"))
        lines = [e.attrib["y"] for e in texts[3:-2]]
        self.assertGreater(len(lines), 1)
        self.assertEqual(" ".join(e.text or "" for e in texts[3:-2]), phrase)
        self.assertGreater(int(texts[-1].attrib["y"]), int(lines[-1]) + 24)
        self.assertGreater(int(root.attrib["height"]), int(svg(rows=BASE["rows"] * 2).attrib["height"]))

    def test_science_and_wrapping(self):
        phrase = "Условие для x₁ = 10⁻³ и 12 345 значений — пример."
        token = "Ша́" * 32
        root = svg(headers=["А", "Б", "В", "Г"], rows=[[phrase, token, "−2,5×10⁻⁷", "∂₅ᵀ"]])
        texts = root.findall(".//{*}text")[4:]
        def column(i):
            return [e.text or "" for e in texts if int(e.attrib["x"]) // 192 == i]
        self.assertEqual(" ".join(column(0)), phrase)
        self.assertTrue(any("x₁ = 10⁻³" in line for line in column(0)))
        self.assertFalse(any(line.endswith((" для", " и")) or line.startswith("—") for line in column(0)))
        self.assertEqual("".join(column(1)), token)
        self.assertGreater(len(column(1)), 4)
        self.assertFalse(any(line.startswith("́") for line in column(1)))
        self.assertEqual(column(2), ["−2,5×10⁻⁷"])

    def test_rejects_invalid_tables(self):
        invalid = {
            "kind": ["matrix"],
            "headers": ["ab", ["x"], ["x"] * 5, [None, "x"]],
            "rows": [[], ["ab"], [["x"]], [[1, "a"]], [["\x00", "b"]],
                     [["a", "b"]] * 100, [["я" * 5000, "b"]], [["Ш" * 400, "b"]] * 20],
            "widths": [None, [1], [True, 2], [0, 1], [1, -1], [1, float("inf")],
                       [float("nan"), 1], [1, 1000]],
            "highlight": [0, [False], [-1], [1], [0, 0], [0.0]],
        }
        for key, values in invalid.items():
            for i, value in enumerate(values):
                with self.subTest(key=key, i=i), self.assertRaises(ValueError):
                    render(BASE | {key: value})
        with self.assertRaises(ValueError):
            render({})

