"""python3 shots.py <folder> <n per shot> [shot numbers]: prints the times of n stills per shot"""
import sys,os,http.server,threading,functools,json
from playwright.sync_api import sync_playwright
os.chdir(os.path.dirname(os.path.abspath(__file__)))
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),Q);threading.Thread(target=srv.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--no-sandbox']);g=b.new_page();g.on('pageerror',lambda e:(print('ERR',e),os._exit(3)))
    g.goto(f'http://127.0.0.1:{srv.server_port}/{sys.argv[1]}/scene.html?w=320');g.wait_for_function('window.ready',timeout=180000);c=g.evaluate('window.cuts');T=json.load(open(sys.argv[1]+'/cue.json'))['T'];json.dump(c,open(sys.argv[1]+'/cuts.json','w'))
    for i,a in enumerate(c):print(i,round(a,2),round((c+[T])[i+1]-a,2))
