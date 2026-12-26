"""Two radars centred at distinct witnessed locations, no API."""
import EIE41_Connected_Core as c

def main():
    e=c.GameGenesis(); e.request('@r38 budget ordinary 16'); e.request('@r40 auto off'); e.request('@r40 budget 8'); e.run(1); e.request('@game start')
    k=e.ids[c.q('11')]; step=e.ids[('program',(('S',c.ONE),))]
    e.request(f'@r40 scan human human T{k} 0'); e.request(f'@r38 move llm T{step}'); e.run(1)
    print('Companion moved:',c.pos(e.wabbits[c.GAME_IDS['llm']]['state']), e.r38_moves[-1]['proofs']); assert e.r38_moves[-1]['state']=='complete'
    e.request(f'@r40 scan human llm T{k} 0'); assert e.r40_scans[0]['anchor']!=e.r40_scans[1]['anchor']
    for _ in range(3): e.run(); print('WAVE',e.wave,len(e.proofs), e.verify(),len(e.r41_intersections),flush=True); assert e.verify()[0]
    matches=[j for j in e.r41_intersections if j['state']=='connected' and e.proofs[j['refs'][0][0]][3]!=e.proofs[j['refs'][1][0]][3]]
    assert matches
    for j in matches:
        p=e.proofs[j['merge']]; a=e.proofs[j['refs'][0][0]][3]; b=e.proofs[j['refs'][1][0]][3]
        print('SPLICE',j['refs'],'P'+str(j['merge']),c.pos(a),'->',c.pos(b),'at',c.pos((j['coordinate'],c.ZERO)),c.label(p[5]))
    j=matches[0]; proof=e.proofs[j['merge']]; a=e.proofs[j['refs'][0][0]][3]; b=e.proofs[j['refs'][1][0]][3]
    w=next(w for w in e.r41_helpers() if e.wabbits[w]['state']==a)
    tid=e.ids[proof[5]]; result=e.request(f'@r38 move {w} T{tid}'); job=result['movement']; e.run(1)
    m=e.r38_moves[job]; print('NATIVE TRAVERSAL',w,'T'+str(tid),m['state'],m['proofs'],c.pos(m['end']),e.verify()); assert m['state']=='complete' and m['end']==b and e.verify()[0]
if __name__=='__main__': main()
