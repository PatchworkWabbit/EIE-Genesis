#!/usr/bin/env python3
"""EIE Genesis v0.3.0 / Stage 3 — interacting rotation, step and workspace cores.
Revision: Stage 1 radial; Stage 2 inherited I/S; Stage 3 split, regroup, reuse.
Independent archive. Exact rational diamond geometry is a supplied experimental
metric, not a discovered Euclidean circle. No trigonometry or pi constants.
"""
import argparse, json, hashlib, os, sys, tempfile, shlex, math
from fractions import Fraction as Q
from decimal import Decimal, localcontext
from pathlib import Path
from datetime import datetime, timezone
from collections import defaultdict
BUILD='EIE Genesis v0.3.0 / Stage 3'
SCHEMA='genesis-3'
DEFAULT='eie_genesis_v0_3_0_archive.json'

def now(): return datetime.now(timezone.utc).isoformat()
def hsh(d): return hashlib.sha256(json.dumps(d,sort_keys=True,separators=(',',':')).encode()).hexdigest()
def q(x): return Q(x)
def txt(x): return str(q(x))
def dec(x):
    f=q(x)
    with localcontext() as c:
        c.prec=32
        s=format(Decimal(f.numerator)/Decimal(f.denominator),'f')
    return s if '.' in s else s+'.0'
def label(x):
    f=q(x); s=dec(f)
    return s.rstrip('0').rstrip('.') if '.' in s else s

def coord(x,y):
    x,y=q(x),q(y); s=str(x) if x else ''
    if y: s+=('+' if x and y>0 else '-' if y<0 else '')+('' if abs(y)==1 else str(abs(y)))+'i'
    return s or '0'
def st(x=0,y=0,h=0): return [txt(x),txt(y),txt(q(h)%1)]
def vector(h):
    # Supplied cardinal lattice + straight edge interpolation. NOT a circle.
    t=(q(h)%1)*4; k=int(t); u=t-k
    v=[(1,0),(0,1),(-1,0),(0,-1)]
    a,b=v[k],v[(k+1)%4]
    return (a[0]*(1-u)+b[0]*u,a[1]*(1-u)+b[1]*u)
def turn(t='1/4'): return ['I',txt(t)]
def step(t=1): return ['S',txt(t)]
def action(s,a):
    x,y,h=map(q,s); op,v=a; v=q(v)
    if op=='I': h=(h+v)%1
    elif op=='S':
        dx,dy=vector(h); x+=v*dx; y+=v*dy
    else: raise ValueError('Unknown action '+op)
    return st(x,y,h)
def walk(start,raw):
    tr=[list(start)]
    for a in raw: tr.append(action(tr[-1],a))
    return tr

def blank():
    return dict(schema=SCHEMA,build=BUILD,word='',counters={},wabbits={},paths={},functions={},splits={},sectors=[['0','1','W0']],divisions={},discoveries=[],runs=[],debug=[],frontier=[],sweep=[],circle={},created=now())

class Engine:
    def __init__(self,path):
        self.path=Path(path); self.d=blank()
        if self.path.exists():
            data=json.loads(self.path.read_text())
            if data.get('checksum')!=hsh(data.get('data')): raise ValueError('Archive checksum mismatch; untouched')
            if data['data'].get('schema')!=SCHEMA or data['data'].get('build')!=BUILD: raise ValueError('Use a new Stage 3 archive; older archive untouched')
            self.d=data['data']
        else:
            self.d['wabbits']['W0']=dict(id='W0',kind='rotation origin',class_number='0',parents=[],born=0,heading='0',paths=[],functions=[],splits=[],time=now())
    @property
    def n(self): return len(self.d['word'])
    def save(self):
        self.path.parent.mkdir(parents=True,exist_ok=True)
        fd,p=tempfile.mkstemp(prefix='.genesis3-',dir=self.path.parent)
        try:
            with os.fdopen(fd,'w') as f:
                json.dump(dict(checksum=hsh(self.d),data=self.d),f,separators=(',',':')); f.flush(); os.fsync(f.fileno())
            os.replace(p,self.path)
        finally:
            if os.path.exists(p): os.unlink(p)
    def event(self,kind,message,proof):
        self.d['discoveries'].append(dict(id='D'+str(len(self.d['discoveries'])+1),counter=self.n,run=len(self.d['runs'])+1,kind=kind,message=message,proof=proof,time=now()))
    def wabbit(self,ident,kind,number,parents,**kw):
        w=dict(id=ident,kind=kind,class_number=number,parents=parents,born=self.n,paths=[],functions=[],splits=[],time=now(),**kw)
        self.d['wabbits'][ident]=w; return w
    def split(self):
        # Split the widest available angular sectors when their denominator is earned.
        # All sectors are measured in turns, not Euclidean degrees or arc length.
        d=self.d; old=list(d['sectors']); new=[]
        for a,b,parent in old:
            a,b=q(a),q(b); mid=(a+b)/2; width=(b-a)/2
            if width.denominator>self.n:
                new.append([txt(a),txt(b),parent]); continue
            ids=[]
            for lo,hi in ((a,mid),(mid,b)):
                number=label(width); ident='W'+number+':'+str(len(d['splits'])+1)
                self.wabbit(ident,'fractional rotation',number,[parent],heading=txt(lo),width=txt(width))
                rec=dict(id=ident,parent=parent,interval=[txt(lo),txt(hi)],width=txt(width),parent_interval=[txt(a),txt(b)],boundary=[list(map(txt,vector(lo))),list(map(txt,vector(hi)))],born=self.n)
                d['splits'][ident]=rec; d['wabbits'][parent]['splits'].append(ident); ids.append(ident); new.append([txt(lo),txt(hi),ident])
                self.event('split',ident+' interval '+txt(lo)+'..'+txt(hi),rec)
            assert sum(q(d['splits'][i]['width']) for i in ids)==b-a
        d['sectors']=new
    def expand(self,expr):
        raw=[]
        for t in expr:
            op=t[0]
            if op in ('I','S'): raw.append(t)
            elif op=='REF': raw.extend(self.d['paths'][t[1]]['raw'])
            elif op=='F': raw.extend(self.d['functions'][t[1]]['compact'])
            elif op=='REPEAT':
                if not t[2] or set(t[2])!={'1'}: raise ValueError('Invalid repeat word')
                for _ in t[2]: raw.append(t[1])
            elif op in ('SPLIT_STEP','SPLIT_REPEAT'):
                p=self.d['divisions'][t[1]]
                if op=='SPLIT_STEP': raw.append(step(p['unit_piece']))
                else:
                    if not t[2] or set(t[2])!={'1'}: raise ValueError('Invalid split repetition')
                    raw.extend(step(p['unit_piece']) for _ in t[2])
            else: raise ValueError('Unknown slot '+op)
        return raw
    def record_path(self,w,expr,parent=None,lane='search'):
        d=self.d; raw=self.expand(expr); start=st() if parent is None else d['paths'][parent]['end']; trace=walk(start,raw)
        # All suffixes are relative to the inherited endpoint; REF is not used as a teleport.
        if not raw: raise ValueError('Empty work packet')
        if len(expr)>max(1,self.n): raise ValueError('Workspace overflow')
        ident='P'+str(len(d['paths'])+1)
        r=dict(id=ident,wabbit=w,counter=self.n,parent=parent,lane=lane,start=start,end=trace[-1],raw=raw,expr=expr,trace=trace,slots=self.n,proof=hsh(trace),time=now())
        d['paths'][ident]=r; d['wabbits'][w]['paths'].append(ident)
        self.event('path',w+' '+coord(*start[:2])+' -> '+coord(*trace[-1][:2]),{'path':ident,'parent':parent,'expression':expr,'lane':lane})
        return ident
    def function(self,raw,parents,proof,kind):
        # Exact primitive sequence, reusable from any start. Deduplicate by content.
        d=self.d; key=hsh(raw)
        if key in d['functions']: return key
        # Compare a candidate adjacent-action merger with original replay at multiple starts.
        compact=[]
        for a in raw:
            if compact and compact[-1][0]==a[0]: compact[-1]=[a[0],txt(q(compact[-1][1])+q(a[1]))]
            else: compact.append(list(a))
        assert all(walk(s,raw)[-1]==walk(s,compact)[-1] for s in (st(),st(1,0,'1/4'),st(-1,1,'1/8')))
        traces=[walk(s,raw) for s in (st(),st(1,0,'1/4'),st(-1,1,'1/8'))]
        wid='WF'+str(len(d['functions'])+1)
        f=dict(id=key,wabbit=wid,raw=raw,parents=parents,kind=kind,proof=proof,traces=traces,compact=compact,born=self.n)
        d['functions'][key]=f; self.wabbit(wid,'earned function',wid[2:],parents,operation=kind); d['wabbits'][wid]['functions'].append(key)
        self.event('function',wid+' '+kind,{'function':key,'contributors':parents,'evidence':proof})
        return key
    def regroup(self):
        d=self.d; n=self.n; word=d['word']
        # Try equal group lengths by matching unary marks; no quotient is supplied.
        # Each generation tries unit, whole and the preceding group's length.
        sizes=range(1,n+1) if n<=16 else sorted({1,2,3,4,5,10,n,n-1,n//2,max(1,n//3)})
        out=[]
        for k in sizes:
            chunk='1'*k; remaining=word; groups=[]
            while remaining.startswith(chunk):
                groups.append(chunk); remaining=remaining[len(chunk):]
            merged=''.join(groups)+remaining
            assert merged==word
            # Equal split of one unit into k pieces; regroup n pieces into whole units.
            # Fractions are representation and supplied equal-part rule, not an arithmetic oracle for quotient discovery.
            piece=Q(1,k); pieces=[txt(piece)]*k
            placement=[Q(0)]
            for _ in word: placement.append(placement[-1]+piece)
            quotient=placement[-1]
            back=[quotient]
            for _ in word: back.append(back[-1]-piece)
            assert back[-1]==0
            # Real S travel and an opposite I turn return the split placements to zero.
            route=[step(piece) for _ in word]+[turn('1/2')]+[step(piece) for _ in word] if n>=2 else []
            travel=walk(st(),route) if route else []
            if route: assert travel[-1][:2]==['0','0'] and travel[n][0]==txt(quotient)
            trace=[txt(n)]; p=Q(n)
            for _ in word: p-=1; trace.append(txt(p))
            assert p==0 and sum(map(q,pieces))==1 and quotient*k==n
            ident=f'{n}/{k}'; r=dict(id=ident,counter=n,word=word,group_word=chunk,groups=groups,remainder=remaining,merged=merged,quotient=txt(quotient),decimal=dec(quotient),unit_piece=txt(piece),unit_split=pieces,reverse=trace,placement=list(map(txt,placement)),return_placement=list(map(txt,back)),travel=travel,born=n,proof='unary grouping + equal unit split + reverse tally')
            d['divisions'][ident]=r; out.append(ident)
            self.event('division',ident+' = '+r['decimal'],{'division':ident,'groups':len(groups),'remainder':len(remaining),'exact':r['quotient']})
        return out
    def circle_search(self,wid):
        # Supplied Euclidean squared-distance test; enumerate new grid points,
        # do not provide the coordinates or use trig. Unit circle sampling only.
        n=self.n; d=self.d; paths=[]
        for x in range(1,n):
            y=math.isqrt(n*n-x*x)
            if y<=0 or x*x+y*y!=n*n: continue
            a,b=Q(x,n),Q(y,n); key=txt(a)+','+txt(b)
            if key in d['circle']: continue
            child=wid+':c'+str(len(d['circle'])+1)
            self.wabbit(child,'equal-radius search',str(n),['W0',wid],heading='0')
            # Each coordinate is constructed by repeating the shared unit split.
            split=f'{n}/{n}'; # Compress equal steps into one replayable slot per leg, referencing learned splits.
            ex=[['SPLIT_REPEAT',split,'1'*x],turn(),['SPLIT_REPEAT',split,'1'*y]]
            p=self.record_path(child,ex,lane='equal-radius lattice search'); end=d['paths'][p]['end']
            assert q(end[0])**2+q(end[1])**2==1
            r=dict(counter=n,coordinate=[txt(a),txt(b)],integer_grid=[x,y,n],path=p,radius_squared='1',source_split=split)
            d['circle'][key]=r; paths.append(p)
            self.event('shape','New equal-radius point '+coord(*end[:2]),r)
            self.function(d['paths'][p]['raw'],['W0',wid,child],{'path':p,'equal_radius':r},'equal-radius travel')
        return paths
    def tick(self):
        d=self.d; d['word']+='1'; n=self.n; prev=d['counters'].get(str(n-1)); wid='W'+str(n)
        self.wabbit(wid,'counter explorer',str(n),['W'+str(n-1)],word=d['word'])
        prior_splits=set(d['splits']); self.split(); divs=self.regroup(); paths=[]
        for sid in d['splits']:
            if sid in prior_splits: continue
            h=d['splits'][sid]['interval'][0]; ex=([turn(h)] if q(h) else [])+[['SPLIT_STEP',f'{n}/{n}']]
            paths.append(self.record_path(sid,ex,lane='rotation split birth'))
        # First cardinal founders: 1 S, 2 I S, 3 II S, 4 III S.
        # Keep fixed I quarter independent of finer subdivision addresses.
        if n<=4:
            expr=[turn()]*(n-1)+[step()]; pid=self.record_path(wid,expr,lane='cardinal birth'); paths.append(pid)
            if n>1:
                self.function(d['paths'][pid]['raw'],['W0',wid],{'path':pid,'source':'composed I/S primitives'},'turn-and-step')
        else:
            parent=prev['primary']; old=d['paths'][parent]; h=q(old['end'][2]); sectors=d['sectors']; seen={p['end'][2] for p in d['paths'].values() if p['lane']=='inherited tangent'}
            candidates=[(q(a),w) for a,b,w in sectors if q(a)!=h]
            target,source=min(candidates,key=lambda item:(txt(item[0]) in seen,(item[0]-h)%1))
            t=(target-h)%1
            # Parent and rotation child interact, then use a previously recorded split unit.
            splitid=f'{n-1}/{n-1}'; expr=[turn(t),['SPLIT_STEP',splitid]]
            # Reuse a function earned by earlier ordinary exploration, followed by a new turn/step.
            available=[f for f in d['functions'].values() if f['born']<n]
            if available: expr.insert(0,['F',available[-1]['id']])
            # Recalculate turn from the actual post-function heading, never silently relocate.
            if available:
                mid=walk(old['end'],available[-1]['compact'])[-1]; expr[1]=turn((target-q(mid[2]))%1)
                if q(expr[1][1])==0: expr[1]=turn('1/4')
            pid=self.record_path(wid,expr,parent,lane='inherited tangent'); paths.append(pid)
            # A tangent descendant starts at parent's new endpoint; uses another heading and another unit.
            child=wid+':1'; self.wabbit(child,'tangent descendant',str(n),[wid,source],heading=d['paths'][pid]['end'][2])
            cp=self.record_path(child,[turn('1/4'),['SPLIT_STEP',f'{n}/{n}']],pid,lane='sub-wabbit tangent'); paths.append(cp)
            # Merge independent contributed suffixes; store a bounded reusable local function, not recursively growing full history.
            raw=d['paths'][pid]['raw'][-2:]+d['paths'][cp]['raw']; self.function(raw,[wid,child,source],{'paths':[pid,cp],'source':'merged local suffixes'},'merged tangent')
            # Open slots trigger bounded remix search with previous function wabbits.
            # Least-used operations get priority; alternate order is actually replayed.
            if n>=6 and len(available)>=2:
                usage=defaultdict(int)
                for r in d['paths'].values():
                    for token in r['expr']:
                        if token[0]=='F': usage[token[1]]+=1
                ordered=sorted(available,key=lambda f:(usage[f['id']],f['born'],f['id']))
                take=min(len(ordered),max(2,n.bit_length()),n-2)
                selected=ordered[:take]; base=d['paths'][cp]['end']; expr=[['F',f['id']] for f in selected]+[turn('1/4'),['SPLIT_STEP',f'{n}/{n}']]
                alternate=list(reversed(expr[:-2]))+expr[-2:]
                aend=walk(base,self.expand(expr))[-1]; bend=walk(base,self.expand(alternate))[-1]
                if aend==bend: self.event('equivalence','Remixed order shares endpoint and heading',{'original':expr,'alternate':alternate,'start':base,'end':aend})
                else: self.event('remix','Operation order changes resulting state',{'original':expr,'alternate':alternate,'start':base,'ends':[aend,bend]})
                rw=wid+':2'; self.wabbit(rw,'workspace remix',str(n),[child]+[f['wabbit'] for f in selected]); paths.append(self.record_path(rw,expr,cp,lane='open-slot remix'))
                rw2=wid+':3'; self.wabbit(rw2,'workspace remix reverse order',str(n),[child]+[f['wabbit'] for f in reversed(selected)]); paths.append(self.record_path(rw2,alternate,cp,lane='open-slot alternate order'))
        # Continuous outward four-orientation exploration: separate origin routes, not a false continuous trajectory.
        # At zero, keep oriented zero states. After all four founders exist, sweep each radius.
        if n==4:
            for k in range(4):
                zero_path=self.record_path('W0',[turn()]*(k or 4),lane='zero rotation closure')
                paths.append(zero_path); d['sweep'].append(dict(radius=0,heading=txt(Q(k,4)),symbol=['0','0i','-0','-0i'][k],path=zero_path))
        if n>=4:
            radius=n-3
            for k in range(4):
                ex=[turn()]*k+[['REPEAT',step(),'1'*radius]]
                sw=wid+':s'+str(k+1); self.wabbit(sw,'outward sweep',str(n),['W0',wid],heading=txt(Q(k,4)))
                sp=self.record_path(sw,ex,lane='outward sweep'); paths.append(sp)
                end=d['paths'][sp]['end']; d['sweep'].append(dict(radius=radius,heading=end[2],symbol=(str(radius)+['','i','','i'][k]) if k<2 else '-'+str(radius)+('i' if k==3 else ''),path=sp))
            if n==4:
                self.function([turn()]*4,['W0',wid],{'cycle':walk(st(),[turn()]*4)},'full turn closure')
        paths.extend(self.circle_search(wid))
        d['counters'][str(n)]=dict(number=n,word=d['word'],paths=paths,primary=pid,divisions=divs,slots=n,shared_functions=list(d['functions']),split_count=len(d['splits']),time=now())
        self.event('counter','W'+str(n)+' workspace '+str(n),{'paths':paths,'divisions':divs})
        d['runs'].append(dict(id=len(d['runs'])+1,counter=n,time=now()))
        d['debug'].append(dict(counter=n,paths=len(paths),message='Generation saved',time=now()))
    def run(self,count):
        if count<1: raise ValueError('Positive run count required')
        start=self.n+1
        for _ in range(count):
            try:
                self.tick(); self.save()
            except BaseException:
                if self.path.exists(): self.d=Engine(self.path).d
                else: self.d=Engine(self.path).d
                raise
            if count<=20 or self.n%10==0 or self.n==start+count-1:
                r=self.d['counters'][str(self.n)]; print('Run',len(self.d['runs']),'| W'+str(self.n),'|',coord(*self.d['paths'][r['primary']]['end'][:2]),'|',len(r['paths']),'paths | saved',flush=True)
        print('Completed',count,'runs:',start,'..',self.n)
    def verify(self,lo=1,hi=None):
        d=self.d; hi=self.n if hi is None else hi; errors=[]; checked=0
        if self.n and not 1<=lo<=hi<=self.n: return 0,['Replay bounds outside archive']
        for r in d['paths'].values():
            if not lo<=r['counter']<=hi: continue
            try:
                raw=self.expand(r['expr']); start=d['paths'][r['parent']]['end'] if r['parent'] else st(); trace=walk(start,raw)
                assert raw==r['raw'] and start==r['start'] and trace==r['trace'] and trace[-1]==r['end'] and hsh(trace)==r['proof'] and len(r['expr'])<=r['slots']==r['counter']
                assert r['id'] in d['wabbits'][r['wabbit']]['paths']
                checked+=1
            except (AssertionError,KeyError,ValueError) as ex: errors.append(r['id']+' '+str(ex))
        for ident,r in d['divisions'].items():
            if not lo<=r['counter']<=hi: continue
            try:
                assert ''.join(r['groups'])+r['remainder']==r['word']==r['merged']=='1'*r['counter']
                assert all(x==r['group_word'] for x in r['groups']) and len(r['remainder'])<len(r['group_word'])
                assert sum(map(q,r['unit_split']))==1 and all(q(x)==q(r['unit_piece']) for x in r['unit_split']) and len(r['unit_split'])==len(r['group_word'])
                assert q(r['quotient'])==len(r['groups'])+len(r['remainder'])*q(r['unit_piece']) and q(r['quotient'])*len(r['group_word'])==r['counter']
                assert r['placement']==[txt(j*q(r['unit_piece'])) for j in range(r['counter']+1)] and r['return_placement']==list(reversed(r['placement']))
                if r['counter']>=2: assert r['travel']==walk(st(),[step(r['unit_piece']) for _ in r['word']]+[turn('1/2')]+[step(r['unit_piece']) for _ in r['word']]) and r['travel'][-1][:2]==['0','0']
                else: assert not r['travel']
                assert r['reverse']==[str(x) for x in range(r['counter'],-1,-1)]
            except (AssertionError,KeyError,ValueError) as ex: errors.append(ident+' '+str(ex))
        for ident,r in d['splits'].items():
            a,b=map(q,r['interval']); p,z=map(q,r['parent_interval'])
            if not (b-a==q(r['width'])==(z-p)/2 and p<=a<b<=z): errors.append(ident+' split')
        for ident,f in d['functions'].items():
            if 'paths' in f['proof']:
                p1,p2=f['proof']['paths']; expected=d['paths'][p1]['raw'][-2:]+d['paths'][p2]['raw']
                if f['raw']!=expected or d['paths'][p2]['parent']!=p1: errors.append(f['wabbit']+' source merge')
            if 'path' in f['proof'] and f['raw']!=d['paths'][f['proof']['path']]['raw']: errors.append(f['wabbit']+' source path')
            if ident!=hsh(f['raw']) or f['traces']!=[walk(s,f['raw']) for s in (st(),st(1,0,'1/4'),st(-1,1,'1/8'))] or any(walk(s,f['raw'])[-1]!=walk(s,f['compact'])[-1] for s in (st(),st(1,0,'1/4'),st(-1,1,'1/8'))): errors.append(f['wabbit']+' function')
        sectors=d['sectors']
        if sectors[0][0]!='0' or sectors[-1][1]!='1' or any(q(a[1])!=q(b[0]) for a,b in zip(sectors,sectors[1:])): errors.append('sector coverage')
        for key,r in d['circle'].items():
            try:
                x,y,n=r['integer_grid']; end=d['paths'][r['path']]['end']; assert x*x+y*y==n*n and [txt(Q(x,n)),txt(Q(y,n))]==r['coordinate']==end[:2] and q(end[0])**2+q(end[1])**2==1
            except (AssertionError,KeyError,ValueError): errors.append('circle '+key)
        return checked,errors

def fmt(t,e):
    op=t[0]
    if op=='F': return e.d['functions'][t[1]]['wabbit']
    if op=='REPEAT': return f'({fmt(t[1],e)}) x {len(t[2])}'
    if op in ('SPLIT_STEP','SPLIT_REPEAT'): return 'S(split '+t[1]+' -> '+e.d['divisions'][t[1]]['unit_piece']+')'+(' x '+str(len(t[2])) if op=='SPLIT_REPEAT' else '')
    return op+'('+t[1]+')'
def status(e):
    d=e.d; print('\n'+BUILD+' | counter',e.n,'| runs',len(d['runs']),'\nWabbits',len(d['wabbits']),'| paths',len(d['paths']),'| functions',len(d['functions']),'| divisions',len(d['divisions']),'| sectors',len(d['sectors']),'\nArchive:',e.path,'\nType help or run 10.')
def plane(r):
    pts=[tuple(map(q,s[:2])) for s in r['trace']]; xs=sorted({x for x,y in pts}|{Q(0)}); ys=sorted({y for x,y in pts}|{Q(0)},reverse=True)
    print('  PLANE (sampled coordinate rows/columns, not uniform scale)')
    if len(xs)>24 or len(ys)>20: print('  Too many coordinates for grid; trace below.'); return
    for y in ys:
        print(f'{str(y):>8}i  '+' '.join('*' if (x,y)==pts[-1] else 'F' if (x,y)==pts[0] else 'o' if (x,y) in pts else 'O' if x==y==0 else '|' if x==0 else '-' if y==0 else '.' for x in xs))
    print('  x columns:', ' '.join(map(str,xs)), '| F founder, * end, o visited')
def pathview(e,r):
    print('\n',r['id'],'|',r['wabbit'],'|',r['lane'],'| SYMBOLIC RECIPE')
    print('  Founder:',coord(*r['start'][:2]),'heading',r['start'][2],'turns | parent path:',r['parent'] or 'origin')
    print('  End:',coord(*r['end'][:2]),'heading',r['end'][2],'turns')
    print('  Expression:', ' '.join(fmt(t,e) for t in r['expr']))
    print('  Slots:',len(r['expr']),'/',r['slots'],'| open',r['slots']-len(r['expr']),'| raw actions',len(r['raw']))
    print('  Raw search path:', ' '.join(fmt(t,e) for t in r['raw']))
    plane(r)
    print('  Trace:')
    for a,s in zip(r['raw'],r['trace'][1:]): print('   ',fmt(a,e),'->',coord(*s[:2]),'heading',s[2])
def wabview(e,w):
    print('\n',w['id'],'|',w['kind'],'| born',w['born'],'| parents',', '.join(w['parents']) or 'none')
    print('  Equal split children:',', '.join(w['splits']) or 'none')
    if 'width' in w:
        r=e.d['splits'][w['id']]; print('  Sector:',r['interval'],'turns | exact width',r['width'],'| decimal',dec(r['width']),'| even splits in ancestry',q(r['width']).denominator.bit_length()-1,'| boundary',r['boundary'])
    if w['id']=='W0':
        print('  Current rotation sectors:',len(e.d['sectors'])); print('  Oriented sweep:', ' '.join(x['symbol'] for x in e.d['sweep']))
    related=[f['wabbit'] for f in e.d['functions'].values() if w['id'] in f['parents']]
    print('  Contributed functions:', ', '.join(related) or 'none')
    if w['kind']=='counter explorer': print('  Shared division records:', ', '.join(e.d['counters'][w['class_number']]['divisions']))
    for f in w['functions']: funview(e,e.d['functions'][f])
    for p in w['paths']: pathview(e,e.d['paths'][p])
def funview(e,f):
    print(f['wabbit'],'|',f['kind'],'| born',f['born'],'| contributors',', '.join(f['parents']),'|', ' '.join(fmt(t,e) for t in f['raw']))
    print('  Compressed execution:', ' '.join(fmt(t,e) for t in f['compact']))
    print('  Evidence:',json.dumps(f['proof']))
    print('  Reused by:',', '.join(r['id'] for r in e.d['paths'].values() if ['F',f['id']] in r['expr']) or 'not yet reused')
def divview(r):
    print('\n DIVISION',r['id'],'| exact',r['quotient'],'| decimal',r['decimal'])
    print('  Counter word:',r['word'],'| group word:',r['group_word'])
    print('  Decimal display may be rounded for recurring fractions; exact value retained.')
    print('  Groups:', ' | '.join(r['groups']) or 'none','| remainder',r['remainder'] or 'none')
    print('  Merge:',r['merged'],'| split unit:',r['unit_piece'],'x',len(r['unit_split']))
    print('  Reverse tally:', ' -> '.join(r['reverse']))
    print('  Fractional placement:', ' -> '.join(r['placement']))
    print('  Reversed placement:', ' -> '.join(r['return_placement']))
    if r['travel']: print('  Actual route:',len(r['word']),'S steps, I(1/2),',len(r['word']),'S steps | final',coord(*r['travel'][-1][:2]))
    else: print('  Reverse travel waits for half-turn availability.')
def counterview(e,n):
    if n==0: wabview(e,e.d['wabbits']['W0']); return
    r=e.d['counters'][str(n)]; print('\nCOUNTER',n,'| SYMBOLIC WORD',r['word'],'| workspace',r['slots'],'| shared functions',len(r['shared_functions']))
    for p in r['paths']: pathview(e,e.d['paths'][p])
    for d in r['divisions']: divview(e.d['divisions'][d])
HELP='''
GENESIS HELP
 run 10          run ten new generations (run = one)
 run 1 10        inclusive new range; start must be next counter
 3               counter 3: recipes, paths, division
 1 4             counters 1 through 4
 wabbit          wabbit index
 wabbit 0        spinning origin and sweep
 wabbit 3        wabbit 3 and its descendants
 wabbit 0.5      all half-split wabbits
 wabbit WF1      a specific function wabbit
 path 3          all paths for counter 3
 path P3         one exact path and plane
 slots 4         workspace and filled/open slots
 operations      earned functions, contributors and reuse
 class           short lookup class list
 endpoint 1+i    exact recorded coordinate matches
 division 10/10  grouping, split, merge and reverse proof
 division 10     all divisions for counter 10
 splits          fractional identities and current sectors
 sweep           outward four-orientation sequence
 circle          exact equal-radius sample points (no trig)
 discovered      all discovery records
 recent 1        discoveries from last run (one generation)
 runs            run history
 status          archive summary
 save            save now (each run already saves)
 clear           clear screen, not archive
 debug help      debugging menu
 exit            close engine
'''
DEBUG='''DEBUG HELP
 debug verify       replay all paths, splits, functions, division
 debug replay 1 4   bounded path/division replay
 debug state        summary and checksum
 debug slots 4      workspace diagnostics
 debug lineage 3    wabbit parent links
 debug log          debug messages
 debug clear        clear debug log ONLY
 debug limits       known limitations
'''
LIMITS='''Supplied primitives: quarter-turn I, exact rational lattice, diamond edge interpolation, equal split rule, search order, slot budget and unary grouping procedure. Fractional turns are exact turn addresses, not measured Euclidean angles. Fractional direction shape is a diamond, not a circle. Separate equal-radius grid sampling uses a supplied squared-distance rule and integer square root; it does not yet assign exact circular angle addresses or measure arc length. Function sequences are composed, adjacent actions merged, and endpoints replayed; independent discovery of arbitrary operators, general complex multiplication, pi, autonomous search scheduling and runtime speedup are not established. Python arithmetic is used for representation, splitting, validation and scheduling. Search per generation is bounded, no fixed run-count cap; archive cost grows. Stage 1/2 archives separate.'''
def command(e,line):
    a=shlex.split(line.replace('[',' ').replace(']',' ')); d=e.d
    if not a: return True
    c=a.pop(0).lower()
    if c in ('exit','quit','q'): return False
    if c in ('help','?'): print(HELP)
    elif c=='status': status(e)
    elif c in ('run','start'):
        if len(a)>2: raise ValueError('Use run 10 or run 1 10')
        if len(a)==2:
            lo,hi=map(int,a)
            if lo!=e.n+1 or hi<lo: raise ValueError('Range must begin at next counter '+str(e.n+1))
            count=hi-lo+1
        else: count=int(a[0]) if a else 1
        e.run(count)
    elif c.isdigit() or c=='lookup':
        if c.isdigit(): a.insert(0,c)
        if not a: print('Use 3 or 1 4'); return True
        if a[0].lower()=='discovered': return command(e,'discovered')
        lo=int(a[0]); hi=int(a[-1]);
        if not 0<=lo<=hi<=e.n: raise ValueError('Counter bounds 0..'+str(e.n))
        for n in range(lo,hi+1): counterview(e,n)
    elif c in ('wabbit','rabbit','w'):
        if not a:
            for w in d['wabbits'].values(): print(w['id'],'|',w['kind'],'| born',w['born'])
        else:
            k=a[0].upper().removeprefix('W') if sys.version_info>=(3,9) else (a[0].upper()[1:] if a[0].upper().startswith('W') else a[0].upper())
            try: number=q(k)
            except ValueError: number=None
            matches=[w for w in d['wabbits'].values() if w['id']=='W'+k or (number is not None and w['kind']!='earned function' and q(w['class_number'])==number)]
            if not matches: raise ValueError('Wabbit not found: '+a[0])
            for w in matches: wabview(e,w)
    elif c in ('path','recipe'):
        if not a: print('Paths:', ' '.join(d['paths'])); return True
        k=a[0].upper(); ids=d['counters'][k]['paths'] if k.isdigit() else [k]
        for p in ids: pathview(e,d['paths'][p])
    elif c=='slots':
        k=a[0] if a else str(e.n); r=d['counters'][k]; print('Workspace',k,'| slots per packet',r['slots'])
        for p in r['paths']:
            expr=d['paths'][p]['expr']; print(p,':',' | '.join(fmt(t,e) for t in expr),'| U x',r['slots']-len(expr))
        print('Shared functions at that counter:',', '.join(d['functions'][x]['wabbit'] for x in r['shared_functions']))
    elif c=='class':
        if not a: print('counter, wabbit, path, slots, operations, division, splits, circle, endpoint, discovered'); return True
        return command(e, ('lookup' if a[0]=='counter' else a[0])+' '+' '.join(a[1:]))
    elif c=='endpoint':
        if not a: print('Endpoints:', ' '.join(sorted({coord(*r['end'][:2]) for r in d['paths'].values()}))); return True
        key=a[0].lstrip('+'); matches=[r for r in d['paths'].values() if coord(*r['end'][:2])==key]
        if not matches: print('No exact recorded coordinate matches')
        for r in matches: pathview(e,r)
    elif c=='operations':
        for f in d['functions'].values(): funview(e,f)
    elif c=='division':
        ids=[x for x in d['divisions'] if not a or x==a[0] or x.split('/')[0]==a[0]]
        if not ids: raise ValueError('No division record')
        for x in ids: divview(d['divisions'][x])
    elif c=='splits':
        for w in d['splits']: wabview(e,d['wabbits'][w])
        print('Current sectors:',d['sectors'])
    elif c=='circle':
        print('Exact unit-circle points from grid search; supplied squared-distance test.')
        for r in d['circle'].values(): print(coord(*r['coordinate']),'| grid',r['integer_grid'],'| path',r['path'],'| radius squared',r['radius_squared'])
    elif c=='sweep':
        print(' -> '.join(x['symbol'] for x in d['sweep']) or 'First sweep begins at counter 4')
    elif c in ('discovered','discover','recent'):
        rows=d['discoveries']; recent=c=='recent' or (a and a[0]=='recent')
        if recent:
            k=int(a[-1]) if a and a[-1]!='recent' else 1
            if k<1: raise ValueError('Positive count')
            rows=[r for r in rows if r['run']>len(d['runs'])-k]
        for r in rows: print(r['id'],'| run',r['run'],'|',r['kind'],r['message'],'|',json.dumps(r['proof']))
    elif c=='runs':
        for r in d['runs']: print(r)
    elif c=='save': e.save(); print('Saved')
    elif c=='clear': print('\033[2J\033[H',end=''); status(e)
    elif c=='debug':
        sub=a.pop(0).lower() if a else 'help'
        if sub=='help': print(DEBUG)
        elif sub in ('verify','replay'):
            lo=int(a[0]) if a else 1; hi=int(a[-1]) if a else e.n; checked,err=e.verify(lo,hi)
            if err: raise ValueError('REPLAY FAIL '+str(err))
            print('REPLAY PASS |',checked,'paths | split/function/group checks passed')
        elif sub=='state': status(e); print('Checksum',hsh(d))
        elif sub=='slots': return command(e,'slots '+' '.join(a))
        elif sub=='lineage':
            if not a: raise ValueError('Use debug lineage 3')
            ident=a[0].upper(); ident=ident if ident.startswith('W') else 'W'+ident
            seen=set(); todo=[ident]
            while todo:
                k=todo.pop(0)
                if k in seen: continue
                seen.add(k); w=d['wabbits'][k]; print(k,'|',w['kind'],'| parents',w['parents']); todo.extend(w['parents'])
        elif sub=='limits': print(LIMITS)
        elif sub=='log': print(d['debug'] or 'Debug log empty')
        elif sub=='clear': d['debug'].clear(); e.save(); print('Debug log cleared; discovery archive intact')
        else: raise ValueError('Type debug help')
    else: raise ValueError('Unknown prompt; type help')
    return True

def main():
    p=argparse.ArgumentParser(description=BUILD); p.add_argument('--archive',default=DEFAULT); p.add_argument('-c','--command',action='append'); args=p.parse_args()
    try: e=Engine(args.archive)
    except (OSError,ValueError,KeyError) as ex: print('Archive error:',ex); return 1
    status(e)
    if args.command:
        try:
            for line in args.command:
                if not command(e,line): break
        except (OSError,ValueError,KeyError,IndexError,AssertionError) as ex: print('ERROR:',ex); return 1
        return 0
    while True:
        try:
            if not command(e,input('\nGenesis > ')): break
        except (EOFError,KeyboardInterrupt): print('\nExiting. Completed generations saved.'); break
        except (OSError,ValueError,KeyError,IndexError,AssertionError) as ex: print('ERROR:',ex)
    return 0
if __name__=='__main__': sys.exit(main())
