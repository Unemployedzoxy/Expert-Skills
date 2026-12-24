import { test } from 'node:test'
import assert from 'node:assert/strict'
import { spawnSync } from 'node:child_process'
import { loadProduct } from "../skills/frontend/scripts/load-product.mjs"
import { mkdtempSync, readFileSync, writeFileSync, rmSync } from 'node:fs'
import { join } from 'node:path'
import { tmpdir } from 'node:os'
import { fileURLToPath } from 'node:url'

const checker = fileURLToPath(new URL('../skills/frontend/scripts/check-product.mjs',import.meta.url))
test('product mesh packaging', async t => {
  const dir = mkdtempSync(join(tmpdir(),'product-test-'))
  t.after(() => rmSync(dir,{recursive:true,force:true}))
  const check = () => spawnSync(process.execPath,[checker,dir,'product.glb'],{encoding:'utf8'})
  const file = join(dir,'product.glb')
  writeFileSync(join(dir,'index.html'),'<div style="transform:rotateY(30deg)">Bottle</div>')
  assert.equal(check().status,1)
  writeFileSync(file,'fake GLB')
  assert.equal(check().status,1)
  const doc = {asset:{version:'2.0'},scenes:[{nodes:[0]}],nodes:[{mesh:0}],
    meshes:[{primitives:[{attributes:{POSITION:0}}]}],accessors:[{bufferView:0,count:3,type:'VEC3',componentType:5126,min:[0,0,0],max:[1,1,0]}],
    bufferViews:[{buffer:0,byteLength:36}],buffers:[{byteLength:36}]}
  function pack() {
    const s = JSON.stringify(doc)
    const json = Buffer.from(s.padEnd(Math.ceil(s.length/4)*4))
    const b = Buffer.alloc(28+json.length+36)
    ;[0x46546c67,2,b.length,json.length,0x4e4f534a].forEach((v,i)=>b.writeUInt32LE(v,i*4))
    json.copy(b,20)
    b.writeUInt32LE(36,20+json.length)
    b.writeUInt32LE(0x004e4942,24+json.length)
    b.writeFloatLE(1,b.length-24)
    b.writeFloatLE(1,b.length-8)
    writeFileSync(file,b)
  }
  pack()
  const pass = check()
  assert.equal(pass.status,0,pass.stderr)
  assert.equal(JSON.parse(pass.stdout).render,'unverified')
  doc.materials=[{name:'Shared',pbrMetallicRoughness:{baseColorFactor:[1,1,1,0.7]}}]
  const prim=doc.meshes[0].primitives[0]
  prim.material=0
  doc.meshes[0].primitives.push({...prim})
  pack()
  const original=readFileSync(file)
  const out=join(dir,'edit.glb')
  const edit=()=>spawnSync(process.execPath,[join(checker,'..','edit-product.mjs'),'--input',file,'--output',out,'--mesh','0','--primitive','0','--roughness','0.3','--color','#0080ff'],{encoding:'utf8'})
  const result=edit()
  assert.equal(result.status,0,result.stderr)
  const receipt=JSON.parse(result.stdout)
  assert.equal(edit().status,1)
  assert.deepEqual(readFileSync(file),original)
  const data=readFileSync(out)
  const edited=JSON.parse(data.toString('utf8',20,20+data.readUInt32LE(12)))
  assert.deepEqual(edited.meshes[0].primitives.map(p=>p.material),[1,0])
  assert.deepEqual(edited.materials[0],doc.materials[0])
  assert.equal(receipt.finish.baseColorFactor[3],0.7)
  assert.equal(receipt.finish.roughnessFactor,0.3)
  assert.deepEqual(data.subarray(-36),original.subarray(-36))
  const mesh={isMesh:true,material:{name:receipt.material}}
  const scene={traverse:fn=>fn(mesh)}
  let attached
  const parent={add:s=>{attached=s},remove:()=>{attached=null}}
  const loader={parseAsync:async()=>({scene})}
  const previous=globalThis.fetch
  t.after(()=>{globalThis.fetch=previous})
  globalThis.fetch=async()=>({ok:true,url:'https://example.org/edit.glb',arrayBuffer:async()=>data})
  await assert.rejects(loadProduct({...receipt,loader,parent,sha256:receipt.sourceSHA256}),/Wrong product/)
  await assert.rejects(loadProduct({...receipt,loader,parent,material:'absent'}),/missing/)
  const viewer=await loadProduct({...receipt,loader,parent})
  assert.equal(attached,scene)
  assert.throws(viewer.evidence,/no render/)
  mesh.onAfterRender(null,scene,{},null,mesh.material)
  assert.equal(viewer.evidence().draws,1)
  viewer.detach()
  assert.equal(attached,null)
  assert.equal(mesh.onAfterRender,undefined)
  doc.scenes[0].nodes=[]
  pack()
  assert.equal(check().status,1)
  doc.scenes[0].nodes=[0]
  doc.accessors[0].count=99
  pack()
  assert.equal(check().status,1)
})
