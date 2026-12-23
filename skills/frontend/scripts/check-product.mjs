// Check the explicitly selected, self-contained GLB in a shipped web build.
// This is a packaging check. It cannot certify identity, rights or rendering.
import { readFileSync, realpathSync, statSync } from 'node:fs'
import { resolve, relative, isAbsolute, sep } from 'node:path'

function requireCheck(ok, message) {
  if (!ok) throw new Error(message)
}

function inspect(root, file) {
  requireCheck(root && file && !isAbsolute(file), 'Usage: node check-product.mjs <dist> <relative-product.glb>')
  const base = realpathSync(root)
  const target = realpathSync(resolve(base, file))
  const rel = relative(base, target)
  requireCheck(!isAbsolute(rel) && !rel.split(sep).includes('..') && /\.glb$/i.test(rel), 'Select a GLB inside the final build')
  const info = statSync(target)
  requireCheck(info.isFile() && info.size <= 256 * 1024 * 1024, 'Expected a regular GLB up to 256 MiB for this check')
  const data = readFileSync(target)
  const u = i => data.readUInt32LE(i)
  requireCheck(data.length >= 28 && u(0) === 0x46546c67 && u(4) === 2 && u(8) === data.length, 'Invalid GLB 2 header')
  const end = 20 + u(12)
  requireCheck(u(16) === 0x4e4f534a && end + 8 <= data.length && u(end + 4) === 0x004e4942 && end + 8 + u(end) === data.length, 'Expected JSON and embedded BIN chunks')
  const doc = JSON.parse(data.toString('utf8',20,end))
  const size = doc.buffers?.[0]?.byteLength
  requireCheck(doc.asset?.version === '2.0' && doc.buffers?.length === 1 && !doc.buffers[0].uri && size > 0 && size <= u(end), 'Invalid embedded buffer')
  const scene = doc.scenes?.[doc.scene ?? 0]
  const queue = [...(scene?.nodes ?? [])], seen = new Set()
  let count = 0
  while (queue.length) {
    const id = queue.pop()
    if (seen.has(id)) continue
    seen.add(id)
    const node = doc.nodes?.[id]
    requireCheck(node, 'Missing scene node')
    for (const child of node.children ?? []) queue.push(child)
    for (const p of doc.meshes?.[node.mesh]?.primitives ?? []) {
      if (![4,5,6].includes(p.mode ?? 4)) continue
      const a = doc.accessors?.[p.attributes?.POSITION]
      const v = doc.bufferViews?.[a?.bufferView]
      if (a?.type !== 'VEC3' || a.componentType !== 5126 || !(a.count >= 3) || v?.buffer !== 0) continue
      const start = v.byteOffset ?? 0, stride = v.byteStride ?? 12, offset = a.byteOffset ?? 0
      if (start >= 0 && start + v.byteLength <= size && stride >= 12 && offset >= 0 &&
          offset + (a.count - 1) * stride + 12 <= v.byteLength) count++
    }
  }
  requireCheck(count, 'No scene-linked triangle mesh with readable float positions. Inspect compressed or alternative formats separately.')
  console.log(JSON.stringify({asset:rel,bytes:data.length,meshPrimitives:count,render:'unverified'}))
}
try { inspect(...process.argv.slice(2)) }
catch (err) { console.error('Product mesh unverified:',err.message); process.exitCode = 1 }
