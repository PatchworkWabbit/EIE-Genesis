#!/usr/bin/env python3
"""Wabbit Visual Foundry — Build 11 / v0.11.0 / Nexus Integration.
Standalone cumulative visual engine; prior style, grammar, sprite, animation, scene and verification modes retained. Optional local Nexus adapter.
Game-side recipes, not native EIE discoveries. Optional CairoSVG/Pillow raster export.
"""
import argparse, collections, hashlib, html, io, json, math, os, pathlib, tempfile, zipfile
from datetime import datetime, timezone
BUILD='WVF 01 / v0.1.0 / Style Memory Core'
SCHEMA='wabbit.visual.style-memory/1'
DEFAULT='wvf01_data'
STYLE={
 'name':'PatchworkWabbit — Ink & Amber Wonderland',
 'authored_rules':{
 'linework':['Hand-inked silhouettes','Crosshatching and etched surface detail','Readable outlines at gameplay scale'],
 'character':['Long rabbit ears','Patchwork seams and stitched details','Layered clothing and accessories','Stable identity across poses'],
 'world':['Root tunnels','Mushrooms','Lanterns','Gears','Arches','Floating islands','Illustrated parchment frames'],
 'lighting':['Warm amber pools','Deep ink shadows','Violet and cyan magical accents'],
 'animation':['Keep identity and anchor points stable','Preserve silhouette and readable poses','Prefer reusable motion recipes'],
 'publication':['No automatic canon replacement','Retain candidates and previous assets','Human approval required for publication']},
 'authored_palettes':{'ink_amber':['#191410','#483024','#9d7146','#e1ba77','#f2dfb7'], 'dream_sky':['#19152c','#51458b','#a275c6','#70c9e0','#e8d6ef']},
 'note':'Rules and palette seeds are supplied design guidance, not independently discovered aesthetics.'}
# Categories are explicit initial tags derived from manifest filenames, not image recognition.
TAGS={ 'original_title':'ui','origin':'world','cast':'character','underland':'world','gameplay':'world','world_map':'world','player_sheet':'character','character_select':'character','character_builder':'character','spell_bible':'design','skybound_gate':'world','dreamwalker_bridge':'world','skyland_progression':'world','system_flow':'ui','underland_hub':'world','clockwork_constructor':'prop','living_library':'prop','wabbit_families':'character','dna_template':'design','emberpatch_sheet':'character','canonical_cast_reference':'character','patchwork_emblem':'identity','rabbit_tattoo':'identity','fantasy_landscape':'world','player':'character','portrait':'character','scenery':'prop','opening':'ui'}
MAX_BYTES=30_000_000; MAX_PIXELS=20_000_000; SAMPLE=128; MAX_FRAMES=9

def stable(x): return json.dumps(x,sort_keys=True,separators=(',',':'),ensure_ascii=False,allow_nan=False)
def digest(x): return hashlib.sha256(x if isinstance(x,bytes) else stable(x).encode()).hexdigest()
def timestamp(): return datetime.now(timezone.utc).isoformat(timespec='seconds')
def atomic(path,obj):
    path=pathlib.Path(path); path.parent.mkdir(parents=True,exist_ok=True)
    fd,tmp=tempfile.mkstemp(dir=path.parent,prefix='.wvf-')
    try:
        with os.fdopen(fd,'w',encoding='utf8') as f:
            json.dump(obj,f,indent=2,ensure_ascii=False,allow_nan=False); f.flush(); os.fsync(f.fileno())
        os.replace(tmp,path)
    finally:
        if os.path.exists(tmp): os.unlink(tmp)
def category(name):
    stem=pathlib.PurePosixPath(name).stem.lower()
    for key in sorted(TAGS,key=len,reverse=True):
        if key in stem: return TAGS[key]
    return 'uncategorised'
def color(h): return tuple(int(h[i:i+2],16) for i in (1,3,5))
def hexc(rgb): return '#%02x%02x%02x'%rgb
def quant(rgb): return tuple(min(255,(v//32)*32+16) for v in rgb)
def lum(rgb): return (299*rgb[0]+587*rgb[1]+114*rgb[2])/1000

def observe(data):
    if len(data)>MAX_BYTES: raise ValueError('Image byte limit exceeded')
    try: from PIL import Image
    except ImportError: raise RuntimeError('Pixel observation requires Pillow: python -m pip install Pillow')
    with Image.open(io.BytesIO(data)) as im:
        w,h=im.size
        if w*h>MAX_PIXELS: raise ValueError('Image pixel limit exceeded')
        frames=getattr(im,'n_frames',1); indexes=sorted(set(round(i*(frames-1)/max(1,min(frames,MAX_FRAMES)-1)) for i in range(min(frames,MAX_FRAMES))))
        hist=collections.Counter(); n=dark=light=edges=links=0; lsum=l2=0.; frame_stats=[]
        for i in indexes:
            im.seek(i); thumb=im.convert('RGBA'); thumb.thumbnail((SAMPLE,SAMPLE),Image.Resampling.LANCZOS)
            ww,hh=thumb.size; px=list(thumb.get_flattened_data() if hasattr(thumb,"get_flattened_data") else thumb.getdata()); fn=0; framehist=collections.Counter()
            for k,(r,g,b,a) in enumerate(px):
                if a<128: continue
                rgb=(r,g,b); q=quant(rgb); hist[q]+=1; framehist[q]+=1; fn+=1; n+=1; l=lum(rgb); lsum+=l; l2+=l*l; dark+=l<64; light+=l>=192
                for j in ((k+1) if k%ww+1<ww else -1,(k+ww) if k+ww<len(px) else -1):
                    if j>=0 and px[j][3]>=128:
                        links+=1; edges+=abs(l-lum(px[j][:3]))>=30
            frame_stats.append({'index':i,'duration_ms':im.info.get('duration',0),'opaque_samples':fn,'dominant':hexc(framehist.most_common(1)[0][0]) if fn else None})
        if not n: raise ValueError('No sufficiently opaque pixels')
        return {'observer':'quantised-rgb-128/v1','width':w,'height':h,'format':im.format,'frames':frames,'sampled_frames':frame_stats,'samples':n,'histogram':{hexc(k):v for k,v in sorted(hist.items())},'palette':[{'hex':hexc(k),'share':round(v/n,6)} for k,v in hist.most_common(12)],'mean_luminance':round(lsum/n,4),'luminance_sd':round(math.sqrt(max(0,l2/n-(lsum/n)**2)),4),'dark_share':round(dark/n,6),'light_share':round(light/n,6),'edge_proxy':round(edges/max(1,links),6)}

def profile(rows):
    if not rows: return {'references':0,'palette':[],'ranges':{}}
    h=collections.Counter()
    for r in rows:
        o=r['observation']; h.update({k:v/o['samples'] for k,v in o['histogram'].items()})
    metrics=('mean_luminance','luminance_sd','dark_share','light_share','edge_proxy')
    return {'references':len(rows),'palette':[{'hex':k,'share':round(v/len(rows),6)} for k,v in sorted(h.items(),key=lambda kv:(-kv[1],kv[0]))[:12]],'ranges':{k:{'min':min(r['observation'][k] for r in rows),'max':max(r['observation'][k] for r in rows),'mean':round(sum(r['observation'][k] for r in rows)/len(rows),6)} for k in metrics}}

def profiles(assets):
    refs=[r for _,r in sorted(assets.items()) if r['role']=='reference']; cats=sorted({r['category'] for r in refs})
    return {'all':profile(refs),'categories':{c:profile([r for r in refs if r['category']==c]) for c in cats}}

def compare(o,p):
    if not p['references']: raise ValueError('Observe reference artwork first')
    # Distance to nearest observed palette colour, weighted by candidate pixel frequencies.
    pal=[color(v['hex']) for v in p['palette']]; dist=0.
    for k,v in o['histogram'].items():
        rgb=color(k); dist+=v*min(math.dist(rgb,c) for c in pal)
    palette_distance=dist/o['samples']/math.sqrt(3*255**2)
    metrics={k:{'value':o[k],'in_reference_range':v['min']<=o[k]<=v['max']} for k,v in p['ranges'].items()}
    return {'palette_distance':round(palette_distance,6),'metrics':metrics,'reference_count':p['references'],'interpretation':'Descriptive pixel similarity only; not aesthetic or semantic verification.'}

class Foundry:
    def __init__(self,root=DEFAULT):
        self.root=pathlib.Path(root); self.path=self.root/'wvf_style_memory.json'
        if self.path.exists():
            obj=json.loads(self.path.read_text(encoding='utf8')); self.data=obj['data']
            if obj['sha256']!=digest(self.data): raise ValueError('Archive checksum mismatch')
            if self.data['schema']!=SCHEMA: raise ValueError('Unsupported archive schema')
            self.verify()
        else: self.data={'schema':SCHEMA,'build':BUILD,'style':STYLE,'assets':{},'events':[]}; self.save()
    def save(self): atomic(self.path,{'sha256':digest(self.data),'data':self.data})
    def event(self,kind,**payload):
        e={'seq':len(self.data['events']),'kind':kind,'at':timestamp(),'prev':self.data['events'][-1]['hash'] if self.data['events'] else None,**payload}; e['hash']=digest(e); self.data['events'].append(e)
    def register(self,data,name,role,cat=None,expected=None):
        key=digest(data)
        if expected and expected!=key: raise ValueError('Manifest hash mismatch: '+name)
        if role not in ('reference','candidate'): raise ValueError('Invalid asset role')
        cat=cat or category(name); old=self.data['assets'].get(key)
        if old:
            if old['role']!=role: raise ValueError('Existing content has a different role; no implicit promotion')
            return key,False
        o=observe(data)
        r={'sha256':key,'source':name,'role':role,'category':cat,'tag_source':'authored manifest/filename or operator tag','observation':o,'observation_sha256':digest(o),'status':'reference' if role=='reference' else 'candidate'}
        if role=='candidate':
            p=profiles(self.data['assets']); cohort=p['categories'].get(cat,p['all']); r['comparison']=compare(o,cohort); r['comparison']['cohort']=cat if cat in p['categories'] else 'all'; r['comparison']['reference_ids']=sorted(k for k,a in self.data['assets'].items() if a['role']=='reference' and (r['comparison']['cohort']=='all' or a['category']==cat))
        self.data['assets'][key]=r; self.event('observe',asset=key,role=role,observation_sha256=r['observation_sha256'],record=digest(r)); self.save(); return key,True
    def import_package(self,path,include_runtime=False):
        path=pathlib.Path(path); out={'references':0,'candidates':0,'reused':0,'skipped':0,'errors':[]}
        with zipfile.ZipFile(path) as z:
            names=[n for n in z.namelist() if pathlib.PurePosixPath(n).name=='ART_MANIFEST.json']
            if len(names)!=1: raise ValueError('Expected exactly one ART_MANIFEST.json')
            manifest=names[0]; prefix=manifest[:-len('ART_MANIFEST.json')]; m=json.loads(z.read(manifest)); rows=m['assets']
            rows=sorted(rows,key=lambda a: a['role'] not in ('concepts','originals'))
            for a in rows:
                ref=a['role'] in ('concepts','originals')
                if not ref and not include_runtime: out['skipped']+=1; continue
                name=a['path']; pure=pathlib.PurePosixPath(name)
                if pure.is_absolute() or '..' in pure.parts: raise ValueError('Unsafe manifest path')
                try:
                    zi=z.getinfo(prefix+name)
                    if zi.file_size>MAX_BYTES: raise ValueError('Image byte limit')
                    key,new=self.register(z.read(zi),path.name+'!/'+name,'reference' if ref else 'candidate',expected=a['sha256'])
                    out[('references' if ref else 'candidates') if new else 'reused']+=1
                except Exception as exc: out['errors'].append({'path':name,'error':str(exc)})
        return out
    def resolve(self,short):
        matches=[k for k in self.data['assets'] if k.startswith(short.lower())]
        if len(matches)!=1: raise ValueError('Asset ID must uniquely match one record')
        return matches[0]
    def review(self,short,status,note):
        key=self.resolve(short); r=self.data['assets'][key]; before=r['status']
        allowed={'candidate':('verified','rejected'),'verified':('published','rejected'),'rejected':('candidate',),'published':()}
        if status not in allowed.get(before,()): raise ValueError('Invalid review transition')
        if not note.strip(): raise ValueError('A human review note is required')
        r['status']=status; self.event('review',asset=key,previous=before,status=status,note=note); self.save(); return r
    def verify(self):
        previous=None; rebuilt={}; assets=self.data['assets']
        for i,e in enumerate(self.data['events']):
            h=e['hash']; base={k:v for k,v in e.items() if k!='hash'}
            if e['seq']!=i or e['prev']!=previous or digest(base)!=h: raise ValueError('Event chain mismatch at '+str(i))
            previous=h; key=e['asset']; r=assets[key]
            if e['kind']=='observe':
                if key in rebuilt or digest(r['observation'])!=e['observation_sha256'] or key!=r['sha256']: raise ValueError('Observation mismatch')
                initial='reference' if r['role']=='reference' else 'candidate'; original=dict(r,status=initial)
                if digest(original)!=e['record']: raise ValueError('Asset record mismatch')
                rebuilt[key]=initial
                if r['role']=='candidate':
                    c=r['comparison']; cohort=[assets[k] for k in c['reference_ids']]
                    if not all(x['role']=='reference' for x in cohort) or not all(k in rebuilt for k in c['reference_ids']): raise ValueError('Reference chronology mismatch')
                    calc=compare(r['observation'],profile(sorted(cohort,key=lambda a:a['sha256'])))
                    if any(c[k]!=v for k,v in calc.items()): raise ValueError('Comparison replay mismatch')
            elif e['kind']=='review':
                allowed={'candidate':('verified','rejected'),'verified':('published','rejected'),'rejected':('candidate',),'published':()}
                if rebuilt.get(key)!=e['previous'] or e['status'] not in allowed.get(e['previous'],()) or not e['note'].strip(): raise ValueError('Review chronology mismatch')
                rebuilt[key]=e['status']
            else: raise ValueError('Unknown event')
        if rebuilt!={k:r['status'] for k,r in assets.items()}: raise ValueError('Asset state mismatch')
        return {'result':'PASS','assets':len(assets),'events':len(self.data['events']),'archive_sha256':digest(self.data)}
    def catalogue(self):
        p=profiles(self.data['assets']); counts=dict(collections.Counter(r['status'] for r in self.data['assets'].values()))
        return {'schema':'wabbit.visual.catalogue/1','build':BUILD,'style':self.data['style'],'profiles':p,'counts':counts,'assets':list(self.data['assets'].values()),'archive_sha256':digest(self.data),'provenance':'game-side pixel observations and authored style guidance; no native EIE proof claimed'}
    def export(self):
        self.verify(); c=self.catalogue(); atomic(self.root/'wvf_canon_catalogue.json',c); self.report(c); return {'catalogue':str(self.root/'wvf_canon_catalogue.json'),'report':str(self.root/'style_report.html'),'counts':c['counts']}
    def report(self,c):
        esc=lambda x:html.escape(str(x)); p=c['profiles']; parts=[]
        for name,row in [('All references',p['all']),*p['categories'].items()]:
            sw=''.join(f'<div class="sw"><i style="background:{esc(x["hex"])}"></i>{esc(x["hex"])}<small>{x["share"]:.1%}</small></div>' for x in row['palette'])
            parts.append(f'<section><h2>{esc(name)} · {row["references"]} references</h2><div class="palette">{sw}</div></section>')
        rules=''.join(f'<h3>{esc(k.title())}</h3><p>{esc(" · ".join(v))}</p>' for k,v in c['style']['authored_rules'].items())
        rows=''.join(f'<tr><td>{esc(a["source"].split("!/")[-1])}<small>{a["sha256"][:12]}</small></td><td>{esc(a["category"])}</td><td>{esc(a["status"])}</td><td>{a["observation"]["width"]}×{a["observation"]["height"]}</td><td>{a["observation"]["frames"]}</td><td>{a.get("comparison",{}).get("palette_distance","—")}</td></tr>' for a in c['assets'])
        doc='''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>WVF 01 · Style Memory</title><style>body{background:#191410;color:#f2dfb7;font:16px Georgia,serif;margin:0 auto;max-width:1050px;padding:22px}h1{font-size:clamp(28px,6vw,48px);margin:8px 0}h2{font-size:22px}h3{color:#e1ba77;margin-bottom:0}section{background:#251d17;border:1px solid #63492e;border-radius:10px;padding:16px;margin:14px 0}.palette{display:flex;flex-wrap:wrap;gap:10px}.sw{font:12px monospace;width:76px}.sw i{display:block;height:48px;border:1px solid #8b7353;border-radius:5px;margin-bottom:4px}small{display:block;color:#bdac91;margin-top:4px}table{border-collapse:collapse;width:100%;font-size:13px}td,th{padding:8px;text-align:left;border-bottom:1px solid #63492e}p{line-height:1.5}.scroll{overflow-x:auto}.tag{color:#e1ba77;letter-spacing:.12em;font-size:12px}</style><div class="tag">PATCHWORKWABBIT · VISUAL FOUNDRY · BUILD 01</div><h1>Ink &amp; Amber — Style Memory</h1>'''
        doc+=f'<p>{esc(c["counts"])}. Observations are measured colour and contrast proxies, not artistic judgement. Reference categories are authored tags.</p><section><h2>Canon design guidance</h2>{rules}</section>'+''.join(parts)+f'<section><h2>Observation ledger</h2><div class="scroll"><table><tr><th>Asset / ID</th><th>Category</th><th>Status</th><th>Size</th><th>Frames</th><th>Palette distance</th></tr>{rows}</table></div></section><p>Archive {esc(c["archive_sha256"])}</p></html>'
        (self.root/'style_report.html').write_text(doc,encoding='utf8')

def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument('--data',default=DEFAULT); s=p.add_subparsers(dest='command',required=True)
    for cmd in ('init','status','verify','export'): s.add_parser(cmd)
    z=s.add_parser('import-package'); z.add_argument('zip'); z.add_argument('--include-runtime',action='store_true')
    for cmd in ('reference','candidate'):
        x=s.add_parser(cmd); x.add_argument('image'); x.add_argument('--category')
    x=s.add_parser('review'); x.add_argument('asset'); x.add_argument('status',choices=['candidate','verified','rejected','published']); x.add_argument('--note',required=True)
    x=s.add_parser('show'); x.add_argument('asset')
    a=p.parse_args(); f=Foundry(a.data)
    if a.command=='import-package': r=f.import_package(a.zip,a.include_runtime)
    elif a.command in ('reference','candidate'):
        path=pathlib.Path(a.image); key,new=f.register(path.read_bytes(),path.name,a.command,a.category); r={'asset':key,'new':new,'record':f.data['assets'][key]}
    elif a.command=='review': r=f.review(a.asset,a.status,a.note)
    elif a.command=='show': r=f.data['assets'][f.resolve(a.asset)]
    elif a.command=='verify': r=f.verify()
    elif a.command=='export': r=f.export()
    else:
        c=f.catalogue(); r={'build':BUILD,'archive':str(f.path),'counts':c['counts'],'profiles':c['profiles']}
    print(json.dumps(r,indent=2,ensure_ascii=False)); return 1 if a.command=='import-package' and r['errors'] else 0
# ============================================================
# WVF 03 — Shape Grammar Core. Build 01 embedded above unchanged
# except entry dispatch. All shape seeds and evaluation rules are authored.
# ============================================================
import itertools, sys
STYLE_MAIN=main
GRAMMAR_BUILD='WVF 03 / v0.3.0 / Shape Grammar Core'
GRAMMAR_SCHEMA='wabbit.visual.shape-grammar/1'
FAMILIES=('wabbit','lantern','mushroom','tree','bridge')
ROLES=('observer','linework','painter','builder','verifier','archivist')
# Local coordinates, anchor at (0,0). Bounds are authored conservative envelopes.
# Child origin is joined to a named parent anchor. SVG paths are the initial alphabet.
def part(name,bounds,anchors,body):
    return {'name':name,'bounds':bounds,'anchors':anchors,'body':body}
PARTS={p['name']:p for p in [
part('coat',[-54,-51,54,73],{'head':[0,-44],'arm_l':[-35,-26],'arm_r':[35,-26],'leg_l':[-20,57],'leg_r':[20,57],'scarf':[0,-40]},'''<path d="M-27 -43 Q-43 -29 -42 9 L-51 58 Q-28 71 0 61 Q28 71 51 58 L42 9 Q43 -29 27 -43 Z" fill="{cloth}"/><path d="M-26 -34 L0 5 L26 -34 M0 5 L0 61 M-34 32 Q-17 41 -9 32 M34 32 Q17 41 9 32" fill="none" stroke="{ink}"/><path d="M-24 -18 L-9 2 L-14 19 L-31 12 Z" fill="{metal}"/><path d="M-27 -14 L-12 5 M-28 -7 L-16 9 M-29 0 L-21 12" stroke="{ink}" stroke-width="1"/><path d="M12 22 L33 26 L30 46 L10 42 Z" fill="{shadow}"/><path d="M13 25 L29 30 M12 30 L28 35 M11 35 L27 40" stroke="{paper}" opacity=".65" stroke-width="1"/><circle cy="13" r="3" fill="{gold}"/><circle cy="26" r="3" fill="{gold}"/><circle cy="39" r="3" fill="{gold}"/>'''),
part('head',[-57,-64,57,16],{'ear_l':[-23,-46],'ear_r':[23,-46]},'''<path d="M-45 -35 Q-41 -62 0 -60 Q41 -62 45 -35 Q56 -16 39 -1 Q20 14 0 7 Q-20 14 -39 -1 Q-56 -16 -45 -35 Z" fill="{paper}"/><path d="M-40 -36 Q-33 -49 -17 -49 M-44 -21 L-32 -12 M-43 -15 L-33 -6 M-40 -9 L-29 0 M34 -42 L41 -34 M31 -46 L39 -38" fill="none" stroke="{shadow}" stroke-width="1.3"/><path d="M0 -59 Q-5 -46 0 -35 M-6 -55 L4 -52 M-6 -48 L3 -45 M-5 -41 L3 -38" stroke="{shadow}" fill="none" stroke-width="1.3"/><ellipse cx="-17" cy="-26" rx="8" ry="10" fill="{ink}"/><ellipse cx="17" cy="-26" rx="8" ry="10" fill="{ink}"/><circle cx="-19" cy="-29" r="2" fill="{paper}" stroke="none"/><circle cx="15" cy="-29" r="2" fill="{paper}" stroke="none"/><path d="M-5 -13 Q0 -16 5 -13 L0 -8 Z M0 -8 V-3 M0 -3 Q-6 2 -10 -2 M0 -3 Q6 2 10 -2" fill="{ink}" stroke-width="1.5"/><path d="M-33 -12 l7 3 m-5 -6 l-2 6 M30 -11 l7 -3 m-4 0 l2 6" stroke="{shadow}" fill="none" stroke-width="1"/>'''),
part('ear',[-24,-81,24,8],{},'''<path d="M-10 5 Q-22 -26 -13 -58 Q-6 -79 5 -64 Q22 -42 10 4 Z" fill="{paper}"/><path d="M-5 -4 Q-12 -30 -7 -54 Q-4 -63 1 -55 Q11 -33 5 -4 Z" fill="{metal}" stroke-width="1.3"/><path d="M-10 -36 l6 7 m-7 1 l6 7 m-7 1 l6 7 M-11 -7 l20 0 M-7 -12 v9 M0 -12 v9 M7 -12 v9" fill="none" stroke="{shadow}" stroke-width="1"/>'''),
part('arm',[-41,-11,12,50],{'hand':[-28,36]},'''<path d="M-6 -5 Q-20 -9 -28 12 L-38 37 Q-29 47 -18 41 L4 13 Q10 0 -6 -5 Z" fill="{cloth}"/><path d="M-32 29 L-17 36 L-23 44 L-36 38 Z" fill="{metal}"/><path d="M-25 12 L-15 18 M-28 17 L-18 23 M-31 22 L-21 28" stroke="{paper}" opacity=".6" stroke-width="1"/><path d="M-35 40 Q-38 48 -28 48 Q-20 46 -20 40" fill="{paper}"/>'''),
part('boot',[-26,-9,19,52],{},'''<path d="M-13 -5 L12 -5 L10 24 Q17 34 13 44 Q-8 50 -21 40 Q-24 32 -13 26 Z" fill="{shadow}"/><path d="M-15 30 Q-2 35 11 28 M-20 40 Q-3 45 13 39 M-10 6 L9 6 M-10 13 L9 13 M-11 20 L9 20" fill="none" stroke="{gold}" stroke-width="1.4"/>'''),
part('scarf',[-42,-9,61,55],{},'''<path d="M-35 -7 Q0 5 35 -7 L39 9 Q5 22 -40 9 Z" fill="{accent}"/><path d="M22 9 Q39 23 59 42 L40 39 L42 53 Q26 35 12 13 Z" fill="{accent}"/><path d="M-31 1 Q0 12 27 1 M-28 7 Q0 18 25 7 M28 18 L45 37 M34 22 L49 39" fill="none" stroke="{paper}" opacity=".65" stroke-width="1.1"/>'''),
part('lantern_frame',[-46,-68,46,65],{'hook':[0,-63],'glass':[0,0]},'''<path d="M-40 -38 L0 -66 L40 -38 L31 -29 L31 46 L43 57 L-43 57 L-31 46 L-31 -29 Z" fill="{metal}"/><path d="M-36 -38 L36 -38 M-39 52 L39 52 M-40 59 L40 59 M-27 -46 L0 -60 L27 -46" stroke="{gold}" fill="none"/><path d="M-36 49 L-27 38 M-33 51 L-23 38 M25 38 L36 49 M20 39 L31 50" stroke="{ink}" stroke-width="1"/>'''),
part('lantern_glass',[-29,-29,29,45],{},'''<rect x="-28" y="-28" width="56" height="72" rx="4" fill="{gold}"/><path d="M-20 -23 L-20 39 M0 -26 V44 M20 -23 V39" stroke="{shadow}" fill="none" stroke-width="3"/><path d="M-11 31 Q-20 17 -4 1 Q0 14 8 -10 Q21 14 10 31 Z" fill="{paper}" stroke="{accent}"/><path d="M-23 -20 L-8 -25 M-23 -14 L-4 -22 M8 37 L24 29 M12 42 L24 35" stroke="{paper}" stroke-width="1.2"/>'''),
part('hook',[-20,-39,20,5],{},'''<path d="M0 0 V-7 Q-15 -8 -15 -20 Q-15 -34 0 -34 Q15 -34 15 -20 Q15 -11 8 -9" fill="none" stroke="{ink}" stroke-width="7"/><path d="M0 0 V-7 Q-15 -8 -15 -20 Q-15 -34 0 -34 Q15 -34 15 -20 Q15 -11 8 -9" fill="none" stroke="{gold}" stroke-width="3"/>'''),
part('mushroom_stem',[-40,-9,40,86],{'cap':[0,0]},'''<path d="M-15 -5 Q-10 20 -20 54 Q-38 84 0 83 Q38 84 20 54 Q10 20 15 -5 Z" fill="{paper}"/><path d="M-11 10 Q-5 36 -15 65 M-5 16 Q0 40 -9 72 M-18 57 l10 9 m-13 -2 l10 9 m22 -12 l8 -8" fill="none" stroke="{shadow}" stroke-width="1.3"/>'''),
part('mushroom_cap',[-85,-85,85,27],{},'''<path d="M-81 8 Q-70 -16 -49 -39 Q-9 -83 29 -57 Q65 -43 81 8 Q50 24 0 20 Q-50 24 -81 8 Z" fill="{accent}"/><path d="M-79 8 Q0 -9 79 8 Q51 25 0 20 Q-51 25 -79 8 Z" fill="{metal}"/><path d="M-65 9 L-25 17 M-45 4 L-15 19 M-20 2 L-5 19 M20 2 L5 19 M45 4 L15 19 M65 9 L25 17" fill="none" stroke="{ink}" stroke-width="1"/><g fill="{paper}" stroke-width="1"><ellipse cx="-42" cy="-23" rx="10" ry="6"/><ellipse cx="0" cy="-42" rx="12" ry="7"/><ellipse cx="36" cy="-25" rx="9" ry="6"/><ellipse cx="-14" cy="-15" rx="7" ry="4"/></g><path d="M-67 -2 l13 -17 m-8 20 l14 -19 M53 -16 l12 17 m-6 -19 l12 18" stroke="{paper}" stroke-width="1" fill="none"/>'''),
part('trunk',[-59,-11,59,126],{'crown':[0,0]},'''<path d="M-18 -8 L23 -8 Q11 37 22 81 L56 120 L17 111 L0 124 L-14 111 L-55 120 L-23 84 Q-11 37 -18 -8 Z" fill="{metal}"/><path d="M-12 4 Q6 34 -9 76 L-26 108 M12 1 Q-5 39 9 78 L26 108 M-2 28 Q15 42 0 55 Q-12 44 -2 28 Z M-1 34 Q6 43 0 48" fill="none" stroke="{shadow}" stroke-width="2"/><path d="M-21 72 l12 10 m-16 -3 l12 10 m-17 -3 l12 10 m29 -13 l12 -9 m-9 16 l13 -9" stroke="{ink}" stroke-width="1"/>'''),
part('crown',[-106,-108,106,38],{},'''<path d="M-89 -3 Q-100 -33 -71 -48 Q-79 -77 -43 -77 Q-18 -106 9 -87 Q42 -105 55 -75 Q85 -78 83 -46 Q104 -25 87 -1 Q67 23 34 12 Q0 36 -30 13 Q-62 29 -89 -3 Z" fill="{cloth}"/><path d="M-63 -16 Q-35 -57 -10 -22 Q4 -64 34 -29 Q53 -63 72 -24 M-48 -61 Q-18 -85 0 -62 Q24 -85 45 -59" stroke="{gold}" fill="none" stroke-width="1.7"/><path d="M-71 -21 l15 -14 m-11 20 l15 -14 m-10 19 l15 -14 m88 -17 l14 14 m-19 -10 l14 14 m-20 -10 l14 14" stroke="{paper}" fill="none" opacity=".7" stroke-width="1.1"/><circle cx="-38" cy="-40" r="4" fill="{gold}"/><circle cx="23" cy="-62" r="4" fill="{gold}"/><circle cx="50" cy="-12" r="4" fill="{gold}"/>'''),
part('bridge_deck',[-124,-77,124,65],{'rail_l':[-102,-7],'rail_r':[102,-7]},'''<path d="M-121 38 Q0 -75 121 38 L121 56 Q0 -36 -121 56 Z" fill="{metal}"/><path d="M-120 39 Q0 -75 120 39 M-120 56 Q0 -36 120 56" fill="none" stroke="{ink}" stroke-width="3"/><path d="M-96 20 L-96 39 M-72 3 L-72 26 M-48 -8 L-48 15 M-24 -15 L-24 9 M0 -18 L0 7 M24 -15 L24 9 M48 -8 L48 15 M72 3 L72 26 M96 20 L96 39" stroke="{shadow}"/><path d="M-88 41 L-78 32 M-64 30 L-54 21 M-40 21 L-30 12 M30 12 L40 21 M54 21 L64 30 M78 32 L88 41" stroke="{paper}" stroke-width="1"/>'''),
part('bridge_post',[-11,-44,11,43],{},'''<path d="M-8 39 L-7 -34 L0 -42 L7 -34 L8 39 Z" fill="{shadow}"/><circle cy="-28" r="5" fill="{gold}"/><path d="M-4 -18 L4 -18 M-4 -12 L4 -12 M-4 15 L4 15 M-4 21 L4 21" stroke="{gold}" stroke-width="1.2"/>''')]}
# Rigs are authored connection templates. Exploration changes proportions, colour and mirrored geometry.
RIGS={
'wabbit': [('coat',None,None,1),('boot',0,'leg_l',1),('boot',0,'leg_r',-1),('arm',0,'arm_l',1),('arm',0,'arm_r',-1),('head',0,'head',1),('ear',5,'ear_l',1),('ear',5,'ear_r',-1),('scarf',0,'scarf',1)],
'lantern':[('lantern_frame',None,None,1),('hook',0,'hook',1),('lantern_glass',0,'glass',1)],
'mushroom':[('mushroom_stem',None,None,1),('mushroom_cap',0,'cap',1)],
 'tree':[('trunk',None,None,1),('crown',0,'crown',1)],
 'bridge':[('bridge_deck',None,None,1),('bridge_post',0,'rail_l',1),('bridge_post',0,'rail_r',-1)]}
ROOTS={'wabbit':(160,177),'lantern':(160,171),'mushroom':(160,147),'tree':(160,155),'bridge':(160,160)}
# Explicit bounded exploration grid; each family sees every combination before any repeat.
VARIANTS=list(itertools.product((.86,1.,1.08),(.88,1.,1.12),(0,1,2),(False,True)))
FALLBACK=['#191410','#483024','#705050','#907050','#b09070','#d0b090','#f2dfb7']
def palette_for(style,family,variant):
    category='character' if family=='wabbit' else 'prop' if family=='lantern' else 'world'
    cohort=style['profiles']['categories'].get(category,style['profiles']['all'])
    colors=[x['hex'] for x in cohort['palette']]
    colors=sorted(set(colors or FALLBACK),key=lambda h:(lum(color(h)),h))
    if len(colors)<4: colors=FALLBACK[:]
    n=len(colors); v=variant%3
    return {'ink':colors[0], 'shadow':colors[1], 'cloth':colors[min(n-2,2+v)],'metal':colors[min(n-2,n//2+v-1)],'paper':colors[-1], 'gold': '#e1ba77', 'accent': ['#84454d','#51458b','#47645e'][v]}, {'category':category,'references':cohort['references'],'source':'measured palette plus authored gold/accent roles' if cohort['references'] else 'authored fallback; no references'}

def recipe(family,index,style):
    scale,detail,v,mirror=VARIANTS[index]
    pal,source=palette_for(style,family,v); nodes=[]
    for i,(kind,parent,anchor,flip) in enumerate(RIGS[family]):
        p=PARTS[kind]; size=scale if parent is None else detail if kind in ('ear','mushroom_cap','crown','scarf','hook') else 1.
        if parent is None: x,y=ROOTS[family]; sx=size*(-1 if mirror else 1); sy=size
        else:
            par=nodes[parent]; ax,ay=PARTS[par['kind']]['anchors'][anchor]; x=par['x']+ax*par['sx']; y=par['y']+ay*par['sy']; sx=par['sx']*size*flip; sy=par['sy']*size
        nodes.append({'id':i,'kind':kind,'component':digest(p),'parent':parent,'anchor':anchor,'x':round(x,5),'y':round(y,5),'sx':round(sx,5),'sy':round(sy,5)})
    return {'family':family,'variant':index,'palette':pal,'palette_source':source,'nodes':nodes,'style_archive':style['archive_sha256'],'grammar':GRAMMAR_ID}
GRAMMAR_ID=digest({'parts':PARTS,'rigs':RIGS,'roots':ROOTS,'variants':VARIANTS})

def check_recipe(r):
    issues=[]; allbounds=[]; nodes=r['nodes']
    if len(nodes)!=len(RIGS[r['family']]): issues.append('node count')
    for i,n in enumerate(nodes):
        p=PARTS[n['kind']]; a,b,c,d=p['bounds']; xx=[n['x']+a*n['sx'],n['x']+c*n['sx']]; yy=[n['y']+b*n['sy'],n['y']+d*n['sy']]; box=[min(xx),min(yy),max(xx),max(yy)]; allbounds.append(box)
        if min(box[:2])<3 or max(box[2:])>317: issues.append('canvas envelope:'+str(i))
        if n['component']!=digest(p): issues.append('component hash:'+str(i))
        if n['parent'] is not None:
            par=nodes[n['parent']]; ax,ay=PARTS[par['kind']]['anchors'][n['anchor']]
            if abs(n['x']-(par['x']+ax*par['sx']))>0.001 or abs(n['y']-(par['y']+ay*par['sy']))>0.001: issues.append('joint:'+str(i))
    # Local envelopes are conservative design checks, not semantic image recognition.
    overall=[min(b[0] for b in allbounds),min(b[1] for b in allbounds),max(b[2] for b in allbounds),max(b[3] for b in allbounds)]
    contrast=round(abs(lum(color(r['palette']['paper']))-lum(color(r['palette']['ink']))),3)
    if contrast<45: issues.append('ink/paper contrast proxy')
    return {'pass':not issues,'issues':issues,'bounds':[round(x,3) for x in overall],'connections':len(nodes)-1,'contrast_proxy':contrast,'assessment':'authored envelopes, joints and colour contrast; not aesthetic approval'}

def render(r):
    # Rear limbs and ears before the overlapping body/head. Anchor list remains in dependency order.
    order=[1,2,3,4,0,6,7,5,8] if r['family']=='wabbit' else list(range(len(r['nodes'])))
    out=['<svg xmlns="http://www.w3.org/2000/svg" width="320" height="320" viewBox="0 0 320 320" role="img">',f'<title>{r["family"]} grammar candidate {r["variant"]}</title>']
    for i in order:
        n=r['nodes'][i]; p=PARTS[n['kind']]; body=p['body'].format(**r['palette']); out.append(f'<g id="part{i}" transform="translate({n["x"]} {n["y"]}) scale({n["sx"]} {n["sy"]})" stroke="{r["palette"]["ink"]}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">{body}</g>')
    return ''.join(out)+'</svg>'

def filewrite(path,data):
    path=pathlib.Path(path); path.parent.mkdir(parents=True,exist_ok=True); fd,tmp=tempfile.mkstemp(dir=path.parent,prefix='.wvf-')
    try:
        with os.fdopen(fd,'wb') as f: f.write(data); f.flush(); os.fsync(f.fileno())
        os.replace(tmp,path)
    finally:
        if os.path.exists(tmp): os.unlink(tmp)

class ShapeFoundry:
    def __init__(self,root='wvf03_data',style_root=None):
        self.root=pathlib.Path(root); self.path=self.root/'shape_archive.json'
        if style_root is not None and not (pathlib.Path(style_root)/'wvf_style_memory.json').is_file(): raise ValueError('Style archive does not exist; use a valid WVF 01 folder or omit --style-data for fallback')
        if self.path.exists():
            obj=json.loads(self.path.read_text()); self.data=obj['data'];
            if obj['sha256']!=digest(self.data): raise ValueError('Grammar archive checksum mismatch')
            self.verify()
            if style_root is not None and Foundry(style_root).catalogue()['archive_sha256']!=self.data['style']['archive_sha256']: raise ValueError('Style snapshot differs; create a new grammar archive to preserve replay')
        else:
            base=Foundry(style_root if style_root is not None else self.root/'style_memory').catalogue()
            self.data={'schema':GRAMMAR_SCHEMA,'grammar':GRAMMAR_ID,'style':{k:base[k] for k in ('archive_sha256','profiles','style')},'events':[],'recipes':{},'cursor':0}; self.save()
    def save(self): atomic(self.path,{'sha256':digest(self.data),'data':self.data})
    def add_event(self,kind,**kw):
        es=self.data['events']; e={'kind':kind,'seq':len(es),'prev':es[-1]['hash'] if es else None,**kw}; e['hash']=digest(e); es.append(e)
    def explore(self,n):
        if not 0<=n<=len(FAMILIES)*len(VARIANTS): raise ValueError('invalid exploration budget')
        made=[]
        for _ in range(n):
            cursor=self.data['cursor']; total=len(FAMILIES)*len(VARIANTS)
            if cursor>=total: break
            family=FAMILIES[cursor%len(FAMILIES)]; ix=cursor//len(FAMILIES); r=recipe(family,ix,self.data['style']); key=digest(r); assessment=check_recipe(r); svg=render(r); row={'recipe':r,'assessment':assessment,'svg_sha256':digest(svg.encode()),'state':'candidate' if assessment['pass'] else 'structural_reject','roles':list(ROLES),'parent_recipe':None}
            if ix: row['parent_recipe']=digest(recipe(family,ix-1,self.data['style']))
            self.data['recipes'][key]=row; self.data['cursor']+=1; self.add_event('trial',id=key,record=digest(row)); made.append(key)
        self.save(); return {'new_trials':len(made),'ids':made,**self.status()}
    def status(self):
        rows=self.data['recipes']; counts=collections.Counter(r['state'] for r in rows.values()); parts=collections.Counter(n['component'] for r in rows.values() if r['assessment']['pass'] for n in r['recipe']['nodes']); links=sum(r['assessment']['connections'] for r in rows.values() if r['assessment']['pass']);
        return {'build':GRAMMAR_BUILD,'cursor':self.data['cursor'],'total_alternatives':len(FAMILIES)*len(VARIANTS),'counts':dict(counts),'unique_components':len(parts),'component_instances':sum(parts.values()),'repeated_component_uses':sum(max(0,n-1) for n in parts.values()),'checked_candidate_joints':links,'style_references':self.data['style']['profiles']['all']['references'],'archive':str(self.path)}
    def review(self,short,state,note):
        keys=[k for k in self.data['recipes'] if k.startswith(short)];
        if len(keys)!=1: raise ValueError('Recipe ID must be unique')
        k=keys[0]; row=self.data['recipes'][k]; old=row['state']; allowed={'candidate':('verified','rejected'),'verified':('published','rejected'),'rejected':('candidate',)}
        if state not in allowed.get(old,()) or not note.strip(): raise ValueError('Invalid review or empty note')
        row['state']=state; self.add_event('review',id=k,previous=old,state=state,note=note); self.save(); return {'id':k,'state':state}
    def verify(self):
        d=self.data
        if d['schema']!=GRAMMAR_SCHEMA or d['grammar']!=GRAMMAR_ID: raise ValueError('Grammar identity mismatch')
        prev=None; states={}; trials=0
        for i,e in enumerate(d['events']):
            if e['seq']!=i or e['prev']!=prev or digest({k:v for k,v in e.items() if k!='hash'})!=e['hash']: raise ValueError('Grammar event chain mismatch')
            prev=e['hash']; key=e['id']; row=d['recipes'][key]
            if e['kind']=='trial':
                r=recipe(FAMILIES[trials%len(FAMILIES)],trials//len(FAMILIES),d['style']); a=check_recipe(r); state='candidate' if a['pass'] else 'structural_reject'
                if key in states or key!=digest(r) or r!=row['recipe'] or a!=row['assessment'] or digest(render(r).encode())!=row['svg_sha256'] or digest(dict(row,state=state))!=e['record']: raise ValueError('Grammar trial replay mismatch')
                parent=row['parent_recipe']; ix=r['variant']; expected=digest(recipe(r['family'],ix-1,d['style'])) if ix else None
                if parent!=expected or row['roles']!=list(ROLES): raise ValueError('Grammar provenance mismatch')
                if parent is not None and parent not in states: raise ValueError('Missing predecessor')
                states[key]=state; trials+=1
            elif e['kind']=='review':
                allowed={'candidate':('verified','rejected'),'verified':('published','rejected'),'rejected':('candidate',)}
                if states.get(key)!=e['previous'] or e['state'] not in allowed.get(e['previous'],()) or not e['note'].strip(): raise ValueError('Review replay mismatch')
                states[key]=e['state']
            else: raise ValueError('Unknown grammar event')
        if trials!=d['cursor'] or states!={k:r['state'] for k,r in d['recipes'].items()}: raise ValueError('Grammar state mismatch')
        return {'result':'PASS','trials':trials,'events':len(d['events']),'archive_sha256':digest(d)}
    def export(self,png=False):
        self.verify(); out=self.root/'exports'; out.mkdir(parents=True,exist_ok=True); entries=[]; htmlcards=[]
        if png:
            try: import cairosvg
            except ImportError: raise RuntimeError('PNG export optionally requires CairoSVG and native Cairo. SVG needs no dependencies.')
        for k,row in self.data['recipes'].items():
            r=row['recipe']; name=f'{r["family"]}_{r["variant"]:02d}_{k[:10]}'; folder='published' if row['state']=='published' else 'candidates'; rel=f'{folder}/{name}.svg'; svg=render(r).encode(); filewrite(out/rel,svg); entry={'id':k,'family':r['family'],'variant':r['variant'],'state':row['state'],'svg':rel,'sha256':digest(svg),'anchors':r['nodes'],'assessment':row['assessment'],'parent_recipe':row['parent_recipe']}
            if png:
                raster=cairosvg.svg2png(bytestring=svg); path=f'{folder}/{name}.png'; filewrite(out/path,raster); entry.update(png=path,png_sha256=digest(raster))
            entries.append(entry)
            htmlcards.append(f'<article><img src="{rel}" alt="{r["family"]} candidate"><h2>{r["family"].title()} {r["variant"]:02d}</h2><p>{row["state"]} · {len(r["nodes"])} parts · {row["assessment"]["connections"]} joints</p><code>{k[:12]}</code></article>')
        # Only current explicitly published entries may be consumed by the game.
        atomic(out/'manifest.json',{'schema':'wabbit.visual.shape-export/1','build':GRAMMAR_BUILD,'archive_sha256':digest(self.data),'entries':entries,'publication_note':'Only state=published is game-approved; old files are retained.'})
        atomic(out/'components.json',{'grammar':GRAMMAR_ID,'components':{digest(p):p for p in PARTS.values()},'authored':True})
        atomic(out/'recipes.json',self.data['recipes'])
        report='''<!doctype html><html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>WVF 03 Shape Grammar</title><style>body{margin:auto;max-width:1200px;padding:20px;background:#1c1713;color:#f0d5a8;font:16px Georgia,serif}h1{font-size:clamp(28px,5vw,48px)}.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:14px}article{border:1px solid #806345;border-radius:10px;background:#30271f;padding:12px}img{width:100%;background:radial-gradient(#b99d79,#6b5440);border-radius:6px}h2{font-size:20px;margin:8px 0}p{line-height:1.5}code{color:#d8aa75}</style><h1>Wabbit Visual Foundry · Shape Grammar</h1><p>Procedural drawing candidates. Authored shape vocabulary, measured reference palettes, replayable geometry. Human approval required before game publication.</p><div class="grid">'''+''.join(htmlcards)+'</div></html>'
        filewrite(out/'gallery.html',report.encode()); return {'exports':len(entries),'gallery':str(out/'gallery.html'),'manifest':str(out/'manifest.json')}

def grammar_main():
    if len(sys.argv)>1 and sys.argv[1]=='style':
        del sys.argv[1]; return STYLE_MAIN()
    p=argparse.ArgumentParser(description=GRAMMAR_BUILD); p.add_argument('--data',default='wvf03_data'); p.add_argument('--style-data',help='Existing WVF 01 archive folder; used only as a read-only style snapshot'); s=p.add_subparsers(dest='command',required=True)
    for cmd in ('init','status','verify'): s.add_parser(cmd)
    a=s.add_parser('explore'); a.add_argument('count',type=int,nargs='?',default=15)
    a=s.add_parser('export'); a.add_argument('--png',action='store_true')
    a=s.add_parser('review'); a.add_argument('id'); a.add_argument('state',choices=['candidate','verified','rejected','published']); a.add_argument('--note',required=True)
    args=p.parse_args(); f=ShapeFoundry(args.data,args.style_data)
    if args.command=='explore': result=f.explore(args.count)
    elif args.command=='verify': result=f.verify()
    elif args.command=='export': result=f.export(args.png)
    elif args.command=='review': result=f.review(args.id,args.state,args.note)
    else: result=f.status()
    print(json.dumps(result,indent=2,ensure_ascii=False)); return 0
# ============================================================
# WVF 04 — Sprite Constructor. Previous engines retained above.
# Authored rig and pose alphabet; deterministic exploration, not native EIE.
# ============================================================
SPRITE_BUILD='WVF 04 / v0.4.0 / Sprite Constructor'
SPRITE_SCHEMA='wabbit.visual.sprite/1'
CELL=384
FAMILY_NAMES=('Patchwork','Counter','Nexus','Tangent','Da Vinci','Dreamwalker')
JOINTS=('coat','boot_l','boot_r','arm_l','arm_r','head','ear_l','ear_r','scarf')
POSES={
'idle': ({'ear_l':-5,'ear_r':5},0),
'walk_a': ({'boot_l':-22,'boot_r':22,'arm_l':25,'arm_r':-25,'head':-4,'scarf':-12},-3),
'walk_b': ({'boot_l':22,'boot_r':-22,'arm_l':-25,'arm_r':25,'head':4,'scarf':-12},-3),
'cast': ({'arm_l':105,'arm_r':-32,'head':-8,'ear_l':-12,'scarf':18},-5),
'inspect': ({'head':12,'arm_l':45,'arm_r':-45,'ear_l':15,'ear_r':-12},5),
'recall': ({'arm_l':75,'arm_r':-75,'head':-9,'ear_l':-15,'ear_r':15},0),
'build': ({'arm_l':58,'arm_r':-58,'head':9,'scarf':-8},5),
'jump': ({'boot_l':-34,'boot_r':34,'arm_l':55,'arm_r':-55,'ear_l':14,'ear_r':-14,'scarf':25},-22),
'guard': ({'arm_l':35,'arm_r':-75,'boot_l':-14,'boot_r':14,'head':-7},4),
'cheer': ({'arm_l':125,'arm_r':-125,'ear_l':-16,'ear_r':16,'head':-5,'scarf':15},-5)}
# Stable role badges, independently authored, attached to existing joints.
BADGES={
'Patchwork': ('coat',[-12,0,12,26],'<path d="M-9 4 L9 4 L9 20 L-9 20 Z" fill="{metal}"/><path d="M-6 7 L6 17 M6 7 L-6 17" stroke="{ink}" stroke-width="1.4"/>'),
'Counter': ('head',[-42,-48,43,-11],'<path d="M-39 -40 Q0 -50 39 -40 L39 -33 Q0 -42 -39 -33 Z" fill="{metal}"/><path d="M-26 -43 V-35 M-13 -45 V-37 M0 -46 V-38 M13 -45 V-37 M26 -43 V-35" stroke="{gold}" stroke-width="2"/>'),
'Nexus': ('coat',[-17,1,17,36],'<path d="M0 4 L14 17 L0 30 L-14 17 Z" fill="{metal}"/><path d="M0 4 V30 M-14 17 H14" stroke="{gold}"/><circle cy="17" r="5" fill="{accent}"/>'),
'Tangent': ('head',[-43,-47,44,-26],'<path d="M-40 -38 Q0 -51 42 -39 L41 -31 Q0 -42 -40 -30 Z" fill="{accent}"/><path d="M25 -42 l10 6 -12 4" stroke="{gold}" fill="none"/>'),
'Da Vinci': ('head',[-40,-42,40,-9],'<path d="M-38 -27 H38" stroke="{metal}" stroke-width="8"/><circle cx="-17" cy="-26" r="13" fill="{metal}"/><circle cx="17" cy="-26" r="13" fill="{metal}"/><circle cx="-17" cy="-26" r="8" fill="{accent}"/><circle cx="17" cy="-26" r="8" fill="{accent}"/><path d="M-22 -30 l5 -4 M12 -30 l5 -4" stroke="{paper}" stroke-width="2"/>'),
'Dreamwalker': ('head',[-45,-63,45,-29],'<path d="M-43 -37 Q-24 -66 0 -57 Q24 -66 43 -37 Q0 -48 -43 -37 Z" fill="{accent}"/><path d="M0 -58 Q-8 -48 3 -43 Q-10 -43 -10 -51 Q-8 -58 0 -58 Z" fill="{gold}"/>')}
DRAW_ORDER=(1,2,3,4,0,6,7,5,8,9)
SPRITE_ID=digest({'grammar':GRAMMAR_ID,'poses':POSES,'badges':BADGES,'order':DRAW_ORDER,'cell':CELL,'families':FAMILY_NAMES})
def mat_mul(a,b):
    x,y,z,w,u,v=a; A,B,C,D,E,F=b
    return (x*A+z*B,y*A+w*B,x*C+z*D,y*C+w*D,x*E+z*F+u,y*E+w*F+v)
def translate(x,y): return (1,0,0,1,x,y)
def scale_mat(x,y): return (x,0,0,y,0,0)
def rotation(deg):
    t=math.radians(deg); c=math.cos(t); s=math.sin(t); return (c,s,-s,c,0,0)
def point(m,x,y): return (m[0]*x+m[2]*y+m[4],m[1]*x+m[3]*y+m[5])
def cleanmat(m): return [round(x,8)+0.0 for x in m]
def default_style():
    empty=profiles({}); return {'archive_sha256':None,'profiles':empty,'style':STYLE}
def source_bases(shape_root=None):
    if shape_root is None:
        style=default_style(); rows=[recipe('wabbit',i,style) for i in range(len(VARIANTS))]; return [r for r in rows if check_recipe(r)['pass'] and r['nodes'][0]['sx']>0],None
    path=pathlib.Path(shape_root)/'shape_archive.json'
    if not path.is_file(): raise ValueError('Expected a WVF 03 shape_archive.json')
    f=ShapeFoundry(shape_root); f.verify(); rows=[v['recipe'] for v in f.data['recipes'].values() if v['recipe']['family']=='wabbit' and v['assessment']['pass'] and v['recipe']['nodes'][0]['sx']>0]
    if not rows: raise ValueError('No accepted forward-facing Wabbit base in shape archive')
    return sorted(rows,key=lambda r:r['variant']),digest(f.data)
def identity(family,seed,bases):
    key=digest({'family':family,'seed':seed}); i=FAMILY_NAMES.index(family); base=bases[(int(key[:8],16)+i)%len(bases)]
    palette=dict(base['palette']); palette['accent']=['#84454d','#9b683d','#47645e','#51558b','#805b40','#65518b'][i]
    return {'id':key,'family':family,'seed':seed,'base':digest(base),'palette':palette,'badge':digest(BADGES[family]),'source':'game-side stable identity; not a native EIE identity'}
def pose_recipe(who,base,pose,facing,overrides=None):
    angles,dy=POSES[pose]; angles=dict(angles); angles.update(overrides or {})
    if any(k not in JOINTS or not isinstance(v,(int,float)) or not math.isfinite(v) or abs(v)>150 for k,v in angles.items()): raise ValueError('Invalid joint angle; use named joints and -150..150 degrees')
    nodes=[]; transforms=[]; source=base['nodes']; root=source[0]
    for i,n in enumerate(source):
        parent=n['parent']; angle=angles.get(JOINTS[i],0)
        if parent is None:
            local=mat_mul(translate(root['x']+32,root['y']+32+dy),mat_mul(rotation(angle),scale_mat(root['sx'],root['sy'])))
            world=local
        else:
            par=source[parent]; ax,ay=PARTS[par['kind']]['anchors'][n['anchor']]; local=mat_mul(translate(ax,ay),mat_mul(rotation(angle),scale_mat(n['sx']/par['sx'],n['sy']/par['sy']))); world=mat_mul(transforms[parent],local)
        transforms.append(world); nodes.append({'name':JOINTS[i],'kind':n['kind'],'parent':parent,'anchor':n['anchor'],'component':n['component'],'angle':angle,'local':cleanmat(local),'world':cleanmat(world)})
    par=JOINTS.index(BADGES[who['family']][0]); transforms.append(transforms[par]); nodes.append({'name':'badge','kind':'badge','parent':par,'anchor':'origin','component':who['badge'],'angle':0,'local':cleanmat((1,0,0,1,0,0)),'world':cleanmat(transforms[par])})
    if facing=='left':
        mirror=(-1,0,0,1,CELL,0)
        for n in nodes: n['world']=cleanmat(mat_mul(mirror,n['world']))
    return {'identity':who['id'],'family':who['family'],'base':who['base'],'palette':who['palette'],'pose':pose,'facing':facing,'overrides':dict(overrides or {}),'nodes':nodes,'pivot':[CELL//2,209],'schema':SPRITE_ID}
def sprite_assess(r):
    issues=[]; bounds=[]; nodes=r['nodes']
    for i,n in enumerate(nodes):
        b=BADGES[r['family']][1] if n['kind']=='badge' else PARTS[n['kind']]['bounds']; a,c,d,e=b
        pts=[point(n['world'],x,y) for x in (a,d) for y in (c,e)]; box=[min(p[0] for p in pts),min(p[1] for p in pts),max(p[0] for p in pts),max(p[1] for p in pts)]; bounds.append(box)
        if min(box[:2])<3 or max(box[2:])>CELL-3: issues.append('canvas:'+n['name'])
        if n['parent'] is not None:
            p=nodes[n['parent']]; anchor=(0,0) if n['kind']=='badge' else PARTS[p['kind']]['anchors'][n['anchor']]; x,y=point(p['world'],*anchor); u,v=point(n['world'],0,0)
            if max(abs(x-u),abs(y-v))>0.001: issues.append('joint:'+n['name'])
    return {'pass':not issues,'issues':issues,'joints':len(nodes)-1,'bounds':[round(min(b[0] for b in bounds),4),round(min(b[1] for b in bounds),4),round(max(b[2] for b in bounds),4),round(max(b[3] for b in bounds),4)],'note':'Conservative transformed envelopes and anchor coincidence, not aesthetic verification'}
def sprite_body(r,only=None):
    out=[]
    for i in DRAW_ORDER:
        n=r['nodes'][i]
        if only is not None and only!=n['name']: continue
        body=BADGES[r['family']][2] if n['kind']=='badge' else PARTS[n['kind']]['body']; mat=' '.join(str(v) for v in n['world']); out.append(f'<g transform="matrix({mat})" stroke="{r["palette"]["ink"]}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">{body.format(**r["palette"])}</g>')
    return ''.join(out)
def sprite_svg(r,only=None): return f'<svg xmlns="http://www.w3.org/2000/svg" width="{CELL}" height="{CELL}" viewBox="0 0 {CELL} {CELL}">{sprite_body(r,only)}</svg>'
class SpriteFoundry:
    def __init__(self,root='wvf04_data',shape_root=None,seed=None):
        self.root=pathlib.Path(root); self.path=self.root/'sprite_archive.json'
        if self.path.exists():
            obj=json.loads(self.path.read_text()); self.data=obj['data']
            if obj['sha256']!=digest(self.data): raise ValueError('Sprite archive checksum mismatch')
            self.verify()
            if seed is not None and seed!=self.data['seed']: raise ValueError('Seed differs; use a new archive')
            if shape_root is not None and source_bases(shape_root)[1]!=self.data['source_archive']: raise ValueError('Shape snapshot differs; use a new archive')
        else:
            bases,source=source_bases(shape_root); seed='wonderland-01' if seed is None else seed
            self.data={'schema':SPRITE_SCHEMA,'engine':SPRITE_ID,'seed':seed,'source_archive':source,'bases':{digest(r):r for r in bases},'base_order':[digest(r) for r in bases],'identities':{},'rows':{},'events':[],'cursor':0}; self.data['identities']={name:identity(name,seed,bases) for name in FAMILY_NAMES}; self.save()
    def save(self): atomic(self.path,{'data':self.data,'sha256':digest(self.data)})
    def event(self,kind,**kw):
        es=self.data['events']; e={'seq':len(es),'prev':es[-1]['hash'] if es else None,'kind':kind,**kw}; e['hash']=digest(e); es.append(e)
    def make(self,family,pose,facing,overrides=None):
        who=self.data['identities'][family]; r=pose_recipe(who,self.data['bases'][who['base']],pose,facing,overrides); a=sprite_assess(r); return {'recipe':r,'assessment':a,'svg_sha256':digest(sprite_svg(r).encode()),'state':'candidate' if a['pass'] else 'structural_reject'}
    def add(self,family,pose,facing,overrides=None,scheduled=False):
        row=self.make(family,pose,facing,overrides); k=digest(row['recipe']); fresh=k not in self.data['rows']
        if fresh: self.data['rows'][k]=row; self.event('trial',id=k,record=digest(row),scheduled=scheduled)
        elif scheduled: self.event('recall',id=k,scheduled=True)
        if scheduled: self.data['cursor']+=1
        return k,fresh
    def explore(self,n):
        if not 0<=n<=120: raise ValueError('Exploration budget 0..120')
        made=0; tried=0
        for _ in range(n):
            i=self.data['cursor']; total=len(FAMILY_NAMES)*len(POSES)*2
            if i>=total: break
            f,p,d=self.frontier(i); _,fresh=self.add(f,p,d,scheduled=True); made+=fresh; tried+=1
        self.save(); return {'new_trials':made,'scheduled_trials':tried,**self.status()}
    @staticmethod
    def frontier(i): return FAMILY_NAMES[i%len(FAMILY_NAMES)],list(POSES)[(i//len(FAMILY_NAMES))%len(POSES)],('right','left')[i//(len(FAMILY_NAMES)*len(POSES))]
    def custom(self,family,pose,facing,overrides):
        k,fresh=self.add(family,pose,facing,overrides); self.save(); return {'id':k,'new':fresh,'assessment':self.data['rows'][k]['assessment']}
    def review(self,short,state,note):
        ids=[k for k in self.data['rows'] if k.startswith(short)]
        if len(ids)!=1: raise ValueError('Use a unique sprite ID')
        k=ids[0]; row=self.data['rows'][k]; old=row['state']; allowed={'candidate':('verified','rejected'),'verified':('published','rejected'),'published':('rejected',),'rejected':('candidate',)}
        if state not in allowed.get(old,()) or not note.strip(): raise ValueError('Invalid review or empty note')
        row['state']=state; self.event('review',id=k,previous=old,state=state,note=note); self.save(); return {'id':k,'state':state}
    def status(self):
        rows=self.data['rows']; return {'build':SPRITE_BUILD,'identities':len(self.data['identities']),'poses':len(POSES),'cursor':self.data['cursor'],'frontier':len(FAMILY_NAMES)*len(POSES)*2,'counts':dict(collections.Counter(r['state'] for r in rows.values())),'joint_checks':sum(r['assessment']['joints'] for r in rows.values()),'component_instances':sum(len(r['recipe']['nodes']) for r in rows.values()),'unique_components':len({n['component'] for r in rows.values() for n in r['recipe']['nodes']}),'style_references':next(iter(self.data['bases'].values()))['palette_source']['references'],'source_archive':self.data['source_archive'],'archive':str(self.path)}
    def verify(self):
        d=self.data
        if d['schema']!=SPRITE_SCHEMA or d['engine']!=SPRITE_ID: raise ValueError('Sprite engine mismatch')
        if set(d['base_order'])!=set(d['bases']) or len(d['base_order'])!=len(d['bases']): raise ValueError('Base order mismatch')
        bases=[d['bases'][k] for k in d['base_order']]
        if any(digest(r)!=k or r['family']!='wabbit' or r['grammar']!=GRAMMAR_ID or not check_recipe(r)['pass'] for k,r in d['bases'].items()): raise ValueError('Shape base mismatch')
        if d['identities']!={f:identity(f,d['seed'],bases) for f in FAMILY_NAMES}: raise ValueError('Identity mismatch')
        prev=None; states={}; cursor=0
        for i,e in enumerate(d['events']):
            if e['seq']!=i or e['prev']!=prev or e['hash']!=digest({k:v for k,v in e.items() if k!='hash'}): raise ValueError('Sprite event chain mismatch')
            prev=e['hash']; k=e['id']; row=d['rows'][k]; r=row['recipe']
            if e['kind'] in ('trial','recall'):
                if e['scheduled']:
                    if cursor>=120 or self.frontier(cursor)!=(r['family'],r['pose'],r['facing']) or r['overrides']: raise ValueError('Frontier mismatch')
                    cursor+=1
                if e['kind']=='recall':
                    if k not in states: raise ValueError('Unknown recalled sprite')
                    continue
                expected=self.make(r['family'],r['pose'],r['facing'],r['overrides']); state=expected['state']
                if k in states or digest(expected['recipe'])!=k or expected!=dict(row,state=state) or e['record']!=digest(expected): raise ValueError('Sprite replay mismatch')
                states[k]=state
            elif e['kind']=='review':
                allowed={'candidate':('verified','rejected'),'verified':('published','rejected'),'published':('rejected',),'rejected':('candidate',)}
                if states.get(k)!=e['previous'] or e['state'] not in allowed.get(e['previous'],()) or not e['note'].strip(): raise ValueError('Review replay mismatch')
                states[k]=e['state']
            else: raise ValueError('Unknown sprite event')
        if cursor!=d['cursor'] or states!={k:r['state'] for k,r in d['rows'].items()}: raise ValueError('Sprite archive state mismatch')
        return {'result':'PASS','trials':len(states),'events':len(d['events']),'archive_sha256':digest(d)}
    def export(self,png=False,layers=False):
        self.verify(); out=self.root/'exports'; entries=[]; atlas=[]; cards=[]
        if png:
            import cairosvg
            from PIL import Image
        for k,row in self.data['rows'].items():
            r=row['recipe']; folder='published' if row['state']=='published' else 'candidates'; rel=f'{folder}/{r["family"].lower().replace(" ","_")}_{r["pose"]}_{r["facing"]}_{k[:12]}.svg'; raw=sprite_svg(r).encode(); filewrite(out/rel,raw)
            entry={'id':k,'identity':r['identity'],'family':r['family'],'pose':r['pose'],'facing':r['facing'],'state':row['state'],'svg':rel,'sha256':digest(raw),'pivot':r['pivot'],'rig':r['nodes'],'assessment':row['assessment'],'base':r['base']}
            if png:
                raster=cairosvg.svg2png(bytestring=raw); p=rel[:-4]+'.png'; filewrite(out/p,raster); entry.update(png=p,png_sha256=digest(raster))
            if layers:
                entry['layers']=[]
                for i in DRAW_ORDER:
                    name=r['nodes'][i]['name']; p=f'layers/{k[:16]}/{name}.svg'; layer=sprite_svg(r,name).encode(); filewrite(out/p,layer); entry['layers'].append({'name':name,'svg':p,'sha256':digest(layer)})
            entries.append(entry); cards.append(f'<article><img src="{rel}" alt="{r["family"]} {r["pose"]}"><b>{r["family"]} · {r["pose"]} · {r["facing"]}</b><small>{row["state"]} · {k[:12]}</small></article>')
        # Candidate and published atlases separated, never feed unapproved assets to the game.
        for family in FAMILY_NAMES:
            for group in ('published','candidates'):
                pool=[e for e in entries if e['family']==family and (e['state']=='published' if group=='published' else e['state']!='published') and e['assessment']['pass']];
                if not pool: continue
                cols=5; tile=192; rows=(len(pool)+cols-1)//cols; width=cols*tile; height=rows*tile; body=[]; rects=[]
                for i,e in enumerate(pool):
                    x=i%cols*tile;y=i//cols*tile; body.append(f'<g transform="translate({x} {y}) scale(0.5)">{sprite_body(self.data["rows"][e["id"]]["recipe"])}</g>'); rects.append({'id':e['id'],'pose':e['pose'],'facing':e['facing'],'rect':[x,y,tile,tile],'pivot':[96,104.5]})
                raw=(f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">'+''.join(body)+'</svg>').encode(); rel=f'atlases/{group}/{family.lower().replace(" ","_")}.svg'; filewrite(out/rel,raw); item={'family':family,'state_group':group,'svg':rel,'sha256':digest(raw),'size':[width,height],'frames':rects}
                if png:
                    raster=cairosvg.svg2png(bytestring=raw); filewrite(out/rel.replace('.svg','.png'),raster); item.update(png=rel.replace('.svg','.png'),png_sha256=digest(raster))
                atlas.append(item)
        atomic(out/'manifest.json',{'schema':'wabbit.visual.sprite-export/1','build':SPRITE_BUILD,'archive_sha256':digest(self.data),'entries':entries,'atlases':atlas,'identities':self.data['identities'],'publication_note':'Only entries with state=published and published atlases are approved. Others are workshop trials.'})
        filewrite(out/'gallery.html',('''<!doctype html><html><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>WVF 04 Sprite Workshop</title><style>body{background:#1b1613;color:#f2d9ad;font:16px Georgia;margin:24px}h1{font-size:clamp(25px,5vw,42px)}main{display:grid;grid-template-columns:repeat(auto-fit,minmax(160px,1fr));gap:12px}article{background:#30261f;border:1px solid #927044;border-radius:8px;padding:10px}img{width:100%;background:radial-gradient(#d4b58b,#8e7155);border-radius:6px}small,b{display:block;margin-top:6px}</style><h1>Wabbit Visual Foundry · Sprite Constructor</h1><p>Articulated pose trials · same identity across poses · candidate art, not canon.</p><main>'''+''.join(cards)+'</main></html>').encode()); return {'sprites':len(entries),'atlases':len(atlas),'gallery':str(out/'gallery.html'),'manifest':str(out/'manifest.json')}
def sprite_main():
    if len(sys.argv)>1 and sys.argv[1]=='grammar': del sys.argv[1]; return grammar_main()
    if len(sys.argv)>1 and sys.argv[1]=='style': del sys.argv[1]; return STYLE_MAIN()
    p=argparse.ArgumentParser(description=SPRITE_BUILD); p.add_argument('--data',default='wvf04_data'); p.add_argument('--shape-data'); p.add_argument('--seed'); s=p.add_subparsers(dest='command',required=True)
    for cmd in ('init','status','verify'): s.add_parser(cmd)
    a=s.add_parser('explore'); a.add_argument('count',type=int,nargs='?',default=24)
    a=s.add_parser('pose'); a.add_argument('family',choices=FAMILY_NAMES); a.add_argument('pose',choices=POSES); a.add_argument('--facing',choices=('left','right'),default='right'); a.add_argument('--joint',action='append',default=[],help='e.g. arm_l=85')
    a=s.add_parser('export'); a.add_argument('--png',action='store_true'); a.add_argument('--layers',action='store_true')
    a=s.add_parser('review'); a.add_argument('id'); a.add_argument('state',choices=('candidate','verified','published','rejected')); a.add_argument('--note',required=True)
    a=p.parse_args(); f=SpriteFoundry(a.data,a.shape_data,a.seed)
    if a.command=='explore': result=f.explore(a.count)
    elif a.command=='verify': result=f.verify()
    elif a.command=='export': result=f.export(a.png,a.layers)
    elif a.command=='review': result=f.review(a.id,a.state,a.note)
    elif a.command=='pose': result=f.custom(a.family,a.pose,a.facing,{k:float(v) for k,v in (x.split('=',1) for x in a.joint)})
    else: result=f.status()
    print(json.dumps(result,indent=2,ensure_ascii=False)); return 0

# ===========================================================
# WVF 06 / v0.6.0 / Animation Recipe Core (Priority 4)
# All previous engine definitions retained. Game-side animation, not EIE proof.
# ===========================================================
ANIM_BUILD='WVF 06 / v0.6.0 / Animation Recipe Core'
ANIM_SCHEMA='wabbit.visual.animation/1'
# Each key is [time fraction, source pose, local overrides, vertical offset].
# Keyframe timing and motion rules are authored; the engine constructs, tests,
# recalls and replays alternative sequences, rather than learning from video.
CLIPS={
'idle': (True,12,100,[(0,'idle',{},0),(.25,'idle',{'head':-2,'ear_l':-9,'ear_r':8,'scarf':3},-2),(.5,'idle',{'head':1,'ear_l':-4,'ear_r':3},-4),(.75,'idle',{'ear_l':-12,'ear_r':10,'scarf':-4},-1),(1,'idle',{},0)]),
'walk': (True,12,80,[(0,'walk_a',{},-2),(.25,'idle',{'arm_l':5,'arm_r':-5,'scarf':-8},-6),(.5,'walk_b',{},-2),(.75,'idle',{'arm_l':-5,'arm_r':5,'scarf':-8},-6),(1,'walk_a',{},-2)]),
'cast': (False,16,75,[(0,'idle',{},0),(.2,'inspect',{},2),(.45,'cast',{},-5),(.65,'cast',{'arm_l':115,'scarf':25,'ear_r':12},-7),(.8,'recall',{},-3),(1,'idle',{},0)]),
'inspect': (False,12,100,[(0,'idle',{},0),(.3,'inspect',{},4),(.6,'inspect',{'head':18,'ear_l':20,'ear_r':-18},5),(.8,'inspect',{},2),(1,'idle',{},0)]),
'recall': (False,16,80,[(0,'idle',{},0),(.25,'recall',{},-2),(.5,'recall',{'arm_l':92,'arm_r':-92,'scarf':20},-7),(.75,'cheer',{'arm_l':90,'arm_r':-90},-3),(1,'idle',{},0)]),
'build': (True,12,95,[(0,'build',{},2),(.25,'build',{'arm_l':80,'arm_r':-35,'head':2},0),(.5,'build',{},2),(.75,'build',{'arm_l':38,'arm_r':-78,'head':14},3),(1,'build',{},2)]),
'jump': (False,16,65,[(0,'idle',{},0),(.18,'guard',{'head':5,'boot_l':-10,'boot_r':10},8),(.5,'jump',{},-24),(.72,'jump',{'arm_l':35,'arm_r':-35,'boot_l':-15,'boot_r':15},-12),(.85,'guard',{},5),(1,'idle',{},0)]),
'guard': (False,12,90,[(0,'idle',{},0),(.25,'guard',{},3),(.65,'guard',{'arm_l':55,'arm_r':-85,'ear_l':-10,'ear_r':12},4),(1,'idle',{},0)])}
TEMPOS={'standard':1.0,'brisk':0.75,'gentle':1.25}
ANIM_ID=digest({'sprite':SPRITE_ID,'clips':CLIPS,'tempos':TEMPOS,'interpolation':'smoothstep-v1','frame_size':192})
ANIM_LIMIT=120
REVIEW_STATES={'candidate':('verified','rejected'),'verified':('published','rejected'),'published':('rejected',),'rejected':('candidate',)}

def anim_source(sprite_root=None):
    if sprite_root is None:
        bases,_=source_bases(); seed='wonderland-01'
        return {'seed':seed,'bases':{digest(r):r for r in bases},'base_order':[digest(r) for r in bases],'identities':{f:identity(f,seed,bases) for f in FAMILY_NAMES},'source':None}
    if not (pathlib.Path(sprite_root)/'sprite_archive.json').is_file(): raise ValueError('Expected an existing WVF 04 sprite_archive.json')
    f=SpriteFoundry(sprite_root); f.verify(); d=f.data
    return {k:d[k] for k in ('seed','bases','base_order','identities')}|{'source':digest(d)}

def anim_key(k):
    t,p,extra,dy=k; angles=dict(POSES[p][0]); angles.update(extra)
    return {j:angles.get(j,0) for j in JOINTS},dy

def anim_sample(keys,t):
    for a,b in zip(keys,keys[1:]):
        if t<=b[0]:
            x=(t-a[0])/(b[0]-a[0]); x=max(0,min(1,x)); x=x*x*(3-2*x)
            u,dy=anim_key(a); v,ey=anim_key(b)
            return {j:round(u[j]+(v[j]-u[j])*x,5)+0.0 for j in JOINTS},round(dy+(ey-dy)*x,5)+0.0
    return anim_key(keys[-1])

def anim_frame(source,family,clip,facing,t):
    _,_,_,keys=CLIPS[clip]; angles,dy=anim_sample(keys,t); who=source['identities'][family]
    r=pose_recipe(who,source['bases'][who['base']],'idle',facing,angles)
    # Translate entire rig; parent-child local relationships remain unchanged.
    for node in r['nodes']: node['world'][5]=round(node['world'][5]+dy,8)+0.0
    r['nodes'][0]['local'][5]=round(r['nodes'][0]['local'][5]+dy,8)+0.0
    r['root_offset_y']=dy
    return r

def clip_frames(source,r):
    loop,n,_,_=CLIPS[r['clip']]
    return [anim_frame(source,r['family'],r['clip'],r['facing'],i/(n if loop else n-1)) for i in range(n)]

def frame_id(r): return digest(r)

def make_animation(source,family,clip,facing,tempo):
    if family not in FAMILY_NAMES or clip not in CLIPS or facing not in ('left','right') or tempo not in TEMPOS: raise ValueError('Unknown animation parameter')
    loop,n,ms,keys=CLIPS[clip]; delay=round(ms*TEMPOS[tempo]); r={'identity':source['identities'][family]['id'],'family':family,'clip':clip,'facing':facing,'tempo':tempo,'loop':loop,'frame_count':n,'frame_ms':delay,'duration_ms':n*delay,'engine':ANIM_ID,'source':source['source'],'keyframes':json.loads(stable(keys))}
    frames=clip_frames(source,r); checks=[sprite_assess(f) for f in frames]; hashes=[frame_id(f) for f in frames]
    start=anim_frame(source,family,clip,facing,0); end=anim_frame(source,family,clip,facing,1)
    closure=frame_id(start)==frame_id(end); issues=[f'frame {i}: {issue}' for i,c in enumerate(checks) for issue in c['issues']]
    if loop and not closure: issues.append('loop closure')
    # Bound joint displacement between samples, including seam for looping clips.
    pairs=list(zip(frames,frames[1:]))+([(frames[-1],frames[0])] if loop else [])
    jump=max((abs(a['angle']-b['angle']) for f,g in pairs for a,b in zip(f['nodes'],g['nodes'])),default=0)
    if jump>75: issues.append('joint transition exceeds 75 degrees per frame')
    r['frames']=hashes; assessment={'pass':not issues,'issues':issues,'frames_checked':n,'joint_checks':sum(x['joints'] for x in checks),'loop_closure':closure,'max_joint_change':round(jump,5),'note':'Geometry, identity and timing checks; not artistic quality'}
    return {'recipe':r,'assessment':assessment,'state':'candidate' if not issues else 'structural_reject'}

class AnimationFoundry:
    def __init__(self,root='wvf06_data',sprite_root=None):
        self.root=pathlib.Path(root); self.path=self.root/'animation_archive.json'
        if self.path.exists():
            obj=json.loads(self.path.read_text()); self.data=obj['data']
            if obj['sha256']!=digest(self.data): raise ValueError('Animation archive checksum mismatch')
            self.verify()
            if sprite_root is not None and anim_source(sprite_root)!=self.data['source']: raise ValueError('Sprite source differs; create a new archive')
        else:
            self.data={'schema':ANIM_SCHEMA,'engine':ANIM_ID,'source':anim_source(sprite_root),'rows':{},'events':[],'cursor':0}; self.save()
    def save(self): atomic(self.path,{'data':self.data,'sha256':digest(self.data)})
    def event(self,kind,**kw):
        es=self.data['events']; e={'seq':len(es),'prev':es[-1]['hash'] if es else None,'kind':kind,**kw}; e['hash']=digest(e); es.append(e)
    @staticmethod
    def frontier(i):
        if not 0<=i<ANIM_LIMIT: raise ValueError('Frontier exhausted')
        if i<96: return FAMILY_NAMES[i%6],list(CLIPS)[(i//6)%8],('right','left')[i//48],'standard'
        i-=96; return FAMILY_NAMES[i%6],'walk',('right','left')[(i//6)%2],('brisk','gentle')[i//12]
    def add(self,family,clip,facing,tempo,scheduled=False):
        row=make_animation(self.data['source'],family,clip,facing,tempo); k=digest(row['recipe']); fresh=k not in self.data['rows']
        if fresh: self.data['rows'][k]=row; self.event('trial',id=k,record=digest(row),scheduled=scheduled)
        else: self.event('recall',id=k,scheduled=scheduled)
        if scheduled: self.data['cursor']+=1
        return k,fresh
    def explore(self,n):
        if not 0<=n<=ANIM_LIMIT: raise ValueError('Budget 0..120')
        made=tried=0
        for _ in range(n):
            if self.data['cursor']>=ANIM_LIMIT: break
            _,fresh=self.add(*self.frontier(self.data['cursor']),scheduled=True); made+=fresh; tried+=1
        self.save(); return {'new_trials':made,'scheduled_trials':tried,**self.status()}
    def custom(self,*args):
        k,fresh=self.add(*args); self.save(); return {'id':k,'new':fresh,'assessment':self.data['rows'][k]['assessment']}
    def review(self,short,state,note):
        ids=[k for k in self.data['rows'] if k.startswith(short)]
        if len(ids)!=1: raise ValueError('Use a unique animation ID')
        k=ids[0]; r=self.data['rows'][k]; old=r['state']
        if state not in REVIEW_STATES.get(old,()) or not note.strip(): raise ValueError('Invalid review or empty note')
        r['state']=state; self.event('review',id=k,previous=old,state=state,note=note); self.save(); return {'id':k,'state':state}
    def status(self):
        rows=self.data['rows']; hashes=[h for r in rows.values() for h in r['recipe']['frames']]
        return {'build':ANIM_BUILD,'identities':len(self.data['source']['identities']),'clip_types':len(CLIPS),'cursor':self.data['cursor'],'frontier':ANIM_LIMIT,'counts':dict(collections.Counter(r['state'] for r in rows.values())),'frame_instances':len(hashes),'unique_frames':len(set(hashes)),'frame_reuses':len(hashes)-len(set(hashes)),'joint_checks':sum(r['assessment']['joint_checks'] for r in rows.values()),'closed_loops':sum(r['recipe']['loop'] and r['assessment']['loop_closure'] for r in rows.values()),'recall_events':sum(e['kind']=='recall' for e in self.data['events']),'source_sprite_archive':self.data['source']['source'],'archive':str(self.path)}
    def verify(self):
        d=self.data; s=d['source']
        if d['schema']!=ANIM_SCHEMA or d['engine']!=ANIM_ID: raise ValueError('Animation version mismatch')
        if set(s['base_order'])!=set(s['bases']) or len(s['base_order'])!=len(s['bases']): raise ValueError('Base order mismatch')
        bases=[s['bases'][k] for k in s['base_order']]
        if any(digest(r)!=k or r['family']!='wabbit' or r['grammar']!=GRAMMAR_ID or not check_recipe(r)['pass'] for k,r in s['bases'].items()): raise ValueError('Animation base mismatch')
        if s['identities']!={f:identity(f,s['seed'],bases) for f in FAMILY_NAMES}: raise ValueError('Identity mismatch')
        states={}; prev=None; cursor=0
        for i,e in enumerate(d['events']):
            if e['seq']!=i or e['prev']!=prev or e['hash']!=digest({k:v for k,v in e.items() if k!='hash'}): raise ValueError('Animation event chain mismatch')
            prev=e['hash']; k=e['id']; row=d['rows'][k]; r=row['recipe']; args=(r['family'],r['clip'],r['facing'],r['tempo'])
            if e['kind'] in ('trial','recall'):
                if e['scheduled']:
                    if cursor>=ANIM_LIMIT or self.frontier(cursor)!=args: raise ValueError('Animation frontier mismatch')
                    cursor+=1
                if e['kind']=='recall':
                    if k not in states: raise ValueError('Unknown recalled clip')
                    continue
                expected=make_animation(s,*args); state=expected['state']
                if k in states or digest(expected['recipe'])!=k or expected!=dict(row,state=state) or e['record']!=digest(expected): raise ValueError('Animation recipe replay mismatch')
                states[k]=state
            elif e['kind']=='review':
                if states.get(k)!=e['previous'] or e['state'] not in REVIEW_STATES.get(e['previous'],()) or not e['note'].strip(): raise ValueError('Animation review replay mismatch')
                states[k]=e['state']
            else: raise ValueError('Unknown animation event')
        if cursor!=d['cursor'] or states!={k:r['state'] for k,r in d['rows'].items()}: raise ValueError('Animation archive state mismatch')
        return {'result':'PASS','trials':len(states),'events':len(d['events']),'archive_sha256':digest(d)}
    def export(self,png=False,gif=False):
        self.verify(); out=self.root/'exports'; entries=[]; atlas_cache={}
        if png or gif:
            import cairosvg
            from PIL import Image
        for k,row in self.data['rows'].items():
            r=row['recipe']; group='published' if row['state']=='published' else 'candidates'; frames=clip_frames(self.data['source'],r); n=len(frames); cols=4; tile=192; width=cols*tile; height=((n+cols-1)//cols)*tile
            # Cache identical frame sequences across timing variants, but keep publication states separate.
            aid=digest(r['frames']); cachekey=(group,aid); rects=[[i%cols*tile,i//cols*tile,tile,tile] for i in range(n)]
            if cachekey not in atlas_cache:
                rel=f'atlases/{group}/{aid[:24]}.svg'; body=''.join(f'<g transform="translate({x} {y}) scale(.5)">{sprite_body(f)}</g>' for f,(x,y,w,h) in zip(frames,rects)); raw=(f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">'+body+'</svg>').encode(); filewrite(out/rel,raw)
                item={'svg':rel,'sha256':digest(raw),'size':[width,height]}
                if png:
                    raster=cairosvg.svg2png(bytestring=raw); p=rel[:-4]+'.png'; filewrite(out/p,raster); item.update(png=p,png_sha256=digest(raster))
                atlas_cache[cachekey]=item
            item=atlas_cache[cachekey]; entry={'id':k,'identity':r['identity'],'family':r['family'],'clip':r['clip'],'facing':r['facing'],'tempo':r['tempo'],'loop':r['loop'],'state':row['state'],'frame_ms':r['frame_ms'],'duration_ms':r['duration_ms'],'frames':[{'rect':q,'pivot':[96,104.5],'sha256':h} for q,h in zip(rects,r['frames'])],'atlas':item,'assessment':row['assessment']}
            # GIFs are optional review previews, limited to standard right-facing Patchwork.
            if gif and r['family']=='Patchwork' and r['tempo']=='standard' and r['facing']=='right':
                raw=(out/item['png']).read_bytes() if 'png' in item else cairosvg.svg2png(bytestring=(out/item['svg']).read_bytes()); im=Image.open(io.BytesIO(raw)).convert('RGBA'); imgs=[im.crop((x,y,x+w,y+h)) for x,y,w,h in rects]; p=f'previews/{group}/{r["clip"]}_{k[:12]}.gif'; dest=out/p; dest.parent.mkdir(parents=True,exist_ok=True); kw={'save_all':True,'append_images':imgs[1:],'duration':max(10,round(r['frame_ms']/10)*10),'disposal':2};
                if r['loop']: kw['loop']=0
                imgs[0].save(dest,**kw); entry.update(gif=p,gif_sha256=digest(dest.read_bytes()))
            entries.append(entry)
        manifest={'schema':'wabbit.visual.animation-export/1','build':ANIM_BUILD,'archive_sha256':digest(self.data),'source_sprite_archive':self.data['source']['source'],'identities':self.data['source']['identities'],'entries':entries,'publication_note':'Only manifest entries with state=published are approved. All other entries are review candidates; structural checks are not aesthetic approval.'}; atomic(out/'manifest.json',manifest)
        filewrite(out/'gallery.html',GALLERY.encode()); return {'clips':len(entries),'distinct_atlases':len(atlas_cache),'gallery':str(out/'gallery.html'),'manifest':str(out/'manifest.json')}

GALLERY='''<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>WVF 06 Animation Workshop</title><style>body{background:#1b1613;color:#f1d8ae;font:16px Georgia;margin:16px}h1{font-size:clamp(26px,5vw,42px)}button,select{background:#34271d;color:#f1d8ae;border:1px solid #9d7547;border-radius:6px;padding:9px;font:inherit}main{display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:12px}article{background:#2c231b;border:1px solid #87643e;border-radius:8px;padding:10px}.stage{width:100%;aspect-ratio:1;position:relative;overflow:hidden;background:radial-gradient(#d3b58d,#7c5b40);border-radius:6px}.stage img{position:absolute;max-width:none;left:0;top:0;will-change:transform}small,b{display:block;margin:6px 0}header{position:sticky;top:0;background:#1b1613;padding:8px 0;z-index:2}label{display:inline-block;margin:4px}</style></head><body><h1>Wabbit Visual Foundry · Animation Workshop</h1><p>Actual engine-rendered atlas frames. Candidate art — no automatic publication. One-shot clips stop at their final frame.</p><header><label>Family <select id="family"></select></label><label>Motion <select id="clip"></select></label><label>Facing <select id="facing"><option>all</option><option>right</option><option>left</option></select></label><button id="play">Play / replay visible</button> <button id="pause">Pause</button> <span id="status"></span></header><main id="cards"></main><script>const $=id=>document.getElementById(id);let entries=[],players=[],playing=true,clock=0,prev=null;function options(id,values){$(id).replaceChildren(...['all',...values].map(v=>{let o=document.createElement('option');o.value=o.textContent=v;return o}))}function render(){players=[];$('cards').replaceChildren();clock=0;prev=null;for(const e of entries.filter(e=>['family','clip','facing'].every(k=>$(k).value==='all'||$(k).value===e[k]))){let a=document.createElement('article'),s=document.createElement('div'),im=document.createElement('img'),b=document.createElement('b'),sm=document.createElement('small');s.className='stage';im.src=e.atlas.png||e.atlas.svg;im.alt=e.family+' '+e.clip;im.style.width=(e.atlas.size[0]/192*100)+'%';s.append(im);b.textContent=e.family+' · '+e.clip;sm.textContent=e.facing+' · '+e.tempo+' · '+e.state+' · '+e.frames.length+' frames · '+e.id.slice(0,12);a.append(s,b,sm);$('cards').append(a);players.push({e,s,im,last:-1})}$('status').textContent=players.length+' clips';draw()}function draw(){for(const p of players){let n=p.e.frames.length,i=Math.floor(clock/p.e.frame_ms);i=p.e.loop?i%n:Math.min(n-1,i);if(i===p.last)continue;p.last=i;let [x,y]=p.e.frames[i].rect;p.im.style.transform='translate('+(-x/p.e.atlas.size[0]*100)+'%,'+(-y/p.e.atlas.size[1]*100)+'%)'}}function tick(now){if(prev!==null&&playing){clock+=Math.min(now-prev,100);draw()}prev=now;requestAnimationFrame(tick)}fetch('manifest.json').then(r=>{if(!r.ok)throw Error(r.status);return r.json()}).then(m=>{entries=m.entries;options('family',[...new Set(entries.map(e=>e.family))]);options('clip',[...new Set(entries.map(e=>e.clip))]);$('family').value='Patchwork';$('facing').value='right';for(let k of ['family','clip','facing'])$(k).onchange=render;$('play').onclick=()=>{clock=0;playing=true;draw()};$('pause').onclick=()=>playing=false;render();requestAnimationFrame(tick)}).catch(e=>$('status').textContent='Open via local HTTP server: '+e)</script></body></html>'''

def animation_main():
    if len(sys.argv)>1 and sys.argv[1]=='sprite': del sys.argv[1]; return sprite_main()
    if len(sys.argv)>1 and sys.argv[1]=='grammar': del sys.argv[1]; return grammar_main()
    if len(sys.argv)>1 and sys.argv[1]=='style': del sys.argv[1]; return STYLE_MAIN()
    p=argparse.ArgumentParser(description=ANIM_BUILD); p.add_argument('--data',default='wvf06_data'); p.add_argument('--sprite-data'); s=p.add_subparsers(dest='command',required=True)
    for cmd in ('init','status','verify'): s.add_parser(cmd)
    a=s.add_parser('explore'); a.add_argument('count',type=int,nargs='?',default=24)
    a=s.add_parser('animate'); a.add_argument('family',choices=FAMILY_NAMES); a.add_argument('clip',choices=CLIPS); a.add_argument('--facing',choices=('left','right'),default='right'); a.add_argument('--tempo',choices=TEMPOS,default='standard')
    a=s.add_parser('export'); a.add_argument('--png',action='store_true'); a.add_argument('--gif',action='store_true')
    a=s.add_parser('review'); a.add_argument('id'); a.add_argument('state',choices=('candidate','verified','published','rejected')); a.add_argument('--note',required=True)
    a=p.parse_args(); f=AnimationFoundry(a.data,a.sprite_data)
    if a.command=='explore': result=f.explore(a.count)
    elif a.command=='verify': result=f.verify()
    elif a.command=='export': result=f.export(a.png,a.gif)
    elif a.command=='review': result=f.review(a.id,a.state,a.note)
    elif a.command=='animate': result=f.custom(a.family,a.clip,a.facing,a.tempo)
    else: result=f.status()
    print(json.dumps(result,indent=2,ensure_ascii=False)); return 0

# ============================================================
# WVF 07 / v0.7.0 — Scene Composer. Candidate world construction.
# ============================================================
import random as _scene_random
SCENE_BUILD='WVF 07 / v0.7.0 / Scene Composer — Roots, Lanterns, Bridges & Realms'
SCENE_SCHEMA='wabbit.visual.scene/1'
SCENE_W,SCENE_H=960,540
SCENE_NAMES=('Underland crossing','Lantern grove','Mushroom clearing','Workshop clearing','Bridge approach','Guardian encounter','Tea Party shared spell','Skyland overlook')
SCENE_ROLES=('surveyor','gardener','bridge builder','lightkeeper','stage builder','archivist','dreamwalker')
SCENE_LAYERS=('background','far','mid','walk','actors','foreground','effects','ui_anchors')
SCENE_VARIANTS=6
SCENE_LIMIT=len(SCENE_NAMES)*SCENE_VARIANTS
SCENE_ID=digest({'build':SCENE_BUILD,'layers':SCENE_LAYERS,'families':SCENE_NAMES,'variants':SCENE_VARIANTS,'grammar':GRAMMAR_ID,'animation':ANIM_ID})

# Source archives are verified using their original engine before taking a read-only snapshot.
def scene_source(shape_root=None,animation_root=None):
    props={}; motions={}; shape_hash=None; animation_hash=None
    if shape_root:
        if not (pathlib.Path(shape_root)/'shape_archive.json').is_file(): raise ValueError('Expected shape_archive.json')
        f=ShapeFoundry(shape_root); f.verify(); shape_hash=digest(f.data); style=f.data['style']
        for k,row in f.data['recipes'].items():
            r=row['recipe']; family=r['family']
            if family!='wabbit' and row['assessment']['pass'] and row['state'] not in ('rejected','structural_reject'):
                props[k]={'recipe':r,'state':row['state']}
    else:
        style=default_style()
        for family in FAMILIES[1:]:
            for i in range(9):
                r=recipe(family,i,style)
                if check_recipe(r)['pass']: props[digest(r)]={'recipe':r,'state':'candidate'}
    if animation_root:
        if not (pathlib.Path(animation_root)/'animation_archive.json').is_file(): raise ValueError('Expected animation_archive.json')
        a=AnimationFoundry(animation_root); a.verify(); animation_hash=digest(a.data); source=a.data['source']
        for k,row in a.data['rows'].items():
            r=row['recipe']
            if row['assessment']['pass'] and r['tempo']=='standard' and row['state'] not in ('rejected','structural_reject'):
                motions[k]={'recipe':r,'state':row['state']}
    else:
        source=anim_source()
        for family in FAMILY_NAMES:
            for clip in ('idle','walk','build','cast','guard'):
                for facing in ('left','right'):
                    row=make_animation(source,family,clip,facing,'standard'); r=row['recipe']
                    if row['assessment']['pass']: motions[digest(r)]={'recipe':r,'state':'candidate'}
    return {'style':style,'shape_archive':shape_hash,'animation_archive':animation_hash,'props':props,'animation_source':source,'motions':motions}

def _find_prop(s,family,variant):
    rows=sorted((k for k,v in s['props'].items() if v['recipe']['family']==family),key=lambda k:(s['props'][k]['state']!='published',s['props'][k]['recipe']['variant'],k))
    if not rows: raise ValueError('No eligible '+family+' prop')
    approved=[k for k in rows if s['props'][k]['state']=='published']; pool=approved or rows
    return pool[variant%len(pool)]

def _find_motion(s,family,clip,facing):
    rows=[k for k,v in s['motions'].items() if (v['recipe']['family'],v['recipe']['clip'],v['recipe']['facing'])==(family,clip,facing)]
    if not rows: raise ValueError('Missing motion '+family+' '+clip+' '+facing)
    return sorted(rows,key=lambda k:(s['motions'][k]['state']!='published',k))[0]

def _scene_palette(s,sky,variant):
    # Earlier measured colours are used for the world palette; violet/cyan lighting is authored.
    p,_=palette_for(s['style'],'tree',variant%3)
    return {'ink':p['ink'],'stone':p['shadow'],'earth':p['cloth'],'wood':p['metal'],'paper':p['paper'], 'gold':p['gold'], 'accent':'#8b72ca' if sky else '#c27e51', 'light':'#92d6de' if sky else '#f8cb79','deep':'#202138' if sky else '#211814','mid':'#6f78a0' if sky else '#72513b','mist':'#c5c1e0' if sky else '#bb8d60'}

def scene_height(path,x):
    for a,b in zip(path,path[1:]):
        if a[0]<=x<=b[0]: return round(a[1]+(b[1]-a[1])*(x-a[0])/(b[0]-a[0]),4)
    raise ValueError('Outside walk route')

def make_scene(s,name,variant):
    if name not in SCENE_NAMES or type(variant)!=int or not 0<=variant<SCENE_VARIANTS: raise ValueError('Unknown scene family/variant')
    idx=SCENE_NAMES.index(name); sky=idx==7; bridge=idx in (0,4,7); density=variant%3; dusk=variant>=3
    rng=_scene_random.Random(int(digest([SCENE_ID,name,variant])[:16],16))
    ground=414 if not sky else 397
    path=[[60,ground],[340,ground],[410,ground-18],[480,ground-24],[550,ground-18],[620,ground],[900,ground]] if bridge else [[60,ground],[900,ground]]
    p=_scene_palette(s,sky,variant); props=[]; actors=[]; lights=[]; anchors=[]
    def prop(family,x,y,scale,layer,slot):
        k=_find_prop(s,family,variant+slot); bounds=check_recipe(s['props'][k]['recipe'])['bounds']; pivot=[round((bounds[0]+bounds[2])/2,4),bounds[3]]
        props.append({'id':len(props),'family':family,'ref':k,'x':x,'y':y,'scale':scale,'layer':layer,'pivot':pivot})
        if family=='lantern': lights.append({'x':x,'y':round(y-(bounds[3]-bounds[1])*scale*.48,2),'radius':round(72*scale+22,2),'phase':slot%5})
    # Reserve middle walk/encounter region. Background motifs and foreground edges are distinct.
    for j,x in enumerate((95,190,770,865)):
        prop('tree',x,ground-28-rng.randrange(0,22),.94+(.12*(j%2)), 'far',j)
    if idx in (2,0,1,7):
        for j,x in enumerate((84,155,236,730,813,886)[:4+density]): prop('mushroom',x,ground-5,.36+.09*(j%3),'mid',j)
    for j,x in enumerate((252,708) if idx not in (1,3) else (120,255,705,835)):
        prop('lantern',x,ground-34,.48+.07*(j%2),'mid',j)
    if idx==2:
        for j,x in enumerate((295,480,685)): prop('mushroom',x,ground-55,.95+.15*(j%2),'far',j+4)
    if idx in (3,5,6):
        # Decorative grammar bridge is a separate workshop object, not the traversable bridge.
        prop('bridge',795,ground-76,.56,'far',2)
    for j,x in enumerate((37,923)):
        prop('mushroom',x,ground+87,.63+.1*density,'foreground',j)
    def actor(family,clip,x,facing,scale,role):
        k=_find_motion(s,family,clip,facing); idle=_find_motion(s,family,'idle',facing); walk=_find_motion(s,family,'walk',facing)
        # Frame anchor comes from the neutral sprite's conservative foot envelope; not IK foot planting.
        neutral=anim_frame(s['animation_source'],family,'idle',facing,0); b=sprite_assess(neutral)['bounds']; pivot=[CELL/2,b[3]]
        actors.append({'id':len(actors),'family':family,'identity':s['animation_source']['identities'][family]['id'],'ref':k,'idle_ref':idle,'walk_ref':walk,'x':x,'y':scene_height(path,x),'scale':scale,'pivot':pivot,'role':role})
    actor('Patchwork','walk' if bridge else 'idle',380 if bridge else 335,'right',.40,'player preview')
    actors[0].update(idle_left_ref=_find_motion(s,'Patchwork','idle','left'),walk_left_ref=_find_motion(s,'Patchwork','walk','left'))
    if idx==3: actor('Da Vinci','build',565,'left',.38,'workshop')
    elif idx==5: actor('Nexus','guard',660,'left',.47,'guardian stand-in')
    elif idx==6:
        actor('Counter','cast',540,'left',.36,'tea party'); actor('Dreamwalker','cast',675,'left',.36,'tea party')
    else: actor('Dreamwalker' if sky else 'Tangent','idle',650,'left',.36,'traveller')
    for key,x in [('entry',120),('player_start',actors[0]['x']),('interaction',480),('exit',840)]+([('boss_start',660)] if idx==5 else []):
        anchors.append({'name':key,'x':x,'y':scene_height(path,x)})
    r={'schema':SCENE_ID,'family':name,'variant':variant,'seed':digest([name,variant])[:16],'size':[SCENE_W,SCENE_H],'layers':list(SCENE_LAYERS),'palette':p,'sky':sky,'dusk':dusk,'density':density,'bridge':bridge,'ground':ground,'path':path,'props':props,'actors':actors,'lights':lights,'anchors':anchors,'encounter_zone':[440,810] if idx==5 else None,'roles':list(SCENE_ROLES),'source':{'shape':s['shape_archive'],'animation':s['animation_archive']},'parent':None if variant==0 else [name,variant-1]}
    return r

def assess_scene(s,r):
    issues=[]; checks=0; deps=set(); path=r['path']; positions=[]
    def test(ok,msg):
        nonlocal checks; checks+=1
        if not ok: issues.append(msg)
    test(r['size']==[960,540] and r['layers']==list(SCENE_LAYERS),'canvas/layers')
    test(len(path)>=2 and all(0<=x<=960 and 0<=y<=540 for x,y in path) and all(a[0]<b[0] for a,b in zip(path,path[1:])),'walk path order/bounds')
    for n in r['props']:
        row=s['props'][n['ref']]; deps.add(('prop',n['ref'])); b=check_recipe(row['recipe']); x,y=n['x'],n['y']; px,py=n['pivot']; z=n['scale']; bb=[x+(b['bounds'][0]-px)*z,y+(b['bounds'][1]-py)*z,x+(b['bounds'][2]-px)*z,y+(b['bounds'][3]-py)*z]
        test(b['pass'] and n['family']==row['recipe']['family'],'prop recipe')
        test(n['layer'] in ('far','mid','foreground') and z>0 and bb[2]>0 and bb[0]<960 and bb[1]>=0 and bb[3]<=540,'prop visible envelope')
    for a in r['actors']:
        test(a['identity']==s['animation_source']['identities'][a['family']]['id'] and abs(a['y']-scene_height(path,a['x']))<.001,'actor identity/stand anchor')
        for k in ('ref','idle_ref','walk_ref','idle_left_ref','walk_left_ref'):
            if k not in a: continue
            row=s['motions'][a[k]]; deps.add(('motion',a[k])); m=row['recipe']
            test(m['identity']==a['identity'] and m['family']==a['family'],'motion dependency')
            # Candidate motion was already verified at source; check exact frame reconstruction.
            test([frame_id(f) for f in clip_frames(s['animation_source'],m)]==m['frames'],'motion replay')
        test(all(abs(x-a['x'])>90 for x in positions),'actor separation'); positions.append(a['x'])
    for n in r['anchors']: test(abs(n['y']-scene_height(path,n['x']))<.001,'anchor on path')
    for n in r['lights']: test(0<n['x']<960 and 0<n['y']<540 and 0<n['radius']<200,'light bounds')
    if r['encounter_zone']:
        lo,hi=r['encounter_zone']; test(path[0][0]<=lo<hi<=path[-1][0] and any(n['name']=='boss_start' and lo<=n['x']<=hi for n in r['anchors']),'encounter zone')
    pending=[k for typ,k in sorted(deps) if (s['props'] if typ=='prop' else s['motions'])[k]['state']!='published']
    return {'pass':not issues,'issues':issues,'checks':checks,'dependencies':len(deps),'unpublished_dependencies':pending,'note':'Authored layout, envelope and replay checks; not artistic approval, physics or native EIE proof'}

def _svg(body): return '<svg xmlns="http://www.w3.org/2000/svg" width="960" height="540" viewBox="0 0 960 540">'+body+'</svg>'
def _scene_prop(s,n):
    raw=render(s['props'][n['ref']]['recipe']); body=raw[raw.index('>')+1:raw.rindex('</svg>')]; px,py=n['pivot']; return f'<g transform="translate({n["x"]} {n["y"]}) scale({n["scale"]}) translate({-px} {-py})">{body}</g>'
def _scene_actor(s,a):
    r=s['motions'][a['ref']]['recipe']; frame=clip_frames(s['animation_source'],r)[0]; x,y=a['pivot']; return f'<g transform="translate({a["x"]} {a["y"]}) scale({a["scale"]}) translate({-x} {-y})">{sprite_body(frame)}</g>'

def scene_layers(s,r):
    p=r['palette']; g=r['ground']; sky=r['sky']; idx=SCENE_NAMES.index(r['family']); rng=_scene_random.Random(int(r['seed'],16)); out={k:[] for k in SCENE_LAYERS}
    out['background'].append(f'<defs><linearGradient id="sky" x2="0" y2="1"><stop stop-color="{p["deep"]}"/><stop offset=".65" stop-color="{p["mid"]}"/><stop offset="1" stop-color="{p["deep"]}"/></linearGradient><radialGradient id="halo"><stop stop-color="{p["light"]}" stop-opacity=".40"/><stop offset="1" stop-color="{p["light"]}" stop-opacity="0"/></radialGradient><pattern id="etch" width="13" height="13" patternUnits="userSpaceOnUse"><path d="M0 13 L13 0 M9 13 L13 9" stroke="{p["ink"]}" stroke-opacity=".22" stroke-width=".8"/></pattern></defs><rect width="960" height="540" fill="url(#sky)"/><ellipse cx="480" cy="205" rx="310" ry="225" fill="url(#halo)"/>')
    # Far silhouettes, arched roots, floating islands and etched atmosphere.
    for j in range(7):
        x=45+j*145; top=145+rng.randint(-62,65); col=p['stone'] if j%2 else p['earth']
        if sky:
            y=top+68; out['background'].append(f'<path d="M{x-68} {y} Q{x} {y-28} {x+67} {y} L{x+18} {y+55} L{x-13} {y+80} Z" fill="{col}" stroke="{p["ink"]}" stroke-width="2"/><path d="M{x-53} {y} Q{x} {y-17} {x+54} {y}" stroke="{p["light"]}" opacity=".6" fill="none"/><path d="M{x-12} {y-9} V{y-52} L{x+5} {y-73} L{x+22} {y-52} V{y-9} Z" fill="{p["deep"]}" stroke="{p["mist"]}" stroke-width="1.3"/>')
        else:
            out['background'].append(f'<path d="M{x-95} {g} Q{x-66} {top+17} {x} {top} Q{x+66} {top+17} {x+95} {g} L{x+71} {g} Q{x+49} {top+43} {x} {top+33} Q{x-49} {top+43} {x-71} {g} Z" fill="{col}" stroke="{p["ink"]}" stroke-width="2" opacity=".72"/>')
            for n in range(3): out['background'].append(f'<path d="M{x-84+n*6} {g-12} Q{x-61+n*5} {top+26+n*6} {x} {top+10+n*6} Q{x+61-n*5} {top+26+n*6} {x+84-n*6} {g-12}" fill="none" stroke="{p["mist"]}" stroke-width=".8" opacity=".38"/>')
    for j in range(65+20*r['density']):
        x=rng.randrange(20,940); y=rng.randrange(48,g-32); length=rng.randrange(7,25)
        out['background'].append(f'<path d="M{x} {y} l{length} {-length//3}" stroke="{p["mist"]}" stroke-width=".8" opacity=".19"/>')
    # Distant ledges support the reused trees and separate foreground walk terrain.
    for x0,x1 in ((0,315),(645,960)):
        out['background'].append(f'<path d="M{x0} {g-48} Q{(x0+x1)/2} {g-81} {x1} {g-36} L{x1} {g+5} H{x0} Z" fill="{p["stone"]}" stroke="{p["ink"]}" stroke-width="2" opacity=".9"/>')
        out['background'].append(f'<path d="M{x0} {g-39} Q{(x0+x1)/2} {g-69} {x1} {g-28}" fill="none" stroke="{p["mist"]}" stroke-width="1.5" opacity=".5"/>')
    # Ground geometry shares the same walkline used by the preview player.
    path=r['path']; groundline=' '.join(f'{x},{y}' for x,y in [[0,g]]+path+[[960,g]])
    if r['bridge']:
        for pts in (f'0,{g} 340,{g} 312,540 0,540',f'620,{g} 960,{g} 960,540 650,540'):
            out['walk'].append(f'<polygon points="{pts}" fill="{p["earth"]}" stroke="{p["ink"]}" stroke-width="3"/><polygon points="{pts}" fill="url(#etch)"/>')
        for a,b in zip(path[1:5],path[2:6]):
            x1,y1=a; x2,y2=b; out['walk'].append(f'<path d="M{x1} {y1} L{x2} {y2} L{x2} {y2+19} L{x1} {y1+19} Z" fill="{p["wood"]}" stroke="{p["ink"]}" stroke-width="2"/>')
        for x in range(340,621,14):
            y=scene_height(path,x); out['walk'].append(f'<path d="M{x} {y} v19" stroke="{p["ink"]}" stroke-width="1.5"/>')
        for x in (340,410,480,550,620):
            y=scene_height(path,x); out['far'].append(f'<path d="M{x} {y+8} v-47" stroke="{p["wood"]}" stroke-width="8"/><circle cx="{x}" cy="{y-39}" r="4" fill="{p["gold"]}"/>')
        rail=' '.join(f'{x},{scene_height(path,x)-38}' for x in (340,410,480,550,620)); out['far'].append(f'<polyline points="{rail}" stroke="{p["gold"]}" stroke-width="2" fill="none"/>')
    else:
        pts=f'{groundline} 960,540 0,540'; out['walk'].append(f'<polygon points="{pts}" fill="{p["earth"]}" stroke="{p["ink"]}" stroke-width="3"/><polygon points="{pts}" fill="url(#etch)"/>')
    out['walk'].append(f'<polyline points="{groundline}" fill="none" stroke="{p["gold"]}" stroke-width="2" opacity=".7"/>')
    for j in range(90):
        x=rng.randrange(0,960); y=rng.randrange(g+24,528)
        if r['bridge'] and 315<x<645: continue
        out['walk'].append(f'<path d="M{x} {y} q10 -6 22 0" fill="none" stroke="{p["ink"]}" opacity=".45"/>')
    for n in r['props']: out[n['layer']].append(_scene_prop(s,n))
    # Authored scene-specific motifs are deliberately distinct from reused WVF03 props.
    if idx==3:
        out['mid'].append(f'<g fill="{p["wood"]}" stroke="{p["ink"]}" stroke-width="3"><rect x="455" y="{g-92}" width="150" height="13" rx="3"/><path d="M470 {g-79} V{g} H481 V{g-79} M581 {g-79} V{g} H592 V{g-79}"/><circle cx="520" cy="{g-114}" r="20" fill="{p["gold"]}"/><circle cx="520" cy="{g-114}" r="8" fill="{p["deep"]}"/></g>')
    elif idx==5:
        out['mid'].append(f'<circle cx="660" cy="{g-113}" r="90" fill="none" stroke="{p["accent"]}" stroke-width="3" opacity=".65"/><circle cx="660" cy="{g-113}" r="77" fill="none" stroke="{p["gold"]}" stroke-dasharray="4 9" opacity=".7"/>')
    elif idx==6:
        out['mid'].append(f'<g stroke="{p["ink"]}" stroke-width="2" fill="{p["wood"]}"><ellipse cx="500" cy="{g-70}" rx="84" ry="19"/><path d="M486 {g-66} L480 {g-3} H520 L514 {g-66} Z"/><ellipse cx="500" cy="{g-5}" rx="36" ry="7"/><path d="M475 {g-76} q-8 -30 24 -31 q31 0 24 31 Z" fill="{p["gold"]}"/><path d="M523 {g-94} q29 -8 14 13" fill="none"/><path d="M475 {g-96} l-18 -8 14 20" fill="{p["gold"]}"/><circle cx="499" cy="{g-110}" r="4" fill="{p["gold"]}"/></g>')
    for a in r['actors']: out['actors'].append(_scene_actor(s,a))
    for n in r['lights']: out['effects'].append(f'<ellipse cx="{n["x"]}" cy="{n["y"]}" rx="{n["radius"]}" ry="{n["radius"]}" fill="url(#halo)"/>')
    for j in range(22):
        x=rng.randrange(30,930); y=rng.randrange(55,g-8); out['effects'].append(f'<circle cx="{x}" cy="{y}" r="{1+j%3*.4}" fill="{p["light"]}" opacity=".65"/>')
    if r['dusk']: out['effects'].append(f'<rect width="960" height="540" fill="{p["deep"]}" opacity=".12"/>')
    # Illustrated frame: does not obscure walkable region.
    out['foreground'].append(f'<rect x="10" y="10" width="940" height="520" rx="12" fill="none" stroke="{p["gold"]}" stroke-width="1.5" opacity=".6"/><path d="M20 60 Q20 20 60 20 M900 20 Q940 20 940 60 M20 480 Q20 520 60 520 M900 520 Q940 520 940 480" fill="none" stroke="{p["gold"]}" stroke-width="3"/>')
    out['ui_anchors'].append(f'<g font-family="Georgia,serif" fill="{p["paper"]}"><rect x="26" y="25" width="380" height="58" rx="6" fill="{p["deep"]}" stroke="{p["gold"]}" opacity=".86"/><text x="41" y="49" font-size="20">{html.escape(r["family"])}</text><text x="41" y="69" font-size="12">Roots of Possibilities · study {r["variant"]+1:02d} · candidate scene</text></g>')
    # Keep a single defs source for composite; individual transparent layer exports need definitions too.
    return {k:''.join(v) for k,v in out.items()}

def scene_svg(s,r):
    layers=scene_layers(s,r); return _svg(''.join(layers[k] for k in SCENE_LAYERS))

def _scene_row(s,name,variant):
    r=make_scene(s,name,variant); a=assess_scene(s,r); return {'recipe':r,'assessment':a,'state':'candidate' if a['pass'] else 'structural_reject','svg_sha256':digest(scene_svg(s,r).encode())}

class SceneFoundry:
    def __init__(self,root='wvf07_data',shape_root=None,animation_root=None):
        self.root=pathlib.Path(root); self.path=self.root/'scene_archive.json'
        if self.path.exists():
            obj=json.loads(self.path.read_text()); self.data=obj['data']
            if obj['sha256']!=digest(self.data): raise ValueError('Scene archive checksum mismatch')
            if shape_root or animation_root:
                # Existing snapshots cannot silently change; explicit matching full snapshot only.
                if scene_source(shape_root,animation_root)!=self.data['source']: raise ValueError('Source mismatch; create a new scene archive')
            self.verify()
        else:
            self.data={'schema':SCENE_SCHEMA,'engine':SCENE_ID,'source':scene_source(shape_root,animation_root),'rows':{},'events':[],'cursor':0}; self.save()
    def save(self): atomic(self.path,{'data':self.data,'sha256':digest(self.data)})
    def event(self,kind,**kw):
        es=self.data['events']; e={'seq':len(es),'prev':es[-1]['hash'] if es else None,'kind':kind,**kw}; e['hash']=digest(e); es.append(e)
    def add(self,name,variant,scheduled=False):
        row=_scene_row(self.data['source'],name,variant); k=digest(row['recipe']); fresh=k not in self.data['rows']
        if fresh: self.data['rows'][k]=row; self.event('trial',id=k,scheduled=scheduled,record=digest(row))
        else: self.event('recall',id=k,scheduled=scheduled)
        if scheduled: self.data['cursor']+=1
        return k,fresh
    def explore(self,n):
        if not 0<=n<=SCENE_LIMIT: raise ValueError('Budget 0..48')
        for _ in range(n):
            i=self.data['cursor']
            if i>=SCENE_LIMIT: break
            self.add(SCENE_NAMES[i%len(SCENE_NAMES)],i//len(SCENE_NAMES),True)
        self.save(); return self.status()
    def custom(self,name,variant):
        k,fresh=self.add(name,variant); self.save(); return {'id':k,'new':fresh,'assessment':self.data['rows'][k]['assessment']}
    def review(self,short,state,note):
        ids=[k for k in self.data['rows'] if k.startswith(short)]
        if len(ids)!=1: raise ValueError('Use unique scene ID')
        k=ids[0]; row=self.data['rows'][k]; old=row['state']
        if state not in REVIEW_STATES.get(old,()) or not note.strip(): raise ValueError('Invalid review or empty note')
        if state=='published' and row['assessment']['unpublished_dependencies']: raise ValueError('Publish source prop and motion dependencies first, then create a new scene archive from the updated source archives')
        row['state']=state; self.event('review',id=k,previous=old,state=state,note=note); self.save(); return {'id':k,'state':state}
    def status(self):
        rows=list(self.data['rows'].values()); props=[n['ref'] for v in rows for n in v['recipe']['props']]; motions=[a['ref'] for v in rows for a in v['recipe']['actors']]
        return {'build':SCENE_BUILD,'cursor':self.data['cursor'],'frontier':SCENE_LIMIT,'counts':dict(collections.Counter(v['state'] for v in rows)),'scene_families':len(set(v['recipe']['family'] for v in rows)),'prop_instances':len(props),'distinct_prop_recipes':len(set(props)),'prop_reuses':len(props)-len(set(props)),'actor_instances':len(motions),'distinct_primary_motion_recipes':len(set(motions)),'structural_checks':sum(v['assessment']['checks'] for v in rows),'walk_anchors':sum(len(v['recipe']['anchors']) for v in rows),'lights':sum(len(v['recipe']['lights']) for v in rows),'recalls':sum(e['kind']=='recall' for e in self.data['events']),'source_shape_archive':self.data['source']['shape_archive'],'source_animation_archive':self.data['source']['animation_archive'],'archive':str(self.path)}
    def verify(self):
        d=self.data; s=d['source']
        if d['schema']!=SCENE_SCHEMA or d['engine']!=SCENE_ID: raise ValueError('Scene version mismatch')
        for k,v in s['props'].items():
            if digest(v['recipe'])!=k or not check_recipe(v['recipe'])['pass']: raise ValueError('Source prop mismatch')
        a=s['animation_source']; bases=[a['bases'][k] for k in a['base_order']]
        if any(digest(b)!=k for k,b in a['bases'].items()) or a['identities']!={f:identity(f,a['seed'],bases) for f in FAMILY_NAMES}: raise ValueError('Source identity mismatch')
        for k,v in s['motions'].items():
            r=v['recipe']; expected=make_animation(a,r['family'],r['clip'],r['facing'],r['tempo'])
            if digest(r)!=k or expected['recipe']!=r or not expected['assessment']['pass']: raise ValueError('Source animation mismatch')
        states={}; cursor=0; prev=None
        for i,e in enumerate(d['events']):
            if e['seq']!=i or e['prev']!=prev or e['hash']!=digest({k:v for k,v in e.items() if k!='hash'}): raise ValueError('Scene event chain mismatch')
            prev=e['hash']; k=e['id']; row=d['rows'][k]; r=row['recipe']
            if e['kind'] in ('trial','recall'):
                if e['scheduled']:
                    if cursor>=SCENE_LIMIT or (r['family'],r['variant'])!=(SCENE_NAMES[cursor%len(SCENE_NAMES)],cursor//len(SCENE_NAMES)): raise ValueError('Scene frontier mismatch')
                    cursor+=1
                if e['kind']=='recall':
                    if k not in states: raise ValueError('Unknown recall')
                    continue
                expected=_scene_row(s,r['family'],r['variant']); state=expected['state']
                if k in states or digest(expected['recipe'])!=k or expected!=dict(row,state=state) or e['record']!=digest(expected): raise ValueError('Scene recipe replay mismatch')
                states[k]=state
            elif e['kind']=='review':
                if states.get(k)!=e['previous'] or e['state'] not in REVIEW_STATES.get(e['previous'],()) or not e['note'].strip() or (e['state']=='published' and row['assessment']['unpublished_dependencies']): raise ValueError('Scene review mismatch')
                states[k]=e['state']
            else: raise ValueError('Unknown scene event')
        if states!={k:r['state'] for k,r in d['rows'].items()} or cursor!=d['cursor']: raise ValueError('Scene archive state mismatch')
        return {'result':'PASS','recipes':len(states),'events':len(d['events']),'archive_sha256':digest(d)}
    def export(self,png=False):
        self.verify(); out=self.root/'exports'; s=self.data['source']; entries=[]; cache={}
        if png: import cairosvg
        for k,row in self.data['rows'].items():
            if not row['assessment']['pass']: continue
            r=row['recipe']; folder='published' if row['state']=='published' else 'candidates'; prefix=f'scenes/{folder}/{k[:20]}'; layers=scene_layers(s,r); full=scene_svg(s,r).encode(); filewrite(out/(prefix+'.svg'),full)
            # Background composite includes walk surface; actors and foreground remain separate for playback.
            defs=layers['background'].split('</defs>',1)[0]+'</defs>'
            back=_svg(''.join(layers[q] for q in ('background','far','mid','walk'))).encode(); front=_svg(defs+layers['foreground']+layers['ui_anchors']).encode(); fx=_svg(defs+layers['effects']).encode()
            files={}
            for label,raw in [('back',back),('front',front),('effects',fx)]:
                rel=prefix+'_'+label+'.svg'; filewrite(out/rel,raw); files[label]={'path':rel,'sha256':digest(raw)}
            item={'id':k,'family':r['family'],'variant':r['variant'],'state':row['state'],'svg':prefix+'.svg','sha256':digest(full),'layers':files,'path':r['path'],'anchors':r['anchors'],'lights':r['lights'],'encounter_zone':r['encounter_zone'],'actors':r['actors'],'props':r['props'],'assessment':row['assessment']}
            if png:
                raw=cairosvg.svg2png(bytestring=full); rel=prefix+'.png'; filewrite(out/rel,raw); item.update(png=rel,png_sha256=digest(raw))
            entries.append(item)
            for a in r['actors']:
                for ref in (a[k] for k in ('ref','idle_ref','walk_ref','idle_left_ref','walk_left_ref') if k in a):
                    if ref in cache: continue
                    m=s['motions'][ref]['recipe']; frames=clip_frames(s['animation_source'],m); n=len(frames); tile=192; cols=4; w=tile*cols; h=tile*((n+cols-1)//cols); rects=[[i%cols*tile,i//cols*tile,tile,tile] for i in range(n)]
                    body=''.join(f'<g transform="translate({x} {y}) scale(.5)">{sprite_body(f)}</g>' for f,(x,y,_,_) in zip(frames,rects)); raw=f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{body}</svg>'.encode(); rel=f'motion/{ref[:24]}.svg'; filewrite(out/rel,raw); meta={'svg':rel,'sha256':digest(raw),'size':[w,h],'frames':rects,'frame_ms':m['frame_ms'],'loop':m['loop'],'state':s['motions'][ref]['state']}
                    if png:
                        raw=cairosvg.svg2png(bytestring=raw); rel=rel[:-4]+'.png'; filewrite(out/rel,raw); meta.update(png=rel,png_sha256=digest(raw))
                    cache[ref]=meta
        manifest={'schema':'wabbit.visual.scene-export/1','build':SCENE_BUILD,'archive_sha256':digest(self.data),'size':[960,540],'entries':entries,'motions':cache,'note':'Only published scenes/dependencies are approved for main-game use. Preview movement is authored route interpolation, not native EIE motion or collision physics.'}
        atomic(out/'manifest.json',manifest); filewrite(out/'gallery.html',SCENE_GALLERY.encode()); return {'scenes':len(entries),'motion_atlases':len(cache),'gallery':str(out/'gallery.html')}

SCENE_GALLERY=r'''<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>WVF 07 · World Workshop</title><style>body{background:#201914;color:#efd7ae;font:16px Georgia;margin:16px}button,select{font:inherit;background:#3d2d22;color:#efd7ae;border:1px solid #ad8651;border-radius:6px;padding:8px;margin:3px}main{max-width:1100px;margin:auto}.stage{position:relative;aspect-ratio:16/9;overflow:hidden;border:1px solid #ad8651;background:#201914}.stage>img{position:absolute;width:100%;height:100%;inset:0}.actor{position:absolute;overflow:hidden;will-change:transform;pointer-events:none}.actor img{position:absolute;max-width:none;left:0;top:0;will-change:transform}.fx{animation:flicker 3.7s ease-in-out infinite alternate;pointer-events:none}@keyframes flicker{from{opacity:.58}to{opacity:1}}.paused .fx{animation-play-state:paused}#cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:8px}#cards button{padding:5px;text-align:left}#cards img{width:100%;display:block}#info{font:13px monospace;white-space:pre-wrap}a{color:#f4d094}</style></head><body><main><h1>Wabbit Visual Foundry · World Workshop</h1><p>Actual engine-rendered candidate scenes. Explore the authored walk route, watch earlier motion recipes, inspect anchors and switch worlds. No game save is modified.</p><label>Realm <select id="family"></select></label><label>Variation <select id="variant"></select></label><button id="pause">Pause</button><button id="replay">Replay</button><div class="stage" id="stage"></div><div id="travel"></div><p id="info"></p><a id="open" target="_blank">Open still image</a><h2>Scene catalogue</h2><div id="cards"></div></main><script>
const $=s=>document.getElementById(s);let m,entry,actors=[],time=0,last=null,playing=true,playerX=0,targetX=0,moveClock=0,facingLeft=false;
function options(id,a){$(id).replaceChildren(...a.map(v=>{let o=document.createElement('option');o.value=o.textContent=v;return o}))}
function picture(path,cls){let im=document.createElement('img');im.src=path;im.alt='';if(cls)im.className=cls;return im}
function height(x){let p=entry.path;for(let i=1;i<p.length;i++){if(x<=p[i][0])return p[i-1][1]+(p[i][1]-p[i-1][1])*(x-p[i-1][0])/(p[i][0]-p[i-1][0])}return p[p.length-1][1]}
function select(e){entry=e;time=0;moveClock=0;facingLeft=false;playerX=targetX=e.actors[0].x;actors=[];$('stage').replaceChildren(picture(e.layers.back.path));for(const a of e.actors){let box=document.createElement('div');box.className='actor';let im=picture('');im.removeAttribute('src');box.append(im);$('stage').append(box);actors.push({a,box,im,ref:null,frame:-1})}$('stage').append(picture(e.layers.front.path),picture(e.layers.effects.path,'fx'));$('travel').replaceChildren(...e.anchors.map(a=>{let b=document.createElement('button');b.textContent='Walk to '+a.name.replaceAll('_',' ');b.onclick=()=>{if(a.x!==playerX)facingLeft=a.x<playerX;targetX=a.x;playing=true;$('stage').classList.remove('paused');$('pause').textContent='Pause'};return b}));$('family').value=e.family;$('variant').value=e.variant+1;$('open').href=e.png||e.svg;$('info').textContent=e.state+' · '+e.id.slice(0,12)+' · '+e.props.length+' props · '+e.actors.length+' actors · '+e.assessment.checks+' checks\n'+(e.encounter_zone?'Guardian staging zone: '+e.encounter_zone.join('–'):'')+'\nArtistic review required; movement preview is not collision simulation.';draw()}
function draw(){if(!entry)return;for(let j=0;j<actors.length;j++){let p=actors[j],a=p.a,isPlayer=j===0,walking=isPlayer&&Math.abs(targetX-playerX)>.1,ref=isPlayer?(walking?(facingLeft?a.walk_left_ref:a.walk_ref):(facingLeft?a.idle_left_ref:a.idle_ref)):a.ref,clip=m.motions[ref],x=isPlayer?playerX:a.x,y=isPlayer?height(x):a.y;let tile=192,scale=a.scale*2,w=tile*scale,h=w;let frame=Math.floor((isPlayer&&walking?moveClock:time)/clip.frame_ms);frame=clip.loop?frame%clip.frames.length:Math.min(frame,clip.frames.length-1);if(p.ref!==ref){p.ref=ref;p.im.src=clip.png||clip.svg;p.im.style.width=(clip.size[0]/tile*100)+'%';p.frame=-1}if(frame!==p.frame){let [sx,sy]=clip.frames[frame];p.im.style.transform='translate('+(-sx/clip.size[0]*100)+'%,'+(-sy/clip.size[1]*100)+'%)';p.frame=frame}p.box.style.width=(w/960*100)+'%';p.box.style.height=(h/540*100)+'%';p.box.style.left=((x-a.pivot[0]*a.scale)/960*100)+'%';p.box.style.top=((y-a.pivot[1]*a.scale)/540*100)+'%'}}
function tick(now){let dt=last===null?0:Math.min(now-last,80);last=now;if(playing){time+=dt;if(Math.abs(targetX-playerX)>.1){moveClock+=dt;playerX+=Math.sign(targetX-playerX)*Math.min(Math.abs(targetX-playerX),dt*.13)}draw()}requestAnimationFrame(tick)}
fetch('manifest.json').then(r=>{if(!r.ok)throw Error(r.status);return r.json()}).then(v=>{m=v;if(!m.entries.length){$('info').textContent='No accepted scene candidates. Explore and export first.';return}options('family',[...new Set(m.entries.map(e=>e.family))]);options('variant',[1,2,3,4,5,6]);function change(){let e=m.entries.find(e=>e.family===$('family').value&&e.variant+1===Number($('variant').value));if(e)select(e);else $('info').textContent='Variation not exported'}$('family').onchange=change;$('variant').onchange=change;$('pause').onclick=()=>{playing=!playing;$('stage').classList.toggle('paused',!playing);$('pause').textContent=playing?'Pause':'Resume'};$('replay').onclick=()=>{select(entry);playing=true;$('stage').classList.remove('paused');$('pause').textContent='Pause'};for(const e of m.entries.filter(e=>e.variant===0)){let b=document.createElement('button'),im=picture(e.png||e.svg);b.append(im,document.createTextNode(e.family));b.onclick=()=>select(e);$('cards').append(b)}select(m.entries[0]);requestAnimationFrame(tick)}).catch(e=>$('info').textContent='Open gallery through a local HTTP server. '+e)
</script></body></html>'''

def scene_main():
    if len(sys.argv)>1 and sys.argv[1]=='animation': del sys.argv[1]; return animation_main()
    if len(sys.argv)>1 and sys.argv[1] in ('sprite','grammar','style'): return animation_main()
    p=argparse.ArgumentParser(description=SCENE_BUILD); p.add_argument('--data',default='wvf07_data'); p.add_argument('--shape-data'); p.add_argument('--animation-data'); sub=p.add_subparsers(dest='command',required=True)
    for name in ('init','status','verify'): sub.add_parser(name)
    a=sub.add_parser('explore'); a.add_argument('count',type=int,nargs='?',default=8)
    a=sub.add_parser('compose'); a.add_argument('family',choices=SCENE_NAMES); a.add_argument('--variant',type=int,default=1,choices=range(1,7))
    a=sub.add_parser('export'); a.add_argument('--png',action='store_true')
    a=sub.add_parser('review'); a.add_argument('id'); a.add_argument('state',choices=('candidate','verified','published','rejected')); a.add_argument('--note',required=True)
    a=p.parse_args(); f=SceneFoundry(a.data,a.shape_data,a.animation_data)
    if a.command=='explore': result=f.explore(a.count)
    elif a.command=='compose': result=f.custom(a.family,a.variant-1)
    elif a.command=='verify': result=f.verify()
    elif a.command=='review': result=f.review(a.id,a.state,a.note)
    elif a.command=='export': result=f.export(a.png)
    else: result=f.status()
    print(json.dumps(result,indent=2,ensure_ascii=False)); return 0

# WVF 10: visual evaluation and reversible refinement.
VERIFY_BUILD='WVF 10 / v0.10.0 / Visual Verification Core'
VERIFY_SCHEMA='wabbit.visual.verification/1'
METHODS=('contrast','hatch','grain')
TRANSITIONS={('candidate','reviewed'),('candidate','rejected'),('reviewed','rejected'),('rejected','candidate')}
def checked(path):
    obj=json.loads(pathlib.Path(path).read_text()); d=obj['data']
    if digest(d)!=obj['sha256']: raise ValueError('Source archive checksum mismatch')
    return d,obj['sha256']
def png_bytes(im):
    b=io.BytesIO(); im.save(b,format='PNG'); return b.getvalue()
def measure_visual(raw,kind,frames=None):
    from PIL import Image
    if len(raw)>MAX_BYTES: raise ValueError('Image too large')
    with Image.open(io.BytesIO(raw)) as src:
        if src.width*src.height>MAX_PIXELS: raise ValueError('Image too large')
        im=src.convert('RGBA')
    w,h=im.size; boxes=frames if kind=='animation' else [[0,0,w,h]]
    if not boxes or len(boxes)>256: raise ValueError('Frame count')
    issues=[]; observations=[]; coverage=[]; samples=sorted(set([0,len(boxes)//2,len(boxes)-1]))
    for i,rect in enumerate(boxes):
        x,y,a,b=rect
        if min(x,y)<0 or min(a,b)<=0 or x+a>w or y+b>h: raise ValueError('Frame outside image')
        tile=im.crop((x,y,x+a,y+b)); alpha=tile.getchannel('A').point(lambda v:255 if v>=128 else 0); bb=alpha.getbbox(); c=alpha.histogram()[255]/(a*b); coverage.append(round(c,6))
        if not bb or c<.005: issues.append('empty_frame:'+str(i))
        elif kind!='scene' and (bb[0]==0 or bb[1]==0 or bb[2]==a or bb[3]==b): issues.append('frame_boundary:'+str(i))
        elif kind=='scene' and c<.98: issues.append('transparent_scene:'+str(i))
        if i in samples and bb and c>=.005: observations.append(observe(png_bytes(tile)))
    if not observations: issues.append('no_style_samples')
    elif all(o['luminance_sd']<1 for o in observations): issues.append('uniform_image')
    return {'size':[w,h],'frames':len(boxes),'sampled':samples,'coverage':[min(coverage),max(coverage)],'issues':issues,'observations':observations}
def score_visual(m,p,structural):
    issues=list(m['issues']); obs=m['observations']; gaps={}; score=None; pd=None
    if structural is not True: issues.append('unverified_source_structure')
    if obs and p and p['references']:
        pd=round(sum(compare(o,p)['palette_distance'] for o in obs)/len(obs),6)
        for k,floor in zip(('mean_luminance','luminance_sd','dark_share','light_share','edge_proxy'),(24,18,.12,.12,.06)):
            r=p['ranges'][k]; v=sum(o[k] for o in obs)/len(obs); gaps[k]=round(min(1,abs(v-r['mean'])/(2*max(floor,(r['max']-r['min'])/2))),6)
        score=round(100*max(0,1-.45*min(1,pd/.30)-.55*sum(gaps.values())/len(gaps)),2)
    return {'technical':'blocked' if issues else 'pass','issues':issues,'score':score,'palette_distance':pd,'metric_gaps':gaps}
def refine_visual(raw,method):
    from PIL import Image,ImageEnhance,ImageDraw,ImageChops,ImageOps
    with Image.open(io.BytesIO(raw)) as src: im=src.convert('RGBA')
    alpha=im.getchannel('A'); rgb=im.convert('RGB'); w,h=im.size
    if method=='contrast': rgb=ImageEnhance.Contrast(rgb).enhance(1.16)
    elif method=='hatch':
        mask=Image.new('L',(w,h)); d=ImageDraw.Draw(mask)
        for k in range(-h,w,7): d.line((k,0,k+h,h),fill=255)
        for k in range(0,w+h,11): d.line((k,0,k-h,h),fill=130)
        strength=ImageOps.grayscale(rgb).point(lambda v:max(0,min(54,int((178-v)*.32))))
        rgb=Image.composite(Image.new('RGB',(w,h),(30,22,20)),rgb,ImageChops.multiply(mask,strength))
    elif method=='grain':
        g=Image.new('L',(w,h)); g.putdata([128+((x*73+y*151+(x*y)%43)%19)-9 for y in range(h) for x in range(w)]); rgb=ImageChops.add(rgb,Image.merge('RGB',(g,g,g)),offset=-128)
    else: raise ValueError('Unknown method')
    rgb.putalpha(alpha); return png_bytes(rgb)
class VerificationFoundry:
    def __init__(self,root='wvf10_data',style_root=None):
        self.root=pathlib.Path(root); self.path=self.root/'verification_archive.json'; self.blobs=self.root/'blobs'; self.cache={}
        if self.path.exists():
            self.data,_=checked(self.path); self.verify()
            if style_root: raise ValueError('Reference snapshot frozen')
        else:
            p={}; sha=None
            if style_root:
                d,sha=checked(pathlib.Path(style_root)/'wvf_style_memory.json'); p=profiles(d['assets'])['categories']
            self.data={'schema':VERIFY_SCHEMA,'build':VERIFY_BUILD,'reference_sha256':sha,'profiles':p,'rows':{},'events':[]}; self.save()
    def save(self): atomic(self.path,{'data':self.data,'sha256':digest(self.data)})
    def event(self,kind,**kw):
        es=self.data['events']; e={'seq':len(es),'prev':es[-1]['hash'] if es else None,'kind':kind,**kw}; e['hash']=digest(e); es.append(e)
    def measure(self,raw,meta):
        k=digest([digest(raw),meta['kind'],meta.get('frames')]); m=self.cache.get(k)
        if m is None: m=self.cache[k]=measure_visual(raw,meta['kind'],meta.get('frames'))
        return m
    def score(self,m,meta): return score_visual(m,self.data['profiles'].get('world' if meta['kind']=='scene' else 'character'),meta['structural'])
    def image(self,r): return (self.blobs/(r['image_sha256']+'.png')).read_bytes()
    def record(self,raw,meta):
        k=digest([meta,digest(raw)]); rows=self.data['rows']
        if k in rows: self.event('recall',id=k); return k
        m=self.measure(raw,meta); result=self.score(m,meta); r={'meta':meta,'image_sha256':digest(raw),'measurement':m,'result':result,'state':'candidate' if result['technical']=='pass' else 'blocked'}
        filewrite(self.blobs/(r['image_sha256']+'.png'),raw); rows[k]=r; self.event('trial',id=k,record=digest(r)); return k
    def import_build(self,root,kind):
        root=pathlib.Path(root); d,sha=checked(root/(kind+'_archive.json')); ex=root/'exports'; m=json.loads((ex/'manifest.json').read_text()); cls={'scene':SceneFoundry,'sprite':SpriteFoundry,'animation':AnimationFoundry}[kind]
        if m['archive_sha256']!=sha: raise ValueError('Export/archive mismatch')
        cls(root).verify(); seen=set(); prepared=[]
        for e in m['entries']:
            k=e['id']; r=d['rows'][k]
            if k in seen or e['assessment']!=r['assessment'] or e['state']!=r['state'] or digest(r['recipe'])!=k: raise ValueError('Manifest recipe mismatch')
            seen.add(k); pic=e['atlas'] if kind=='animation' else e; path=(ex/pic['png']).resolve()
            if not path.is_relative_to(ex.resolve()): raise ValueError('Unsafe path')
            raw=path.read_bytes()
            if digest(raw)!=pic['png_sha256']: raise ValueError('Raster hash mismatch')
            meta={'kind':kind,'family':e['family'],'label':e.get('clip',e.get('pose',e['family'])),'source_id':k,'source_archive':sha,'source_state':r['state'],'structural':r['assessment']['pass'],'variant':e.get('variant'),'facing':e.get('facing'),'tempo':e.get('tempo'),'method':'original'}
            if kind=='animation':
                meta['frames']=[f['rect'] for f in e['frames']]; meta['frame_ms']=e['frame_ms']
                if len(meta['frames'])!=r['assessment']['frames_checked'] or meta['frame_ms']<=0 or e['duration_ms']!=len(meta['frames'])*meta['frame_ms']: raise ValueError('Animation metadata mismatch')
            prepared.append((raw,meta))
        for raw,meta in prepared: self.record(raw,meta)
        self.save(); return self.status()
    def refine(self):
        for k,r in list(self.data['rows'].items()):
            m=r['meta']
            if m['kind']=='scene' and m['method']=='original' and m['variant']==0 and r['result']['technical']=='pass':
                for method in METHODS: self.record(refine_visual(self.image(r),method),dict(m,method=method,parent=k,source_state='candidate'))
        self.save(); return self.status()
    def review(self,prefix,state,note):
        ids=[k for k in self.data['rows'] if k.startswith(prefix)]
        if len(ids)!=1 or not note.strip(): raise ValueError('Unique ID and note required')
        k=ids[0]; r=self.data['rows'][k]; old=r['state']
        if (old,state) not in TRANSITIONS or r['result']['technical']!='pass': raise ValueError('Review transition blocked; publication belongs to source engine')
        r['state']=state; self.event('review',id=k,previous=old,state=state,note=note); self.save(); return self.status()
    def status(self):
        rs=self.data['rows']; vs=[r for r in rs.values() if r['meta'].get('parent')]; better=sum(r['result']['score'] is not None and rs[r['meta']['parent']]['result']['score'] is not None and r['result']['score']>rs[r['meta']['parent']]['result']['score'] for r in vs)
        return {'build':VERIFY_BUILD,'records':len(rs),'by_kind':dict(collections.Counter(r['meta']['kind'] for r in rs.values() if r['meta']['method']=='original')),'technical':dict(collections.Counter(r['result']['technical'] for r in rs.values())),'states':dict(collections.Counter(r['state'] for r in rs.values())),'refinement_trials':len(vs),'proxy_improvements':better,'reference_counts':{k:v['references'] for k,v in self.data['profiles'].items()},'recalls':sum(e['kind']=='recall' for e in self.data['events'])}
    def verify(self,pixels=False):
        d=self.data; states={}; prev=None
        if d['schema']!=VERIFY_SCHEMA or d['build']!=VERIFY_BUILD: raise ValueError('Schema mismatch')
        for i,e in enumerate(d['events']):
            if e['seq']!=i or e['prev']!=prev or digest({k:v for k,v in e.items() if k!='hash'})!=e['hash']: raise ValueError('Event chain mismatch')
            prev=e['hash']; k=e['id']; r=d['rows'][k]; m=r['meta']
            if e['kind']=='trial':
                if k in states or k!=digest([m,r['image_sha256']]): raise ValueError('Identity mismatch')
                result=self.score(r['measurement'],m); state='candidate' if result['technical']=='pass' else 'blocked'
                if result!=r['result'] or e['record']!=digest(dict(r,state=state)): raise ValueError('Score replay mismatch')
                raw=self.image(r)
                if digest(raw)!=r['image_sha256']: raise ValueError('Image checksum mismatch')
                if m.get('parent'):
                    parent=d['rows'][m['parent']]
                    if m['parent'] not in states or m['method'] not in METHODS or m!=dict(parent['meta'],method=m['method'],parent=m['parent'],source_state='candidate'): raise ValueError('Refinement lineage mismatch')
                    if pixels and refine_visual(self.image(parent),m['method'])!=raw: raise ValueError('Refinement replay mismatch')
                if pixels and self.measure(raw,m)!=r['measurement']: raise ValueError('Pixel replay mismatch')
                states[k]=state
            elif e['kind']=='recall':
                if k not in states: raise ValueError('Unknown recall')
            elif e['kind']=='review':
                if states.get(k)!=e['previous'] or (e['previous'],e['state']) not in TRANSITIONS or not e['note'].strip() or r['result']['technical']!='pass': raise ValueError('Review replay mismatch')
                states[k]=e['state']
            else: raise ValueError('Unknown event')
        if states!={k:r['state'] for k,r in d['rows'].items()}: raise ValueError('State mismatch')
        return {'result':'PASS','records':len(states),'pixel_recomputed':pixels,'archive_sha256':digest(d)}
    def export(self):
        self.verify(); out=self.root/'exports'; rs=self.data['rows']; status=self.status(); groups=collections.defaultdict(list)
        for k,r in rs.items():
            if r['meta'].get('parent'): groups[r['meta']['parent']].append((k,r))
        def tile(k,r):
            m=r['meta']; v=r['result']; s=v['score']; delta=''
            if m.get('parent') and s is not None: delta=' · Δ %+.2f'%(s-rs[m['parent']]['result']['score'])
            return '<article><img loading="lazy" src="../blobs/'+r['image_sha256']+'.png" alt=""><b>'+html.escape(m['family']+' · '+m['method'])+'</b><p>'+str(s)+' / 100'+delta+' · '+v['technical']+'</p><small>'+k[:16]+' · '+r['state']+'</small></article>'
        content=''.join('<h2>'+html.escape(rs[k]['meta']['family'])+'</h2><section>'+tile(k,rs[k])+''.join(tile(i,r) for i,r in v)+'</section>' for k,v in groups.items()); table=''.join('<tr><td>'+html.escape(r['meta']['kind'])+'</td><td>'+html.escape(r['meta']['family']+' / '+r['meta']['label'])+'</td><td>'+str(r['result']['score'])+'</td><td>'+r['result']['technical']+'</td><td>'+k[:16]+'</td></tr>' for k,r in rs.items() if r['meta']['method']=='original')
        page='''<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>WVF 10 · Visual Review</title><style>body{background:#211914;color:#f0d9b2;font:16px Georgia;margin:20px}main{max-width:1200px;margin:auto}section{display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:12px}article{background:#33271e;border:1px solid #9e7949;padding:9px;border-radius:8px}img{width:100%;display:block}table{border-collapse:collapse;width:100%;font-size:14px}td,th{padding:6px;border-bottom:1px solid #725337;text-align:left}small{font:12px monospace}pre{white-space:pre-wrap}</style><main><h1>Wabbit Visual Foundry · Visual Verification</h1><p>Measured reference similarity, not artistic quality or approval. Compare alternatives; nothing is published automatically.</p><pre>'''+html.escape(json.dumps(status,indent=2))+'</pre>'+content+'<h2>Source catalogue</h2><table><tr><th>Kind</th><th>Family / recipe</th><th>Proxy score</th><th>Technical</th><th>ID</th></tr>'+table+'</table></main>'
        filewrite(out/'gallery.html',page.encode()); atomic(out/'report.json',{'status':status,'rows':{k:{'meta':r['meta'],'result':r['result'],'state':r['state'],'image_sha256':r['image_sha256']} for k,r in rs.items()}}); return {'gallery':str(out/'gallery.html')}
def verification_main():
    if len(sys.argv)>1 and sys.argv[1]=='scene': del sys.argv[1]; return scene_main()
    if len(sys.argv)>1 and sys.argv[1] in ('animation','sprite','grammar','style'): return scene_main()
    p=argparse.ArgumentParser(description=VERIFY_BUILD); p.add_argument('--data',default='wvf10_data'); p.add_argument('--style-data'); sub=p.add_subparsers(dest='command',required=True)
    for n in ('status','init','refine','export'): sub.add_parser(n)
    a=sub.add_parser('verify'); a.add_argument('--pixels',action='store_true')
    a=sub.add_parser('import-build'); a.add_argument('kind',choices=('scene','sprite','animation')); a.add_argument('path')
    a=sub.add_parser('review'); a.add_argument('id'); a.add_argument('state',choices=('reviewed','rejected','candidate')); a.add_argument('--note',required=True)
    a=p.parse_args(); f=VerificationFoundry(a.data,a.style_data)
    if a.command=='import-build': result=f.import_build(a.path,a.kind)
    elif a.command=='refine': result=f.refine()
    elif a.command=='verify': result=f.verify(a.pixels)
    elif a.command=='export': result=f.export()
    elif a.command=='review': result=f.review(a.id,a.state,a.note)
    else: result=f.status()
    print(json.dumps(result,indent=2)); return 0

# WVF 11: cumulative visual catalogue and optional Nexus exchange.
import re,sys
NEXUS_BUILD='WVF 11 / v0.11.0 / Nexus Integration'
QUALITY={'potato':(1,4,8,0),'mobile':(1,2,12,25),'standard':(3,4,24,60),'high':(1,1,30,80),'ultra':(1,1,60,100),'dreamland':(1,1,60,100)}
TREATMENTS=('original','best','contrast','grain','hatch')
WORKLOAD={'paused':0,'background':1,'balanced':4,'workshop':16}
DEFAULT_SETTINGS={'quality':'standard','style':'original','discovery':'background','effects':60,'preview':False}
def settings_view(s):
    if set(s)!=set(DEFAULT_SETTINGS) or s['quality'] not in QUALITY or s['style'] not in TREATMENTS or s['discovery'] not in WORKLOAD or type(s['effects']) is not int or not 0<=s['effects']<=100 or type(s['preview']) is not bool:raise ValueError('Invalid graphics settings')
    n,d,fps,cap=QUALITY[s['quality']];return dict(s,scale=[n,d],fps=fps,effective_effects=min(cap,s['effects']),job_budget=WORKLOAD[s['discovery']])
def load_catalogue(out):
    d,_=checked(pathlib.Path(out)/'manifest.json')
    if d['schema']!='wvf.nexus.catalogue/1':raise ValueError('Catalogue version mismatch')
    return d

def export_catalogue(data,out):
    from PIL import Image
    f=VerificationFoundry(data); proof=f.verify();out=pathlib.Path(out);assets=out/'assets';assets.mkdir(parents=True,exist_ok=True);records={};cache={}
    for k,r in f.data['rows'].items():
        m=r['meta'];row={'id':k,'meta':m,'score':r['result']['score'],'technical':r['result']['technical'],'state':r['state'],'source_sha256':r['image_sha256'],'profiles':{}}
        if row['technical']=='pass' and row['state'] in ('candidate','reviewed'):
            raw=f.image(r)
            with Image.open(io.BytesIO(raw)) as src:
                im=src.convert('RGBA');w,h=im.size
                for name,(n,d,_,_) in QUALITY.items():
                    ck=(row['source_sha256'],n,d);size=(w*n//d,h*n//d)
                    if ck not in cache:
                        b=raw if n==d else png_bytes(im.resize(size,Image.Resampling.LANCZOS));sha=digest(b);filewrite(assets/(sha+'.png'),b);cache[ck]={'sha256':sha,'size':list(size),'bytes':len(b)}
                    p=dict(cache[ck]);
                    if m['kind']=='animation':
                        if any(v*n%d for rect in m['frames'] for v in rect):raise ValueError('Nonintegral frame scaling')
                        p.update(frames=[[v*n//d for v in rect] for rect in m['frames']],frame_ms=m['frame_ms'])
                    row['profiles'][name]=p
        records[k]=row
    manifest={'schema':'wvf.nexus.catalogue/1','build':NEXUS_BUILD,'archive_sha256':proof['archive_sha256'],'records':records,'notice':'Candidate catalogue only; not canon publication.'};atomic(out/'manifest.json',{'data':manifest,'sha256':digest(manifest)});return verify_catalogue(out,data)
def verify_catalogue(out,source=None):
    out=pathlib.Path(out);d=load_catalogue(out);hashes={};total=0
    if source is not None:
        f=VerificationFoundry(source)
        if f.verify()['archive_sha256']!=d['archive_sha256'] or set(f.data['rows'])!=set(d['records']):raise ValueError('Source catalogue mismatch')
    for k,r in d['records'].items():
        m=r['meta']
        if k!=r['id'] or k!=digest([m,r['source_sha256']]):raise ValueError('Catalogue identity mismatch')
        if source is not None:
            orig=f.data['rows'][k]
            if (r['score'],r['state'],r['technical'])!=(orig['result']['score'],orig['state'],orig['result']['technical']):raise ValueError('Score or review mismatch')
        eligible=r['technical']=='pass' and r['state'] in ('candidate','reviewed')
        if set(r['profiles'])!=(set(QUALITY) if eligible else set()):raise ValueError('Profile eligibility mismatch')
        for name,p in r['profiles'].items():
            sha=p['sha256'];n,den,_,_=QUALITY[name]
            if not re.fullmatch('[0-9a-f]{64}',sha):raise ValueError('Invalid asset digest')
            if sha not in hashes:
                raw=(out/'assets'/(sha+'.png')).read_bytes()
                if digest(raw)!=sha or raw[:8]!=b'\x89PNG\r\n\x1a\n':raise ValueError('Image integrity failed')
                hashes[sha]=(len(raw),[int.from_bytes(raw[16:20],'big'),int.from_bytes(raw[20:24],'big')])
            if hashes[sha]!=(p['bytes'],p['size']):raise ValueError('Image dimensions mismatch')
            native=r['profiles']['high']
            if native['sha256']!=r['source_sha256'] or p['size']!=[v*n//den for v in native['size']]:raise ValueError('Profile scale mismatch')
            if m['kind']=='animation':
                if p['frames']!=[[v*n//den for v in rect] for rect in m['frames']] or p['frame_ms']!=m['frame_ms']:raise ValueError('Frame mapping mismatch')
                for x,y,w,h in p['frames']:
                    if min(x,y)<0 or min(w,h)<=0 or x+w>p['size'][0] or y+h>p['size'][1]:raise ValueError('Frame outside atlas')
            total+=1
    return {'result':'PASS','records':len(d['records']),'profile_entries':total,'unique_pngs':len(hashes),'archive_sha256':d['archive_sha256']}
def choose_visual(d,kind,family,label=None,variant=0,facing='right',tempo='standard',settings=None):
    s=settings_view(settings or DEFAULT_SETTINGS);q=s['quality'];rows=[]
    for r in d['records'].values():
        m=r['meta']
        if m['kind']!=kind or m['family']!=family or q not in r['profiles']:continue
        if kind=='scene' and m['variant']!=variant:continue
        if kind!='scene' and (m['label']!=label or m['facing']!=facing):continue
        if kind=='animation' and m['tempo']!=tempo:continue
        rows.append(r)
    orig=next((r for r in rows if r['meta']['method']=='original'),None)
    if not orig:return None
    style=s['style'];chosen=orig
    if style=='best' or (q=='dreamland' and style=='original'):chosen=max(rows,key=lambda r:(r['score'] if r['score'] is not None else -1,r['id']))
    elif style!='original':chosen=next((r for r in rows if r['meta']['method']==style),orig)
    return {'id':chosen['id'],'meta':chosen['meta'],'score':chosen['score'],'state':chosen['state'],'profile':chosen['profiles'][q],'fallback':style not in ('original','best') and chosen is orig}
EVENT_TYPES={('genesis-export','genesis.snapshot','research_snapshot'):'native_snapshot',('route-worker','genesis.route.result','game'):'native_route_report',('prime-battle','battle.snapshot','game'):'encounter',('da-vinci','consortium.release','game'):'construction',('workshop','workshop.release','game'):'construction',('animation','animation.recipe','game'):'motion',('worldroot','world.region','game'):'region',('dna','identity.profile','game'):'identity',('mega','machine.complete','game'):'library'}
class VisualNexus:
    def __init__(self,root,catalogue=None,bus=None):
        self.root=pathlib.Path(root);self.path=self.root/'visual_nexus.json';self.bus=bus;self.catalogue=pathlib.Path(catalogue) if catalogue else None
        self.d=checked(self.path)[0] if self.path.exists() else {'schema':'wvf.nexus.local/1','instance':None,'cursor':0,'receipts':{},'jobs':{},'settings':dict(DEFAULT_SETTINGS),'catalogues':{}}
        if self.d['schema']!='wvf.nexus.local/1':raise ValueError('Visual archive version mismatch')
        settings_view(self.d['settings'])
        if bus:
            if self.d['instance'] not in (None,bus.instance):raise ValueError('Different Nexus instance; use separate visual data folder')
            self.d['instance']=bus.instance;bus.register('visual-foundry','0.11.0',['visual.catalogue','visual.job.result','visual.discovery.read'])
        self.save()
    def save(self):atomic(self.path,{'data':self.d,'sha256':digest(self.d)})
    def settings(self,changes):
        s=dict(self.d['settings'],**changes);settings_view(s);self.d['settings']=s;self.save();return settings_view(s)
    def sync(self,limit=1000):
        if not self.bus:raise ValueError('Nexus not connected')
        for e in self.bus.pull(self.d['cursor'],limit):
            p=e['payload'];typ=EVENT_TYPES.get((e['source'],e['kind'],e['evidence']))
            if typ=='native_snapshot' and (p.get('verified') is not True or not isinstance(p.get('edges'),list)):typ=None
            if typ=='encounter' and (p.get('choice_replay') is not True or p.get('summary',{}).get('schema')!='prime-battle/1'):typ=None
            if typ and e['id'] not in self.d['receipts']:
                self.d['receipts'][e['id']]={'event':e['id'],'seq':e['seq'],'source':e['source'],'version':e['version'],'kind':e['kind'],'evidence':e['evidence'],'type':typ,'payload':p};self.d['jobs'][e['id']]={'state':'pending','type':typ,'event':e['id']}
            self.d['cursor']=e['seq']
        self.save();return self.status()
    def advance(self,budget=None):
        if not self.catalogue:raise ValueError('Supply a visual catalogue')
        d=load_catalogue(self.catalogue);budget=WORKLOAD[self.d['settings']['discovery']] if budget is None else budget
        if type(budget)!=int or not 0<=budget<=64:raise ValueError('Invalid job budget')
        mapping={'native_snapshot':'Underland','native_route_report':'Bridge','encounter':'Guardian','construction':'Workshop','motion':'Tea Party','region':'Skyland','identity':'Underland','library':'Lantern'}
        families={r['meta']['family'] for r in d['records'].values() if r['meta']['kind']=='scene'}
        for key,j in self.d['jobs'].items():
            if not budget:break
            if j['state']!='pending':continue
            family=next((x for x in sorted(families) if x.lower().startswith(mapping[j['type']].lower())),None)
            selection=choose_visual(d,'scene',family,settings=dict(DEFAULT_SETTINGS,quality='dreamland',style='best')) if family else None
            if not selection:continue
            r=self.d['receipts'][key];result={'schema':'wvf.visual.job/1','request_event':key,'source_type':j['type'],'source_kind':r['kind'],'source_evidence':r['evidence'],'catalogue_archive':d['archive_sha256'],'candidate':selection['id'],'score':selection['score'],'family':family,'method':selection['meta']['method'],'publication':'candidate','native_proof':False,'operation':'recall-existing-recipe'}
            if self.bus:self.bus.publish('visual-foundry','0.11.0','visual.job.result',result,'asset',key)
            j.update(state='complete',result=result);budget-=1
        self.save();return self.status()
    def publish(self):
        if not self.bus or not self.catalogue:raise ValueError('Nexus and catalogue required')
        v=verify_catalogue(self.catalogue);d=load_catalogue(self.catalogue);rows=[{'id':k,'kind':r['meta']['kind'],'family':r['meta']['family'],'method':r['meta']['method'],'score':r['score'],'state':r['state'],'source_sha256':r['source_sha256']} for k,r in d['records'].items()]
        e=self.bus.publish('visual-foundry','0.11.0','visual.catalogue',{'schema':'wvf.nexus.catalogue/1','archive_sha256':d['archive_sha256'],'manifest_sha256':digest(d),'records':rows,'publication':'candidate catalogue; not canon'},'asset',d['archive_sha256']);self.d['catalogues'][d['archive_sha256']]=e['id'];self.save();return {'event':e['id'],**v}
    def status(self):return {'build':NEXUS_BUILD,'connected':bool(self.bus),'cursor':self.d['cursor'],'receipts':len(self.d['receipts']),'types':dict(collections.Counter(x['type'] for x in self.d['receipts'].values())),'jobs':dict(collections.Counter(x['state'] for x in self.d['jobs'].values())),'catalogues':len(self.d['catalogues']),'settings':settings_view(self.d['settings'])}
def nexus_main():
    if len(sys.argv)>1 and sys.argv[1]=='verify-core':del sys.argv[1];return verification_main()
    if len(sys.argv)>1 and sys.argv[1] in ('scene','animation','sprite','grammar','style'):return verification_main()
    p=argparse.ArgumentParser(description=NEXUS_BUILD);p.add_argument('--data',default='wvf11_data');p.add_argument('--catalogue',default='visual_foundry/catalogue');p.add_argument('--source',default='visual_foundry/wvf10_demo');p.add_argument('--bus');sub=p.add_subparsers(dest='command',required=True)
    for n in ('status','export','verify','publish','sync','advance'):sub.add_parser(n)
    a=sub.add_parser('settings');a.add_argument('--quality',choices=QUALITY);a.add_argument('--style',choices=TREATMENTS);a.add_argument('--discovery',choices=WORKLOAD);a.add_argument('--effects',type=int);a.add_argument('--preview',choices=('on','off'));a=p.parse_args();bus=None
    if a.bus:
        from wabbit_common import Bus
        bus=Bus(a.bus)
    if a.command=='export':r=export_catalogue(a.source,a.catalogue)
    elif a.command=='verify':r=verify_catalogue(a.catalogue,a.source)
    else:
        f=VisualNexus(a.data,a.catalogue,bus)
        if a.command=='publish':r=f.publish()
        elif a.command=='sync':r=f.sync()
        elif a.command=='advance':r=f.advance()
        elif a.command=='settings':
            changes={k:getattr(a,k) for k in ('quality','style','discovery','effects') if getattr(a,k) is not None}
            if a.preview is not None:changes['preview']=a.preview=='on'
            r=f.settings(changes)
        else:r=f.status()
    print(json.dumps(r,indent=2));return 0
# ===== Priority 8: Wabbit Character Creator / v0.8.0 =====
# Independent cosmetic archive; game-side recipes, not native EIE evidence.
import copy,uuid
WCC_BUILD='WCC 08 / v0.8.0 / Character Creator'
WCC_SCHEMA='wabbit.creator/1'
LOOK_DEFAULT={'fur':'#dfc6a1','coat':'#795d43','scarf':'#92494d','boots':'#534039','metal':'#b08a62','eyes':'open','ears':'upright','stitch':'patchwork','accessory':'family'}
OPTIONS={'eyes':('open','sleepy','monocle'),'ears':('upright','splayed','asymmetric'),'stitch':('patchwork','cross','plain'),'accessory':('family','none','compass','book')}
METHODS_WCC=('classic','seams','etched')
POLICIES=('manual','best','locked')
# Additional marks inside existing part envelopes; all are authored alternatives.
MARKS={'coat':'<path d="M-30 16 L-22 25 M-34 21 L-26 30 M18 48 L27 53 M18 53 L27 58"/>','head':'<path d="M-36 -39 L-29 -43 M-37 -34 L-30 -38 M31 -37 L36 -31 M32 -31 L37 -25"/>','ear':'<path d="M-9 -50 L-5 -44 M-10 -43 L-6 -37"/>','arm':'<path d="M-22 6 L-12 11 M-25 11 L-15 16"/>','boot':'<path d="M-9 31 L2 34 M-10 35 L1 38"/>','scarf':'<path d="M-23 2 L-20 8 M-17 3 L-14 10 M-11 4 L-8 11"/>'}
WCC_ID=digest({'schema':WCC_SCHEMA,'sprite':SPRITE_ID,'animation':ANIM_ID,'slots':LOOK_DEFAULT,'options':OPTIONS,'marks':MARKS,'methods':METHODS_WCC,'renderer':2})
def wcc_look(x):
    if not isinstance(x,dict) or set(x)!=set(LOOK_DEFAULT):raise ValueError('Invalid appearance slots')
    for k,v in x.items():
        if not isinstance(v,str) or (k in OPTIONS and v not in OPTIONS[k]) or (k not in OPTIONS and not re.fullmatch(r'#[0-9a-fA-F]{6}',v)):raise ValueError('Invalid slot '+k)
    return {k:v if k in OPTIONS else v.lower() for k,v in x.items()}
def wcc_name(x):
    if not isinstance(x,str) or not 1<=len(x.strip())<=60 or any(ord(c)<32 for c in x):raise ValueError('Name must be 1–60 printable characters')
    return x.strip()
def wcc_source(sprite=None,reference=None):
    s=anim_source(sprite); ref=None; worldref=None; refhash=None
    if reference:
        d,refhash=checked(reference);profs=profiles(d['assets'])['categories'];ref=profs.get('character');worldref=profs.get('world')
    return {'bases':s['bases'],'order':s['base_order'],'source':s['source'],'profile':ref,'world_profile':worldref,'reference':refhash}
def wcc_rig(source,who,look,clip,facing,t):
    base=source['bases'][who['base']]; p=dict(base['palette']);p.update(paper=look['fur'],cloth=look['coat'],accent=look['scarf'],shadow=look['boots'],metal=look['metal'])
    ident={'id':who['id'],'family':who['family'],'base':who['base'],'palette':p,'badge':digest(BADGES[who['family']])}
    angles,dy=anim_sample(CLIPS[clip][3],t)
    a,b={'upright':(0,0),'splayed':(-13,13),'asymmetric':(-12,5)}[look['ears']];angles['ear_l']+=a;angles['ear_r']+=b
    r=pose_recipe(ident,base,'idle',facing,angles)
    for n in r['nodes']:n['world'][5]=round(n['world'][5]+dy,8)+0.0
    r['nodes'][0]['local'][5]=round(r['nodes'][0]['local'][5]+dy,8)+0.0
    return r

def wcc_body(r,look,method,quality):
    # Quality reduces optional detail without modifying DNA or the recipe archive.
    level={'potato':0,'mobile':1,'standard':2,'high':3,'ultra':3,'dreamland':3}[quality]
    out=[];p=r['palette']
    for i in DRAW_ORDER:
        n=r['nodes'][i];kind=n['kind'];body=BADGES[r['family']][2] if kind=='badge' else PARTS[kind]['body']
        if kind=='badge':
            if look['accessory']=='none':continue
            if look['accessory']!='family':
                # Anchor alternate emblems at coat origin, keeping within coat bounds.
                n=r['nodes'][0];body=('<circle cy="18" r="10" fill="{metal}"/><path d="M0 9 L4 18 L0 27 L-4 18 Z" fill="{gold}"/>' if look['accessory']=='compass' else '<rect x="-10" y="7" width="20" height="23" rx="2" fill="{metal}"/><path d="M-6 13 H6 M-6 18 H6 M-6 23 H6" fill="none" stroke="{gold}"/>')
        if kind=='head':
            if look['eyes']=='sleepy':body=body.replace('rx="8" ry="10"','rx="8" ry="4"').replace('cy="-29"','cy="-27"')
            if look['eyes']=='monocle':body+='<circle cx="17" cy="-26" r="13" fill="none" stroke="{gold}" stroke-width="2"/>'
            if look['stitch']=='plain':body=body.replace('M0 -59 Q-5 -46 0 -35 M-6 -55 L4 -52 M-6 -48 L3 -45 M-5 -41 L3 -38','M0 -59 Q-5 -46 0 -35')
            elif look['stitch']=='cross':body+='<path d="M-32 -14 l8 8 m-8 0 l8 -8 M28 -14 l8 8 m-8 0 l8 -8" stroke="{shadow}" fill="none"/>'
        if level>=1 and method!='classic' and kind in MARKS:
            body+='<g stroke="{ink}" stroke-width=".9" fill="none" opacity=".65">'+MARKS[kind]+'</g>'
        if level>=2 and method=='etched' and kind in MARKS:
            body+='<g transform="translate(1.5 1.5)" stroke="{paper}" stroke-width=".7" fill="none" opacity=".5">'+MARKS[kind]+'</g>'
        if level==0:
            # Keep primary silhouette; suppress many fine line-only paths.
            body=re.sub(r'<path\b[^>]*\bstroke-width="(?:1(?:\.\d+)?|\.\d+)"[^>]*/>','',body)
        mat=' '.join(str(v) for v in n['world']);out.append(f'<g transform="matrix({mat})" stroke="{p["ink"]}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">{body.format(**p)}</g>')
    return ''.join(out)
def wcc_atlas(source,who,look,method,quality,clip='idle',facing='right'):
    if method not in METHODS_WCC or quality not in QUALITY or clip not in CLIPS or facing not in ('left','right'):raise ValueError('Invalid render request')
    loop,n,ms,_=CLIPS[clip]; num,den,fps,_=QUALITY[quality];cell=CELL*num//den
    # Decimation preserves timeline duration; original frame recipes remain available.
    stride=(4 if quality=='potato' else 2 if quality=='mobile' else 1) if loop else 1
    indices=list(range(0,n,stride)); cols=min(4,len(indices));rows=(len(indices)+cols-1)//cols; parts=[];frames=[];checks=[];geom=[]
    for j,i in enumerate(indices):
        r=wcc_rig(source,who,look,clip,facing,i/(n if loop else n-1));a=sprite_assess(r);checks.append(a);geom.append(digest(r));x=(j%cols)*cell;y=(j//cols)*cell;frames.append([x,y,cell,cell]);parts.append(f'<svg x="{x}" y="{y}" width="{cell}" height="{cell}" viewBox="0 0 {CELL} {CELL}">'+wcc_body(r,look,method,quality)+'</svg>')
    if not all(a['pass'] for a in checks):raise ValueError('Pose exceeds safe joint or canvas bounds')
    raw=(f'<svg xmlns="http://www.w3.org/2000/svg" width="{cols*cell}" height="{rows*cell}" viewBox="0 0 {cols*cell} {rows*cell}">'+''.join(parts)+'</svg>').encode()
    return raw,{'sha256':digest(raw),'frames':frames,'frame_ms':ms*stride,'duration_ms':n*ms,'loop':loop,'clip':clip,'facing':facing,'size':[cols*cell,rows*cell],'joint_checks':sum(a['joints'] for a in checks),'geometry':geom,'quality':quality}
def wcc_trial(source,who,look,method,pixels=True):
    # All animation frames, both directions, at native detail. Score independent of runtime quality.
    total=0; hashes=[];issues=[]
    for clip in CLIPS:
        for f in ('left','right'):
            try:
                raw,m=wcc_atlas(source,who,look,method,'high',clip,f);total+=m['joint_checks'];hashes.append(m['sha256'])
            except ValueError as e:issues.append(str(e))
    measurement=None;result={'technical':'blocked' if issues else 'pass','issues':issues,'score':None}
    if pixels and not issues:
        try:
            import cairosvg
            r=wcc_rig(source,who,look,'idle','right',0);raw=f'<svg xmlns="http://www.w3.org/2000/svg" width="{CELL}" height="{CELL}">'+wcc_body(r,look,method,'high')+'</svg>'
            measurement=measure_visual(cairosvg.svg2png(bytestring=raw.encode()),'sprite');result=score_visual(measurement,source['profile'],True)
        except (ImportError,OSError):pass
    return {'method':method,'look':digest(look),'identity':who['id'],'hashes':hashes,'joint_checks':total,'geometry_issues':issues,'measurement':measurement,'result':result}
class CharacterCreator:
    def __init__(self,root='wcc08_data',sprite=None,reference=None,bus=None):
        self.root=pathlib.Path(root);self.path=self.root/'creator.json';self.bus=bus;self._asset_cache={}
        if self.path.exists():
            self.d,_=checked(self.path)
            if sprite or reference:raise ValueError('Source snapshot frozen; use new archive')
        else:self.d={'schema':WCC_SCHEMA,'engine':WCC_ID,'source':wcc_source(sprite,reference),'players':{},'active':None,'settings':dict(DEFAULT_SETTINGS),'scene_approvals':{},'scene_trials':{},'environment':{'policy':'manual','selected':{},'history':{}},'events':[],'bus_id':None}
        self.verify(False)
        if bus:
            if self.d['bus_id'] not in (None,bus.instance):raise ValueError('Archive belongs to another Nexus')
            self.d['bus_id']=bus.instance;bus.register('character-creator','0.8.0',['identity.custom','visual.appearance','visual.environment'])
        self.save()
    def save(self):atomic(self.path,{'data':self.d,'sha256':digest(self.d)})
    def event(self,kind,**kw):
        es=self.d['events'];e={'seq':len(es),'prev':es[-1]['hash'] if es else None,'kind':kind,**kw};e['hash']=digest(e);es.append(e)
    def emit(self,p,kind='identity.custom'):
        if self.bus:self.bus.publish('character-creator','0.8.0',kind,{'schema':WCC_SCHEMA,'id':p['id'],'name':p['name'],'family':p['family'],'seed':p['seed'],'appearance':p['active'],'method':p['method'],'evidence':'cosmetic game data; not native proof'},'game',p['id'])
    def player(self,id=None):
        p=self.d['players'].get(id or self.d['active']);
        if not p:raise ValueError('Create or select a Wabbit first')
        return p
    def create(self,name,family='Patchwork',look=None):
        name=wcc_name(name)
        if family not in FAMILY_NAMES:raise ValueError('Invalid family')
        if len(self.d['players'])>=64:raise ValueError('Archive character limit reached')
        seed=uuid.uuid4().hex;pid=digest(['wcc.player/1',seed]);# choose safe neutral base from real source
        bases=self.d['source']['bases'];order=self.d['source']['order'];base=next((k for k in order if bases[k]['variant']==6),order[0]);
        p={'id':pid,'seed':seed,'name':name,'family':family,'base':base,'looks':{},'active':None,'method':'classic','policy':'manual','trials':{},'approved':{},'history':[]};oldactive=self.d['active'];self.d['players'][pid]=p;self.d['active']=pid;self.event('create',id=pid,seed=seed,family=family,base=base)
        try:self.edit(pid,look or LOOK_DEFAULT,name,emit=False)
        except Exception:del self.d['players'][pid];self.d['active']=oldactive;self.d['events'].pop();raise
        self.emit(p);return p
    def edit(self,id,look,name=None,emit=True):
        p=self.player(id);look=wcc_look(look);name=wcc_name(name if name is not None else p['name']);lid=digest(look)
        if lid not in p['looks']:
            r=wcc_trial(self.d['source'],p,look,'classic')
            if r['result']['technical']!='pass':raise ValueError('Appearance failed structural or image checks: '+str(r['result']['issues']))
            p['looks'][lid]=look;p['trials'][lid]={'classic':r};p['approved'][lid]=['classic'] # explicit user edit accepts baseline
        if p['active'] is not None and p['active']!=lid:p['history'].append([p['active'],p['method']])
        p.update(active=lid,method=p['method'] if p['active']==lid else 'classic',name=name);self.event('edit',id=id,look=lid,name=name);self.save()
        if emit:self.emit(p,'visual.appearance')
        return p
    def select(self,id):self.player(id);self.d['active']=id;self.event('select',id=id);self.save()
    def settings(self,changes):
        s=dict(self.d['settings'],**changes);settings_view(s);self.d['settings']=s;self.event('settings',settings=s);self.save()
    def policy(self,id,policy):
        if policy not in POLICIES:raise ValueError('Invalid policy')
        p=self.player(id);p['policy']=policy;self.best(p);self.event('policy',id=id,policy=policy);self.save()
    def best(self,p):
        if p['policy']!='best':return
        lid=p['active'];approved=p['approved'][lid];scores=p['trials'][lid];cur=p['method'];score=scores[cur]['result']['score']
        # Never replace on a tie or without comparable measurements.
        best=max(approved,key=lambda m:(scores[m]['result']['score'] if scores[m]['result']['score'] is not None else -1,m==cur));v=scores[best]['result']['score']
        if v is not None and score is not None and v>score:self.adopt(p,best)
    def adopt(self,p,method):
        if method not in p['approved'][p['active']]:raise ValueError('Explicit approval required')
        if method!=p['method']:p['history'].append([p['active'],p['method']]);p['method']=method;self.event('adopt',id=p['id'],look=p['active'],method=method)
    def approve(self,id,method,apply=False):
        p=self.player(id);lid=p['active'];t=p['trials'][lid].get(method)
        if not t or t['result']['technical']!='pass':raise ValueError('No passing candidate')
        if method not in p['approved'][lid]:p['approved'][lid].append(method);self.event('approve',id=id,look=lid,method=method)
        if apply:self.adopt(p,method)
        else:self.best(p)
        self.save();self.emit(p,'visual.appearance')
    def rollback(self,id):
        p=self.player(id)
        if not p['history']:raise ValueError('No previous look')
        lid,m=p['history'].pop();p.update(active=lid,method=m,policy='manual');self.event('rollback',id=id,look=lid,method=m);self.save();self.emit(p,'visual.appearance')
    def advance(self,budget=None):
        budget=WORKLOAD[self.d['settings']['discovery']] if budget is None else budget
        if type(budget)!=int or not 0<=budget<=16:raise ValueError('Invalid budget')
        done=0
        for p in self.d['players'].values():
            lid=p['active'];look=p['looks'][lid]
            for method in METHODS_WCC:
                if done>=budget:break
                if method in p['trials'][lid]:continue
                t=wcc_trial(self.d['source'],p,look,method);p['trials'][lid][method]=t;self.event('trial',id=p['id'],look=lid,method=method,record=digest(t));done+=1
            self.best(p)
        if done:self.save()
        return done
    def asset(self,p,clip='idle',facing='right',method=None,quality=None):
        method=method or p['method'];lid=p['active'];quality=quality or self.d['settings']['quality'];t=p['trials'][lid].get(method)
        if not t or t['result']['technical']!='pass':raise ValueError('No passing recipe')
        key=(p['id'],lid,method,quality,clip,facing);cached=self._asset_cache.get(key)
        if cached:
            path=self.root/'assets'/(cached['sha256']+'.svg')
            if path.is_file() and digest(path.read_bytes())==cached['sha256']:return cached
        raw,m=wcc_atlas(self.d['source'],p,p['looks'][lid],method,quality,clip,facing);path=self.root/'assets'/(m['sha256']+'.svg')
        if not path.exists() or digest(path.read_bytes())!=m['sha256']:filewrite(path,raw)
        if len(self._asset_cache)>=512:self._asset_cache.clear()
        self._asset_cache[key]=m;return m
    def verify(self,deep=True):
        d=self.d
        if d['schema']!=WCC_SCHEMA or d['engine']!=WCC_ID:raise ValueError('Creator schema/engine mismatch')
        settings_view(d['settings']);prev=None
        for i,e in enumerate(d['events']):
            if e['seq']!=i or e['prev']!=prev or digest({k:v for k,v in e.items() if k!='hash'})!=e['hash']:raise ValueError('Creator history mismatch')
            prev=e['hash']
        s=d['source'];
        if any(k!=digest(v) or not check_recipe(v)['pass'] for k,v in s['bases'].items()) or set(s['order'])!=set(s['bases']):raise ValueError('Base geometry integrity failure')
        if d['active'] is not None and d['active'] not in d['players']:raise ValueError('Invalid selection')
        trials=0;approval_events={(e['id'],e['look'],e['method']) for e in d['events'] if e['kind']=='approve'};trial_events={(e['id'],e['look'],e['method']):e['record'] for e in d['events'] if e['kind']=='trial'};scene_events={e['id']:e['record'] for e in d['events'] if e['kind']=='scene_approve'}
        if scene_events!=d['scene_approvals']:raise ValueError('Scene approval history mismatch')
        for k,p in d['players'].items():
            if k!=p['id'] or k!=digest(['wcc.player/1',p['seed']]) or p['family'] not in FAMILY_NAMES or p['base'] not in s['bases'] or p['policy'] not in POLICIES:raise ValueError('Identity mismatch')
            wcc_name(p['name'])
            creates=[e for e in d['events'] if e['kind']=='create' and e['id']==k]
            if len(creates)!=1 or any(creates[0][x]!=p[x] for x in ('seed','family','base')):raise ValueError('Identity creation history mismatch')
            if p['active'] not in p['looks'] or p['method'] not in p['approved'][p['active']]:raise ValueError('Unapproved active look')
            for lid,look in p['looks'].items():
                if lid!=digest(wcc_look(look)):raise ValueError('Look checksum mismatch')
                for method,t in p['trials'][lid].items():
                    if t['method']!=method or t['look']!=lid or t['identity']!=k:raise ValueError('Trial identity mismatch')
                    if method not in METHODS_WCC or (method!='classic' and trial_events.get((k,lid,method))!=digest(t)):raise ValueError('Trial event mismatch')
                    if t['measurement'] is None and t['result']!={'technical':'blocked' if t['geometry_issues'] else 'pass','issues':t['geometry_issues'],'score':None}:raise ValueError('Unscored trial result mismatch')
                    if deep:
                        fresh=wcc_trial(s,p,look,method,False)
                        if any(fresh[x]!=t[x] for x in ('hashes','joint_checks','geometry_issues')):raise ValueError('Recipe replay mismatch')
                    if t['measurement'] is not None and score_visual(t['measurement'],s['profile'],not t['geometry_issues'])!=t['result']:raise ValueError('Score replay mismatch')
                    trials+=1
                if any(m not in p['trials'][lid] or p['trials'][lid][m]['result']['technical']!='pass' or (m!='classic' and (k,lid,m) not in approval_events) for m in p['approved'][lid]):raise ValueError('Approval mismatch')
            if any(l not in p['looks'] or m not in p['approved'][l] for l,m in p['history']):raise ValueError('Rollback history mismatch')
        return {'result':'PASS','players':len(d['players']),'trials':trials,'events':len(d['events']),'deep_geometry_replay':deep}
    def status(self):return {'build':WCC_BUILD,'players':len(self.d['players']),'active':self.d['active'],'settings':settings_view(self.d['settings']),'trials':sum(len(t) for p in self.d['players'].values() for t in p['trials'].values()),'reference':self.d['source']['reference'],'source':self.d['source']['source'],'events':len(self.d['events'])}
class CreatorWorld:
    def __init__(self,creator,catalogue=None):
        self.c=creator;self.catalogue=pathlib.Path(catalogue) if catalogue else None;self.d=None;self.signature=None;self.refresh()
    def refresh(self):
        if not self.catalogue or not (self.catalogue/'manifest.json').exists():return False
        raw=(self.catalogue/'manifest.json').read_bytes();signature=digest(raw)
        if signature==self.signature:return False
        verify_catalogue(self.catalogue);d=load_catalogue(self.catalogue)
        self.d=d;self.signature=signature;return True
    def rows(self,family=None):
        if not self.d:return []
        return [r for r in list(self.d['records'].values())+[t['row'] for t in self.c.d['scene_trials'].values()] if r['meta']['kind']=='scene' and r['technical']=='pass' and r['profiles'] and r['meta']['variant']==0 and (family is None or r['meta']['family']==family)]
    def approved(self,r):return self.c.d['scene_approvals'].get(r['id'])==digest(r)
    def choose(self,family):
        rs=self.rows(family);e=self.c.d['environment'];q=self.c.d['settings']['quality'];prior=e['selected'].get(family);valid=[r for r in rs if self.approved(r)]
        original=next((r for r in rs if r['meta']['method']=='original'),None)
        chosen=next((r for r in valid if r['id']==prior),original)
        if not chosen:return None
        return {'id':chosen['id'],'meta':chosen['meta'],'score':chosen['score'],'state':chosen['state'],'profile':chosen['profiles'][q],'approved':self.approved(chosen),'fallback':prior is not None and prior!=chosen['id'] and e['policy']!='best'}
    def approve(self,id,apply=False):
        r=next((r for r in self.rows() if r['id']==id),None)
        if not r:raise ValueError('Unknown passing scene candidate')
        c=self.c;c.d['scene_approvals'][id]=digest(r);family=r['meta']['family'];e=c.d['environment'];c.event('scene_approve',id=id,record=digest(r))
        if apply:
            old=e['selected'].get(family);e['history'].setdefault(family,[]).append(old);e['selected'][family]=id;c.event('scene_adopt',id=id,family=family)
        if not apply:self.adopt_best()
        c.save()
        if c.bus:c.bus.publish('character-creator','0.8.0','visual.environment',{'schema':WCC_SCHEMA,'scene':id,'source_sha256':r['source_sha256'],'local_approval':True,'applied':bool(apply)},'asset',id)
    def rollback(self,family):
        e=self.c.d['environment'];h=e['history'].get(family,[])
        if not h:raise ValueError('No prior scene selection')
        old=h.pop();e['selected'][family]=old;e['policy']='manual';self.c.event('scene_rollback',family=family,id=old);self.c.save()
    def policy(self,v):
        if v not in POLICIES:raise ValueError('Invalid environment policy')
        e=self.c.d['environment'];e['policy']=v;self.c.event('environment_policy',policy=v);self.adopt_best();self.c.save()
    def adopt_best(self):
        c=self.c;e=c.d['environment'];changed=False
        if e['policy']!='best':return changed
        for f in sorted({r['meta']['family'] for r in self.rows()}):
            current=self.choose(f);valid=[r for r in self.rows(f) if self.approved(r) and r['score'] is not None]
            if not current or current['score'] is None or not valid:continue
            best=max(valid,key=lambda r:(r['score'],r['id']))
            if best['score']>current['score']:
                e['history'].setdefault(f,[]).append(e['selected'].get(f));e['selected'][f]=best['id'];c.event('scene_adopt',id=best['id'],family=f);changed=True
        return changed
    def png_path(self,sha):
        p=self.c.root/'assets'/(sha+'.png')
        if p.is_file():return p
        return self.catalogue/'assets'/(sha+'.png') if self.catalogue else p
    def scene_trial(self):
        # Bounded new compound treatments; uses native assets, never upscales or changes layout.
        if not self.d:return False
        try:from PIL import Image
        except ImportError:return False
        c=self.c
        for r in sorted(self.rows(),key=lambda r:r['id']):
            if r['meta']['method']!='original':continue
            for method,steps in [('ink-grain',('contrast','grain')),('ink-double',('contrast','contrast'))]:
                tid=digest(['wcc.scene/1',r['id'],r['source_sha256'],method])
                if tid in c.d['scene_trials']:continue
                raw=self.png_path(r['source_sha256']).read_bytes()
                if digest(raw)!=r['source_sha256']:raise ValueError('Scene source hash mismatch')
                for step in steps:raw=refine_visual(raw,step)
                m=measure_visual(raw,'scene');result=score_visual(m,c.d['source']['world_profile'],True);sha=digest(raw);filewrite(c.root/'assets'/(sha+'.png'),raw)
                row={'id':tid,'meta':dict(r['meta'],method=method,parent=r['id']),'score':result['score'],'technical':result['technical'],'state':'candidate','source_sha256':sha,'profiles':{}}
                if result['technical']=='pass':
                    with Image.open(io.BytesIO(raw)) as im:
                        for name,(n,d,_,_) in QUALITY.items():
                            size=(im.width*n//d,im.height*n//d);b=raw if n==d else png_bytes(im.resize(size,Image.Resampling.LANCZOS));h=digest(b);filewrite(c.root/'assets'/(h+'.png'),b);row['profiles'][name]={'sha256':h,'bytes':len(b),'size':list(size)}
                t={'row':row,'measurement':m,'result':result,'parent_sha256':r['source_sha256'],'steps':list(steps)};c.d['scene_trials'][tid]=t;c.event('scene_trial',id=tid,record=digest(t));c.save();return True
        return False
    def verify(self):
        v=self.c.verify();count=0;events={e['id']:e['record'] for e in self.c.d['events'] if e['kind']=='scene_trial'}
        for tid,t in self.c.d['scene_trials'].items():
            row=t['row'];m=row['meta'];expected=digest(['wcc.scene/1',m['parent'],t['parent_sha256'],m['method']]);raw=self.png_path(row['source_sha256']).read_bytes()
            if events.get(tid)!=digest(t) or tid!=row['id'] or tid!=expected or digest(raw)!=row['source_sha256'] or score_visual(t['measurement'],self.c.d['source']['world_profile'],True)!=t['result'] or row['score']!=t['result']['score'] or row['technical']!=t['result']['technical']:raise ValueError('Scene trial integrity mismatch')
            for q,p in row['profiles'].items():
                b=self.png_path(p['sha256']).read_bytes();n,d,_,_=QUALITY[q]
                if digest(b)!=p['sha256'] or len(b)!=p['bytes'] or [int.from_bytes(b[16:20],'big'),int.from_bytes(b[20:24],'big')]!=p['size'] or p['size']!=[i*n//d for i in t['measurement']['size']]:raise ValueError('Scene profile integrity mismatch')
            count+=1
        return dict(v,scene_trials=count)
    def tick(self,budget=None):
        changed=self.refresh();budget=WORKLOAD[self.c.d['settings']['discovery']] if budget is None else budget
        if type(budget)!=int or not 0<=budget<=16:raise ValueError('Invalid budget')
        chars=scenes=0
        # Interleave workloads; after each finite character frontier, remaining budget goes to scenes.
        for i in range(budget):
            scene_first=(len(self.c.d['scene_trials'])+sum(len(t)-1 for p in self.c.d['players'].values() for t in p['trials'].values()))%2==1
            if scene_first and self.scene_trial():scenes+=1;continue
            if self.c.advance(1):chars+=1;continue
            if self.scene_trial():scenes+=1;continue
            break
        if self.adopt_best():self.c.save()
        return {'catalogue_changed':changed,'trials':chars,'scene_trials':scenes}
    def view(self):
        c=self.c;active=c.d['active'];p=c.d['players'].get(active);q=c.d['settings']['quality'];scene_rows=[]
        for r in self.rows():scene_rows.append({'id':r['id'],'family':r['meta']['family'],'method':r['meta']['method'],'score':r['score'],'approved':self.approved(r),'profile':r['profiles'][q]})
        families=sorted({r['family'] for r in scene_rows});assets={};candidates=[]
        if p:
            for m,t in p['trials'][p['active']].items():
                candidates.append({'method':m,'score':t['result']['score'],'technical':t['result']['technical'],'approved':m in p['approved'][p['active']],'asset':c.asset(p,method=m) if t['result']['technical']=='pass' else None})
            assets={k:c.asset(p,k) for k in ('idle','walk','cast','jump','inspect','recall','build','guard')}
        return {'status':c.status(),'players':[{'id':x['id'],'name':x['name'],'family':x['family']} for x in c.d['players'].values()],'player':({k:p[k] for k in ('id','seed','name','family','active','method','policy')}|{'look':p['looks'][p['active']],'history':len(p['history'])}) if p else None,'defaults':LOOK_DEFAULT,'options':OPTIONS,'families':FAMILY_NAMES,'candidates':candidates,'animations':assets,'scenes':scene_rows,'scene_selected':{f:self.choose(f) for f in families},'environment_policy':c.d['environment']['policy'],'catalogue':self.d['archive_sha256'] if self.d else None,'scene_trials':len(c.d['scene_trials'])}
    def act(self,a):
        c=self.c;k=a.get('action');id=a.get('id') or c.d['active']
        if k=='create':c.create(a['name'],a['family'],a.get('look'))
        elif k=='edit':c.edit(id,a['look'],a.get('name'))
        elif k=='select':c.select(id)
        elif k=='settings':c.settings(a['settings'])
        elif k=='policy':c.policy(id,a['policy'])
        elif k=='approve':c.approve(id,a['method'],a.get('apply') is True)
        elif k=='rollback':c.rollback(id)
        elif k=='scene_approve':self.approve(a['scene'],a.get('apply') is True)
        elif k=='scene_rollback':self.rollback(a['family'])
        elif k=='environment_policy':self.policy(a['policy'])
        elif k=='tick':self.tick()
        elif k=='refresh':self.refresh()
        elif k!='status':raise ValueError('Unknown creator action')
        return self.view()
WCC_PAGE=r'''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Wabbit Creator · 08</title><style>
*{box-sizing:border-box}body{background:#211912;color:#f1d9b2;font:16px Georgia;margin:0;padding:16px}main{max-width:1100px;margin:auto}h1{font-size:30px;margin:.3em 0}h2{font-size:21px;margin:.4em 0}p,small{line-height:1.45;color:#d7bd96}section{border:1px solid #9c784a;background:#30241c;border-radius:12px;padding:14px;margin:12px 0}.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:12px}.row{display:flex;flex-wrap:wrap;gap:8px;align-items:center}button,select,input{font:inherit;color:#f1d9b2;background:#473425;border:1px solid #ae8956;border-radius:5px;padding:8px;max-width:100%}button{cursor:pointer}button:disabled{opacity:.4}button.primary{background:#d0a35f;color:#241a12;font-weight:bold}label{display:flex;align-items:center;justify-content:space-between;gap:8px;margin:6px 0}input[type=color]{width:64px;height:36px;padding:2px}canvas,img{max-width:100%;border:1px solid #8c6a45;border-radius:6px}canvas{width:100%;height:auto;background:#211912}article{padding:10px;border:1px solid #74583b;border-radius:7px}a{color:#f4c67b}#message{min-height:1.5em;color:#ffbc9a}#sceneImg{width:100%;aspect-ratio:16/9;object-fit:contain}#history{overflow-wrap:anywhere}#identity{font:12px monospace;overflow-wrap:anywhere}.muted{color:#c9ab84;font-size:13px}</style><main><header><small>PATCHWORKWABBIT · WABBIT QUEST / PRIORITY 8</small><h1>Wabbit Atelier</h1><p>One identity. Many appearances. A world that can adopt new approved graphics.</p><a href="/">Return to Studio / home</a><p id="message" role="status"></p></header><div class="grid"><section><h2>Character &amp; DNA</h2><label>Saved Wabbit<select id="players"></select></label><label>Name<input id="name" maxlength="60" value="Patchwork"></label><label>New family<select id="family"></select></label><div id="slots"></div><div class="row"><button class="primary" id="create">Create new</button><button id="save">Save look</button><button id="rollback">Restore prior look</button></div><p id="identity"></p><label>Upgrade policy<select id="policy"><option>manual</option><option>best</option><option>locked</option></select></label><p class="muted">Best only adopts strictly higher measured scores among your approved versions. Locked prevents automatic changes; manual edits remain available.</p></section><section><h2>Live character preview</h2><canvas id="avatar" width="384" height="384"></canvas><label>Motion<select id="motion"></select></label><label>Graphics quality<select id="quality"></select></label><label>Discovery workload<select id="discovery"></select></label><label>Effects<input id="effects" type="range" min="0" max="100" value="60"></label><label>Use Foundry scenery on Studio map<input id="preview" type="checkbox"></label><label>Auto workshop ticks while this page is open<input id="auto" type="checkbox"></label><button id="tick">Explore next candidates</button><p id="stats"></p><small>Full-detail recipes are retained. Lower profiles reduce atlas pixels and sampled frames; they do not alter DNA or knowledge.</small></section></div><section><h2>Appearance discoveries</h2><p>Compare the candidates before allowing adoption. Similarity is a measured proxy, not a beauty rating.</p><div id="candidates" class="grid"></div></section><section><h2>Environment gallery</h2><label>Realm<select id="realm"></select></label><label>Environment policy<select id="epolicy"><option>manual</option><option>best</option><option>locked</option></select></label><img id="sceneImg" alt="Selected environment"><p id="sceneInfo"></p><div class="row"><button id="sceneRollback">Restore prior environment</button><button id="refresh">Check for new Foundry catalogue</button></div><div id="scenes" class="grid"></div><p class="muted">Catalogue candidates require local approval before replacement. Original scene is the baseline preview; no canon is changed.</p></section></main><script>
'use strict';const TOKEN='__TOKEN__',$=x=>document.getElementById(x),el=(tag,t)=>{let e=document.createElement(tag);if(t!==undefined)e.textContent=t;return e};let state=null,busy=false,dirty=false,im=null,imKey='',start=0,last=0;const cv=$('avatar'),cx=cv.getContext('2d');const motions=['idle','walk','cast','jump','inspect','recall','build','guard'];const qualities=['potato','mobile','standard','high','ultra','dreamland'];const workloads=['paused','background','balanced','workshop'];function opts(s,vs,keep){let old=keep??s.value;s.replaceChildren(...vs.map(v=>new Option(typeof v==='string'?v:v.name,typeof v==='string'?v:v.id)));if([...s.options].some(o=>o.value===old))s.value=old}opts($('motion'),motions);opts($('quality'),qualities);opts($('discovery'),workloads);
function look(){return Object.fromEntries([...$('slots').querySelectorAll('[data-slot]')].map(e=>[e.dataset.slot,e.value]))}function b(parent,t,f,disabled=false){let e=el('button',t);e.onclick=f;e.disabled=disabled;parent.append(e)}function url(a){return a?'/wcc-assets/'+a.sha256+'.svg':''}function sceneURL(a){return a?'/visual-assets/'+a.sha256+'.png':''}function load(a){let u=url(a);if(u!==imKey){imKey=u;im=new Image();im.src=u;start=performance.now()}}function redrawAvatar(){load(state?.animations[$('motion').value]);}function render(force=false){let s=state,p=s.player,q=s.status.settings;opts($('players'),[{id:'',name:'— New character —'},...s.players],p?.id||'');opts($('family'),s.families,dirty?$('family').value:p?.family||'Patchwork');if(!$('slots').children.length){for(let [k,v] of Object.entries(s.defaults)){let l=el('label',k+' '),x;if(s.options[k]){x=el('select');opts(x,s.options[k])}else{x=el('input');x.type='color'}x.dataset.slot=k;x.value=v;x.onchange=()=>dirty=true;l.append(x);$('slots').append(l)}}if(force||!dirty){$('name').value=p?.name||'Patchwork';for(let x of $('slots').querySelectorAll('[data-slot]'))x.value=(p?.look||s.defaults)[x.dataset.slot];dirty=false} $('identity').textContent=p?`${p.family} · ${p.id}\nLook ${p.active.slice(0,12)} · ${p.method} · ${p.history} previous selections`:'No Wabbit created';$('save').disabled=!p;$('rollback').disabled=!p?.history;$('policy').disabled=!p;$('policy').value=p?.policy||'manual';$('quality').value=q.quality;$('discovery').value=q.discovery;$('effects').value=q.effects;$('preview').checked=q.preview;$('stats').textContent=`${s.status.trials} character recipes · ${s.scene_trials} new scene trials · ${q.quality} · ${q.fps} fps cap · ${s.status.reference?'reference scoring available':'no reference profile'}`;redrawAvatar();$('candidates').replaceChildren();for(let v of s.candidates){let a=el('article'),h=el('h3',v.method),img=el('img');if(v.asset){img.src=url(v.asset);img.alt=v.method+' animation atlas';img.loading='lazy'}a.append(h,img,el('p',`${v.score??'unscored'} · ${v.technical} · ${v.approved?'approved':'candidate'}`));b(a,'Approve',()=>req('approve',{method:v.method}),v.approved||v.technical!=='pass');b(a,'Approve & wear',()=>req('approve',{method:v.method,apply:true}),v.technical!=='pass');$('candidates').append(a)}opts($('realm'),Object.keys(s.scene_selected));$('epolicy').value=s.environment_policy;renderScenes()}
function renderScenes(){let f=$('realm').value,r=state?.scene_selected[f];$('sceneImg').hidden=!r;if(r)$('sceneImg').src=sceneURL(r.profile);$('sceneInfo').textContent=r?`${r.meta.method} · ${r.profile.size.join(' × ')} · ${r.score} / 100 · ${r.approved?'locally approved':'original baseline preview'}`:'No Foundry catalogue connected';$('scenes').replaceChildren();for(let v of state?.scenes.filter(x=>x.family===f)||[]){let a=el('article'),im=el('img');im.src=sceneURL(v.profile);im.loading='lazy';im.alt=v.method;a.append(im,el('p',`${v.method} · ${v.score} / 100 · ${v.approved?'approved':'candidate'}`));b(a,'Approve',()=>req('scene_approve',{scene:v.id}),v.approved);b(a,'Approve & display',()=>req('scene_approve',{scene:v.id,apply:true}));$('scenes').append(a)}}
async function req(action,data={},force=false){if(busy)return;busy=true;$('message').textContent='';try{let r=await fetch('/creator-action',{method:'POST',headers:{'Content-Type':'application/json','X-Studio-Token':TOKEN},body:JSON.stringify({action,...data})}),j=await r.json();if(!r.ok)throw Error(j.error||'Request failed');state=j;render(force)}catch(e){$('message').textContent=e.message}finally{busy=false}}
$('name').oninput=()=>dirty=true;$('family').onchange=()=>dirty=true;$('players').onchange=()=>{if($('players').value)req('select',{id:$('players').value},true)};$('create').onclick=()=>req('create',{name:$('name').value,family:$('family').value,look:look()},true);$('save').onclick=()=>req('edit',{name:$('name').value,look:look()},true);$('rollback').onclick=()=>req('rollback',{},true);$('policy').onchange=()=>req('policy',{policy:$('policy').value});$('quality').onchange=()=>req('settings',{settings:{quality:$('quality').value}});$('discovery').onchange=()=>req('settings',{settings:{discovery:$('discovery').value}});$('effects').onchange=()=>req('settings',{settings:{effects:Number($('effects').value)}});$('preview').onchange=()=>req('settings',{settings:{preview:$('preview').checked}});$('tick').onclick=()=>req('tick');$('refresh').onclick=()=>req('refresh');$('epolicy').onchange=()=>req('environment_policy',{policy:$('epolicy').value});$('realm').onchange=renderScenes;$('sceneRollback').onclick=()=>req('scene_rollback',{family:$('realm').value});$('motion').onchange=()=>{start=performance.now();redrawAvatar()};setInterval(()=>{if($('auto').checked&&!dirty&&!document.hidden&&!busy)req('tick')},4000);
function draw(t){requestAnimationFrame(draw);let a=state?.animations[$('motion').value],q=state?.status.settings;if(t-last<1000/(q?.fps||12))return;last=t;cx.clearRect(0,0,cv.width,cv.height);if(!a||!im?.complete||!im.naturalWidth)return;let i=Math.floor((t-start)/a.frame_ms);i=a.loop?i%a.frames.length:Math.min(i,a.frames.length-1);let [x,y,w,h]=a.frames[i];cx.drawImage(im,x,y,w,h,0,0,cv.width,cv.height)}requestAnimationFrame(draw);req('status',{},true);</script></html>'''

def wcc_http(world,port=8773,studio=None,root=None):
    from http.server import HTTPServer,BaseHTTPRequestHandler
    from urllib.parse import urlparse
    import secrets
    token=secrets.token_hex(24);host='127.0.0.1:'+str(port);root=pathlib.Path(root or '.').resolve()
    class Handler(BaseHTTPRequestHandler):
        def log_message(self,*a):pass
        def send(self,body,typ,code=200):
            self.send_response(code);self.send_header('Content-Type',typ);self.send_header('Cache-Control','no-store');self.send_header('X-Content-Type-Options','nosniff');self.send_header('Content-Security-Policy',"default-src 'self'; script-src 'unsafe-inline'; style-src 'unsafe-inline'; img-src 'self' data:; frame-ancestors 'none'");self.end_headers();self.wfile.write(body)
        def j(self,data,code=200):self.send(json.dumps(data).encode(),'application/json',code)
        def do_GET(self):
            if self.headers.get('Host')!=host:return self.j({'error':'Local host only'},403)
            p=urlparse(self.path).path
            if p=='/creator' or (p=='/' and studio is None):return self.send(WCC_PAGE.replace('__TOKEN__',token).encode(),'text/html; charset=utf-8')
            if p=='/' and studio:return self.send((root/'studio_v09.html').read_text().replace('__TOKEN__',token).encode(),'text/html; charset=utf-8')
            if p.startswith('/wcc-assets/'):
                name=p.rsplit('/',1)[-1];base=world.c.root/'assets';ext='svg';typ='image/svg+xml'
            elif p.startswith('/visual-assets/') and world.catalogue:
                name=p.rsplit('/',1)[-1];
                if not re.fullmatch(r'[0-9a-f]{64}\.png',name):return self.j({'error':'Not found'},404)
                base=world.png_path(name[:-4]).parent;ext='png';typ='image/png'
                if not world.d or name not in {v['sha256']+'.png' for r in list(world.d['records'].values())+[t['row'] for t in world.c.d['scene_trials'].values()] for v in r['profiles'].values()}:return self.j({'error':'Asset not in catalogue'},404)
            elif studio and p.startswith('/assets/'):
                a=(root/p.lstrip('/')).resolve();typ={'.png':'image/png','.gif':'image/gif','.webp':'image/webp'}.get(a.suffix)
                if (root/'assets') in a.parents and a.is_file() and typ:return self.send(a.read_bytes(),typ)
                return self.j({'error':'Not found'},404)
            else:return self.j({'error':'Not found'},404)
            if not re.fullmatch(r'[0-9a-f]{64}\.'+ext,name) or not (base/name).is_file():return self.j({'error':'Not found'},404)
            raw=(base/name).read_bytes()
            if digest(raw)!=name[:-4]:return self.j({'error':'Asset integrity failure'},409)
            return self.send(raw,typ)
        def do_POST(self):
            if self.path not in ('/creator-action','/action') or self.headers.get('Host')!=host or self.headers.get('Origin')!='http://'+host or not secrets.compare_digest(self.headers.get('X-Studio-Token',''),token):return self.j({'error':'Local authorization required'},403)
            try:
                n=int(self.headers.get('Content-Length',0))
                if not 1<=n<=12000:raise ValueError('Invalid request length')
                a=json.loads(self.rfile.read(n))
                if not isinstance(a,dict):raise ValueError('Expected action object')
                if self.path=='/creator-action':
                    r=world.act(a)
                    if studio:studio.sync_creator_settings()
                elif studio:r=studio.act(a)
                else:raise ValueError('Studio not connected')
                self.j(r)
            except (ValueError,KeyError,TypeError,IndexError,RuntimeError,OSError) as e:self.j({'error':str(e)[:300]},400)
    server=HTTPServer(('127.0.0.1',port),Handler);print(WCC_BUILD+' · http://'+host,flush=True)
    try:server.serve_forever()
    except KeyboardInterrupt:pass
    finally:server.server_close()
def wcc_main():
    if len(sys.argv)>1 and sys.argv[1]=='foundry':del sys.argv[1];return nexus_main()
    p=argparse.ArgumentParser(description=WCC_BUILD);p.add_argument('--data',default='wcc08_data');p.add_argument('--sprite-source');p.add_argument('--reference');p.add_argument('--catalogue');p.add_argument('--bus');s=p.add_subparsers(dest='cmd',required=True)
    for n in ('status','verify','tick','view'):s.add_parser(n)
    q=s.add_parser('create');q.add_argument('name');q.add_argument('--family',choices=FAMILY_NAMES,default='Patchwork');q.add_argument('--look',default='{}')
    q=s.add_parser('action');q.add_argument('json_action');q=s.add_parser('serve');q.add_argument('--port',type=int,default=8773)
    a=p.parse_args();bus=None
    if a.bus:
        from wabbit_common import Bus
        bus=Bus(a.bus)
    base=pathlib.Path(__file__).resolve().parent;src=base/'wcc_sources';fresh=not (pathlib.Path(a.data)/'creator.json').exists()
    sprite=a.sprite_source or (src/'sprite' if fresh and (src/'sprite'/'sprite_archive.json').is_file() else None);ref=a.reference or (src/'wvf_style_memory.json' if fresh and (src/'wvf_style_memory.json').is_file() else None)
    catalogue=a.catalogue or next((x for x in (base/'visual_foundry'/'catalogue',base/'wcc_scene_sample') if (x/'manifest.json').is_file()),None)
    c=CharacterCreator(a.data,sprite,ref,bus);w=CreatorWorld(c,catalogue)
    if a.cmd=='serve':return wcc_http(w,a.port)
    if a.cmd=='create':r=c.create(a.name,a.family,dict(LOOK_DEFAULT,**json.loads(a.look)))
    elif a.cmd=='verify':r=w.verify()
    elif a.cmd=='tick':r=w.tick()
    elif a.cmd=='action':r=w.act(json.loads(a.json_action))
    elif a.cmd=='view':r=w.view()
    else:r=c.status()
    print(json.dumps(r,indent=2,ensure_ascii=False));return 0
if __name__=='__main__':
    try:raise SystemExit(wcc_main())
    except (ValueError,RuntimeError,OSError,KeyError,ImportError) as e:raise SystemExit('WCC08: '+str(e))
