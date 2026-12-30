// Run the generated player with a minimal DOM double, without a browser.
const assert = require('node:assert/strict')
const vm = require('node:vm')
const {execFileSync} = require('node:child_process')
const html = execFileSync('python', ['-c', 'from algorithms.lesson import render; import json; print(render(json.load(open("examples/routes.json")),0))'], {encoding:'utf8'})
const fields = {}
const document = {
  querySelector(key) {
    return fields[key] ??= {value:'Dijkstra', replaceChildren(...rows){this.rows=rows}}
  },
  createElement(){ return {} },
  addEventListener(key, fn){this[key]=fn}
}
vm.runInNewContext(html.split('<script>')[1].split('</script>')[0], {document})
function key(key){ document.keydown({key, target:{tagName:'BUTTON'}}) }
for (const name of ['BFS','DFS','Dijkstra']) {
  fields['#method'].value = name
  fields['#method'].onchange()
  assert.ok(fields['#prev'].disabled)
  fields['#next'].onclick()
  key('ArrowLeft')
  assert.ok(fields['#prev'].disabled)
  for (let i=1; i<fields.ol.rows.length; i++) key('ArrowRight')
  assert.ok(fields['#next'].disabled)
  if (name==='Dijkstra') assert.match(fields['#state'].textContent, /3 = 5/)
  fields['#reset'].onclick()
  assert.ok(fields['#prev'].disabled)
}
console.log('Lesson controls passed')
