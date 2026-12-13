#!/usr/bin/env python3
"""EIE Genesis v0.4.0 / Stage 4 — unary cell exploration.
Revision: Stage 1 radial; Stage 2 inherited I/S; Stage 3 supplied rational arithmetic;
Stage 4 replaces mathematical execution with unary cell rewriting and generic slots.
Host primitives (supplied): successor, cardinal turn, cell replication/cancellation,
scoped equal refinement, scoped repetition, concatenation, equality, search policy.
No arithmetic-library evaluator. Labels are observations, not execution operators.
"""
import json, os, hashlib, sys, shlex, tempfile
from pathlib import Path
BUILD='EIE Genesis v0.4.0 / Stage 4'; SCHEMA='genesis-4'; DEFAULT='eie_genesis_v0_4_0_archive.json'
ONE='1'; ZERO=''; HEADINGS=('+' ,'i','-','-i'); NEXT={'+':'i','i':'-','-':'-i','-i':'+'}
# All mathematical quantities below are words. Host integers only index, label,
# schedule, display sizes, and address files. No native numeric arithmetic evaluates paths.
def copies(word, count):
    out=''
    for mark in count: out+=word
    return out

def consume(word, chunk):
    if not chunk: raise ValueError('empty group')
    groups=''
    while word.startswith(chunk):
        word=word.removeprefix(chunk); groups+=ONE
    return groups,word

def cancel(a,b):
    matched=''.join(x for x,y in zip(a,b))
    return a.removeprefix(matched),b.removeprefix(matched)

def reduce_word(sign,n,d):
    if not d: raise ValueError('zero cell grid')
    if not n: return ['', '', ONE]
    # Euclidean remainder by repeated word removal, not integer division.
    a,b=n,d
    while b:
        _,r=consume(a,b); a,b=b,r
    p,r=consume(n,a); q,s=consume(d,a)
    if r or s: raise ValueError('group reconstruction failed')
    return [sign,p,q]

def z(): return ['', '', ONE]
def unit(): return ['+', ONE, ONE]
def append_cells(a,b):
    # Common refinement: replicate each existing cell into the other's grid.
    sa,na,da=a; sb,nb,db=b
    left=copies(na,db); right=copies(nb,da); grid=copies(da,db)
    if sa==sb: return reduce_word(sa,left+right,grid)
    left,right=cancel(left,right)
    return reduce_word(sa if left else sb,left or right,grid)

def negate(v): return [('-' if v[0]=='+' else '+' if v[0]=='-' else ''),v[1],v[2]]
def refine(v,word): return reduce_word(v[0],v[1],copies(v[2],word))
def origin(h='+'): return [z(),z(),h]
def frac(v):
    s,n,d=v
    if not n: return '0'
    return ('-' if s=='-' else '')+str(len(n))+('/'+str(len(d)) if d!=ONE else '')

def decimal(v):
    # Display only: ten-fold cell replication and repeated grouping; no numeric division.
    s,n,d=v; whole,rem=consume(n,d); out=str(len(whole)); seen={}; digits=[]
    while rem and rem not in seen and len(digits)<64:
        seen[rem]=len(digits); g,rem=consume(copies(rem,'1111111111'),d); digits.append(str(len(g)))
    if rem in seen:
        j=seen[rem]; tail=''.join(digits[:j])+'('+''.join(digits[j:])+')'
    else: tail=''.join(digits)+('...' if rem else '')
    return ('-' if s=='-' else '')+out+'.'+(tail or '0')

def coord(s):
    x,y,h=s; a=frac(x); b=frac(y)
    if b=='0': return a
    b={'1':'i','-1':'-i'}.get(b,b+'i')
    return b if a=='0' else a+('' if b.startswith('-') else '+')+b

def digest(d): return hashlib.sha256(json.dumps(d,sort_keys=True,separators=(',',':')).encode()).hexdigest()
def atom(t): return [t]
def seq(*p): return ['SEQ',*p]
def wrap(t,w,p): return [t,w,p]
def ref(k): return ['REF',k]
def pretty(p):
    t=p[0]
    if t in ('S','I'): return t
    if t=='REF': return p[1]
    if t=='SEQ': return '('+' '.join(map(pretty,p[1:]))+')'
    return t+'['+str(len(p[1]))+']('+pretty(p[2])+')'

class Engine:
    def __init__(self,path):
        self.path=Path(path)
        self.d=dict(build=BUILD,schema=SCHEMA,word='',functions={},paths={},wabbits={'W0':dict(born=0,parents=[],kind='origin',paths=[],size=[])},runs=[],discoveries=[],counters={},frontier=None,sectors=[dict(word=ONE,ids=['W0'])],debug=[],orientations={'+':None},spin=None)
        if self.path.exists():
            v=json.loads(self.path.read_text()); d=v['data']
            if v['checksum']!=digest(d) or d['schema']!=SCHEMA or d['build']!=BUILD: raise ValueError('Archive mismatch; original untouched')
            self.d=d
    @property
    def n(self): return len(self.d['word'])
    def save(self):
        self.path.parent.mkdir(parents=True,exist_ok=True); fd,p=tempfile.mkstemp(dir=self.path.parent,prefix='.genesis4-')
        try:
            with os.fdopen(fd,'w') as f: json.dump(dict(data=self.d,checksum=digest(self.d)),f,separators=(',',':')); f.flush(); os.fsync(f.fileno())
            os.replace(p,self.path)
        finally:
            if os.path.exists(p): os.unlink(p)
    def event(self,kind,**kw): self.d['discoveries'].append(dict(counter=self.n,kind=kind,**kw))
    def execute(self,p,start=None,trace=None,unit_cell=None,refs=None):
        s=origin() if start is None else start; trace=[] if trace is None else trace; u=unit() if unit_cell is None else unit_cell; refs=[] if refs is None else refs
        t=p[0]
        if t=='REF':
            refs.append(p[1]); return self.execute(self.d['functions'][p[1]]['program'],s,trace,u,refs)
        if t=='SEQ':
            for q in p[1:]: s=self.execute(q,s,trace,u,refs)
            return s
        if t=='REPEAT':
            for _ in p[1]: s=self.execute(p[2],s,trace,u,refs)
            return s
        if t=='SPLIT': return self.execute(p[2],s,trace,refine(u,p[1]),refs)
        x,y,h=s
        if t=='I': out=[x,y,NEXT[h]]
        elif t=='S':
            if h=='+': out=[append_cells(x,u),y,h]
            elif h=='i': out=[x,append_cells(y,u),h]
            elif h=='-': out=[append_cells(x,negate(u)),y,h]
            else: out=[x,append_cells(y,negate(u)),h]
        else: raise ValueError('unknown primitive '+t)
        trace.append([t,u,out]); return out
    def refs(self,p):
        if p[0]=='REF': return [p[1]]
        if p[0]=='SEQ': return [k for q in p[1:] for k in self.refs(q)]
        if p[0] in ('REPEAT','SPLIT'): return self.refs(p[2])
        return []
    def count_slots(self,p):
        # Slot count is syntax bookkeeping, not mathematical execution.
        if p[0] in ('S','I','REF'): return 1
        if p[0]=='SEQ': return sum(self.count_slots(q) for q in p[1:])
        return 1+self.count_slots(p[2])
    def record(self,p,start,parent,lane,owner):
        d=self.d; tr=[]; refs=[]; end=self.execute(p,start,tr,refs=refs)
        k='P'+str(len(d['paths'])+1); r=dict(id=k,counter=self.n,program=p,start=start,end=end,trace=tr,parent=parent,lane=lane,owner=owner,refs=refs,slots=self.count_slots(p)); d['paths'][k]=r
        d['wabbits'].setdefault(owner,dict(born=self.n,parents=[],kind='search',paths=[],size=[]))['paths'].append(k)
        return k
    def earn(self,p,k):
        d=self.d; key=digest(p)
        if any(f['key']==key for f in d['functions'].values()): return None
        r=d['paths'][k]; f='F'+str(len(d['functions'])+1); wid='W'+f
        # Store exact executable sequence; independent replay checks evidence and no future refs.
        tr=[]; e=self.execute(p,r['start'],tr)
        if e!=r['end'] or tr!=r['trace']: raise ValueError('replay failure')
        parents=list(dict.fromkeys([r['owner']]+['W'+x for x in self.refs(p)]))
        d['functions'][f]=dict(key=key,program=p,proof=k,born=self.n,parents=parents,uses=[])
        d['wabbits'][wid]=dict(born=self.n,parents=parents,kind='function',paths=[k],size=[])
        self.event('function',function=f,path=k,expression=pretty(p),end=coord(e)); return f
    def observe(self,k):
        # Descriptive recognizer only. No result enters execution via these labels.
        r=self.d['paths'][k]; p=r['program']; start=r['start']; end=r['end']; trace=r['trace']; tags=[]
        if len(trace)>1 and end[:2]==start[:2] and any(t[0]=='S' for t in trace): tags.append('return/cancellation')
        if any(t[0]=='S' and t[1][2]!=ONE for t in trace): tags.append('fractional placement')
        if p[0]=='SEQ': tags.append('composition')
        if p[0]=='REPEAT': tags.append('repeated execution')
        if p[0]=='SPLIT': tags.append('equal refinement')
        if r['refs']: tags.append('shared function reuse')
        if tags: self.event('observation',path=k,tags=tags,coordinate=coord(end),decimal=[decimal(v) for v in end[:2]])
    def split_wabbits(self,word):
        # Binary sector genealogy: equal halves arise from cell replication. Sector
        # addresses are symbolic, not claims of Euclidean fractional-angle motion.
        d=self.d; prev=d['sectors'][-1]; newword=copies(prev['word'],'11')
        if newword!=word: return
        ids=[]; v=reduce_word('+',ONE,newword); number=decimal(v).rstrip('0').rstrip('.')
        for parent in prev['ids']:
            for _ in '11':
                wid='W'+number+':'+str(len(ids)+1); h=HEADINGS[len(ids)%4]
                d['wabbits'][wid]=dict(born=self.n,parents=[parent],kind='fractional sector',paths=[],size=v,heading=h)
                k=self.record(wrap('SPLIT',newword,atom('S')),origin(h),None,'sector step',wid); self.observe(k); ids.append(wid)
        d['sectors'].append(dict(word=newword,ids=ids)); self.event('sector split',parents=prev['ids'],children=ids,width=frac(v))
    def tick(self):
        d=self.d; d['word']+=ONE; w=d['word']; n=self.n; owner='W'+str(n); previous=d['frontier']; before=list(d['functions']); first=len(d['paths']); start=origin() if previous is None else d['paths'][previous]['end']
        d['wabbits'][owner]=dict(born=n,parents=['W'+str(n-1)] if n>1 else ['W0'],kind='counter',paths=[],size=[])
        # Generic grammar: compose either order, scope repetition/refinement over
        # available programs, and remix learned functions. No named arithmetic cases.
        S=atom('S'); I=atom('I'); atoms=[S,I]; candidates=list(atoms)
        # Previously earned functions selected by age and rotating address, with a bounded per-generation budget.
        chosen=list(dict.fromkeys(before[:3]+before[-4:]+([before[(n-1)%len(before)]] if before else [])))
        atoms+= [ref(f) for f in chosen]
        for a in atoms:
            for t in ('REPEAT','SPLIT'): candidates.append(wrap(t,w,a))
        for a in atoms:
            for b in (S,I):
                candidates.extend((seq(a,b),seq(b,a)))
        # Enumerate both orders of the two structural slot constructors on each primitive.
        # This naturally includes equal refinement of repeated steps, without a quotient target.
        for a in (S,I):
            for t in ('REPEAT','SPLIT'):
                for u in ('REPEAT','SPLIT'): candidates.append(wrap(t,w,wrap(u,w,a)))
        # Cross-generation slot operands, not a preselected answer.
        if n>1:
            old=w[:-1]
            for t in ('REPEAT','SPLIT'):
                for u in ('REPEAT','SPLIT'):
                    candidates.extend((wrap(t,w,wrap(u,old,S)),wrap(t,old,wrap(u,w,S))))
        if len(chosen)>1:
            a,b=map(ref,chosen[-2:]); candidates.extend((seq(a,b),seq(b,a)))
        # Exhaustive primitive slot strings through depth five as capacity opens.
        # Later depth grows through reference composition, not raw exponential search.
        words=[[]]
        for _ in range(min(n,5)):
            words=[v+[a] for v in words for a in (S,I)]
        if 2<=n<=5: candidates.extend(seq(*v) for v in words)
        # Origin experiments and inherited descendant trials use the same VM.
        seen=set(); new=[]; proofs=[]
        for p in candidates:
            key=digest(p)
            if key in seen or self.count_slots(p)>n: continue
            seen.add(key)
            # Host workload guard: bound expansion per candidate, not number of runs.
            if self.cost(p)>max(128, n*12):
                self.event('deferred',expression=pretty(p),reason='action budget'); continue
            # Cap refinement cell growth per packet; deferred candidates are logged.
            if self.grid_cost(p)>max(256,n*24):
                self.event('deferred',expression=pretty(p),reason='grid budget'); continue
            k=self.record(p,origin(),None,'ordinary slot search',owner); proofs.append(k); self.observe(k)
            for f in set(d['paths'][k]['refs']): d['functions'][f]['uses'].append(k)
            # Retain novel syntax with actual replay; primitive atoms are supplied, not earned.
            if p[0] not in ('S','I'):
                f=self.earn(p,k)
                if f: new.append(f)
        # Shared interaction: test all distinct orders of two copies of a callable
        # and two turn slots. Selection is based on syntax and workload, not a
        # desired answer. This includes reversal and non-reversal orders.
        if n>=4:
            for f in new[:]:
                p=d['functions'][f]['program']
                if p[0] not in ('SPLIT','REPEAT') or p[2][0] not in ('SPLIT','REPEAT') or self.cost(p)>n*2: continue
                sample=d['paths'][d['functions'][f]['proof']]
                if not any(t[0]=='S' for t in sample['trace']): continue
                a=ref(f)
                for bits in ('AAII','AIAI','AIIA','IAAI','IAIA','IIAA'):
                    p2=seq(*(a if b=='A' else I for b in bits))
                    if self.cost(p2)>max(128,n*12) or self.grid_cost(p2)*max(len(v[2]) for v in start[:2])>4096:
                        self.event('deferred',expression=pretty(p2),reason='interaction workload'); continue
                    wid=owner+':'+str(len(d['wabbits'])+1)
                    d['wabbits'][wid]=dict(born=n,parents=[owner,'W'+f]+([d['paths'][previous]['owner']] if previous else []),kind='interaction',paths=[],size=[])
                    k=self.record(p2,start,previous,'slot order interaction',wid); self.observe(k)
                    d['functions'][f]['uses'].append(k)
                    if d['paths'][k]['end'][:2]==start[:2]: self.event('reversal witness',path=k,function=f,order=bits,position=coord(start))
        # Every generation consumes a newly communicated function from this search
        # in a new route at the previous birth endpoint, with alternate slot order.
        if new and n>=2:
            moving=[f for f in new if d['paths'][d['functions'][f]['proof']]['end'][:2]!=origin()[:2]]
            fractional=[f for f in moving if any(t[0]=='S' and t[1][2]!=ONE for t in d['paths'][d['functions'][f]['proof']]['trace'])]
            # Keep inherited cell grids tractable; this is a host workload guard.
            # Prefer fractional movement whose actual endpoints remain affordable.
            selected=None
            for f in sorted(fractional,key=lambda k:self.grid_cost(ref(k)))+moving+new:
                a=ref(f)
                if self.cost(a)>max(128,n*12) or self.grid_cost(a)*max(len(v[2]) for v in start[:2])>512: continue
                options=[seq(I,a),seq(a,I)]
                ends=[self.execute(p,start) for p in options]
                if all(max(len(v[2]) for v in end[:2])<=32 for end in ends) and any(end[:2]!=start[:2] for end in ends):
                    selected=f; break
            options=[seq(I,ref(selected)),seq(ref(selected),I)] if selected else []
            prevprog=d['paths'][previous]['program'] if previous else None
            for p in options:
                if p==prevprog or self.cost(p)>max(128,n*12): continue
                wid=owner+':'+str(len(d['wabbits'])+1)
                d['wabbits'][wid]=dict(born=n,parents=[owner]+([d['paths'][previous]['owner']] if previous else [])+['W'+f for f in self.refs(p)],kind='tangent',paths=[],size=[])
                k=self.record(p,start,previous,'inherited tangent',wid); self.observe(k)
                for f in set(d['paths'][k]['refs']): d['functions'][f]['uses'].append(k)
                d['frontier']=k
        if d['frontier'] is None: d['frontier']=proofs[0]
        self.split_wabbits(w)
        # W0 actually turns at the origin. Each newly visited heading is exposed
        # as a path reference for outward sweep, rather than assigning coordinates.
        spin=d['spin']; spinstart=origin() if spin is None else d['paths'][spin]['end']
        k=self.record(I,spinstart,spin,'zero spin','W0'); d['spin']=k
        h=d['paths'][k]['end'][2]; d['orientations'].setdefault(h,k)
        if h=='+': self.event('rotation closure',path=k,orientation=h)
        for h,anchor in d['orientations'].items():
            p=S if n==1 else wrap('REPEAT',w,S); astart=origin() if anchor is None else d['paths'][anchor]['end']; k=self.record(p,astart,anchor,'sweep',owner)
        ids=list(d['paths'])[first:]; d['counters'][str(n)]=dict(word=w,paths=ids,functions=new,available=before,slots=n)
        d['runs'].append(dict(counter=n,paths=len(ids),new_functions=len(new))); self.save()
        print('Run',n,'| paths',len(ids),'| new functions',len(new),'| shared',len(d['functions']),'| saved',flush=True)
    def cost(self,p):
        t=p[0]
        if t=='REF': return self.cost(self.d['functions'][p[1]]['program'])
        if t=='SEQ': return sum(map(self.cost,p[1:]))
        if t=='REPEAT': return len(p[1])*self.cost(p[2])
        if t=='SPLIT': return self.cost(p[2])
        return 1
    def grid_cost(self,p):
        t=p[0]
        if t=='REF': return self.grid_cost(self.d['functions'][p[1]]['program'])
        if t=='SEQ': return max(map(self.grid_cost,p[1:]),default=1)
        if t=='SPLIT': return len(p[1])*self.grid_cost(p[2])
        if t=='REPEAT': return self.grid_cost(p[2])
        return 1
    def verify(self,lo=1,hi=None):
        hi=self.n if hi is None else hi; count=0
        for k,r in self.d['paths'].items():
            if not lo<=r['counter']<=hi: continue
            if r['parent'] and r['start']!=self.d['paths'][r['parent']]['end']: raise ValueError(k+' parent mismatch')
            tr=[]; refs=[]; end=self.execute(r['program'],r['start'],tr,refs=refs)
            if end!=r['end'] or tr!=r['trace'] or refs!=r['refs']: raise ValueError(k+' replay mismatch')
            count+=1
        for f,v in self.d['functions'].items():
            if digest(v['program'])!=v['key'] or self.d['paths'][v['proof']]['program']!=v['program']: raise ValueError(f+' proof mismatch')
            for k in v['uses']:
                if f not in self.d['paths'][k]['refs']: raise ValueError(f+' use mismatch')
        return count

HELP='''GENESIS HELP
 run 10        ten new generations (run = one)
 run 1 10      inclusive new range
 3             counter 3; 1 4 = range
 wabbit 3      wabbit, descendants, paths and functions
 wabbit 0.5    fractional wabbits (wabbit 0 = origin)
 wabbit        list identities
 path 3        paths by generation; path P3 = exact path
 slots 3       expressions and capacity
 operations    earned callable programs and actual reuse
 division 10   fractional/repetition observations for generation 10
 splits        fractional sector genealogy
 sweep         directional sweep
 circle        geometry status
 endpoint 1+i  matching paths
 discovered    discovery list; recent 1 = last run
 runs          run history; status = summary
 class         lookup classes; clear = screen; save = archive
 debug help    diagnostic prompts; exit = quit
'''
DEBUG='''DEBUG HELP
 debug verify       replay all records
 debug replay 1 4   inclusive generation range
 debug state        counts and checksum
 debug lineage 3    parents of W3
 debug slots 3      workspace
 debug log          errors
 debug clear        clear errors, not evidence
 debug limits       supplied mechanisms and limitations
'''
LIMITS='''Supplied: I quarter-turn topology, S displacement as cell append/cancel,
equal cell refinement, repeated execution, generic sequence construction, equality,
word reduction, scheduling and decimal display. These are not earned operators.
Arithmetic labels are observations; no Fraction, Decimal, math, eval or numeric
quotient evaluator. Function proofs establish execution at recorded states, not
universal mathematical theorems or speedup. Fractional sectors are symbolic;
no exact fractional angle motion, circular metric, pi, or general complex arithmetic.
Bounded per-generation search, inherited grid and expansion guards, raw primitive depth five; not exhaustive at larger
sizes. Function library selection is supplied; not all functions are guaranteed reused.
No fixed run-count limit; storage/time and host memory remain finite. New archive only.
'''
def status(e):
    d=e.d; print('\n'+BUILD+' | counter',e.n,'| paths',len(d['paths']),'| functions',len(d['functions']),'| wabbits',len(d['wabbits']),'| archive',e.path)
def pathview(e,k):
    r=e.d['paths'][k]; print('\n',k,'|',r['owner'],'|',r['lane'],'| parent',r['parent'] or 'origin'); print(' SYMBOLIC:',pretty(r['program']),'| slots',r['slots']); print(' Start:',coord(r['start']),'heading',r['start'][2],'| end:',coord(r['end']),'heading',r['end'][2]); print(' Exact cells:',r['end'][:2],'| decimal:',*[decimal(v) for v in r['end'][:2]]); print(' References:',', '.join(dict.fromkeys(r['refs'])) or 'none');
    print(' Path:',coord(r['start'])+'['+r['start'][2]+']',' -> '+' -> '.join(t[0]+':'+coord(t[2])+'['+t[2][2]+']' for t in r['trace']))
    print(' Plane (symbolic axes):\n        i\n        |\n  - ----0---- +\n        |\n       -i'); print(' Recorded endpoint:',coord(r['end']))
    # Render actual integer traces on a bounded grid; fractional traces remain exact text.
    points=[r['start']]+[t[2] for t in r['trace']]; xy=[]
    for st in points:
        if any(v[2]!=ONE for v in st[:2]): return
        xy.append(tuple((-len(v[1]) if v[0]=='-' else len(v[1])) for v in st[:2]))
    xs,ys=zip(*xy); l,h=min(*xs,0),max(*xs,0); b,t=min(*ys,0),max(*ys,0)
    if h-l>36 or t-b>20: return
    for y in range(t,b-1,-1): print(f'{y:4} '+''.join('*' if (x,y)==xy[-1] else 'A' if (x,y)==xy[0] else 'o' if (x,y) in xy else '+' if x==y==0 else '|' if x==0 else '-' if y==0 else '.' for x in range(l,h+1)))
    print(' A=start *=end o=visited; x:',l,'..',h)
def wview(e,k):
    w=e.d['wabbits'][k]; print('\n',k,'|',w['kind'],'| born',w['born'],'| parents',w['parents'],'| size',frac(w['size']) if w['size'] else 'n/a'); print(' Children:',', '.join(i for i,x in e.d['wabbits'].items() if k in x['parents']) or 'none');
    for p in w['paths']: pathview(e,p)
    if k=='W0': print(' Discovered orientations:',list(e.d['orientations']),'| sectors:',len(e.d['sectors']))
    if k.startswith('WF'): f=e.d['functions'][k[1:]]; print(' Callable:',pretty(f['program']),'| actual uses:',len(f['uses']))
def command(e,line):
    a=shlex.split(line.replace('[',' ').replace(']',' ')); d=e.d
    if not a:return True
    c=a.pop(0).lower()
    if c in ('exit','quit','q'): return False
    if c in ('help','?'): print(HELP)
    elif c=='status': status(e)
    elif c in ('run','start'):
        if len(a)>2: raise ValueError('run 10 or run 1 10')
        if len(a)==2:
            lo,hi=map(int,a)
            if lo!=e.n+1 or hi<lo: raise ValueError('Start at '+str(e.n+1))
            count=hi-lo+1
        else: count=int(a[0]) if a else 1
        if count<1: raise ValueError('positive run count')
        for _ in range(count): e.tick()
    elif c.isdigit() or c=='lookup':
        if c.isdigit(): a.insert(0,c)
        if a==['discovered']: return command(e,'discovered')
        lo,hi=int(a[0]),int(a[-1]);
        if not 0<=lo<=hi<=e.n: raise ValueError('lookup range 0..'+str(e.n))
        for n in range(lo,hi+1):
            if n==0: wview(e,'W0'); continue
            r=d['counters'][str(n)]; print('\nCOUNTER',n,'| word',r['word'],'| workspace',r['slots']);
            for k in r['paths']: pathview(e,k)
    elif c in ('wabbit','rabbit','w'):
        if not a:
            for k,w in d['wabbits'].items(): print(k,w['kind'],'born',w['born'])
        else:
            k=a[0].upper(); k=k if k.startswith('W') else 'W'+k
            matches=[i for i in d['wabbits'] if i==k or i.startswith(k+':')]
            if not matches: raise ValueError('No wabbit '+k)
            for i in matches:wview(e,i)
    elif c in ('path','recipe'):
        if not a: print(' '.join(d['paths']));return True
        k=a[0].upper()
        for i in d['counters'][k]['paths'] if k.isdigit() else [k]:pathview(e,i)
    elif c=='slots':
        k=a[0] if a else str(e.n); r=d['counters'][k]; print('Workspace',k,'capacity',r['slots'])
        for p in r['paths']:
            x=d['paths'][p]; print(p,pretty(x['program']),'| used',x['slots'],'| open',r['slots']-x['slots'])
    elif c=='operations':
        for k,f in d['functions'].items(): print('W'+k,pretty(f['program']),'| proof',f['proof'],'| uses',len(f['uses']),'| contributors',','.join(f['parents']))
    elif c=='division':
        n=int(a[0].split('/')[0]) if a else e.n
        for k in d['counters'][str(n)]['paths']:
            r=d['paths'][k]
            if any(t[0]=='S' and t[1][2]!=ONE for t in r['trace']): print(k,pretty(r['program']),'->',coord(r['end']),'| decimal',decimal(r['end'][0]),decimal(r['end'][1]))
        print('Fractional movement observations, not a supplied division evaluator.')
    elif c=='splits':
        for s in d['sectors']: print('sector cells',len(s['word']),'| descendants',', '.join(s['ids']))
    elif c=='sweep':
        for n in range(1,e.n+1): print(n, ' -> '.join(coord(r['end']) for r in d['paths'].values() if r['counter']==n and r['lane']=='sweep'))
    elif c=='circle': print('Symbolic sectors only; equal-radius circle not established.')
    elif c=='endpoint':
        for k,r in d['paths'].items():
            if coord(r['end'])==a[0].lstrip('+'): print(k,pretty(r['program']),r['owner'])
    elif c in ('discovered','discover','recent'):
        rows=d['discoveries'];
        if c=='recent' or (a and a[0]=='recent'):
            n=int(a[-1]) if a and a[-1]!='recent' else 1; rows=[r for r in rows if r['counter']>e.n-n]
        for r in rows: print(json.dumps(r))
    elif c=='runs':
        for r in d['runs']: print(r)
    elif c=='class':
        if a: return command(e,' '.join(a))
        print('counter, wabbit, path, slots, operations, division, splits, sweep, circle, endpoint, discovered')
    elif c=='save': e.save();print('Saved')
    elif c=='clear': print('\033[2J\033[H',end='');status(e)
    elif c=='debug':
        sub=a.pop(0) if a else 'help'
        if sub=='help':print(DEBUG)
        elif sub in ('verify','replay'):print('REPLAY PASS |',e.verify(int(a[0]) if a else 1,int(a[-1]) if a else None),'paths')
        elif sub=='state':status(e);print('checksum',digest(d))
        elif sub=='lineage':
            k=a[0].upper();k=k if k.startswith('W') else 'W'+k;todo=[k];seen=set()
            while todo:
                i=todo.pop(0)
                if i in seen:continue
                seen.add(i);print(i,d['wabbits'][i]['parents']);todo.extend(d['wabbits'][i]['parents'])
        elif sub=='slots':return command(e,'slots '+' '.join(a))
        elif sub=='log': print(d['debug'] or 'empty')
        elif sub=='clear':d['debug'].clear();e.save();print('Debug log cleared')
        elif sub=='limits':print(LIMITS)
        else:raise ValueError('debug help')
    else: raise ValueError('Type help')
    return True

def main():
    e=Engine(sys.argv[1] if len(sys.argv)>1 else DEFAULT);status(e);print('Type help or run 10')
    while True:
        try:
            if not command(e,input('Genesis > ')): break
        except (EOFError,KeyboardInterrupt):break
        except Exception as ex:
            print('ERROR:',ex); e=Engine(e.path); e.d['debug'].append(str(ex))
    # Save is per completed run; do not write potentially half-finished in-memory state on interrupt.
if __name__=='__main__':main()
