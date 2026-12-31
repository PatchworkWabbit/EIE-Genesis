#!/usr/bin/env python3
"""Da Vinci Consortium: independent bounded cooperative construction engine.
All geometry, materials and controls here are authored game primitives, not native EIE proofs.
Run without other files; optional Nexus connection uses wabbit_common in the game package.
"""
import argparse, hashlib, json, os, tempfile, uuid
from pathlib import Path
VERSION='0.1.0'
ROOT=Path(__file__).resolve().parent
PALETTES={'amber':['#36271b','#caa36a','#f5c16f'],'sky':['#354b67','#dce7e0','#83d5ef'],'inverse':['#332044','#b998dc','#e1a8fa']}
# Each slot: unique address, part type, x, y, width, height. Geometry is in game units.
BLUEPRINTS={
 'zord':[['body','plate',0,0,86,100],['head','head',0,-78,65,58],['ear_l','ear',-18,-128,14,52],['ear_r','ear',18,-128,14,52],['arm_l','limb',-65,4,28,88],['arm_r','limb',65,4,28,88],['leg_l','limb',-25,86,26,70],['leg_r','limb',25,86,26,70],['foot_l','plate',-25,130,38,20],['foot_r','plate',25,130,38,20],['driver','gear',-24,0,24,24],['follower','gear',0,0,24,24],['output','gear',24,0,24,24],['lens','lens',0,-78,25,25],['library','book',0,32,42,24],['lamp','lens',0,-39,15,15]],
 'bridge':[['deck','plate',0,-10,150,24],['support_l','limb',-50,27,18,70],['support_r','limb',50,27,18,70],['rail_l','plate',-40,-31,66,10],['rail_r','plate',40,-31,66,10],['lamp_l','lens',-65,-45,14,14],['lamp_r','lens',65,-45,14,14]],
 'clockwork':[['frame','plate',0,0,126,62],['driver','gear',-34,0,34,34],['follower','gear',0,0,34,34],['output','gear',34,0,34,34],['lamp','lens',0,-42,20,20]],
 'portal':[['frame','plate',0,0,100,120],['ring','lens',0,0,85,85],['driver','gear',-24,70,24,24],['follower','gear',0,70,24,24],['output','gear',24,70,24,24],['pedestal','plate',0,90,110,18]]}
ROLES=('sculptor','engineer','painter','verifier','reproducer','archivist')
def digest(o):return hashlib.sha256(json.dumps(o,sort_keys=True,separators=(',',':'),allow_nan=False).encode()).hexdigest()
def save(p,d):
 p=Path(p);p.parent.mkdir(parents=True,exist_ok=True);fd,t=tempfile.mkstemp(dir=p.parent)
 try:
  with os.fdopen(fd,'w') as f:json.dump(d,f,indent=2,allow_nan=False);f.flush();os.fsync(f.fileno())
  os.replace(t,p)
 finally:
  if os.path.exists(t):os.unlink(t)
def shape(slot):
 _,kind,_,_,w,h=slot
 return {'type':kind,'width':w,'height':h,'shape':{'plate':'rect','head':'ellipse','ear':'ellipse','limb':'rect','gear':'cog','lens':'ellipse','book':'rect'}[kind]}
def wiring(slots):
 """Find touching gear chain from the authored driver; other parts use passive mounts."""
 names=[s[0] for s in slots];gears=[s for s in slots if s[1]=='gear'];edges=[];directions={};attempts=0
 if gears:
  first=next((g for g in gears if g[0]=='driver'),gears[0]);directions[first[0]]=1;edges.append(['control',first[0],'drive']);todo=[first]
  while todo:
   a=todo.pop(0)
   for b in gears:
    if a==b:continue
    attempts+=1
    if (a[2]-b[2])**2+(a[3]-b[3])**2 != ((a[4]+b[4])/2)**2:continue
    if b[0] in directions:
     if directions[b[0]]==directions[a[0]]:raise ValueError('Inconsistent gear loop')
    else:directions[b[0]]=-directions[a[0]];edges.append([a[0],b[0],'drive']);todo.append(b)
  # Separate gear clusters in partial subassemblies receive temporary local drives.
  if len(directions)!=len(gears):
   if len(slots)==len(BLUEPRINTS['zord']) or set(names) in [set(s[0] for s in bp) for bp in BLUEPRINTS.values()]:raise ValueError('Disconnected full gear network')
   for b in gears:
    if b[0] not in directions:directions[b[0]]=1;edges.append(['control',b[0],'drive'])
 for s in slots:
  if s[1]!='gear':edges.append(['control',s[0],'mount'])
 return {'edges':edges,'directions':directions,'attempts':attempts}
def product(kind,palette,slots,children):
 return {'kind':kind,'palette':palette,'slots':slots,'children':children,'parts':[{'slot':s[0],'x':s[2],'y':s[3],**shape(s),'colors':PALETTES[palette]} for s in slots],'wiring':wiring(slots),'evidence':'game_construction'}
def validate_slots(kind,slots):
 if kind not in BLUEPRINTS or not isinstance(slots,list) or not slots:raise ValueError('Invalid slots')
 bp=BLUEPRINTS[kind];names=[s[0] for s in slots]
 if len(set(names))!=len(names) or [s for s in bp if s[0] in names]!=slots:raise ValueError('Invalid blueprint slots')
def verify(r,recipes,trail=()):
 p=r['product'];rid=r['id'];validate_slots(p['kind'],p['slots'])
 if rid in trail or len(trail)>16 or digest(p)!=rid or p!=product(p['kind'],p['palette'],p['slots'],p['children']):raise ValueError('Recipe integrity or replay mismatch')
 if p['children']:
  if len(p['children'])!=2:raise ValueError('Expected split pair')
  children=[recipes[x] for x in p['children']]
  if [c['id'] for c in children]!=p['children']:raise ValueError('Child reference mismatch')
  for child in children:
   verify(child,recipes,trail+(rid,));c=child['product']
   if (c['kind'],c['palette'])!=(p['kind'],p['palette']):raise ValueError('Incompatible child')
  if [s for c in children for s in c['product']['slots']]!=p['slots']:raise ValueError('Incomplete assembly')
 return True
class Consortium:
 def __init__(self,path,bus=None):
  self.path=Path(path);self.bus=bus
  self.d=json.loads(self.path.read_text()) if self.path.exists() else {'schema':1,'instance':uuid.uuid4().hex,'next':0,'jobs':{},'recipes':{},'workers':{},'recalls':0,'part_recalls':0,'parts':{},'cursor':0,'roots':[],'outbox':[],'native':{},'turns':{},'imported':{}}
  if self.d['schema']!=1:raise ValueError('Archive version')
  for k,r in self.d['recipes'].items():
   if k!=r['id']:raise ValueError('Recipe key mismatch')
   verify(r,self.d['recipes'])
  for k,p in self.d['parts'].items():
   if digest(p)!=k:raise ValueError('Part integrity')
  if bus:
   if self.d.get('bus_id',bus.instance)!=bus.instance:raise ValueError('Different Nexus instance')
   self.d['bus_id']=bus.instance;bus.register('da-vinci',VERSION,['consortium.release','consortium.native.reference'])
  self.save()
 def save(self):save(self.path,self.d)
 def new(self,kind,palette,slots,capacity,parent=None,depth=0,reference=None):
  i=str(self.d['next']);self.d['next']+=1
  self.d['jobs'][i]={'id':i,'parent':parent,'depth':depth,'kind':kind,'palette':palette,'slots':slots,'capacity':capacity,'reference':reference,'children':[],'stage':'split','state':'pending','receipts':[],'draft':{}}
  return i
 def submit(self,kind='zord',palette='amber',capacity=3,reference=None):
  if kind not in BLUEPRINTS or palette not in PALETTES or type(capacity)!=int or not 1<=capacity<=16:raise ValueError('Invalid construction options')
  if reference is not None and reference not in self.d['native']:raise ValueError('Unknown native reference')
  if sum(j['state']=='pending' for j in self.d['jobs'].values())>128:raise ValueError('Finish outstanding work first')
  i=self.new(kind,palette,BLUEPRINTS[kind],capacity,reference=reference);self.d['roots'].append(i);self.save();return i
 def receipt(self,j,role,detail):
  # Each recruited consortium owns three persistent identities; verification is separate.
  wid=self.d['instance'][:10]+'.'+j['id']+'.'+role
  r={'worker':wid,'role':role,'job':j['id'],'detail':detail};j['receipts'].append(r);self.d['workers'].setdefault(wid,[]).append(r)
 def ready(self,j):return j['state']=='pending' and (j['stage']!='wait' or all(self.d['jobs'][c]['state']=='complete' for c in j['children']))
 def step(self,j):
  stage=j['stage'];slots=j['slots'];draft=j['draft'];kind=j['kind'];palette=j['palette']
  if stage=='split':
   # Reuse a previously verified assembly regardless of which consortium earned it.
   for rid,r in self.d['recipes'].items():
    p=r['product']
    if (p['kind'],p['palette'],p['slots'])==(kind,palette,slots):
     verify(r,self.d['recipes']);j['release']=rid;j['state']='complete';j['stage']='complete';self.d['recalls']+=1;self.receipt(j,'archivist','Recalled verified assembly '+rid[:12])
     if j['parent'] is None:self.d['outbox'].append(j['id']);self.d['turns'][j['id']]=0
     return
   if len(slots)>j['capacity']:
    half=len(slots)//2;j['children']=[self.new(kind,palette,s,j['capacity'],j['id'],j['depth']+1,j['reference']) for s in [slots[:half],slots[half:]]];j['stage']='wait';self.receipt(j,'engineer','Recruited two child consortiums');return
   j['stage']='sculptor';self.receipt(j,'engineer','Accepted component workspace');return
  if stage=='wait':j['stage']='sculptor';self.receipt(j,'engineer','Both child releases available');return
  child_ids=[self.d['jobs'][c]['release'] for c in j['children']]
  if stage=='sculptor':
   draft['shapes']=[]
   if child_ids:
    draft['shapes']=[{k:p[k] for k in ('type','width','height','shape')} for c in child_ids for p in self.d['recipes'][c]['product']['parts']]
    self.receipt(j,stage,'Assembled '+str(len(slots))+' child components without rebuilding');j['stage']='engineer';return
   for s in slots:
    part=shape(s);key=digest(part)
    if key in self.d['parts']:self.d['part_recalls']+=1
    else:self.d['parts'][key]=part
    draft['shapes'].append(part)
   self.receipt(j,stage,'Built/recalled '+str(len(slots))+' shapes');j['stage']='engineer'
  elif stage=='engineer':draft['wiring']=wiring(slots);self.receipt(j,stage,'Connected typed ports and gear directions');j['stage']='painter'
  elif stage=='painter':draft['colors']=PALETTES[palette];self.receipt(j,stage,'Applied shared realm materials');j['stage']='verifier'
  elif stage=='verifier':
   p=product(kind,palette,slots,child_ids)
   if draft['shapes']!=[shape(s) for s in slots] or draft['wiring']!=p['wiring'] or draft['colors']!=PALETTES[palette]:raise ValueError('Draft does not replay')
   r={'id':digest(p),'product':p};verify(r,self.d['recipes']);draft['recipe']=r;self.receipt(j,stage,'Verified shape, material, ports and child partition');j['stage']='reproducer'
  elif stage=='reproducer':
   p=product(kind,palette,slots,child_ids)
   if draft['recipe']!={'id':digest(p),'product':p}:raise ValueError('Independent reconstruction differs')
   self.receipt(j,stage,'Reconstructed from supplied primitives');j['stage']='archivist'
  elif stage=='archivist':
   r=draft['recipe'];verify(r,self.d['recipes']);rid=r['id']
   if rid in self.d['recipes']:self.d['recalls']+=1
   self.d['recipes'][rid]=r;j['release']=rid;j['state']='complete';j['stage']='complete';self.receipt(j,stage,'Universal release '+rid[:12]);
   if j['parent'] is None:self.d['outbox'].append(j['id']);self.d['turns'][j['id']]=0
  else:raise ValueError('Unknown work stage')
 def tick(self,budget=48):
  if type(budget)!=int or not 1<=budget<=256:raise ValueError('Budget 1–256')
  for _ in range(budget):
   ready=[j for j in self.d['jobs'].values() if self.ready(j)]
   if not ready:break
   j=min(ready,key=lambda x:(len(x['receipts']),int(x['id'])))
   self.step(j);self.save()
  if self.bus:self.sync()
  return self.status()
 def bundle(self,i):
  j=self.d['jobs'][i];rid=j['release'];rs={}
  def collect(k):
   if k in rs:return
   r=self.d['recipes'][k];rs[k]=r
   for c in r['product']['children']:collect(c)
  collect(rid)
  return {'instance':self.d['instance'],'job':i,'root':rid,'recipes':rs,'native_reference':self.d['native'].get(j['reference']),'evidence':'game_construction'}
 def sync(self):
  if not self.bus:raise ValueError('Connect Nexus first')
  for i in list(self.d['outbox']):
   b=self.bundle(i);self.bus.publish('da-vinci',VERSION,'consortium.release',b,'game',b['instance']+':'+i);self.d['outbox'].remove(i);self.save()
  for e in self.bus.pull(self.d['cursor'],100):
   p=e['payload']
   if e['source']=='route-worker' and e['kind']=='genesis.route.result' and p.get('state')=='found':self.d['native'][e['id']]={k:p.get(k) for k in ('lineage','build','proof','owner','journal_sha256','core_sha256')}
   if e['source']=='da-vinci' and e['kind']=='consortium.release' and p.get('instance')!=self.d['instance']:
    r=p['recipes'][p['root']];verify(r,p['recipes']);
    if r['product']['slots']!=BLUEPRINTS[r['product']['kind']] or p['evidence']!='game_construction':raise ValueError('Incomplete external release')
    for k,v in p['recipes'].items():
     if k!=v['id']:raise ValueError('Recipe key mismatch')
     verify(v,p['recipes']);self.d['recipes'][k]=v
    key=p['instance']+':'+p['job'];self.d['imported'][key]={'release':p['root'],'native_reference':p['native_reference']};self.d['turns'].setdefault(key,0)
   self.d['cursor']=e['seq'];self.save()
 def activate(self,i):
  if i in self.d['imported']:rid=self.d['imported'][i]['release']
  elif i in self.d['roots'] and self.d['jobs'][i]['state']=='complete':rid=self.d['jobs'][i]['release']
  else:raise ValueError('Select completed root construction')
  r=self.d['recipes'][rid];verify(r,self.d['recipes']);self.d['turns'][i]+=1;self.save();return {'id':i,'turn':self.d['turns'][i],'gear_angles':{k:v*self.d['turns'][i]*30 for k,v in r['product']['wiring']['directions'].items()}}
 def status(self):
  builds=[]
  for i in self.d['roots']:
   j=self.d['jobs'][i];builds.append({'id':i,'kind':j['kind'],'state':j['state'],'release':self.d['recipes'].get(j.get('release')),'turn':self.d['turns'].get(i,0),'reference':j['reference']})
  for i,j in self.d['imported'].items():builds.append({'id':i,'kind':self.d['recipes'][j['release']]['product']['kind'],'state':'complete','release':self.d['recipes'][j['release']],'turn':self.d['turns'][i],'reference':j['native_reference']})
  return {'version':VERSION,'jobs':len(self.d['jobs']),'pending':sum(j['state']=='pending' for j in self.d['jobs'].values()),'depth':max([j['depth'] for j in self.d['jobs'].values()] or [0]),'workers':len(self.d['workers']),'receipts':sum(map(len,self.d['workers'].values())),'recipes':len(self.d['recipes']),'recalls':self.d['recalls'],'part_recalls':self.d['part_recalls'],'parts':len(self.d['parts']),'builds':builds[-12:],'recent_jobs':[{k:j[k] for k in ('id','parent','depth','stage','state','children')} for j in list(self.d['jobs'].values())[-24:]],'native_refs':list(self.d['native'])[-24:]}
if __name__=='__main__':
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--data',default=str(ROOT/'consortium_data'/'archive.json'));p.add_argument('--bus');p.add_argument('action',choices=['submit','tick','status','sync','activate']);p.add_argument('--kind',choices=BLUEPRINTS,default='zord');p.add_argument('--palette',choices=PALETTES,default='amber');p.add_argument('--capacity',type=int,default=3);p.add_argument('--budget',type=int,default=128);p.add_argument('--id',default='0');p.add_argument('--reference');a=p.parse_args();bus=None
 if a.bus:
  from wabbit_common import Bus
  bus=Bus(a.bus)
 c=Consortium(a.data,bus)
 if a.action=='submit':c.submit(a.kind,a.palette,a.capacity,a.reference)
 elif a.action=='tick':c.tick(a.budget)
 elif a.action=='sync':c.sync()
 elif a.action=='activate':c.activate(a.id)
 print(json.dumps(c.status(),indent=2))
