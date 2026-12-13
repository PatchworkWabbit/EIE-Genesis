import importlib.util,time,tempfile,pathlib
p=pathlib.Path(__file__).with_name('EIE_Genesis_Core_v0_12.py')
s=importlib.util.spec_from_file_location('eie',p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
e=m.Genesis()
for i in range(10):
 t=time.monotonic();e.run(); print(e.summary(),'relationships',len(e.relations),'intervals',len(e.intervals),'seconds',round(time.monotonic()-t,2),flush=True)
print('verify',e.verify(),flush=True);e.show_relationships();e.show_rates()
with tempfile.TemporaryDirectory() as d:
 p=str(pathlib.Path(d)/'test.journal');e.save(p);r=m.Genesis.load(p);print('reopen',r.state_hash()==e.state_hash(),flush=True)
# Independent reference used only in this test process, never in the engine.
from fractions import Fraction
def ref(q): return Fraction((-1 if q[3] else 1)*len(q[1]),len(q[2]))
for i,(_,_,_,_,_,r) in e.rates.items():
 _,a,b,pa,pb,dx,dy=e.intervals[i]
 assert ref(e.terms[r])==(ref(e.proofs[pb][5])-ref(e.proofs[pa][5]))/(ref(e.terms[b])-ref(e.terms[a]))
print('independent finite-rate checks',len(e.rates),'PASS')
with tempfile.TemporaryDirectory() as d:
 p=pathlib.Path(d)/'bad.journal';e.save(p);data=p.read_text();p.write_text(data[:-3]+'XX\n')
 try: m.Genesis.load(p)
 except ValueError: print('damaged journal rejection PASS')
 else: raise AssertionError('damaged journal accepted')
