"""Export a self-contained, local graph exercise. Uses only the standard library."""
import argparse
import json
from html import escape
from pathlib import Path

from .graph_algorithms import bfs, dfs, dijkstra

RUNNERS = {"BFS": bfs, "DFS": dfs, "Dijkstra": dijkstra}


def render(graph, start, title="Which route wins?"):
    """Return an offline HTML lesson. Use integer IDs and nonnegative weights."""
    ids = [node["id"] for node in graph["nodes"]]
    if any(type(i) is not int for i in ids) or len(ids) != len(set(ids)) or start not in ids:
        raise ValueError("Provide unique integer node IDs including the start node")
    arrow = "→" if graph.get("directed") else "↔"
    edges = []
    for edge in graph["links"]:
        u, v = edge["source"], edge["target"]
        w = edge.get("weight", 1)
        if type(u) is not int or type(v) is not int or u not in ids or v not in ids:
            raise ValueError("Each edge needs two known integer endpoints")
        if type(w) not in (float, int) or not 0 <= w < float("inf"):
            raise ValueError("Weights must be finite and nonnegative")
        edges.append(f"<li>{u} {arrow} {v} <b>{w}</b></li>")
    traces = {name: run(graph, start) for name, run in RUNNERS.items()}
    data = json.dumps(traces, allow_nan=False).replace("<", r"\u003c")
    return (PAGE.replace("@DATA@", data).replace("@NODES@", ", ".join(map(str, ids)))
            .replace("@START@", str(start)).replace("@EDGES@", "".join(edges))
            .replace("@TITLE@", escape(title)))


PAGE = """<!doctype html>
<html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>@TITLE@ · AlgoViz</title>
<style>
*{box-sizing:border-box}body{margin:0;background:#f6f5ef;color:#123731;font:17px/1.55 system-ui}
main{max-width:820px;margin:auto;padding:5vw 5%}h1{font:normal clamp(34px,6vw,54px)/1.1 Georgia;margin:16px 0}
small{font:bold 13px monospace;letter-spacing:1px}ul,nav{display:flex;gap:9px;flex-wrap:wrap;padding:0}
li{display:flex;gap:14px;background:#fff;border:1px solid #c7d4cf;padding:7px 12px;border-radius:7px}
b{color:#9a451a}article{background:#123731;color:white;padding:24px;border-radius:14px;margin:20px 0}
h2{font-size:22px;margin:12px 0}article small{color:#a8e7c4}output{display:block;color:#c2eed1}
button,select{border:1px solid #718881;color:inherit;background:white;font:inherit;padding:9px 14px;border-radius:8px}
button{cursor:pointer}button:disabled{opacity:.5}button:focus-visible,select:focus-visible{outline:3px solid #b54e00}
#next{background:#16624d;color:white}progress{width:100%;accent-color:#66bd94}
summary{cursor:pointer}details{margin-top:20px}ol li{display:list-item;margin:5px}
@media print{details>ol{display:block}nav,article{display:none}}
</style>
<main><small>ALGOVIZ / GRAPH LAB</small><h1>@TITLE@</h1>
<p>Start at <strong>@START@</strong>. Nodes: @NODES@. Each arrow shows an allowed direction. The number beside it is the cost.</p>
<ul>@EDGES@</ul>
<p>Predict the visit order. Does the first route you discover always cost the least?</p>
<label>Algorithm <select id="method"><option>BFS</option><option>DFS</option><option selected>Dijkstra</option></select></label>
<article aria-live="polite" aria-atomic="true"><small id="counter"></small><progress aria-label="Lesson progress"></progress>
<h2></h2><p id="why"></p><output id="state"></output></article>
<nav aria-label="Trace"><button id="prev">← Back</button><button id="next">Next →</button><button id="reset">Restart</button></nav>
<p>Use the left and right arrow keys to step through the trace.</p>
<details><summary>Read the complete trace</summary><ol></ol></details>
</main>
<script>
const traces = @DATA@;
const el = s => document.querySelector(s);
let index = 0, steps;
function show(i) {
  index = Math.max(0, Math.min(i, steps.length-1));
  const step = steps[index], seen = [], costs = new Map();
  for (const s of steps.slice(0,index+1)) {
    if (s.type === 'visit') seen.push(s.node);
    if (s.type === 'distance') costs.set(s.node,s.distance);
    if (s.type === 'relax' && s.success) costs.set(s.to,s.newDistance);
  }
  el('#counter').textContent = 'STEP '+(index+1)+' / '+steps.length;
  el('progress').max = steps.length;
  el('progress').value = index+1;
  el('h2').textContent = step.action;
  el('#why').textContent = step.reason;
  el('#state').textContent = 'Visited: '+(seen.join(' → ') || 'none')+
    (costs.size ? '  •  Best costs: '+[...costs].map(([n,d])=>n+' = '+d).join(', ') : '');
  el('#prev').disabled = index===0;
  el('#next').disabled = index===steps.length-1;
}
function start() {
  steps = traces[el('#method').value];
  el('ol').replaceChildren(...steps.map(s=>{
    const row=document.createElement('li');
    row.textContent=s.action+'. '+s.reason;
    return row;
  }));
  show(0);
}
el('#method').onchange=start;
el('#reset').onclick=()=>show(0);
el('#prev').onclick=()=>show(index-1);
el('#next').onclick=()=>show(index+1);
document.addEventListener('keydown',e=>{
  if(e.target.tagName==='SELECT'||e.altKey||e.ctrlKey||e.metaKey)return;
  if(e.key==='ArrowRight')show(index+1);
  if(e.key==='ArrowLeft')show(index-1);
});
start();
</script></html>"""


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("graph", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--start", type=int, default=0)
    parser.add_argument("--title", default="Which route wins?")
    args = parser.parse_args()
    html = render(json.loads(args.graph.read_text(encoding="utf-8")), args.start, args.title)
    with args.output.open("x", encoding="utf-8") as stream:
        stream.write(html)


if __name__ == "__main__":
    main()
