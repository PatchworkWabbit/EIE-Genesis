"""Controlled overlapping radars and frame recall; no API."""
import tempfile, pathlib
import EIE41_Connected_Core as c

def main():
    e=c.GameGenesis(); e.request('@r38 budget ordinary 16'); e.request('@r40 auto off'); e.request('@r40 budget 8'); e.run(1); e.request('@game start')
    k=e.ids[c.q('11')]; a=e.ids[c.q('111')]
    print('START',e.wave,'diameter',k,'arity',a, 'player states',[e.wabbits[w]['state'] for w in c.GAME_IDS.values()]);
    e.request(f'@r40 scan human human T{k} 0'); e.request(f'@r40 scan human llm T{k} 0'); e.request(f'@r40 frameplan 0 0 T{a} F:0:2 S:T{k}')
    for _ in range(4):
        e.run(1); print('WAVE',e.wave,len(e.proofs),e.verify(),'scans',[(j['owner'],j['phase'],len(j['rays'])) for j in e.r40_scans],'intersections',len(e.r41_intersections),'connected',sum(j['state']=='connected' for j in e.r41_intersections),'frames',e.r41_frame_terms,e.r41_frame_reuses,flush=True); assert e.verify()[0]
        if e.wave==3:
            t=next(iter(e.r41_frame_terms)); e.request(f'@r40 frameuse human llm T{t}');
    assert any(j['state']=='connected' for j in e.r41_intersections)
    assert any(e.r40_frames[i]['state']=='complete' for _,_,_,i,_ in e.r41_frame_reuses)
    with tempfile.TemporaryDirectory() as d:
        p=str(pathlib.Path(d)/'test.journal'); e.save(p); r=c.GameGenesis.load(p); assert r.state_hash()==e.state_hash(); assert r.verify()[0]; print('REPLAY',r.state_hash(),r.verify(),flush=True)
    print('INTERSECTIONS',[(j['scans'],j['refs'],j['state'],j['merge']) for j in e.r41_intersections]); print('FRAME',[(k,i,c.label(e.terms[k])) for k,i in e.r41_frame_terms.items()],e.r41_frame_reuses)
if __name__=='__main__': main()
