"""Run with python -m unittest discover -s tests."""
import itertools
import unittest

from algorithms.graph_algorithms import bfs, dfs, dijkstra


def graph(edges, directed=True, size=4):
    return dict(nodes=[dict(id=i) for i in range(size)], directed=directed,
                links=[dict(source=u, target=v, weight=w) for u, v, w in edges])


def visits(steps):
    return [s["node"] for s in steps if s["type"] == "visit"]


class GraphTests(unittest.TestCase):
    def test_one_way(self):
        for run in (dfs, bfs, dijkstra):
            with self.subTest(run=run.__name__):
                self.assertEqual(visits(run(graph([(1, 0, 1)]), 0)), [0])

    def test_undirected_d3_endpoints(self):
        g = graph([], False)
        g["links"] = [dict(source={"id": 1}, target={"id": 0})]
        for run in (dfs, bfs, dijkstra):
            self.assertEqual(visits(run(g, "0")), [0, 1])

    def test_backtrack_returns_to_parent(self):
        steps = dfs(graph([(0, 1, 1), (1, 2, 1), (0, 3, 1)]), 0)
        self.assertEqual([(s["from"], s["to"]) for s in steps if s["type"] == "backtrack"],
                         [(2, 1), (1, 0), (3, 0)])

    def test_missing_start(self):
        for run in (dfs, bfs, dijkstra):
            self.assertEqual(run(graph([]), 10), [])

    def test_negative_weight(self):
        with self.assertRaises(ValueError):
            dijkstra(graph([(0, 1, -1)]), 0)

    def test_deep_chain(self):
        g = graph([(i, i+1, 1) for i in range(1500)], size=1501)
        self.assertEqual(visits(dfs(g, 0)), list(range(1501)))

    def test_all_three_node_directed_graphs(self):
        # Compare each trace to an independent Floyd-Warshall calculation.
        pairs = list(itertools.permutations(range(3), 2))
        for weights in itertools.product((None, 0, 3), repeat=6):
            edges = [(u, v, w) for (u, v), w in zip(pairs, weights) if w is not None]
            g = graph(edges, size=3)
            dist = [[0 if i == j else float("inf") for j in range(3)] for i in range(3)]
            for u, v, w in edges:
                dist[u][v] = w
            for k, i, j in itertools.product(range(3), repeat=3):
                dist[i][j] = min(dist[i][j], dist[i][k] + dist[k][j])
            for source in range(3):
                expected = {i: d for i, d in enumerate(dist[source]) if d < float("inf")}
                for run in (bfs, dfs, dijkstra):
                    steps = run(g, source)
                    self.assertCountEqual(visits(steps), expected.keys(), (edges, source))
                actual = {s["node"]: s["distance"] for s in steps if s["type"] == "distance"}
                self.assertEqual(actual, expected, (edges, source))
