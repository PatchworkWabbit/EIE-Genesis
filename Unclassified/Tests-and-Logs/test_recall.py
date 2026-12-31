"""Native ordinary run and controlled reference/recipe/rotation test, exact reload."""
import pathlib,tempfile,time,sys
import EIE43_Recall_Core as c

def ordinary():
    e=c.GameGenesis(); e.request('@game start')
    for _ in range(3):
        t=time.monotonic(); e.run(); s=e.recall_status(); print('WAVE',e.wave,'proofs',len(e.proofs),'terms',len(e.terms),'wabbits',len(e.wabbits),'pending',len(e.queue)-e.qhead,'hits',s['exact_scheduled_hits'],'consumed',s['consumed'],'savings',s['movement_action_savings'],'rotations',len(e.r43_rotations),'secs',round(time.monotonic()-t,2),flush=True); assert e.verify()[0]
    assert e.r43_uses and e.r43_exact and e.r43_rotations
    assert e.recall_status()['movement_action_savings']>0
    assert e.r41_upgrades and e.u42_coverage
    print('USES',e.r43_uses,'ROTATIONS',e.r43_rotations,flush=True)
    with tempfile.TemporaryDirectory() as d:
        p=str(pathlib.Path(d)/'ordinary.journal'); e.save(p); h=e.state_hash(); r=c.GameGenesis.load(p); assert h==r.state_hash() and r.verify()[0]; print('REPLAY',h,r.verify(),'Z0',len(r.z0_proofs),flush=True)

def controlled():
    e=c.GameGenesis(); e.request('@game start'); e.request('@r38 budget ordinary 8'); e.request('@r40 auto off'); e.request('@r40 balance off'); e.request('@r42 auto off'); e.request('@r42 budget 32'); e.request('@r43 auto off')
    a=e.request('@r42 build human T16 X:$ M:$')['job']; b=e.request('@r42 build llm T16 X:$ M:$ X:$ M:$')['job']
    d=e.request('@r42 build llm T16 M:$:T15')['job']; e.request('@r43 rotate '+str(d)); e.request('@r43 use human T16')
    with tempfile.TemporaryDirectory() as td:
        p=str(pathlib.Path(td)/'controlled.journal')
        for _ in range(2): e.run(); assert e.verify()[0]
        e.save(p); h=e.state_hash(); e=c.GameGenesis.load(p); assert h==e.state_hash(); print('MID REPLAY',h,e.verify(),flush=True)
        e.request('@r43 rotate '+str(a)); e.request('@r43 auto on')
        for _ in range(4): e.run(); assert e.verify()[0]; print('WAVE',e.wave,'verify',e.verify(),'uses',e.r43_uses,'rotation',e.r43_rotations,'replays',e.r43_replays,flush=True)
        assert e.u42_jobs[a]['state']==e.u42_jobs[b]['state']=='complete'
        assert e.u42_jobs[a]['outputs'][-1]==e.u42_jobs[b]['outputs'][-1]
        assert e.r43_recipe_cost(a)<e.r43_recipe_cost(b)
        assert any(best==a and b in ranks for _,_,ranks,best,_ in e.r43_replays)
        assert e.u42_jobs[e.r43_replays[0][-1]]['state']=='complete' and e.u42_jobs[e.r43_replays[0][-1]]['outputs'][-1]==16
        assert e.r43_requests[0]['state']=='complete'; assert e.r43_rotations[0]['state']=='different'
        print('CHEAPEST',a,e.r43_recipe_cost(a),b,e.r43_recipe_cost(b),'RANKED',e.r43_inspect(16),'VERIFY',e.verify(),flush=True)
        e.save(p)
        if '--full-replay' in sys.argv:
            h=e.state_hash(); r=c.GameGenesis.load(p); assert h==r.state_hash() and r.verify()[0]; print('FINAL REPLAY',h,r.verify(),flush=True)
if __name__=='__main__':
    if 'ordinary' in sys.argv: ordinary()
    else: controlled()
