"""Films a three.js scene page frame by frame. Run it again and again until it prints ALL DONE: finished parts are kept.
python3 film.py still <folder> <seconds> [<seconds> ...]     test pictures f_*.jpg in the folder
python3 film.py film  <folder> [budget_seconds=540]          parts of 2 s in <folder>/seg, then <folder>/v.mp4 (1080p, 24 fps, no sound)
The page needs window.ready and window.grab(t) -> JPEG data URL; <folder>/cue.json needs T (length in seconds)."""
import sys,os,json,time,base64,threading,http.server,functools,subprocess,glob
from playwright.sync_api import sync_playwright
ROOT=os.path.dirname(os.path.abspath(__file__));mode,fo=sys.argv[1],sys.argv[2].strip('/');W=int(os.environ.get('W',1280));os.chdir(ROOT)
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),Q);threading.Thread(target=srv.serve_forever,daemon=True).start()
t0=time.time()
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.environ.get('CHROME','/usr/bin/google-chrome'),args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--no-sandbox'])
    g=b.new_page(viewport=dict(width=W,height=W*9//16));g.on('pageerror',lambda e:print('PAGE ERROR',str(e)[:400],flush=True))
    g.goto(f'http://127.0.0.1:{srv.server_port}/{fo}/scene.html?w={W}');g.wait_for_function('window.ready',timeout=180000)
    G=lambda t:base64.b64decode(g.evaluate('t=>grab(t)',t).split(',')[1])
    if mode=='still':
        for t in map(float,sys.argv[3:]): a=time.time();open(f'{fo}/f_{t:06.2f}.jpg','wb').write(G(t));print(t,round(time.time()-a,1),'s',flush=True)
    else:
        bud=float(sys.argv[3]) if len(sys.argv)>3 else 540;n=int(json.load(open(f'{fo}/cue.json'))['T']*24);os.makedirs(f'{fo}/seg',exist_ok=True);parts=[(a,min(n,a+48)) for a in range(0,n,48)];last=0
        for a,z in parts:
            o=f'{fo}/seg/{a:06d}.mp4'
            if os.path.exists(o):continue
            if time.time()-t0+last*1.15>bud:break
            s=time.time();f=subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-c:v','mjpeg','-framerate','24','-i','-','-vf','scale=1920:1080:flags=lanczos,format=yuv420p','-c:v','libx264','-crf','23','-maxrate','4200k','-bufsize','8400k','-preset','medium','-g','48',o+'.tmp.mp4'],stdin=subprocess.PIPE)
            for i in range(a,z):f.stdin.write(G(i/24))
            f.stdin.close()
            if f.wait()==0:os.rename(o+'.tmp.mp4',o)
            last=time.time()-s
        have=len([1 for a,_ in parts if os.path.exists(f'{fo}/seg/{a:06d}.mp4')]);print(f'{have}/{len(parts)} parts',flush=True)
        if have==len(parts):
            open(f'{fo}/seg/l.txt','w').write(''.join(f"file '{a:06d}.mp4'\n" for a,_ in parts));subprocess.check_call(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',f'{fo}/seg/l.txt','-c','copy',f'{fo}/v.mp4']);print('ALL DONE')
