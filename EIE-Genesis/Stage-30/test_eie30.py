from EIE30 import Genesis
from tempfile import TemporaryDirectory
from pathlib import Path
from collections import defaultdict
x=Genesis()
for _ in range(3):
    x.run(); print(x.summary(),flush=True)
assert x.verify()==(True,len(x.proofs)),x.verify()
print('Full proof verification PASS',len(x.proofs),flush=True)
assert len(x.slice_rows)==len(x.proofs)
print('Slice occurrences',sum(map(len,x.slice_rows)), 'multiple-slice proofs',sum(len(r)>1 for r in x.slice_rows),flush=True)
print('Slice types', {k:len(v) for k,v in x.slice_types.items()},flush=True)
success=[a for a in x.slice_attempts if a[-1] is not None]
used=defaultdict(set)
for p,j,*_ in success: used[p].add(j)
fanout={p:js for p,js in used.items() if len(js)>1}
print('Connections',len(x.slice_attempts),'successful',len(success),'sources with multiple slices actually reused',len(fanout),flush=True)
print('Successful roles',sorted({x.slice_rows[p][j][0][0] for p,j,*_ in success}),flush=True)
assert fanout
recursive=[a for a in success if a[0] in {r[-1] for r in success}]
print('Outputs of slice executions reused in subsequent slice executions',len(recursive),flush=True)
with TemporaryDirectory() as d:
    f=Path(d)/'core.journal'; x.save(f); r=Genesis.load(f); assert r.state_hash()==x.state_hash(); print('Journal reopen PASS',flush=True)
    x.run(); r.run(); assert r.state_hash()==x.state_hash(); assert r.verify()[0]; print('One-wave continuation PASS',flush=True)
    with f.open('a') as out: out.write('broken\n')
    try: Genesis.load(f)
    except ValueError: print('Damaged journal rejection PASS',flush=True)
    else: raise AssertionError('accepted damaged journal')
p=next(iter(fanout)); old=x.slice_rows[p]; x.slice_rows[p]=old[:-1]; assert not x.slice_verify()[0]; x.slice_rows[p]=old; assert x.slice_verify()[0]; print('Missing slice tamper rejected PASS',flush=True)
