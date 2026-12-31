#!/usr/bin/env python3
"""Wabbit Quest local browser player. Requires only the matching Game35 engine.
All geometry is a display projection of formal engine traces, not a proof.
Never run two processes against the same journal at once.
"""
import argparse, json, math, os, secrets, sys
from pathlib import Path
from http.server import HTTPServer, BaseHTTPRequestHandler
import EIE36_LLM_Game35 as core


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

PAGE=r'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Wabbit Quest / EIE Research35</title><style>
:root{color-scheme:dark;--bg:#071310;--panel:#0b1d17;--border:#234a38;--green:#81efa6;--violet:#d3a4ff;--muted:#a1bcae;--gold:#f2d783}*{box-sizing:border-box}body{margin:0;background:var(--bg);color:#dcf3e5;font:15px system-ui,sans-serif}header,main{max-width:1350px;margin:auto;padding:16px}header{display:flex;justify-content:space-between;align-items:center;gap:10px;flex-wrap:wrap}h1{font-size:24px;margin:0;color:var(--green)}h2{font-size:17px;margin:0 0 8px}p{margin:6px 0;line-height:1.5}.eyebrow{font:11px monospace;letter-spacing:2px;color:var(--muted)}.grid{display:grid;grid-template-columns:minmax(0,2fr) minmax(290px,1fr);gap:12px}.panel{border:1px solid var(--border);background:var(--panel);border-radius:12px;padding:12px;min-width:0}.stats{display:grid;grid-template-columns:repeat(4,1fr);gap:7px;margin-bottom:12px}.stat{padding:10px;border:1px solid var(--border);border-radius:8px;color:var(--muted);font-size:12px}.stat strong{display:block;font: bold 23px monospace;color:var(--green)}canvas{width:100%;height:420px;display:block;background:#06100d;border:1px solid var(--border);border-radius:8px;touch-action:none}#symbol{height:160px;margin-top:8px}.row{display:flex;gap:8px;flex-wrap:wrap;align-items:center}.choices{display:grid;grid-template-columns:1fr 1fr;gap:7px}button,input,select{font:inherit;border:1px solid #38664b;border-radius:7px;background:#10271d;color:#e4f4e8;padding:10px;min-width:0}button{cursor:pointer;text-align:left}button:hover{border-color:var(--green)}button:disabled{opacity:.45;cursor:wait}button.primary{background:#92eca8;color:#082113;font-weight:bold;border:0}button.llm{border-color:#8661ad;color:var(--violet)}.choice small{display:block;color:var(--muted);font:11px monospace;margin-top:4px;overflow-wrap:anywhere}.choice{overflow-wrap:anywhere}.human{color:var(--green)}.llmtext{color:var(--violet)}.player{padding:8px 0;border-bottom:1px solid var(--border);font-size:13px;overflow-wrap:anywhere}.muted,small{color:var(--muted)}.log{max-height:215px;overflow:auto;font:12px monospace;white-space:pre-wrap;overflow-wrap:anywhere}.error{color:#ffb7a5}details{margin:10px 0}summary{cursor:pointer;color:var(--gold)}#msg{min-height:24px}#custom{display:flex;gap:6px;margin-top:8px}#custom input{width:100%}footer{font-size:12px;color:var(--muted)}@media(max-width:780px){.grid{grid-template-columns:1fr}.stats{grid-template-columns:repeat(2,1fr)}canvas{height:340px}header,main{padding:10px}.choices{grid-template-columns:1fr 1fr}}
</style></head><body><header><div><div class="eyebrow">EIE GENESIS // RESEARCH 35</div><h1>🐇 Wabbit Quest</h1><p class="muted">Explore. Execute. Share what you earn.</p></div><div class="row"><button id="start" class="primary">Enter at Z0</button><button id="wave" class="primary">Advance wave ▶</button><button id="plan" class="llm">Ask LLM Wabbit to plan</button></div></header><main><div class="stats"><div class="stat">Wave<strong id="w">0</strong></div><div class="stat">Witnesses<strong id="p">0</strong></div><div class="stat">Wabbits<strong id="b">0</strong></div><div class="stat">Shared slots<strong id="s">0</strong></div></div><div id="msg" role="status" aria-live="polite" class="muted"></div><div class="grid"><section class="panel"><div class="row" style="justify-content:space-between"><h2>Movement archive</h2><button id="replay">Replay trails</button></div><canvas id="map" aria-label="Animated formal-ray projection of executed movements"></canvas><p><span class="human">● You</span> &nbsp; <span class="llmtext">● LLM Wabbit</span> &nbsp; <span class="muted">● Other Wabbits</span></p><small>Bounded recent witness window. Non-cardinal rays are projected for display; this does not prove Euclidean shapes.</small><h2 style="margin-top:14px">Symbolic address space</h2><canvas id="symbol" aria-label="Recent term and witness relationships"></canvas><small>Recent proof-to-term links. Purple nodes represent actual published term IDs; lines represent recorded inputs and outputs, not geometric distances.</small></section><aside class="panel"><h2>Cooperative workspace</h2><div id="players"></div><details open><summary>How to play</summary><p>Enter at Z0, choose up to four real actions, optionally ask the LLM to choose its own, then advance one wave. Both Wabbits also explore automatically. Look for the returned P-number; a deferred choice is not a discovery. Merge programs, then try executing their published T-numbers.</p></details><h2>Choose your next moves</h2><div class="choices" id="choices"></div><form id="custom"><select id="op" aria-label="Operation"><option>P</option><option>M</option><option>X</option><option>C</option><option>K</option><option>E</option><option>R</option></select><input id="ids" placeholder="Term IDs e.g. 15 16" aria-label="Term IDs"><button>Queue</button></form><p id="queue" class="muted"></p><h2>Witness receipts</h2><div class="log" id="receipts"></div><h2 style="margin-top:12px">LLM research note</h2><div class="log" id="reply"></div><small>Optional live API calls may incur charges. Local play is free of API calls.</small></aside></div><footer><p>Game35 • Python engine is the authority • Close other sessions using this same journal before playing.</p></footer></main><script>
const TOKEN='__TOKEN__';let state=null,busy=false,frame=0,animation=0;const $=id=>document.getElementById(id);const fmt=n=>Number(n).toLocaleString();
async function req(action,extra={}){if(busy)return;busy=true;buttons();$('msg').textContent=action==='plan'?'LLM investigating…':action==='wave'?'Executing ordinary EIE wave…':'Working locally…';$('msg').className='muted';try{let r=await fetch('/action',{method:'POST',headers:{'Content-Type':'application/json','X-Game-Token':TOKEN},body:JSON.stringify({action,...extra})});let v=await r.json();if(!r.ok)throw Error(v.error||'Action failed');state=v;render();$('msg').textContent='Ready · '+state.summary;}catch(e){$('msg').textContent=String(e.message);$('msg').className='error';}finally{busy=false;buttons();}}
function buttons(){document.querySelectorAll('button,input,select').forEach(x=>x.disabled=busy);if(!state)return;if(!busy){$('start').disabled=!!state.players.human;$('wave').disabled=!state.players.human;$('plan').disabled=!state.players.llm||!state.api_available;for(const x of $('choices').querySelectorAll('button'))x.disabled=!state.players.human;for(const x of $('custom').querySelectorAll('button,input,select'))x.disabled=!state.players.human;}}
function render(){for(const [id,v] of [['w',state.wave],['p',state.proofs],['b',state.wabbits],['s',state.slots]])$(id).textContent=fmt(v);$('players').replaceChildren();for(const a of ['human','llm']){let w=state.players[a];let div=document.createElement('div');div.className='player '+(a==='human'?'human':'llmtext');div.textContent=w?(a==='human'?'🐇 You':'🐇 LLM')+' · '+w.id+' | '+w.state+' | '+w.owned_witnesses+' owned witnesses | capacity '+w.owner_capacity:(a==='human'?'You':'LLM')+' — not born yet';$('players').append(div);}if(!state.api_available){let x=document.createElement('p');x.className='muted';x.textContent='LLM slot uses ordinary engine scheduling until you enable the API key.';$('players').append(x);}
$('choices').replaceChildren();for(let c of state.choices){let b=document.createElement('button');b.className='choice';b.textContent=c.choice+'. '+c.title;let small=document.createElement('small');small.textContent=c.op+' '+c.terms.map(t=>'T'+t).join(' · ');b.append(small);b.onclick=()=>req('choose',{op:c.op,ids:c.terms});$('choices').append(b);}
$('queue').textContent='Queued: '+(state.queue.map(r=>r[0]+': '+r[1][0]+' '+r[1][1].map(x=>'T'+x).join(',')).join(' | ')||'none');$('receipts').textContent=state.recent_receipts.map(r=>`W${r.wave} ${r.actor} · ${r.outcome}${r.proof===null?'':' P'+r.proof}\n${r.start} → ${r.end}`).join('\n\n')||'No player choices executed yet.';if(state.reply)$('reply').textContent=state.reply;drawSymbol();replay();buttons();}
function surface(id){let c=$(id),dpr=Math.min(devicePixelRatio||1,2),w=Math.max(1,c.clientWidth),h=Math.max(1,c.clientHeight);c.width=w*dpr;c.height=h*dpr;let ctx=c.getContext('2d');ctx.scale(dpr,dpr);return [ctx,w,h];}
function replay(){cancelAnimationFrame(animation);let begin=performance.now();function tick(t){if(!state)return;let part=Math.min(1,(t-begin)/1700);drawMap(part);if(part<1)animation=requestAnimationFrame(tick);}animation=requestAnimationFrame(tick);}
function drawMap(part){let [c,w,h]=surface('map');let points=state.paths.flatMap(p=>p.trace).concat(Object.values(state.positions));let max=1;for(let p of points)max=Math.max(max,Math.abs(p[0]),Math.abs(p[1]));let scale=Math.max(0.000001,Math.min(42,(Math.min(w,h)*.45)/max));let xy=p=>[w/2+p[0]*scale,h/2-p[1]*scale];c.strokeStyle='#123426';c.lineWidth=1;let grid=Math.max(18,scale);for(let x=w/2%grid;x<w;x+=grid){c.beginPath();c.moveTo(x,0);c.lineTo(x,h);c.stroke();}for(let y=h/2%grid;y<h;y+=grid){c.beginPath();c.moveTo(0,y);c.lineTo(w,y);c.stroke();}c.strokeStyle='#377854';c.beginPath();c.moveTo(w/2,0);c.lineTo(w/2,h);c.moveTo(0,h/2);c.lineTo(w,h/2);c.stroke();c.fillStyle='#7ad39b';c.font='12px monospace';c.fillText('Z0',w/2+5,h/2-7);let count=Math.ceil(state.paths.length*part);for(let p of state.paths.slice(0,count)){let color=p.owner==='player.human'?'#85f0ac':p.owner==='player.llm'?'#d3a4ff':'#398a74';c.strokeStyle=color;c.globalAlpha=p.owner.startsWith('player.')?.95:.35;c.lineWidth=p.owner.startsWith('player.')?2:1;c.beginPath();p.trace.forEach((v,i)=>{let [x,y]=xy(v);i?c.lineTo(x,y):c.moveTo(x,y);});c.stroke();let [x,y]=xy(p.trace[p.trace.length-1]);c.fillStyle=color;c.beginPath();c.arc(x,y,2.5,0,7);c.fill();}c.globalAlpha=1;for(let [a,finalPos] of Object.entries(state.positions)){let pos=finalPos;let trails=state.paths.filter(p=>p.owner==='player.'+a);if(part<1&&trails.length){let progress=part*trails.length;let path=trails[Math.min(trails.length-1,Math.floor(progress))].trace;let f=(progress-Math.floor(progress))*Math.max(0,path.length-1);let i=Math.floor(f),j=Math.min(i+1,path.length-1),t=f-i;let A=path[i],B=path[j];pos=[A[0]+(B[0]-A[0])*t,A[1]+(B[1]-A[1])*t,A[2]+(B[2]-A[2])*t];}let [x,y]=xy(pos);c.font='18px system-ui';c.fillText('🐇',x-10,y-5);c.strokeStyle=a==='human'?'#85f0ac':'#d3a4ff';c.beginPath();c.arc(x,y,8,0,7);c.stroke();let ang=pos[2]*Math.PI/2;c.beginPath();c.moveTo(x,y);c.lineTo(x+13*Math.cos(ang),y-13*Math.sin(ang));c.stroke();}}
function drawSymbol(){if(!state)return;let [c,w,h]=surface('symbol'),ids=[...new Set(state.symbolic.flatMap(p=>[...p.inputs,p.output]))],nodes=new Map();ids.forEach((id,i)=>{let angle=i*2.399963,r=Math.sqrt((i+1)/(ids.length||1));nodes.set(id,[w/2+Math.cos(angle)*w*.44*r,h/2+Math.sin(angle)*h*.43*r]);});c.strokeStyle='#724995';c.globalAlpha=.28;for(let p of state.symbolic){let target=nodes.get(p.output);for(let id of p.inputs){let start=nodes.get(id);c.beginPath();c.moveTo(...start);c.lineTo(...target);c.stroke();}}c.globalAlpha=1;c.fillStyle='#d3a4ff';for(let p of nodes.values()){c.beginPath();c.arc(...p,2.2,0,7);c.fill();}c.fillStyle='#c6a5dc';c.font='11px monospace';c.fillText(ids.length+' displayed term IDs',8,14);}
$('start').onclick=()=>req('start');$('wave').onclick=()=>req('wave');$('plan').onclick=()=>req('plan');$('replay').onclick=replay;$('custom').onsubmit=e=>{e.preventDefault();let ids=$('ids').value.trim().split(/[ ,]+/).map(x=>Number(x.replace(/^T/i,'')));if(!ids.length||ids.some(x=>!Number.isInteger(x)||x<0)||!$('ids').value.trim()){$('msg').textContent='Enter existing numeric term IDs.';return;}req('choose',{op:$('op').value,ids});};addEventListener('resize',()=>{if(state){drawMap(1);drawSymbol();}});req('status');</script></body></html>'''

class GameSession:
    def __init__(self, archive):
        self.archive=str(archive); self.e=core.GameGenesis.load(self.archive)
        self.bridge=core.GameResearchBridge(self.e,self.archive)
    def act(self, payload):
        e=self.e; action=payload.get('action'); start=None; reply=''
        if action=='start': e.request('@game start'); e.save(self.archive)
        elif action=='choose':
            ids=payload.get('ids'); op=payload.get('op')
            if not isinstance(ids,list) or not 1<=len(ids)<=2 or any(type(i)is not int for i in ids) or op not in ('P','C','X','M','K','E','R'): raise ValueError('Select a valid operation and term IDs.')
            e.request('@game queue human '+op+' '+' '.join(map(str,ids))); e.save(self.archive)
        elif action=='wave':
            if e.game_birth_wave is None: raise ValueError('Enter at Z0 first.')
            start=len(e.proofs); e.run(); e.save(self.archive)
        elif action=='plan':
            if e.game_birth_wave is None: raise ValueError('Enter at Z0 first.')
            if not os.environ.get('OPENAI_API_KEY','').strip(): raise ValueError('No API key. Restart with --key or an existing environment key.')
            self.bridge.game_planning=True
            try: reply=self.bridge.chat('You control player.llm. Inspect game_status, then queue up to four native actions using game_queue. Do not predict or claim results. Explain your strategy; the user advances the wave.',True)
            finally: self.bridge.game_planning=False
        elif action!='status': raise ValueError('Unknown game action.')
        return snapshot(e,start,reply)


def serve(session,port):
    token=secrets.token_hex(24); host=f'127.0.0.1:{port}'
    class Handler(BaseHTTPRequestHandler):
        def log_message(self,*args): pass
        def send(self,code,content,kind):
            self.send_response(code); self.send_header('Content-Type',kind); self.send_header('Content-Length',str(len(content))); self.send_header('Cache-Control','no-store'); self.send_header('X-Content-Type-Options','nosniff'); self.send_header('Content-Security-Policy',"default-src 'none'; script-src 'unsafe-inline'; style-src 'unsafe-inline'; connect-src 'self'; img-src 'self'; frame-ancestors 'none'; base-uri 'none'"); self.end_headers(); self.wfile.write(content)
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
            except (ValueError,TypeError,KeyError,IndexError,RuntimeError,OSError) as e: self.answer(400,{'error':core.HistoricalSources.redact(str(e))[:400]})
    server=HTTPServer(('127.0.0.1',port),Handler)
    print('Wabbit Quest browser: http://'+host,flush=True); print('Keep Termux open. Ctrl+C stops the server. Do not run the terminal engine on this same journal concurrently.',flush=True)
    try: server.serve_forever()
    except KeyboardInterrupt: pass
    finally: server.server_close(); session.e.save(session.archive)

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__); p.add_argument('--port',type=int,default=8765); p.add_argument('--archive',default=str(Path(__file__).resolve().parent/core.ARCHIVE)); p.add_argument('--key',action='store_true',help='Prompt for a hidden API key, optional'); a=p.parse_args()
    if a.key: core.local_api_key()
    serve(GameSession(a.archive),a.port)
