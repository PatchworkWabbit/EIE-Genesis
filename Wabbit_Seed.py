#!/usr/bin/env python3
"""Seed-only bounded local coordinator. Existing cores are unmodified. Single writer."""
import argparse, collections, json, pathlib, time, shutil
from wabbit_common import Bus, ROOT, atomic, read_json
from native_reference import EIE44_Evolution_Core as eie
from GenesisBridge_v0_3 import export_eie
from GenesisBridge_v0_4 import request_route, investigate
from Wabbit_DNA_v0_1 import DNA
from Animation_Archive_v0_1 import Archive
from WorldRoot_v0_1 import WorldRoot
from Da_Vinci_Consortium_v0_1 import Consortium
from Mega_Wabbit_v0_1 import Mega
from Wabbit_Workshop_v0_1 import Workshop
from PRIME_Battle_02 import BattleEngine, connect_eie, publish_nexus
import WCC_08_Character_Creator as v
from WEDE_09_Emergent_Dialogue import Dialogue
CORE=ROOT/'native_reference'/'EIE44_Evolution_Core.py'
CAT=ROOT/'visual_foundry'/'catalogue'
BINDING=ROOT/'visual_foundry'/'seed_binding.json'
def catalogue_for(p):
    if not (CAT/'manifest.json').exists():return None
    if read_json(BINDING,{}).get('data')!=str(p):raise ValueError('Catalogue belongs to another data folder. Use a separate extraction for each raster world.')
    return CAT

def report(label,value):print(label,json.dumps(value,ensure_ascii=False,sort_keys=True,default=str),flush=True)
def drain(fn,cursor):
    for _ in range(10):
        old=cursor();fn()
        if cursor()==old:break

def visual_build(p,raster=False,more=0,refs=None):
    if raster and (CAT/'manifest.json').exists():catalogue_for(p)
    q=p/'visual';style=q/'style';f=v.Foundry(style)
    if refs:
        if (q/'shape'/'shape_archive.json').exists():raise ValueError('Source style frozen; create a new data folder')
        for cat in ('character','world'):
            for img in sorted((pathlib.Path(refs)/cat).glob('*')):
                if img.suffix.lower() in ('.png','.jpg','.jpeg','.webp','.gif') and img.is_file():f.register(img.read_bytes(),img.name,'reference',cat)
    s=v.ShapeFoundry(q/'shape',style if not (q/'shape'/'shape_archive.json').exists() else None)
    if not s.data['cursor']:s.explore(45)
    sp=v.SpriteFoundry(q/'sprite',q/'shape' if not (q/'sprite'/'sprite_archive.json').exists() else None)
    if not sp.data['cursor']:sp.explore(12)
    a=v.AnimationFoundry(q/'animation',q/'sprite' if not (q/'animation'/'animation_archive.json').exists() else None)
    if a.data['cursor']<96:a.explore(96-a.data['cursor'])
    sc=v.SceneFoundry(q/'scene',q/'shape' if not (q/'scene'/'scene_archive.json').exists() else None,q/'animation' if not (q/'scene'/'scene_archive.json').exists() else None)
    sc.explore(min(48,max(0,8-sc.data['cursor'])+more));s.export();sp.export();sc.export(png=raster)
    pa=v.AnimationFoundry(q/'player_animation',q/'sprite' if not (q/'player_animation'/'animation_archive.json').exists() else None)
    for clip in v.CLIPS:
        for facing in ('right','left'):
            if not any(x['recipe']['family']=='Patchwork' and x['recipe']['clip']==clip and x['recipe']['facing']==facing for x in pa.data['rows'].values()):pa.custom('Patchwork',clip,facing,'standard')
    pa.export(png=raster)
    r={'style_references':len(f.data['assets']),'shape_trials':len(s.data['recipes']),'sprite_poses':len(sp.data['rows']),'motion_recipes':len(a.data['rows']),'scenes':len(sc.data['rows']),'rendered_player_clips':len(pa.data['rows']),'raster':raster}
    if raster:
        ver=v.VerificationFoundry(q/'verification',style if not (q/'verification'/'verification_archive.json').exists() else None)
        ver.import_build(q/'scene','scene');ver.import_build(q/'player_animation','animation')
        if not any(x['meta']['method']!='original' for x in ver.data['rows'].values()):ver.refine()
        r['catalogue']=v.export_catalogue(q/'verification',CAT);atomic(BINDING,{'data':str(p)})
        source=ROOT/'wcc_sources';(source/'sprite').mkdir(parents=True,exist_ok=True);shutil.copyfile(sp.path,source/'sprite'/'sprite_archive.json');shutil.copyfile(f.path,source/'wvf_style_memory.json')
        if not (ROOT/'ART_MANIFEST.json').exists():atomic(ROOT/'ART_MANIFEST.json',{'style':'Seed: no original art bundled','assets':[]})
    report('VISUAL',r);return r

def grow(p,steps,observe_events=False,feed=None,say=None):
    cat=catalogue_for(p);b=Bus(p/'nexus'/'events.sqlite3');b.register('seed-coordinator','0.1.0',['bounded.grow']);st=p/'studio';j=p/'genesis.journal';e=eie.GameGenesis.load(str(j)) if j.is_file() else eie.GameGenesis()
    before=len(e.proofs);e.run(steps);proof=e.verify();assert proof[0],proof;e.save(str(j))
    # Export all new proofs in bounded pages, preserving native evidence and identities.
    # Resume the publication cursor from committed Nexus snapshots, not only RAM.
    cursor=0;at=0
    while True:
        old=b.pull(at,1000)
        if not old:break
        for row in old:
            if row['source']=='genesis-export' and row['kind']=='genesis.snapshot' and row['payload']['lineage']=='seed-genesis':cursor=max(cursor,row['payload']['proof_next'])
        at=old[-1]['seq']
    if cursor>len(e.proofs):raise ValueError('Native journal behind published Nexus; restore matching backup')
    edges=0;pages=0;wcursor=0
    while pages==0 or cursor<len(e.proofs) or wcursor<len(e.wabbits):
        page=export_eie(b,CORE,j,'seed-genesis',after=cursor,limit=500,wabbit_after=wcursor,wabbit_limit=300)
        cursor=page['payload']['proof_next'];wcursor=page['payload']['wabbit_next'];edges+=len(page['payload']['edges']);pages+=1
    report('NATIVE',{'wave':e.wave,'before':before,'proofs':len(e.proofs),'wabbits':len(e.wabbits),'verified':True,'movement_witnesses_exported':edges,'pages':pages})
    dna=DNA(p/'dna.json',b);drain(dna.sync,lambda:dna.data['cursor'])
    a=Archive(st/'animation_archive.json',b);drain(a.sync,lambda:a.d['cursor']);a.explore(8)
    w=WorldRoot(st/'worldroot.json',b);drain(w.sync,lambda:w.d['cursor'])
    request_route(b,'seed-coordinator',False,2);answers=investigate(b,CORE,j,'seed-genesis')
    c=Consortium(st/'consortium'/'archive.json',b);drain(c.sync,lambda:c.d['cursor'])
    if not c.d['roots']:c.submit('bridge',reference=next(iter(c.d['native']),None))
    c.tick(64)
    wk=Workshop(st/'workshop'/'workshop.json',b);drain(wk.sync,lambda:wk.d['cursor'])
    if not wk.d['jobs']:wk.submit('bridge')
    wk.tick(8)
    mega=Mega(p/'mega.json',b)
    if not mega.data['machines']:mega.start('Seed Library')
    for m in list(mega.data['machines'].values()):
        if m['state']!='complete':mega.advance(m['id'])
    bridge=connect_eie(CORE,0,j);bp=p/'prime.json';sim=BattleEngine.load(bp,bridge) if bp.exists() else BattleEngine(seed_value=43,bridge=bridge)
    sim.advance(steps);assert sim.check_choices();sim.save(bp);publish_nexus(sim,b.path,'seed-arena')
    crpath=st/'character_creator';have=(crpath/'creator.json').exists();source=p/'visual'/'sprite';ref=p/'visual'/'style'/'wvf_style_memory.json'
    cr=v.CharacterCreator(crpath,source if not have and (source/'sprite_archive.json').exists() else None,ref if not have and ref.exists() else None,b)
    if not cr.d['players']:cr.create('Seed Wabbit')
    player=cr.player();cr.advance(1);asset=cr.asset(player,'idle',quality='potato');cr.verify()
    dlg=Dialogue(st/'dialogue',CORE,b);dlg.character(player['name'],'Archivist',player['id']);drain(dlg.sync,lambda:dlg.cursor)
    if feed:
        for line in pathlib.Path(feed).read_text(encoding='utf8').splitlines():
            if line.strip():dlg.observe(line,'operator file: '+pathlib.Path(feed).name[:60])
    if observe_events:
        known={r['source'] for r in dlg.obs.values()}
        new_observations=0
        for event in dlg.world.values():
            src='Nexus observation '+event['id']
            if src not in known:
                dlg.observe(event['text'],src);known.add(src);new_observations+=1
                if new_observations>=128:break
    dlg.advance(64)
    if dlg.shared and not dlg.native:dlg.encode(dlg.shared[0])
    if say:
        turn=dlg.talk(player['id'],say);clip=cr.asset(player,turn['animation'],quality=cr.d['settings']['quality']);b.publish('seed-coordinator','0.1.0','visual.dialogue.render',{'id':player['id'],'turn':turn['id'],'animation':turn['animation'],'sha256':clip['sha256'],'mode':turn['mode'],'native_proof':False},'asset',player['id']+':'+str(turn['id']));report('DIALOGUE',turn)
    proofd=dlg.verify(deep=True);statusd=dlg.status();dlg.close()
    vn=v.VisualNexus(st/'visual',cat,b);drain(vn.sync,lambda:vn.d['cursor'])
    if cat:vn.advance(4);v.CreatorWorld(cr,cat).tick(1)
    ev=b.status();counts=collections.Counter();last=0
    while True:
        page=b.pull(last,1000)
        if not page:break
        for row in page:counts[(row['source'],row['kind'])]+=1
        last=page[-1]['seq']
    r={'native':{'wave':e.wave,'proofs':len(e.proofs),'verified':True},'dna':len(dna.data['profiles']),'animation_recipes':len(a.d['recipes']),'animation_native_refs':len(a.d['references']),'world_regions':len(w.d['regions']),'world_routes':len(w.d['routes']),'route_answers':len(answers),'construction_native_refs':len(c.d['native']),'construction_releases':sum(c.d['jobs'][x]['state']=='complete' for x in c.d['roots']),'prime_route_witnesses':len(bridge.records),'prime_choice_replay':sim.check_choices(),'creator':cr.status(),'potato_svg':asset['sha256'],'dialogue':statusd,'dialogue_verify':proofd,'visual':vn.status(),'nexus_events':ev['events'],'nexus_sources':[x['source'] for x in ev['engines']],'event_counts':{' / '.join(k):n for k,n in sorted(counts.items())}}
    atomic(p/'last_growth.json',r);report('GROWTH',r);return r

def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--data',default=str(ROOT/'seed_data'));s=ap.add_subparsers(dest='cmd',required=True);g=s.add_parser('grow');g.add_argument('--waves',type=int,default=1);g.add_argument('--cycles',type=int,default=1);g.add_argument('--observe-events',action='store_true');g.add_argument('--feed');g.add_argument('--say');g.add_argument('--delay',type=float,default=0);vv=s.add_parser('visuals');vv.add_argument('--raster',action='store_true');vv.add_argument('--more-scenes',type=int,default=0);vv.add_argument('--references');s.add_parser('status');s.add_parser('studio').add_argument('--port',type=int,default=8770)
    z=ap.parse_args();p=pathlib.Path(z.data).resolve()
    if z.cmd=='status':report('LAST GROWTH',read_json(p/'last_growth.json',{}));return
    p.mkdir(parents=True,exist_ok=True)
    if z.cmd=='visuals':visual_build(p,z.raster,z.more_scenes,z.references);return
    if z.cmd=='studio':
        if not catalogue_for(p):ap.error('First run visuals --raster')
        from Wabbit_Studio_v0_10 import Studio,dialogue_http
        st=Studio(p/'studio',bus=Bus(p/'nexus'/'events.sqlite3'));dialogue_http(st.creator_world,z.port,st,ROOT);return
    if not 1<=z.waves<=5 or not 1<=z.cycles<=100 or not 0<=z.delay<=3600:ap.error('Waves 1..5, cycles 1..100, delay 0..3600')
    for i in range(z.cycles):grow(p,z.waves,z.observe_events,z.feed if i==0 else None,z.say if i==0 else None);time.sleep(z.delay)
if __name__=='__main__':main()
