#!/usr/bin/env python3
"""EIE Genesis Stage 33 visual integration, revision 1.
Only the worker owns the engine and journal. UI consumes immutable snapshots.
No mathematical primitives are added; math is used only to project formal rays.
"""
import contextlib
import io
import math
import os
from pathlib import Path
import queue
import threading
import textwrap

VIEW_BUILD = 'EIE Genesis Stage 33 | integration fix 1'
BASE = Path(__file__).resolve().parent


def point(st):
    """Display projection, never a mathematical coordinate identity."""
    x = y = 0.0
    for ray, value in st[0]:
        a = len(ray[1]) / len(ray[2]) * (-1 if ray[3] else 1)
        n = len(value[1]) / len(value[2]) * (-1 if value[3] else 1)
        x += n * math.cos(a * math.pi / 2)
        y += n * math.sin(a * math.pi / 2)
    return x, y


def read_command(e, core, raw):
    """Read-only command surface; no legacy catch-all can mutate the archive."""
    a = raw.split(); cmd = a[0].lower() if a else ''
    if not cmd: return ''
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        if cmd == 'help':
            print('index | index all | complex-index | symbolic-index | roles-index | calculus-index')
            print('recipe-index | nexus-index | wabbit-index | recipe TEXT | coordinate VALUE | value NUMBER | term T#')
            print('next | previous | coverage | status | debug verify | path P# | wabbit ID | symbolic [ID]')
            print('relationships | rates | chain [P#] | slices [P#] | counter-chain [N] | z0')
            print('Use Run / Step for exploration; Save+Exit to close safely. Queries never execute new math.')
        elif cmd == 'status': print(e.summary())
        elif raw.lower() == 'debug verify': print(e.verify())
        elif cmd == 'path' and len(a) == 2:
            i = int(a[1].lstrip('Pp'))
            if not 0 <= i < len(e.proofs): raise ValueError('No such proof')
            e.show_path(i)
        elif cmd == 'wabbit' and len(a) == 2: e.show_wabbit(a[1])
        elif cmd == 'symbolic': e.show_symbolic(a[1] if len(a)>1 else None)
        elif cmd == 'relationships': e.show_relationships()
        elif cmd == 'rates': e.show_rates()
        elif cmd == 'z0': e.show_z0()
        elif cmd in ('chain','slices'):
            i = int(a[1].lstrip('Pp')) if len(a)>1 else None
            (e.show_chain if cmd=='chain' else e.show_slices)(i)
        elif cmd == 'counter-chain': e.show_counter_chain(int(a[1]) if len(a)>1 else None)
        elif cmd in ('run','save','exit','quit','ask','clear'):
            print('Use the HUD controls. This command terminal is read-only.')
        elif not e.archive_command(raw): print('Unknown command. Type help.')
    return out.getvalue()


def snapshot(e,core):
    # Restrict rendering cost without discarding any archive records.
    paths=[]
    for i in range(max(0,len(e.proofs)-9000),len(e.proofs)):
        p=e.proofs[i]
        if p[2][0]!='P': continue
        pts=tuple(point(st) for st in p[6])
        acts={a for a,v in p[5][1]}
        paths.append((i,pts,'mixed' if len(acts)>1 else 'step' if 'S' in acts else 'turn'))
    nodes=[]
    for j,(st,p,k) in enumerate(e.nexus_states[-1800:],max(0,len(e.nexus_states)-1800)):
        nodes.append((j,point(st),core.coordinate_alias(st),core.label(st[1]),p,k))
    if not nodes:
        seen=set()
        for i,pts,kind in reversed(paths):
            for st in reversed(e.proofs[i][6]):
                if st in seen: continue
                seen.add(st); nodes.append((-1,point(st),core.coordinate_alias(st),core.label(st[1]),i,0))
                if len(nodes)>=1800: break
            if len(nodes)>=1800: break
    # Mark symbolic visits separately rather than inventing Euclidean locations.
    syms=tuple((p,owner,core.label(e.terms[old]),core.label(e.terms[result]))
               for p,owner,old,expr,result,first in e.symbolic_visits[-150:])
    return dict(wave=e.wave,summary=e.summary(),paths=tuple(paths),nodes=tuple(nodes),symbolic=syms,
                proof_count=len(e.proofs),nexus_count=len(e.nexus_states),
                wabbits=len(e.wabbits),terms=len(e.terms))


class EngineWorker(threading.Thread):
    def __init__(self, core, archive):
        super().__init__(name='Genesis single writer',daemon=False)
        self.core=core; self.archive=archive; self.inbox=queue.Queue(); self.outbox=queue.Queue()
        self.stop_request=threading.Event(); self.failed=False
    def tell(self,kind,data=None): self.outbox.put((kind,data))
    def submit(self,kind,data=None): self.inbox.put((kind,data))
    def close(self): self.stop_request.set(); self.submit('stop')
    def run(self):
        e=None; running=False; dirty=False
        try:
            self.tell('state','REPLAYING SAVED JOURNAL')
            e=self.core.Genesis.load(str(self.archive))
            self.tell('state','VERIFYING REPLAY')
            result=e.verify()
            if not result[0]: raise ValueError('Replay verification failed: '+repr(result))
            self.tell('log','Restored and verified: '+e.summary()+' | '+repr(result))
            self.tell('snapshot',snapshot(e,self.core)); self.tell('state','SAVED / PAUSED')
            while not self.stop_request.is_set():
                try: kind,data=self.inbox.get(timeout=0.04 if running else 0.15)
                except queue.Empty: kind,data=('wave',None) if running else ('idle',None)
                if kind=='stop' or self.stop_request.is_set(): break
                if kind=='toggle':
                    running=not running; self.tell('state','RUNNING' if running else 'SAVED / PAUSED'); continue
                if kind=='pause': running=False; self.tell('state','SAVED / PAUSED'); continue
                if kind=='query':
                    try: self.tell('log','Genesis > '+data+'\n'+read_command(e,self.core,data))
                    except Exception as err: self.tell('log','Cannot complete query: '+str(err))
                    continue
                if kind=='verify':
                    running=False; self.tell('state','VERIFYING'); r=e.verify(); self.tell('log','debug verify: '+repr(r))
                    if not r[0]: raise ValueError('Verification failed: '+repr(r))
                    self.tell('state','SAVED / PAUSED'); continue
                if kind=='save':
                    e.save(str(self.archive)); self.tell('state','SAVED / '+('RUNNING' if running else 'PAUSED')); continue
                if kind not in ('step','wave'): continue
                if kind=='step': running=False
                self.tell('state','BUILDING WAVE '+str(e.wave+1))
                dirty=True; e.run(1)
                # A failed/partial wave is never deliberately journaled.
                e.save(str(self.archive)); dirty=False
                self.tell('snapshot',snapshot(e,self.core)); self.tell('state','SAVED / '+('RUNNING' if running else 'PAUSED'))
            self.tell('state','FINAL SAVE / VERIFY')
            r=e.verify()
            if not r[0]: raise ValueError('Final verification failed: '+repr(r))
            if not dirty: e.save(str(self.archive))
            self.tell('log','Closed at verified wave '+str(e.wave)+' | '+repr(r))
            self.tell('closed',True)
        except Exception as err:
            self.failed=True; self.tell('state','ERROR — LAST COMPLETED SAVE RETAINED')
            self.tell('log',type(err).__name__+': '+str(err)+'\nNo partial wave will be saved by the viewer. Preserve the journal and inspect the error.')
            self.tell('closed',False)


def main():
    import EIE33 as core
    import pygame as pg
    if 'Stage 33' not in core.BUILD or core.ARCHIVE!='eie_genesis_core_v0_33_0.journal':
        raise SystemExit('Expected the Stage 33 core and its separate journal.')
    archive=BASE/core.ARCHIVE
    if not archive.is_file(): raise SystemExit('Stage 33 journal missing. Run build_EIE33.py first; no new archive created.')
    # OS-backed advisory lock for this viewer. Other standalone programs may not
    # honor it; never run the old CLI/viewer against the same journal concurrently.
    import fcntl
    lock=open(str(archive)+'.viewer.lock','a')
    try: fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
    except BlockingIOError: lock.close(); raise SystemExit('Another Stage 33 viewer is already running.')
    pg.init(); screen=pg.display.set_mode((1000,600),pg.RESIZABLE); pg.display.set_caption(VIEW_BUILD)
    clock=pg.time.Clock(); font=pg.font.Font(None,23); small=pg.font.Font(None,19)
    colors={'bg':(4,13,9),'panel':(9,30,19),'green':(105,246,151),'muted':(121,162,139),'line':(32,81,52),'white':(222,244,229),'mixed':(87,189,255),'turn':(190,121,255),'step':(57,200,112)}
    worker=EngineWorker(core,archive); worker.start()
    data=None; state='STARTING'; log=['Loading saved archive.']; scroll=0; tab='Explore'; command=''; focus=False; closing=False; closed=None
    zoom=34.; pan=[0.,0.]; drag=None; selected=None; buttons=[]; last_size=(0,0); frame=0
    def addlog(s):
        nonlocal scroll
        log.extend(str(s).splitlines()); del log[:-4000]; scroll=0
    def stop():
        nonlocal closing
        if not closing: closing=True; worker.close()
    def text(s,x,y,col='white',f=small): screen.blit(f.render(str(s),True,colors.get(col,col)),(int(x),int(y)))
    def button(label,x,y,w,h,action,active=False):
        r=pg.Rect(x,y,w,h); pg.draw.rect(screen,colors['line'] if active else colors['panel'],r,border_radius=5); pg.draw.rect(screen,colors['line'],r,1,border_radius=5)
        surf=small.render(label,True,colors['green']); screen.blit(surf,surf.get_rect(center=r.center)); buttons.append((r,action))
    def set_tab(t):
        nonlocal tab,focus,scroll
        tab=t; focus=False; scroll=0
    def send(q):
        nonlocal tab,focus,command
        tab='Terminal'; focus=True; command=''; worker.submit('query',q)
    def adjust(factor):
        nonlocal zoom
        zoom=max(.3,min(300,zoom*factor))
    def scrollby(delta):
        nonlocal scroll
        scroll=max(0,scroll+delta)
    def activate():
        nonlocal focus
        focus=True
    def drain():
        nonlocal data,state,closed
        # Keep only newest complete snapshot per frame.
        while True:
            try: kind,v=worker.outbox.get_nowait()
            except queue.Empty: break
            if kind=='snapshot': data=v
            elif kind=='state': state=v
            elif kind=='log': addlog(v)
            elif kind=='closed': closed=v
    try:
        while True:
            drain()
            if closing and closed is not None:
                if not closed: print('\n'.join(log[-12:]))
                break
            W,H=screen.get_size(); top=86; bottom=H-40
            for ev in pg.event.get():
                if ev.type==pg.QUIT: stop(); continue
                if ev.type==pg.KEYDOWN:
                    if ev.key==pg.K_ESCAPE:
                        if focus: focus=False
                        else: stop()
                    elif closing or closed is False: continue
                    elif tab=='Terminal' and focus:
                        if ev.key==pg.K_RETURN:
                            if command.strip(): send(command.strip())
                        elif ev.key==pg.K_BACKSPACE: command=command[:-1]
                        elif ev.key==pg.K_PAGEUP: scroll+=8
                        elif ev.key==pg.K_PAGEDOWN: scroll=max(0,scroll-8)
                        elif ev.unicode and ev.unicode.isprintable(): command+=ev.unicode
                    elif ev.key==pg.K_SPACE: worker.submit('toggle')
                    elif ev.key==pg.K_n: worker.submit('step')
                    elif ev.key==pg.K_t: set_tab('Terminal'); focus=True
                    elif ev.key==pg.K_EQUALS: zoom=min(300,zoom*1.2)
                    elif ev.key==pg.K_MINUS: zoom=max(0.3,zoom/1.2)
                if closing: continue
                if ev.type==pg.MOUSEBUTTONDOWN and ev.button==1:
                    hit=next((act for r,act in reversed(buttons) if r.collidepoint(ev.pos)),None)
                    if hit: hit(); continue
                    if tab=='Terminal' and bottom-30<=ev.pos[1]<bottom: focus=True
                    elif tab=='Explore' and top<=ev.pos[1]<bottom: drag=(ev.pos,tuple(pan))
                elif ev.type==pg.MOUSEBUTTONUP and ev.button==1 and drag:
                    old,p0=drag; drag=None
                    if abs(ev.pos[0]-old[0])+abs(ev.pos[1]-old[1])<8 and data:
                        cx=W/2+pan[0]; cy=(top+bottom)/2+pan[1]
                        near=[( (cx+x*zoom-ev.pos[0])**2+(cy-y*zoom-ev.pos[1])**2, node) for node in data['nodes'] for x,y in [node[1]]]
                        if near:
                            d,node=min(near,key=lambda a:a[0]); selected=node if d<=144 else None
                elif ev.type==pg.MOUSEMOTION and drag:
                    old,p0=drag; pan[:]=[p0[0]+ev.pos[0]-old[0],p0[1]+ev.pos[1]-old[1]]
                elif ev.type==pg.MOUSEWHEEL:
                    if tab=='Explore': zoom=max(.3,min(300,zoom*1.15**ev.y))
                    else: scroll=max(0,scroll+ev.y*4)
            screen.fill(colors['bg']); buttons=[]
            text(VIEW_BUILD,10,5,'green',font); text(state,10,29,'muted')
            if data: text(data['summary'],10,48,'white')
            tabs=['Explore','Symbolic','Terminal','Indexes']; tw=max(64,min(116,(W-16)//4))
            for i,t in enumerate(tabs): button(t,8+i*tw,64,tw-4,23,lambda t=t:set_tab(t),tab==t)
            pg.draw.line(screen,colors['line'],(0,89),(W,89))
            if tab=='Explore':
                cx=W/2+pan[0]; cy=(top+bottom)/2+pan[1]
                def xy(p): return (int(max(-1000000,min(1000000,cx+p[0]*zoom))),int(max(-1000000,min(1000000,cy-p[1]*zoom))))
                screen.set_clip(pg.Rect(0,90,W,max(0,bottom-90)))
                pg.draw.line(screen,colors['line'],(0,int(cy)),(W,int(cy)))
                pg.draw.line(screen,colors['line'],(int(cx),90),(int(cx),bottom))
                if data:
                    for i,pts,kind in data['paths']:
                        if len(pts)>1:
                            pp=[xy(p) for p in pts]
                            if any(abs(x)<1000000 and abs(y)<1000000 for x,y in pp):
                                pg.draw.lines(screen,colors[kind],False,pp,1)
                    for node in data['nodes']:
                        x,y=xy(node[1]);
                        if 0<=x<W and 90<=y<bottom: pg.draw.circle(screen,colors['green'],(x,y),2)
                screen.set_clip(None)
                text('Actual saved traces | green S | blue mixed | violet I | projection only',8,93,'muted')
                if selected:
                    j,pt,coord,h,p,k=selected
                    pg.draw.rect(screen,colors['panel'],(7,bottom-61,min(W-14,475),57),border_radius=5)
                    text('Nexus '+str(j)+' | '+coord+' | heading '+h+' I | P'+str(p),12,bottom-57,'green')
                    button('Coordinate',12,bottom-35,110,26,lambda:send('coordinate '+coord))
                    button('Proof',126,bottom-35,70,26,lambda:send('path P'+str(p)))
                button('+',W-88,92,35,27,lambda:adjust(1.2)); button('-',W-49,92,35,27,lambda:adjust(1/1.2))
            elif tab=='Indexes':
                items=[('Real / rational','index'),('Complex coordinates','complex-index'),('Symbolic expressions','symbolic-index'),('Roles / operations','roles-index'),('Rates / calculus','calculus-index'),('Recipes','recipe-index'),('Wabbits','wabbit-index'),('Nexuses','nexus-index'),('Coverage','coverage'),('All indexes','index all'),('Help','help'),('Verify','debug verify')]
                cols=3 if W>=680 else 2; bw=(W-20)//cols; bh=max(31,min(55,(bottom-100)//((len(items)+cols-1)//cols)))
                for i,(name,q) in enumerate(items): button(name,10+(i%cols)*bw,100+(i//cols)*bh,bw-7,bh-6,lambda q=q:send(q))
            else:
                if tab=='Symbolic':
                    lines=['Witnessed symbolic visits (recent 150; not physical motion)']
                    if data: lines.extend('P%s W%s | %s -> %s'%r for r in data['symbolic'])
                else: lines=log
                # Wrap long recipes instead of silently clipping their expressions.
                lines=[piece for line in lines for piece in (textwrap.wrap(line,width=max(20,(W-24)//8),replace_whitespace=False,drop_whitespace=False) or [''])]
                limit=max(1,(bottom-140)//18); end=max(0,len(lines)-min(scroll,len(lines))); start=max(0,end-limit)
                screen.set_clip(pg.Rect(4,90,W-8,max(0,bottom-90)))
                for i,line in enumerate(lines[start:end]): text(line,8,118+i*18,'green' if line.startswith('Genesis >') else 'white')
                screen.set_clip(None)
                button('Up',W-112,92,48,23,lambda:scrollby(8)); button('Down',W-60,92,52,23,lambda:scrollby(-8))
                if tab=='Terminal':
                    pg.draw.rect(screen,colors['panel'],(5,bottom-30,W-115,27)); text('Genesis > '+command[-max(10,(W-200)//8):]+('|' if focus else ''),10,bottom-26,'green')
                    button('Enter',W-106,bottom-30,50,27,lambda:send(command.strip()) if command.strip() else None)
                    button('Focus',W-53,bottom-30,48,27,lambda:activate())
            # Bottom controls always visible.
            labels=[('Run/Pause',lambda:worker.submit('toggle')),('Step',lambda:worker.submit('step')),('Save',lambda:worker.submit('save')),('Verify',lambda:worker.submit('verify')),('Save+Exit',stop)]
            bw=(W-12)//len(labels)
            for i,(name,act) in enumerate(labels): button(name,6+i*bw,H-35,bw-4,30,act)
            if closing:
                pg.draw.rect(screen,colors['panel'],(10,H//2-35,W-20,70),border_radius=7); text('Closing safely: finishing current wave, saving, verifying.',20,H//2-18,'green',font)
            pg.display.flip(); clock.tick(30); frame+=1
    except KeyboardInterrupt:
        stop(); print('Finishing current wave and verifying before exit. Do not interrupt again.')
    finally:
        worker.close()
        while worker.is_alive():
            worker.join(timeout=.2); drain()
        pg.quit(); lock.close()
        print(state)
        if closed is False: print('\n'.join(log[-12:]))
    return


if __name__ == "__main__":
    main()
