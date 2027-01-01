# acha o tempo de cada fala e mede palavra e tom:  python3 alvorada/ouve.py n1 ...
import sys,os,json,re,wave,difflib,unicodedata; import numpy as np; os.environ.setdefault("HF_HUB_OFFLINE","1"); sys.path[:0]=["alvorada"]; from roteiro import *
from faster_whisper import WhisperModel; m=WhisperModel("small",device="cpu",compute_type="int8",cpu_threads=4)
src=open("../personagem_teste/ep3d/v2tom.py").read(); ns={"np":np}; exec(src[src.index("def tom"):src.index("def timbre")],ns)
nm=lambda s:re.sub(r"[^a-z0-9]","",unicodedata.normalize("NFD",s.lower()).encode("ascii","ignore").decode())
for g in sys.argv[1:]:
    a=f"alvorada/voz/{g}.wav"; L=TUDO[g][1]; w=wave.open(a); sr=w.getframerate(); y=np.frombuffer(w.readframes(9**9),"<i2").astype(float)
    W=[(nm(x.word),x.start,x.end) for s in m.transcribe(a,language="pt",word_timestamps=True,beam_size=2)[0] for x in s.words if nm(x.word)]; P=[(nm(p),i) for i,(_,_,x) in enumerate(L) for p in x.split() if nm(p)]
    M={}; [M.update({k:min(a1-1,a0+(k-b0)*(a1-a0)//(b1-b0)) if k<b1-1 else a1-1 for k in range(b0,b1)}) for op,a0,a1,b0,b1 in difflib.SequenceMatcher(None,[x[0] for x in W],[x[0] for x in P],False).get_opcodes() if op in('equal','replace')]; o=[]; h=sr//100; e=np.array([np.sqrt((y[i:i+h]**2).mean()) for i in range(0,len(y)-h,h)]); lim=.06*np.percentile(e,95)
    for i,(k,_,x) in enumerate(L):
        J=[j for j,p in enumerate(P) if p[1]==i]; T=[M[j] for j in J if j in M]; ok=len(T)/len(J); a0=W[T[0]][1] if T else None; b0=W[T[-1]][2] if T else None; o.append(dict(k=k,t=x,a=a0,b=b0,ok=round(ok,2),p0=J[0] in M,p1=J[-1] in M))
    # corta no silêncio mais fundo entre uma fala e a outra
    for i in range(len(o)-1):
        p,q=o[i],o[i+1]
        if p["b"] is None or q["a"] is None: continue
        u,v=int(max(p["b"]-.35,p["a"]+.1)*100),int((q["a"]+.35)*100); z=e[u:v]; c=u+int(np.argmin(np.convolve(z,np.ones(7)/7,"same"))) if len(z)>8 else (u+v)//2
        r=c
        while r>u and e[r]<lim: r-=1
        p["b"]=(r+3)/100; r=c
        while r<v and e[r]<lim: r+=1
        q["a"]=max(0,(r-4)/100)
    for x in o:
        t,n=ns["tom"](y[int((x["a"] or 0)*sr):int((x["b"] or 1)*sr)],sr); x["hz"]=round(t) if t else 0; x["pps"]=round(len(x["t"].split())/max(.1,(x["b"] or 1)-(x["a"] or 0)),2)
    json.dump(o,open(f"alvorada/voz/{g}.json","w"),ensure_ascii=False); md=np.median([x["hz"] for x in o if x["hz"]]); print(g,"tom",md,"duração",round(len(y)/sr,1),"ruído",round(np.percentile(e,5)/np.percentile(e,95),4))
    for x in o: print(" ",x["k"],x["a"],x["b"],x["hz"],x["pps"],"" if x["ok"]>.84 and x["p0"] and x["p1"] and x["hz"] and abs(12*np.log2(x["hz"]/md))<4 else "<<< ver %s"%x["ok"])
    print("   ouvido:"," ".join(x[0] for x in W)[:3000] if any(x["ok"]<=.84 for x in o) else "ok")
