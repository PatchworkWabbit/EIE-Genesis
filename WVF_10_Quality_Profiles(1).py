#!/usr/bin/env python3
"""WVF 10 quality profile preview add-on v0.1. Does not publish or change source archives."""
import argparse, hashlib, html, importlib.util, io, json, pathlib, shutil

PROFILES = {'mobile': (480,270), 'balanced': (720,405), 'native': (960,540)}

def sha(raw): return hashlib.sha256(raw).hexdigest()

def export(data, out, engine, all_scenes=False):
    from PIL import Image
    spec=importlib.util.spec_from_file_location('wvf10_reference',engine)
    mod=importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    foundry=mod.VerificationFoundry(data)
    proof=foundry.verify()
    rows=foundry.data['rows']; out.mkdir(parents=True,exist_ok=True)
    assets=out/'assets'; assets.mkdir(exist_ok=True)
    records=[]
    for key,r in rows.items():
        m=r['meta']; score=r['result']['score']
        if m['kind']!='scene' or (not all_scenes and m['variant']!=0): continue
        item={'id':key,'family':m['family'],'variant':m['variant'],'method':m['method'],'source_score':score,'state':r['state'],'technical':r['result']['technical'],'source_sha256':r['image_sha256'],'parent':m.get('parent'),'profiles':{}}
        if item['technical']=='pass' and item['state'] in ('candidate','reviewed'):
            raw=foundry.image(r)
            with Image.open(io.BytesIO(raw)) as src:
                im=src.convert('RGBA'); item['source_size']=list(im.size)
                for name,(w,h) in PROFILES.items():
                    if name=='native': b=raw; size=im.size
                    else:
                        tile=im.copy(); tile.thumbnail((w,h), Image.Resampling.LANCZOS); size=tile.size
                        buf=io.BytesIO(); tile.save(buf,format='PNG'); b=buf.getvalue()
                    path='assets/'+sha(b)+'.png'; (out/path).write_bytes(b)
                    item['profiles'][name]={'path':path,'size':list(size),'sha256':sha(b),'bytes':len(b)}
        records.append(item)
    manifest={'schema':'wvf.graphics.profiles.preview/1','source_archive':proof['archive_sha256'],'publication':'preview only; no canon promotion','profiles':{k:list(v) for k,v in PROFILES.items()},'records':records}
    (out/'manifest.json').write_text(json.dumps(manifest,indent=2),encoding='utf-8')
    page=PAGE.replace('__DATA__',json.dumps(manifest,ensure_ascii=False).replace('<','\\u003c'))
    (out/'index.html').write_text(page,encoding='utf-8')
    return manifest

def verify(out):
    d=json.loads((out/'manifest.json').read_text()); n=0
    from PIL import Image
    for r in d['records']:
        for k,p in r['profiles'].items():
            path=(out/p['path']).resolve()
            if not path.is_relative_to(out.resolve()): raise ValueError('Unsafe asset path')
            raw=path.read_bytes()
            if sha(raw)!=p['sha256'] or len(raw)!=p['bytes']: raise ValueError('Asset checksum mismatch')
            with Image.open(io.BytesIO(raw)) as im:
                if list(im.size)!=p['size']: raise ValueError('Asset dimensions mismatch')
            if k=='native' and p['sha256']!=r['source_sha256']: raise ValueError('Native raster changed')
            if k!='native' and (p['size'][0]>PROFILES[k][0] or p['size'][1]>PROFILES[k][1]): raise ValueError('Profile exceeds budget')
            n+=1
    return {'result':'PASS','records':len(d['records']),'profile_exports_checked':n}

PAGE=r'''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>WVF 10 · Graphics profiles</title><style>body{background:#231b17;color:#eed7ad;font:17px Georgia;margin:0;padding:20px}main{max-width:960px;margin:auto}h1{margin-bottom:4px}p{line-height:1.45}label{display:block;margin:12px 0}select{background:#372a22;color:#eed7ad;padding:10px;border:1px solid #a48252;max-width:100%;font-size:16px}img{width:100%;height:auto;border:1px solid #a48252;display:block}small{color:#c6ab86}#stats{min-height:4em}.controls{display:flex;flex-wrap:wrap;gap:12px}</style><main><small>WABBIt VISUAL FOUNDRY · WVF 10 PROFILE PREVIEW</small><h1>Ink & Amber · Graphics settings</h1><p>Choose saved graphic fidelity independently from artistic treatment. All scenes here are experimental previews, not published game assets.</p><div class="controls"><label>Scene<br><select id="scene"></select></label><label>Resolution<br><select id="quality"><option value="mobile">Mobile · 480 × 270</option><option value="balanced">Balanced · 720 × 405</option><option value="native">Native · 960 × 540</option></select></label><label>Art treatment<br><select id="style"><option value="original">Original render</option><option value="best">Highest measured similarity (candidate)</option><option value="contrast">Ink contrast (candidate)</option><option value="grain">Paper grain (candidate)</option><option value="hatch">Crosshatching (candidate)</option></select></label></div><img id="picture" alt="Selected scene preview"><p id="stats"></p><small>The source score measures the original full-resolution candidate, not the resized derivative. Settings persist in this browser when local storage is available. No source files or game saves are changed.</small></main><script>
const data=__DATA__, q=document.getElementById('quality'),s=document.getElementById('style'),scene=document.getElementById('scene'),pic=document.getElementById('picture'),stats=document.getElementById('stats');
const originals=data.records.filter(r=>r.method==='original'&&r.profiles.native); for(const r of originals){let opt=document.createElement('option');opt.value=r.id;opt.textContent=r.family+' · variation '+r.variant;scene.appendChild(opt)}
try{const v=JSON.parse(localStorage.getItem('wvf10-preview-settings')||'{}');for(const [el,key] of [[q,'quality'],[s,'style'],[scene,'scene']]) if([...el.options].some(o=>o.value===v[key]))el.value=v[key]}catch(e){}
function update(){const orig=originals.find(r=>r.id===scene.value);if(!orig)return;let candidates=data.records.filter(r=>r.parent===orig.id&&r.profiles[q.value]);let selected=orig, note='';if(s.value==='best'){const list=[orig,...candidates].filter(r=>typeof r.source_score==='number').sort((a,b)=>b.source_score-a.source_score||a.id.localeCompare(b.id));selected=list[0]||orig;}else if(s.value!=='original'){selected=candidates.find(r=>r.method===s.value)||orig;if(selected===orig)note=' Requested treatment unavailable; original used.'}const p=selected.profiles[q.value];pic.src=p.path;stats.textContent=selected.family+' · '+selected.method+' · '+p.size.join(' × ')+' · '+(p.bytes/1024).toFixed(1)+' KiB · source similarity '+(selected.source_score??'unscored')+' / 100 · '+selected.state+'.'+note;try{localStorage.setItem('wvf10-preview-settings',JSON.stringify({quality:q.value,style:s.value,scene:scene.value}))}catch(e){}}
for(const el of [q,s,scene])el.addEventListener('change',update);update();</script></html>'''

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__); p.add_argument('--data',type=pathlib.Path,default=pathlib.Path('wvf10_demo')); p.add_argument('--engine',type=pathlib.Path,default=pathlib.Path('WVF_10_Visual_Verification.py')); p.add_argument('--out',type=pathlib.Path,default=pathlib.Path('graphics_profiles')); p.add_argument('--all-scenes',action='store_true'); p.add_argument('command',choices=['export','verify']); a=p.parse_args()
    if a.command=='export': export(a.data,a.out,a.engine,a.all_scenes)
    print(json.dumps(verify(a.out),indent=2))
