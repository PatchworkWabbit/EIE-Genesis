#!/usr/bin/env python3
"""EIE Genesis v0.2.0 / Stage 2 — inherited turning and expression slots.
Revision: v0.1.0 Stage 1 radial prototype; v0.2.0 Stage 2 inherited
I/S paths, three zero search probes, slot expressions, replay and provenance.
Seed orientation topology and formal coordinate rules are supplied, not discoveries.
Python 3.8+ standard library. Stage 1 archives remain separate.
"""
import argparse, copy, hashlib, json, os, re, shlex, sys, tempfile
from pathlib import Path
from datetime import datetime, timezone
from collections import Counter
BUILD='EIE Genesis v0.2.0 / Stage 2'
SCHEMA='genesis-2'
DEFAULT='eie_genesis_v0_2_0_archive.json'
SEEDS=('+','i','-','-i')
VECTORS={'+':('real',1),'i':('imag',1),'-':('real',-1),'-i':('imag',-1)}
CAP=100

def now(): return datetime.now(timezone.utc).isoformat()
def digest(x): return hashlib.sha256(json.dumps(x,sort_keys=True,separators=(',',':')).encode()).hexdigest()
def posfmt(p):
    a=p.get('real',0); b=p.get('imag',0); s=''
    if a: s=('+' if a>0 else '-')+str(abs(a))
    if b: s+=('+' if b>0 and s else '-' if b<0 else '')+('' if abs(b)==1 else str(abs(b)))+'i'
    for k,v in sorted(p.items()):
        if k not in ('real','imag'): s+=('+' if s and v>0 else '')+str(v)+'*'+k
    return s or '0'
def state(h='+',p=None): return {'heading':h,'position':{} if p is None else dict(p)}
def fresh(): return {'schema':SCHEMA,'build':BUILD,'counter':'','counters':{},'ring':[], 'directions':{},'recipes':{},'wabbits':{},'slots':{},'discoveries':[],'runs':[],'roles':{},'debug':[],'probes':{},'endpoint_index':{},'path_index':{},'operations':{},'created':now()}
def atom(op,source,target,g): return {'op':op,'from':source,'to':target,'generation':g}
def atomsfmt(a): return ' '.join((f'I[{x["from"]}>{x["to"]}]' if x['op']=='I' else f'S[{x["from"]}]') for x in a) or '0'
def short(a): return atomsfmt(a) if len(a)<=24 else atomsfmt(a[:10])+' ... '+atomsfmt(a[-10:])+f' ({len(a)} actions)'

class Engine:
    def __init__(self,path):
        self.path=Path(path); self.data=fresh()
        if self.path.exists():
            e=json.loads(self.path.read_text(encoding='utf8'))
            if e.get('checksum')!=digest(e.get('data')): raise ValueError('Archive checksum mismatch; original untouched.')
            if e['data'].get('schema')!=SCHEMA or e['data'].get('build')!=BUILD: raise ValueError('Incompatible archive; use a new Stage 2 archive. Stage 1 is not overwritten.')
            self.data=e['data']
    def save(self):
        self.path.parent.mkdir(parents=True,exist_ok=True)
        fd,tmp=tempfile.mkstemp(prefix='.genesis2-',dir=str(self.path.parent))
        try:
            with os.fdopen(fd,'w',encoding='utf8') as f:
                json.dump({'checksum':digest(self.data),'data':self.data},f,indent=2); f.flush(); os.fsync(f.fileno())
            os.replace(tmp,self.path)
        finally:
            if os.path.exists(tmp): os.unlink(tmp)
    def event(self,kind,desc,evidence,n,run):
        d=self.data; i='D'+str(len(d['discoveries'])+1)
        d['discoveries'].append({'id':i,'class':kind,'description':desc,'evidence':evidence,'counter':n,'run':run,'time':now()}); return i
    def register(self,op,proof,n,run):
        if op not in self.data['operations']:
            self.data['operations'][op]={'id':op,'proof':proof,'born':n}
            self.data['roles'][op]=self.event('role',op+' enabled for subsequent expression slots',proof,n,run)
    def direction(self,n,run):
        d=self.data; ring=d['ring']
        if n<=4:
            h=SEEDS[n-1]; ring.append(h); d['directions'][h]={'id':h,'depth':0,'parents':[],'born':n,'coordinate':h,'kind':'seed cardinal'}
            self.event('orientation','Available seed direction '+h,{'source':'supplied topology'},n,run)
            if n==4: self.event('closure','Seed quarter-turn cycle closes',{'path':['+','i','-','-i','+'],'not_circle':True},n,run)
        else:
            pairs=[(max(d['directions'][a]['depth'],d['directions'][ring[(i+1)%len(ring)]]['depth']),i,a,ring[(i+1)%len(ring)]) for i,a in enumerate(ring)]
            depth,i,a,b=min(pairs); h='A'+str(n); ring.insert(i+1,h)
            d['directions'][h]={'id':h,'depth':depth+1,'parents':[a,b],'born':n,'coordinate':h,'kind':'formal equal split; no measured angle'}
            self.event('split',f'{a} | {b} -> {a} | {h} | {b}',{'depth':depth+1,'symbolic':True},n,run)
        return h
    def apply(self,s,a):
        h=s['heading']; p=dict(s['position']); g=a['generation']; row=self.data['counters'][str(g)]; ring=row['ring']
        if h!=a['from'] or h not in ring or a['to'] not in ring: raise ValueError('Invalid heading transition')
        if a['op']=='I':
            idx=ring.index(h)
            if (idx+1>=len(ring) and g<4) or ring[(idx+1)%len(ring)]!=a['to']: raise ValueError('Invalid I transition for historical ring')
            h=a['to']
        elif a['op']=='S':
            if a['to']!=h: raise ValueError('S cannot turn')
            k,v=VECTORS.get(h,(h,1)); p[k]=p.get(k,0)+v
            if not p[k]: del p[k]
        else: raise ValueError('Unknown primitive')
        return state(h,p)
    def walk(self,actions,start=None):
        s=state() if start is None else copy.deepcopy(start); trace=[copy.deepcopy(s)]
        for a in actions: s=self.apply(s,a); trace.append(s)
        return s,trace
    def expand(self,rid,active=None):
        active=set() if active is None else active
        if rid in active: raise ValueError('Recipe cycle')
        active.add(rid); r=self.data['recipes'][rid]; out=[]
        for t in r['expression']:
            if t['type']=='REF': out.extend(self.expand(t['recipe'],active))
            elif t['type']=='ATOM': out.append(t['atom'])
            elif t['type']=='REPEAT':
                if t['word']!='S'*len(t['word']) or not t['word']: raise ValueError('Invalid repeat word')
                out.extend(copy.deepcopy(t['atom']) for _ in t['word'])
            else: raise ValueError('Unknown expression token')
        active.remove(rid); return out
    def pack(self,tail,n):
        out=[]; i=0
        while i<len(tail):
            a=tail[i]; word='S'; j=i+1
            while j<len(tail) and tail[j]==a: word+='S'; j+=1
            if j-i>1: out.append({'type':'REPEAT','atom':a,'word':word})
            else: out.append({'type':'ATOM','atom':a})
            i=j
        return out
    def proposals(self,n,parents):
        d=self.data; ring=d['ring']; out=[]
        for pid in parents:
            parent=d['recipes'].get(pid); s=parent['endpoint'] if parent else state(); h=s['heading']; i=ring.index(h); turn=[]
            # Each position in the current ring is investigated by actual I transitions.
            # No wrap until the seed cycle closes. No teleport or coordinate reset.
            for k in range(len(ring)):
                if k and i+k>=len(ring) and n<4: break
                if k:
                    prev=ring[(i+k-1)%len(ring)]; nxt=ring[(i+k)%len(ring)]; turn.append(atom('I',prev,nxt,n))
                target=ring[(i+k)%len(ring)]
                # One slot per parent reference and raw action; repeats may fit more S in that budget.
                remaining=n-bool(pid)-len(turn)
                if remaining<1: break
                # Work packets use successor budget; full repeats are tested, not silently substituted.
                for count in sorted({1,remaining}):
                    tail=list(turn)+[atom('S',target,target,n) for _ in range(count)]
                    raw=(parent['raw'] if parent else [])+tail
                    # Distinguish genuine paths by actions, not their timestamp/generation.
                    key=digest([(a['op'],a['from'],a['to']) for a in raw])
                    if key in d['path_index']: continue
                    end,_=self.walk(tail,s)
                    out.append({'parent':pid,'tail':tail,'raw':raw,'key':key,'end':end,'turns':k,'steps':count,'target':target,'start':s})
        # Reuse previously verified repetition/reference grammar to fit a second
        # turn-and-step leg into slots released by compression. No target is injected.
        if 'REPEAT' in d['operations'] and 'I' in d['operations']:
            extra=[]
            for p in out:
                target=p['target']; idx=ring.index(target)
                if idx+1>=len(ring) and n<4: continue
                nxt=ring[(idx+1)%len(ring)]
                tail=p['tail']+[atom('I',target,nxt,n),atom('S',nxt,nxt,n)]
                if bool(p['parent'])+len(self.pack(tail,n))>n: continue
                parent=d['recipes'].get(p['parent']); raw=(parent['raw'] if parent else [])+tail
                key=digest([(a['op'],a['from'],a['to']) for a in raw])
                if key in d['path_index']: continue
                end,_=self.walk(tail,p['start'])
                extra.append(dict(p,tail=tail,raw=raw,key=key,end=end,turns=p['turns']+1,steps=p['steps']+1,target=nxt))
            out.extend(extra)
        return out
    def choose(self,options,probe,used):
        d=self.data; visits=Counter(r['endpoint']['heading'] for r in d['recipes'].values()); turns=Counter((a['from'],a['to']) for r in d['recipes'].values() for a in r['tail'] if a['op']=='I')
        def score(p):
            unseen=sum(turns[(a['from'],a['to'])]==0 for a in p['tail'] if a['op']=='I'); ep=posfmt(p['end']['position']); joined=ep in d['endpoint_index']; mixed=len({a['from'] for a in p['raw'] if a['op']=='S'})
            # Supplied search policy; three independent rankings of the shared candidate pool.
            common=(p['target'] not in used,p['turns']>0)
            if probe==1: return common+(unseen,-visits[p['target']],mixed,len(p['raw']),p['steps'])
            if probe==2: return common+(len({a['from'] for a in p['tail'] if a['op']=='S'}),mixed,-visits[p['target']],p['steps'],len(p['raw']))
            return common+(joined,unseen,mixed,len(p['raw']),p['steps'])
        return max(options,key=score)
    def record(self,p,n,run,probe,option_count):
        d=self.data; rid=f'R{n}:{probe}'; wid=f'W{n}:{probe}'; pid=p['parent']; parent=d['recipes'].get(pid); expr=([{'type':'REF','recipe':pid}] if pid else [])+self.pack(p['tail'],n)
        if len(expr)>n: raise ValueError('Expression slot overflow')
        end,trace=self.walk(p['raw']); cached,cached_trace=self.walk(p['tail'],p['start']); offset=len(parent['raw']) if parent else 0
        if end!=cached or trace[offset:]!=cached_trace: raise ValueError('Inherited transition mismatch')
        r={'id':rid,'counter':n,'run':run,'wabbit':wid,'parent':pid,'raw':p['raw'],'tail':p['tail'],'expression':expr,'start':p['start'],'endpoint':cached,'key':p['key'],'proof':{'status':'verified','raw_hash':digest(p['raw']),'trace_hash':digest(trace),'cached_suffix':True,'mode':'ordinary scheduled search; deterministic replay'}}
        r['reused_operations']=[op for op in ('I','S','REF','REPEAT') if op in d['operations'] and (any(a['op']==op for a in p['tail']) or any(t['type']==op for t in expr))]
        d['recipes'][rid]=r
        if self.expand(rid)!=r['raw']: raise ValueError('Expression replay mismatch')
        d['path_index'][p['key']]=rid; ep=posfmt(end['position']); prior=list(d['endpoint_index'].get(ep,[])); d['endpoint_index'].setdefault(ep,[]).append(rid)
        slots=[{'id':f'U{n}:{probe}:{i+1}','value':expr[i] if i<len(expr) else None,'status':'filled' if i<len(expr) else 'open'} for i in range(n)]
        for slot in slots: d['slots'][slot['id']]=slot
        w={'id':wid,'parent':parent['wabbit'] if parent else None,'counter':n,'recipe':rid,'probe':f'Z{probe}','founder':p['start'],'start':p['start'],'endpoint':end,'even_splits':d['directions'][end['heading']]['depth'],'available_slots':n,'filled_slots':len(expr),'slots':[x['id'] for x in slots],'candidate_count':option_count,'turns':p['turns'],'steps':p['steps'],'time':now()}; d['wabbits'][wid]=w
        d['probes'][f'Z{probe}']={'last_wabbit':wid,'last_start':p['start'],'last_heading':end['heading'],'candidates_considered':option_count,'last_recipe':rid}
        evidence={'recipe':rid,'parent':pid,'start':p['start'],'end':end,'turns':p['turns'],'steps':p['steps'],'expression':expr,'slots':n}
        self.event('path',f'{wid}: {posfmt(p["start"]["position"])} {p["start"]["heading"]} -> {ep} {end["heading"]}',evidence,n,run)
        self.register('S',rid,n,run)
        if p['turns']: self.register('I',rid,n,run)
        if pid: self.register('REF',rid,n,run); self.event('merge',f'{rid}: inherited recipe joined to new I/S suffix',{'parent':pid,'recipe':rid},n,run)
        if any(t['type']=='REPEAT' for t in expr): self.register('REPEAT',rid,n,run); self.event('compression',rid+' repeated primitive encoded and replayed',{'recipe':rid,'expression':expr},n,run)
        if prior: self.event('equivalence',f'{rid} shares formal position {ep} with earlier routes',{'recipe':rid,'others':prior,'same_heading':[x for x in prior if d['recipes'][x]['endpoint']['heading']==end['heading']],'not_same_path':True},n,run)
        return rid
    def tick(self,run):
        d=self.data; d['counter']+='S'; n=len(d['counter']); h=self.direction(n,run)
        row={'id':n,'symbolic':d['counter'],'predecessor':n-1,'ring':list(d['ring']),'new_direction':h,'recipes':[],'run':run,'slot_budget':n}; d['counters'][str(n)]=row
        self.event('counter',f'Counter {n} opens {n} expression slots per search wabbit',{'word':d['counter']},n,run)
        parents=d['counters'][str(n-1)]['recipes'] if n>1 else [None]
        # Counter 2 cannot fit REF+I+S in two slots; allow an I-only suffix when that is the new reachable action.
        options=self.proposals(n,parents)
        if n==2:
            for pid in parents:
                parent=d['recipes'][pid]; s=parent['endpoint']; ring=d['ring']; h=s['heading']; nxt=ring[ring.index(h)+1]
                tail=[atom('I',h,nxt,n)]; raw=parent['raw']+tail; end,_=self.walk(tail,s)
                options.append({'parent':pid,'tail':tail,'raw':raw,'key':digest([(a['op'],a['from'],a['to']) for a in raw]),'end':end,'turns':1,'steps':0,'target':nxt,'start':s})
        used=set()
        for probe in range(1,min(3,n)+1):
            options=[p for p in options if p['key'] not in d['path_index']]
            if not options: break
            p=self.choose(options,probe,used); row['recipes'].append(self.record(p,n,run,probe,len(options))); used.add(p['target'])
        if not row['recipes']: raise ValueError('No novel route found')
    def verify(self,start=1,finish=None):
        d=self.data; finish=len(d['counter']) if finish is None else finish; errors=[]
        if finish==0 and start==1: return []
        if not 1<=start<=finish<=len(d['counter']): return ['Invalid replay bounds']
        for n in range(start,finish+1):
            try:
                row=d['counters'][str(n)]
                if row['symbolic']!='S'*n or row['slot_budget']!=n: raise ValueError('Counter/slot budget mismatch')
                for rid in row['recipes']:
                    r=d['recipes'][rid]; raw=self.expand(rid); end,trace=self.walk(raw); w=d['wabbits'][r['wabbit']]; parent=d['recipes'].get(r['parent']); s=parent['endpoint'] if parent else state(); offset=len(parent['raw']) if parent else 0
                    cached,ct=self.walk(r['tail'],s)
                    if raw!=r['raw'] or digest(raw)!=r['proof']['raw_hash'] or digest(trace)!=r['proof']['trace_hash'] or end!=r['endpoint'] or cached!=end or ct!=trace[offset:] or s!=r['start'] or s!=w['start'] or w['endpoint']!=end or w['recipe']!=rid or w['parent']!=(parent['wabbit'] if parent else None) or len(r['expression'])>n or len(w['slots'])!=n: raise ValueError(rid+' evidence mismatch')
                    for i,sid in enumerate(w['slots']):
                        if d['slots'][sid]['value']!=(r['expression'][i] if i<len(r['expression']) else None) or d['slots'][sid]['status']!=('filled' if i<len(r['expression']) else 'open'): raise ValueError(rid+' slot mismatch')
            except (KeyError,ValueError,IndexError,TypeError,RecursionError) as ex: errors.append(f'{n}: {ex}')
        return errors
    def run(self,start,finish):
        d=self.data; current=len(d['counter'])
        if not 1<=start<=finish<=CAP or start>current+1: raise ValueError(f'Valid next counter {current+1}; inclusive bounds 1..{CAP}, no gaps.')
        backup=copy.deepcopy(d); run=len(d['runs'])+1; before=len(d['discoveries'])
        try:
            for n in range(start,finish+1):
                if n<=current:
                    err=self.verify(n,n)
                    if err: raise ValueError('; '.join(err))
                else: self.tick(run)
            d['runs'].append({'id':run,'start':start,'finish':finish,'discoveries':len(d['discoveries'])-before,'time':now()}); d['debug'].append({'time':now(),'message':f'Run {run}: {start}..{finish}'}); self.save()
        except BaseException: self.data=backup; raise
        return d['runs'][-1]

def bounds(a):
    x=re.findall(r'\d+',' '.join(a)); raw=' '.join(a)
    if not re.fullmatch(r'[\s\d,\[\]]+',raw) or len(x) not in (1,2): raise ValueError('Use inclusive [start finish] or a single counter.')
    s,f=int(x[0]),int(x[-1]);
    if f<s: raise ValueError('Finish precedes start')
    return s,f

def status(e):
    d=e.data; print('\n'+'='*52+'\n '+BUILD+'\n Archive: '+str(e.path)); print(f' Counter: {len(d["counter"])} | next: {len(d["counter"])+1} | directions: {len(d["ring"])}'); print(f' Recipes: {len(d["recipes"])} | wabbits: {len(d["wabbits"])} | slots: {len(d["slots"])} | discoveries: {len(d["discoveries"])} | runs: {len(d["runs"])}'); print(' Type help or debug help.\n'+'='*52)

def draw(e,r):
    _,tr=e.walk(r['raw']); pts=[(s['position'].get('real',0),s['position'].get('imag',0)) for s in tr]; xs,ys=zip(*pts); lo,hi=min(xs)-1,max(xs)+1; bottom,top=min(ys)-1,max(ys)+1
    formal=any(set(s['position'])-{'real','imag'} for s in tr)
    print('  PLANE +i up / -i down / + right / - left'+(' (cardinal projection ONLY; formal rays omitted)' if formal else ''))
    if hi-lo<=32 and top-bottom<=24:
        for y in range(top,bottom-1,-1):
            print(f'{y:3}i  '+' '.join('*' if (x,y)==pts[-1] else 'F' if (x,y)==(r['start']['position'].get('real',0),r['start']['position'].get('imag',0)) else 'O' if (x,y)==(0,0) else 'o' if (x,y) in pts else '|' if x==0 else '-' if y==0 else '.' for x in range(lo,hi+1)))
        print(f'     real {lo}..{hi}; O origin, F inherited start, * end, o visited (overlap possible)')
    else: print('  Plot exceeds display size; see trace below.')
    print('  New suffix trace (turns change heading, not position):')
    _,suffix=e.walk(r['tail'],r['start']); print('   F',posfmt(suffix[0]['position']),'heading',suffix[0]['heading'])
    for a,s in zip(r['tail'],suffix[1:]): print('  ',atomsfmt([a]),'->',posfmt(s['position']),'heading',s['heading'])

def tokenfmt(t):
    if t['type']=='REF': return 'REF('+t['recipe']+')'
    if t['type']=='REPEAT': return 'REPEAT('+atomsfmt([t['atom']])+', '+t['word']+')'
    return atomsfmt([t['atom']])
def recipe(e,r):
    w=e.data['wabbits'][r['wabbit']]; print('\n RECIPE',r['id'],'| generation',r['counter'],'| SYMBOLIC DATA'); print('  Expression:',' ; '.join(map(tokenfmt,r['expression']))); print('  Full search path:',short(r['raw'])); print('  New suffix:',short(r['tail'])); print('  Parent recipe:',r['parent'] or 'none','| replay:',r['proof']['status']); print('  Previously verified operation types reused:',', '.join(r['reused_operations']) or 'none'); print('  Start:',posfmt(r['start']['position']),'heading',r['start']['heading'],'| endpoint:',posfmt(r['endpoint']['position']),'heading',r['endpoint']['heading']); print('  WABBIT:',w['id'],'| predecessor:',w['parent'],'| probe:',w['probe']); print('  Even splits:',w['even_splits'],'(formal direction depth) | turns:',w['turns'],'| steps:',w['steps']); print('  Candidates considered:',w['candidate_count'],'| slots:',w['filled_slots'],'/',w['available_slots']); print('  Raw suffix + reference would occupy:',len(r['tail'])+bool(r['parent']),'slots; packed:',len(r['expression'])); print('  SLOT MAP:', ' '.join(sid+'='+ (tokenfmt(e.data['slots'][sid]['value']) if e.data['slots'][sid]['value'] else 'OPEN') for sid in w['slots'])); draw(e,r)
def counterview(e,n):
    if n==0: print('0: empty successor word, origin, three prospective zero probes activated as counters allow.'); return
    row=e.data['counters'][str(n)]; print('\n COUNTER',n,'| SYMBOLIC GENERATION | word',row['symbolic'],'| slot budget',row['slot_budget']); print('  Direction ring:', ' > '.join(row['ring']));
    for rid in row['recipes']: recipe(e,e.data['recipes'][rid])
HELP='''
================= GENESIS HELP =================
 help / ?                    Full menu
 status                      Current archive and counts
 run / start                 Advance one counter
 run [1 10]                  Inclusive run / replay bounds
 1 / lookup 1                Counter generation with all recipes
 lookup [1 4]                Inclusive lookup bounds
 lookup class                List searchable classes
 lookup class recipe         All recipe IDs
 lookup path R3:1            Complete recipe and plane
 lookup class wabbit W3:1    Identity, ancestry, path and slots
 lookup class direction      Available orientations and split depth
 lookup class endpoint +1+i Exact formal coordinate (case sensitive)
 lookup class slot           Expression slot records
 lookup class operation      Recorded reusable operation types
 lookup class probe          Three zero-probe states
 lookup class counter        Counter index
 lookup class master         Three supplied core responsibilities
 lookup class role           Evidence for available roles
 lookup discovered           All discovery evidence
 discover recent 1           Latest run (or N runs)
 discover class merge        Filter by discovery class
 runs                        Run history
 save                        Save archive (runs auto-save)
 clear                       Clear screen only
 debug help                  Separate debugging menu
 exit / quit                 Safe exit
================================================'''
DEBUG='''
================== DEBUG HELP ==================
 debug help                  This menu
 debug verify                Replay all paths and slot expressions
 debug replay [1 4]          Bounded replay
 debug state                 Counts and checksum
 debug slots                 List slots
 debug lineage W3:1          Trace parent chain
 debug probes                Last probe states and candidate counts
 debug log                   Debug messages
 debug clear                 Clear debug messages ONLY
 debug limits                Current limitations
================================================'''
LIMITS='''Supplied: four-state seed topology, lattice coordinate rules, formal split rule,
three probe ranking policies, slot allocation, repetition/reference grammar.
Historical I transitions replay on the ring of their birth generation. Splits are
formal independent directions, not geometric unit vectors. No measured circle,
pi, complex multiplication/division, autonomous discovery of operations or
physical concurrency. Expression slots are per-packet capacity, not geometry;
open slots are recorded, not independently scheduled for arbitrary expression
search. Parent REF and repeat tokens expand to raw actions; no speedup claim.
Three probes select bounded candidates from previous-generation parents; not
exhaustive search. Python arithmetic/indexing used for representation/scheduling.
100 counter cap; no Stage 1 migration; checksum is not an adversarial signature.'''
def showdiscover(e,a):
    d=e.data; rows=d['discoveries']
    if a:
        if a[0].lower()=='recent' and len(a)<=2:
            n=int(a[1]) if len(a)==2 else 1
            if n<1: raise ValueError('Positive run count required')
            ids={r['id'] for r in d['runs'][-n:]}; rows=[r for r in rows if r['run'] in ids]
        elif a[0].lower()=='class' and len(a)==2: rows=[r for r in rows if r['class']==a[1].lower()]
        else: raise ValueError('Use discover recent 1 or discover class merge')
    print('DISCOVERIES:',len(rows))
    for r in rows: print(r['id'],'| run',r['run'],'| counter',r['counter'],'|',r['class'],r['description'],'\n ',json.dumps(r['evidence'],ensure_ascii=False))
def classview(e,a):
    d=e.data
    if not a: print('Classes: counter, recipe, wabbit, direction, endpoint, slot, operation, role, probe, discovery, master'); return
    name=a[0].lower(); key=' '.join(a[1:]); ident=key.upper()
    if name=='master': print('Counter core: successor word; I/S core: three zero search probes with inherited travel; slot core: capacity, split/ref/repeat expressions and shared records. Supplied coordination.'); return
    if name=='counter':
        if key: counterview(e,int(key))
        else: print('Counter index: 0',' '.join(d['counters']))
    elif name in ('recipe','path','wabbit'):
        if key:
            rid=d['wabbits'][ident]['recipe'] if name=='wabbit' else ident; recipe(e,d['recipes'][rid])
        else:
            for rid,r in d['recipes'].items(): print(r['wabbit'] if name=='wabbit' else rid,'|',posfmt(r['start']['position']),'->',posfmt(r['endpoint']['position']),'|',short(r['tail']))
    elif name=='endpoint':
        if not key: print('Endpoints:',' '.join(d['endpoint_index'])); return
        ids=d['endpoint_index'].get('i' if key=='+i' else key,[]); print('Matches:',len(ids));
        for rid in ids: recipe(e,d['recipes'][rid])
    elif name=='discovery': showdiscover(e,['class',key] if key else [])
    else:
        table={'direction':'directions','slot':'slots','operation':'operations','role':'roles','probe':'probes'}.get(name)
        if table is None: raise ValueError('Unknown class')
        for k,v in d[table].items():
            if not key or k.upper()==ident: print(k,'|',json.dumps(v,ensure_ascii=False))
def command(e,line):
    a=shlex.split(line)
    if not a: return True
    cmd=a.pop(0).lower(); d=e.data
    if cmd in ('exit','quit','q'): return False
    if cmd in ('help','?'): print(HELP)
    elif cmd=='status': status(e)
    elif cmd in ('run','start'):
        n=len(d['counter'])+1; s,f=bounds(a) if a else (n,n); r=e.run(s,f); print('Run',r['id'],'complete:',s,'..',f,'|',r['discoveries'],'discoveries | saved'); status(e)
        for i in range(max(s,1),f+1):
            row=d['counters'][str(i)]; print(' Counter',i,':',' | '.join(rid+' '+posfmt(d['recipes'][rid]['start']['position'])+' -> '+posfmt(d['recipes'][rid]['endpoint']['position'])+' '+short(d['recipes'][rid]['tail']) for rid in row['recipes']))
    elif cmd in ('discover','discovered'): showdiscover(e,a)
    elif cmd=='lookup' or cmd.isdigit():
        if cmd.isdigit(): a.insert(0,cmd)
        if not a: print('Use lookup [1 4], lookup class or lookup discovered')
        elif a[0].lower() in ('discover','discovered'): showdiscover(e,a[1:])
        elif a[0].lower()=='class': classview(e,a[1:])
        elif a[0].lower() in ('path','recipe'): classview(e,['recipe']+a[1:])
        else:
            s,f=bounds(a)
            if not 0<=s<=f<=len(d['counter']): raise ValueError('Lookup outside available counters')
            for n in range(s,f+1): counterview(e,n)
    elif cmd=='runs':
        for r in d['runs']: print(json.dumps(r))
    elif cmd=='save': e.save(); print('Saved',e.path)
    elif cmd=='clear': print('\033[2J\033[H',end='') if sys.stdout.isatty() else None; status(e)
    elif cmd=='debug':
        sub=a.pop(0).lower() if a else 'help'
        if sub=='help': print(DEBUG)
        elif sub in ('verify','replay'):
            s,f=bounds(a) if a else (1,len(d['counter'])); errors=e.verify(s,f)
            if errors: raise ValueError('REPLAY FAIL: '+'; '.join(errors))
            print('REPLAY PASS | counters',s,'..',f,'| recipes',sum(len(d['counters'][str(n)]['recipes']) for n in range(s,f+1)))
        elif sub=='state': status(e); print('Checksum',digest(d))
        elif sub in ('slots','probes'): classview(e,['slot' if sub=='slots' else 'probe'])
        elif sub=='lineage':
            w=a[0].upper(); seen=set()
            while w:
                if w in seen: raise ValueError('Lineage cycle')
                seen.add(w); r=d['wabbits'][w]; print(w,'|',posfmt(r['start']['position']),'->',posfmt(r['endpoint']['position'])); w=r['parent']
        elif sub=='limits': print(LIMITS)
        elif sub=='log': print('\n'.join(map(str,d['debug'])) or 'Debug log empty')
        elif sub=='clear': d['debug'].clear(); e.save(); print('Debug only cleared; archive preserved')
        else: raise ValueError('Unknown debug prompt')
    else: raise ValueError('Unknown command. Type help.')
    return True

def main():
    p=argparse.ArgumentParser(description=BUILD); p.add_argument('--archive',default=DEFAULT); p.add_argument('-c','--command',action='append'); args=p.parse_args()
    try: e=Engine(args.archive)
    except (OSError,ValueError,KeyError,TypeError) as ex: print('Archive load failed:',ex); return 1
    status(e)
    if args.command:
        try:
            for line in args.command:
                if not command(e,line): break
        except (OSError,ValueError,KeyError,IndexError,TypeError) as ex: print('ERROR:',ex); return 1
        return 0
    while True:
        try:
            if not command(e,input('\nGenesis > ')): break
        except (EOFError,KeyboardInterrupt): print('\nExiting. Completed runs saved.'); break
        except (OSError,ValueError,KeyError,IndexError,TypeError) as ex: print('ERROR:',ex)
    return 0
if __name__=='__main__': sys.exit(main())
