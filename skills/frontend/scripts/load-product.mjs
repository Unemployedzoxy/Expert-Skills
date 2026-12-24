// Browser ES module. Pass a configured Three.js GLTFLoader and a scene or group.
export async function loadProduct({url,loader,parent,sha256,material}) {
  if (!material || !/^[0-9a-f]{64}$/i.test(sha256)) throw Error('Supply the editor receipt')
  const response = await fetch(url)
  if (!response.ok) throw Error('Product request failed: '+response.status)
  const bytes = await response.arrayBuffer()
  const hash = await globalThis.crypto.subtle.digest('SHA-256',bytes)
  const actual = Array.from(new Uint8Array(hash),n=>n.toString(16).padStart(2,'0')).join('')
  if (actual!==sha256.toLowerCase()) throw Error('Wrong product file')
  const gltf = await loader.parseAsync(bytes,new URL('.',response.url).href)
  let meshes=0, draws=0, lastCamera
  const hooks=[]
  gltf.scene.traverse(obj=>{
    if (!obj.isMesh) return
    meshes++
    if (![obj.material].flat().some(m=>m?.name===material)) return
    const old = obj.onAfterRender
    function track(renderer,scene,camera,geometry,mat,group) {
      old?.call(this,renderer,scene,camera,geometry,mat,group)
      if (mat?.name===material && mat.visible!==false && mat.opacity!==0) {
        draws++
        lastCamera=camera?.uuid
      }
    }
    hooks.push(()=>{ if (obj.onAfterRender===track) obj.onAfterRender=old })
    obj.onAfterRender=track
  })
  if (!hooks.length) throw Error('Edited material missing from loaded scene')
  parent.add(gltf.scene)
  return {
    gltf,
    evidence() {
      if (!draws) throw Error('Edited material has no render callback')
      return {sha256:actual,bytes:bytes.byteLength,meshes,material,draws,lastCamera,visualCheck:'required'}
    },
    detach() {
      hooks.forEach(restore=>restore())
      parent.remove(gltf.scene)
    }
  }
}
