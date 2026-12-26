#!/usr/bin/env python3
import copy, os, pathlib, random, tempfile, json
import eie_foundation_v0_6_stage3 as old
import eie_foundation_v0_6_stage4 as m

def ok(s): print('PASS',s,flush=True)
def remove_rows(path,g,imprints=False):
    for kind in ('characters','discoveries'):
        db=m.witness_db(path,kind)
        with db:
            db.execute('DELETE FROM witness WHERE gid=?',(g,))
            if imprints:db.execute('DELETE FROM imprint WHERE peer=?',(g,))
        db.close()
def damage(path,original,ids):
    obj=copy.deepcopy(original);obj['records']=[r for r in obj['records'] if r['gid'] not in ids];random.Random(17).shuffle(obj['records']);m.write_atomic(path,obj)
with tempfile.TemporaryDirectory() as tmp:
    p=str(pathlib.Path(tmp)/'s3.json');q=str(pathlib.Path(tmp)/'s4.json');dest=str(pathlib.Path(tmp)/'restored.json')
    e=old.Engine();e.event('zero-enable',[]);e.event('zn-enable',[]);e.event('ordered',[32]);e.event('zero-work',[32]);old.save(e,p);raw=open(p,'rb').read()
    f=m.load(p);m.save(f,q);assert open(p,'rb').read()==raw and f.records==e.records
    assert m.load(q).records==e.records;ok(f'{len(e.records)} original records and stamps preserved; Stage 3 byte-identical')
    pathid=e.paths['SS'];plane=e.keys['plane',m.canonical(list(e.states['SS']))];rel=next(r for r in e.archives['relations'] if pathid in m.references(r) and r['gid']>plane);g=rel['gid']
    a=m.historical_sheet(f,q,plane,True);b=m.historical_sheet(f,q,g)
    assert any(x['interaction_id']==g and x['imprint']['birth_stamp']==rel['stamp'] for x in a['historical_imprints'])
    assert any(x['peer_id']==pathid and x['imprint']['birth_stamp']==e.records[pathid-1]['stamp'] for x in b['historical_imprints'])
    assert any(x['peer_id']==pathid and x['interaction_id']==g for x in a['historical_imprints'])
    assert m.first_discoveries(f);ok('reciprocal stamped identity, peer and interaction imprints; first-discovery index')
    original=json.loads(open(q).read());event=e.archives['events'][2]['gid'];ids={event,pathid,g}
    damage(q,original,ids);os.unlink(q+'.characters.sqlite')
    scan=m.repair_scan(q);assert {x['gid'] for x in scan['errors']}==ids
    out=m.repair_work(q,1);assert sum(x['status']=='exact-candidate' for x in out['errors'])==1
    out=m.repair_work(q,8);assert out['exact_archive_verified'];restore=m.repair_export(q,dest);assert m.load(dest).records==e.records
    assert {x['gid'] for x in restore}==ids and all(x['original_stamp']==e.records[x['gid']-1]['stamp'] for x in restore)
    assert m.historical_sheet(m.load(dest),dest,pathid)['restoration_history'];ok('three missing records including event; one whole witness store deleted; resumable repair, original full hash chain and all clocks recovered')
    assert len(json.loads(open(q).read())['records'])==len(e.records)-3;ok('damaged source remains unchanged')
    q2=str(pathlib.Path(tmp)/'structural.json');m.save(f,q2);damage(q2,original,{pathid});remove_rows(q2,pathid)
    out=m.repair_work(q2,32);t=out['errors'][0];assert t['status']=='structural' and t['recipe']=='SS' and t['historical_stamp_candidate']['stamped_identity']['birth_stamp']==e.records[pathid-1]['stamp'] and not out['exact_archive_verified'];ok('structural path reconstruction with original timestamp imprint candidate but no original full record')
    remove_rows(q2,pathid,True);out=m.repair_work(q2,32,True);t=out['errors'][0];assert t['status']=='structural' and t['original_stamp'] is None and 'historical_stamp_candidate' not in t
    ok('no surviving timestamp: neighbour observations only; no fabricated original')
    q3=str(pathlib.Path(tmp)/'equivalent.json');m.save(f,q3);ids3={pathid}
    for r in e.records:
        recipes,states=m.path_evidence({r['gid']:r},pathid)
        if recipes:ids3.add(r['gid'])
    damage(q3,original,ids3)
    for kind in ('characters','discoveries'):os.unlink(q3+'.'+kind+'.sqlite')
    out=m.repair_work(q3,4096);t=next(t for t in out['errors'] if t['gid']==pathid);assert t['status']=='equivalent' and m.repair_state(t['recipe'])==list(e.states['SS']);assert not out['exact_archive_verified'];ok('targeted S/I rediscovery from surviving oriented state; not falsely marked exact')
    try:m.repair_export(q3,str(pathlib.Path(tmp)/'invalid.json'))
    except ValueError:pass
    else:raise AssertionError('incomplete export accepted')
    ok('incomplete history cannot be exported as an original archive')
    q4=str(pathlib.Path(tmp)/'corrupt.json');m.save(f,q4);obj=copy.deepcopy(original);obj['records'][pathid-1]['data']['recipe']='IIII';m.write_atomic(q4,obj)
    out=m.repair_work(q4,8);assert out['exact_archive_verified'] and out['errors'][0]['gid']==pathid
    ok('corrupted record detected by fingerprint and recovered against original checkpoint')
    print('FINAL original records',len(e.records),'roles',len(e.roles),'relations',len(e.archives['relations']))
    print('STORAGE archive',os.path.getsize(dest),'characters',os.path.getsize(dest+'.characters.sqlite'),'discoveries',os.path.getsize(dest+'.discoveries.sqlite'))
print('DONE all assertions passed')
