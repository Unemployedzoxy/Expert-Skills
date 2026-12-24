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

// Each row describes a task and the evidence or material it needs.
const routes = `choose|data|size-guide|comparison-table|fit-then-detail|compare-sizes|Show options at a common scale, then isolate the best fit
choose|model|finish-studio|floating-controls|customize-then-inspect|change-material|Apply a finish to a specific part under consistent lighting
choose|photo|contact-sheet|asymmetric-grid|browse-then-compare|pin-pair|Pin two real images and align their details
choose|copy|use-case|branching-path|need-then-match|answer-question|Ask one decisive question and explain the match
choose|data|budget|split|limit-then-options|set-limit|Show which features survive a changing constraint
choose|photo|context|panorama|scene-then-choice|select-object|Select a visible item in a real setting to open its specification
inspect|model|cutaway|layer-stack|parts-then-whole|isolate-part|Separate actual mesh parts and restore the assembly
inspect|model|inspection|full-bleed|whole-then-parts|orbit|Frame the object and jump between named camera positions
inspect|photo|material-detail|paired-crops|detail-then-whole|zoom|Reveal the full object from a macro crop
inspect|data|blueprint|annotated-plane|scale-then-detail|toggle-units|Use verified dimensions to answer a fit question
inspect|video|mechanism|filmstrip|action-then-detail|scrub|Scrub a motion sequence with labeled stops
inspect|copy|question-index|margin-notes|question-then-proof|jump-to-answer|Keep a compact question index beside the supporting text
learn|data|outcome|cause-effect|prediction-then-result|change-input|Vary a real input and explain the resulting difference
learn|copy|worked-example|notebook|result-then-method|step-through|Open on a completed example and reconstruct its steps
learn|video|demonstration|chapter-rail|watch-then-try|seek-chapter|Pair each chapter with one small practice task
learn|image|diagram|annotated-plane|map-then-detail|trace-path|Let readers trace one route through a labeled system
learn|copy|misconception|paired-columns|claim-then-proof|reveal-evidence|Contrast a common assumption with a sourced explanation
learn|demo|sandbox|split|try-then-explain|edit-example|Let visitors change a working sample before explaining the API
explore|image|collection|atlas|overview-then-item|filter|Navigate a collection by visual properties
explore|copy|directory|dense-index|search-then-detail|search|Start with a compact searchable inventory and inline previews
explore|data|timeline|chronology|event-then-context|select-era|Connect dated milestones with their outcomes
explore|photo|feature-story|editorial-spread|context-then-work|turn-page|Use contrasting crops to move from context into one case
explore|video|showreel|screening-room|excerpt-then-project|select-clip|Use stills to pick a clip and reveal the work behind it
explore|model|exhibit|spatial-stage|object-then-context|change-view|Move between curated views and short object notes
act|copy|task-entry|single-column|intent-then-steps|select-task|Lead with a verb and reveal only relevant next steps
act|data|availability|calendar|time-then-details|pick-slot|Show real availability before requesting any details
act|demo|builder|workbench|compose-then-export|assemble|Construct an output from compatible pieces with a live preview
act|copy|command|command-sheet|platform-then-install|copy-command|Choose a platform and copy the verified instruction
act|data|status|dashboard|exception-then-action|resolve-item|Prioritize the item needing attention and expose its next action
act|image|template|gallery-drawer|example-then-start|choose-template|Start from a visible example and open a usable draft
trust|data|benchmark|evidence-table|metric-then-method|inspect-metric|Make each reported value lead to its methodology
trust|photo|process|documentary-strip|making-then-result|step-through|Trace how the product was made through real process photos
trust|copy|case-file|dossier|problem-then-result|open-case|Show constraints and a documented outcome in one case
trust|image|before-after|paired-crops|change-then-proof|compare-views|Compare matched views and explain the measured change
trust|video|field-test|screening-room|trial-then-findings|seek-chapter|Let visitors inspect the relevant moment in a recorded test
trust|demo|verification|workbench|test-then-evidence|run-check|Run a safe local example and show what the result establishes`.split('\n').map(line=>line.split('|'))

function ideas(brief,history) {
  const {idea,goals,assets}=brief
  if (!Array.isArray(goals)||!goals.length||!Array.isArray(assets)||
      goals.some(g=>!routes.some(r=>r[0]===g))||assets.some(a=>!routes.some(r=>r[1]===a))) throw Error('Check goals and assets against design-history.md')
  const pool=[]
  for (const [goal,needs,opening,layout,sequence,interaction,concept] of routes) {
    if (!goals.includes(goal)) continue
    const shape={idea,opening,layout,sequence,interaction}
    const matches=compare({...shape,type:'undecided',motion:'undecided'},history).comparisons
    if (matches.some(m=>m.structural.length<2)) continue
    const ready=assets.includes(needs)
    const distance=matches.reduce((n,m)=>Math.min(n,m.structural.length),4)
    pool.push({goal,needs,ready,shape,concept,distance,tie:randomInt(1000000)})
  }
  const selected=[]
  while (selected.length<6 && pool.length) {
    const score=c=>10*Number(c.ready)+c.distance-goals.indexOf(c.goal)+
      2*Number(!selected.some(x=>x.goal===c.goal))+Number(!selected.some(x=>x.needs===c.needs))
    pool.sort((a,b)=>score(b)-score(a)||a.tie-b.tie)
    const {tie,...next}=pool.shift()
    selected.push(next)
  }
  return {directions:selected,historyRows:history.filter(h=>h.idea===idea).length}
}

function main([mode,file,input]) {
  if (mode==='ideas') {
    console.log(JSON.stringify(ideas(JSON.parse(readFileSync(input,'utf8')),readHistory(file)),null,2))
    return
  }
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
