// Node 18+. Inspect a self-contained GLB or edit a single mesh primitive's finish.
import {readFileSync, writeFileSync, statSync} from 'node:fs'
import {createHash} from 'node:crypto'
import {parseArgs} from 'node:util'

const digest = bytes => createHash('sha256').update(bytes).digest('hex')
function check(ok, message) { if (!ok) throw Error(message) }
const options = Object.fromEntries(['input','output','mesh','primitive','color','roughness','metallic'].map(k=>[k,{type:'string'}]))
function run() {
  const {values:v} = parseArgs({options})
  check(v.input && statSync(v.input).size <= 256*1024*1024, 'Provide --input file.glb up to 256 MiB')
  const b = readFileSync(v.input)
  const u = i => b.readUInt32LE(i)
  const end = 20 + u(12)
  check(u(0)===0x46546c67 && u(4)===2 && u(8)===b.length && u(16)===0x4e4f534a &&
    u(end+4)===0x004e4942 && end+8+u(end)===b.length, 'Expected GLB 2 with JSON and BIN')
  const d = JSON.parse(b.toString('utf8',20,end))
  check(d.asset?.version==='2.0' && d.buffers?.length===1 && !d.buffers[0].uri &&
    !(d.images??[]).some(i=>i.uri), 'Use a self-contained GLB')
  const materials = d.materials ??= []
  if (!v.output) {
    check(Object.keys(v).length===1, 'Specify --output for edits')
    return {sha256:digest(b),meshes:d.meshes.map((m,i)=>({mesh:i,name:m.name,
      instances:d.nodes.filter(n=>n.mesh===i).length,
      primitives:m.primitives.map((p,j)=>({primitive:j,material:p.material,name:materials[p.material]?.name,
        finish:materials[p.material]?.pbrMetallicRoughness}))}))}
  }
  check(/\.glb$/i.test(v.output) && /^\d+$/.test(v.mesh) && /^\d+$/.test(v.primitive), 'Supply --mesh INDEX --primitive INDEX --output new.glb')
  const mesh = Number(v.mesh), primitive = Number(v.primitive)
  const p = d.meshes[mesh]?.primitives[primitive]
  check(p && d.nodes.filter(n=>n.mesh===mesh).length===1, 'Select an existing, single-instance mesh or separate instances in a DCC tool')
  check(!p.extensions?.KHR_materials_variants && !d.extensionsUsed?.includes('KHR_animation_pointer'), 'Edit variant or animated materials in a compatible authoring tool')
  const src = p.material===undefined ? {} : materials[p.material]
  check(src && !src.extensions?.KHR_materials_pbrSpecularGlossiness, 'Expected metallic-roughness material')
  const mat = structuredClone(src)
  const f = mat.pbrMetallicRoughness ??= {}
  const before = JSON.stringify(f)
  if (v.color!==undefined) {
    check(/^#[a-fA-F0-9]{6}$/.test(v.color),'Expected #RRGGBB')
    const rgb = v.color.slice(1).match(/../g).map(h=>parseInt(h,16)/255)
    f.baseColorFactor = [...rgb.map(c=>c<=0.04045?c/12.92:((c+0.055)/1.055)**2.4),f.baseColorFactor?.[3]??1]
  }
  for (const key of ['roughness','metallic']) if (v[key]!==undefined) {
    const n = Number(v[key])
    check(v[key].trim() && n>=0 && n<=1, 'Finish values must be between 0 and 1')
    f[key+'Factor'] = n
  }
  check(before!==JSON.stringify(f), 'No finish change supplied')
  mat.name = 'ProductEdit_'+mesh+'_'+primitive+'_'+materials.length
  check(!materials.some(m=>m.name===mat.name),'Material name collision')
  p.material = materials.push(mat)-1
  const json = Buffer.from(JSON.stringify(d))
  const len = Math.ceil(json.length/4)*4
  const header = Buffer.alloc(20+len,32)
  b.copy(header,0,0,20)
  header.writeUInt32LE(len,12)
  json.copy(header,20)
  const out = Buffer.concat([header,b.subarray(end)])
  out.writeUInt32LE(out.length,8)
  writeFileSync(v.output,out,{flag:'wx'})
  return {file:v.output,sourceSHA256:digest(b),sha256:digest(out),material:mat.name,mesh,primitive,finish:f,render:'unverified'}
}
try { console.log(JSON.stringify(run(),null,2)) }
catch(err) { console.error(err.message); process.exitCode=1 }
