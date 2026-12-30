import json
import unittest
from pathlib import Path

from algorithms.lesson import render


class LessonTest(unittest.TestCase):
    def setUp(self):
        self.graph = json.loads((Path(__file__).resolve().parents[1] / "examples/routes.json").read_text())

    def test_title_and_embedded_traces(self):
        html = render(self.graph, 0, "</title><script>alert(1)</script>")
        self.assertEqual(html.count("<script>"), 1)
        self.assertIn("&lt;/title&gt;", html)
        for name in ("BFS", "DFS", "Dijkstra"):
            self.assertIn(f'"{name}": [', html)

    def test_bad_input(self):
        for weight in (-1, float("nan"), float("inf"), "4"):
            self.graph["links"][0]["weight"] = weight
            with self.assertRaises(ValueError):
                render(self.graph, 0)

    def test_unknown_start(self):
        with self.assertRaises(ValueError):
            render(self.graph, 99)
