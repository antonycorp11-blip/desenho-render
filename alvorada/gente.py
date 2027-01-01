# personagens próprios, esculpidos. python3 gente.py [nomes] -> m/<nome>.bin/json
import numpy as np,json,sys,os
from barro import Barro
A=os.path.dirname(os.path.abspath(__file__)); hx=lambda c:np.array([int(c[i:i+2],16)/255 for i in(1,3,5)],np.float32)**2.2
OSSOS=["raiz","quadril","peito","cabeca","bracoE","anteE","maoE","bracoD","anteD","maoD","coxaE","canelaE","peE","coxaD","canelaD","peD"]
PAI=[-1,0,1,2,2,4,5,2,7,8,1,10,11,1,13,14]
# tipos de tecido (desenhados no material): 0 pele 1 cabelo 2 trico 3 pano 4 listra 5 xadrez 6 couro 7 brilho
G=dict(
 # elenco original de "O sino debaixo do gelo"
 livia=dict(alt=1.66,cab=1.03,larg=.86,pele='#8a5638',cabelo='#2a1810',penteado='rabo',queixo=.86,nariz=.92,bochecha=1.08,olho=1.16,iris='#4a2c16',cima=('#1f8a86',3,'#e8dcc0'),casaco=1,baixo=('#39435a',3,'#39435a'),sapato='#6a4426',bota=1,manga=1,barriga=.92,cachecol='#e0a43a'),
 nina=dict(alt=1.60,cab=1.04,larg=.82,pele='#efc6a6',cabelo='#1b1412',penteado='chanel',gorro='#c9302a',queixo=.80,nariz=.82,bochecha=1.16,olho=1.16,iris='#2c1a10',cima=('#f0e4cc',3,'#c9302a'),casaco=1,baixo=('#4a4660',3,'#4a4660'),sapato='#7a4a2c',bota=1,manga=1,barriga=.88),
 caio=dict(alt=1.80,cab=.99,larg=1.10,pele='#a06a48',cabelo='#14100e',penteado='curto',queixo=1.16,nariz=1.08,bochecha=.95,olho=.98,iris='#3a2414',cima=('#d8622a',3,'#2a2c34'),casaco=1,baixo=('#33415c',3,'#33415c'),sapato='#3a2a20',bota=1,manga=1,barriga=.95),
 rafa=dict(alt=1.83,cab=1.0,larg=1.20,pele='#e2ad88',cabelo='#d8b266',penteado='cacho',queixo=1.08,nariz=1.05,bochecha=1.14,olho=1.04,iris='#4a7090',cima=('#3f7a4a',5,'#23382a'),baixo=('#4a5468',3,'#4a5468'),sapato='#5a3a24',bota=1,manga=1,barriga=1.22),
 bento=dict(alt=1.75,cab=1.02,larg=.96,pele='#6f4329',cabelo='#15100d',penteado='curto',queixo=1.0,nariz=1.14,bochecha=1.02,olho=1.08,iris='#2a170c',cima=('#3a5fa8',2,'#3a5fa8'),baixo=('#5a4a38',3,'#5a4a38'),sapato='#2e2a28',bota=1,manga=1,barriga=1.0,oculos='#1c1a20'),
 duda=dict(alt=1.61,cab=1.04,larg=.84,pele='#c98f68',cabelo='#7a2f1c',penteado='volume',queixo=.82,nariz=.90,bochecha=1.15,olho=1.18,iris='#4a2c16',cima=('#e2bf4a',2,'#e2bf4a'),baixo=('#6a4660',3,'#6a4660'),sapato='#4a3020',bota=1,manga=1,barriga=.9),
 anselmo=dict(alt=1.72,cab=1.0,larg=1.04,pele='#c08a68',cabelo='#b9b4aa',penteado='careca',bigode=1,velho=1,queixo=1.05,nariz=1.35,bochecha=1.0,olho=.92,iris='#5a7a90',cima=('#6a4a34',2,'#6a4a34'),baixo=('#2e2a26',3,'#2e2a26'),sapato='#1e1814',bota=1,manga=1,barriga=1.15,cachecol='#3f6a5c'),
 # o sineiro: enorme, afogado, triste. Desenho próprio
 sineiro=dict(alt=2.12,cab=.98,larg=1.34,pele='#8fa6ae',cabelo='#dfe9ec',penteado='curto',barba=1,velho=1,queixo=1.18,nariz=1.30,bochecha=.90,olho=1.02,iris='#bfe6ee',cima=('#2c3a44',6,'#2c3a44'),casaco=1,baixo=('#222b32',3,'#222b32'),sapato='#141a1e',bota=1,manga=1,barriga=1.12,chapeu='#1f282e'),
)
def rot(ax,a):
    c,s=np.cos(a),np.sin(a); return np.array({"x":[[1,0,0],[0,c,-s],[0,s,c]],"y":[[c,0,s],[0,1,0],[-s,0,c]],"z":[[c,-s,0],[s,c,0],[0,0,1]]}[ax],np.float32)
class Junta:
    def __init__(s): s.P=[];s.N=[];s.C=[];s.T=[];s.B=[];s.W=[];s.F=[];s.n=0
    def poe(s,b,cor,tipo,pesos,cor2=None,tinta=None,malha=None):
        p,n,ao,f=malha or b.malha(); c=np.tile(hx(cor),(len(p),1)); 
        if tinta is not None: c=tinta(p,c)
        c=c*(.32+.68*ao)[:,None]*np.array([1,1,1])+ (1-ao)[:,None]*c*np.array([.18,.02,0])
        I,W=pesos(p); s.P.append(p);s.N.append(n);s.C.append(np.concatenate([c,np.full((len(p),1),tipo)],1).astype(np.float32));s.B.append(I.astype(np.uint8));s.W.append(W.astype(np.float32));s.F.append(f+s.n);s.n+=len(p)
        q=np.tile(hx(cor2 or cor),(len(p),1)); s.T.append(q.astype(np.float32))
def segd(p,a,b):
    ab=b-a; t=np.clip(((p-a)@ab)/(ab@ab+1e-9),0,1); return np.linalg.norm(p-a-t[:,None]*ab,axis=1)
def faz(nome):
    g=G[nome]; H=g["alt"]; r=np.random.default_rng(abs(hash(nome))%1000 if 0 else sum(map(ord,nome))); L=g["larg"]; hc=g["cab"]*(1.0); cr=H<1.3
    cabH=.285*hc; quad=H*(.47 if not cr else .43); omb=H-cabH*(1.02)-(.045 if not cr else .03); LX=.165*L*(1 if not cr else .78); cv=g.get("curva",0)
    J=dict(raiz=[0,0,0],quadril=[0,quad,0],peito=[0,quad+(omb-quad)*.45,0],cabeca=[0,omb+.035,cv*.4])
    ang=.42; bi=g.get("bicho",0); lb=(H*.165,H*.155,H*.05) if not bi else (H*.205,H*.215,H*.075)
    for s,sx in(("E",1),("D",-1)):
        o=np.array([sx*LX*.94,omb-.060,cv*.2]); d=np.array([sx*np.sin(ang),-np.cos(ang),0.]); J["braco"+s]=o; J["ante"+s]=o+d*lb[0]; d2=np.array([sx*np.sin(ang*.75),-np.cos(ang*.75),.12]); d2/=np.linalg.norm(d2); J["mao"+s]=J["ante"+s]+d2*lb[1]; J["dedo"+s]=J["mao"+s]+d2*lb[2]*1.5
        J["coxa"+s]=np.array([sx*.075*L,quad-.02,0]); J["canela"+s]=np.array([sx*.082*L,quad*.52,.004]); J["pe"+s]=np.array([sx*.085*L,.065,-.012])
    J={k:np.array(v,np.float32) for k,v in J.items()}; ix={n:i for i,n in enumerate(OSSOS)}
    def pesos(oss,pot=5):
        fim={"quadril":J["peito"],"peito":J["cabeca"],"cabeca":J["cabeca"]+[0,cabH,0],"raiz":J["quadril"]}
        for s in"ED": fim.update({"braco"+s:J["ante"+s],"ante"+s:J["mao"+s],"mao"+s:J["dedo"+s],"coxa"+s:J["canela"+s],"canela"+s:J["pe"+s],"pe"+s:J["pe"+s]+np.array([0,-.03,.1])})
        def f(p):
            d=np.stack([segd(p,J[o],np.array(fim[o],np.float32)) for o in oss],1); w=1/(d+.012)**pot; q=min(4,len(oss)); I=np.argsort(-w,1)[:,:q]; W=np.take_along_axis(w,I,1); W/=W.sum(1,keepdims=True); id_=np.array([ix[o] for o in oss])[I]
            if q<4: id_=np.pad(id_,((0,0),(0,4-q))); W=np.pad(W,((0,0),(0,4-q)))
            return id_,W
        return f
    so=lambda o:(lambda p:(np.tile([ix[o],0,0,0],(len(p),1)),np.tile([1.,0,0,0],(len(p),1))))
    K=Junta(); c0=J["cabeca"]+np.array([0,cabH*.50,.012]); E=hc
    c=lambda x,y,z:c0+np.array([x,y,z],np.float32)*E
    qx,nz,bo,vl,oe=g["queixo"],g["nariz"],g["bochecha"],g.get("velho",0),g["olho"]; ox,oy,oz=.0435*(1+.04*(oe-1)),.004,.0735; re=.0265*oe
    # ---------- cabeça
    b=Barro(c(-.16,-.23,-.17),c(.16,.18,.19),.0038)
    b.elip(c(0,.035,-.012),np.array([.104,.112,.114])*E); b.elip(c(0,-.045,.014),np.array([.084*(.5+.5*qx),.088,.084])*E,.05); b.elip(c(0,-.108,.052),np.array([.030*qx,.022,.024])*E,.04)
    for s in(1,-1):
        b.elip(c(s*.052*qx,-.082,.012),np.array([.026,.026,.034])*E*qx,.04); b.elip(c(s*.052,-.040,.066),np.array([.030,.027,.026])*E*bo,.03)
        b.elip(c(s*ox,oy+.002,oz+.030),np.array([.031,.024,.020])*E*(.5+.5*oe),.018,"s"); b.caps(c(s*.016,.034,.099),c(s*.070,.036,.076),.010*E,.007*E,.02)
        b.elip(c(s*.108,-.004,-.012),np.array([.013,.031,.021])*E*g.get("orelha",1),.008,rot=rot("y",s*.45)); b.elip(c(s*.119,0,-.004),np.array([.008,.019,.011])*E*g.get("orelha",1),.006,"s",rot=rot("y",s*.45))
        b.elip(c(s*.0125*nz,-.034,.108),np.array([.0095,.0085,.011])*E*nz,.008); b.elip(c(s*.0075*nz,-.0415,.112),np.array([.0042,.003,.005])*E*nz,.003,"s")
        if vl:
            b.caps(c(s*.024,-.036,.110),c(s*.046,-.070,.092),.0035*E,.0025*E,.007,"s"); b.caps(c(s*.030,-.028,.094),c(s*.062,-.030,.082),.003*E,.002*E,.006,"s"); b.elip(c(s*.046,-.088,.052),np.array([.022,.018,.022])*E,.03)
    b.caps(c(0,.022,.096),c(0,-.018,.116),.0085*E,.0115*E*nz,.014); b.elip(c(0,-.029,.119+.006*(nz-1)),np.array([.0155,.0135,.0145])*E*nz,.010)
    b.elip(c(0,-.066,.089),np.array([.034,.020,.016])*E,.018); b.caps(c(0,-.045,.110),c(0,-.055,.107),.003*E,.004*E,.006,"s")
    if vl:
        for y in(.052,.066,.080): b.caps(c(-.04,y,.098-(y-.05)*.55),c(.04,y+.002,.098-(y-.05)*.55),.0026*E,k=.006,op="s")
    b.caps(c(0,-.09,-.018),c(0,-.24,-.03),.046*E*(.4+.6*L),.052*E*(.4+.6*L),.03)
    
    if g.get('crianca'): b.elip(c(0,-.050,.030),np.array([.076,.060,.064])*E,.03)
    cab=b; pele=g["pele"]
    def corar(p,k):
        q=(p-c0)/E; d=np.exp(-(((np.abs(q[:,0])-.056)/.024)**2+((q[:,1]+.040)/.020)**2))*(q[:,2]>.03); na=np.exp(-((q[:,0]/.018)**2+((q[:,1]+.03)/.016)**2))*(q[:,2]>.09); o=np.exp(-((np.abs(q[:,0])-.112)/.014)**2)*.6; m=np.clip(d*.55+na*.45+o*.4,0,.7)[:,None]*(0 if g.get('bicho') else 1)
        k=k*(1-m)+k*np.array([1.18,.62,.55])*m; fo=np.exp(-(((np.abs(q[:,0])-ox)/.030)**2+((q[:,1]-oy+.010)/.022)**2))*(q[:,2]>.04)*(.30+.25*vl); return k*(1-fo[:,None]*np.array([.35,.5,.45])*(1.75 if g.get('bicho') else 1))
    K.poe(b,pele,0,so("cabeca"),tinta=corar)
    # ---------- cabelo
    pc=g["cabelo"]; pe=g["penteado"]; h=Barro(c(-.24,-.30,-.25),c(.24,.26,.21),.0042); base=lambda e,y=.06:(h.elip(c(0,.037,-.014),np.array([.104+e,.112+e,.114+e])*E,0))
    U=lambda v:v/np.linalg.norm(v)
    def mecha(p0,d,comp,ra,g_=.5,cur=0,seg=5,ond=0,f=0,cola=0):
        P=[np.array(p0,np.float32)]; d=U(np.array(d,float)); lado=U(np.cross(d,[0,1,.01])); 
        for i in range(seg):
            q=P[-1]+d*comp/seg*E; e=(q-c(0,.030,-.014))/(np.array([.114,.122,.124])*E); m=np.linalg.norm(e)
            if m<1 or (cola and q[1]>c0[1]-.03*E): q=c(0,.030,-.014)+e/m*np.array([.114,.122,.124])*E*(1+(m-1)*(1-cola) if m>1 else 1)
            P.append(q.astype(np.float32)); d=U(d+np.array([0,-g_/seg,0])+lado*(cur/seg+ond*np.cos(i*1.7+f)))
        h.cadeia(P,[ra*E*(1-.82*(i/seg)**1.6) for i in range(seg+1)],.0035)
    def coroa(n,comp,ra,g_,frente=.55,baixo=-.02,cres=(0,.115,-.03),ond=0,var=.3,sobe=.0,cur=0,cola=0):
        for i in range(n):
            y=1-(i+.5)/n*1.35; t=i*2.39996; q=np.array([np.sqrt(max(0,1-y*y))*np.cos(t),y,np.sqrt(max(0,1-y*y))*np.sin(t)]); p=q*np.array([.108,.116,.118])+np.array([0,.035,-.014])
            if p[2]>.045+.02*0 and p[1]<.092-abs(p[0])*.35: continue
            if p[1]<baixo and p[2]>-.0: continue
            if abs(p[0])>.09 and abs(p[2]+.01)<.03 and p[1]<.035: continue
            d=(p-np.array(cres)); d=d-q*(d@q)*.92+q*(.12+sobe)+r.normal(0,.10,3); mecha(c(*p),d,comp*(1+r.uniform(-var,var)),ra*(1+r.uniform(-.2,.2)),g_,cur,ond=ond,f=r.uniform(0,6),cola=cola)
    def casca(e,ytesta=.085):
        base(e); X,Y,Z=h.pontos(); x,y,z=(X-c0[0])/E,(Y-c0[1])/E,(Z-c0[2])/E; lim=np.where(z>-.005,ytesta-np.abs(x)*.30-(.05-np.clip(z,0,.05))*1.05,-.035-np.clip(-z,0,.1)*.55); h.f=np.maximum(h.f,((lim-y)*E*.8).astype(np.float32))
    if pe=="chiquinhas":
        casca(.008,.086)
        for i in range(70):  # puxado para os lados a partir da risca no meio
            t=i/69; a=-1.5+t*3.6; 
            for sx in(1,-1): p=np.array([sx*.006,.035+.118*np.cos(a*.75-.35),-.014+.118*np.sin(-(a*.75-.35))+.0]); alvo=np.array([sx*.108,.058,-.050]); mecha(c(*p),alvo-p,.150,.0095,-.05,seg=6,cola=1)
        for sx in(1,-1):
            q0=np.array([sx*.150,.070,-.060]); h.elip(c(*q0),np.array([.044,.050,.046])*E,.004)
            for i in range(150):
                y=1-(i+.5)/150*2; t=i*2.39996; q=np.array([np.sqrt(max(0,1-y*y))*np.cos(t),y,np.sqrt(max(0,1-y*y))*np.sin(t)]); h.elip(c(*(q0+q*np.array([.050,.058,.052])*r.uniform(.92,1.1))),np.array([.0135]*3)*E*r.uniform(.8,1.25),.003)
        for i in range(9): x=-.040+.010*i; mecha(c(x,.122,.070),[x*2.2+.25,-.2,.6],.050+.012*r.random(),.0065,1.8,seg=5,ond=.12,f=i)
    if pe=="careca":
        for s in(1,-1):
            for i in range(26): t=i/25; a=1.15+t*1.85; x,z=np.sin(a)*.107*s,np.cos(a)*.114-.016; mecha(c(x,.020-.030*r.random(),z),[x*2,-.35,-.6+r.normal(0,.2)],.050,.013,.4,ond=.08,f=i)
        for i in range(5): mecha(c(-.02+.01*i,.146,.02),[.9,.2,-.5],.06,.0035,.3)
    if pe=="coque":
        casca(.009,.088); 
        for i in range(56):
            a=-2.5+5*i/55; x,z=np.sin(a)*.100,np.cos(a)*.108-.012; y=.088-abs(x)*.30 if z>0 else -.02+.03*r.random(); mecha(c(x,y,z),np.array([0,.115,-.105])-np.array([x,y,z]),.15,.0115,-.1,seg=6)
        h.elip(c(0,.128,-.108),np.array([.050,.046,.046])*E,.004)
        for i in range(20): t=i*.55; q=np.array([np.cos(t),np.sin(t),0])*.040; P=[c(0,.128,-.108)+(np.array([np.cos(t+u)*.043*np.cos(.8*i),np.sin(t+u)*.043,np.cos(t+u)*.043*np.sin(.8*i)]))*E*1.05 for u in np.linspace(0,1.7,6)]; h.cadeia([np.array(p,np.float32) for p in P],[.008*E]*6,.003)
        for s in(1,-1): mecha(c(s*.098,.03,.035),[s*.2,-1,.1],.075,.0055,.2,ond=.45)
    if pe in("longo","chanel"):
        casca(.010,.088); comp=.36 if pe=="longo" else .185; n=190
        for i in range(n):
            u=i/(n-1); a=-2.62+5.24*u; cam=i%4; e=1+.035*cam; x,z=np.sin(a),np.cos(a); 
            if z>.42 : continue
            p=np.array([x*.106,.070-.030*cam+.012*r.random(),z*.112-.014]); fr=max(0,z+.05); mecha(c(*p),[x*.55,-1,-.10+z*.20],(comp-.02*cam)*(1+r.uniform(-.10,.08)),.0150,.55,seg=9,ond=.05 if pe=="longo" else .02,f=i*.7)
        for sx in(1,-1):
            for i in range(24): t=i/23; mecha(c(sx*.004,.146-.055*t*.6,.055+.052*t-.09*(1-t)),[sx*1.0,-.18-.25*t,.10-.25*(1-t)],.165+.05*t,.0115,1.05,seg=9,cola=.85)
            for i in range(9): mecha(c(sx*(.092+.003*i),.035-.004*i,.040-.008*i),[sx*.16,-1,.10],(comp*.86)*(1+r.uniform(-.08,.08)),.0135,.35,seg=9,ond=.05,f=i)
    if pe=="rabo":
        casca(.009,.088)
        for i in range(64):
            a=-2.5+5*i/63; x,z=np.sin(a)*.100,np.cos(a)*.108-.012; y=.088-abs(x)*.30 if z>0 else -.02+.03*r.random(); mecha(c(x,y,z),np.array([0,.085,-.125])-np.array([x,y,z]),.16,.0115,-.1,seg=6,cola=.6)
        h.elip(c(0,.085,-.135),np.array([.026,.026,.022])*E,.006)
        for i in range(120): a=i*2.4; q=np.sqrt(i/120)*.030; mecha(c(np.cos(a)*q,.088+np.sin(a)*q,-.140),[np.cos(a)*.5,.25+np.sin(a)*.4,-1],.23+.05*r.random(),.0110,2.0,seg=8,ond=.20,f=i)
        for s in(1,-1): mecha(c(s*.094,.045,.050),[s*.18,-1,.14],.13,.0060,.2,ond=.4)
    if pe=="ralo":
        for i in range(60):
            a=r.uniform(.9,5.4); y=r.uniform(.0,.135); q=np.sqrt(max(.02,1-((y-.035)/.115)**2)); mecha(c(np.sin(a)*.105*q,y,np.cos(a)*.115*q-.014),[np.sin(a)*.6,-1,np.cos(a)*.5],r.uniform(.10,.24),.0042,.5,seg=6,ond=.2,f=i)
    if pe=="curto": casca(.007,.090); coroa(260,.060,.0095,.5,var=.25,sobe=.02,cola=.75)
    if pe=="cacho":
        casca(.008,.088); 
        for i in range(210):
            y=1-(i+.5)/210*1.3; t=i*2.39996; q=np.array([np.sqrt(max(0,1-y*y))*np.cos(t),y,np.sqrt(max(0,1-y*y))*np.sin(t)]); p=q*np.array([.114,.124,.126])+np.array([0,.037,-.014])
            if p[2]>.04 and p[1]<.092-abs(p[0])*.3 or p[1]<-.04 and p[2]>-.02 or abs(p[0])>.09 and abs(p[2]+.01)<.034 and p[1]<.035: continue
            h.elip(c(*p),np.array([.0165,.0165,.0165])*E*r.uniform(.8,1.2),.003)
    if pe=="volume":
        for i in range(620):
            y=1-(i+.5)/620*1.62; t=i*2.39996; q=np.array([np.sqrt(max(0,1-y*y))*np.cos(t),y,np.sqrt(max(0,1-y*y))*np.sin(t)]); e=1+.05*np.sin(i*1.7); p=q*np.array([.158,.150,.150])*e+np.array([0,.045,-.045])
            if p[2]>.030 and p[1]<.092-abs(p[0])*.25 : continue
            if p[2]>.02 and abs(p[0])<.088: continue
            h.elip(c(*p),np.array([.0205]*3)*E*r.uniform(.8,1.2),.004)
        for i in range(34): a=-1.25+2.5*i/33; h.elip(c(.098*np.sin(a),.100-.045*abs(a)**1.5+.004*np.sin(i*2.1),.045+.050*np.cos(a)),np.array([.0165]*3)*E*r.uniform(.85,1.15),.004)
        h.elip(c(0,.045,-.05),np.array([.150,.142,.135])*E,.01); X,Y,Z=h.pontos(); 
        casca2=((X-c0[0])/E/.100)**2+((Y-c0[1]+.03*E)/E/.115)**2+0*Z; h.f=np.maximum(h.f,np.where((Z-c0[2])/E>.018,((1-np.sqrt(casca2))*.08*E),-1).astype(np.float32))
    if pe=="bagunca":
        casca(.009,.080); coroa(230,.100,.0125,.7,var=.35,sobe=.20,ond=.22,cola=.35)
        for i in range(12): x=-.055+.011*i; mecha(c(x*.6-.01,.130,.060),[x*1.5+.35,.15,1],.070+.02*r.random(),.0115,1.9,seg=6,ond=.05)
    if g.get("bone") or g.get("chapeu") or g.get("gorro"): 
        X,Y,Z=h.pontos(); h.f=np.maximum(h.f,(Y-c0[1]-(.064-.12*0)*E+ (Z-c0[2])*.12).astype(np.float32)*.9)
    if g.get("barba"):
        for i in range(120):
            u,v=r.uniform(-1,1),r.random(); a=u*1.45; p=np.array([np.sin(a)*.084,-.058-.050*v+.030*abs(u)**2,np.cos(a)*.076+.022*(1-abs(u))])
            if abs(p[0])<.030 and p[1]>-.082: continue
            mecha(c(*p),[p[0]*2,-1,.35*(1-abs(u))],.045,.0095,.3,ond=.05,f=i,seg=3)
    K.poe(h,pc,1,so("cabeca"))
    if g.get("bigode") or g.get("barba"):
        h=Barro(c(-.09,-.11,.03),c(.09,0,.18),.0026); bg=g.get("bigode",.9)
        for s in(1,-1):
            for i in range(9): t=i/8; P=[c(s*(.003+.004*t),-.045-.002*t,.116-.003*t)]; e=np.array([s*(.030+.014*t),-.013-.012*(1-t)-.006*bg,-.020])*bg; P+=[c(*(np.array([s*(.003+.004*t),-.045-.002*t,.116])+e*u+np.array([0,-.006*np.sin(u*3),.010*np.sin(u*3)]))) for u in(.35,.7,1)]; h.cadeia([np.array(p,np.float32) for p in P],[.0068*E*bg,.0072*E*bg,.0055*E*bg,.0016*E],.002)
        K.poe(h,pc,1,so("cabeca"))
    # ---------- corpo (tronco e mangas numa peça só)
    (c1,t1,c1b),(c2,t2,c2b)=g["cima"],g["baixo"]; W=1 if not cr else .80; bg=g["barriga"]; mg=g["manga"]; e=W*(.45+.55*L)*(1.20 if g.get("casaco") else 1)*(.66 if bi else 1)
    lx=max(abs(J["maoE"][0])+.09,.30); b=Barro([-lx,quad-.17,-.25],[lx,omb+.11,.28],.0066)
    b.elip([0,quad+(omb-quad)*.66,cv*.1],[.150*L*W,.150*W+.02,.108*W],.03); b.elip([0,quad+(omb-quad)*.28,.012*bg],[.140*L*W*(.4+.6*bg),.150*W,.110*W*bg],.06)
    b.caps([-LX*.66,omb-.040,cv*.2],[LX*.66,omb-.040,cv*.2],.040*W,k=.05); b.caps([0,omb-.03,cv*.25],[0,omb+.030,cv*.36],.062*W,.055*W,.02)
    # barra solta da blusa
    X,Y,Z=b.pontos(); yb=quad-(.085 if t1!=3 or g.get("saia") else .035)*(1 if not cr else .9); yt=quad+(omb-quad)*.42; t=np.clip((yt-Y)/(yt-yb),0,1); a=np.arctan2(X,Z); R=((.134+.026*t)*W*(.35+.65*bg)-.034*(1-t)**2)*(1+t*(.020*np.sin(a*5+1)+.016*np.sin(a*9+2.2))); d=np.sqrt((X/(1.10*(.3+.7*L)))**2+((Z-.008)/.86)**2)-R; d=np.maximum(d*.85,(Y-yt)*.5)+(9 if bi else 0); 
    k_=.055; hh=np.clip(.5+.5*(b.f-d)/k_,0,1); b.f=(b.f+(d-b.f)*hh-k_*hh*(1-hh)).astype(np.float32)
    for s,sx in(("E",1),("D",-1)):
        a0,a1,a2=J["braco"+s],J["ante"+s],J["mao"+s]
        if bi: b.caps(a0,a1,.036,.026,.05); b.caps(a1,a2+(a2-a1)*.06,.027,.019,.02); b.elip(a1,[.029,.029,.029],.02)
        elif mg==1: fim=a1+(a2-a1)*.93; b.caps(a0,a1,.054*e,.049*e,.04); b.caps(a1,fim,.053*e,.047*e,.02); b.caps(a1+(a2-a1)*.88,fim,.049*e,.051*e,.006)
        else: fim=a0+(a1-a0)*.80; b.caps(a0,fim,.064*e,.064*e,.035)
    F_=lambda x,y,z:(np.sin(38*y+17*x+2.1*np.sin(9*x+3))*np.sin(21*z+13*x+1.2*np.sin(11*y))+.6*np.sin(71*y-23*x+1.7*np.sin(17*z)))
    X,Y,Z=b.pontos(); peso=.35+.65*np.exp(-((Y-(quad+.02))/.09)**2)+.5*np.exp(-((np.abs(X)-abs(J["anteE"][0]))/.06)**2); b.f=(b.f+.0026*W*F_(X,Y,Z)*peso).astype(np.float32)
    if g.get('casaco') and nome!='sineiro': b.f=(b.f-.012+.0075*np.abs(np.sin((Y-quad)*46+np.abs(X)*(6 if 1 else 0)))**.6*-1+.0075).astype(np.float32)
    if bi:
        for i in range(7): y=omb-.10-i*.050; b.f=(b.f-.0075*np.exp(-((Y-y-.10*np.abs(X))/.011)**2)*np.exp(-(X/.13)**2)).astype(np.float32)
    b.corta([0,-1,0],-yb)
    if not bi: b.elip([0,omb+.06,cv*.4],[.050*W*(.5+.5*L),.05,.050*W],.008,"s")
    else:
        b.caps([0,omb-.05,cv*.2],[0,omb+.10,cv*.5],.040,.036,.03); b.elip([0,quad+.02,0],[.088,.10,.066],.06)
        for sx in(1,-1): b.caps([sx*.02,omb-.045,.05],[sx*LX*.8,omb-.030,.02],.012,.014,.012)
    for s,sx in(("E",1),("D",-1)):
        a0,a1,a2=J["braco"+s],J["ante"+s],J["mao"+s]
        if bi: pass
        elif mg==1: b.caps(a1+(a2-a1)*.80,a2+(a2-a1)*.2,.037*e,.041*e,op="s",k=.004)
        else: b.caps(a0+(a1-a0)*.66,a1,.052*e,op="s",k=.004)
    K.poe(b,c1,t1,pesos(["quadril","peito","bracoE","bracoD","anteE","anteD"],6),c1b)
    # gola, botões
    q=Barro([-.13,omb-.09,-.12],[.13,omb+.07,.17],.0040); 
    for s in(1,-1): P=[np.array([s*x*W*(.6+.4*L),omb+y,cv*.36+z*W],np.float32) for x,y,z in((.006,-.012,.074),(.034,.012,.060),(.056,.026,.016),(.042,.034,-.034),(0,.036,-.054))]; q.cadeia(P,[.010,.0125,.012,.011,.011],.006); q.elip([s*.031*W,omb-.022,cv*.36+.079*W],np.array([.034,.019,.0075])*W,.008,rot=rot('z',-s*.75)@rot('x',-.25))
    if not bi and t1 in(3,4,5,6) and not g.get('cachecol'): K.poe(q,c1b if t1==4 else c1,3,so("peito"))
    B0=Barro([-.10,quad-.10,.02],[.10,omb,.25],.0036); tem=0
    corpo=b
    for i in range(5):
        y=omb-.065-i*(omb-quad)*.19; z=np.linspace(.0,.24,140); p=np.stack([np.zeros(140),np.full(140,y),z],1); d=corpo.amostra(p); k=np.where(d<0)[0]
        if len(k) and t1 not in(0,2): B0.elip([0,y,z[k[-1]]+.001],[.0085,.0085,.0045],0); tem=1
    if tem: K.poe(B0,"#efe6d2" if t1!=3 else c1b if c1b!=c1 else "#3a2c1c",7,pesos(["quadril","peito"]))
    if g.get("cachecol"):
        q=Barro([-.17,omb-.22,-.16],[.17,omb+.10,.24],.0048); r2=np.random.default_rng(5)
        for y,rr_,a in((.000,.094,0),(.030,.086,1.3)): q.cadeia([np.array([np.cos(t+a)*rr_*W*(.55+.45*L)*1.08,omb+y+.010*np.sin(t*2+a),cv*.36+.004+np.sin(t+a)*rr_*W],np.float32) for t in np.linspace(0,6.283,20)],[.024]*20,.006)
        q.cadeia([np.array([.030,omb+.005,.112*W+.012]),np.array([.044,omb-.07,.128*W+.022]),np.array([.050,omb-.17,.134*W+.022])],[.026,.027,.029],.008); K.poe(q,g["cachecol"],2,pesos(["quadril","peito"]))
    if g.get("gravata"):
        q=Barro([-.06,quad+.02,.0],[.06,omb+.02,.26],.0038); 
        def fz(y): z=np.linspace(.0,.24,140); d=corpo.amostra(np.stack([np.zeros(140),np.full(140,y),z],1)); k=np.where(d<0)[0]; return z[k[-1]] if len(k) else .10
        ys=[omb-.035,omb-.10,omb-.17,quad+.09]; 
        for y0,y1,a0,a1 in zip(ys,ys[1:],(.010,.014,.019),(.014,.019,.021)):
            for u in np.linspace(0,1,9): y=y0+(y1-y0)*u; q.elip([0,y,fz(y)+.005],[a0+(a1-a0)*u,.024,.008],.006)
        q.elip([0,omb-.028,fz(omb-.03)+.010],[.015,.013,.010],.003); K.poe(q,g["gravata"],3,pesos(["quadril","peito"]))
    if g.get("distintivo"):
        y=omb-.12; x=.075; z=np.linspace(0,.24,140); d=corpo.amostra(np.stack([np.full(140,x),np.full(140,y),z],1)); zz=z[np.where(d<0)[0][-1]]; q=Barro([x-.04,y-.04,zz-.03],[x+.04,y+.04,zz+.03],.0022)
        for i in range(5): a=i*2*np.pi/5+np.pi/2; q.caps([x,y,zz+.004],[x+.022*np.cos(a),y+.022*np.sin(a),zz+.002],.010,.003,.002)
        K.poe(q,"#d9a83a",7,so("peito"))
    # pernas ou saia
    if g.get("saia"):
        b=Barro([-.26,.10,-.25],[.26,quad+.06,.27],.0062); X,Y,Z=b.pontos(); y0=quad+.03; y1=quad*.36; t=np.clip((y0-Y)/(y0-y1),0,1); a=np.arctan2(X,Z); R=(.118+.075*t**.8)*W*(.5+.5*L)*(.7+.3*bg)*(1+.055*t*np.sin(a*11+2*t)); d=np.sqrt((X/1.12)**2+Z**2)-R; d2=np.maximum(d,np.maximum(Y-y0,y1-Y)); d3=np.maximum(d2,-(np.maximum(d+.010,-(Y-y1)*0+Y-y0+.03))); b.f=(d3*.8).astype(np.float32)
        K.poe(b,c2,t2,pesos(["quadril","coxaE","coxaD"],2),c2b)
    if not g.get("saia"):
        b=Barro([-.26,0.0,-.19],[.26,quad+.10,.21],.0066); b.elip([0,quad+.01,0],[.138*L*W*(.5+.5*bg),.090*W,.112*W*(.6+.4*bg)],.02)
        for s in"ED": q0,q1,q2=J["coxa"+s],J["canela"+s],J["pe"+s]; b.caps(q0,q1,.080*W*L,(.063 if not bi else .046)*W*L,.022); b.caps(q1,q2,(.063 if not bi else .046)*W*L,(.056 if not bi else .034)*W*L,.012)
        X,Y,Z=b.pontos(); peso=.35+.8*np.exp(-((Y-.11)/.07)**2)+.45*np.exp(-((Y-quad*.52)/.06)**2)+.4*np.exp(-((Y-quad+.05)/.05)**2); b.f=(b.f+.0030*W*F_(X,Y*1.2,Z+.3)*peso).astype(np.float32); b.corta([0,-1,0],-.030); K.poe(b,c2,t2,pesos(["quadril","coxaE","canelaE","coxaD","canelaD"],6),c2b)
    for s,sx in(("E",1),("D",-1)):
        q0,q1,q2=J["coxa"+s],J["canela"+s],J["pe"+s]
        if g.get("saia"): b=Barro([min(q0[0],q2[0])-.10,0.0,-.12],[max(q0[0],q2[0])+.10,quad+.02,.14],.0058); b.caps(q0,q1,.050*L,.040*L,.02); b.caps(q1,q2,.040*L,.026,.02); b.elip((q1+q2)/2+np.array([0,.05,-.012]),[.036*L,.09,.038*L],.03); K.poe(b,pele,0,pesos(["coxa"+s,"canela"+s,"pe"+s]))
        f=Barro([q2[0]-.09,-.01,-.13],[q2[0]+.09,.30,.24],.0045); w=W*(.75+.25*L); q=np.array([q2[0],0,0],np.float32)
        f.elip(q+[sx*.004,.034*w,.085*w],np.array([.046,.034,.066])*w,.03); f.elip(q+[0,.038*w,-.010],np.array([.040,.040,.050])*w,.05)
        if g.get("bota"): f.caps(q+[0,.05,-.012],q+[0,.20,-.012],.045,.056,.02); f.caps(q+[0,.20,-.012],q+[0,.205,-.012],.060,k=.004); f.caps(q+[0,.20,-.012],q+[0,.26,-.012],.046,op="s",k=.004)
        f.corta([0,-1,0],0.0); K.poe(f,g["sapato"],7 if g.get("bota") else 6,pesos(["canela"+s,"pe"+s]))
        f=Barro([q2[0]-.09,-.01,-.13],[q2[0]+.09,.05,.24],.0042); f.caps(q+[0,.008,-.030*w],q+[sx*.004,.008,.10*w],.049*w,.054*w,.01); f.corta([0,1,0],.016); f.corta([0,-1,0],0); K.poe(f,"#2a2522" if g["sapato"]!="#2a1d15" else "#120c09",6,pesos(["pe"+s]))
        a0,a1,a2,a3=J["braco"+s],J["ante"+s],J["mao"+s],J["dedo"+s]; e=W*(.45+.55*L)
        if mg<1: b=Barro(np.minimum(a0,a2)-.09,np.maximum(a0,a2)+.09,.0050); b.caps(a0,a1,.044*e,.039*e,.02); b.caps(a1,a2,.041*e,.029*e,.02); K.poe(b,pele,0,pesos(["braco"+s,"ante"+s,"mao"+s]))
        # mão
        d=U(a3-a2); fr=np.array([0,0,1.]); la=U(np.cross(d,fr))*(1 if (np.cross(d,fr)[0]*sx)>0 else -1); n_=U(np.cross(d,la)); n_=n_*np.sign(n_@np.array([-sx,0,0])+1e-6); pol=np.array([0,0,1.]); pol=U(pol-d*(pol@d)); pal=U(np.array([-sx,0,0.])-d*(d@np.array([-sx,0,0.]))); z=H*.0105/.0185*.0185*(1.12 if not cr else 1.0)/.0185; z=H*(.63 if not cr else .80)*(1.12 if bi else 1); fd=1.75 if bi else 1; fg=.72 if bi else 1
        b=Barro(np.minimum(a2-.10,a2+(.17+.07*bi)*d*z-.07),np.maximum(a2+.10,a2+(.17+.07*bi)*d*z+.07),.0036); P=lambda u,v,w:(a2+d*u*z+pol*v*z+pal*w*z).astype(np.float32); b.caps(P(-.075,0,0),P(.02,0,0),.027*z,.026*z,.02); b.caps(P(.045,.016,.004),P(.045,-.018,.004),.021*z,.020*z,.02); b.caps(P(.070,.022,.004),P(.066,-.022,.004),.0165*z,.0155*z,.015)
        for i,(v,l) in enumerate(((.029,.048),(.010,.056),(-.009,.052),(-.026,.040))): l=l*fd; q=[P(.078,v,.003),P(.078+l*.5,v*1.25*(1 if not bi else 1.3),.008),P(.078+l*.92,v*(1.1 if not bi else 1.7),.022),P(.078+l*1.18,v*(1.08 if not bi else 1.7),.038)]; b.cadeia(q,[.0118*z*fg,.0112*z*fg,.0105*z*fg,(.0092 if not bi else .0030)*z],.004)
        b.cadeia([P(.018,.018,.010),P(.045,.044,.020),P(.072,.052,.032)],[.0145*z,.0125*z,.0100*z],.008); K.poe(b,pele,0,pesos(["ante"+s,"mao"+s]),tinta=lambda p,k:k*np.array([1.03,.93,.90]))
    # ---------- acessórios de cabeça
    if g.get("chapeu"):
        b=Barro(c(-.26,.02,-.27),c(.26,.27,.25),.0052); X,Y,Z=b.pontos(); rr=np.sqrt((X-c0[0])**2+((Z-c0[2]+.012*E)/1.12)**2); yb=c0[1]+.072*E+rr**2*.55-((Z-c0[2])*.10); b.f=np.maximum(np.abs(Y-yb)-.0045,rr-.195*E).astype(np.float32); b.elip(c(0,.125,-.012),np.array([.112,.095,.122])*E,.012); b.elip(c(0,.235,-.012),np.array([.045,.032,.10])*E,.03,"s"); b.elip(c(0,.030,-.012),np.array([.106,.085,.112])*E,.004,"s"); K.poe(b,g["chapeu"],6,so("cabeca"))
        b=Barro(c(-.15,.05,-.17),c(.15,.14,.16),.0044); b.elip(c(0,.110,-.012),np.array([.1165,.075,.1265])*E,0); b.corta([0,1,0],c0[1]+.112*E); b.corta([0,-1,0],-(c0[1]+.086*E)); K.poe(b,"#2a1d15",6,so("cabeca"))
    if g.get("gorro"):
        b=Barro(c(-.19,.0,-.20),c(.19,.29,.19),.0048); b.elip(c(0,.075,-.016),np.array([.124,.122,.134])*E,0); X,Y,Z=b.pontos(); b.f=np.maximum(b.f,((c0[1]+.066*E+(Z-c0[2])*.18)-Y).astype(np.float32)); P=[c(.125*np.sin(t),.078+.022*np.cos(t),-.016+.136*np.cos(t)) for t in np.linspace(0,6.283,26)]; b.cadeia([np.array(p,np.float32) for p in P],[.0215*E]*26,.006); b.elip(c(0,.215,-.022),np.array([.036,.034,.036])*E,.004); b.elip(c(0,.028,-.012),np.array([.106,.098,.114])*E,.004,"s"); K.poe(b,g["gorro"],2,so("cabeca"))
    if g.get("capuz"):
        b=Barro(c(-.21,-.22,-.24),c(.21,.25,.19),.0056); b.elip(c(0,.030,-.030),np.array([.146,.168,.156])*E,0); b.elip(c(0,-.13,-.03),np.array([.13,.07,.12])*E,.05); b.elip(c(0,.005,.085),np.array([.104,.142,.13])*E,.012,"s"); K.poe(b,g["capuz"],3,so("cabeca"))
    if g.get("bone"):
        b=Barro(c(-.17,.02,-.17),c(.17,.21,.24),.0046); b.elip(c(0,.075,-.012),np.array([.118,.098,.126])*E,0); b.corta([0,-1,0],-(c0[1]+.062*E)); b.elip(c(0,.066,.098),np.array([.080,.010,.082])*E,.006); b.elip(c(0,.030,-.012),np.array([.108,.095,.115])*E,.004,"s"); b.elip(c(0,.174,-.012),np.array([.010,.006,.010])*E,.002); K.poe(b,g["bone"],3,so("cabeca"))
        b=Barro(c(-.05,.07,.06),c(.05,.14,.14),.0030); b.elip(c(0,.105,.106),np.array([.024,.018,.010])*E,0); K.poe(b,"#f0c22f",3,so("cabeca"))
    if g.get("oculos"):
        b=Barro(c(-.14,-.05,-.05),c(.14,.06,.17),.0027)
        for s in(1,-1):
            P=[c(s*(ox+.031*np.cos(t)),oy+.027*np.sin(t),.112-.010*np.cos(t)*1) for t in np.linspace(0,2*np.pi,19)]; b.cadeia([np.array(p,np.float32) for p in P],[.0030*E]*19,0); b.caps(c(s*(ox+.031),oy+.004,.101),c(s*.112,.010,.0),.0026*E,k=0)
        b.caps(c(-.0125,oy+.004,.121),c(.0125,oy+.004,.121),.0028*E,k=0); K.poe(b,g["oculos"],7,so("cabeca"))
    # ---------- boca e sobrancelha coladas no rosto
    def cola(x0,x1,y0,y1,nx,ny,af):
        u,v=np.meshgrid(np.linspace(0,1,nx),np.linspace(0,1,ny)); p=np.stack([x0+(x1-x0)*u.ravel(),y0+(y1-y0)*v.ravel(),np.full(nx*ny,.17)],1)*E+c0; at=np.ones(len(p),bool)
        for _ in range(60): d=cab.amostra(p); p[:,2]-=np.clip(d,-.004,.02)*.8
        p[:,2]+=af; f=[]
        for j in range(ny-1):
            for i in range(nx-1): a=j*nx+i; f+=[a,a+1,a+nx+1,a,a+nx+1,a+nx]
        return dict(p=[round(float(q),5) for q in (p-J["cabeca"]).ravel()],uv=[round(float(q),4) for q in np.stack([u.ravel(),v.ravel()],1).ravel()],f=f)
    boca=cola(-.050,.050,-.100,-.042,25,17,.0016)
    sob=[]
    for s in(1,-1):
        P=[]
        for t in np.linspace(0,1,7): x=s*(.016+.056*t); y=.040+.012*np.sin(t*2.4)-.004*t; p=np.array([[x,y,.17]])*E+c0; 
        for t in np.linspace(0,1,7):
            p=np.array([[s*(.016+.056*t),.041+.011*np.sin(t*2.5)-.004*t,.17]])*E+c0
            for _ in range(50): p[:,2]-=np.clip(cab.amostra(p),-.004,.02)*.8
            P.append([round(float(q),5) for q in (p[0]+[0,0,.0015]-J["cabeca"])])
        sob.append(P)
    P,N,C,T,B,W_,F=[np.concatenate(x) for x in(K.P,K.N,K.C,K.T,K.B,K.W,K.F)]; pas=A+"/m/"+nome; f=open(pas+".bin","wb")
    for x in(P.astype("<f4"),np.round(N*127).astype(np.int8),np.zeros((len(P),1),np.int8) if 0 else np.zeros(0,np.int8),C.astype("<f2"),T.astype("<f2"),B,np.round(W_*255).astype(np.uint8),F.astype("<u4")):
        y=x.tobytes(); f.write(y+b"\0"*(-len(y)%4))
    f.close(); json.dump(dict(nv=len(P),nf=len(F),ossos=OSSOS,pai=PAI,j=[[round(float(q),5) for q in J[o]] for o in OSSOS],boca=boca,sob=sob,olho=dict(x=float(ox*E),y=float(c0[1]-J["cabeca"][1]+oy*E),z=float(c0[2]-J["cabeca"][2]+oz*E),r=float(re*E),iris=g["iris"]),pele=pele,cabelo=pc,bicho=bi,sob_r=.0052*E*(1.25 if g.get("bigode") else 1),alt=H,cabH=float(cabH),E=E),open(pas+".json","w")); print(nome,len(P),"pontos",len(F),"faces",flush=True)
if __name__=="__main__":
    for n in sys.argv[1:] or G: faz(n)
