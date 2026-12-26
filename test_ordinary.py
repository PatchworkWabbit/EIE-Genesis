"""Ordinary default-budget exploration; optional wave count (default 6)."""
import sys, time, tempfile, pathlib
import EIE41_Connected_Core as c

def main():
    e=c.GameGenesis(); e.request('@game start')
    for _ in range(int(sys.argv[1]) if len(sys.argv)>1 else 6):
        t=time.monotonic(); e.run(); s=e.radar_status(); d=s['connected']
        print('WAVE',e.wave,'proofs',len(e.proofs),'terms',len(e.terms),'wabbits',len(e.wabbits),'pending',d['materialized_pending'],'topology lag',d['topology_lag'],'ticket lag',d['ticket_lag'],'boundary complete',sum(b['state']=='complete' for b in e.r40_boundaries),'intersections',d['intersections'],'connected',d['connected_routes'],'time',round(time.monotonic()-t,2),flush=True)
        print('SCANS',[(j['owner'],j['diameter_label'],len(j['lap']),len(j['rays']),j['state']) for j in s['scans']]); print('UPGRADES',d['rotation_upgrades'],'FRAMES',[(j['id'],j['owner'],j['state'],j['cursor']) for j in s['frames']],'FRAME WORKSPACE',d['frame_workspace'],'REUSE',d['frame_reuse']); print('FLOW',d['flow'][-1],flush=True)
        if e.wave==3 or e.wave==6: print('VERIFY',e.verify(),flush=True); assert e.verify()[0]
    print('Z0',len(e.z0_proofs),'BOUNDARY HELPERS',len({w for _,_,w,_,_,_ in e.r41_boundary_attempts}),flush=True)
    assert e.r41_upgrades and any(j.get('fractional_auto') for j in e.r40_scans)
    if e.wave>=6: assert e.r41_frame_terms and e.r41_frame_reuses
if __name__=='__main__': main()
