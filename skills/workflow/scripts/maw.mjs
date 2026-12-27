// MAW coordinator. No command strings, automatic installs or automatic UI writes.
import {spawnSync} from 'node:child_process'
import {readFileSync} from 'node:fs'
import {isAbsolute} from 'node:path'
import {pathToFileURL} from 'node:url'

const id = x => typeof x==='string' && /^[A-Za-z0-9_][A-Za-z0-9_-]{0,63}$/.test(x)
function need(ok,reason){ if(!ok) throw Error(reason) }

export function schedule({candidate,tasks,results=[]},parallel=false) {
  need(typeof candidate==='string' && candidate.trim() && Array.isArray(tasks) && tasks.length,'Missing candidate or tasks')
  const byId=new Map(), passed=new Set(), blocked=[], waves=[]
  for(const t of tasks){
    need(id(t.id)&&id(t.owner)&&!byId.has(t.id),'Bad or duplicate task')
    need(Array.isArray(t.after)&&Array.isArray(t.locks)&&t.locks.every(id)&&typeof t.check==='string'&&t.check.trim(),'Missing dependencies, locks or check')
    byId.set(t.id,t)
  }
  for(const t of tasks) need(t.after.every(k=>byId.has(k)),'Unknown dependency')
  const todo=new Set(byId.keys())
  while(todo.size){
    const busy=new Set(), wave=[]
    for(const k of todo){
      const t=byId.get(k)
      const locks=['owner:'+t.owner,...t.locks]
      if(t.after.some(a=>todo.has(a))||locks.some(x=>busy.has(x))) continue
      wave.push(k)
      locks.forEach(x=>busy.add(x))
      if(!parallel) break
    }
    need(wave.length,'Dependency cycle')
    waves.push(wave)
    wave.forEach(k=>todo.delete(k))
  }
  const seen=new Set()
  for(const r of results){
    if(r.candidate!==candidate) continue
    need(byId.has(r.id)&&!seen.has(r.id),'Unknown or duplicate result')
    seen.add(r.id)
    if(r.status==='passed' && typeof r.evidence==='string' && r.evidence.trim()) passed.add(r.id)
    else blocked.push(r.id)
  }
  for(const k of passed) need(byId.get(k).after.every(a=>passed.has(a)),'Missing prerequisite evidence')
  const ready=[], busy=new Set()
  for(const t of tasks){
    const locks=['owner:'+t.owner,...t.locks]
    if(seen.has(t.id)||!t.after.every(a=>passed.has(a))||locks.some(x=>busy.has(x))) continue
    ready.push(t.id)
    locks.forEach(x=>busy.add(x))
    if(!parallel) break
  }
  return {candidate,waves,ready,blocked,allEvidenceReported:passed.size===tasks.length}
}

function invoke(args){
  const bin=process.env.MAW_DESKTOP_BIN || 'agent-desktop'
  need(bin==='agent-desktop'||isAbsolute(bin),'Set MAW_DESKTOP_BIN to a trusted absolute native executable')
  const proc=spawnSync(bin,args,{encoding:'utf8',timeout:15000,maxBuffer:4*1024*1024,shell:false,windowsHide:true})
  need(!proc.error,'Desktop executable unavailable, timeout or output limit')
  let reply
  try { reply=JSON.parse(proc.stdout) } catch { throw Error('Invalid desktop response') }
  need(proc.status===0 && reply.ok===true,'Desktop command failed. Observe state before any retry.')
  return reply.data
}

export function desktop([op,session,agent,windowId,...extra],run=invoke){
  need(['status','snapshot','start','end'].includes(op)&&!extra.length,'Unsupported operation')
  if(op==='snapshot') need(id(session)&&id(agent)&&typeof windowId==='string'&&/^[a-zA-Z0-9][a-zA-Z0-9:._-]{0,127}$/.test(windowId),'Supply session, agent and window ID')
  else if(op==='end') need(id(session)&&agent===undefined,'Supply owned session ID')
  else need(session===undefined,'Unexpected arguments')
  const info=run(['status'])
  const status={version:info.version,platform:info.platform,privacy:info.state_root_privacy?.ok===true,
    accessibility:info.permissions?.accessibility?.state,window:info.supported_surfaces?.includes('window')===true}
  status.ready=status.version==='1.4.1'&&status.privacy&&status.window&&['granted','not_required'].includes(status.accessibility)
  if(op==='status') return status
  need(status.ready,'Desktop preflight blocked')
  if(op==='start') return run(['session','start','--no-trace'])
  if(op==='end') return run(['session','end',session])
  return run(['snapshot','--session',session,'--agent-id',agent,'--window-id',windowId,'-i'])
}

if(process.argv[1] && pathToFileURL(process.argv[1]).href===import.meta.url){
  try{
    const args=process.argv.slice(2)
    const out=args[0]==='plan' ? schedule(JSON.parse(readFileSync(args[1],'utf8')),args[2]==='--parallel') : desktop(args)
    console.log(JSON.stringify(out,null,2))
    if(out.ready===false || out.blocked?.length) process.exitCode=2
  }catch(e){console.error(e.message); process.exitCode=1}
}
