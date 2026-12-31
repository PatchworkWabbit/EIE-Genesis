# EIE Genesis Continuation v0.8.0 | Stage 8 | continuation of ZERO
# Revision: restore prior EIE requirements; preserve Stage 7 source/journal.
# Journal format ZERO-J1 is retained; build identity prevents cross-build replay.
BUILD = 'EIE Genesis Continuation v0.8.0 / Stage 8'
ARCHIVE = 'eie_genesis_continuation_v0_8_0.journal'
FORMAT = 'ZERO-J1'

# Supplied physical/structural primitives, NOT claimed as discoveries:
# marks, juxtaposition, equal partition, recombination, oriented unit movement,
# four cardinal anchors, matching opposites, enumeration, exact comparison.
# Quantities are signed collections of cells, each cell measured by a word.
# A denominator word is the count of equal parts of its original unit.
UNIT = '1'
ZERO = ()

def marks(items):
    return ''.join('1' for _ in items)

def repeat(word, count):
    return ''.join(word for _ in count)

def cell(sign, denominator=UNIT):
    return ((sign, denominator),)

def match(a, b):
    # Exact equality by common refinement; no division, gcd, float or Fraction.
    # Products here are literal repetition of subdivision marks.
    ds = list(dict.fromkeys(d for _,d in a+b))
    weights={}
    for d in ds:
        w=UNIT
        for q in ds:
            if q != d:
                if len(w)*len(q)>20000: raise ValueError('comparison refinement budget')
                w=repeat(w,q)
        weights[d]=w
    positive=[]; negative=[]
    for seq, flip in ((a,False),(b,True)):
        for s,d in seq:
            (positive if (s=='+' and not flip) or (s=='-' and flip) else negative).append(weights[d])
    return ''.join(positive)==''.join(negative)

def compact(q):
    # Lossless cancellation of identical opposite cells; no arithmetic evaluator.
    out=[]
    for s,d in q:
        opposite=('-' if s=='+' else '+',d)
        if opposite in out: out.remove(opposite)
        else: out.append((s,d))
    return tuple(out)

def key(q):
    # Canonical structural ordering, not fraction reduction.
    return tuple(sorted(compact(q)))

def partition(q, count):
    if not count: raise ValueError('no subdivisions')
    if len(count)>32 or len(q)>128 or any(len(d)*len(count)>256 for _,d in q): raise ValueError('partition resource budget')
    piece=tuple((s,repeat(d,count)) for s,d in q)
    return tuple(piece for _ in count)

def whole(word): return tuple(('+',UNIT) for _ in word)

def display(q):
    q=compact(q)
    if not q: return '0'
    # Presentation only: preserve non-whole cell denominations, not decimal guesses.
    if all(d==UNIT for _,d in q):
        return ('-' if q[0][0]=='-' else '')+str(len(q))
    buckets={}
    for s,d in q: buckets[(s,d)]=buckets.get((s,d), '')+'1'
    return ' '.join(s+str(len(w))+'/'+str(len(d)) for (s,d),w in buckets.items())

def heading(h): return ('+','i','-','-i')[h]
def state(x=ZERO,y=ZERO,h=0): return (x,y,h)
def walk(st, op):
    x,y,h=st
    if op=='I': return (x,y,(h+1)%4)
    if op=='S': q=cell('+')
    elif isinstance(op,tuple) and op[0]=='STEP': q=op[1]
    else: raise ValueError('not movement')
    if h in (2,3): q=tuple(('-' if s=='+' else '+',d) for s,d in q)
    if h in (0,2): x=compact(x+q)
    else: y=compact(y+q)
    if len(x)+len(y)>256: raise ValueError('movement resource budget')
    return (x,y,h)
def same(a,b): return a[2]==b[2] and match(a[0],b[0]) and match(a[1],b[1])
def point(st): return '('+display(st[0])+', '+display(st[1])+'i) heading '+heading(st[2])
def digest(s):
    # Non-cryptographic corruption check; not a security claim.
    h=2166136261
    for c in s: h=((h^ord(c))*16777619)&0xffffffff
    return str(h)

class Genesis:
    def __init__(self, filename=None):
        self.filename=filename; self.wave=0; self.readonly=False; self.verified_lines=[]; self.recovery_reason=None
        self.values={}; self.structures={}; self.ops={'I':('I',),'S':('S',)}
        self.op_index={('I',):'I',('S',):'S'}; self.proofs={}; self.records=[]
        self.wabbits={}; self.capacity=''; self.events=[]; self.pulses=[]
        self.pool=[]; self.expr_seen=set(); self.frontier=[]; self.branches=[]; self.feedback=[]
        self.revision=0; self.boot=[]; self.runs=[]; self.usage={}; self.pending=[]
        self.groups=[]; self.decimals={}; self.sectors=[]; self.last_errors=[]
        self.data_functions={}; self.data_index={}; self.sector_index=set(); self.spin_trace=[]
        self.value_proofs={}; self.expression_proofs={}; self.path_index={}
        self.links=[]; self.rays={}; self.turn_witnesses=[]; self.shapes={}; self.shape_paths={}
        self.waiting=[]; self.recovered=[]; self.wait_cursor=0
        self.bootstrap()
    def publish(self, token):
        if token not in self.pool:
            self.pool.append(token); self.revision+=1
    def event(self, kind, data): self.events.append((self.wave,kind,data))
    def expand(self, word, source):
        if len(word)>len(self.capacity):
            self.capacity=word; self.event('capacity',(word,source))
    def spawn(self, wid, parent=None, birth=None, number=None):
        if wid in self.wabbits: return self.wabbits[wid]
        if birth is None: birth=state()
        w={'id':wid,'parent':parent,'birth':birth,'current':birth,'number':number,
           'history':[],'visits':0,'cursor':0,'data_cursor':0,'active':(),
           'alternatives':[],'revision':-1,'branch_cursor':0,'local':'','turns':0,'order_cursor':0,'fn_cursor':0,'retry_cursor':0,
           'primitive':None,'self_cursor':0,'prefix_cursors':{},'prefix_cursor':0,'prefix_limit':0,
           'last_commit':None,'needed':0,'used':0}
        self.wabbits[wid]=w; self.event('birth',(wid,parent,birth)); return w
    def value(self, q, proof, owner='0', bootstrap=False):
        q=key(q)
        if len(q)>128: raise ValueError('value resource budget')
        if q in self.values: return self.values[q]
        # Preserve different subdivisions but attach equivalent existing designation.
        # Identical representations are deduplicated. Exact comparisons are guarded.
        token='V'+str(len(self.values)); self.values[q]=token; self.structures[token]=q
        self.publish(token); self.value_proofs[token]=proof; self.event('value',(token,q,proof))
        if not bootstrap: self.feedback.append(token)
        if all(s=='+' and d==UNIT for s,d in q):
            number=str(len(q)); parent=None if bootstrap else owner
            birth=state() if bootstrap else self.wabbits[owner]['current']
            self.spawn(number,parent,birth,q)
            if not bootstrap:
                self.expand(self.capacity+'1',proof)
                # Three independent pending capabilities; no fixed I->S->split drain.
                for task in ('I','X'):
                    self.pulses.append((token,task,proof))
        return token
    def bootstrap(self):
        origin='0'; first=marks(origin); children=origin+origin; second=marks(children); workspace=origin+children
        self.boot=[('foundation',origin),('count',first),('split',children),
                   ('count',second),('merge',origin+'|'+children),('workspace',workspace)]
        self.expand(marks(workspace),'bootstrap original and split')
        for word in ('',first,second): self.value(whole(word),'bootstrap',bootstrap=True)
        for p in ('X','C','W','J','M'): self.publish(p)
        self.publish('I'); self.publish('S')
        self.event('bootstrap',tuple(self.boot))
        self.wabbits['0']['primitive']='origin'
        self.ray(state(), 'bootstrap')
        self.pulses.append((self.values[whole(first)],'S:ray:+','bootstrap'))
    def ray(self, birth, proof):
        # A permanent directional explorer is born only at a witnessed orientation.
        h=birth[2]
        if h not in self.rays:
            wid='ray:'+heading(h)
            w=self.spawn(wid,'0',birth)
            w['primitive']='directional'; self.rays[h]=wid
            self.event('directional-owner',(wid,proof,birth))
        return self.rays[h]
    def proof_of(self, token):
        return self.value_proofs.get(token,self.proofs.get(token,self.expression_proofs.get(token)))
    def earn(self, raw, proof):
        raw=tuple(raw)
        if len(raw)<2 or len(raw)>32: return None
        if raw in self.op_index: return self.op_index[raw]
        token='F'+str(len(self.proofs)+1); self.ops[token]=raw; self.op_index[raw]=token
        self.proofs[token]=proof; self.publish(token); self.event('function',(token,raw,proof)); return token
    def earn_step(self, piece, proof, owner):
        if not piece: return None
        raw=(('STEP',piece),)
        if raw in self.op_index: return self.op_index[raw]
        token='F'+str(len(self.proofs)+1); self.ops[token]=raw; self.op_index[raw]=token
        self.proofs[token]=proof; self.publish(token); self.event('step',(token,piece,proof))
        # Fractional identity is exact structure; display lookup accepts familiar forms.
        self.spawn('part:'+display(piece),owner,self.wabbits[owner]['current'],piece)
        return token
    def execute(self, expr, initial, data=()):
        st=initial; stack=list(data); trace=[st]; raw=[]; observations=[]
        expanded=[]
        def expand(tokens):
            for t in tokens:
                if t in self.data_functions: expand(self.data_functions[t])
                else: expanded.append(t)
                if len(expanded)>96: raise ValueError('expanded expression budget')
        expand(expr)
        for token in expanded:
            if token in self.structures: stack.append(self.structures[token]); continue
            if token in self.ops:
                for primitive in self.ops[token]:
                    st=walk(st,primitive); trace.append(st); raw.append(primitive)
                    if len(raw)>96: raise ValueError('expanded path budget')
            elif token=='J' or token=='M':
                # Generic structural juxtaposition; M preserves grouping evidence.
                if len(stack)<2: raise ValueError('needs two data structures')
                b=stack.pop(); a=stack.pop(); result=compact(a+b); stack.append(result)
                observations.append(('join',a,b,result))
            elif token=='X':
                if len(stack)<2: raise ValueError('split needs quantity and count')
                c=stack.pop(); a=stack.pop()
                if not c or any(s!='+' or d!=UNIT for s,d in c): raise ValueError('split count not whole')
                pieces=partition(a,marks(c))
                merged=tuple(z for p in pieces for z in p)
                if not match(a,merged): raise ValueError('partition mismatch')
                stack.append(pieces[0]); observations.append(('split',a,c,pieces))
            elif token=='C':
                if not stack: raise ValueError('count needs structure')
                q=stack[-1]; stack.append(whole(marks(q))); observations.append(('count',q,stack[-1]))
            elif token=='W':
                if not stack: raise ValueError('workspace needs structure')
                observations.append(('workspace',marks(stack[-1])))
            else: raise ValueError('unknown token')
            if len(stack)>64 or any(len(q)>128 for q in stack): raise ValueError('stack resource budget')
        return st,tuple(stack),tuple(trace),tuple(raw),tuple(observations)
    def record(self,w,expr,lane='search',commit=False,initial_data=None, start=None):
        start=w['current'] if start is None else start
        data=w['active'] if initial_data is None else initial_data
        if len(expr)>len(self.capacity):
            w['needed']=max(w['needed'],len(expr))
            packet=(w['id'],tuple(expr),start,data,lane,commit,w['last_commit'])
            if packet not in self.waiting: self.waiting.append(packet)
            return None
        try: result=self.execute(expr,start,data)
        except ValueError as e:
            self.pending.append((w['id'],tuple(expr),start,data,str(e))); return None
        pid='P'+str(len(self.records)+1)
        rec=(pid,self.wave,w['id'],tuple(expr),start,data,result,lane)
        # Replay before publishing, and preserve every input and output.
        if self.execute(expr,start,data)!=result: raise RuntimeError('replay mismatch')
        self.records.append(rec); self.path_index[pid]=rec; w['history'].append(pid); w['revision']=self.revision
        w['used']=max(w['used'],len(expr))
        end,stack,trace,raw,obs=result
        for tok in expr:
            if tok in self.proofs or tok in self.data_functions: self.usage[tok]=self.usage.get(tok,0)+1
            proof=self.proof_of(tok)
            if proof is not None:
                original=self.path_index.get(proof)
                self.links.append((pid,w['id'],tok,proof,original[2] if original else '0'))
        if commit: w['current']=end; w['active']=stack; w['last_commit']=pid
        if raw:
            self.earn(raw,pid)
            # Ordered path identities: equal endpoints do not imply identical shapes.
            if any(a[:2]!=b[:2] for a,b in zip(trace,trace[1:])):
                shape_key=(start[2],raw)
                if shape_key not in self.shapes:
                    sid='G'+str(len(self.shapes)+1); self.shapes[shape_key]=(sid,pid)
                    self.event('path-shape',(sid,pid))
                self.shape_paths[pid]=self.shapes[shape_key][0]
            # Coordinate magnitudes as shared data, separate from action count.
            for q in end[:2]:
                if len(q)<=128: self.value(q,pid,w['id'])
        for ob in obs:
            if ob[0]=='join':
                self.value(ob[3],pid,w['id'])
                # Recognition of repeated structural blocks (not a multiplication evaluator).
                result=ob[3]
                for block in (ob[1],ob[2]):
                    if not block or not result: continue
                    remaining=result; repetitions=''
                    while remaining[:len(block)]==block:
                        remaining=remaining[len(block):]; repetitions+='1'
                    if not remaining and len(repetitions)>1:
                        self.groups.append((pid,block,repetitions,result))
                        self.value(whole(repetitions),pid,w['id'])
            elif ob[0]=='split':
                _,a,c,pieces=ob; piece=pieces[0]
                self.value(piece,pid,w['id']); self.earn_step(piece,pid,w['id'])
                self.expand(marks(pieces),pid)
                # Fractional step recombination evidence is explicit in observation.
                self.event('split-proof',(pid,a,c,piece))
            elif ob[0]=='count': self.value(ob[2],pid,w['id'])
            elif ob[0]=='workspace': self.expand(ob[1],pid)
        # A self-contained expression can be called as one slot on any later stack.
        if not data and len(stack)==1 and obs and len(expr)>1 and not raw:
            canonical=tuple(expr)
            if canonical not in self.data_index:
                t='E'+str(len(self.data_functions)+1)
                self.data_functions[t]=canonical; self.data_index[canonical]=t; self.expression_proofs[t]=pid
                self.publish(t); self.event('expression-function',(t,canonical,pid))
        w['local']=self.capacity
        return pid
    def candidate(self,w):
        # Diagonal fair enumeration of ordered pairs of live shared data tokens.
        # Every new value enters the same enumeration, including within this wave.
        k=w['data_cursor']; layer=0
        while k>=2*layer+1: k-=2*layer+1; layer+=1
        vals=list(self.values.values())
        if layer>=len(vals): return None
        w['data_cursor']+=1
        a,b=(layer,k) if k<=layer else (k-layer-1,layer)
        return vals[a],vals[b]
    def search_data(self,w,pair=None):
        if pair is None:
            # Every number-owning wabbit revisits its own mapping against the same
            # live operand registry, in both orders, alongside its general frontier.
            own=self.values.get(key(w['number'])) if w['number'] is not None else None
            vals=list(self.values.values()); cursor=w['self_cursor']
            if own is not None and cursor//2<len(vals):
                other=vals[cursor//2]; w['self_cursor']+=1
                pair=(own,other) if cursor%2==0 else (other,own)
            else: pair=self.candidate(w)
        if pair is None: return
        a,b=pair
        # The same generic arity search handles every structural core. It tries
        # ordered operands and all applicable first operations. A persistent
        # cursor explores subsequent operations on the actual output stack.
        def eligible(stack):
            if not stack: return ()
            opts=['C','W']
            if len(stack)>=2:
                opts.extend(('J','M'))
                if stack[-1] and all(s=='+' and d==UNIT for s,d in stack[-1]): opts.append('X')
            return tuple(opts)
        for prefix in ((a,), (a,b)):
            stack=tuple(self.structures[t] for t in prefix)
            for op in eligible(stack):
                expr=prefix+(op,)
                p=self.record(w,expr,'data' if len(prefix)==2 else 'core-order',initial_data=())
                if p and len(expr)<len(self.capacity):
                    result=self.path_index[p][6]
                    opts=eligible(result[1])
                    if opts:
                        k=w['order_cursor']; w['order_cursor']+=1
                        self.record(w,expr+(opts[k%len(opts)],),'core-order',initial_data=())
        # Persistent stack: use an earned self-contained expression as a new component.
        if self.data_functions:
            fns=list(self.data_functions); ix=w['fn_cursor']; w['fn_cursor']+=1
            f=fns[ix%len(fns)]
            if len(w['active'])<12:
                self.record(w,(f,),'persistent-workspace',commit=True)
            else:
                self.record(w,('J',),'persistent-workspace',commit=True)
            # An earned expression and another live operand can interact in either order.
            self.record(w,(f,b,'J'),'function-interaction',initial_data=())
            self.record(w,(b,f,'J'),'function-interaction',initial_data=())
    def continue_slots(self,w):
        # A record is the original owner's prefix, not a copied workspace.
        # Revisit prefixes in finite passes; new shared tokens are visible on later passes.
        if not w['history']: return
        if w['prefix_cursor']>=w['prefix_limit']:
            w['prefix_cursor']=0; w['prefix_limit']=len(w['history'])
        pid=w['history'][w['prefix_cursor']]; w['prefix_cursor']+=1
        r=self.path_index[pid]; expr=r[3]; result=r[6]
        # Do not freeze a cursor when capacity is inadequate: preserve the requirement.
        if len(expr)>=len(self.capacity):
            w['needed']=max(w['needed'],len(expr)+1); return
        cursor=w['prefix_cursors'].get(pid,0)
        if cursor>=len(self.pool): return
        tok=self.pool[cursor]; w['prefix_cursors'][pid]=cursor+1
        # Only commit a continuation if its checkpoint still belongs to this owner.
        commit=(pid==w['last_commit'] and w['current']==result[0] and w['active']==result[1]
                and w['primitive'] is None)
        self.record(w,expr+(tok,),'owned-continuation',commit=commit,initial_data=r[5],start=r[4])
    def retry_waiting(self):
        # Exact retained checkpoint. Never overwrite a parent that has advanced.
        if not self.waiting: return
        for i,packet in enumerate(self.waiting):
            wid,expr,start,data,lane,commit,last=packet
            if len(expr)>len(self.capacity): continue
            self.waiting.pop(i); w=self.wabbits[wid]
            safe_commit=commit and w['last_commit']==last and w['current']==start and w['active']==data
            p=self.record(w,expr,lane,commit=safe_commit,initial_data=data,start=start)
            if p: self.recovered.append((wid,p,packet))
            break
    def split_sector(self,token,source):
        # Angular address only. The ring is a formal full-turn structure, not a
        # precomputed Cartesian circle. Non-cardinal movement remains unimplemented.
        q=self.structures[token]; count=marks(q)
        if len(count)<2 or len(count)>32 or count in self.sector_index: return
        if len(self.spin_trace)<4: return
        pieces=partition(cell('+'),count)
        if not match(cell('+'),tuple(z for p in pieces for z in p)): return
        self.sector_index.add(count)
        for j,piece in enumerate(pieces):
            address=tuple(z for p in pieces[:j] for z in p)
            sid='sector:'+str(len(count))+':'+str(j)
            self.sectors.append((sid,address,piece,source))
            self.spawn(sid,'0',self.wabbits['0']['current'],piece)
        self.event('angular-partition',(count,source))
    def explore(self,w):
        w['visits']+=1; w['local']=self.capacity
        # Independent persistent frontiers. Ordered movement slots use a fair diagonal.
        mov=list(self.ops); k=w['cursor']; layer=0
        while k>=2*layer+1: k-=2*layer+1; layer+=1
        if layer<len(mov):
            a,b=(layer,k) if k<=layer else (k-layer-1,layer)
            expr=(mov[a],mov[b]); w['cursor']+=1
            before=w['current']; p=self.record(w,expr,'movement',commit=w['primitive'] is None,initial_data=w['active'])
            if p and expr[0]!=expr[1]:
                # Alternative from the identical birth state; parent has already moved.
                alternative=tuple(reversed(expr)); w['alternatives'].append((before,alternative))
                self.branches.append((w['id'],before,alternative))
        self.search_data(w)
        general=self.candidate(w)
        if general is not None: self.search_data(w,general)
        self.continue_slots(w)
    def pulse(self):
        if not self.pulses: return
        # Each availability event carries its proof; the S explorer is associated
        # with the actual orientation produced by I, rather than hardcoded W1.
        def owner(task):
            token,op,_=task
            if op=='I': return '0'
            if op.startswith('S:'): return op[2:]
            return str(len(self.structures[token]))
        index=min(range(len(self.pulses)),key=lambda j:(self.wabbits[owner(self.pulses[j])]['visits'],j))
        token,op,source=self.pulses.pop(index)
        w=self.wabbits[owner((token,op,source))]; w['visits']+=1
        if op=='I':
            p=self.record(w,('I',),'counter-availability',commit=True)
            if p:
                self.spin_trace.append(p); self.turn_witnesses.append(p)
                rid=self.ray(w['current'],p)
                self.pulses.append((token,'S:'+rid,p))
                # Closure is recognized from actual checkpoints, not an assigned label.
                start=self.path_index[self.turn_witnesses[0]][4]
                if w['current']==start:
                    seq=tuple('I' for _ in self.turn_witnesses)
                    closure=self.record(w,seq,'rotation-closure',initial_data=(),start=start)
                    if closure: self.event('full-turn',(closure,tuple(self.turn_witnesses)))
                    self.turn_witnesses=[]
                if len(self.spin_trace)>=4: self.split_sector(token,source)
        elif op.startswith('S:'):
            self.record(w,('S',),'counter-availability',commit=True)
        else:
            counts=[t for q,t in self.values.items() if q and all(s=='+' and d==UNIT for s,d in q)]
            if counts:
                c=counts[w['branch_cursor']%len(counts)]; w['branch_cursor']+=1
                self.record(w,(token,c,'X'),'counter-availability',initial_data=())
                self.split_sector(token,source)
        self.event('pulse',(token,op,source))
    def step(self):
        self.wave+=1; start=len(self.records); existing=list(self.wabbits)
        # Finite wave, no fixed total number of waves. Every existing wabbit gets a visit.
        for wid in existing:
            self.explore(self.wabbits[wid]); self.pulse(); self.retry_waiting()
        # Revisit origin/data explorer immediately so new values are usable this wave.
        for _ in range(16):
            w=self.wabbits['0']; pair=self.candidate(w)
            if pair is not None: self.search_data(w,pair)
            self.continue_slots(w); self.pulse(); self.retry_waiting()
        # Newly published operands enter the SAME typed slot search immediately.
        # Finite feedback budget preserves the unserved queue for later waves.
        for _ in range(8):
            if not self.feedback: break
            token=self.feedback.pop(0)
            other=next((t for q,t in self.values.items() if q and t!=token),token)
            self.search_data(self.wabbits['0'],(token,other)); self.pulse()
        # Branch packets keep the actual parent birth snapshot and alternate path.
        # One admission per wave keeps population manageable; pending branches retained.
        if self.branches:
            parent,birth,expr=self.branches.pop(0)
            wid='B'+str(self.wave); w=self.spawn(wid,parent,birth)
            self.record(w,expr,'branch',commit=True)
        for w in self.wabbits.values(): w['local']=self.capacity
        self.runs.append((self.wave,start,len(self.records)))
    def verify(self):
        errors=[]
        for pid,_,wid,expr,start,data,result,lane in self.records:
            try:
                if self.execute(expr,start,data)!=result: errors.append(pid)
            except ValueError: errors.append(pid)
        return errors
    def signature(self):
        return digest(repr((self.wave,self.values,self.ops,self.records,self.wabbits,self.capacity,self.pulses,self.branches,self.pending,self.events,self.data_functions,self.sectors,self.spin_trace,self.usage,self.feedback,self.value_proofs,self.expression_proofs,self.links,self.rays,self.turn_witnesses,self.shapes,self.shape_paths,self.waiting,self.recovered)))
    def save(self):
        if not self.filename or self.readonly: return
        with open(self.filename,'a',encoding='utf-8') as f: f.write(str(self.wave)+' '+self.signature()+'\n'); f.flush()
    def run(self,n):
        if self.readonly: print('Journal damaged; debug recover NEWFILE preserves the original.'); return
        for _ in range(n):
            try: self.step(); self.save()
            except KeyboardInterrupt:
                if self.filename:
                    name=self.filename; self.__init__(name); self.load()
                    print('Interrupted; restored last verified saved wave',self.wave)
                else: raise
                break
    def load(self):
        if not self.filename: return
        header=FORMAT+' '+BUILD
        try:
            with open(self.filename,encoding='utf-8') as f: lines=f.read().splitlines()
        except FileNotFoundError:
            with open(self.filename,'x',encoding='utf-8') as f: f.write(header+'\n')
            self.verified_lines=[header]; return
        if not lines or lines[0]!=header:
            self.readonly=True; self.recovery_reason='Wrong journal format'; print(self.recovery_reason); return
        good=[header]; reason=None
        for line in lines[1:]:
            p=line.split()
            if len(p)!=2 or p[0]!=str(self.wave+1): reason='Incomplete or invalid journal line'; break
            self.step()
            if p[1]!=self.signature(): reason='Fingerprint mismatch'; break
            good.append(line)
        if reason:
            # Discard only unverified reconstructed state, never the original file.
            name=self.filename; self.__init__(name)
            for _ in good[1:]: self.step()
            self.readonly=True; self.recovery_reason=reason
            print(reason+'; restored verified wave',self.wave,'; original untouched.')
        self.verified_lines=good
    def recover(self, destination):
        if not self.readonly or not self.verified_lines:
            print('No verified damaged-journal prefix to recover.'); return False
        # Exclusive creation; original and existing destinations are never overwritten.
        with open(destination,'x',encoding='utf-8') as f:
            f.write('\n'.join(self.verified_lines)+'\n'); f.flush()
        self.filename=destination; self.readonly=False; self.recovery_reason=None
        print('Recovered verified wave',self.wave,'into',destination); return True
    def show_path(self,r):
        pid,wave,wid,expr,start,data,result,lane=r
        end,stack,trace,raw,obs=result
        print(pid,'wave',wave,'W'+wid,lane,'| slots',len(expr),'|',' '.join(expr))
        print('  SYMBOLIC DATA:',[(t,display(self.structures[t])) for t in expr if t in self.structures])
        print('  Display labels are structural counts, not earned decimal notation.')
        print('  Birth/start:',point(start),'->',point(end),'| raw:',raw)
        print('  Search path:', ' -> '.join(point(s) for s in trace))
        print('  Stack:',[display(q) for q in stack],'| observations:',obs)
        if pid in self.shape_paths: print('  Ordered shape:',self.shape_paths[pid])
        # Draw exact integer cardinal path when possible, otherwise symbolic trace.
        if all(all(d==UNIT for q in s[:2] for _,d in q) for s in trace):
            def integer(q): return len([1 for a,_ in q if a=='+'])-len([1 for a,_ in q if a=='-'])
            pts=[(integer(s[0]),integer(s[1])) for s in trace]; xs=[p[0] for p in pts]+[0]; ys=[p[1] for p in pts]+[0]
            if max(xs)-min(xs)<=20 and max(ys)-min(ys)<=12:
                for y in range(max(ys),min(ys)-1,-1): print('  ',''.join('*' if (x,y)==pts[-1] else 'o' if (x,y) in pts else '0' if (x,y)==(0,0) else '.' for x in range(min(xs),max(xs)+1)))
    def status(self): print(BUILD,'| wave',self.wave,'| wabbits',len(self.wabbits),'| paths',len(self.records),'| operands',len(self.values),'| slots',len(self.capacity),'| pending',len(self.pending),'| pulses',len(self.pulses),'| branches',len(self.branches),'| feedback',len(self.feedback))
    def lookup(self,name):
        ids=[name]
        if '.' in name and name.replace('.','',1).isdigit():
            left,right=name.split('.',1)
            if len(right)<=3 and len(left)<=3:
                d=UNIT
                for _ in right: d=repeat(d,'1111111111')
                q=whole('1'*int(left))+tuple(('+',d) for _ in range(int(right or '0')))
                ids=[]
                for wid,w in self.wabbits.items():
                    if w['number'] is None: continue
                    try:
                        if match(w['number'],q): ids.append(wid)
                    except ValueError: pass
                if not ids: print('No matching fractional wabbit',name)
        for wid in ids:
            w=self.wabbits.get(wid)
            if not w: print('No wabbit',name); continue
            print('W'+wid,'parent',w['parent'],'birth',point(w['birth']),'current',point(w['current']))
            print('Visits',w['visits'],'| earned slots',len(self.capacity),'| needed',w['needed'],'| used',w['used'],'| active data',[display(q) for q in w['active']],'| number',display(w['number']) if w['number'] is not None else 'none')
            for r in self.records:
                if r[2]==wid: self.show_path(r)
    def numeric(self, name):
        try:
            n=int(name)
        except ValueError: print('Use an integer result; fractional lookup: wabbit ID'); return
        target=whole('1'*abs(n))
        if n<0: target=tuple(('-',d) for _,d in target)
        for r in self.records:
            end,stack,trace,raw,obs=r[6]
            outputs=[]
            if obs:
                ob=obs[-1]
                if ob[0]=='join': outputs.append(ob[3])
                elif ob[0]=='split': outputs.append(ob[3][0])
                elif ob[0]=='count': outputs.append(ob[2])
            try:
                if (raw and match(end[1],ZERO) and match(end[0],target)) or any(match(q,target) for q in outputs): self.show_path(r)
            except ValueError: pass
    def cli(self):
        self.status(); print('help | debug help')
        while True:
            try: cmd=input('Genesis > ').strip().split()
            except (EOFError,KeyboardInterrupt): print(); break
            if not cmd: continue
            a=cmd[0].lower(); b=cmd[1:]
            try:
                if a in ('exit','quit'): break
                elif a=='help': print('run [N] | run START END | status | bootstrap | wabbit [ID] | NUMBER [END] | 0 all | path ID/WAVE | slots [ID] | operands | expressions N | operations | sectors | shapes | links [ID] | groups | splits | sweep | discovered | recent N | pending | debug help | clear | exit')
                elif a=='status': self.status()
                elif a=='run':
                    if len(b)==2:
                        if int(b[0])!=self.wave+1: print('Range must start at next wave',self.wave+1); continue
                        n=int(b[1])-int(b[0])+1
                    else: n=int(b[0]) if b else 1
                    if n<1: print('Positive run count required'); continue
                    self.run(n); self.status()
                elif a=='bootstrap':
                    for item in self.boot: print(*item)
                elif a in ('wabbit','rabbit'):
                    if b: self.lookup(b[0])
                    else: print(' '.join(self.wabbits))
                elif a=='0' and b==['all']:
                    for r in self.records: self.show_path(r)
                    print('Shapes:',self.shapes,'\nShared operations:',self.ops,'\nPending:',len(self.pending),'waiting:',len(self.waiting))
                elif a.lstrip('-').isdigit():
                    for n in range(int(a),int(b[0])+1 if b else int(a)+1): self.numeric(str(n))
                elif a=='path':
                    for r in self.records:
                        if b and (r[0].lower()==b[0].lower() or str(r[1])==b[0]): self.show_path(r)
                elif a=='slots':
                    print('Shared slots:',len(self.capacity),'| unresolved:','0'*len(self.capacity),'| all selectable:', ' '.join(self.pool))
                    if b and b[0] in self.wabbits: print('Active data:',[display(q) for q in self.wabbits[b[0]]['active']])
                elif a=='operands':
                    for q,t in self.values.items(): print(t,display(q),'raw',q)
                elif a=='operations':
                    for t,raw in self.ops.items(): print(t,raw,'proof',self.proofs.get(t,'primitive'),'uses',self.usage.get(t,0))
                    for t,raw in self.data_functions.items(): print(t,raw,'uses',self.usage.get(t,0))
                elif a=='shapes':
                    for k,(sid,pid) in self.shapes.items():
                        if not b or b[0] in (sid,pid): print(sid,'ordered path',k,'original',pid)
                elif a=='links':
                    for link in self.links:
                        if not b or b[0] in link: print(link)
                elif a=='sectors':
                    for e in self.sectors: print(e[0], 'turn address',display(e[1]),'span',display(e[2]),'proof',e[3])
                elif a=='groups':
                    for p,block,count,result in self.groups:
                        if not b or b[0] in (display(block),display(result),str(len(count))): print(p,display(block),'repeated',len(count),'times ->',display(result))
                elif a=='expressions':
                    for r in self.records:
                        if not b or any(t in self.structures and display(self.structures[t])==b[0] for t in r[3]) or any(display(q)==b[0] for q in r[6][1]): self.show_path(r)
                elif a=='splits':
                    for e in self.events:
                        if e[1]=='split-proof': print(e)
                elif a=='sweep':
                    for r in self.records:
                        if r[2]=='0' and r[7]=='counter-availability': print(r[0],point(r[4]),'->',point(r[6][0]))
                elif a in ('discovered','recent'):
                    for e in self.events:
                        if a=='discovered' or e[0]>self.wave-int(b[0] if b else 1): print(e)
                elif a=='pending': print('Rejected/deferred',len(self.pending),'capacity waiting',len(self.waiting),'recovered',len(self.recovered),'pulses',len(self.pulses),'branches',len(self.branches)); print(*self.pending[-20:],sep='\n')
                elif a=='debug':
                    if b==['verify']: print('Replay failures:',self.verify())
                    elif b==['state']: self.status(); print('Journal fingerprint:',self.signature(),'recovery:',self.recovery_reason)
                    elif len(b)==2 and b[0]=='recover': self.recover(b[1])
                    elif b==['clear']: self.last_errors=[]; print('Debug messages cleared; archive preserved.')
                    elif b==['limits']: print('Supplied structural rules; formal angular addresses only; capacity recovery only; no claim of full mathematical or language emergence.')
                    elif b==['help'] or not b: print('debug verify | debug state | debug recover NEWFILE | debug clear | debug limits | debug help')
                elif a=='clear': print('\033[2J\033[H',end='')
                else: print('Unknown command; help')
            except (ValueError,IndexError,OSError) as e: print('Command:',e)

if __name__=='__main__':
    engine=Genesis(ARCHIVE); engine.load(); engine.cli()
