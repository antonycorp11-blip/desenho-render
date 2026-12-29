# junta as falas (rodar em canal_sobrevivencia) -> pov/voz.wav, linha.json, voz_env.json
import json,wave,sys,os; import numpy as np; sys.path[:0]=["pov"]; from roteiro import *
SR=24000; Y={}; I={}; COR=json.load(open("pov/corte.json")) if os.path.exists("pov/corte.json") else {}
for g in TUDO:
    w=wave.open(f"pov/voz/{g}.wav"); assert w.getframerate()==SR; y=np.frombuffer(w.readframes(9**9),"<i2").astype(np.float32)/32768
    for x in json.load(open(f"pov/voz/{g}.json")): I[x["k"]]=[g,*COR.get(x["k"],[x["a"],x["b"]]),x["t"]]
    r=np.sqrt((y[np.abs(y)>.02]**2).mean()); Y[g]=y*(.105/r)
DEP={"b5":"X1","d1":"L1","d2":"L2","f4":"L3","g8":"L4","g13":"Y1","h7":"L5","h11":"T1"}; ordem=[]
for L in NARR.values():
    for k,_,_ in L: ordem.append(k); ordem+=[DEP[k]] if k in DEP else []
GAP=dict(a1=.55,a2=.45,a3=.45,a4=.7,a5=1.0,a6=1.7,b2=.5,b3=.9,b4=.5,X1=1.0,b6=1.0,b7=1.4,c1=.6,c5=1.1,c6=.7,c8=.9,c9=1.0,c10=.6,c11=.8,c12=1.2,c13=2.8,d1=.5,L1=.7,L2=1.0,d3=.8,d4=.6,d6=1.0,d8=.8,d10=1.3,e1=2.0,e2=.8,e3=.8,e4=.7,e5=1.5,e6=.8,e8=.8,e9=1.3,e10=1.2,e11=1.3,e12=1.0,f4=.5,L3=.9,f5=1.0,f7=.6,f8=1.4,g2=1.7,g3=.8,g4=.8,g5=1.6,g6=1.3,g8=.5,L4=1.1,g9=1.3,g10=1.2,g11=.9,g12=1.4,g13=.6,Y1=1.2,h3=.9,h4=.9,h5=.7,h6=.8,h7=.6,L5=1.3,h8=4.4,h9=1.2,h10=4.0,h11=.7,T1=1.8,i2=.5,i3=1.2,i4=.8,i5=.9,i6=.9,i7=1.1,i8=.8,i9=1.6,i10=1.9,i11=2.8,i12=.8,i13=.9,i14=5.0)
t=.35; o=[]; Q=[]
for k in ordem:
    g,a,b,x=I[k]; y=Y[g][max(0,int((a-.03)*SR)):int((b+.07)*SR)].copy(); f=int(.012*SR); y[:f]*=np.linspace(0,1,f); y[-f*3:]*=np.linspace(1,0,f*3); d=len(y)/SR; o.append(dict(k=k,ini=round(t,3),fim=round(t+d,3),t=x)); Q.append((t,y)); t+=d+GAP.get(k,.32)
m=np.zeros(int((t+.5)*SR),np.float32)
for a,y in Q: i=int(a*SR); m[i:i+len(y)]+=y
for i,x in enumerate(o): x["ate"]=o[i+1]["ini"] if i+1<len(o) else round(t,3)
o[0]["ini"]=0.0; w=wave.open("pov/voz.wav","wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(m,-1,1)*32767).astype("<i2").tobytes()); w.close()
json.dump(o,open("pov/linha.json","w"),ensure_ascii=False,indent=0); h=SR//24; e=np.array([np.sqrt((m[i:i+h]**2).mean()) for i in range(0,len(m)-h,h)]); e=np.clip((e-.012)/.13,0,1)**.7; json.dump([round(float(q),2) for q in e]+[0]*60,open("pov/voz_env.json","w")); print("duração",round(t/60,2),"min;",len(o),"falas; pico",round(float(np.abs(m).max()),2))
