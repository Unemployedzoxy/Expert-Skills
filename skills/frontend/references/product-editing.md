# Edit and use the actual product

Start from the authorized file. Preserve the original, confirm adaptation and distribution rights, and record attribution and changes. For a bottle, inspect the body, lid, seal and label separately. Choose an edit tied to the requested variant, such as a matte body with the lid unchanged. Compare the source and edit in the same lighting. Preserve an approved exact product when changes are forbidden or inappropriate.

## Inspect and edit a GLB

With Node 20+ and the skill directory as the working directory, substitute actual paths and inspected indices. The output must be new. Keep the editor's JSON output as a build receipt.

```sh
node scripts/edit-product.mjs --input source.glb
node scripts/edit-product.mjs --input source.glb --mesh 0 --primitive 0 --color "#315861" --roughness 0.42 --metallic 0.1 --output product-v2.glb
```

Use the inspection output to select a single primitive. The example indices are illustrative. The editor clones the material so other primitives keep their original finish. Hex colors become linear multipliers on the existing texture, preserving alpha. Check for unwanted tint on printed labels. The tool handles self-contained GLB 2 files up to 256 MiB. For shared mesh instances, variants, texture repainting, UV changes, moving parts, decals or geometry edits, use an appropriate editor such as Blender. Duplicate the source, isolate the intended part, make the change, preserve UVs, normals and animations, export a separate file and reopen it. Avoid changes to trademarks or claims without authorization.

## Bind the edited file to the viewer

Copy the edited GLB into the served assets and the [loader](../scripts/load-product.mjs) into the project. For Three.js on localhost or HTTPS, use a configured GLTFLoader with any required decoders. Pass the two receipt values through build configuration. Keep renderer, camera, lights and controls in the application.

```js
import { loadProduct } from './load-product.mjs'
const product = await loadProduct({
  url: '/assets/product-v2.glb', loader, parent: scene,
  sha256: receipt.sha256, material: receipt.material
})
// Frame product.gltf.scene and bind the real viewer controls before checking.
renderer.render(scene, camera)
console.log(product.evidence())
```

The helper checks the exact bytes and a render callback for the edited material. It cannot detect occlusion, tiny framing or a hidden canvas. Check the visible change at desktop and mobile sizes, turn the model, and verify the correct part changes when a variant is selected. Compare a frame with the product hidden and restored. A missing draw or unchanged view needs investigation. On replacement call product.detach() and dispose resources owned exclusively by this viewer. Handle load errors with an honest fallback. For other renderers use equivalent identity, draw and visibility checks.

## Implementation references

- [Three.js glTF loading](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/2edd54a2af7234030770e862b155057df79988be/skills/web-engines/threejs-gltf-loading/SKILL.md) informed scene inspection, loader and decoder setup.
- [Three.js materials and lighting](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/2edd54a2af7234030770e862b155057df79988be/skills/web-engines/threejs-materials-lighting/SKILL.md) informed color handling and surface review.
