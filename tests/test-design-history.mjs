import {test} from 'node:test'
import assert from 'node:assert/strict'
import {spawnSync} from 'node:child_process'
import {mkdtempSync,writeFileSync,readFileSync,rmSync} from 'node:fs'
import {tmpdir} from 'node:os'
import {join} from 'node:path'
import {fileURLToPath} from 'node:url'
const cli=fileURLToPath(new URL('../skills/frontend/scripts/design-history.mjs',import.meta.url))
test('same brief across independent processes',t=>{
  const dir=mkdtempSync(join(tmpdir(),'design-history-'))
  t.after(()=>rmSync(dir,{recursive:true,force:true}))
  const run=(mode,row)=>{
    writeFileSync(join(dir,'draft.json'),JSON.stringify(row))
    return spawnSync(process.execPath,[cli,mode,'history.jsonl','draft.json'],{cwd:dir,encoding:'utf8'})
  }
  const first={idea:'bottle',opening:'product-hero',layout:'split',sequence:'brand-then-options',interaction:'select-finish',type:'bold',motion:'orbit'}
  assert.equal(run('record',first).status,0)
  const reskin={...first,type:'serif',motion:'tilt'}
  assert.equal(run('record',reskin).status,2)
  assert.equal(run('check',{...reskin,idea:'library'}).status,0)
  const other={...first,opening:'capacity-comparison',layout:'columns',sequence:'options-then-details',interaction:'compare-sizes'}
  assert.equal(run('record',other).status,0)
  assert.equal(run('check',first).status,2)
  assert.equal(run('check',{idea:'bottle'}).status,1)
  assert.equal(readFileSync(join(dir,'history.jsonl'),'utf8').trim().split(/\n+/).length,2)
  assert.ok(JSON.parse(run('seed',first).stdout).question)
})
