#!/usr/bin/env python3
"""EIE Genesis v0.6.0 / Stage 6 — clean reciprocal foundation.
Revision: Stage 1 radial; 2 inherited; 3 rational; 4 unary; 5 clean foundation; 6 integrated operand feedback.
Zero imports. Structural rules and fair host scheduling are supplied, not earned.
No arithmetic evaluator or preloaded mathematical results. See limitations.
"""
BUILD = 'EIE Genesis v0.6.0 / Stage 6'
SCHEMA = 'genesis-6-journal-1'
DEFAULT = 'eie_genesis_v0_6_0_archive.log'
HEAD = ('+', 'i', '-', '-i')
# A motion cell is an address depth (a word of h marks). Splitting one cell
# makes two equal child cells. Opposite cells of equal size cancel. These are
# explicitly supplied spatial semantics, not discovered arithmetic algorithms.
BASE = ('I', 'S', 'X', 'C', 'W', 'XS')
BUDGET = 56  # work packets per wave, not a run limit
RAW_GUARD = 24  # expanded actions per packet; unresolved work retained
CELL_GUARD = 256

def count(items):
    word = ''
    for _ in items: word += '1'
    return word

def union(a,b):
    return tuple(dict.fromkeys(a+b))

def split(items):
    if not items: raise ValueError('empty structure')
    a,*rest = items
    return (a+'L',a+'R',*rest)

def axis_step(axis, sign, depth):
    # Equal-depth matching, refinement, and recombination of symbolic cells.
    # No division, multiplication, fraction library, or decimal converter.
    cells = list(axis); incoming = [(sign,depth)]
    while incoming:
        s,d = incoming.pop()
        if not cells: cells.append((s,d)); continue
        t,e = cells.pop()
        if s == t:
            if d == e and d:
                incoming.append((s,d[:-1]))
            else:
                cells.append((t,e)); cells.append((s,d))
        elif d == e: pass
        elif len(d) < len(e):
            cells.append((t,e)); incoming.extend(((s,d+'h'),(s,d+'h')))
        else:
            cells.extend(((t,e+'h'),(t,e+'h'))); incoming.append((s,d))
        if len(cells)+len(incoming)>CELL_GUARD: raise ValueError('cell guard')
    # Canonicalize same-sign groups by pairwise sibling recombination.
    out=[]
    for s,d in sorted(cells,key=lambda v:len(v[1]),reverse=True):
        while out and out[-1] == (s,d) and d:
            out.pop(); d=d[:-1]
        out.append((s,d))
    # The above stack may have unequal depths in unsorted order; repeat until stable.
    while True:
        old=tuple(out); out=[]
        for s,d in sorted(old,key=lambda v:len(v[1]),reverse=True):
            while out and out[-1]==(s,d) and d:
                out.pop(); d=d[:-1]
            out.append((s,d))
        if tuple(out)==old: return tuple(out)

def frame(focus=('0',), work=('0',), heading='+'):
    return {'x':(), 'y':(), 'h':heading, 'focus':focus, 'work':work, 'count':'', 'step':'', 'data':(), 'join_pending':False, 'joined':None}

def motion(f,depth):
    h=f['h']; axis='x' if h in ('+','-') else 'y'
    f[axis]=axis_step(f[axis], '+' if h in ('+','i') else '-',depth)

def apply_raw(start, raw):
    f=dict(start); trace=[]
    for op in raw:
        f['joined']=None
        if op.startswith('V:'):
            word=op[2:]
            if any(c!='1' for c in word): raise ValueError('invalid operand word')
            f['data']+=(word,)
            if f['join_pending'] and len(f['data'])>=2:
                a,b=f['data'][-2:]; result=a+b
                if len(result)>CELL_GUARD: raise ValueError('operand cell guard')
                f['data']=f['data'][:-2]+(result,); f['joined']=(a,b,result); f['join_pending']=False
        elif op.startswith('T:'):
            f['focus']=tuple(op[2:].split('\x1f'))
        elif op=='I': f['h']=HEAD[(HEAD.index(f['h'])+1)%len(HEAD)]
        elif op=='S': motion(f,f['step'])
        elif op.startswith('S:'): motion(f,op[2:])
        elif op=='XS': f['step']+='h'  # split current step structure; not movement
        elif op=='X': f['focus']=split(f['focus'])
        elif op=='C': f['count']=count(f['focus'])
        elif op=='W':
            if len(f['data'])>=2:
                a,b=f['data'][-2:]; result=a+b
                if len(result)>CELL_GUARD: raise ValueError('operand cell guard')
                f['data']=f['data'][:-2]+(result,); f['joined']=(a,b,result); f['join_pending']=False
            elif f['data']: f['join_pending']=True
            else:
                f['work']=union(f['work'],f['focus']); f['focus']=f['work']
        else: raise ValueError('unknown primitive '+op)
        if op in ('X','W') and len(f['focus'])>CELL_GUARD: raise ValueError('focus structure guard')
        trace.append(dict(f))
    return f,tuple(trace)

def word_label(axis):
    # Symbolic display only. Half/quarter labels are conventional UI aliases,
    # not computed decimal discoveries. Other depths retain their cell addresses.
    if not axis: return '0'
    groups={}
    for s,d in axis: groups[(s,d)]=groups.get((s,d),'')+'1'
    out=[]
    for (s,d),w in groups.items():
        if not d: v=str(len(w))
        elif w=='1' and d=='h': v='0.5 [half]'
        elif w=='1' and d=='hh': v='0.25 [quarter]'
        else: v=str(len(w))+' cell(s) at '+d
        out.append(s+v)
    return ' '.join(out)

def coord(f): return '('+word_label(f['x'])+', '+word_label(f['y'])+'i) heading '+f['h']
def statekey(f): return (f['x'],f['y'],f['h'],f['focus'],f['work'],f['count'],f['step'],f['data'],f['join_pending'],f['joined'])
def digest(s):
    # Host integrity checksum, not an engine mathematical operation.
    h=2166136261
    for ch in s: h=((h^ord(ch))*16777619)&0xffffffff
    return format(h,'08x')

class Genesis:
    def __init__(self):
        self.wave=0; self.events=[]; self.paths=[]; self.wabbits={}; self.live=[]
        self.library={t:(t,) for t in BASE}; self.proofs={}; self.uses={t:0 for t in BASE}
        self.by_raw={r:t for t,r in self.library.items()}; self.counts={}; self.capacity=('0',)
        self.deferred=[]; self.batches=[]; self.pair_i=0; self.pair_j=0; self.pair_side=0
        self.raw_digits=[0]; self.actor=0; self.births=0; self.fractional={}; self.interactions=[]; self.companion=0
        self.operands={}; self.joins=[]; self.groupings=[]; self.group_keys=set(); self.data_i=0; self.data_j=0; self.data_side=0; self.data_order=0; self.pulses=[]; self.pulse_log=[]; self.operand_uses={}; self.group_cursor=0; self.structures={}; self.bootstrap()
    def event(self,kind,**data): self.events.append({'wave':self.wave,'kind':kind,**data})
    def sync(self):
        for w in self.wabbits.values():
            w['current']['work']=union(w['current']['work'],self.capacity)
    def publish_structure(self,structure,source,kind):
        if structure in self.structures: return
        token='T'+str(len(self.structures)+1); raw=('T:'+'\x1f'.join(structure),)
        self.structures[structure]={'token':token,'source':source,'kind':kind}
        self.library[token]=raw; self.by_raw[raw]=token; self.uses[token]=0
        self.event('structure',token=token,structure=structure,source=source,role=kind)
    def publish_value(self,word,source,parent,f,structure):
        if word in self.operands: return
        token='N'+str(len(word))  # display designation, not an arithmetic evaluator
        self.operands[word]={'token':token,'word':word,'source':source,'structure':structure}
        self.library[token]=('V:'+word,); self.by_raw[('V:'+word,)]=token; self.uses[token]=0; self.operand_uses[token]=0
        self.counts[word]={'structure':structure,'source':source}
        self.event('operand',token=token,word=word,source=source,structure=structure)
        wid='W'+str(len(word))
        if wid not in self.wabbits:
            b=dict(f); b['focus']=tuple('unit:'+str(i) for i,_ in enumerate(word)) or ('0',)
            self.birth(wid,parent,b,source,number=word)
        if self.wave:
            old=self.capacity
            self.capacity=union(self.capacity,('value-slot:'+token,))
            self.event('shared-capacity',before=old,after=self.capacity,source=source,via='new operand')
            self.pulses.append((token,source)); self.sync()
    def publish_count(self,f,source,parent=None):
        w=f['count']
        if not w: return
        self.publish_value(w,source,parent,f,f['focus'])
        if self.wave and len(f['focus'])>len(self.capacity):
            old=self.capacity; self.capacity=union(self.capacity,f['focus'])
            self.event('shared-capacity',before=old,after=self.capacity,source=source,via='counted structure'); self.sync()
    def publish_workspace(self,f,source):
        if len(f['work'])>len(self.capacity):
            old=self.capacity; self.capacity=union(self.capacity,f['work'])
            self.event('shared-capacity',before=old,after=self.capacity,source=source); self.sync()
    def publish_join(self,joined,source,parent,f):
        a,b,r=joined
        self.joins.append({'wave':self.wave,'source':source,'wabbit':parent,'left':a,'right':b,'result':r})
        self.event('operand-join',left=a,right=b,result=r,source=source)
        self.publish_value(r,source,parent,f,tuple('unit:'+str(i) for i,_ in enumerate(r)))
        # Generic exact repeated-block recognition, no arithmetic evaluation.
        # Search for blocks already available as operands; expansion by consuming
        # matching marks must cover the entire result. Store proof, not a formula.
        if r:
            for block in tuple(self.operands):
                if not block: continue
                rest=r; repetitions=''; chunks=[]
                while rest.startswith(block):
                    chunks.append(block); repetitions+='1'; rest=rest[len(block):]
                if rest or repetitions not in self.operands: continue
                k=(block,repetitions)
                if k in self.group_keys: continue
                self.group_keys.add(k)
                # Expansion uses the same operand-slot join semantics as search.
                raw=('V:'+block,)
                for _ in repetitions[1:]: raw+=('V:'+block,'W')
                if len(raw)>RAW_GUARD:
                    self.deferred.append({'wave':self.wave,'wabbit':parent,'expr':raw,'start':frame(),'reason':'group expansion guard'})
                    continue
                result,_=apply_raw(frame(),raw)
                if result['data']!=(r,): raise ValueError('group replay mismatch')
                token='G'+str(len(self.groupings)+1)
                self.library[token]=raw; self.by_raw.setdefault(raw,token); self.uses[token]=0
                g={'token':token,'block':block,'repetitions':repetitions,'result':r,'chunks':tuple(chunks),'raw':raw,'source':source}
                self.groupings.append(g); self.event('repeated-block',**g)
    def birth(self,wid,parent,f,source,number=None):
        if wid in self.wabbits: return
        self.wabbits[wid]={'id':wid,'parent':parent,'birth':dict(f),'current':dict(f),'source':source,
                           'number':number,'paths':[],'visits':0,'created':self.wave}
        self.live.append(wid); self.event('birth',id=wid,parent=parent,source=source,at=coord(f))
    def bootstrap(self):
        f=frame(); self.birth('W0',None,f,'foundation',number='')
        self.event('foundation',structure=f['focus'])
        self.publish_value('', 'foundation',None,f,('0',))
        self.publish_structure(f['focus'],'foundation','origin')
        f,_=apply_raw(f,('C',)); self.publish_count(f,'bootstrap first count','W0')
        self.event('bootstrap-count',word=f['count'])
        f,_=apply_raw(f,('X',)); self.event('bootstrap-split',structure=f['focus']); self.publish_structure(f['focus'],'bootstrap split','split')
        f,_=apply_raw(f,('C',)); self.publish_count(f,'bootstrap second count','W0')
        self.event('bootstrap-count',word=f['count'])
        # Preserve the original and the split. W is structural merge, not arithmetic.
        self.event('bootstrap-merge-candidate',original=f['work'],emerged=f['focus'])
        f,_=apply_raw(f,('W',)); self.publish_workspace(f,'bootstrap merge')
        self.event('bootstrap-workspace',structure=f['work'],slots=count(f['work'])); self.publish_structure(f['work'],'bootstrap merge','workspace')
        for wid in self.live:
            self.wabbits[wid]['current']['work']=self.capacity
        self.wabbits['W0']['current']=dict(f)
    def expand(self,expr):
        raw=()
        for token in expr:
            raw+=self.library[token]
            if len(raw)>RAW_GUARD: raise ValueError('expanded-action guard')
        return raw
    def earn(self,raw,source):
        if len(raw)<2 or raw in self.by_raw: return
        token='F'+str(len(self.proofs)+1)
        self.library[token]=raw; self.by_raw[raw]=token; self.uses[token]=0
        self.proofs[token]={'raw':raw,'source':source,'kind':'exact expansion, not arithmetic theorem'}
        self.event('callable',token=token,raw=raw,source=source)
    def split_step_proof(self,depth,source,parent,at):
        # A successful XS exposes two children of the previous step cell.
        # Verify recombination from all four seed headings before publication.
        child='S:'+depth
        if child in self.library: return
        old='S:'+depth[:-1] if depth[:-1] else 'S'
        for h in HEAD:
            f=frame(heading=h)
            a,_=apply_raw(f,(old,)); b,_=apply_raw(f,(child,child))
            if statekey(a)!=statekey(b): raise ValueError('split recombination mismatch')
        self.library[child]=(child,); self.uses[child]=0; self.by_raw[(child,)]=child
        self.event('step-subdivision',token=child,parent=old,source=source,proof='two children replay as parent in all seed headings')
        alias={'h':'0.5','hh':'0.25','hhh':'0.125'}.get(depth,'half:'+depth)
        self.fractional[alias]=child
        f=dict(at); f['step']=depth
        self.birth('W'+alias,parent,f,source)
    def record(self,wid,expr,start,lane):
        start=dict(start); start['data']=(); start['join_pending']=False; start['joined']=None
        try:
            raw=self.expand(expr); end,trace=apply_raw(start,raw)
        except ValueError as e:
            self.deferred.append({'wave':self.wave,'wabbit':wid,'expr':expr,'start':start,'reason':str(e)})
            return None
        pid='P'+str(len(self.paths)+1)
        # Exact macro expansion is the proof; raw intermediate states are retained.
        p={'id':pid,'wave':self.wave,'wabbit':wid,'lane':lane,'expr':expr,'raw':raw,'start':start,'end':end,'trace':trace,'capacity':self.capacity}
        self.paths.append(p); self.wabbits[wid]['paths'].append(pid)
        for t in expr:
            self.uses[t]+=1
            if t in self.operand_uses: self.operand_uses[t]+=1
        for op,f in zip(raw,trace):
            if op=='X': self.publish_structure(f['focus'],pid,'split')
            if op=='C': self.publish_count(f,pid,wid)
            if op=='W':
                self.publish_workspace(f,pid)
                if not f['data']: self.publish_structure(f['work'],pid,'workspace')
            if op=='XS': self.split_step_proof(f['step'],pid,wid,f)
            if f['joined'] is not None: self.publish_join(f['joined'],pid,wid,f)
        self.earn(raw,pid)
        return p
    def next_raw(self):
        if len(self.raw_digits)>len(self.capacity) or len(self.raw_digits)>RAW_GUARD: return None
        # Retain the cursor; newly shared capacity permits longer raw words.
        result=tuple(BASE[i] for i in self.raw_digits)
        k=len(self.raw_digits)-1
        while k>=0 and self.raw_digits[k]==len(BASE)-1:
            self.raw_digits[k]=0; k-=1
        if k<0:
            self.raw_digits=[0]+self.raw_digits
        else: self.raw_digits[k]+=1
        return result
    def next_pair(self):
        # Fair triangular enumeration: every newly published token pairs in both
        # orders with all older tokens. No discovery-specific target expressions.
        tokens=tuple(self.library)
        if self.pair_i>=len(tokens): return None
        a,b=tokens[self.pair_i],tokens[self.pair_j]
        result=(a,b) if self.pair_side==0 else (b,a)
        if self.pair_side==0 and self.pair_i!=self.pair_j: self.pair_side=1
        else:
            self.pair_side=0; self.pair_j+=1
            if self.pair_j>self.pair_i: self.pair_i+=1; self.pair_j=0
        return result
    def next_data(self):
        # Growing triangular frontier, both operand orders and both slot orders.
        words=tuple(self.operands)
        if self.data_i>=len(words): return None
        a,b=words[self.data_i],words[self.data_j]
        if self.data_side: a,b=b,a
        a,b=self.operands[a]['token'],self.operands[b]['token']
        expr=(a,'W',b) if not self.data_order else (a,b,'W')
        if not self.data_order: self.data_order=1
        else:
            self.data_order=0
            if not self.data_side and self.data_i!=self.data_j: self.data_side=1
            else:
                self.data_side=0; self.data_j+=1
                if self.data_j>self.data_i: self.data_i+=1; self.data_j=0
        return expr
    def work(self,wid,expr,lane,commit=True):
        w=self.wabbits[wid]; start=dict(w['current']); start['work']=union(start['work'],self.capacity)
        w['visits']+=1
        p=self.record(wid,expr,start,lane)
        if p and commit:
            w['current']=dict(p['end']); self.sync()
        return p
    def drain_pulses(self):
        while self.pulses:
            token,source=self.pulses.pop(0)
            a=self.work('W0',('I',),'counter-driven-spin')
            b=self.work('W1',('S',),'counter-driven-step')
            wid='W'+token[1:]; c=self.work(wid,('X',),'counter-driven-split')
            self.pulse_log.append((token,source,a['id'] if a else None,b['id'] if b else None,c['id'] if c else None))
            self.event('counter-pulse',token=token,source=source,turn=a['id'] if a else None,step=b['id'] if b else None,split=c['id'] if c else None,slots=self.capacity)
            if c: self.event('structure-subdivision',token=token,source=c['id'],before=c['start']['focus'],after=c['end']['focus'])
    def step_wave(self):
        self.wave+=1; p0=len(self.paths); e0=len(self.events); d0=len(self.deferred)
        # Snapshot prevents births from starving earlier actors. All actors alive
        # at wave entry receive a turn, plus a shared operand frontier in same wave.
        actors=tuple(self.live)
        for k in range(BUDGET):
            if k%2==0: expr=self.next_data(); lane='operand-order-search'
            elif k%8==3 and self.group_cursor<len(self.groupings):
                a=self.groupings[self.group_cursor]['token']; self.group_cursor+=1
                expr=(a,); lane='shared-compression-reuse'
            else:
                expr=self.next_raw() if k%4==1 else self.next_pair(); lane='ordered-slot-search'
            if expr is None: expr=self.next_pair(); lane='ordered-slot-search'
            if expr is None: continue
            wid=actors[k%len(actors)]
            # W0 remains at origin; nonstructural probes branch instead of moving it.
            p=self.work(wid,expr,lane,commit=wid!='W0' or lane=='operand-order-search')
            if p and k%8==1:
                alt=tuple(reversed(expr)) if len(expr)>1 and expr!=tuple(reversed(expr)) else ('I',) if expr!=('I',) else ('S',)
                self.births+=1; child='B'+str(self.births)
                self.birth(child,wid,p['start'],p['id']); self.wabbits[child]['visits']+=1
                q=self.record(child,alt,p['start'],'inherited-tangent')
                if q: self.wabbits[child]['current']=dict(q['end']); self.sync()
                if q:
                    evidence={'a':p['id'],'b':q['id'],'same_coordinate':(p['end']['x'],p['end']['y'])==(q['end']['x'],q['end']['y']),'same_state':p['end']==q['end'],'reversed_order':alt==tuple(reversed(expr))}
                    self.interactions.append(evidence); self.event('slot-interaction',**evidence)
            self.drain_pulses()
        for wid in actors:
            if wid=='W0':
                self.work(wid,('I',),'persistent-origin'); self.drain_pulses(); continue
            # Actor's own counter structure is available as a typed operand, and
            # its physical exploration continues from its actual current state.
            w=self.wabbits[wid]; expr=self.next_pair() or ('I','S')
            self.work(wid,expr,'persistent-actor')
            # Also exercise own value with a shared operand, not a separate evaluator.
            if w['number'] is not None and w['number'] in self.operands:
                own=self.operands[w['number']]['token']; words=tuple(self.operands)
                other=self.operands[words[self.wave%len(words)]]['token']
                self.work(wid,(own,'W',other),'personal-value-remap')
            self.drain_pulses()
        self.sync()
        self.event('wave',paths=len(self.paths)-p0,shared_slots=len(self.capacity))
        return repr((self.paths[p0:],self.events[e0:],self.deferred[d0:],self.capacity,tuple(self.library.items())))
    def verify(self):
        for p in self.paths:
            try:
                if self.expand(p['expr'])!=p['raw']: return False,p['id']+' expansion'
                f,t=apply_raw(p['start'],p['raw'])
                if f!=p['end'] or t!=p['trace']: return False,p['id']+' trace'
            except ValueError as e: return False,str(e)
        for e in self.events:
            if e['kind']=='step-subdivision':
                for h in HEAD:
                    f=frame(heading=h); a,_=apply_raw(f,(e['parent'],)); b,_=apply_raw(f,(e['token'],e['token']))
                    if a!=b: return False,e['token']+' subdivision'
        for i in self.interactions:
            a,b=(self.paths[int(i[key][1:])-1] for key in ('a','b'))
            if a['start']!=b['start'] or (i['reversed_order'] and a['expr']!=tuple(reversed(b['expr']))): return False,'interaction evidence'
            if i['same_state']!=(a['end']==b['end']) or i['same_coordinate']!=((a['end']['x'],a['end']['y'])==(b['end']['x'],b['end']['y'])): return False,'interaction result'
        for word,o in self.operands.items():
            if self.library[o['token']]!=('V:'+word,): return False,'operand token'
            if o['source'].startswith('P'):
                p=self.paths[int(o['source'][1:])-1]
                if not any((op=='C' and f['count']==word) or (f['joined'] is not None and f['joined'][2]==word) for op,f in zip(p['raw'],p['trace'])): return False,'operand provenance'
        for token,source,turn,step,split_id in self.pulse_log:
            for pid,op,lane in ((turn,'I','counter-driven-spin'),(step,'S','counter-driven-step'),(split_id,'X','counter-driven-split')):
                if pid is None: continue  # a guarded attempt is retained as deferred
                p=self.paths[int(pid[1:])-1]
                if p['raw']!=(op,) or p['lane']!=lane or int(pid[1:])<=int(source[1:]): return False,'counter pulse provenance'
        for structure,o in self.structures.items():
            f,_=apply_raw(frame(),self.library[o['token']])
            if f['focus']!=structure: return False,'structure token'
            if o['source'].startswith('P'):
                p=self.paths[int(o['source'][1:])-1]
                if not any(structure in (f['focus'],f['work']) for f in p['trace']): return False,'structure provenance'
        for j in self.joins:
            p=self.paths[int(j['source'][1:])-1]
            if (j['left'],j['right'],j['result']) not in tuple(f['joined'] for f in p['trace']): return False,'join evidence'
        for g in self.groupings:
            f,_=apply_raw(frame(),g['raw'])
            if f['data']!=(g['result'],) or self.library[g['token']]!=g['raw'] or ''.join(g['chunks'])!=g['result'] or count(g['chunks'])!=g['repetitions']: return False,'group proof'
            p=self.paths[int(g['source'][1:])-1]
            if not any(f['joined'] is not None and f['joined'][2]==g['result'] for f in p['trace']): return False,'group provenance'
        for token,proof in self.proofs.items():
            p=self.paths[int(proof['source'][1:])-1]
            if p['raw']!=proof['raw'] or self.library[token]!=p['raw']: return False,token+' provenance'
        return True,str(len(self.paths))+' paths and '+str(len(self.proofs))+' callable proofs'
    def status(self):
        print('\n'+BUILD+' | wave',self.wave,'| counters',len(self.counts),'| shared slots',len(self.capacity))
        print('Wabbits',len(self.wabbits),'| paths',len(self.paths),'| callable tokens',len(self.library),'| deferred',len(self.deferred))
        print('help / run 10 / wabbit 3 / path 3 / recent 1 / debug help')
    def show_path(self,p):
        print('\n'+p['id'],p['wabbit'],'wave',p['wave'],p['lane'])
        print(' SYMBOLIC DATA | slots:', ' '.join(p['expr']), '| occupied',len(p['expr']),'available',len(p['capacity']))
        print(' raw:', ' '.join(p['raw']));
        for f in p['trace']:
            if f['joined'] is not None:
                a,b,r=f['joined']; print(' DATA JOIN:',len(a),'+',len(b),'=',len(r),'| unary:',a or '0',b or '0','->',r or '0')
        print(' start:',coord(p['start']))
        for op,f in zip(p['raw'],p['trace']): print('  '+op+' -> '+coord(f),' focus',f['focus'],'count',f['count'] or 'unresolved')
        print(' end:',coord(p['end'])); print(' PLANE trace (symbolic): '+ ' -> '.join(coord(f) for f in (p['start'],)+p['trace']))
        states=(p['start'],)+p['trace']
        if all(not d for f in states for axis in ('x','y') for _,d in f[axis]):
            def gridpoint(f):
                return tuple(sum(1 if s=='+' else -1 for s,_ in f[a]) for a in ('x','y'))
            pts=[gridpoint(f) for f in states]; xs=[x for x,y in pts]+[0]; ys=[y for x,y in pts]+[0]
            if max(xs)-min(xs)<=24 and max(ys)-min(ys)<=16:
                for y in range(max(ys),min(ys)-1,-1):
                    print(str(y).rjust(4),' '.join('*' if (x,y)==pts[-1] else 'B' if (x,y)==pts[0] else 'o' if (x,y) in pts else '+' if (x,y)==(0,0) else '|' if x==0 else '-' if y==0 else '.' for x in range(min(xs),max(xs)+1)))
                print('     x:',min(xs),'to',max(xs),'| B=start *=end o=visited')
    def show_wabbit(self,name):
        wid=name if name in self.wabbits else 'W'+name
        if wid not in self.wabbits: print('Not yet emerged:',name); return
        w=self.wabbits[wid]; print('\n',wid,'parent',w['parent'],'source',w['source'],'visits',w['visits'])
        print(' birth:',coord(w['birth']),'current:',coord(w['current']))
        print(' own structural focus:',w['current']['focus'],'counter:',w['number'])
        print(' shared slots:',len(self.capacity),'local slots:',len(w['current']['work']),'shared operations:',len(self.library),'own paths:',len(w['paths']))
        if w['number'] is not None:
            print(' own unary:',w['number'] or '0','designation:',len(w['number']))
            for j in self.joins:
                if w['number'] in (j['left'],j['right'],j['result']): print(' DATA',j['source'],len(j['left']),'+',len(j['right']),'=',len(j['result']))
        for pid in w['paths']: self.show_path(self.paths[int(pid[1:])-1])
    def show_operands(self):
        for word,o in self.operands.items(): print(o['token'],'designation',len(word),'unary',word or '0','source',o['source'],'uses',self.operand_uses[o['token']])
    def show_counter(self,n):
        word=count(range(n)); r=self.counts.get(word)
        print('\nCOUNTER',n,'| symbolic successor word',word or '0', '| record',r or 'not yet counted')
        self.show_wabbit(str(n))

HELP='''run N       N new saved waves (run = one)
run A B     inclusive wave range, starting at next wave
3 / 1 10    counter lookup / inclusive range
wabbit 3    identity, current/birth state, recipes
wabbit 0.5  fractional identity (notation alias)
wabbit      index (W = counter, B = branch)
path P3     path by ID; path 3 = wave 3 paths
slots       universal workspace; slots 3 = W3 workspace
operands    shared typed data structures and use counts
structures  selectable origin, split and workspace objects
expressions [N] observed joins; optional number filter
groups [N]  repeated-block proof and callable expansions
operations  available tokens, exact expansions and use counts
discovered  all discovery events; recent N = last N waves
bootstrap   initial structural evidence
status / clear / help / debug help / exit'''
DEBUG='''debug verify    replay paths and callable provenance
debug pending   retained deferred packets and reasons
debug state     scheduler cursors and structural counts
debug limits    supplied rules and outstanding limitations
debug clear     clear screen only (no evidence deleted)'''
LIMITS='''Supplied: four-state cardinal I, step-cell geometry, equal binary split,
cell cancellation/recombination, structural count, workspace union, host search.
Supplied: typed operand placement, structural concatenation, generic block recognition,
frontier and counter-pulse scheduling. Earned: observed operand relations, exact
callable sequences, repeated-block recipes and verified subdivision reuse; not general
arithmetic operators. Decimal aliases are UI labels. No fractional-angle
geometry, general division, multiplication theorem, or pi discovery yet.
Base work budget plus one persistent visit per existing actor and per-path guards; deferred packets retained but
not automatically retried. No total wave cap. Round-robin is host supplied.
Journal deterministic replay; checksum is not a cryptographic signature.'''

def load(filename):
    g=Genesis()
    try:
        with open(filename,'r',encoding='utf-8') as f: lines=f.readlines()
    except FileNotFoundError:
        with open(filename,'x',encoding='utf-8') as f: f.write(SCHEMA+'\n')
        return g
    if not lines or lines[0].rstrip('\n')!=SCHEMA: raise ValueError('wrong archive schema; original unchanged')
    for line in lines[1:]:
        if not line.endswith('\n'): raise ValueError('incomplete journal tail; preserve original and recover complete lines to a new file')
        checksum,sep,payload=line[:-1].partition('|')
        if not sep or digest(payload)!=checksum: raise ValueError('journal integrity failure')
        if g.step_wave()!=payload: raise ValueError('journal replay mismatch')
    return g

def save_wave(g,filename):
    payload=g.step_wave()
    with open(filename,'a',encoding='utf-8') as f:
        f.write(digest(payload)+'|'+payload+'\n'); f.flush()

def recover(source,destination):
    g=Genesis(); accepted=[]
    with open(source,'r',encoding='utf-8') as f:
        if f.readline()!=SCHEMA+'\n': raise ValueError('wrong schema')
        for line in f:
            if not line.endswith('\n'): break
            checksum,sep,payload=line[:-1].partition('|')
            if not sep or digest(payload)!=checksum: break
            if g.step_wave()!=payload: break
            accepted.append(line)
    with open(destination,'x',encoding='utf-8') as f:
        f.write(SCHEMA+'\n'); f.writelines(accepted)
    return len(accepted)

def main(filename=DEFAULT):
    try: g=load(filename)
    except (ValueError,OSError) as e:
        print('Archive error:',e)
        try:
            dest=input('Recover verified prefix to a NEW filename (blank to exit): ').strip()
            if dest: print('Recovered',recover(filename,dest),'waves to',dest,'; original unchanged.')
        except (ValueError,OSError,EOFError,KeyboardInterrupt) as err: print('Recovery:',err)
        return
    g.status(); print('Archive:',filename)
    while True:
        try:
            args=input('Genesis > ').replace('[',' ').replace(']',' ').split()
            if not args: continue
            cmd=args[0].lower(); a=args[1:]
            if cmd in ('exit','quit'): break
            elif cmd=='help': print(HELP)
            elif cmd=='status': g.status()
            elif cmd=='run':
                if len(a)>2: raise ValueError('run N or run A B')
                n=int(a[0]) if a else 1
                if len(a)==2:
                    if n!=g.wave+1: raise ValueError('range must start at next wave '+str(g.wave+1))
                    n=int(a[1])-n+1
                if n<1: raise ValueError('positive run count required')
                for _ in range(n):
                    try: save_wave(g,filename)
                    except (OSError,KeyboardInterrupt) as e:
                        print('Save interrupted. Reopen archive before continuing:',e); return
                    print('Saved wave',g.wave,'| paths',len(g.paths),'| slots',len(g.capacity))
            elif cmd.isdigit():
                lo=int(cmd); hi=int(a[0]) if a else lo
                if hi<lo: raise ValueError('end must follow start')
                for n in range(lo,hi+1): g.show_counter(n)
            elif cmd=='wabbit':
                if a: g.show_wabbit(a[0])
                else: print(' '.join(g.wabbits))
            elif cmd=='path':
                if not a: print('path P3 or path 3'); continue
                for p in g.paths:
                    if p['id'].lower()==a[0].lower() or (a[0].isdigit() and int(a[0])<=p['wave']<=int(a[1] if len(a)>1 else a[0])): g.show_path(p)
            elif cmd=='slots':
                print('Shared slots',len(g.capacity),g.capacity,'| available tokens',tuple(g.library))
                if a:
                    w=g.wabbits.get('W'+a[0]); print('local + shared:',union(w['current']['work'],g.capacity) if w else 'not yet emerged')
            elif cmd=='operands': g.show_operands()
            elif cmd=='structures':
                for structure,o in g.structures.items(): print(o['token'],o['kind'],structure,'source',o['source'],'uses',g.uses[o['token']])
            elif cmd=='expressions':
                for j in g.joins:
                    if not a or int(a[0]) in (len(j['left']),len(j['right']),len(j['result'])): print(j['source'],j['wabbit'],len(j['left']),'+',len(j['right']),'=',len(j['result']),'| unary',j['left'] or '0',j['right'] or '0','->',j['result'] or '0')
            elif cmd=='groups':
                for r in g.groupings:
                    if not a or int(a[0]) in (len(r['block']),len(r['repetitions']),len(r['result'])): print(r['token'],len(r['block']),'repeated',len(r['repetitions']),'->',len(r['result']),'source',r['source'],'uses',g.uses[r['token']])
            elif cmd=='operations':
                for t,raw in g.library.items(): print(t,'=', ' '.join(raw),'uses',g.uses[t],g.proofs.get(t,''))
            elif cmd in ('discovered','recent','bootstrap'):
                for e in g.events:
                    if cmd=='discovered' or (cmd=='bootstrap' and e['wave']==0) or (cmd=='recent' and e['wave']>g.wave-int(a[0] if a else '1')): print(e)
            elif cmd=='debug':
                sub=a[0] if a else 'help'
                if sub=='help': print(DEBUG)
                elif sub=='verify':
                    ok,msg=g.verify(); print('PASS' if ok else 'FAIL',msg)
                elif sub=='pending':
                    for d in g.deferred: print(d)
                elif sub=='state': g.status(); print('raw',g.raw_digits,'pair',g.pair_i,g.pair_j,g.pair_side,'actor',g.actor)
                elif sub=='limits': print(LIMITS)
                elif sub=='clear': print('\033[2J\033[H',end='')
                else: print(DEBUG)
            elif cmd=='clear': print('\033[2J\033[H',end='')
            else: print('Unknown command. Type help.')
        except (ValueError,IndexError,KeyError) as e: print('Command:',e)
        except (EOFError,KeyboardInterrupt): print('\nExit. Completed waves saved.'); break
if __name__=='__main__': main()
