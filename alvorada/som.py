# trilha, ambiente e efeitos do filme em primeira pessoa -> mix.wav (rodar em canal_sobrevivencia)
import json,re,wave; import numpy as np
src=open("mega/som.py").read(); SR=32000; L=json.load(open("alvorada/linha.json")); FIM=L[-1]["ate"]; N=int((FIM+.2)*SR); K={x["k"]:x for x in L}; R=np.random.default_rng(11)
PL=json.load(open("alvorada/planos.json")); P={(p["k"],p["i"]):p for p in PL}
i0=src.index("TB=8192"); i1=src.index("TR=[("); i2=src.index("PAD=(1,"); i3=src.index("def at(k"); 
TR=[('a1', 'misterio'), ('a3', 'tensao'), ('a4', 'calor'), ('a7', 'escuro'), ('a8', 'misterio'), ('a10', 'calor'), ('a12', 'nada'), ('a13', 'tensao'), ('a14', 'nada'), ('b1', 'triste'), ('b3', 'misterio'), ('b5', 'escuro'), ('b6', 'tensao'), ('b8', 'escuro'), ('b9', 'misterio'), ('b10', 'nada'), ('b12', 'tensao'), ('b14', 'nada'), ('b16', 'acao'), ('b17', 'nada'), ('c1', 'misterio'), ('c2', 'triste'), ('c4', 'escuro'), ('c5', 'misterio'), ('c6', 'tensao'), ('c7', 'triste'), ('c9', 'misterio'), ('c11', 'tensao'), ('c12', 'esperanca'), ('c13', 'nada'), ('c14', 'esperanca'), ('c15', 'triste'), ('d1', 'misterio'), ('d3', 'tensao'), ('d4', 'misterio'), ('d5', 'nada'), ('d6', 'esperanca'), ('d7', 'triste'), ('d8', 'tensao'), ('d9', 'escuro'), ('d10', 'misterio'), ('d12', 'acao'), ('d14', 'esperanca'), ('d15', 'nada'), ('d16', 'triste'), ('e1', 'acao'), ('e2', 'esperanca'), ('e3', 'calor'), ('e4', 'triste'), ('e5', 'calor'), ('e6', 'nada'), ('e7', 'escuro')]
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

def sinao(ab=0,d=5.0):
    n=int(d*SR); o=np.zeros(n,np.float32)
    for r,a,t in((.5,.7,2.6),(1,1,2.0),(1.19,.5,1.3),(1.5,.35,1.0),(2.0,.5,.9),(2.74,.25,.45),(3.7,.16,.25)): o+=osc(131*r,n)*dec(n,t)*a*(1 if not ab else (1 if r<1.3 else .18))
    if not ab: o+=rui(n,700,3500)*dec(n,.012)*.35
    return o*env(n,.004 if not ab else .03,.6)
def trinca(v=1):
    n=int(1.3*SR); o=np.zeros(n,np.float32)
    for i in range(14): a=int(R.random()**1.6*.7*SR); m=n-a; o[a:]+=rui(m,900,7000)*dec(m,.006+.01*R.random())*R.uniform(.3,1)
    x=np.arange(n)/SR; return o+osc((160+900*np.exp(-x/.07)).astype(np.float32),n)*dec(n,.16)*.6
def agua(d,f=1): n=int(d*SR); t=np.arange(n)/SR; return (rui(n,120,700)*.8+rui(n,900,4200)*.35*(.6+.4*np.sin(t*2.3)))*env(n,.25,.5)*f
def gota(): n=int(.28*SR); x=np.arange(n)/SR; return osc((900+900*np.minimum(1,x/.05)).astype(np.float32),n)*dec(n,.045)*env(n,.002,.05)
def neve(p=0): n=int(.24*SR); return (rui(n,700,4200)*(.5+.5*np.abs(np.sin(np.arange(n)/SR*90)))*np.sin(np.pi*np.arange(n)/n)**1.5*.6+osc(68,n)*dec(n,.04)*.5)
def gelo_toc(): n=int(.5*SR); return osc((120+90*np.exp(-np.arange(n)/(.015*SR))).astype(np.float32),n,(1,.4,.2))*dec(n,.10)+rui(n,300,1400)*dec(n,.02)*.4
def ferro(d=1.2): n=int(d*SR); t=np.arange(n)/SR; return (osc((310+60*np.sin(t*9)).astype(np.float32),n,(1,.5,.7,.3))*.35+rui(n,600,3000)*.25)*(.4+.6*np.abs(np.sin(t*11)))*env(n,.08,.3)
def suspiro(d=3.4): n=int(d*SR); return rui(n,220,1500)*np.sin(np.pi*(np.arange(n)/n)**.6)**2
def van_m(d): n=int(d*SR); t=np.arange(n)/SR; return (osc(47,n,(1,.6,.4,.2))*(1+.25*np.sin(2*np.pi*9*t))*.6+rui(n,80,420)*.4)*env(n,.3,.4)
def gente_r(d):
    n=int(d*SR); t=np.arange(n)/SR; o=np.zeros(n,np.float32)
    for i in range(5): o+=rui(n,240+i*90,760+i*160)*np.maximum(0,np.sin(t*(3+i*.7)+i*1.7))**2
    return o*env(n,.5,.6)*.3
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

FT=lambda k,p:K[k]["ini"]+(K[k]["fim"]-K[k]["ini"])*(K[k]["t"].index(p)+1)/len(K[k]["t"])
amb=[]
for p in PL:
    t={"lago":"cinza" if p["modo"]=="cinza" else "alva" if p["modo"]=="alva" else "dia" if p["modo"]=="dia" else "noite","van":"van","sala":"sala","mesa":"sala","galpao":"galpao","represa":"tunel","igreja":"agua","torre":"agua"}[p["l"]]
    if amb and amb[-1][0]==t: amb[-1][2]=p["b"]
    else: amb.append([t,p["a"],p["b"]])
for t,a,b in amb:
    d=b-a+.5; a-=.2
    if t in("cinza","noite","dia","alva","galpao"): poe(fx,a,vento(d),{"cinza":.040,"noite":.026,"dia":.018,"alva":.015,"galpao":.012}[t])
    if t=="sala": poe(fx,a,fogo(d),.040); poe(fx,a,vento(d),.008)
    if t=="van": poe(fx,a,van_m(d),.050)
    if t in("tunel","agua"):
        poe(fx,a,agua(d),.030 if t=="agua" else .012); poe(fx,a,rui(int(d*SR),40,120)*env(int(d*SR),.4,.4),.020)
        for _ in range(int(d*1.3)): poe(fx,a+R.random()*d,gota(),R.uniform(.02,.07),R.uniform(-.6,.6))
for k in("a11","L2"): poe(fx,K[k]["ini"],fogo(K[k]["ate"]-K[k]["ini"]),.040); poe(fx,K[k]["ini"],gente_r(K[k]["ate"]-K[k]["ini"]),.030)
for p in PL:
    if p["anda"]:
        f=neve if p["l"]=="lago" else passo
        for j,q in enumerate(np.arange(.12,p["b"]-p["a"],1/p["anda"])): poe(fx,p["a"]+q,f(j%2),.16 if f is neve else .13,(-.15,.15)[j%2])
    if p["escolha"]:
        d=min(3.6,(p["b"]-p["a"])*.92); a=p["b"]-d; poe(fx,a,plim(79),.09)
        for q in np.arange(.4,d*.55,.4): poe(fx,a+q,tique(),.13)
        poe(fx,a+d*.55,plim(86),.10)
def F(k,f,y,v,pan=0): x=K[k]; poe(fx,x["ini"]+f*(x["fim"]-x["ini"]),y,v,pan)
def T4(t,y,v,pan=0):
    for q in(0,.24,.48,1.15): poe(fx,t+q,y(),v,pan)
# abertura: batidas por baixo do gelo
poe(fx,K["a1"]["ini"],impacto(),.22); T4(K["a3"]["fim"]+.05,gelo_toc,.95); F("a4",0,impacto(),.20); F("a9",.55,sinao(1),.05); F("a10",.35,clique(),.3)
# sino da meia-noite
poe(fx,K["a12"]["ini"],sinao(1),.17); poe(fx,FT("a12","o som"),sinao(1),.30); poe(fx,K["a13"]["ini"]-.2,sinao(1),.32); poe(fx,K["a13"]["ini"],trinca(),.22); poe(fx,K["a13"]["ini"]+2.6,sinao(1),.28); poe(fx,K["a13"]["ini"]+5.2,sinao(1),.24)
F("a14",.30,agua(.9),.10); F("a14",.38,impacto(),.36)
F("b2",.02,radio(1.6),.08,.3); F("b4",.75,neve(),.2); F("b5",.12,ferro(.8),.06,.3); F("b6",.70,impacto(),.34); poe(fx,K["b8"]["ini"]+.2,toc(),.7); poe(fx,K["b8"]["ini"]+.55,clique(),.6); poe(fx,K["b8"]["ini"]+.75,clique(),.45)
# o passo que responde por baixo
for i,w in enumerate(("anda","passo.","para, e","ele para","Um passo","passo dele")): poe(fx,FT("b10",w),neve() if i%2==0 else gelo_toc(),.26 if i%2==0 else .42)
F("b12",.05,impacto(),.60); F("b13",.45,trinca(),.10)
for k in("b12","b13","b14","b15","b15b","b15c"):
    for q in np.arange(0,K[k]["ate"]-K[k]["ini"],.92): poe(fx,K[k]["ini"]+q,coracao(),.19)
# doze badaladas, presas às palavras da contagem
X=[K["b14"]["ini"]+.05,FT("b15","Quatro"),K["b15b"]["ini"],K["b15c"]["ini"],K["b17"]["ini"]-.1]; Z=np.interp(range(1,13),(1,4,7,10,12),X); print("badaladas",[round(float(z),1) for z in Z])
for i,z in enumerate(Z): poe(fx,z,sinao(1 if i<11 else 0),.21)
F("b15",.55,clique(),.35); poe(fx,FT("b15b","O gelo"),trinca(),.35); F("b17",.75,impacto(),.26)
F("c3",.10,clique(),.45); F("c3",.14,ferro(.6),.05); F("c3",.45,papel(.5),.08); F("c5",0,papel(.4),.08)
for q in np.arange(FT("c6","Ele tocou"),K["c6"]["ate"],.42): poe(fx,q,sinao(0,2.2),.085)
F("c7",.80,sinao(1),.08); F("c8",.02,papel(.4),.08); F("c9",.05,clique(),.35); F("c9",.60,agua(1.4),.10); F("c9",.62,impacto(),.25); poe(fx,K["c11"]["ini"]+.4,sinao(1),.13); F("c12",0,papel(.4),.08)
T4(FT("c13","no chão"),toc,.55,.2); F("c14",.48,clique(),.4)
poe(fx,FT("d2","Atrás")-.3,ferro(1.6),.16); F("d2",.75,impacto(),.22); F("d3",.05,agua(3.0),.07); F("d4",.10,sinao(1),.05); T4(K["d5"]["fim"]+.15,toc,.62,.1)
F("d8",.02,ferro(.7),.07); F("d8",.10,sinao(),.22); F("d8",.60,impacto(),.36); F("d9",0,coracao(),.4); F("d11",.5,coracao(),.35); F("d10",0,papel(.4),.07)
poe(fx,FT("d12","Um.")-.05,sinao(),.36); poe(fx,K["d13"]["ini"],trinca(),.45); poe(fx,K["d13"]["ini"]+.3,agua(K["d13"]["ate"]-K["d13"]["ini"]+4),.085); poe(fx,FT("d13","Dois.")-.05,sinao(),.36); F("d14",.45,impacto(),.24); poe(fx,K["d15"]["ini"],sinao(0,6.5),.44)
F("d16",.85,neve(),.10); poe(fx,K["e1"]["ini"],agua(K["e1"]["ate"]-K["e1"]["ini"]),.12); F("e1",.70,ferro(1.4),.16); poe(fx,K["e1"]["fim"]+.05,impacto(),.60)
F("e2",.32,trinca(),.42); F("e2",.42,trinca(),.28,.4); F("e2",.50,trinca(),.20,-.4); poe(fx,FT("e2","um barulho"),suspiro(),.09); F("e2",.35,agua(6),.05); F("e4",.05,agua(5),.035); F("e5",.62,clique(),.35)
poe(fx,FT("e6","tem sete")-.05,impacto(),.55); poe(fx,K["e6"]["fim"]+.5,sinao(1),.16); poe(fx,FT("e7","e o sino"),sinao(1),.17); poe(fx,K["e7"]["fim"]+.4,sinao(1),.26)
# ---------- mistura: música abaixa com a voz
w=wave.open("alvorada/voz.wav"); sr=w.getframerate(); v=np.frombuffer(w.readframes(9**9),"<i2").astype(np.float32)/32768; x=np.arange(N)/SR; v=np.interp(x,np.arange(len(v))/sr,v).astype(np.float32); m=mus[:N]; f=fx[:N]
h=SR//50; e=np.array([np.abs(v[i:i+h]).max() for i in range(0,N,h)]); e=(e>.02).astype(float); e=np.convolve(np.pad(e,12,mode="edge"),np.ones(25)/25,"same")[12:-12]; g=1-.60*np.interp(x,np.arange(len(e))*h/SR,np.clip(e*1.6,0,1)); fim=np.clip((FIM-x)/1.0,0,1)
X=np.ones(len(e)); FU=lambda i,f:(m[i:f]*.58*g[i:f,None]+f_[i:f]*1.25*(.45+.55*g[i:f,None])).mean(1); f_=f; r=[]
for q in L:
    i,u=int(q["ini"]*SR),min(N,int(q["fim"]*SR)); dd=20*np.log10(np.sqrt((v[i:u]**2).mean())/(np.sqrt((FU(i,u)**2).mean())+1e-9)); r.append((round(float(dd),1),q["k"]))
    if dd<9: X[max(0,i//h-3):u//h+2]=np.minimum(X[max(0,i//h-3):u//h+2],10**((dd-9)/20))
X=np.convolve(np.pad(X,5,mode="edge"),np.ones(11)/11,"valid"); XX=np.interp(x,np.arange(len(e))*h/SR,X).astype(np.float32); m=m*XX[:,None]; f=f*XX[:,None]; print("antes da trava, piores:",sorted(r)[:10])
Y=np.stack([v*1.0+(m[:,c]*.58*g+f[:,c]*1.25*(.45+.55*g))*fim for c in(0,1)],1); pk=np.abs(Y).max(); Y=np.tanh(Y*1.15)/1.15; Y*=min(1,.93/np.abs(Y).max())
o=wave.open("alvorada/mix.wav","wb"); o.setnchannels(2); o.setsampwidth(2); o.setframerate(SR); o.writeframes((Y*32767).astype("<i2").tobytes()); o.close(); fal=np.interp(x,np.arange(len(e))*h/SR,e)>.9; fu=(m*.58*g[:,None]+f*1.25*(.45+.55*g[:,None])).mean(1); db=lambda z:round(20*np.log10(np.sqrt((z**2).mean())+1e-9),1); B=[(round(i/SR/60,1),db(v[i:i+15*SR]),db(m[i:i+15*SR]),db(f[i:i+15*SR])) for i in range(0,N-SR,15*SR)]; print("pico",round(float(pk),2),"voz/fundo dB",round(20*np.log10(np.sqrt((v[fal]**2).mean())/np.sqrt((fu[fal]**2).mean())),1),"min",round(FIM/60,2))

