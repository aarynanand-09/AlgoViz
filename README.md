# AlgoViz

Explore breadth-first search, depth-first search, Dijkstra’s shortest paths and QuickSort with Streamlit and D3. The graph functions also run independently of the UI, so you can reuse their traces in a notebook or classroom exercise.

## Try the route lesson

[**Open the five-minute graph lab**](examples/route-lab.md) — predict, reveal and check the answers directly on GitHub. No setup required.

[Read the worked notebook](examples/routes.ipynb) · [Run in Google Colab](https://colab.research.google.com/github/aarynanand-09/AlgoViz/blob/master/examples/routes.ipynb)

Compare the fewest rides with the fastest trip, change the edge weights, then reverse the journey. The notebook includes example output.

## Share an offline lesson

[Download the four-stop example](https://github.com/aarynanand-09/AlgoViz/raw/refs/heads/master/examples/routes.html) and open the saved HTML file in a browser. Switch between BFS, DFS and Dijkstra, step with the arrow keys or expand the full text trace. No network, account or installation is required to play the file.

To build your own lesson, edit [routes.json](examples/routes.json) and run this from the repository root with Python 3.10+:

```sh
python -m algorithms.lesson examples/routes.json my-lesson.html --start 0
```

The exporter expects unique integer IDs, integer edge endpoints and finite nonnegative weights. Choose an unused output filename. With the trace library installed, use `python -m algoviz_traces.lesson` instead. The exported file contains the graph traces, so only include data you want to share.

If you find the lab useful, star the repository to bookmark it. If you adapt it, a link to a public example in [Issues](https://github.com/aarynanand-09/AlgoViz/issues) helps other instructors find it. Please omit student information.

## Install just the trace library

For Python 3.10+ with Git installed, use the repository URL. The library has no runtime dependencies.

```sh
python -m pip install "git+https://github.com/aarynanand-09/AlgoViz.git"
```

```python
from algoviz_traces.graph_algorithms import bfs, dfs, dijkstra
from algoviz_traces.sorting import quicksort

print(quicksort([7, 2, 5])[-1]["array"])
```

## Run the full app locally

From the repository root, with Python 3.11 or 3.12 and a virtual environment active, run

```sh
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Choose a graph or sorting algorithm. Step forward to inspect one decision at a time, or use playback to follow the full trace.

## Try a directed graph without installing dependencies

Why can a path with two edges cost less than a direct edge? Run this in Python from the project root.

```python
from algorithms.graph_algorithms import bfs, dijkstra

graph = {
    "directed": True,
    "nodes": [{"id": i} for i in range(3)],
    "links": [
        {"source": 0, "target": 2, "weight": 9},
        {"source": 0, "target": 1, "weight": 2},
        {"source": 1, "target": 2, "weight": 3},
    ],
}
print([s["node"] for s in bfs(graph, 0) if s["type"] == "visit"])
print([s["distance"] for s in dijkstra(graph, 0)
       if s["type"] == "distance" and s["node"] == 2])
```

BFS visits nodes in the order 0, 2, 1. Dijkstra first finds a cost of 9 to node 2 and then improves it to 5 via node 1. Try starting at node 2. It has no outgoing edges. Set directed to False and compare the reachable nodes.

Use unique integer node IDs. Omitted weights default to 1. Dijkstra requires nonnegative weights. Graphs default to undirected. DFS backtracking describes a return to the parent search frame, even when there is no reverse edge.

## Tests and contributions

Run the Python tests from the repository root. The renderer unit tests use Node.js 18 or newer and a D3 selection double.

```sh
python -m unittest discover -s tests -v
node --check static/js/visualizations/graph.js
node tests/renderer.cjs
node tests/lesson.cjs
```

For a bug report, include the smallest input that reproduces it, the starting node or pivot strategy, and the expected and observed steps. For fixes, add a regression test and describe any visual changes. Useful extensions include keyboard navigation and accessible text descriptions of graph state.

## License

[MIT](LICENSE)
