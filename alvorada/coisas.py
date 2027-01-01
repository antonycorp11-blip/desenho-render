# mãos do padeiro (primeira pessoa) e objetos esculpidos -> m/<nome>.bin/json
import numpy as np,json,os,sys
from barro import Barro
from gente import hx,rot,A
U=lambda v:np.array(v,float)/np.linalg.norm(v)
def grava(nome,partes,**ex):
    P=[];N=[];C=[];T=[];F=[];n=0
    for b,cor,tipo,cor2,tinta in partes:
        p,no,ao,f=b.malha(); c=np.tile(hx(cor),(len(p),1)); c=tinta(p,c) if tinta else c; c=c*(.30+.70*ao)[:,None]+(1-ao)[:,None]*c*np.array([.16,.02,0]); P.append(p);N.append(no);C.append(np.concatenate([c,np.full((len(p),1),tipo)],1));T.append(np.tile(hx(cor2 or cor),(len(p),1)));F.append(f+n);n+=len(p)
    P,N,C,T,F=[np.concatenate(x) for x in(P,N,C,T,F)]; o=open(f"{A}/m/{nome}.bin","wb")
    for x in(P.astype("<f4"),np.round(N*127).astype(np.int8),C.astype("<f2"),T.astype("<f2"),F.astype("<u4")): y=x.tobytes(); o.write(y+b"\0"*(-len(y)%4))
    json.dump(dict(nv=len(P),nf=len(F),**ex),open(f"{A}/m/{nome}.json","w")); print(nome,len(P),flush=True)
# mão direita: punho na origem, dedos para -z, palma para -y
def mao(nome,dedos,pol,abre=1.0,cotovelo=(.10,-.10,.30)):
    b=Barro([-.10,-.17,-.24],[.17,.09,.12],.0030); R=lambda v:np.array(v,np.float32)
    b.caps(R([0,0,.10]),R([0,0,.0]),.034,.0285,.02); b.elip([0,-.004,-.048],[.043,.019,.052],.02); b.elip([-.026,-.014,-.036],[.020,.017,.034],.015); b.elip([.028,-.012,-.045],[.015,.014,.036],.014)
    unhas=[]
    for i,(x,z,l,q) in enumerate(((-.031,-.088,.074,.0108),(-.0105,-.094,.083,.0112),(.0115,-.090,.077,.0106),(.032,-.080,.060,.0094))):
        an=dedos[i]; p=R([x,-.001,z]); leq=(x-.0)*2.6*abre; a=0; P=[p]; b.elip([x,.006,z+.004],[.0115,.0095,.0125],.010)
        for k,(f,an_) in enumerate(zip((.46,.31,.23),an)):
            a+=an_; d=np.array([np.sin(leq)*np.cos(a),-np.sin(a),-np.cos(leq)*np.cos(a)]); P.append((P[-1]+d*l*f).astype(np.float32))
        b.cadeia(P,[q*1.06,q*1.02,q*.95,q*.84],.004)
        for u in P[1:3]: b.elip(u+np.array([0,q*.35*np.cos(a*.4),0]),[q*.98,q*.85,q*.95],.004)
        up=np.array([np.sin(leq)*np.sin(a),np.cos(a),-np.sin(a)*np.cos(leq)]); unhas.append((P[-1]+up*q*.50+d*q*.12,d,up,q))
    p=R([-.030,-.010,-.022]); P=[p]; d=None
    for v,l in zip(pol,(.036,.031,.026)): d=U(v); P.append((P[-1]+d*l).astype(np.float32))
    b.cadeia(P,[.0165,.0132,.0122,.0098],.010); up=U(np.cross(np.cross(d,[-.6,.75,.1]),d)); unhas.append((P[-1]+up*.0060+d*.002,d,up,.0112))
    X,Y,Z=b.pontos(); 
    for i in range(4): x0=-.031+.021*i; b.caps(R([x0*.45,.0170,-.034]),R([x0,.0150,-.080]),.0016,k=.012)
    un=Barro([-.13,-.19,-.26],[.17,.09,.12],.0022)
    for q,d,up,r_ in unhas:
        la=np.cross(d,up); M=np.stack([la,up,d],1).astype(np.float32); un.elip(q,[r_*.66,r_*.30,r_*.82],0,rot=M)
    def tom(p,c): r=np.exp(-((p[:,2]+.17)/.05)**2)*.35; k=np.clip(.5+.5*np.sin(p[:,0]*90+3*np.sin(p[:,2]*60)),0,1); f=(.03+.09*k*(p[:,2]<-.05))[:,None]; c=c*(1-r[:,None])+c*np.array([1.12,.78,.72])*r[:,None]; return c*(1-f)+np.array([.80,.76,.68])*f
    m=Barro([-.13,-.13,.02],[.13,.13,.46],.0058); m.caps(R([0,0,.095]),R([0,-.005,.42]),.047,.062); m.caps(R([0,0,.095]),R([0,0,.13]),.053,.054,.006); X,Y,Z=m.pontos(); m.f=(m.f+.0022*np.sin(Z*70+3*np.sin(X*40+Y*22))+.0014*np.sin(Z*131-X*50)).astype(np.float32); m.caps(R([0,0,.0]),R([0,0,.12]),.044,.044,op="s",k=.004); m.corta([0,0,1],.40)
    grava(nome,[(b,"#a9714c",0,None,tom),(un,"#d6a286",0,None,None),(m,"#b9b2a2",3,None,None)])
D=lambda a,b,c:[(a,b,c)]*4
def maos():
    mao("mao_solta",[(.30,.35,.2),(.34,.40,.25),(.38,.42,.25),(.42,.45,.3)],[(-.75,-.25,-.6),(-.45,-.25,-.85),(-.1,-.2,-1)])
    mao("mao_aberta",[(.05,.08,.05),(.02,.06,.05),(.05,.08,.05),(.10,.10,.06)],[(-.9,-.1,-.45),(-.7,-.05,-.7),(-.5,0,-.85)],1.5)
    mao("mao_aponta",[(.08,.10,.05),(1.2,1.5,.7),(1.25,1.5,.7),(1.3,1.5,.7)],[(-.55,-.5,-.65),(.1,-.5,-.85),(.6,-.3,-.75)])
    mao("mao_segura",[(.75,.95,.5),(.80,1.0,.5),(.85,1.0,.5),(.9,1.0,.5)],[(-.6,-.65,-.45),(-.15,-.75,-.65),(.3,-.55,-.8)])
    mao("mao_caneta",[(.62,.85,.35),(.78,1.05,.45),(1.05,1.3,.6),(1.15,1.3,.6)],[(-.55,-.6,-.6),(-.05,-.5,-.85),(.15,-.45,-.9)],.6)
    mao("mao_punho",[(1.35,1.6,.8),(1.38,1.6,.8),(1.4,1.6,.8),(1.42,1.55,.8)],[(-.35,-.65,-.65),(.45,-.6,-.65),(.9,-.2,-.35)],.5)
def paes():
    r=np.random.default_rng(3)
    def casca(p,c):
        n=np.sin(p[:,0]*70+2*np.sin(p[:,2]*55))*np.sin(p[:,1]*60+p[:,2]*31); y=(p[:,1]-p[:,1].min())/np.ptp(p[:,1]); k=np.clip(.25+y*.8+n*.10,0,1)[:,None]; return hx("#e3b26a")*(1-k)+hx("#9a4f1c")*k
    b=Barro([-.13,-.02,-.07],[.13,.11,.07],.0036); b.elip([0,.038,0],[.108,.042,.046]); b.elip([0,.055,0],[.080,.022,.013],.012); b.caps([-.07,.082,.010],[.07,.080,-.012],.006,op="s",k=.010); b.corta([0,-1,0],0); grava("pao",[(b,"#b8722e",0,None,casca)])
    b=Barro([-.16,-.02,-.16],[.16,.16,.16],.0050); b.elip([0,.055,0],[.128,.082,.125])
    for a in(-.05,0,.05): b.caps([a,.145-abs(a)*.18,-.08],[a+.01,.145-abs(a)*.18,.08],.007,op="s",k=.014)
    for a in(-.05,.05): b.caps([-.08,.140-abs(a)*.18,a],[.08,.140-abs(a)*.18,a+.01],.007,op="s",k=.014)
    b.corta([0,-1,0],0); grava("redondo",[(b,"#a8622a",0,None,casca)])
    b=Barro([-.32,-.02,-.05],[.32,.10,.05],.0046); b.caps([-.27,.032,0],[.27,.032,0],.036,.036); 
    for i in range(6): x=-.20+.08*i; b.caps([x-.03,.068,-.012],[x+.03,.068,.012],.0055,op="s",k=.010)
    b.corta([0,-1,0],0); grava("baguete",[(b,"#b0702c",0,None,casca)])
    b=Barro([-.30,-.02,-.24],[.30,.66,.24],.0085); b.elip([0,.20,0],[.235,.22,.17],.02); b.elip([0,.36,0],[.205,.20,.145],.08); b.elip([0,.10,0],[.24,.12,.18],.05); b.caps([-.10,.52,0],[.10,.52,0],.045,k=.05); b.caps([-.13,.58,0],[.13,.60,.01],.030,.026,.03); X,Y,Z=b.pontos(); b.f=(b.f+.006*np.sin(X*28+3*np.sin(Y*15))*np.sin(Y*21+Z*18)+.003*np.sin(X*70+Y*40)).astype(np.float32); b.corta([0,-1,0],0); grava("saco",[(b,"#cdbb98",3,None,None)])
    b=Barro([-.23,-.30,-.07],[.23,.76,.09],.0062); X,Y,Z=b.pontos(); 
    d=np.minimum(np.sqrt(X**2+(Y+.07)**2)-.180,np.sqrt(X**2+(Y-.17)**2)-.135); w=np.sqrt(X**2+((Y-.06)/1.4)**2)-.115; k=.05; h=np.clip(.5+.5*(d-w)/k,0,1); d=d+(w-d)*h-k*h*(1-h); b.f=np.maximum(d,np.abs(Z)-.045).astype(np.float32); b.caps([0,.085,.05],[0,.085,.0],.045,op="s",k=.004)
    n=Barro([-.06,.20,.0],[.06,.78,.09],.0045); n.caps([0,.24,.052],[0,.66,.052],.024,.021,ach=.6); n.elip([0,.70,.045],[.036,.065,.012],.01); n.elip([0,-.10+.0,.05],[.01,.01,.01],0)
    p=Barro([-.08,-.18,.03],[.08,-.10,.08],.004); p.caps([-.055,-.14,.050],[.055,-.14,.050],.011); 
    def fr(p_,c): d=np.sqrt(p_[:,0]**2+(p_[:,1]-.085)**2); m=(p_[:,2]>.03)[:,None]; an=((d>.050)&(d<.060))[:,None]; c=np.where(m,hx("#d99a4e"),hx("#6b3518")); return np.where(m&an,hx("#2a1408"),c)
    grava("violao",[(b,"#d99a4e",7,None,fr),(n,"#3a2014",6,None,None),(p,"#2a160d",6,None,None)])
    w=1.0; b=Barro([-.08,-.01,-.13],[.08,.16,.20],.0040); b.elip([0,.040,.085],[.044,.036,.075],.03); b.elip([0,.055,-.030],[.040,.050,.060],.05); b.caps([0,.07,-.03],[0,.115,-.040],.040,.043,.02); b.caps([0,.08,-.03],[0,.16,-.040],.032,.034,op="s",k=.005); b.corta([0,-1,0],0)
    s=Barro([-.08,-.01,-.13],[.08,.05,.20],.0040); s.caps([0,.010,-.045],[0,.010,.105],.048,.052); s.corta([0,1,0],.022); s.corta([0,-1,0],0); l=Barro([-.06,.03,-.02],[.06,.13,.14],.0030)
    for i in range(5): y,z=.066+.011*i,.082-.020*i; l.caps([-.022,y,z],[.022,y+.002,z],.0036)
    grava("tenis",[(b,"#2f5fa8",3,None,None),(s,"#ece6da",6,None,None),(l,"#f4efe4",3,None,None)])
def fone():
    b=Barro([-.05,-.06,-.14],[.05,.06,.14],.0034); b.caps([0,.012,-.085],[0,.012,.085],.0165,k=.0); b.elip([0,-.006,-.098],[.031,.024,.030],.012); b.elip([0,-.006,.098],[.031,.024,.030],.012); b.corta([0,-1,0],.026); grava('fone',[(b,'#7a1f1a',7,None,None)])
def machado():
    b=Barro([-.05,-.30,-.05],[.05,.46,.05],.0040); b.caps([0,-.26,0],[0,.40,0],.016,.0145,.0,ach=1.4)
    l=Barro([-.05,.26,-.17],[.05,.46,.08],.0036); l.caps([0,.36,.03],[0,.36,-.07],.026,.018,.01); l.elip([0,.36,-.10],[.010,.075,.045],.02); l.corta([0,0,-1],.135)
    grava("machado",[(b,"#a8763f",7,None,None),(l,"#8f9aa2",7,None,None)])
if __name__=="__main__":
    if "machado" in sys.argv: machado(); sys.exit()
    if "maos" in sys.argv or len(sys.argv)<2: maos()
    if len(sys.argv)<2: paes()

    fone()
