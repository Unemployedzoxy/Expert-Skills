// Node 18+, no dependencies. Compare structural descriptions, never screenshots.
import {readFileSync, appendFileSync, lstatSync} from 'node:fs'
import {randomInt} from 'node:crypto'
import {resolve} from 'node:path'
import {pathToFileURL} from 'node:url'

export const axes=['opening','layout','sequence','interaction','type','motion']
function validate(row) {
  for (const field of ['idea',...axes]) {
    if (!/^[a-z][a-z0-9-]{0,63}$/.test(typeof row?.[field]==='string'?row[field]:'')) throw Error('Expected lowercase structural tag for '+field)
  }
  return Object.fromEntries(['idea',...axes].map(key=>[key,row[key]]))
}

export function compare(candidate,history) {
  const current=validate(candidate)
  const matches=[]
  history.forEach((entry,i)=>{
    const prior=validate(entry)
    if (prior.idea!==current.idea) return
    const shared=axes.filter(k=>current[k]===prior[k])
    const structural=axes.slice(0,4).filter(k=>!shared.includes(k))
    matches.push({row:i+1,shared,structural,repeat:structural.length<2 || shared.length>3})
  })
  return {current,comparisons:matches,repeat:matches.some(m=>m.repeat)}
}

function readHistory(file) {
  try {
    if (!lstatSync(file).isFile()) throw Error('Expected a regular history file')
    return readFileSync(file,'utf8').split(/\r?\n/).filter(s=>s.trim()).map(s=>validate(JSON.parse(s)))
  } catch(e) {
    if (e.code==='ENOENT') return []
    throw e
  }
}

function main([mode,file,input]) {
  if (mode==='seed') {
    const questions=['What can visitors try immediately?', 'What comparison helps them decide?', 'What can the product demonstrate without a slogan?', 'What would a visitor want to inspect closely?', 'What outcome could visitors explore first?', 'Which real artifact could organize the experience?']
    const compositions=['asymmetric editorial spread','edge-to-edge scene','compact workspace','layered index','continuous illustrated sequence','modular comparison']
    const pick=a=>a[randomInt(a.length)]
    console.log(JSON.stringify({question:pick(questions),composition:pick(compositions)}))
    return
  }
  if (!['check','record'].includes(mode)||!file||!input||!file.endsWith('.jsonl')) throw Error('Use seed or check|record history.jsonl candidate.json')
  const history=readHistory(file)
  const result=compare(JSON.parse(readFileSync(input,'utf8')),history)
  if (mode==='record' && !result.repeat) {
    appendFileSync(file,(history.length?'\n':'')+JSON.stringify(result.current)+'\n',{mode:0o600})
  }
  console.log(JSON.stringify(result))
  if (result.repeat) process.exitCode=2
}
if (process.argv[1] && pathToFileURL(resolve(process.argv[1])).href===import.meta.url) {
  try { main(process.argv.slice(2)) }
  catch(err) { console.error(err.message); process.exitCode=1 }
}
