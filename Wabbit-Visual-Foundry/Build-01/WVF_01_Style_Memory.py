#!/usr/bin/env python3
"""Wabbit Visual Foundry — Build 01 / Style Memory Core.
Standalone archive, reference observer and approval ledger. Game-side only.
Pillow is optional for the engine, required for new pixel observations.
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
if __name__=='__main__':
    try: raise SystemExit(main())
    except (ValueError,RuntimeError,OSError,KeyError,zipfile.BadZipFile) as exc: raise SystemExit('WVF: '+str(exc))
