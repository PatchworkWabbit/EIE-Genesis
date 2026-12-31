#!/usr/bin/env python3
"""Standalone abstract research laboratory. No physical, chemical or medical advice.
A tiny supplied graph rewrite environment; discovered procedures are bounded model results.
"""
import argparse, hashlib, json, pathlib, os, tempfile
from itertools import combinations
SCHEMA='scientia.abstract-lab/1'
def canonical(x):return json.dumps(x,sort_keys=True,separators=(',',':'),ensure_ascii=True)
def digest(x):return hashlib.sha256(canonical(x).encode()).hexdigest()
# Finite environment: labelled abstract nodes and unordered edges. No real material rules.
INITIAL={'nodes':[0,1,2],'edges':[]}
ACTIONS=[['connect',a,b] for a,b in combinations(range(3),2)]+[['disconnect',a,b] for a,b in combinations(range(3),2)]
def execute(start,program):
    if start!=INITIAL or not isinstance(program,list) or len(program)>8:raise ValueError('Only declared three-node environment; at most 8 operations')
    edges=set();trace=[[]]
    for op in program:
        if op not in ACTIONS:raise ValueError('Unknown abstract primitive')
        kind,a,b=op;pair=(a,b)
        if kind=='connect':edges.add(pair)
        else:edges.discard(pair)
        trace.append([list(e) for e in sorted(edges)])
    return {'nodes':start['nodes'][:],'edges':trace[-1]},trace

def trial(actor,baseline,candidate,consult=(),source=None):
    if not isinstance(actor,str) or not actor or len(actor)>130:raise ValueError('Actor required')
    a,at=execute(INITIAL,baseline);b,bt=execute(INITIAL,candidate)
    row={'schema':SCHEMA,'actor':actor,'environment':INITIAL,'source':source,'procedure':['observe','hunch','consult','isolate','construct','experiment','measure','compare','verify','record'],'hunch':'delete or append one abstract action; compare complete graph state','consult':list(consult),'baseline':baseline,'candidate':candidate,'baseline_trace':at,'candidate_trace':bt,'baseline_end':a,'candidate_end':b,'outcome':'supported' if a==b else 'rejected','shorter':len(candidate)<len(baseline),'boundary':'supplied abstract graph rules, not real chemistry or medicine or native proof'}
    return {'id':digest(row),**row}

class Laboratory:
    def __init__(self,path):
        self.path=pathlib.Path(path);self.data=json.loads(self.path.read_text()) if self.path.exists() else {'schema':SCHEMA,'trials':[],'adoptions':[]};self.verify()
    def save(self):
        self.path.parent.mkdir(parents=True,exist_ok=True)
        fd,p=tempfile.mkstemp(dir=self.path.parent,prefix='.scientia-');
        try:
            with os.fdopen(fd,'w',encoding='utf8') as f:json.dump(self.data,f,indent=2,sort_keys=True);f.flush();os.fsync(f.fileno())
            os.replace(p,self.path)
        finally:
            if os.path.exists(p):os.unlink(p)
    def verify(self):
        if self.data.get('schema')!=SCHEMA:raise ValueError('Incompatible laboratory')
        seen={}
        for r in self.data['trials']:
            if r['id'] in seen or any(x not in seen for x in r['consult']) or trial(r['actor'],r['baseline'],r['candidate'],r['consult'],r['source'])!=r:raise ValueError('Research replay differs')
            seen[r['id']]=r
        for a in self.data['adoptions']:
            r=seen[a['trial']];expected=self.adoption(r,a['actor'])
            if a!=expected:raise ValueError('Adoption replay differs')
        return {'verified':True,'trials':len(seen),'supported':sum(r['outcome']=='supported' for r in seen.values()),'rejected':sum(r['outcome']=='rejected' for r in seen.values()),'compressed':sum(r['outcome']=='supported' and r['shorter'] for r in seen.values()),'adoptions':len(self.data['adoptions'])}
    def explore(self,actors,budget=12,source=None):
        if not actors or not 1<=budget<=64:raise ValueError('Actors and budget 1–64 required')
        added=[];seen={r['id'] for r in self.data['trials']};prior=self.data['trials']
        # Enumerate baseline sequences and deletions; consult previously verified reductions.
        for i in range(len(prior),len(prior)+budget):
            a=ACTIONS[(i//6)%6];b=ACTIONS[i%6];c=ACTIONS[(i//36)%6];base=[a,b,c];candidate=base[:i%3]+base[i%3+1:]
            consult=[r['id'] for r in prior if r['outcome']=='supported' and r['shorter']][-1:]
            r=trial(actors[i%len(actors)],base,candidate,consult,source)
            if r['id'] not in seen:prior.append(r);added.append(r);seen.add(r['id'])
        self.verify();self.save();return added
    def adoption(self,r,actor):
        if actor==r['actor'] or r['outcome']!='supported' or not r['shorter']:raise ValueError('Distinct actor and witnessed reduction required')
        end,trace=execute(INITIAL,r['candidate']);assert end==r['baseline_end'];body={'actor':actor,'trial':r['id'],'procedure':r['candidate'],'observed':end,'trace':trace,'boundary':'actual repeated execution in same supplied abstract environment; not independent real-world validation'};return {'id':digest(body),**body}
    def adopt(self,actor,ref):
        r=next(x for x in self.data['trials'] if x['id']==ref);a=self.adoption(r,actor)
        if a not in self.data['adoptions']:self.data['adoptions'].append(a)
        self.verify();self.save();return a
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('command',choices=['explore','verify','list']);p.add_argument('--archive',default='scientia41.json');p.add_argument('--budget',type=int,default=12);a=p.parse_args();lab=Laboratory(a.archive)
    if a.command=='explore':lab.explore(['researcher-A','researcher-B'],a.budget)
    print(json.dumps(lab.data if a.command=='list' else lab.verify(),indent=2))
