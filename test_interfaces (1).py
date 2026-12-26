"""Fresh standalone CLI and real localhost HTTP smoke test. No API."""
import json, os, pathlib, re, shutil, subprocess, sys, tempfile, time, urllib.request, socket
import EIE43_Recall_Core as c

def main():
    here=pathlib.Path(__file__).resolve().parent; env=dict(os.environ); env.pop('OPENAI_API_KEY',None)
    with tempfile.TemporaryDirectory() as d:
        root=pathlib.Path(d); engine=root/'EIE43_Recall_Core.py'; shutil.copy2(here/engine.name,engine)
        p=subprocess.run([sys.executable,'-u',str(engine)],input='/game start\n/compose build human T16 X:$ M:$\n>> run 1\n>> recall inspect T16\n>> recall status\n>> debug verify\nexit\n',text=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,cwd=d,env=env,timeout=30)
        assert p.returncode==0 and '(True,' in p.stdout and 'EIE Genesis CORE v0.43.0' in p.stdout and 'Startup/runtime error' not in p.stdout
        assert (root/c.ARCHIVE).exists(); print('STANDALONE CLI PASS',p.stdout.splitlines()[-4:],flush=True)
        viewer=root/'EIE43_Game43_view.py'; shutil.copy2(here/viewer.name,viewer)
        with socket.socket() as sk: sk.bind(('127.0.0.1',0)); port=sk.getsockname()[1]
        url='http://127.0.0.1:'+str(port); proc=subprocess.Popen([sys.executable,'-u',str(viewer),'--port',str(port),'--archive',str(root/'browser.journal')],stdout=subprocess.PIPE,stderr=subprocess.STDOUT,env=env,cwd=d,text=True)
        try:
            for _ in range(100):
                try:
                    with urllib.request.urlopen(url,timeout=2) as response: page=response.read().decode()
                    break
                except OSError: time.sleep(.05)
            else: raise AssertionError('viewer did not start')
            assert 'recallStatus' in page and 'composeStatus' in page and 'RESEARCH 43' in page
            token=re.search(r'[a-f0-9]{48}',page).group(0)
            def act(a):
                req=urllib.request.Request(url+'/action',data=json.dumps(a).encode(),headers={'Content-Type':'application/json','X-Game-Token':token,'Origin':url}); return json.load(urllib.request.urlopen(req,timeout=15))
            act({'action':'start'}); s=act({'action':'research37','command':'compose build human T16 X:$ M:$'}); assert s['research37']['composition']['jobs']==1
            act({'action':'research37','command':'recall use human T16'}); act({'action':'wave'})
            for _ in range(100):
                s=act({'action':'status'})
                if not s.get('job'): break
                time.sleep(.05)
            assert s['wave']==1 and not s.get('blocked') and s['research37']['recall']['requests']>=1
            for kind in ('research','adventure','conversation','technical','companion'):
                r=act({'action':'report','kind':kind,'wave':None,'offset':0,'save':True}); assert r.get('text'); print('REPORT',kind,'PASS',flush=True)
                if kind=='research': assert 'RESEARCH43 REFERENCE RECALL' in r['text']
            print('HTTP VIEWER PASS wave',s['wave'],'proofs',s['proofs'],'composition',s['research37']['composition']['jobs'],flush=True)
        finally:
            proc.terminate(); proc.communicate(timeout=10)
if __name__=='__main__': main()
