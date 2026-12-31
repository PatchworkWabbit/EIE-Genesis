"""EIE Genesis Stage 33 installer. Run beside original EIE32.py, with wrapper stopped.
Creates a separate source and journal; never changes the Stage 32 originals.
The generated core retains the original code and adds bounded nexus scheduling.
"""
from pathlib import Path
import importlib.util

ADDITION = r'''
    # Stage 33: each witnessed formal state can host independent exploration.
    def nexus_init(self):
        self.nexus_states=[]; self.nexus_state_ids={}; self.nexus_programs=[]
        self.nexus_proof_head=0; self.nexus_term_head=0
        self.nexus_cursor=[]; self.nexus_ready=[]; self.nexus_head=0
        self.nexus_attempts=[]

    def nexus_tick(self,budget=24):
        # All previously earned nonempty movement programs are eligible. S first
        # is a scheduling policy, not a supplied result or geometric pattern.
        if not self.nexus_programs:
            for act in ('S','I'):
                self.nexus_programs.append(self.ids[('program',((act,ONE),))])
        old_count=len(self.nexus_programs)
        for k in range(self.nexus_term_head,min(len(self.terms),self.nexus_term_head+2048)):
            self.nexus_term_head=k+1
            t=self.terms[k]
            if t[0]=='program' and t[1] and k not in self.nexus_programs:
                self.nexus_programs.append(k)
        if len(self.nexus_programs)>old_count:
            for j,cursor in enumerate(self.nexus_cursor):
                if cursor==old_count: self.nexus_ready.append(j)
        # Include intermediate states, not merely endpoint coordinates. Exact
        # headings remain separate; no Euclidean projection is used as identity.
        limit=min(len(self.proofs),self.nexus_proof_head+2048)
        for p in range(self.nexus_proof_head,limit):
            self.nexus_proof_head=p+1
            row=self.proofs[p]
            if row[2][0]!='P': continue
            for point,st in enumerate(row[6]):
                if st in self.nexus_state_ids: continue
                j=len(self.nexus_states); self.nexus_state_ids[st]=j
                self.nexus_states.append((st,p,point)); self.nexus_cursor.append(0)
                self.nexus_ready.append(j)
        # FIFO rotating frontier. Each pair is tried once by this scheduler;
        # failures are retained by the original engine recovery mechanisms.
        for _ in range(budget):
            if self.nexus_head>=len(self.nexus_ready): break
            j=self.nexus_ready[self.nexus_head]; self.nexus_head+=1
            c=self.nexus_cursor[j]; k=self.nexus_programs[c]
            self.nexus_cursor[j]+=1
            st,p,point=self.nexus_states[j]; parent=self.proofs[p][1]
            wid='nx.'+str(j)+'.'+str(c)
            self.add_wabbit(wid,parent,st,None)
            self.events.append(('nexus birth',self.wave,wid,p,point,k))
            task=('P',(k,)); self.offer(*task)
            n=self.work(wid,task,('nexus',p,point,k),allow_branch=False)
            self.nexus_attempts.append((j,c,wid,n))
            if self.nexus_cursor[j]<len(self.nexus_programs): self.nexus_ready.append(j)
        if self.nexus_head>4096:
            self.nexus_ready=self.nexus_ready[self.nexus_head:]; self.nexus_head=0

    def state_hash(self):
        old=self._stage32_state_hash()
        if self.wave<=STAGE33_BASE_WAVE: return old
        return fingerprint(repr((old,self.nexus_states,self.nexus_programs,
            self.nexus_proof_head,self.nexus_term_head,self.nexus_cursor,
            self.nexus_ready,self.nexus_head,self.nexus_attempts)))

    def verify(self):
        result=self._stage32_verify()
        if not result[0]: return result
        if len(self.nexus_states)!=len(self.nexus_state_ids): return False,'nexus identities'
        for j,(st,p,point) in enumerate(self.nexus_states):
            if self.proofs[p][2][0]!='P' or self.proofs[p][6][point]!=st or self.nexus_state_ids.get(st)!=j:
                return False,('nexus source',j)
        seen=set()
        for j,c,wid,n in self.nexus_attempts:
            if (j,c) in seen: return False,('nexus duplicate',j,c)
            seen.add((j,c)); st,p,point=self.nexus_states[j]; k=self.nexus_programs[c]
            if self.wabbits[wid]['birth']!=st or self.wabbits[wid]['parent']!=self.proofs[p][1]:
                return False,('nexus ancestry',wid)
            if n is not None:
                r=self.proofs[n]
                if r[1]!=wid or r[3]!=st or r[2]!=('P',(k,)): return False,('nexus execution',n)
        if sum(self.nexus_cursor)!=len(seen): return False,'nexus cursor count'
        ready=self.nexus_ready[self.nexus_head:]
        if len(ready)!=len(set(ready)) or set(ready)!={j for j,c in enumerate(self.nexus_cursor) if c<len(self.nexus_programs)}:
            return False,'nexus frontier'
        return result

    def nexus_report(self):
        straight=turn=mixed=0; largest={}; origins=set()
        for p in self.proofs:
            if p[2][0]!='P': continue
            acts={a for a,v in p[5][1]}
            if acts=={'S'}: straight+=1
            elif acts=={'I'}: turn+=1
            elif acts=={'S','I'}: mixed+=1
            for rays,h in p[6]:
                if len(rays)!=1: continue
                ray,v=rays[0]; key=label(ray)
                # Compare exact rational quantities by integer cross products
                # for reporting only, never publish a mathematical result.
                old=largest.get(key)
                if old is None or len(v[1])*len(old[2])>len(old[1])*len(v[2]): largest[key]=v
        print('Movement proof counts: S only',straight,'I only',turn,'mixed',mixed)
        print('Witnessed single-ray maximums (formal):',[(k,label(v)) for k,v in sorted(largest.items())])
        print('Nexus states',len(self.nexus_states),'recipes',len(self.nexus_programs),'tried',len(self.nexus_attempts),'successful',sum(n is not None for j,c,w,n in self.nexus_attempts))
        print('Untried indexed pairs',len(self.nexus_states)*len(self.nexus_programs)-len(self.nexus_attempts),'unscanned proofs',len(self.proofs)-self.nexus_proof_head,'unscanned terms',len(self.terms)-self.nexus_term_head)

    # Read-only archive presentation. All rows reference existing archive IDs.
    def archive_page(self,rows=None,delta=0):
        if rows is not None: self._archive_rows=list(rows); self._archive_page=0
        elif not hasattr(self,'_archive_rows'): print('No current search.'); return
        else: self._archive_page=max(0,min(self._archive_page+delta,max(0,(len(self._archive_rows)-1)//20)))
        rows=self._archive_rows; i=self._archive_page*20
        for row in rows[i:i+20]: print(row)
        print('Showing',min(i+1,len(rows)),'-',min(i+20,len(rows)),'of',len(rows),'| next / previous')

    def archive_command(self,raw):
        a=raw.split(); cmd=a[0].lower() if a else ''; arg=raw.partition(' ')[2].strip()
        if cmd in ('next','previous'):
            self.archive_page(delta=1 if cmd=='next' else -1); return True
        if cmd=='coverage': self.nexus_report(); return True
        if cmd=='index' and arg=='all':
            self.archive_page(['index','complex-index','symbolic-index','roles-index','calculus-index','recipe-index','wabbit-index','nexus-index']); return True
        if cmd in ('index','complex-index','symbolic-index','recipe-index','wabbit-index','nexus-index','roles-index','calculus-index'):
            if cmd=='wabbit-index': rows=(wid+' | '+pos(w['state']) for wid,w in self.wabbits.items())
            elif cmd=='nexus-index': rows=('N'+str(j)+' '+coordinate_alias(st)+' | heading '+label(st[1])+' | P'+str(p)+':'+str(point)+' | trials '+str(self.nexus_cursor[j]) for j,(st,p,point) in enumerate(self.nexus_states))
            elif cmd=='roles-index':
                rows=['No dedicated role-class archive in Stage 32/33. Witnessed operation signatures: '+repr(self.operations)]
            elif cmd=='calculus-index':
                rows=['Witnessed finite relationships/rates, not a general calculus archive. Use relationships or rates.']+['interval '+str(i)+' | input '+label(self.terms[r[1]])+' -> '+label(self.terms[r[2]])+' | rate '+str(self.rates.get(i,'unresolved')) for i,r in enumerate(self.intervals)]
            else:
                wanted={'index':{'q'},'complex-index':{'coordinate'},'symbolic-index':{'slots','group','pack','call','op','blank','ref','peer','slice','learned','route','coordinate-proof','literal'},'recipe-index':{'program'}}[cmd]
                rows=('T'+str(k)+' '+label(t)+' | '+t[0] for k,t in enumerate(self.terms) if t[0] in wanted)
            self.archive_page(rows); return True
        # Preserve the legacy commands but paginate ordinary numeric lookups.
        if cmd not in ('recipe','coordinate','value','term'):
            candidate=cmd.lstrip('+-').replace('/','',1).replace('.','',1)
            if candidate.isdigit() and (len(a)==1 or a[1:]==['all']):
                arg=a[0]; cmd='value'
            else: return False
        if not arg: print('Enter a recipe, coordinate, value or T<number>.'); return True
        if arg.endswith(' all'): arg=arg[:-4].strip()
        def norm(s): return ''.join(s.split()).upper()
        if cmd=='term':
            k=int(arg.lstrip('Tt')); hits={k}; print('T'+str(k),label(self.terms[k]),self.terms[k][0])
        elif cmd=='recipe':
            hits={k for k,t in enumerate(self.terms) if t[0]=='program' and norm(label(t))==norm(arg)}
            # Match expanded unit spelling to witnessed compressed programs,
            # without executing or inventing a route.
            if arg and set(norm(arg))<=set('IS'):
                for k,t in enumerate(self.terms):
                    if t[0]=='program' and all(v[2]=='1' and not v[3] for a,v in t[1]):
                        if ''.join(a*len(v[1]) for a,v in t[1])==norm(arg): hits.add(k)
        elif cmd=='value': hits={k for k,t in enumerate(self.terms) if t[0]=='q' and (label(t)==arg or decimal_alias(t)==arg)}
        else: hits={k for k,t in enumerate(self.terms) if t[0]=='coordinate' and coordinate_alias(t[1])==arg}
        rows=[]; matched=set()
        for i,p in enumerate(self.proofs):
            if any(k in hits for k in p[2][1]) or self.ids.get(p[5]) in hits or (cmd=='coordinate' and any(coordinate_alias(st)==arg for st in p[6])):
                matched.add(i); rows.append('P'+str(i)+' W'+p[1]+' '+p[2][0]+' '+' '.join(label(self.terms[k]) for k in p[2][1])+' -> '+label(p[5])+' | '+pos(p[3])+' -> '+pos(p[4]))
        if cmd=='recipe':
            for i,(executed,actual,used) in self.executions.items():
                if norm(label(executed))==norm(arg) and i not in matched:
                    matched.add(i); rows.append('P'+str(i)+' executed '+label(executed)+' | '+pos(self.proofs[i][3])+' -> '+pos(self.proofs[i][4]))
        for n,lo,hi,raw_piece,compact in self.markings:
            if n in matched or (cmd=='recipe' and norm(arg) in (norm(label(raw_piece)),norm(label(compact)))):
                rows.append('MARK P'+str(n)+' '+str(lo)+':'+str(hi)+' '+label(raw_piece)+' -> '+label(compact)+' | '+pos(self.proofs[n][6][hi]))
        for n,p,route in self.reuses:
            if n in matched or p in matched or route in matched: rows.append('REUSE P'+str(n)+' -> original P'+str(p)+' route P'+str(route))
        for p,owner,old,expr,result,first in self.symbolic_visits:
            if p in matched or first in matched or any(k in hits for k in (old,expr,result)):
                rows.append('SYMBOLIC P'+str(p)+' W'+owner+' '+label(self.terms[old])+' -> '+label(self.terms[result])+' | first P'+str(first))
        print('Matched terms:',len(hits),'| proof matches:',len(matched),'| use path P# for full proof')
        self.archive_page(rows); return True
'''

def replace_once(source,old,new):
    if source.count(old)!=1: raise ValueError('Expected exactly one Stage 32 anchor: '+old[:100])
    return source.replace(old,new,1)

def module(path,name):
    spec=importlib.util.spec_from_file_location(name,path)
    m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m

def main():
    src=Path('EIE32.py'); oldj=Path('eie_genesis_core_v0_32_0.journal')
    dst=Path('EIE33.py'); newj=Path('eie_genesis_core_v0_33_0.journal')
    if dst.exists() or newj.exists(): raise SystemExit('Stage 33 output already exists; refusing overwrite.')
    if not src.is_file(): raise SystemExit('Run from the folder containing EIE32.py.')
    if not oldj.is_file(): raise SystemExit('Stage 32 journal missing; refusing to start over.')
    original=src.read_text(encoding='utf8'); data=oldj.read_text(encoding='utf8')
    lines=data.splitlines()
    if not lines: raise SystemExit('Stage 32 journal is empty.')
    fields=lines[-1].split('|'); base_wave=int(fields[1])
    if any(x.split('|')[0]!='GENESIS-CORE-32' for x in lines): raise SystemExit('Wrong journal format.')
    s=original
    s=replace_once(s,"# EIE Genesis CORE v0.32.0 | Stage 32 | witnessed counter chains and visual exploration", "# EIE Genesis CORE v0.33.0 | Stage 33 | witnessed coordinate nexus frontier and archive navigation\n# Revision 33: preserve Stage 32 replay prefix, add bounded independent nexus branches and read-only indexes.")
    s=replace_once(s,"BUILD = 'EIE Genesis CORE v0.32.0 / Stage 32'", "BUILD = 'EIE Genesis CORE v0.33.0 / Stage 33'")
    s=replace_once(s,"ARCHIVE = 'eie_genesis_core_v0_32_0.journal'", "ARCHIVE = 'eie_genesis_core_v0_33_0.journal'\nSTAGE33_BASE_WAVE = "+str(base_wave))
    s=replace_once(s,"FORMAT = 'GENESIS-CORE-32'", "FORMAT = 'GENESIS-CORE-33'\nSTAGE32_FORMAT = 'GENESIS-CORE-32'")
    s=replace_once(s,"        self.add_wabbit('0',None,origin(),None)","        self.nexus_init()\n        self.add_wabbit('0',None,origin(),None)")
    s=replace_once(s,"    def state_hash(self):","    def _stage32_state_hash(self):")
    s=replace_once(s,"    def verify(self):","    def _stage32_verify(self):")
    s=replace_once(s,"            self.history.append((self.wave,len(self.terms),len(self.proofs),len(self.wabbits),len(self.capacity)))", "            if self.wave>STAGE33_BASE_WAVE: self.nexus_tick()\n            self.history.append((self.wave,len(self.terms),len(self.proofs),len(self.wabbits),len(self.capacity)))")
    s=replace_once(s,"\nHELP='''", "\n"+ADDITION+"\nHELP='''index | index all | complex-index | symbolic-index | roles-index | calculus-index | recipe-index | wabbit-index | nexus-index | recipe TEXT | coordinate VALUE | value NUMBER | term T# | coverage | next | previous | ")
    s=replace_once(s,"            elif cmd=='help': print(HELP)","            elif e.archive_command(raw): pass\n            elif cmd=='help': print(HELP)")
    compile(s,str(dst),'exec')
    # Validate original replay before writing any new archive. No new exploration.
    print('Checking Stage 32 saved replay; original source and journal are read-only.')
    m=module(src,'eie_stage32_migration'); e=m.Genesis.load(str(oldj)); result=e.verify()
    if not result[0] or e.wave!=base_wave: raise SystemExit('Stage 32 verification failed: '+repr(result))
    print('Original verified:',e.summary())
    migrated=''.join('GENESIS-CORE-33|'+line.split('|',1)[1]+'\n' for line in lines)
    # Save only new paths; if anything fails, originals remain unchanged.
    with dst.open('x',encoding='utf8') as f: f.write(s)
    with newj.open('x',encoding='utf8') as f: f.write(migrated)
    print('Created',dst,'and',newj)
    print('Next: python EIE33.py ; status ; debug verify ; coverage ; run 1 ; debug verify')
    print('No visual wrapper changes. Use EIE32_view.py only with the old archive.')

if __name__=='__main__': main()
