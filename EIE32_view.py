"""Live Matrix observer for EIE32. All math used here is display-only."""
import argparse
import math
import queue
import threading
from collections import deque
import EIE32 as core

GREEN=(66,255,138); CYAN=(54,210,255); AMBER=(255,191,77); PURPLE=(190,112,255); WHITE=(224,255,235); DIM=(41,105,66)

def short(x,n=100):
    x=str(x); return x if len(x)<=n else x[:n-3]+'...'

def numeric(q):
    return (-1 if q[3] else 1)*len(q[1])/len(q[2])

def projected(st):
    # Noncardinal formal rays have NO established Euclidean metric in core.
    # This projection is solely a screen convention, never fed to the engine.
    x=y=0.0
    for ray,amount in st[0]:
        t=numeric(ray)*math.pi/2; m=numeric(amount)
        x+=m*math.cos(t); y+=m*math.sin(t)
    return x,y,numeric(st[1])*math.pi/2

def collect(e,start=0,birth_start=0):
    """Chronological observer records derived from genuine proof IDs."""
    births={}
    for p,wid,parent in e.local_births[birth_start:]:
        if start<=p<=len(e.proofs): births.setdefault(p,[]).append((wid,parent,projected(e.wabbits[wid]['birth'])))
    jumps={r[0]:r for r in e.symbolic_visits if r[0]>=start}
    echoes={r[k] for r in e.counter_chain for k in ('edge','return','tangent_back')}
    echoes.update(r['back'] for r in e.return_reports)
    counter_returns={r['return']:j for j,r in enumerate(e.counter_chain)}
    discoveries={}
    for w,k,why,p in e.discovery:
        if isinstance(p,int) and p>=start: discoveries.setdefault(p,[]).append(k)
    for p in range(start,len(e.proofs)+1):
        for wid,parent,st in births.get(p,[]): yield ('birth',p,wid,parent,st)
        if p==len(e.proofs): break
        wave,wid,(op,ids),begin,end,out,trace,before=e.proofs[p]
        title='P%d W%s %s -> %s'%(p,wid,op,short(core.label(out),90))
        if op=='P':
            if p in counter_returns:
                # Full reconstructed echo is genuine linked evidence. Not the merged shortcut trace.
                refs,trace,counts=e.counter_echo(counter_returns[p]); title+=' [echo refs '+str(len(refs))+']'
                points=tuple(projected(st) for st in trace)
                actions=('S',)*(len(points)-1)
            else:
                points=tuple(projected(st) for st in trace); actions=tuple(a for a,v in out[1])
            yield ('path',p,wid,points,actions,p in echoes,title)
        elif p in jumps:
            _,_,old,expr,result,first=jumps[p]
            typ=e.terms[result][0]
            coord=projected(e.terms[result][1]) if typ=='coordinate' else None
            yield ('jump',p,wid,old,expr,result,typ,short(core.label(e.terms[result]),90),coord,first,title)
        else:
            yield ('proof',p,wid,op,title)
        if p in discoveries: yield ('new',p,len(discoveries[p]))

def snapshot(e):
    chain=e.counter_chain
    word=core.label(e.terms[chain[-1]['value']]) if chain else '0'
    return (e.wave,len(e.proofs),len(e.terms),len(e.wabbits),len(e.symbolic_links),word,len(e.spin_laps))

def worker(journal,commands,results):
    try:
        e=core.Genesis.load(journal)
        results.put(('batch',list(collect(e)),snapshot(e)))
        while True:
            cmd=commands.get()
            if cmd=='quit': return
            start=len(e.proofs); birth_start=len(e.local_births); e.run(); e.save(journal)
            results.put(('batch',list(collect(e,start,birth_start)),snapshot(e)))
    except Exception as err: results.put(('error',str(err)))

def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--journal',default=core.ARCHIVE); ap.add_argument('--size',default='1100x720'); a=ap.parse_args()
    try: import pygame as pg
    except ImportError: raise SystemExit('Install Pygame in the Python environment: pip install pygame. Engine CLI works without Pygame.')
    pg.init(); width,height=map(int,a.size.lower().split('x')); screen=pg.display.set_mode((width,height),pg.RESIZABLE); pg.display.set_caption(core.BUILD+' | MATRIX observer')
    clock=pg.time.Clock(); font=pg.font.SysFont('monospace',14); tiny=pg.font.SysFont('monospace',12); big=pg.font.SysFont('monospace',20,bold=True)
    commands=queue.Queue(); results=queue.Queue(); th=threading.Thread(target=worker,args=(a.journal,commands,results),daemon=False); th.start()
    pending=deque(); trail=deque(maxlen=12000); links=deque(maxlen=800); nodes={}; actors={}; log=deque(maxlen=12); active=None; count=0; pulse=0; zoom=24.; pan=[0.,0.]; speed=40.; accumulator=0.; running=True; playing=True; waiting=True; stats=(0,0,0,0,0,'0',0); error=''; show_graph=True
    def line(text,x,y,color=GREEN,f=font): screen.blit(f.render(short(text,160),True,color),(x,y))
    def node(t):
        # Deterministic graph layout from typed term ID, not physical coordinates.
        return (t*137.508%360)*math.pi/180, 20+((t*31)%100)
    while running:
        dt=clock.tick(60)/1000; width,height=screen.get_size(); side= min(350,max(210,width//3)); mapw=max(100,width-side); center=(mapw/2+pan[0],height*.47+pan[1]); graphcenter=(mapw+side/2,height*.60)
        def point(st): return int(center[0]+st[0]*zoom),int(center[1]-st[1]*zoom)
        def gpoint(t):
            angle,rad=node(t); return int(graphcenter[0]+rad*math.cos(angle)),int(graphcenter[1]+rad*math.sin(angle))
        for ev in pg.event.get():
            if ev.type==pg.QUIT: running=False
            elif ev.type==pg.KEYDOWN:
                if ev.key==pg.K_ESCAPE: running=False
                elif ev.key==pg.K_SPACE: playing=not playing
                elif ev.key==pg.K_RIGHT: speed=min(2000,speed*2)
                elif ev.key==pg.K_LEFT: speed=max(1,speed/2)
                elif ev.key==pg.K_UP: zoom=min(200,zoom*1.25)
                elif ev.key==pg.K_DOWN: zoom=max(.5,zoom/1.25)
                elif ev.key==pg.K_g: show_graph=not show_graph
                elif ev.key==pg.K_c: trail.clear(); links.clear()
                elif ev.key==pg.K_r: pan[:]=[0.,0.]; zoom=24.
                elif ev.key==pg.K_n and not playing: accumulator+=1
            elif ev.type==pg.MOUSEWHEEL: zoom=max(.5,min(200,zoom*1.15**ev.y))
            elif ev.type==pg.MOUSEMOTION and ev.buttons[0]: pan[0]+=ev.rel[0]; pan[1]+=ev.rel[1]
        try:
            while True:
                msg=results.get_nowait(); waiting=False
                if msg[0]=='error': error=msg[1]; playing=False
                else: pending.extend(msg[1]); stats=msg[2]
        except queue.Empty: pass
        if playing: accumulator+=dt*speed
        budget=min(300,int(accumulator)); accumulator-=budget
        for _ in range(budget):
            if active:
                p,wid,pts,actions,echo,title,index=active
                if index<len(actions):
                    before,after=pts[index:index+2]; act=actions[index]; actors[wid]=(after,CYAN if echo else GREEN)
                    trail.append((before,after,CYAN if echo else GREEN,act)); active=(p,wid,pts,actions,echo,title,index+1)
                else: active=None; log.appendleft((title,CYAN if echo else GREEN)); count=p+1
                continue
            if not pending: break
            ev=pending.popleft(); kind=ev[0]
            if kind=='birth': _,p,wid,parent,st=ev; actors[wid]=(st,WHITE); log.appendleft(('W'+wid+' born',WHITE))
            elif kind=='path': _,p,wid,pts,acts,echo,title=ev; active=(p,wid,pts,acts,echo,title,0); actors[wid]=(pts[0],CYAN if echo else GREEN)
            elif kind=='jump':
                _,p,wid,old,expr,result,typ,label,coord,first,title=ev; nodes[result]=(typ,label); links.append((old,result,p)); count=p+1; log.appendleft(('SYMBOLIC P%d %s: %s'%(p,typ,label),PURPLE))
                # Do NOT move the physical actor for a symbolic visit.
                if coord is not None: trail.append((coord,coord,PURPLE,'J'))
            elif kind=='proof':
                _,p,wid,op,title=ev; count=p+1; col=AMBER if op=='X' else PURPLE if op in ('M','K') else DIM; log.appendleft((title,col))
                if wid in actors and op in ('X','M','K'):
                    st,_=actors[wid]; trail.append((st,st,col,'J'))
            elif kind=='new': pulse=.3
        if playing and not waiting and not pending and not active and not error: waiting=True; commands.put('wave')
        screen.fill((2,9,5)); screen.set_clip(pg.Rect(0,0,mapw,height))
        grid=max(20,int(zoom)); ox=int(center[0])%grid; oy=int(center[1])%grid
        for x in range(ox,mapw,grid): pg.draw.line(screen,(12,36,23),(x,0),(x,height))
        for y in range(oy,height,grid): pg.draw.line(screen,(12,36,23),(0,y),(mapw,y))
        pg.draw.line(screen,DIM,(0,int(center[1])),(mapw,int(center[1]))); pg.draw.line(screen,DIM,(int(center[0]),0),(int(center[0]),height))
        for start,end,col,act in trail:
            x,y=point(end)
            if act=='S': pg.draw.line(screen,col,point(start),(x,y),1)
            elif act=='J': pg.draw.circle(screen,col,(x,y),6,1)
            else: pg.draw.circle(screen,col,(x,y),3,1)
        for wid,(st,col) in list(actors.items())[-1200:]:
            x,y=point(st)
            if 0<=x<mapw and 0<=y<height:
                pg.draw.circle(screen,col,(x,y),2); pg.draw.line(screen,col,(x,y),(int(x+6*math.cos(st[2])),int(y-6*math.sin(st[2]))))
        pulse=max(0,pulse-dt); pg.draw.circle(screen,WHITE if pulse else GREEN,point((0,0,0)),8 if pulse else 5); line('Z0',*point((0,0,0)),WHITE,tiny)
        screen.set_clip(None); pg.draw.rect(screen,(4,17,10),(mapw,0,side,height)); pg.draw.line(screen,DIM,(mapw,0),(mapw,height))
        line('EIE // STAGE 32',12,10,GREEN,big); line('Formal ray projection (not Euclidean proof)',12,37,DIM,tiny)
        for j,t in enumerate(['Wave %d | archive P %d'%(stats[0],stats[1]),'Playback P %d | queued %d'%(count,len(pending)), 'Terms %d | Wabbits %d'%(stats[2],stats[3]),'Symbolic links %d | W%s'%(stats[4],stats[5]),'W0 laps %d | speed %.0f'%(stats[6],speed), 'ENGINE '+('ERROR' if error else 'WORKING' if waiting else 'SAVED'), 'SPACE pause | N single event','Arrows speed/zoom | drag pan','G graph | C clear view | R reset']): line(t,mapw+8,10+j*18,GREEN,tiny)
        if show_graph:
            line('SYMBOLIC ADDRESS SPACE',mapw+8,int(height*.37),PURPLE,tiny)
            for old,new,p in links: pg.draw.line(screen,(72,35,100),gpoint(old),gpoint(new))
            for t in list(nodes)[-150:]: pg.draw.circle(screen,PURPLE,gpoint(t),2)
        for j,(t,col) in enumerate(list(log)[:6]): line(short(t, max(20,side//7-1)),mapw+8,height-120+j*16,col,tiny)
        if error: line(error,12,height-24,AMBER,tiny)
        pg.display.flip()
    commands.put('quit'); pg.quit(); th.join()

if __name__=='__main__': main()
