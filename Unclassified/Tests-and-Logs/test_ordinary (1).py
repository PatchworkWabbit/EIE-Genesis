"""Uncontrolled default-budget exploration and pattern coverage."""
import sys, tempfile, pathlib, time
import EIE42_Universal_Core as c

def main():
    e=c.GameGenesis(); e.request('@game start')
    for _ in range(int(sys.argv[1]) if len(sys.argv)>1 else 4):
        t=time.monotonic(); e.run(); s=e.compose_status(); print('WAVE',e.wave,'proofs',len(e.proofs),'terms',len(e.terms),'wabbits',len(e.wabbits),'pending',len(e.queue)-e.qhead,'jobs',s['jobs'],'complete',s['complete'],'blocked',s['blocked'],'family members',s['family_members'],'covered',s['exact_covered'],'family recall',s['family_exact_recalls'],'family new',s['family_new_witnesses'],'secs',round(time.monotonic()-t,2),flush=True); assert e.verify()[0]
    assert e.u42_families and e.u42_coverage and e.u42_recall and e.u42_help
    assert e.r41_upgrades and any(j.get('fractional_auto') for j in e.r40_scans)
    print('INHERITED RADAR',[(j['owner'],c.label(e.terms[j['diameter']]),len(j['lap'])) for j in e.r40_scans],flush=True)
    print('VERIFY',e.verify(),'Z0',len(e.z0_proofs),'family records',e.u42_family_exec[-8:],'order comparisons',e.u42_compare,'recall',e.u42_recall,flush=True)
    with tempfile.TemporaryDirectory() as d:
        p=str(pathlib.Path(d)/'ordinary.journal'); e.save(p); r=c.GameGenesis.load(p); assert r.state_hash()==e.state_hash(); assert r.verify()[0]; print('REPLAY',r.state_hash(),r.verify(),flush=True)
if __name__=='__main__': main()
