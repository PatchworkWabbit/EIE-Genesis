#!/usr/bin/env python3
"""EIE Genesis v0.1.0 | Stage 1 | Circular exploration prototype.
Seed: successor, four-state I orientation topology, S on symbolic rays, 0 reset.
Archive schema genesis-1; no pi, trigonometry, or numeric complex arithmetic.
Python 3.8+, standard library only. See README and limitations.
"""
import argparse, copy, hashlib, json, os, re, shlex, sys, tempfile
from datetime import datetime, timezone
from pathlib import Path

BUILD = 'EIE Genesis v0.1.0 / Stage 1'
SCHEMA = 'genesis-1'
DEFAULT = 'eie_genesis_v0_1_0_archive.json'
# Revision history: v0.1.0 Stage 1: initial independent prototype.
# The four-state cycle is an explicitly supplied orientation topology, not discovered geometry.
SEEDS = ('E', 'N', 'W', 'S')

def now(): return datetime.now(timezone.utc).isoformat()
def digest(obj): return hashlib.sha256(json.dumps(obj, sort_keys=True, separators=(',', ':')).encode()).hexdigest()
def number(token): return len(token)  # presentation/index of a successor word, not the engine's successor operation

def fresh():
    return {'schema': SCHEMA, 'build': BUILD, 'counter': '', 'counters': {}, 'directions': {}, 'ring': [],
            'recipes': {}, 'wabbits': {}, 'frontier': {}, 'slots': {}, 'discoveries': [], 'runs': [],
            'roles': {}, 'debug': [], 'master': {'id':'Z0','kind':'supplied coordinator','symbolic':'0','reset_target':{}}, 'created': now()}

class Engine:
    def __init__(self, path):
        self.path = Path(path); self.data = fresh(); self.last_error = None
        if self.path.exists():
            with self.path.open(encoding='utf8') as f: envelope = json.load(f)
            if envelope.get('checksum') != digest(envelope.get('data')): raise ValueError('Archive checksum mismatch; original left untouched.')
            self.data = envelope['data']
            if self.data.get('schema') != SCHEMA or self.data.get('build') != BUILD: raise ValueError('Incompatible archive identity.')
    def save(self):
        self.path.parent.mkdir(parents=True, exist_ok=True)
        fd, tmp = tempfile.mkstemp(prefix='.genesis-', dir=str(self.path.parent))
        try:
            with os.fdopen(fd,'w',encoding='utf8') as f:
                json.dump({'checksum':digest(self.data),'data':self.data},f,indent=2); f.flush(); os.fsync(f.fileno())
            os.replace(tmp,self.path)
        finally:
            if os.path.exists(tmp): os.unlink(tmp)
    def event(self, kind, description, evidence, counter, run):
        d = {'id':'D'+str(len(self.data['discoveries'])+1), 'class':kind, 'description':description,
             'evidence':evidence, 'counter':number(counter), 'run':run, 'time':now()}
        self.data['discoveries'].append(d); return d['id']
    def role(self, name, evidence, c, run):
        if name not in self.data['roles']:
            self.data['roles'][name] = self.event('role',name+' capability recorded',evidence,c,run)
    def advance_direction(self,c,run):
        d=self.data; n=number(c)
        if n <= 4:
            label=SEEDS[n-1]; parent=SEEDS[n-2] if n>1 else None
            d['directions'][label]={'id':label,'symbol':label,'born':n,'parents':[parent] if parent else [],'depth':0,'split_count':0,'kind':'seed orientation','founder':d['frontier'].get(parent)}
            d['ring'].append(label)
            self.event('orientation',f'{label} orientation available',{'direction':label,'previous':parent,'source':'supplied I topology, revealed by successor'},c,run)
            if n==4:
                visited=['E']; state='E'
                # Replay the supplied orientation graph; verify closure instead of asserting result.
                for _ in c:
                    state=SEEDS[(SEEDS.index(state)+1)%len(SEEDS)]; visited.append(state)
                if state!='E' or len(set(visited[:-1]))!=len(SEEDS): raise ValueError('I closure failed')
                proof=self.event('closure','Four I turns close the orientation cycle (seed topology)',{'path':visited,'not_geometry':True},c,run)
                self.role('I-turn',proof,c,run)
                self.role('splitter','Equal symbolic subdivision is an enabled operation, not a measured angle.',c,run)
            return label
        # Breadth-first subdivision: choose a least-refined live arc using its depth and ring order.
        ring=d['ring']; arcs=[]
        for i,a in enumerate(ring):
            b=ring[(i+1)%len(ring)]; key=a+'>'+b
            if key not in d['slots']:
                d['slots'][key]={'left':a,'right':b,'depth':max(d['directions'][a]['depth'],d['directions'][b]['depth']),'status':'open'}
            slot=d['slots'][key]
            if slot['status']=='open': arcs.append((slot['depth'],i,key,a,b))
        if not arcs: raise ValueError('No live subdivision slots')
        _,i,key,a,b=min(arcs); slot=d['slots'][key]; label='A'+str(n)
        d['directions'][label]={'id':label,'symbol':f'I-split({a},{b})','born':n,'parents':[a,b], 'depth':slot['depth']+1,
                              'split_count':slot['depth']+1,'kind':'symbolic equal subdivision','founder':d['frontier'].get(a)}
        slot.update(status='filled',child=label,counter=n)
        ring.insert(i+1,label)
        for x,y in [(a,label),(label,b)]: d['slots'][x+'>'+y]={'left':x,'right':y,'depth':slot['depth']+1,'status':'open'}
        self.event('split',f'{a} | {b} -> {a} | {label} | {b}',{'slot':key,'child':label,'two_children':[a+'>'+label,label+'>'+b],'equal_by_rule':True,'geometric_equality_measured':False},c,run)
        return label
    def expand(self,rid,active=None):
        active=set() if active is None else active
        if rid in active: raise ValueError('Recipe cycle: '+rid)
        r=self.data['recipes'][rid]; active.add(rid)
        if r['parent_recipe']:
            path=self.expand(r['parent_recipe'],active)+[r['tail']]
        elif r['kind']=='radial': path=[r['tail'] for _ in r['counter_word']]
        else: path=list(r['raw'])
        active.remove(rid); return path
    def step(self,pos,a):
        if a not in self.data['directions']: raise ValueError('Unknown direction '+a)
        pos=dict(pos)
        key,delta={'E':('x',1),'W':('x',-1),'N':('y',1),'S':('y',-1)}.get(a,(a,1))
        pos[key]=pos.get(key,0)+delta
        if not pos[key]: del pos[key]
        return pos
    def replay_actions(self,actions):
        # Formal endpoint: each cardinal S moves on the supplied square lattice;
        # subdivided rays have independent symbolic coordinates, NOT Euclidean angles.
        pos={}; trace=[{}]
        for a in actions:
            pos=self.step(pos,a); trace.append(dict(pos))
        return pos, trace
    def radial(self, direction,c,run):
        d=self.data; n=number(c); rid=f'R{n}:{direction}'; wid=f'W{n}:{direction}'
        previous=d['frontier'].get(direction); parent_recipe=d['wabbits'][previous]['recipe'] if previous else None
        founder=previous or d['directions'][direction]['founder']
        # Independent direct walk from zero is the reference; inherited route is a candidate.
        raw=[direction for _ in c]
        r={'id':rid,'kind':'radial','counter':n,'counter_word':c,'direction':direction,'raw':raw,
           'parent_recipe':parent_recipe,'tail':direction,'symbolic':f'S[{direction}] repeated by successor word {c}',
           'representation':'inherited recipe + S' if parent_recipe else 'direct symbolic repetition', 'wabbit':wid,'run':run}
        d['recipes'][rid]=r
        candidate=self.expand(rid); end,trace=self.replay_actions(raw); end2,trace2=self.replay_actions(candidate)
        # Operational reuse: compute the next endpoint from the previously verified endpoint.
        # Full primitive replay remains the reference test, not the operational route.
        cached=self.step(d['recipes'][parent_recipe]['endpoint'],direction) if parent_recipe else end2
        if candidate!=raw or trace!=trace2 or end!=end2 or cached!=end: raise ValueError('Compression proof failed '+rid)
        r.update(endpoint=cached,proof={'status':'verified', 'expanded_equals_raw':True,'trace_equals_raw':True,'cached_transition_verified':bool(parent_recipe),'hash':digest(raw),'mode':'scheduled exploration / deterministic replay'})
        if previous:
            start=d['recipes'][parent_recipe]['endpoint']; relocation='inherit endpoint; append one S'
        else:
            start={}; relocation='new ray from 0; founder inherited; symbolic reset if needed'
        d['wabbits'][wid]={'id':wid,'counter':n,'direction':direction,'parent':founder,'predecessor':previous,
                         'founding_position':d['recipes'][d['wabbits'][founder]['recipe']]['endpoint'] if founder else {},
                         'start':start,'endpoint':end,'relocation':relocation,'recipe':rid,'even_splits':d['directions'][direction]['split_count'],'time':now()}
        d['frontier'][direction]=wid
        if parent_recipe:
            proof=self.event('compression',f'{rid}: reuse {parent_recipe} and append S[{direction}]',{'recipe':rid,'parent':parent_recipe,'hash':r['proof']['hash']},c,run)
            self.role('compression-reuse',proof,c,run)
        else: self.event('path',f'{rid}: new radial path',{'recipe':rid,'endpoint':end},c,run)
        return rid
    def mixed(self,c,run):
        d=self.data; n=number(c)
        if n<2: return []
        # Explore consecutive available seed orientations; one S per orientation.
        # At four, also replay the full closed square. These are primitive routes, not circle proofs.
        candidates=[list(SEEDS[:min(n,4)])]
        if n>=3: candidates.append(['E','W'])
        out=[]
        for actions in candidates:
            key='M:'+','.join(actions)
            if key in d['recipes']: continue  # global archive prevents repeated exploration
            end,trace=self.replay_actions(actions); end2,trace2=self.replay_actions(list(actions))
            r={'id':key,'kind':'mixed','counter':n,'counter_word':c,'direction':'mixed','raw':actions,'tail':None,'parent_recipe':None,
               'symbolic':' -> '.join('S['+a+']' for a in actions),'representation':'primitive route','wabbit':None,'run':run,
               'endpoint':end,'proof':{'status':'verified','expanded_equals_raw':True,'trace_equals_raw':trace==trace2,'hash':digest(actions),'mode':'scheduled route replay'}}
            d['recipes'][key]=r; out.append(key)
            self.event('path',f'{key}: mixed route '+('returns to 0' if not end else 'reaches '+str(end)),{'recipe':key,'endpoint':end,'not_circle_measurement':True},c,run)
        return out
    def tick(self,run):
        d=self.data; c=d['counter']+'S'; n=number(c); d['counter']=c
        self.event('counter',f'0 successor chain makes {n} available',{'symbolic':c,'previous':c[:-1]},c,run)
        self.role('counter','successor word extended',c,run)
        direction=self.advance_direction(c,run)
        recipes=[self.radial(a,c,run) for a in list(d['ring'])]
        recipes+=self.mixed(c,run)
        self.role('S-step',recipes[0],c,run)
        d['counters'][str(n)]={'id':n,'symbolic':c,'predecessor':n-1,'new_direction':direction,'recipes':recipes,'ring':list(d['ring']),'split_events':sum(1 for a in d['directions'].values() if a['depth']>0),'run':run}
    def run(self,start,finish):
        if start<1 or finish<start: raise ValueError('Use positive inclusive start <= finish.')
        current=number(self.data['counter'])
        if start>current+1: raise ValueError(f'Gap: next available counter is {current+1}.')
        if finish>100: raise ValueError('Prototype safety limit: 100 counters per archive. Use a separate experimental archive for other tests.')
        d=self.data; rid=len(d['runs'])+1; before=len(d['discoveries']); saved=copy.deepcopy(d)
        try:
            for n in range(start,finish+1):
                if n<=current:
                    errors=self.verify(n,n)
                    if errors: raise ValueError('; '.join(errors))
                else: self.tick(rid)
            d['runs'].append({'id':rid,'start':start,'finish':finish,'new_from':max(start,current+1),'discoveries':len(d['discoveries'])-before,'time':now()})
            d['debug'].append({'time':now(),'message':f'Run {rid}: {start}..{finish}; new discoveries {len(d["discoveries"])-before}'})
            self.save()
        except BaseException:
            self.data=saved; raise
        return d['runs'][-1]
    def verify(self,start=1,finish=None):
        d=self.data; finish=number(d['counter']) if finish is None else finish; errors=[]
        if start<1 or finish<start or finish>number(d['counter']): return ['Invalid replay bounds'] if d['counter'] or finish else []
        for n in range(start,finish+1):
            try:
                row=d['counters'][str(n)]
                if row['symbolic']!='S'*n or row['predecessor']!=n-1: errors.append(f'Counter {n}: invalid successor')
                for rid in row['recipes']:
                    r=d['recipes'][rid]; expanded=self.expand(rid); end,trace=self.replay_actions(expanded); raw_end,raw_trace=self.replay_actions(r['raw'])
                    if expanded!=r['raw'] or digest(expanded)!=r['proof']['hash'] or end!=r['endpoint'] or trace!=raw_trace or r['proof']['status']!='verified': errors.append(rid+': replay mismatch')
                    if r['kind']=='radial':
                        if r['counter']!=n or r['raw']!=[r['direction'] for _ in row['symbolic']]: errors.append(rid+': radial identity mismatch')
                        w=d['wabbits'][r['wabbit']]
                        if w['recipe']!=rid or w['endpoint']!=end or w['counter']!=n or w['direction']!=r['direction']: errors.append(rid+': wabbit mismatch')
                        if w['predecessor'] and d['wabbits'][w['predecessor']]['recipe']!=r['parent_recipe']: errors.append(rid+': lineage mismatch')
                        if r['parent_recipe'] and self.step(d['recipes'][r['parent_recipe']]['endpoint'],r['direction'])!=end: errors.append(rid+': cached shortcut mismatch')
            except (KeyError,ValueError,TypeError,RecursionError) as e: errors.append(f'Counter {n}: {e}')
        return errors

def fmtpos(pos):
    return '0 (origin)' if not pos else ' + '.join(f'{v}*{k}' for k,v in sorted(pos.items()))

def shorten(items,limit=18):
    return ' '.join(items) if len(items)<=limit else ' '.join(items[:limit//2])+f' ... [{len(items)} actions] ... '+' '.join(items[-limit//2:])

def draw(engine,r):
    _,trace=engine.replay_actions(r['raw'])
    if any(set(p)-{'x','y'} for p in trace):
        print('  SYMBOLIC RAY (not a measured geometric angle)')
        print('  0 ' + ' '.join('--o' for _ in r['raw'][:12]) + (' ...' if len(r['raw'])>12 else '') + '  END')
        print('  Direction:',r['direction'],' | endpoint:',fmtpos(r['endpoint']))
        info=engine.data['directions'][r['direction']]
        print('  Direction address:',info['symbol'],'| split depth:',info['depth'])
        return
    pts=[(p.get('x',0),p.get('y',0)) for p in trace]; xs=[p[0] for p in pts]+[0]; ys=[p[1] for p in pts]+[0]
    lo,hi=min(xs)-1,max(xs)+1; bottom,top=min(ys)-1,max(ys)+1
    if hi-lo>30 or top-bottom>20:
        print('  Plane exceeds display bounds; showing endpoints and route instead.')
        print('  0 ->',fmtpos(r['endpoint'])); return
    print('  PLANE (x,y; cardinal seed lattice; o=visited, *=end, O=origin)')
    print('       +y')
    for y in range(top,bottom-1,-1):
        line=[]
        for x in range(lo,hi+1):
            p=(x,y)
            char='@' if p==pts[-1]==(0,0) else '*' if p==pts[-1] else 'O' if p==(0,0) else 'o' if p in pts else '+' if x==0 and y==0 else '|' if x==0 else '-' if y==0 else '.'
            line.append(char)
        print(f' {y:>3}   '+ ' '.join(line))
    print('       x from',lo,'to',hi,'(one step per column)  +x')
    if pts[-1]==(0,0): print('  @ = origin AND endpoint')

def print_recipe(e,r,plane=True):
    print('\n  RECIPE',r['id'],'|',r['kind'],'| generation',r['counter'])
    print('  SYMBOLIC DATA (not a numerical expression evaluator)')
    print('    Expression :',r['symbolic'])
    print('    Counter word:',r['counter_word'] or '0')
    print('    Search path:',shorten(['S['+a+']' for a in r['raw']]))
    print('    Direction  :',r['direction'])
    if r['direction'] in SEEDS: print('    I address  :', 'origin orientation E' if r['direction']=='E' else 'I '*SEEDS.index(r['direction'])+'from E (seed graph)')
    elif r['direction']!='mixed': print('    I address  :',e.data['directions'][r['direction']]['symbol'])
    print('    Endpoint   :',fmtpos(r['endpoint']))
    print('    Recipe form:',r['representation'])
    print('    Parent     :',r['parent_recipe'] or 'none')
    if r['parent_recipe']: print('    Shortcut   : cached parent endpoint + one S (checked against raw walk)')
    print('    Replay     :',r['proof']['status'],'|',r['proof']['mode'])
    if r['wabbit']:
        w=e.data['wabbits'][r['wabbit']]; print('  WABBIT DATA')
        print('    Identity   :',w['id'],'| parent:',w['parent'] or 'none')
        print('    Even splits:',w['even_splits'],'(symbolic subdivision depth)')
        print('    Founder at :',fmtpos(w['founding_position']))
        print('    Start at   :',fmtpos(w['start']))
        print('    Update     :',w['relocation'])
    if plane: draw(e,r)

def counter_view(e,n):
    if n==0:
        print('\n  COUNTER 0 | symbolic origin | successor word: empty')
        print('  Initial state; reset target. No geometric claims.'); print('  Master wabbit:',e.data['master']['id'],'| supplied coordinator'); return
    row=e.data['counters'].get(str(n))
    if not row: print(f'Counter {n} is not yet available.'); return
    print('\n'+'='*54); print(f' COUNTER {n} | SYMBOLIC CLASS: COUNTER GENERATION')
    print('  Counter word:',row['symbolic'],'| predecessor:',row['predecessor'])
    print('  New direction:',row['new_direction'],'| total split events:',row['split_events'])
    print('  Direction ring:', ' -> '.join(row['ring'])+(' -> '+row['ring'][0] if n>=4 else ' (open)'))
    if n>=4: print('  I topology: E -> N -> W -> S -> E (seed closure)')
    print('  Recorded recipes:',len(row['recipes']))
    for rid in row['recipes']: print_recipe(e,e.data['recipes'][rid])

def discovery_view(e,items):
    print(f'\nDISCOVERIES / EVIDENCE RECORDS ({len(items)})')
    if not items: print('  No records in this selection.')
    for d in items:
        print(f" {d['id']} | run {d['run']} | counter {d['counter']} | {d['class']}")
        print('   '+d['description']); print('   Evidence:',json.dumps(d['evidence'],ensure_ascii=True,sort_keys=True))

HELP = '''
================== GENESIS HELP ==================
  help / ?                     This full command list
  status                       Archive and current counter summary
  run [1 10] / start [1 10]    Inclusive exploration boundaries
  run 1 10                     Same, without brackets
  run                          Advance one successor (resume)
  lookup 1 / 1                 All recipes & data born at counter 1
  lookup [1 4]                 All counter generations in range
  lookup class                 List separate searchable data classes
  lookup class counter 1       Counter generation 1
  lookup class recipe R1:E     Exact recipe, symbolic data & plane
  lookup class recipe          All recipe IDs and symbolic expressions
  lookup class wabbit W1:E     Wabbit identity / ancestry / recipe
  lookup class direction E     Direction identity and symbolic split
  lookup class endpoint 0      Recipes ending at origin
  lookup class endpoint 1      Radial recipes of length 1 (any ray)
  lookup class master          Show 0 coordinator record
  lookup class slot            Open and filled subdivision slots
  lookup class role            Recorded operation roles
  lookup class counter         Counter index
  lookup path R4:E             Draw a recipe path & show proof
  lookup discovered            All discovery records
  discover / discovered        Same discovery list
  discover recent 1            Discoveries from most recent 1 run(s)
  discover class split         Filter by discovery class
  lookup discovered recent 1   Equivalent recent lookup
  runs                         List run boundaries and discovery totals
  save                         Save archive (runs also auto-save)
  clear                        Clear screen, never erase discoveries
  debug help                   Full separate debug prompt list
  exit / quit                  Exit safely
  Brackets optional; IDs are shown by class lookup. Commands ignore
  case; IDs are normalized to uppercase. No network required.
=================================================='''
DEBUG = '''
=================== DEBUG HELP ===================
  debug help                   This list
  debug verify                 Replay all recorded counter recipes
  debug replay [1 4]           Replay inclusive counter range
  debug state                  Archive structural counts and checksum
  debug slots                  Unresolved / filled subdivision slots
  debug lineage W4:E           Follow wabbit parents to founder
  debug log                    Show debug messages
  debug clear                  Clear ONLY debug messages; save archive
  debug limits                 Show active prototype limitations
=================================================='''
LIMITS = '''Stage 1 limits:
  Four-state orientation and cardinal lattice are supplied primitives.
  Splits are symbolic equal subdivisions; no measured angles, circles,
  radius/diameter relationship, circumference or pi proof.
  Radial routes reuse parent recipes; raw evidence retained. Compression
  is structural, not an established arithmetic multiplication shortcut.
  Mixed routes are scheduled examples on the seed lattice; no autonomous
  general U-slot expression search or emergent complex arithmetic yet.
  The split scheduler and reset-to-origin are supplied mechanisms.
  Split count is lineage depth; total events shown separately.
  100 counter safety cap, no archive compaction; replay is deterministic,
  not independent mathematical discovery. No self-repair or multi-agent concurrency.'''

def bounds(args):
    s=' '.join(args).strip(); s=s.replace('[',' ').replace(']',' ').replace(',',' ')
    a=s.split()
    if len(a) not in (1,2) or any(not re.fullmatch(r'\d+',x) for x in a): raise ValueError('Use a number or inclusive [start finish].')
    start=int(a[0]); finish=int(a[-1]);
    if finish<start: raise ValueError('Finish must be >= start.')
    return start,finish

def status(e):
    d=e.data; print('\n'+'='*54); print(' '+BUILD); print(' Archive:',e.path); print(' Counter:',number(d['counter']),'| next:',number(d['counter'])+1)
    print(' Directions:',len(d['directions']),'| recipes:',len(d['recipes']),'| wabbits:',len(d['wabbits']))
    print(' Discovery records:',len(d['discoveries']),'| runs:',len(d['runs']),'| roles:',len(d['roles']))
    print(' Type help for commands; debug help for checks.'); print('='*54)

def class_view(e,args):
    d=e.data
    if not args:
        print('Classes: counter, recipe, wabbit, direction, endpoint, slot, role, discovery, master.'); return
    name=args[0].lower(); ident=' '.join(args[1:]).upper()
    if name=='master': print(json.dumps(d['master'],indent=2))
    elif name=='counter':
        if ident: counter_view(e,int(ident))
        else: print('Counter classes:', '0 '+ ' '.join(d['counters']))
    elif name in ('recipe','path'):
        if ident:
            if ident not in d['recipes']: raise ValueError('Unknown recipe: '+ident)
            print_recipe(e,d['recipes'][ident])
        else:
            for k,r in d['recipes'].items(): print(k,'|',r['symbolic'])
    elif name=='wabbit':
        if ident:
            w=d['wabbits'].get(ident)
            if not w: raise ValueError('Unknown wabbit: '+ident)
            print(json.dumps(w,indent=2)); print_recipe(e,d['recipes'][w['recipe']])
        else:
            for k,w in d['wabbits'].items(): print(k,'| parent',w['parent'],'| recipe',w['recipe'])
    elif name=='direction':
        for k,r in d['directions'].items():
            if not ident or ident==k: print(json.dumps(r,indent=2))
        if ident and ident not in d['directions']: raise ValueError('Unknown direction: '+ident)
    elif name=='endpoint':
        if not ident: raise ValueError('Use lookup class endpoint 0 or a radial length.')
        n=int(ident)
        if n<0: raise ValueError('Length must be nonnegative.')
        records=[r for r in d['recipes'].values() if (not r['endpoint'] if n==0 else r['kind']=='radial' and len(r['raw'])==n)]
        print('Endpoint matches:',len(records));
        for r in records: print_recipe(e,r)
    elif name in ('slot','role'):
        records=d['slots'] if name=='slot' else d['roles']
        for k,r in records.items():
            if not ident or k.upper()==ident: print(k,'|',json.dumps(r))
    elif name=='discovery': discovery_view(e,[r for r in d['discoveries'] if not ident or r['class'].upper()==ident])
    else: raise ValueError('Unknown class. Use lookup class.')

def discover(e,args):
    records=e.data['discoveries']
    if args:
        if args[0].lower()=='recent':
            count=int(args[1]) if len(args)==2 else 1
            if count<1 or len(args)>2: raise ValueError('Use discover recent 1 (positive run count).')
            ids={r['id'] for r in e.data['runs'][-count:]}; records=[d for d in records if d['run'] in ids]
        elif args[0].lower()=='class' and len(args)==2: records=[d for d in records if d['class']==args[1].lower()]
        else: raise ValueError('Use discover recent 1 or discover class split.')
    discovery_view(e,records)

def command(e,line):
    a=shlex.split(line)
    if not a: return True
    cmd=a.pop(0).lower(); d=e.data
    if cmd in ('quit','exit','q'): return False
    if cmd in ('help','?'): print(HELP)
    elif cmd=='status': status(e)
    elif cmd in ('run','start'):
        n=number(d['counter'])+1; s,f=bounds(a) if a else (n,n); r=e.run(s,f)
        print(f"Run {r['id']} complete: {s}..{f} | {r['discoveries']} new discovery records | saved.")
        status(e)
    elif cmd in ('discover','discovered'): discover(e,a)
    elif cmd=='lookup' or cmd.isdigit():
        if cmd.isdigit(): a.insert(0,cmd)
        if not a: print('Use lookup 1, lookup [1 4], lookup class or lookup discovered.')
        elif a[0].lower() in ('discover','discovered'): discover(e,a[1:])
        elif a[0].lower()=='class': class_view(e,a[1:])
        elif a[0].lower() in ('path','recipe'): class_view(e,['recipe']+a[1:])
        else:
            s,f=bounds(a)
            if f>number(d['counter']): raise ValueError(f'Available counter boundary: 0..{number(d["counter"])}')
            for n in range(s,f+1): counter_view(e,n)
    elif cmd=='runs':
        for r in d['runs']: print(f"Run {r['id']} | {r['start']}..{r['finish']} | {r['discoveries']} discoveries | {r['time']}")
        if not d['runs']: print('No runs yet.')
    elif cmd=='save': e.save(); print('Archive saved:',e.path)
    elif cmd=='clear': print('\033[2J\033[H',end='') if sys.stdout.isatty() else print('(Screen clearing skipped for redirected output.)'); status(e)
    elif cmd=='debug':
        sub=a.pop(0).lower() if a else 'help'
        if sub=='help': print(DEBUG)
        elif sub in ('verify','replay'):
            s,f=bounds(a) if a else (1,number(d['counter']))
            errors=e.verify(s,f); print('REPLAY FAIL: '+'; '.join(errors) if errors else f'REPLAY PASS | counters {s}..{f} | {sum(len(d["counters"][str(n)]["recipes"]) for n in range(s,f+1))} recipes')
            if errors: e.last_error='; '.join(errors)
        elif sub=='state': status(e); print('Data checksum:',digest(d),'| schema:',SCHEMA)
        elif sub=='slots': class_view(e,['slot'])
        elif sub=='lineage':
            if len(a)!=1: raise ValueError('Use debug lineage W4:E')
            w=a[0].upper(); seen=set()
            while w:
                if w in seen: raise ValueError('Lineage cycle')
                seen.add(w); record=d['wabbits'].get(w)
                if not record: raise ValueError('Unknown wabbit '+w)
                print(w,'|',fmtpos(record['endpoint']),'|',record['relocation']); w=record['parent']
        elif sub=='log':
            for row in d['debug']: print(row['time'],row['message'])
            if not d['debug']: print('Debug log empty.')
        elif sub=='clear': d['debug'].clear(); e.save(); print('Debug messages cleared. Discovery archive preserved.')
        elif sub=='limits': print(LIMITS)
        else: raise ValueError('Unknown debug prompt. Use debug help.')
    else: raise ValueError('Unknown command. Type help.')
    return True

def main():
    p=argparse.ArgumentParser(description=BUILD); p.add_argument('--archive',default=DEFAULT); p.add_argument('--command','-c',action='append',help='Run a command; repeat for multiple commands'); args=p.parse_args()
    try: e=Engine(args.archive)
    except (ValueError,OSError,KeyError,TypeError) as exc: print('Archive load failed:',exc,file=sys.stderr); return 1
    status(e)
    if args.command:
        for line in args.command:
            try:
                if not command(e,line): break
                if e.last_error: return 1
            except (ValueError,KeyError,OSError,IndexError) as exc: print('ERROR:',exc,file=sys.stderr); return 1
        return 0
    print(' Welcome, search wabbits! Type help to navigate.')
    while True:
        try:
            if not command(e,input('\nGenesis > ')): break
        except (EOFError,KeyboardInterrupt): print('\nExiting. Completed runs are saved.'); break
        except (ValueError,KeyError,OSError,IndexError) as exc: print('ERROR:',exc)
    return 0

if __name__=='__main__': sys.exit(main())
