"""Reference recall through the separately witnessed structural/frame lanes."""
import EIE43_Recall_Core as c
import tempfile,pathlib

def main():
    e=c.GameGenesis(); e.request('@game start'); e.request('@r38 budget ordinary 4'); e.request('@r40 auto off'); e.request('@r40 balance off'); e.request('@r42 auto off'); e.request('@r42 budget 32'); e.request('@r43 auto off')
    j=e.request('@r42 build human T16 W:$')['job']; e.run(); assert e.verify()[0]
    k=e.u42_jobs[j]['outputs'][-1]; r=e.request(f'@r43 use llm T{k}')['request']
    arity=e.ids[c.q('111')]; one=e.ids[c.ONE]; e.request(f'@r40 frameplan 0 0 T{arity} F:0:2 S:T{one}')
    e.run(); e.run(); assert e.verify()[0] and e.r43_requests[r]['state']=='complete'
    frame=next(iter(e.r41_frame_terms)); f=e.request(f'@r43 use human T{frame}')['request']
    with tempfile.TemporaryDirectory() as d:
        p=str(pathlib.Path(d)/'frame.journal'); e.save(p); h=e.state_hash(); e=c.GameGenesis.load(p); assert h==e.state_hash(); print('MID REPLAY',h,e.verify(),flush=True)
        for _ in range(3): e.run(); assert e.verify()[0]; print('WAVE',e.wave,e.r43_requests,flush=True)
        assert e.r43_requests[f]['state']=='complete'; print('FRAME AND STRUCTURAL RECALL',e.verify(),flush=True)
if __name__=='__main__': main()
