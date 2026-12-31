"""Controlled native and structural trials, with exact journal recovery."""
import tempfile, pathlib
import EIE42_Universal_Core as c

def main():
    e=c.GameGenesis(); assert e.verify()==(True,0)
    e.request('@r38 budget ordinary 16'); e.request('@r40 auto off'); e.request('@r40 balance off'); e.request('@r42 auto off'); e.request('@r42 budget 32'); e.request('@game start')
    # Compose native split/remerge and active rotation, then physically execute.
    j=e.request('@r42 build human T16 X:$ M:$ W:$ P:$')['job']
    # Reusable nested recipe, retained as an operand.
    inner=e.request('@r42 recipe X:$ M:$')['recipe']
    outer=e.request(f'@r42 recipe CALL:$:T{inner} W:$')['recipe']
    j2=e.request(f'@r42 run llm T16 T{outer}')['job']
    # Structural recipe compression and restoration.
    repeated=e.request('@r42 recipe W:$ W:$')['recipe']
    j3=e.request(f'@r42 build 0 T{repeated} K:$ E:$')['job']
    # Explicitly unresolved operation, helper must retry without inventing output.
    bad=e.request('@r42 build 0 T16 GET:$:T16')['job']
    # Select a split component, rotate it, replace it and merge the program.
    # Recipe for selected-component rotation: T14 is not assumed; use earned ZERO.
    zero=e.ids[c.ZERO]; e.request(f'@r42 build llm T16 M:$:T15 X:$ GET:$:T{zero} W:$ SET:J1:T{zero}:$ M:$ P:$')
    with tempfile.TemporaryDirectory() as d:
        path=str(pathlib.Path(d)/'test.journal')
        e.run(); print('WAVE1',e.verify(),e.u42_jobs[j]['outputs'],flush=True); assert e.verify()[0]
        e.save(path); h=e.state_hash(); e=c.GameGenesis.load(path); assert e.state_hash()==h; print('MID-REPLAY',h,flush=True)
        arity=e.ids[c.q('111')]; one=e.ids[c.ONE]
        e.request(f'@r40 frameplan 0 0 T{arity} F:0:2 S:T{one}')
        for _ in range(2): e.run(); print('WAVE',e.wave,e.verify(),flush=True); assert e.verify()[0]
        frame=next(iter(e.r41_frame_terms)); f=e.request('@r42 recipe F:$')['recipe']; w=e.request('@r42 recipe W:$')['recipe']
        co=e.request(f'@r42 compare human T{frame} T{f} T{w}')['comparison']
        fr=e.request(f'@r42 build llm T{frame} X:$ M:$ P:$')['job']
        inp=e.u42_jobs[4]['outputs'][0]
        a=e.request('@r42 recipe X:$ W:$')['recipe']; b=e.request('@r42 recipe W:$ X:$')['recipe']
        order=e.request(f'@r42 compare human T{inp} T{a} T{b}')['comparison']
        nested=e.request(f'@r42 recipe CALL:$:T{inner}')['recipe']
        equal=e.request(f'@r42 compare human T16 T{inner} T{nested}')['comparison']
        for _ in range(4): e.run(); print('WAVE',e.wave,e.verify(),flush=True); assert e.verify()[0]
        assert e.u42_jobs[j]['state']=='complete'; assert e.u42_jobs[j2]['state']=='complete'; assert e.u42_jobs[j3]['state']=='complete'
        assert c.u42_unwrap(e.terms[e.u42_jobs[j3]['outputs'][-1]])==e.terms[repeated]
        assert e.u42_compare[order]['state']=='different'; assert e.u42_compare[equal]['state']=='equal'
        print('ORDER COMPARISON',e.u42_compare[order],'EQUIVALENCE',e.u42_compare[equal],flush=True)
        assert e.u42_compare[co]['state']=='different'; assert e.u42_jobs[fr]['state']=='complete'
        assert any(r[1]==bad and r[3]=='recruited' for r in e.u42_help)
        assert any(e.u42_trials[n][8] is not None and e.u42_trials[n][4]=='P' for n in e.u42_jobs[j]['trials'])
        print('JOBS',[(i,x['owner'],x['state'],x['outputs'],x['reason']) for i,x in enumerate(e.u42_jobs)],flush=True)
        print('FRAME COMPARISON',e.u42_compare[co], [e.terms[t] for t in e.u42_compare[co]['outputs']],flush=True)
        print('SELECTED COMPONENT', e.u42_jobs[4],flush=True)
        print('HELP',e.u42_help[-8:],flush=True)
        assert e.u42_jobs[4]['state']=='complete'
        e.save(path); print('FINAL VERIFIED HASH',e.state_hash(),flush=True)
        if '--full-replay' in __import__('sys').argv:
            r=c.GameGenesis.load(path); assert r.state_hash()==e.state_hash(); assert r.verify()[0]; print('FINAL REPLAY',r.state_hash(),r.verify(),flush=True)
if __name__=='__main__': main()
