"""Check the lesson against the edge table readers see on GitHub."""
import re
import unittest
from pathlib import Path

from algorithms.graph_algorithms import bfs, dijkstra


class RouteLab(unittest.TestCase):
    def network(self, direct=9, directed=True):
        page = (Path(__file__).resolve().parents[1] / "examples/route-lab.md").read_text()
        rows = re.findall(r"^\| ([A-D]) \| ([A-D]) \| (\d+) \|$", page, re.M)
        self.assertEqual(len(rows), 5)
        ids = {name: i for i, name in enumerate("ABCD")}
        edges = [dict(source=ids[u], target=ids[v],
                      weight=direct if (u, v) == ("A", "D") else int(w))
                 for u, v, w in rows]
        self.assertEqual(rows[0], ("A", "D", "9"))
        return dict(nodes=[dict(id=i) for i in ids.values()], links=edges, directed=directed)

    def test_discovery_and_finalization(self):
        steps = dijkstra(self.network(), 0)
        self.assertEqual([s["distance"] for s in steps if s["type"] == "distance"
                          and s["node"] == 3], [9, 7, 5])
        self.assertEqual([s["node"] for s in steps if s["type"] == "visit"], [0, 2, 1, 3])

    def test_direct_cost(self):
        for x in (0, 4, 5, 6, 9):
            graph = self.network(x)
            self.assertEqual([s["node"] for s in bfs(graph, 0) if s["type"] == "visit"][1], 3)
            steps = dijkstra(graph, 0)
            self.assertEqual([s["distance"] for s in steps if s["type"] == "distance"
                              and s["node"] == 3][-1], min(x, 5))
            self.assertEqual((0, 3) in steps[-1]["edges"], x <= 5)

    def test_reverse(self):
        for directed, expected in ((True, []), (False, [9, 5])):
            steps = dijkstra(self.network(directed=directed), 3)
            self.assertEqual([s["distance"] for s in steps if s["type"] == "distance"
                              and s["node"] == 0], expected)
