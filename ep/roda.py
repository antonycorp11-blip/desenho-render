import sys,subprocess,os,threading,shutil,tempfile
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
A=os.path.dirname(os.path.abspath(__file__)); q=sys.argv[1]; sai=sys.argv[2] if len(sys.argv)>2 else None; os.makedirs(A+"/prova",exist_ok=True); ok=[1]
ff=sai and subprocess.Popen(["ffmpeg","-loglevel","error","-y","-f","image2pipe","-framerate","24","-c:v","mjpeg","-i","-","-c:v","libx264","-preset","veryfast","-crf","22","-pix_fmt","yuv420p","-g","48",sai],stdin=subprocess.PIPE)
class Q(BaseHTTPRequestHandler):
    protocol_version="HTTP/1.1"
    def log_message(s,*a): pass
    def r(s,b=b"ok",t="text/plain"): s.send_response(200);s.send_header("Content-Type",t);s.send_header("Content-Length",str(len(b)));s.end_headers();s.wfile.write(b)
    def do_GET(s):
        n=s.path.split("?")[0][1:]; n="pagina.html" if n=="v" else n; f=A+"/"+os.path.basename(n); s.r(open(f,"rb").read() if os.path.exists(f) else b"",{"html":"text/html; charset=utf-8","js":"text/javascript; charset=utf-8"}.get(n.split(".")[-1],"application/json"))
    def do_POST(s):
        b=s.rfile.read(int(s.headers.get("Content-Length") or 0))
        if s.path.startswith("/p/"): open(A+"/prova/"+s.path[3:]+".jpg","wb").write(b)
        elif s.path.startswith("/v/"): ff.stdin.write(b)
        elif s.path=="/planos": open(A+"/planos.json","wb").write(b)
        elif s.path=="/erro": print("ERRO",b.decode()[:400],flush=True); ok[0]=0
        s.r()
        if s.path=="/fim": threading.Thread(target=S.shutdown).start()
S=ThreadingHTTPServer(("127.0.0.1",0),Q); d=tempfile.mkdtemp()
p=subprocess.Popen(["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome","--headless=new","--disable-gpu","--no-first-run","--mute-audio","--user-data-dir="+d,f"http://127.0.0.1:{S.server_port}/v?{q}"],stderr=subprocess.DEVNULL,stdout=subprocess.DEVNULL)
S.serve_forever()
if ff: ff.stdin.close(); ff.wait()
p.terminate(); p.wait(); shutil.rmtree(d,ignore_errors=True); print("pronto" if ok[0] else "com erros"); sys.exit(0 if ok[0] else 1)
