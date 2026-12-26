"""Controlled family binding execution on unresolved ordinary proposals."""
import EIE42_Universal_Core as c

def main():
    e=c.GameGenesis(); e.request('@r38 budget ordinary 1'); e.request('@r40 auto off'); e.request('@r40 balance off'); e.request('@r42 auto off'); e.request('@game start'); e.run()
    groups={}
    for i in range(len(e.tasks)-1,-1,-1):
        t=e.tasks[i]
        if t[0] not in ('C','M','X','R') or (t,None) in e.witnesses: continue
        key,_=e.u42_pattern(t); groups.setdefault(key,[]).append(i)
    eligible=[rows for rows in groups.values() if len(rows)>=2][:8]
    for rows in eligible: e.request('@r42 family '+' '.join(map(str,rows[:2])))
    print('INITIAL UNRESOLVED FAMILIES',len(eligible),flush=True); e.request('@r42 auto on'); e.run()
    result=e.verify(); assert result[0]; assert all(e.tasks[t]==e.proofs[p][2] for t,p in e.u42_coverage.items()); print('FAMILY EXECUTION',e.u42_family_exec,flush=True)
    print('VERIFY',result,'COVERAGE',len(e.u42_coverage),'NEW',sum(r[6]=='new witness' for r in e.u42_family_exec),'RETAINED TASKS',len(e.tasks),flush=True)
    assert any(r[6]=='new witness' for r in e.u42_family_exec)
if __name__=='__main__': main()
