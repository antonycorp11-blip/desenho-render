# trilha, ambiente e efeitos do filme em primeira pessoa -> mix.wav (rodar em canal_sobrevivencia)
import json,re,wave; import numpy as np
src=open("mega/som.py").read(); SR=32000; L=json.load(open("pov/linha.json")); FIM=L[-1]["ate"]; N=int((FIM+.2)*SR); K={x["k"]:x for x in L}; R=np.random.default_rng(11)
PL=json.load(open("pov/planos.json")); P={(p["k"],p["i"]):p for p in PL}
i0=src.index("TB=8192"); i1=src.index("TR=[("); i2=src.index("PAD=(1,"); i3=src.index("def at(k"); 
TR=[("a1","escuro"),("a3","tensao"),("a4","nada"),("a5","escuro"),("a6","misterio"),("b1","calor"),("b3","escuro"),("b4","misterio"),("b6","escuro"),("c1","misterio"),("c4","tensao"),("c5","nada"),("c6","tensao"),("c7","misterio"),("c9","tensao"),("c10","misterio"),("c13","escuro"),("d1","misterio"),("d3","calor"),("d4","misterio"),("d6","escuro"),("d7","misterio"),("d9","escuro"),("e1","nada"),("e2","tensao"),("e4","nada"),("e5","escuro"),("e7","misterio"),("e9","nada"),("e10","triste"),("f1","misterio"),("f2","triste"),("f4","nada"),("f5","escuro"),("f6","misterio"),("f7","triste"),("g1","esperanca"),("g5","nada"),("g6","esperanca"),("g9","nada"),("g11","triste"),("g12","nada"),("g13","calor"),("h1","misterio"),("h2","esperanca"),("h4","nada"),("h5","triste"),("h8","nada"),("h11","triunfo"),("i1","calor"),("i3","nada"),("i4","misterio"),("i5","escuro"),("i8","tensao"),("i9","nada"),("i10","acao"),("i11","nada"),("i13","escuro"),("i14","triste")]
exec(src[i0:i1]+"\nTR="+repr(TR)+"\n"+src[i2:i3])
def passo(p=0): n=int(.22*SR); return osc((70+60*np.exp(-np.arange(n)/(.012*SR))).astype(np.float32),n)*dec(n,.035)*.7+rui(n,300,2600)*dec(n,.022)*(.5+.2*p)
def assobio(ns,lon=0):
    o=np.zeros(int(2.7*SR),np.float32); t=0
    for m,d in ns:
        n=int(d*SR); x=np.arange(n)/SR; f=M(m)*(1+.010*np.sin(2*np.pi*5.6*x)*np.minimum(1,x*4))*(1-.05*np.exp(-x/.03)); y=(osc(f.astype(np.float32),n,(1,.06))+rui(n,1500,4200)*.05)*env(n,.04,.09); i=int(t*SR); o[i:i+n]+=y; t+=d*1.02
    if lon:
        q=np.zeros(len(o)+int(1.2*SR),np.float32)
        for k,(a,v) in enumerate(((0,.55),(.13,.4),(.29,.3),(.47,.2),(.71,.13),(.98,.08))): j=int(a*SR); q[j:j+len(o)]+=o*v
        return q
    return o
def papel(d=.5): n=int(d*SR); t=np.arange(n)/SR; return rui(n,1800,8000)*(.4+.6*np.abs(np.sin(t*31)))*np.sin(np.pi*np.arange(n)/n)*.6
def plim(m=84): n=int(.7*SR); return (osc(M(m),n,(1,0,.3))+osc(M(m+7),n)*.4)*dec(n,.16)*env(n,.003,.1)
TEMA=[(81,.42),(86,.36),(84,.36),(79,.95)]
def grilo(d): n=int(d*SR); t=np.arange(n)/SR; o=np.zeros(n,np.float32); o+=osc(4300,n)*np.maximum(0,np.sin(2*np.pi*21*t))*(np.sin(2*np.pi*1.05*t)>.35); return o*env(n,.5,.6)*.10
def fogo(d):
    n=int(d*SR); o=rui(n,70,420)*.35*env(n,.3,.4)
    for _ in range(int(d*7)): i=int(R.random()*(n-900)); o[i:i+800]+=rui(800,1200,7000)*dec(800,.004)*R.uniform(.2,1.1)
    return o
def chuva(d): n=int(d*SR); return (rui(n,900,8500)*.7+rui(n,200,900)*.35)*env(n,.5,.6)
def lampada(): n=int(.75*SR); t=np.arange(n)/SR; g=((t%.11)<.05)|(t>.5); return (osc(120,n,(1,.8,.6,.5,.4,.3))*.5+rui(n,2500,9000)*.25)*g*np.exp(-t/.35)*env(n,.004,.1)
def radio(d): n=int(d*SR); t=np.arange(n)/SR; return (rui(n,700,5200)*.7+osc((900+500*np.sin(t*7+np.sin(t*3)*3)).astype(np.float32),n)*.18)*(.5+.5*np.sin(t*23)**2)*env(n,.03,.15)
def apito(d=1.5): n=int(d*SR); t=np.arange(n)/SR; return np.tanh(osc((2300+260*np.minimum(1,t*2)).astype(np.float32),n,(1,.4,.3))*2)*env(n,.03,.5)*.5
def fone(): n=int(1.0*SR); return osc(425,n)*env(n,.02,.02)
def dia(d):
    n=int(d*SR); o=rui(n,250,1200)*.05*env(n,.5,.5)
    for _ in range(int(d*1.3)):
        a=R.random()*max(.1,d-.6)
        for q in range(R.integers(2,5)):
            m=int(.09*SR); i=int((a+q*.13)*SR)
            if i+m<n: f=(R.uniform(3000,4300)+900*np.sin(np.linspace(0,np.pi,m))).astype(np.float32); o[i:i+m]+=osc(f,m)*env(m,.015,.04)*.10
    return o
cut=lambda k,i:P[(k,i)]["a"]
# ambiente contínuo por lugar
amb=[]; 
for p in PL:
    t="chuva" if p["chuva"] else {"padaria":"fogo","caderno":"fogo","rua":"noite" if p["modo"] in("noite","praca") else "dia","placa":"noite" if p["modo"]=="noite" else "dia","cida":"dia","cozinha":"dia","escola":"dia"}.get(p["l"],"sala")
    if amb and amb[-1][0]==t: amb[-1][2]=p["b"]
    else: amb.append([t,p["a"],p["b"]])
for t,a,b in amb:
    d=b-a+.5; 
    if t=="fogo": poe(fx,a-.2,fogo(d),.045)
    if t=="chuva": poe(fx,a-.2,chuva(d),.032); poe(fx,a-.2,fogo(d),.03)
    if t=="noite": poe(fx,a-.2,vento(d),.018); poe(fx,a-.2,grilo(d),.10)
    if t=="dia": poe(fx,a-.2,dia(d),.30)
    if t=="sala": poe(fx,a-.2,rui(int(d*SR),60,240)*env(int(d*SR),.3,.3),.010)
for p in PL:
    if p["anda"]:
        for j,q in enumerate(np.arange(.12,p["b"]-p["a"],1/p["anda"]/1)): poe(fx,p["a"]+q,passo(j%2),.13,(-.15,.15)[j%2])
    if p["pis"] is not None: poe(fx,p["a"]+p["pis"]*(p["b"]-p["a"]),lampada(),.20); poe(fx,p["a"]+p["pis"]*(p["b"]-p["a"]),impacto(),.13)
    if p["l"]=="caderno" and p["esc"]: poe(fx,p["a"]+.1,risca(p["b"]-p["a"]-.15),.030)
    if p["escolha"]:
        d=min(3.6,(p["b"]-p["a"])*.92); a=p["b"]-d; poe(fx,a,plim(79),.09)
        for q in np.arange(.4,d*.55,.4): poe(fx,a+q,tique(),.13)
        poe(fx,a+d*.55,plim(86),.10)
    if p["obj"]: poe(fx,p["a"]+.3,papel(.35),.06)
def F(k,f,y,v,pan=0): x=K[k]; poe(fx,x["ini"]+f*(x["fim"]-x["ini"]),y,v,pan)
F("a1",.62,impacto(),.34); F("a1",.60,toc(),.4); F("a4",0,coracao(),.35); F("a5",.62,impacto(),.18); poe(fx,K["a6"]["fim"]-1.4,impacto(),.45); poe(fx,K["a6"]["fim"]-1.4,sino(),.14)
for k in("a3","b3","c6","d10","g5"): 
    for q in np.arange(0,K[k]["ate"]-K[k]["ini"],.5): poe(fx,K[k]["ini"]+q,tique(),.09)
F("b3",.72,radio(1.6),.09,.4); F("b5",.36,toc(),.6); F("b5",.41,toc(),.6); F("b5",.46,toc(),.6); F("b6",.45,impacto(),.2); F("b7",.42,impacto(),.18); F("c4",.80,sino(),.05); 
for q in(.45,.50,.55): F("c13",q,toc(),.75,.2)
F("d4",.35,toc(),.35); F("e2",.52,impacto(),.34); F("e2",.55,coracao(),.5); F("e2",.75,coracao(),.45); F("e5",.1,impacto(),.30); F("e10",.02,impacto(),.22); F("f5",.8,impacto(),.18); F("g2",.80,apito(),.10); F("g12",.65,clique(),.4); F("g13",0,sino(),.05)
for q in(.18,.45,.76): F("h2",q,plim(81+int(q*8)),.10)
for q in(.60,.74,.84): F("h3",q,toc(),.35)
F("h7",.9,papel(.5),.08)
poe(fx,K["h9"]["ini"]-min(2.4,max(.2,K["h8"]["ate"]-K["h8"]["fim"]-.1)),assobio(TEMA),.17); poe(fx,K["h10"]["fim"]+.10,assobio(TEMA,1),.15,.1); poe(mus,K["h10"]["fim"]+.1,nota("pad",57,4),.03)
F("i5",.3,impacto(),.20)
for q in np.arange(0,K["i9"]["ate"]-K["i9"]["ini"],.5): poe(fx,K["i9"]["ini"]+q,tique(),.10)
d=K["i10"]["ate"]-K["i10"]["ini"]
for q in(.42,.62,.80): poe(fx,K["i10"]["ini"]+q*d,fone(),.055)
for q in np.arange(.0,d,.72): poe(fx,K["i10"]["ini"]+q,coracao(),.32)
F("i12",.05,sino(),.05); F("i13",.35,papel(.6),.05); poe(fx,K["i14"]["fim"]+.4,assobio(TEMA,1),.075)
# ---------- mistura: música abaixa com a voz
w=wave.open("pov/voz.wav"); sr=w.getframerate(); v=np.frombuffer(w.readframes(9**9),"<i2").astype(np.float32)/32768; x=np.arange(N)/SR; v=np.interp(x,np.arange(len(v))/sr,v).astype(np.float32); m=mus[:N]; f=fx[:N]
h=SR//50; e=np.array([np.abs(v[i:i+h]).max() for i in range(0,N,h)]); e=(e>.02).astype(float); e=np.convolve(np.pad(e,12,mode="edge"),np.ones(25)/25,"same")[12:-12]; g=1-.60*np.interp(x,np.arange(len(e))*h/SR,np.clip(e*1.6,0,1)); fim=np.clip((FIM-x)/1.0,0,1)
Y=np.stack([v*1.0+(m[:,c]*.58*g+f[:,c]*1.25*(.45+.55*g))*fim for c in(0,1)],1); pk=np.abs(Y).max(); Y=np.tanh(Y*1.15)/1.15; Y*=min(1,.93/np.abs(Y).max())
o=wave.open("pov/mix.wav","wb"); o.setnchannels(2); o.setsampwidth(2); o.setframerate(SR); o.writeframes((Y*32767).astype("<i2").tobytes()); o.close(); fal=np.interp(x,np.arange(len(e))*h/SR,e)>.9; fu=(m*.58*g[:,None]+f*1.25*(.45+.55*g[:,None])).mean(1); db=lambda z:round(20*np.log10(np.sqrt((z**2).mean())+1e-9),1); B=[(round(i/SR/60,1),db(v[i:i+15*SR]),db(m[i:i+15*SR]),db(f[i:i+15*SR])) for i in range(0,N-SR,15*SR)]; print("pico",round(float(pk),2),"voz/fundo dB",round(20*np.log10(np.sqrt((v[fal]**2).mean())/np.sqrt((fu[fal]**2).mean())),1),"min",round(FIM/60,2))
