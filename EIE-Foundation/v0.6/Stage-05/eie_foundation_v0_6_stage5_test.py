#!/usr/bin/env python3
"""Independent oracle tests; native arithmetic here is validation only."""
import tempfile, pathlib, hashlib, itertools, json, os
import eie_foundation_v0_6_stage4 as old
import eie_foundation_v0_6_stage5 as m

def ok(s):print('PASS',s,flush=True)
def finish(e):
    for _ in range(2000):
        if e.role_active is None:return
        e.event('role-work',[1])
    raise AssertionError('unfinished application')
def apply(e,name,*inputs):
    finish(e)
    before=len(e.archives['role_applications'])
    e.event('role-apply',[e.roles[name],*inputs]);finish(e)
    if len(e.archives['role_applications'])==before:
        return next((r for r in e.archives['role_applications'] if r['key']==m.canonical([name,list(inputs)])),None)
    return e.archives['role_applications'][-1]
def xy(e,g):return m.coordinates(e.records[g-1]['data']['state'])
def value(e,g):return e.records[g-1]['data']['value']
def result(e,r):return xy(e,r['data']['application_outputs'][0])

with tempfile.TemporaryDirectory() as tmp:
    p=str(pathlib.Path(tmp)/'original.json');q=str(pathlib.Path(tmp)/'stage5.json')
    a=old.Engine();a.event('zero-enable',[]);a.event('zn-enable',[]);a.event('ordered',[128]);old.save(a,p)
    checksum=hashlib.sha256(open(p,'rb').read()).hexdigest()
    e=m.load(p);assert e.records==a.records;assert not e.role_enabled
    old_count=len(e.records);e.event('role-enable',[])
    assert e.records[:old_count]==a.records
    ok(f'{old_count} Stage 4 records preserved exactly including stamps and hashes')
    # Earlier earned roles gate execution; observations cannot become arithmetic by name.
    for name in ('negative','plane','limit_candidate','variable'):
        before=len(e.records)
        try:e.event('role-apply',[e.roles[name],e.paths['S']])
        except ValueError:pass
        else:raise AssertionError('observation executed')
        assert len(e.records)==before
    ok('all four earned observation roles rejected as numerical transformations')
    # Executed arithmetic, with independent integer-pair oracle.
    samples=['','S','IS','IIS','IIIS','SS','SIS','SIIS','SIIIS','ISIS']
    samples=[r for r in samples if r in e.paths]
    pairs=[(x,y) for x,y in itertools.product(samples,repeat=2) if (x,y) in [('SIS','SIS'),('SIS','IS'),('IS','IS'),('IIS','IIIS'),('','SIS'),('SS','SIS'),('S','IIS'),('IS','SIS'),('S','SS'),('IIIS','IIS')]]
    assert ('SIS','SIS') in pairs
    for x,y in pairs:
        ap,bp=e.paths[x],e.paths[y];ar,ai=xy(e,ap);br,bi=xy(e,bp)
        for name,expected in [('add',(ar+br,ai+bi)),('subtract',(ar-br,ai-bi)),('multiply',(ar*br-ai*bi,ar*bi+ai*br)),('slot_relation',(ar+br,ai+bi))]:
            r=apply(e,name,ap,bp);assert result(e,r)==expected,(name,x,y,expected,result(e,r))
            d=r['data'];assert d['role_context']<d['output_context']<r['gid'] and d['output_context'] not in e.zero_active
    ok(f'{len(pairs)*4} independently checked applications including complex product, cancellation, oriented zero and slot composition')
    # Every result, including the mixed product, can be referenced independently.
    r=apply(e,'multiply',e.paths['SIS'],e.paths['SIS']);assert result(e,r)==(0,2)
    print('MIXED (1+i)*(1+i) ->',r['data']['recipe'],result(e,r),'application',r['gid'])
    for name in ('divide','remainder','difference'):
        w=next(r for r in e.archives['relations'] if r['data']['kind']==m.ROLE_RELATION[name] and r['data']['result_path'] is not None)
        app=apply(e,name,w['gid']);assert app['data']['application_outputs'][0]==w['data']['result_path']
        if name=='remainder':assert app['data']['application_outputs'][1]==w['data']['remainder_path']
    ok('division, remainder and difference replay actual earned witnesses; remainder retains both outputs')
    r=apply(e,'full_turn',e.paths['SIS']);assert e.records[r['data']['application_outputs'][0]-1]['data']['state']==e.records[e.paths['SIS']-1]['data']['state']
    r=apply(e,'group',e.paths['S'],e.paths['SS']);assert result(e,r)==(3,0)
    assert apply(e,'group',e.paths[''],e.paths['S']) is None
    ok('full turn and grouping executed; incompatible empty grouping remains unresolved')
    # The user's exact original splitter template and its compositions.
    w=e.archives['splitters'][0];split=apply(e,'split',w['gid']);g=split['data']['application_outputs'][0]
    assert value(e,g)==['','','1111','1111']
    merge=apply(e,'merge',g);d=merge['data'];assert len(d['choices'])==8
    for c,v in zip(d['choices'],d['application_outputs']):
        assert value(e,v)==value(e,g)[0]+''.join(k+x for k,x in zip(c['mask'],value(e,g)[1:]))
    joined=next(v for v in d['application_outputs'] if value(e,v)=='11111111')
    resplit=apply(e,'split',joined);assert value(e,resplit['data']['application_outputs'][0])==['11111111']
    ok('split -> all 8 merge masks -> split again; empty groups and every mask preserved')
    # Work is resumable and replay includes role events.
    e.event('role-work',[64]);before=len(e.archives['role_applications']);e.event('ordered',[32]);finish(e)
    assert len(e.archives['role_applications'])>before
    auto=m.Engine();auto.event('zero-enable',[]);auto.event('zn-enable',[]);auto.event('ordered',[128]);auto.event('role-enable',[]);auto.event('role-work',[96]);finish(auto)
    assert any(r['data'].get('kind')=='stream-framing' for r in auto.archives['role_attempts'])
    assert any(r['data']['applied_role']==auto.roles['merge'] for r in auto.archives['role_applications'])
    ok('automatic role lane processes additional work, frames independently earned unit streams, and composes split and merge without a target')
    m.save(e,q);f=m.load(q);assert f.records==e.records and f.role_positions==e.role_positions and f.role_active==e.role_active
    assert hashlib.sha256(open(p,'rb').read()).hexdigest()==checksum
    e.event('role-work',[24]);f.event('role-work',[24]);assert [m.structural_record(r) for r in e.records]==[m.structural_record(r) for r in f.records]
    ok('complete hash/clock replay, save/load continuation, and original Stage 4 unchanged')
    app=merge['data'];sheet=m.historical_sheet(f,q,app['role_context'],True)
    assert merge['gid'] in sheet['role_application_history'] and sheet['clocks']['transformation'] is not None
    assert any(x['interaction_id']==merge['gid'] for x in sheet['historical_imprints'])
    ok('role application and transformation clock on character sheet; independent timestamp imprints')
    # Exact recovery of a newly added role application plus its enabling event.
    snapshot=m.load(q).records;obj=json.loads(open(q).read());enable=next(r['gid'] for r in snapshot if r['family']=='events' and r['data']['command']=='role-enable')
    missing={merge['gid'],enable};obj['records']=[r for r in obj['records'] if r['gid'] not in missing];m.write_atomic(q,obj);os.unlink(q+'.characters.sqlite')
    repaired=m.repair_work(q,8);assert repaired['exact_archive_verified']
    destination=str(pathlib.Path(tmp)/'restored.json');m.repair_export(q,destination);assert m.load(destination).records==snapshot
    ok('exact recovery of role application and enabling event with one witness store destroyed')
    print('FINAL',json.dumps(m.role_status(f)))
    print('DONE all assertions passed')
