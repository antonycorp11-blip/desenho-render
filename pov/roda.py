# servidor + navegador: python3 roda.py pagina.html "m=q&t=1" [saida.mp4]
import sys,subprocess,os,threading,shutil,tempfile,time
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from urllib.parse import unquote
A=os.path.dirname(os.path.abspath(__file__)); pg,q=sys.argv[1:3]; sai=sys.argv[3] if len(sys.argv)>3 else None; os.makedirs(A+"/prova",exist_ok=True); ok=[1]; n=[0]; t0=time.time()
ff=sai and subprocess.Popen(["ffmpeg","-loglevel","error","-y","-f","image2pipe","-framerate","24","-c:v","mjpeg","-i","-","-c:v","libx264","-preset","veryfast","-crf",os.environ.get("CRF","17"),"-pix_fmt","yuv420p",sai],stdin=subprocess.PIPE)
class Q(BaseHTTPRequestHandler):
    protocol_version="HTTP/1.1"
    def log_message(s,*a): pass
    def r(s,b=b"ok",t="text/plain"):
        s.send_response(200 if b is not None else 404); b=b or b""; s.send_header("Content-Type",t); s.send_header("Content-Length",str(len(b))); s.end_headers(); s.wfile.write(b)
    def do_GET(s):
        f=os.path.join(A,unquote(s.path.split("?")[0]).lstrip("/")); e=f.rsplit(".",1)[-1]
        s.r(open(f,"rb").read() if os.path.isfile(f) else None,{"html":"text/html; charset=utf-8","js":"text/javascript; charset=utf-8","json":"application/json"}.get(e,"application/octet-stream"))
    def do_POST(s):
        b=s.rfile.read(int(s.headers.get("Content-Length") or 0))
        if s.path.startswith("/p/"): open(A+"/prova/"+s.path[3:]+".jpg","wb").write(b); n[0]+=1
        elif s.path.startswith("/png/"): open(A+"/pag/"+s.path[5:]+".png","wb").write(b); n[0]+=1
        elif s.path.startswith("/json/"): open(A+"/"+s.path[6:]+".json","wb").write(b); n[0]+=1
        elif s.path=="/v": ff.stdin.write(b); n[0]+=1
        elif s.path=="/diz": print(b.decode()[:1500],flush=True)
        elif s.path=="/erro": print("ERRO",b.decode()[:1500],flush=True); ok[0]=0
        s.r()
        if s.path=="/fim": threading.Thread(target=S.shutdown).start()
CH="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" if sys.platform=="darwin" else "google-chrome"
S=ThreadingHTTPServer(("127.0.0.1",0),Q); d=tempfile.mkdtemp()
gl=os.environ["GL"].split() if os.environ.get("GL") else ["--use-angle=swiftshader","--enable-unsafe-swiftshader"] if os.environ.get("CPU") else ["--use-angle=metal","--enable-gpu"]
p=subprocess.Popen([CH,"--headless=new","--use-gl=angle",*gl,"--enable-webgl","--ignore-gpu-blocklist","--no-first-run","--no-sandbox" if sys.platform!="darwin" else "--no-default-browser-check","--mute-audio","--user-data-dir="+d,f"http://127.0.0.1:{S.server_port}/{pg}?{q}"],stderr=subprocess.DEVNULL,stdout=subprocess.DEVNULL)
lim=threading.Timer(float(os.environ.get("LIM","240")),lambda:(print("tempo esgotado"),ok.__setitem__(0,0),S.shutdown())); lim.start()
S.serve_forever(); lim.cancel()
if ff: ff.stdin.close(); ff.wait()
p.terminate(); p.wait(); shutil.rmtree(d,ignore_errors=True); print("pronto" if ok[0] else "com erros",n[0],"quadros",round(time.time()-t0,1),"s"); sys.exit(0 if ok[0] else 1)
