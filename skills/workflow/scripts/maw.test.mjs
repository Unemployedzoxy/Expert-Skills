import test from 'node:test'
import assert from 'node:assert/strict'
import {readFileSync} from 'node:fs'
import {desktop,schedule} from './maw.mjs'
const plan=()=>JSON.parse(readFileSync(new URL('./maw-example.json',import.meta.url)))
const pass=id=>({candidate:'demo-r1',id,status:'passed',evidence:'fixture'})
test('serial fallback and disjoint work',()=>{
  const p=plan()
  p.results=['plan','research','contract'].map(pass)
  assert.deepEqual(schedule(p).ready,['ui'])
  assert.deepEqual(schedule(p,true).ready,['ui','service'])
  p.tasks[3].locks.push('api')
  assert.deepEqual(schedule(p,true).ready,['ui'])
})
test('desktop tasks serialize even for different owners',()=>{
  const p=plan()
  p.tasks[7].locks.push('desktop')
  assert.ok(schedule(p,true).waves.every(w=>!(w.includes('desktop')&&w.includes('challenge'))))
})
test('cycles and unmet dependencies are rejected',()=>{
  const p=plan()
  p.results=[pass('review')]
  assert.throws(()=>schedule(p),/prerequisite/)
  p.tasks[0].after=['review']
  assert.throws(()=>schedule(p),/cycle/)
})
test('stale results, failed checks and missing evidence never unlock review',()=>{
  const p=plan()
  p.results=p.tasks.map(t=>pass(t.id))
  assert.equal(schedule(p).allEvidenceReported,true)
  p.results.splice(8)
  for(const patch of [{candidate:'old'},{evidence:''},{status:'failed'}]){
    p.results[6]={...pass('desktop'),...patch}
    assert.ok(!schedule(p).ready.includes('review'))
  }
})
const ok={version:'1.4.1',platform:'windows',state_root_privacy:{ok:true},permissions:{accessibility:{state:'granted'}},supported_surfaces:['window']}
test('reject unsafe desktop setups before observing',()=>{
  for(const patch of [{version:'1.4.0'},{state_root_privacy:{ok:false}},{permissions:{}},{supported_surfaces:[]}]){
    const calls=[]
    assert.throws(()=>desktop(['snapshot','sid','qa','123'],args=>{calls.push(args);return {...ok,...patch}}),/blocked/)
    assert.deepEqual(calls,[['status']])
  }
})
test('headless, scoped, trace-free commands',()=>{
  const fake=args=>args[0]==='status'?ok:args
  assert.deepEqual(desktop(['start'],fake),['session','start','--no-trace'])
  assert.deepEqual(desktop(['snapshot','sid','qa','123'],fake),['snapshot','--session','sid','--agent-id','qa','--window-id','123','-i'])
  assert.deepEqual(desktop(['end','sid'],fake),['session','end','sid'])
  assert.throws(()=>desktop(['snapshot','sid','qa','--headed'],fake))
  assert.throws(()=>desktop(['click'],fake))
})