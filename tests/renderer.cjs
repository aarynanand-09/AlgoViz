// Unit-test the two rendering callbacks against a small D3 selection double.
const assert = require('node:assert/strict')
const vm = require('node:vm')
const src = require('node:fs').readFileSync('static/js/visualizations/graph.js', 'utf8')
const callbacks = src.slice(src.indexOf('function processGraphTraversalStep'), src.indexOf('function dragstarted'))
function selection(rows) {
  return {
    filter(fn) { return selection(rows.filter(fn)) },
    select() { return this }, transition() { return this }, duration() { return this },
    text(value) { rows.forEach(row => row.value = value); return this },
    attr(key, value) { rows.forEach(row => row[key] = value); return this }
  }
}
const nodes = [{id: 0}, {id: 1}]
const edges = [{source: nodes[0], target: nodes[1]}, {source: nodes[1], target: nodes[0]}]
const ctx = {data: {directed: true}, link: selection(edges), distanceLabels: selection(nodes),
             colors: {edgeHighlight: 'orange', shortestPathNode: 'green'}}
vm.runInNewContext(callbacks, ctx)
ctx.processDijkstraStep({type: 'distance', node: 0, distance: 0}, false)
assert.deepEqual(nodes.map(n => n.value), [0, undefined])
ctx.processDijkstraStep({type: 'relax', from: 0, to: 1, success: true, newDistance: 7}, false)
assert.deepEqual(nodes.map(n => n.value), [0, 7])
ctx.processDijkstraStep({type: 'path', edges: [[0, 1]]}, false)
assert.deepEqual(edges.map(e => e.stroke), ['green', undefined])
ctx.processGraphTraversalStep({type: 'backtrack', from: 1, to: 0}, false)
assert.deepEqual(edges.map(e => e.stroke), ['orange', undefined])
ctx.data.directed = false
ctx.processDijkstraStep({type: 'relax', from: 0, to: 1, success: false}, false)
assert.deepEqual(edges.map(e => e.stroke), ['orange', 'orange'])
assert.deepEqual(nodes.map(n => n.value), [0, 7])
console.log('Renderer assertions passed')
