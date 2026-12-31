#!/usr/bin/env python3
"""Wabbit Quest local browser player. Requires only the matching Game43 engine.
Game43 viewer revision 43.0: report centre, companion decisions and authored field notes.
All geometry is a display projection of formal engine traces, not a proof.
Never run two processes against the same journal at once.
"""
import argparse, json, math, os, secrets, sys
from pathlib import Path
from http.server import HTTPServer, BaseHTTPRequestHandler
from concurrent.futures import ThreadPoolExecutor
import time
import EIE43_Recall_Core as core


def amount(q):
    return (-1 if q[3] else 1) * len(q[1]) / len(q[2])


def point(st):
    rays, heading = st
    x=y=0.0
    for ray, v in rays:
        angle=amount(ray)*math.pi/2
        x+=math.cos(angle)*amount(v); y+=math.sin(angle)*amount(v)
    return [x,y,amount(heading)]


def snapshot(e, start=None, reply=''):
    status=e.game_status(); n=len(e.proofs)
    # Bounded viewer. All traces remain in the engine journal.
    if start is None: start=max(0,n-2000)
    candidates=[i for i in range(max(start,n-4500),n) if e.proofs[i][2][0]=='P']
    player=[i for i in candidates if e.proofs[i][1] in core.GAME_IDS.values()]
    peer=[i for i in candidates if e.proofs[i][1] not in core.GAME_IDS.values()]
    chosen=sorted(set(peer[-250:]+player[-100:]))
    status.update(summary=e.summary(),terms=len(e.terms),proofs=n,wabbits=len(e.wabbits),slots=len(e.capacity),
                  pending=len(e.queue)-e.qhead+len(e.streams)-e.streamhead,api_available=bool(os.environ.get('OPENAI_API_KEY','').strip()),reply=reply,
                  paths=[{'id':i,'owner':e.proofs[i][1],'trace':[point(s) for s in e.proofs[i][6]]} for i in chosen],
                  symbolic=[{'id':i,'op':e.proofs[i][2][0],'inputs':list(e.proofs[i][2][1]),'output':e.ids[e.proofs[i][5]],'owner':e.proofs[i][1]} for i in range(max(0,n-80),n) if e.proofs[i][2][0]!='P'],
                  positions={a:point(e.wabbits[w]['state']) for a,w in core.GAME_IDS.items() if w in e.wabbits},
                  visual_note='Latest bounded window of genuine witnesses; formal-ray display projection, not Euclidean proof.')
    return status

PAGE=r'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Wabbit Quest / EIE Research43</title><style>
:root{color-scheme:dark;--bg:#071310;--panel:#0b1d17;--border:#234a38;--green:#81efa6;--violet:#d3a4ff;--muted:#a1bcae;--gold:#f2d783}*{box-sizing:border-box}body{margin:0;background:var(--bg);color:#dcf3e5;font:15px system-ui,sans-serif}header,main{max-width:1350px;margin:auto;padding:16px}header{display:flex;justify-content:space-between;align-items:center;gap:10px;flex-wrap:wrap}h1{font-size:24px;margin:0;color:var(--green)}h2{font-size:17px;margin:0 0 8px}p{margin:6px 0;line-height:1.5}.eyebrow{font:11px monospace;letter-spacing:2px;color:var(--muted)}.grid{display:grid;grid-template-columns:minmax(0,2fr) minmax(290px,1fr);gap:12px}.panel{border:1px solid var(--border);background:var(--panel);border-radius:12px;padding:12px;min-width:0}.stats{display:grid;grid-template-columns:repeat(4,1fr);gap:7px;margin-bottom:12px}.stat{padding:10px;border:1px solid var(--border);border-radius:8px;color:var(--muted);font-size:12px}.stat strong{display:block;font: bold 23px monospace;color:var(--green)}canvas{width:100%;height:420px;display:block;background:#06100d;border:1px solid var(--border);border-radius:8px;touch-action:none}#symbol{height:160px;margin-top:8px}.row{display:flex;gap:8px;flex-wrap:wrap;align-items:center}.choices{display:grid;grid-template-columns:1fr 1fr;gap:7px}button,input,select{font:inherit;border:1px solid #38664b;border-radius:7px;background:#10271d;color:#e4f4e8;padding:10px;min-width:0}button{cursor:pointer;text-align:left}button:hover{border-color:var(--green)}button:disabled{opacity:.45;cursor:wait}button.primary{background:#92eca8;color:#082113;font-weight:bold;border:0}button.llm{border-color:#8661ad;color:var(--violet)}.choice small{display:block;color:var(--muted);font:11px monospace;margin-top:4px;overflow-wrap:anywhere}.choice{overflow-wrap:anywhere}.human{color:var(--green)}.llmtext{color:var(--violet)}.player{padding:8px 0;border-bottom:1px solid var(--border);font-size:13px;overflow-wrap:anywhere}.muted,small{color:var(--muted)}.log{max-height:215px;overflow:auto;font:12px monospace;white-space:pre-wrap;overflow-wrap:anywhere}.error{color:#ffb7a5}details{margin:10px 0}summary{cursor:pointer;color:var(--gold)}#msg{min-height:24px}#custom{display:flex;gap:6px;margin-top:8px}#custom input{width:100%}#reply{max-height:340px;overflow:auto;font:14px system-ui,sans-serif;white-space:normal;overflow-wrap:anywhere;display:flex;flex-direction:column;gap:9px;padding:4px 1px}.chat-turn{border-bottom:1px solid var(--border);padding:0 0 9px}.chat-role{font-size:12px;font-weight:bold;margin:5px 0}.chat-content{white-space:pre-wrap;line-height:1.45;margin:0}.chat-meta{font-size:11px;color:var(--muted)}footer{font-size:12px;color:var(--muted)}@media(max-width:780px){.grid{grid-template-columns:1fr}.stats{grid-template-columns:repeat(2,1fr)}canvas{height:340px}header,main{padding:10px}.choices{grid-template-columns:1fr 1fr}}
</style></head><body><header><div><div class="eyebrow">EIE GENESIS // RESEARCH 43 · VIEW 43.0</div><h1>🐇 Wabbit Quest</h1><p class="muted">Explore. Execute. Share what you earn.</p></div><div class="row"><button id="start" class="primary">Enter at Z0</button><button id="wave" class="primary">Advance wave ▶</button><button id="plan" class="llm">Ask LLM Wabbit to plan</button></div></header><main><div class="stats"><div class="stat">Wave<strong id="w">0</strong></div><div class="stat">Witnesses<strong id="p">0</strong></div><div class="stat">Wabbits<strong id="b">0</strong></div><div class="stat">Shared slots<strong id="s">0</strong></div></div><div id="msg" role="status" aria-live="polite" class="muted"></div><div class="grid"><section class="panel"><div class="row" style="justify-content:space-between"><h2>Movement archive</h2><button id="replay">Replay trails</button></div><canvas id="map" aria-label="Animated formal-ray projection of executed movements"></canvas><p><span class="human">● You</span> &nbsp; <span class="llmtext">● LLM Wabbit</span> &nbsp; <span class="muted">● Other Wabbits</span></p><small>Bounded recent witness window. Non-cardinal rays are projected for display; this does not prove Euclidean shapes.</small><h2 style="margin-top:14px">Symbolic address space</h2><canvas id="symbol" aria-label="Recent term and witness relationships"></canvas><small>Recent proof-to-term links. Purple nodes represent actual published term IDs; lines represent recorded inputs and outputs, not geometric distances.</small></section><aside class="panel"><h2>Cooperative workspace</h2><div id="players"></div><details open><summary>How to play</summary><p>Enter at Z0, queue real actions within your earned choice window, optionally ask the LLM to choose its own, then advance one wave. Both Wabbits also explore automatically. A P-number is a witness; its T-number is the output term. Merge two programs, then execute the returned T-number with P. A deferred choice is not a discovery.</p></details><p id="capacity" class="muted"></p><h2>Choose your next moves</h2><div class="choices" id="choices"></div><form id="custom"><select id="op" aria-label="Operation"><option>P</option><option>M</option><option>X</option><option>C</option><option>K</option><option>E</option><option>R</option></select><input id="ids" placeholder="Term IDs e.g. 15 16" aria-label="Term IDs"><button>Queue</button></form><p id="queue" class="muted"></p><h2>Witness receipts</h2><div class="log" id="receipts"></div><h2 style="margin-top:12px">LLM companion</h2><form id="chatForm" class="row"><input id="chatText" maxlength="1800" placeholder="Ask your Wabbit…" aria-label="Companion message"><button class="llm">Talk</button></form><p id="connection" class="muted"></p><p class="muted" style="font-size:12px">Recent conversation · last 6 turns · local history</p><div id="reply" role="log" aria-live="polite" aria-label="Recent companion conversation"></div><small>Optional live API calls may incur charges. Local play is free of API calls.</small></aside></div><section class="panel" id="research37Controls"><h2>Research43 cooperative continuity</h2><p class="muted">Commands are queued in the core; advance waves to execute. No model or display supplies mathematical answers.</p><form id="research37Form"><input id="research37Input" placeholder="budget navigation 32 / move human T104" maxlength="160" autocomplete="off"><button type="submit">Queue research</button></form><button id="research37Home">Return my Wabbit to Z0</button> <button id="research37Auto">Auto-home on</button> <button id="research37AutoOff">Auto-home off</button><pre id="continuitySummary"></pre><details><summary>Full research data</summary><pre id="research37Status"></pre></details><p class="muted">budget navigation 32 · budget chunk 24 · compress on/off · move human T104 · build human T104 X:$ M:$ K:$ E:$ · rerun human 0 T104 · handoff human home (or P123/T123) · assist TICKET · resume/cancel move/build/assist JOB · objective workspace|compression|program|package|recovery on/off · goto human P123 · expand TBASE TCOUNT · cancel human. Use actual published IDs.</p></section><section class="panel" id="reportCentre" style="margin-top:12px"><h2>Research journal · readable reports</h2><p class="muted">Read, save locally or export a text report page. Choose a wave or page through older records. No extra API calls. Reports never change EIE proofs.</p><div class="row" id="reportTabs" role="group" aria-label="Report categories"><button data-kind="adventure">🐇 Adventure</button><button data-kind="conversation">💬 Conversation</button><button data-kind="research">🔬 Research</button><button data-kind="technical">⚙ Technical</button><button data-kind="companion">💜 LLM notebook</button></div><div class="row" style="margin-top:9px"><label for="reportWave">Wave</label><input id="reportWave" type="number" min="0" placeholder="All waves" style="width:110px"><button id="reportRead">Refresh</button><button id="reportSave">Save page</button><button id="reportExport">Export page TXT</button></div><div class="row" style="margin-top:7px"><button id="reportPrev">Newer</button><button id="reportNext">Older</button><small id="reportPage">Select a report</small></div><p id="reportMessage" role="status" class="muted"></p><pre id="reportText" tabindex="0" style="max-height:460px;overflow:auto;white-space:pre-wrap;overflow-wrap:anywhere;font:13px system-ui;line-height:1.55;background:#06100d;padding:10px;border-radius:8px">Choose a report to explore the recorded evidence.</pre></section><footer><p>Game43 · Viewer 43.0 • Python engine is the authority • Close other sessions using this same journal before playing.</p></footer><section class="panel"><h2>🚩 Tangent signposts and succession</h2><p class="muted">Research command field: mark JOB, claim SIGNPOST ACTOR, auto on/off. Exact checkpoint required.</p><h3>Wabbit Radar / structural frame experiments</h3><p>Prefix research commands with radar, e.g. radar status in terminal, radar scan human human TID here. Frame slots are supplied candidates, not spatial discoveries.</p><h3>Universal composition</h3><p>Use compose build human T16 X:$ M:$ or compose status in the research command field. Structural trials are separate from native movement witnesses.</p><h3>Universal reference recall</h3><p>Research field: recall use human TID, recall rotate JOB, recall auto on/off, recall budget N.</p><pre id="recallStatus" style="max-height:360px;overflow:auto"></pre><pre id="composeStatus" style="max-height:360px;overflow:auto"></pre><pre id="radarStatus"></pre><pre id="tangentStatus" style="white-space:pre-wrap;max-height:360px;overflow:auto"></pre></section></main><script>
const TOKEN='__TOKEN__';let state=null,busy=false,frame=0,animation=0;const $=id=>document.getElementById(id);const fmt=n=>Number(n).toLocaleString();
let pollTimer=0;
async function req(action,extra={}){if(busy&&action!=='status')return;busy=true;buttons();if(action!=='status')$('msg').textContent=action==='plan'||action==='chat'?'LLM investigating…':action==='wave'?'Executing ordinary EIE wave…':'Working locally…';$('msg').className='muted';try{let r=await fetch('/action',{method:'POST',headers:{'Content-Type':'application/json','X-Game-Token':TOKEN},body:JSON.stringify({action,...extra})});let v=await r.json();if(!r.ok)throw Error(v.error||'Action failed');state=v;render();busy=!!v.job; $('msg').textContent=v.error|| (busy?'Processing '+v.job.action+' · '+v.job.elapsed+'s · last committed snapshot':'Ready · '+state.summary);if(v.error)$('msg').className='error';}catch(e){$('msg').textContent=String(e.message)+' · reconnecting to local server';$('msg').className='error';busy=false;clearTimeout(pollTimer);pollTimer=setTimeout(()=>req('status'),2500);return;}finally{buttons();}clearTimeout(pollTimer);if(busy)pollTimer=setTimeout(()=>req('status'),1500);}
function buttons(){document.querySelectorAll('button,input,select').forEach(x=>x.disabled=busy);if(!state)return;if(!busy){$('start').disabled=!!state.players.human;$('wave').disabled=!state.players.human;$('plan').disabled=!state.players.llm||!state.api_available||!!state.blocked;for(const x of $('chatForm').querySelectorAll('button,input'))x.disabled=!state.players.llm||!state.api_available||!!state.blocked;if(state.blocked){for(const x of document.querySelectorAll('button,input,select'))x.disabled=true;$('replay').disabled=false;reportControls();return;}for(const x of $('choices').querySelectorAll('button'))x.disabled=!state.players.human;for(const x of $('custom').querySelectorAll('button,input,select'))x.disabled=!state.players.human;}reportControls();}
function renderContinuity(){const c=state.research37?.continuity||{};const lines=['Host work budgets: '+Object.entries(c.budgets||{}).map(([k,v])=>k+' '+v).join(' | '),'Witnessed movement compression: '+(c.compression?'on':'off'),'Native archive recalls: '+(c.recall_count||0)];for(const j of c.movement_jobs||[])lines.push('Movement #'+j.id+' · '+j.owner+' · T'+j.term+' · '+j.cursor+'/'+j.total+' actions · '+j.state+' · executed '+j.executed_actions+(j.reason?' · '+j.reason:''));for(const j of c.construction_jobs||[])lines.push('Construction #'+j.id+' · '+j.owner+' · '+j.cursor+'/'+j.recipe.length+' stages · '+j.state+' · T'+j.term+' · helpers '+j.helpers.join(', ')+(j.reason?' · '+j.reason:''));for(const j of c.assistance_jobs||[])lines.push('Help #'+j.id+' · ticket '+j.ticket+' · '+j.owner+' · '+j.state+(j.helper?' · helper '+j.helper:'')+(j.reason?' · '+j.reason:''));for(const h of c.handoffs||[])lines.push('Relief · '+h.owner+' · '+h.state+' · checkpoint '+h.checkpoint+' · destination '+h.target+(h.relief?' · successor '+h.relief:' · waiting for birth'));for(const [w,j] of Object.entries(c.navigation_plans||{}))lines.push('Navigation '+w+' · '+j.cursor+'/'+j.total+' segments · '+j.target);$('continuitySummary').textContent=lines.join('\n');}
function render(){renderContinuity();const t=state.research37?.continuity?.tangents||{}; $('tangentStatus').textContent=JSON.stringify(t,null,2);$('recallStatus').textContent=JSON.stringify(state.research37?.recall||{},null,2);$('composeStatus').textContent=JSON.stringify(state.research37?.composition||{},null,2);$('radarStatus').textContent=JSON.stringify(state.research37?.radar||{},null,2);$('research37Status').textContent=JSON.stringify(state.research37||{},null,2);for(const [id,v] of [['w',state.wave],['p',state.proofs],['b',state.wabbits],['s',state.slots]])$(id).textContent=fmt(v);$('players').replaceChildren();for(const a of ['human','llm']){let w=state.players[a];let div=document.createElement('div');div.className='player '+(a==='human'?'human':'llmtext');div.textContent=w?(a==='human'?'🐇 You':'🐇 LLM')+' · '+w.id+' | '+w.state+' | '+w.owned_witnesses+' owned witnesses | capacity '+w.owner_capacity:(a==='human'?'You':'LLM')+' — not born yet';$('players').append(div);}if(!state.api_available){let x=document.createElement('p');x.className='muted';x.textContent='LLM slot uses ordinary engine scheduling until you enable the API key.';$('players').append(x);}
$('capacity').textContent='Choice window: '+state.queue_limit+' per player · Pending offers: '+fmt(state.pending)+' · Cooperative program witnesses: '+fmt(state.cooperative_witnesses)+' / '+fmt(state.cooperative_attempts)+' · Unresolved recovery tickets: '+fmt(state.recovery_pending);$('connection').textContent=state.api_state||'No key configured';$('choices').replaceChildren();for(let c of state.choices){let b=document.createElement('button');b.className='choice';b.textContent=c.choice+'. '+c.title;let small=document.createElement('small');small.textContent=c.op+' '+c.terms.map(t=>'T'+t).join(' · ');b.append(small);b.onclick=()=>req('choose',{op:c.op,ids:c.terms});$('choices').append(b);}
$('queue').textContent='Queued: '+(state.queue.map(r=>r[0]+': '+r[1][0]+' '+r[1][1].map(x=>'T'+x).join(',')).join(' | ')||'none');$('receipts').textContent=state.recent_receipts.map(r=>`W${r.wave} ${r.actor} · ${r.outcome}${r.proof===null?'':' P'+r.proof+' → T'+r.output_term+' '+r.output_label}\n${r.start} → ${r.end}`).join('\n\n')||'No player choices executed yet.';renderDialogue(); if(!state.job){drawSymbol();replay();}buttons();}
let renderedDialogue=null;
function renderDialogue(){
    const panel=$('reply'),rows=Array.isArray(state.dialogue)?state.dialogue:[],note=state.dialogue_note||'',key=JSON.stringify([rows,note,state.unlogged_reply||'']);
    if(key===renderedDialogue)return;
    const follow=renderedDialogue===null||panel.scrollHeight-panel.scrollTop-panel.clientHeight<40;
    renderedDialogue=key;panel.replaceChildren();
    function text(parent,tag,cls,value){const el=document.createElement(tag);el.className=cls;el.textContent=value;parent.append(el);}
    for(const r of rows){
        const turn=document.createElement('div');turn.className='chat-turn';
        text(turn,'div','chat-meta','Wave '+r.wave+(r.retry?' · retry':''));
        text(turn,'div','chat-role human','🐇 You');text(turn,'p','chat-content',r.user);
        const live=r.state==='delivered';text(turn,'div','chat-role '+(live?'llmtext':'muted'),live?'🐇 LLM Wabbit':'Local EIE note · no confirmed LLM reply');
        text(turn,'p','chat-content',r.reply);panel.append(turn);
    }
    if(!rows.length&&!state.unlogged_reply)text(panel,'p','muted','No conversation yet. Ask your companion a question or request a plan.');
    if(note)text(panel,'p','muted',note);
    if(state.unlogged_reply){const turn=document.createElement('div');turn.className='chat-turn';text(turn,'div','chat-role muted','Latest response · not found in saved history');text(turn,'p','chat-content',state.unlogged_reply);panel.append(turn);}
    if(follow)panel.scrollTop=panel.scrollHeight;
}
function surface(id){let c=$(id),dpr=Math.min(devicePixelRatio||1,2),w=Math.max(1,c.clientWidth),h=Math.max(1,c.clientHeight);c.width=w*dpr;c.height=h*dpr;let ctx=c.getContext('2d');ctx.scale(dpr,dpr);return [ctx,w,h];}
function replay(){cancelAnimationFrame(animation);let begin=performance.now();function tick(t){if(!state)return;let part=Math.min(1,(t-begin)/1700);drawMap(part);if(part<1)animation=requestAnimationFrame(tick);}animation=requestAnimationFrame(tick);}
function drawMap(part){let [c,w,h]=surface('map');let points=state.paths.flatMap(p=>p.trace).concat(Object.values(state.positions));let max=1;for(let p of points)max=Math.max(max,Math.abs(p[0]),Math.abs(p[1]));let scale=Math.max(0.000001,Math.min(42,(Math.min(w,h)*.45)/max));let xy=p=>[w/2+p[0]*scale,h/2-p[1]*scale];c.strokeStyle='#123426';c.lineWidth=1;let grid=Math.max(18,scale);for(let x=w/2%grid;x<w;x+=grid){c.beginPath();c.moveTo(x,0);c.lineTo(x,h);c.stroke();}for(let y=h/2%grid;y<h;y+=grid){c.beginPath();c.moveTo(0,y);c.lineTo(w,y);c.stroke();}c.strokeStyle='#377854';c.beginPath();c.moveTo(w/2,0);c.lineTo(w/2,h);c.moveTo(0,h/2);c.lineTo(w,h/2);c.stroke();c.fillStyle='#7ad39b';c.font='12px monospace';c.fillText('Z0',w/2+5,h/2-7);let count=Math.ceil(state.paths.length*part);for(let p of state.paths.slice(0,count)){let color=p.owner==='player.human'?'#85f0ac':p.owner==='player.llm'?'#d3a4ff':'#398a74';c.strokeStyle=color;c.globalAlpha=p.owner.startsWith('player.')?.95:.35;c.lineWidth=p.owner.startsWith('player.')?2:1;c.beginPath();p.trace.forEach((v,i)=>{let [x,y]=xy(v);i?c.lineTo(x,y):c.moveTo(x,y);});c.stroke();let [x,y]=xy(p.trace[p.trace.length-1]);c.fillStyle=color;c.beginPath();c.arc(x,y,2.5,0,7);c.fill();}c.globalAlpha=1;for(let [a,finalPos] of Object.entries(state.positions)){let pos=finalPos;let trails=state.paths.filter(p=>p.owner==='player.'+a);if(part<1&&trails.length){let progress=part*trails.length;let path=trails[Math.min(trails.length-1,Math.floor(progress))].trace;let f=(progress-Math.floor(progress))*Math.max(0,path.length-1);let i=Math.floor(f),j=Math.min(i+1,path.length-1),t=f-i;let A=path[i],B=path[j];pos=[A[0]+(B[0]-A[0])*t,A[1]+(B[1]-A[1])*t,A[2]+(B[2]-A[2])*t];}let [x,y]=xy(pos);c.font='18px system-ui';c.fillText('🐇',x-10,y-5);c.strokeStyle=a==='human'?'#85f0ac':'#d3a4ff';c.beginPath();c.arc(x,y,8,0,7);c.stroke();let ang=pos[2]*Math.PI/2;c.beginPath();c.moveTo(x,y);c.lineTo(x+13*Math.cos(ang),y-13*Math.sin(ang));c.stroke();}}
function drawSymbol(){if(!state)return;let [c,w,h]=surface('symbol'),ids=[...new Set(state.symbolic.flatMap(p=>[...p.inputs,p.output]))],nodes=new Map();ids.forEach((id,i)=>{let angle=i*2.399963,r=Math.sqrt((i+1)/(ids.length||1));nodes.set(id,[w/2+Math.cos(angle)*w*.44*r,h/2+Math.sin(angle)*h*.43*r]);});c.strokeStyle='#724995';c.globalAlpha=.28;for(let p of state.symbolic){let target=nodes.get(p.output);for(let id of p.inputs){let start=nodes.get(id);c.beginPath();c.moveTo(...start);c.lineTo(...target);c.stroke();}}c.globalAlpha=1;c.fillStyle='#d3a4ff';for(let p of nodes.values()){c.beginPath();c.arc(...p,2.2,0,7);c.fill();}c.fillStyle='#c6a5dc';c.font='11px monospace';c.fillText(ids.length+' displayed term IDs',8,14);}
$('chatForm').onsubmit=e=>{e.preventDefault();let message=$('chatText').value.trim();if(message){$('chatText').value='';req('chat',{message});}};$('start').onclick=()=>req('start');$('wave').onclick=()=>req('wave');$('plan').onclick=()=>req('plan');$('replay').onclick=replay;$('custom').onsubmit=e=>{e.preventDefault();let ids=$('ids').value.trim().split(/[ ,]+/).map(x=>Number(x.replace(/^T/i,'')));if(!ids.length||ids.some(x=>!Number.isInteger(x)||x<0)||!$('ids').value.trim()){$('msg').textContent='Enter existing numeric term IDs.';return;}req('choose',{op:$('op').value,ids});};addEventListener('resize',()=>{if(state){drawMap(1);drawSymbol();}});
let reportKind='adventure',reportOffset=0,reportBusy=false,reportView=null;
function reportControls(){for(const el of $('reportCentre').querySelectorAll('button,input'))el.disabled=busy||reportBusy; if(!busy&&!reportBusy){$('reportPrev').disabled=reportOffset===0;$('reportNext').disabled=!reportView||reportOffset+reportView.page_size>=reportView.total;} for(const el of $('reportTabs').querySelectorAll('button')){el.setAttribute('aria-pressed',String(el.dataset.kind===reportKind));el.style.borderColor=el.dataset.kind===reportKind?'var(--green)':'';}}
async function reportRequest(mode='read'){if(busy||reportBusy)return;reportBusy=true;reportControls();$('reportMessage').textContent='Reading committed records…';try{const raw=$('reportWave').value.trim(),wave=raw===''?null:Number(raw);let res=await fetch('/action',{method:'POST',headers:{'Content-Type':'application/json','X-Game-Token':TOKEN},body:JSON.stringify({action:'report',kind:reportKind,wave,offset:reportOffset,save:mode==='save'})});let v=await res.json();if(!res.ok)throw Error(v.error||'Report failed');reportView=v;$('reportText').textContent=v.text;$('reportPage').textContent='Records '+(v.total?Math.min(v.offset+1,v.total):0)+'–'+Math.min(v.offset+v.page_size,v.total)+' of '+v.total;$('reportMessage').textContent=v.saved?'Saved: '+v.saved:'Report ready · snapshot at generation time';if(mode==='export'){const url=URL.createObjectURL(new Blob([v.text],{type:'text/plain;charset=utf-8'}));const a=document.createElement('a');a.href=url;a.download=v.filename;document.body.append(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(url),5000);$('reportMessage').textContent='Export requested: '+v.filename;}}catch(err){$('reportMessage').textContent=String(err.message);}finally{reportBusy=false;reportControls();}}
for(const el of $('reportTabs').querySelectorAll('button'))el.onclick=()=>{reportKind=el.dataset.kind;reportOffset=0;reportView=null;reportRequest();};$('reportWave').onchange=()=>{reportOffset=0;reportView=null;reportRequest();};$('reportRead').onclick=()=>{reportOffset=0;reportRequest();};$('reportSave').onclick=()=>reportRequest('save');$('reportExport').onclick=()=>reportRequest('export');$('reportPrev').onclick=()=>{reportOffset=Math.max(0,reportOffset-40);reportRequest();};$('reportNext').onclick=()=>{reportOffset+=40;reportRequest();};reportControls();
$('research37Form').onsubmit=e=>{e.preventDefault();const command=$('research37Input').value.trim();if(command)req('research37',{command});};$('research37Home').onclick=()=>req('research37',{command:'home human'});$('research37Auto').onclick=()=>req('research37',{command:'auto human on'});$('research37AutoOff').onclick=()=>req('research37',{command:'auto human off'});req('status');</script></body></html>'''

# Reporting is a read-only view of the committed engine plus local sidecars.
# No reports, model explanations or host statistics enter the proof archive.
from EIE43_Recall_Core import ReportBridge, Reports, safe_text, REPORT_KINDS


class GameSession:
    def __init__(self, archive):
        self.archive=str(archive)
        print('Loading journal by deterministic replay:',self.archive,flush=True)
        self.e=core.GameGenesis.load(self.archive,progress=True)
        self.bridge=ReportBridge(self.e,self.archive)
        self.report_warning=''; self.reports=Reports(self)
        self.last_reply=''; self.api_state='Key present; not tested' if os.environ.get('OPENAI_API_KEY','').strip() else 'Offline; no key'
        try:
            rows=self.bridge._dialogue('',0,1)['rows']
            if rows: self.last_reply=rows[0].get('reply','')
        except (ValueError,OSError,KeyError,TypeError): pass
        self.executor=ThreadPoolExecutor(max_workers=1,thread_name_prefix='EIE-worker')
        self.future=None; self.job=None; self.blocked=False; self.error=''
        self.cached=self.make_snapshot()
        print('Journal ready:',self.e.summary(),flush=True)
        self.reports.event('journal_ready',wave=self.e.wave,summary=self.e.summary(),api_state=self.api_state)
    def recent_dialogue(self):
        # The bridge returns newest first, scoped to the active research project.
        # This is display-only; never put conversation into the proof archive.
        redact=core.HistoricalSources.redact
        note=''
        try:
            raw=self.bridge._dialogue('',0,6)['rows']
        except (OSError,ValueError,KeyError,TypeError):
            raw=[]; note='Saved dialogue could not be read.'
        rows=[]
        prefix='You are the cooperative Wabbit companion. Use game_status, continuity_status, tangent_status, radar_status and archive tools for facts; use continuity_request for persistent jobs and tangent_claim only at the exact checkpoint; if asked to plan, use existing terms and game_queue_batch. User advances the wave. For research or gameplay decisions, give a concise public strategy note with evidence, selected actions, purpose, uncertainty and next step. User says: '
        plan='You control player.llm. Inspect game_status and its queue_limit. Use game_queue_batch for ordered actions if useful. No invented terms or predicted results. Explain your strategy; user advances the wave. Give a short public decision note: objective, evidence consulted (T/P IDs where available), why each selected action is useful, expected test and next step. Distinguish intentions from verified results.'
        for r in reversed(raw):
            user=redact(str(r.get('user','')))
            if user.startswith('You are the cooperative Wabbit companion.') and 'User says: ' in user: user=user.split('User says: ',1)[1]
            elif user.startswith('You are the cooperative Wabbit companion. Use game_status, continuity_status, tangent_status, radar_status and archive tools for facts; use continuity_request for persistent jobs and tangent_claim only at the exact checkpoint; if asked to plan, use existing terms and game_queue_batch. User advances the wave. User says: '): user=user.split('User says: ',1)[1]
            elif user==plan or user.startswith('You control player.llm. Inspect game_status and its queue_limit.'): user='Ask LLM Wabbit to plan'
            rows.append({'user':user,'reply':redact(str(r.get('reply',''))),'wave':r.get('wave','?'),'state':r.get('state'),'retry':bool(r.get('retry'))})
        latest=redact(str(self.last_reply or ''))
        unlogged=latest if latest and (not rows or rows[-1]['reply']!=latest) else ''
        return rows,note,unlogged
    def make_snapshot(self,start=None):
        rows,note,unlogged=self.recent_dialogue()
        v=snapshot(self.e,start,''); v.setdefault('research37',self.e.research_status()); v.update(api_state=self.api_state,blocked=self.blocked,error=self.error,job=None,dialogue=rows,dialogue_note=note,unlogged_reply=unlogged)
        return v
    def collect(self):
        if self.future is None or not self.future.done(): return
        try: self.cached=self.future.result()
        except Exception as exc:
            self.error=core.HistoricalSources.redact(str(exc))[:400]
            # A failed wave may have partly changed in-memory state. Do not write
            # that state back or allow additional mutations; retain last checkpoint.
            self.blocked=True
            self.reports.event('job_failed',wave=self.cached['wave'],error=self.error,action=self.job[0] if self.job else None)
            print('Job failed; last committed journal retained:',type(exc).__name__,self.error,flush=True)
            self.cached={**self.cached,'blocked':True,'error':self.error,'job':None}
        finally: self.future=None; self.job=None
    def act(self,payload):
        self.collect(); action=payload.get('action')
        if action=='report': return self.reports.action(payload)
        if action=='status':
            v=dict(self.cached)
            if self.job: v['job']={'action':self.job[0],'elapsed':int(time.monotonic()-self.job[1])}
            return v
        if self.blocked: raise ValueError('Restart from the last committed journal before further work.')
        if self.future is not None: raise ValueError('A job is already running; use status to reconnect.')
        if action in ('wave','plan','chat'):
            if self.e.game_birth_wave is None: raise ValueError('Enter at Z0 first.')
            if action in ('plan','chat') and not os.environ.get('OPENAI_API_KEY','').strip(): raise ValueError('No API key. Restart with --key.')
            if action=='chat':
                msg=payload.get('message')
                if not isinstance(msg,str) or not msg.strip() or len(msg)>1800: raise ValueError('Enter a companion message of 1–1800 characters.')
                if core.HistoricalSources.redact(msg)!=msg: raise ValueError('Do not put credentials into chat.')
            self.error=''; self.job=(action,time.monotonic()); self.future=self.executor.submit(self.perform,dict(payload))
            return {**self.cached,'error':'','job':{'action':action,'elapsed':0}}
        self.cached=self.perform(payload); return self.cached
    def close(self):
        self.executor.shutdown(wait=True); self.collect()
        # Successful commands save individually. Never save a partial failed wave.
        if not self.blocked: self.e.save(self.archive)
    def perform(self, payload):
        e=self.e; action=payload.get('action'); start=None; started=time.monotonic()
        if action=='start': e.request('@game start'); e.save(self.archive)
        elif action=='choose':
            ids=payload.get('ids'); op=payload.get('op')
            if not isinstance(ids,list) or not 1<=len(ids)<=2 or any(type(i)is not int for i in ids) or op not in ('P','C','X','M','K','E','R'): raise ValueError('Select a valid operation and term IDs.')
            e.request('@game queue human '+op+' '+' '.join(map(str,ids))); e.save(self.archive)
        elif action=='research37':
            command=payload.get('command');
            if not isinstance(command,str) or not 1<=len(command)<=160: raise ValueError('Invalid research command')
            if command in ('compose status','compose help','recall status','recall help'):
                return self.make_snapshot()
            e.request(('@r43 ' if command.startswith('recall ') else '@r42 ' if command.startswith('compose ') else '@r40 ' if command.startswith('radar ') else '@r39 ' if command.split()[0] in ('mark','claim') or command.startswith('auto on') or command.startswith('auto off') else '@r38 ' if command.split()[0] in ('budget','compress','move','build','rerun','assist','handoff') or (command.split()[0] in ('resume','cancel') and len(command.split())==3) else '@r37 ')+(command[7:] if command.startswith('recall ') else command[8:] if command.startswith('compose ') else command[6:] if command.startswith('radar ') else command)); e.save(self.archive)
        elif action=='wave':
            if e.game_birth_wave is None: raise ValueError('Enter at Z0 first.')
            start=len(e.proofs); print('Starting wave',e.wave+1,flush=True); e.run(); e.save(self.archive); print('Committed',e.summary(),flush=True)
        elif action in ('plan','chat'):
            if e.game_birth_wave is None: raise ValueError('Enter at Z0 first.')
            if not os.environ.get('OPENAI_API_KEY','').strip(): raise ValueError('No API key. Restart with --key or an existing environment key.')
            self.bridge.game_planning=True
            prompt=('You control player.llm. Inspect game_status and its queue_limit. Use game_queue_batch for ordered actions if useful. No invented terms or predicted results. Explain your strategy; user advances the wave. Give a short public decision note: objective, evidence consulted (T/P IDs where available), why each selected action is useful, expected test and next step. Distinguish intentions from verified results.' if action=='plan' else 'You are the cooperative Wabbit companion. Use game_status, continuity_status, tangent_status, radar_status and archive tools for facts; use continuity_request for persistent jobs and tangent_claim only at the exact checkpoint; if asked to plan, use existing terms and game_queue_batch. User advances the wave. For research or gameplay decisions, give a concise public strategy note with evidence, selected actions, purpose, uncertainty and next step. User says: '+payload['message'])
            # Public notes are authored at decision time, not extracted from private reasoning.
            instruction='Keep a field notebook: every queued action needs its own short decision_note (up to 160 characters). Use field_note when useful for observations, hypotheses, revisions, friendly teamwork comments or next experiments. Be candid and playful but respectful; distinguish conjecture from witnessed results. Avoid invented feelings or facts, and do not disclose private reasoning. '
            if action=='chat': prompt=prompt.replace('User says: ',instruction+'User says: ',1)
            else: prompt+=' '+instruction
            try:
                self.last_reply=self.bridge.chat(prompt,True)
                self.api_state='Live reply received' if self.bridge.receipt.get('state')=='delivered' else 'No confirmed live reply; see research note'
            finally: self.bridge.game_planning=False
        elif action!='status': raise ValueError('Unknown game action.')
        fields={'wave':e.wave,'action':action,'elapsed_seconds':round(time.monotonic()-started,3),'summary':e.summary()}
        if action in ('chat','plan'): fields['api_receipt']=self.bridge.receipt
        self.reports.event('action_completed',**fields)
        return self.make_snapshot(start)


def serve(session,port):
    token=secrets.token_hex(24); host=f'127.0.0.1:{port}'
    class Handler(BaseHTTPRequestHandler):
        def log_message(self,*args): pass
        def send(self,code,content,kind):
            try:
                self.send_response(code); self.send_header('Content-Type',kind); self.send_header('Content-Length',str(len(content))); self.send_header('Cache-Control','no-store'); self.send_header('X-Content-Type-Options','nosniff'); self.send_header('Content-Security-Policy',"default-src 'none'; script-src 'unsafe-inline'; style-src 'unsafe-inline'; connect-src 'self'; img-src 'self'; frame-ancestors 'none'; base-uri 'none'"); self.end_headers(); self.wfile.write(content)
            except (BrokenPipeError,ConnectionResetError,ConnectionAbortedError):
                print('Browser disconnected; completed engine work retained.',flush=True)
                session.reports.event('browser_disconnected',wave=session.cached['wave'])
        def answer(self,code,obj): self.send(code,json.dumps(obj,ensure_ascii=False).encode(),'application/json; charset=utf-8')
        def do_GET(self):
            if self.headers.get('Host')!=host or self.path!='/': self.answer(404,{'error':'Local game page only'}); return
            self.send(200,PAGE.replace('__TOKEN__',token).encode(),'text/html; charset=utf-8')
        def do_POST(self):
            if self.headers.get('Host')!=host or self.path!='/action' or not secrets.compare_digest(self.headers.get('X-Game-Token',''),token) or self.headers.get('Origin','http://'+host)!='http://'+host:
                self.answer(403,{'error':'Local game authorization required'}); return
            try:
                size=int(self.headers.get('Content-Length','0'))
                if not 0<size<=4096: raise ValueError('Invalid request size')
                payload=json.loads(self.rfile.read(size)); self.answer(200,session.act(payload))
            except (ValueError,TypeError,KeyError,IndexError,RuntimeError,OSError) as e:
                session.reports.event('request_error',wave=session.cached['wave'],error=safe_text(e)[:400]); self.answer(400,{'error':safe_text(e)[:400]})
    server=HTTPServer(('127.0.0.1',port),Handler)
    print('Wabbit Quest browser: http://'+host,flush=True); print('Keep Termux open. Ctrl+C stops the server. Do not run the terminal engine on this same journal concurrently.',flush=True)
    try: server.serve_forever()
    except KeyboardInterrupt: pass
    finally: server.server_close(); session.close()

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__); p.add_argument('--port',type=int,default=8765); p.add_argument('--archive',default=str(Path(__file__).resolve().parent/core.ARCHIVE)); p.add_argument('--key',action='store_true',help='Prompt for a hidden API key, optional'); a=p.parse_args()
    if a.key: core.local_api_key()
    serve(GameSession(a.archive),a.port)
