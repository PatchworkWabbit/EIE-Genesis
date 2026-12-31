#!/usr/bin/env python3
"""Stage 3 integration, independent oracle and recovery tests; temp archives only."""
import copy, itertools, random, tempfile, pathlib, subprocess, sys
import eie_foundation_v0_6_stage2 as old
import eie_foundation_v0_6_stage3 as m

def ok(s): print('PASS',s,flush=True)
def reject(f,*a):
    try:f(*a)
    except ValueError:return
    raise AssertionError('expected rejection')
def oracle(recipe):
    facing=0;v=0j
    for a in recipe:
        if a=='I':facing=(facing+1)%4
        else:v+=(1,1j,-1,-1j)[facing]
    return facing,v
def state(st):return m.DIRECTIONS.index(st[0]),complex(len(st[1])-len(st[3]),len(st[2])-len(st[4]))
def value(e,g):return state(e.records[g-1]['data']['state'])[1]
count=0
for k in range(13):
    for recipe in itertools.product('SI',repeat=k):
        s=m.ROOT
        for a in recipe:s=m.I(s) if a=='I' else m.S(s)[0]
        assert state(s)==oracle(recipe);count+=1
ok(f'{count} exhaustive primitive walks against independent oracle (test-only arithmetic)')
a=old.Engine();a.event('zero-enable',[]);a.event('ordered',[64]);a.event('zero-work',[32]);a.event('zero-open',['*']);legacy_slot=a.archives['zero_slots'][-1]['gid'];a.event('zero-bind',[legacy_slot,a.paths['']]);prefix=copy.deepcopy(a.records)
with tempfile.TemporaryDirectory() as tmp:
    p=pathlib.Path(tmp)/'old.json';q=pathlib.Path(tmp)/'new.json';old.save(a,str(p));raw=p.read_bytes()
    e=m.load(str(p));assert e.zero_active[legacy_slot]==a.zero_active[legacy_slot];e.event('zn-enable',[]);e.event('zero-release',[legacy_slot]);e.event('ordered',[128]);e.event('zero-work',[128]);assert e.records[:len(prefix)]==prefix
    assert len(e.archives['zero_slots'])==len(a.archives['zero_slots'])
    ok(f'{len(prefix)} original Stage 2 records unchanged; legacy binding released; no new legacy slots')
    planes={tuple(m.zn_sheet(e,r['gid'])['origin_coordinates']):r['gid'] for r in e.archives['plane']}
    assert all(v in planes for v in [(1,0),(0,1),(-1,0),(0,-1)])
    zeros=[m.zn_sheet(e,r['gid']) for r in e.archives['plane'] if not any(r['data']['state'][1:])]
    assert len(zeros)==4 and len({z['identity'] for z in zeros})==4
    assert any(x and y for x,y in planes)
    ok(f'{len(e.archives["plane"])} natural ZN identities; four rays, four oriented zeros and mixed coordinates')
    origin=planes[(0,1)]; source=e.paths['S']; n=len(e.archives['zn']);e.event('zero-bind',[origin,source]);assert len(e.archives['zn'])==n
    s=m.zn_sheet(e,origin);assert s['origin_coordinates']==[0,1] and s['association_coordinates']==[1,0] and s['clocks']['association']
    e.event('zn-open',[origin,'*']);child=e.archives['zn'][-1]['gid'];e.event('zn-open',[child,'*']);grand=e.archives['zn'][-1]['gid'];e.event('zero-bind',[child,e.paths['']]);e.event('zero-bind',[grand,e.roles['add']]);
    c=m.zn_sheet(e,child);g=m.zn_sheet(e,grand);assert c['association_coordinates']==[0,0] and g['association']['family']=='roles' and g['parent_identity_record']==child
    assert c['origin_coordinates']==g['origin_coordinates']==[0,1] and len({s['identity'],c['identity'],g['identity']})==3
    old_binding=c['association']['binding'];reject(e.event,'zero-bind',[child,source]);e.event('zero-release',[child]);blank=m.zn_sheet(e,child);assert blank['association'] is None and blank['binding_history']==[old_binding] and blank['clocks']['association']==old_binding
    e.event('zero-bind',[child,source]);assert e.records[old_binding-1]['data']['source_record']==e.paths['']
    ok('direct natural identity, two independent descendants, inherited parent, numeric zero versus blank, history retained after rebind')
    root=e._plane_for_state(m.ROOT);assert root not in e.zero_active
    n=len(e.archives['zn']);e.event('zero-reuse',[source]);assert len(e.archives['zn'])==n and root not in e.zero_active
    ok('generic return reused existing root plane without allocating a contextual identity')
    apps=[r for r in e.archives['zero_applications'] if e.records[r['data']['slot_record']-1]['family']=='zn'];assert apps
    discoveries=0
    for r in apps:
        d=r['data'];sheet=m.zn_sheet(e,d['slot_record']);assert sheet['clocks']['transformation']==r['gid'];assert sheet['clocks']['genesis']<r['gid'];assert sheet['clocks']['physical']['birth']
        if d['result_path']>d['slot_record']:assert sheet['clocks']['discovery']==r['gid'];discoveries+=1
    assert discoveries
    ok(f'{len(apps)} contextual ZN S/I applications; {discoveries} new recorded paths; five clock fields derived from evidence')
    for recipe,st in e.states.items():assert state(st)==oracle(recipe)
    for r in e.archives['relations']:
        d=r['data'];k=d['kind'];v=[value(e,x) for x in d['operand_paths']];z=value(e,d['result_path']) if d['result_path'] is not None else None
        if k in ('addition','group','difference','slot','repeat'):assert sum(v)==z
        elif k=='subtraction':assert v[0]-v[1]==z
        elif k=='multiplication':assert v[0]*v[1]==z
        elif k in ('division','inverse_split'):assert v[1]!=0 and z*v[1]==v[0]
        elif k=='remainder':assert z*v[1]+value(e,d['remainder_path'])==v[0]
        elif k=='deadlock':assert v[1]==0 and z is None
    for r in e.records:assert all(0<g<r['gid'] for g in m.references(r)),r
    ok(f'{len(e.paths)} paths and {len(e.archives["relations"])} relations independently checked; all typed references backward')
    sheet=m.zn_sheet(e,grand);m.save(e,str(q));f=m.load(str(q));assert m.zn_sheet(f,grand)==sheet and p.read_bytes()==raw
    e.event('zero-work',[32]);f.event('zero-work',[32]);assert [m.structural_record(r) for r in e.records]==[m.structural_record(r) for r in f.records]
    ok('save/reload retains active bindings and all five clocks; deterministic continuation; original archive byte-identical')
    obj={'version':m.VERSION,'count':len(e.records),'head':e.records[-1]['hash'],'records':copy.deepcopy(e.records)}
    missing=e.archives['zn'][:10]+e.archives['zero_bindings'][-10:];ids={r['gid'] for r in missing};obj['records']=[r for r in obj['records'] if r['gid'] not in ids];random.Random(7).shuffle(obj['records']);out=m.recover_preview(obj)
    assert out['missing_structural_records']==[m.structural_record(r) for r in sorted(missing,key=lambda r:r['gid'])]
    ok('20 missing ZN/binding structures rebuilt from shuffled survivors and complete events; original missing physical stamps not recovered')
    print('FINAL',len(e.records),'records;',len(e.archives['plane']),'natural identities;',len(e.archives['zn']),'descendants;',len(e.archives['zero_slots']),'legacy slots')
    cli=pathlib.Path(tmp)/'cli.json';r=subprocess.run([sys.executable,m.__file__,'--archive',str(cli),'--once'],capture_output=True,text=True,check=True);assert 'stage3' in r.stdout and cli.exists();ok('fresh custom archive CLI startup')
x=old.Engine();y=m.Engine();x.event('zero-enable',[]);y.event('zero-enable',[]);y.event('zn-enable',[])
for z in (x,y):
    z.event('ordered',[128]);z.event('zero-work',[128]);
    for _ in range(10):z.event('zero-reuse',[z.paths['S']])
assert x.states==y.states
print('BENCHMARK stage2',len(x.records),'records',len(m.canonical(x.records).encode()),'bytes; stage3',len(y.records),'records',len(m.canonical(y.records).encode()),'bytes; compact JSON, no file metadata')
print('DONE all assertions passed')
