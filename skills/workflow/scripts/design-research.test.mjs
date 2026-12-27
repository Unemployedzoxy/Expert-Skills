import {test} from 'node:test'
import assert from 'node:assert/strict'
import {readFileSync} from 'node:fs'
import {schedule} from './maw.mjs'
function plan(){
  return JSON.parse(readFileSync(new URL('./design-research.json',import.meta.url),'utf8'))
}
test('shared browser stays serialized, isolated analysis follows the three passes',()=>{
  const p=plan()
  assert.equal(p.tasks.length,11)
  assert.ok(schedule(p,true).waves.every(w=>w.length===1))
  for(const task of p.tasks) task.locks=[]
  assert.deepEqual(schedule(p,true).waves,[
    ['routes','tokens','identity','technology','access'],
    ['layout','controls','templates','feedback'],
    ['responsive'],['synthesis']
  ])
})
test('a missing or failed audit cannot silently become complete',()=>{
  const p=plan()
  p.results=p.tasks.slice(0,9).map(t=>({id:t.id,candidate:p.candidate,status:'passed',evidence:'fixture-'+t.id}))
  assert.deepEqual(schedule(p).ready,['responsive'])
  const last={id:'responsive',candidate:p.candidate,status:'blocked',evidence:'fixture'}
  p.results.push(last)
  assert.deepEqual(schedule(p).blocked,['responsive'])
  assert.deepEqual(schedule(p).ready,[])
  last.status='passed'
  assert.deepEqual(schedule(p).ready,['synthesis'])
})
