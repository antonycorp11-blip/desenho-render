# junta as falas (rodar em canal_sobrevivencia) -> alvorada/voz.wav, linha.json, voz_env.json
import json,wave,sys,os; import numpy as np; sys.path[:0]=["alvorada"]; from roteiro import *
SR=24000; Y={}; I={}; COR=json.load(open("alvorada/corte.json")) if os.path.exists("alvorada/corte.json") else {}
for g in TUDO:
    w=wave.open(f"alvorada/voz/{g}.wav"); assert w.getframerate()==SR; y=np.frombuffer(w.readframes(9**9),"<i2").astype(np.float32)/32768
    for x in json.load(open(f"alvorada/voz/{g}.json")): I[x["k"]]=[g,*COR.get(x["k"],[x["a"],x["b"]]),x["t"]]
    r=np.sqrt((y[np.abs(y)>.02]**2).mean()); Y[g]=y*(.105/r)
ordem=[]
for L in NARR.values():
    for k,_,_ in L: ordem.append(k); ordem+=[DEP[k]] if k in DEP else []
GAP=dict(a1=.45,a2=.5,a3=1.5,a4=.4,a5=.5,a6=.5,a7=.5,L1=.9,a8=.6,a9=1.0,a10=1.3,a11=.4,L2=.9,a12=1.6,a13=.7,a14=2.2,b1=.8,b2=.9,b3=.4,b4=.7,b5=.7,b6=1.3,b7=.9,b8=1.4,b9=.6,b10=1.6,b11=1.3,b12=1.4,b13=1.1,b14=1.3,b15=1.5,b15b=1.7,b15c=.9,b16=.35,L3=1.1,b17=2.2,c1=.7,c2=.8,c3=.7,c4=1.5,c5=.6,c6=.8,c7=.8,c8=1.4,c9=.6,c10=.9,c11=1.0,c12=1.4,c13=2.0,c14=.8,c15=1.8,d1=.6,d2=.6,d3=.8,d4=1.0,d5=2.4,d6=.7,L4=1.4,d7=1.4,d8=.9,d9=1.1,d10=.7,d11=1.0,d12=2.0,d13=1.8,d14=1.1,d15=2.8,d16=2.2,e1=1.3,e2=1.5,e3=1.4,e4=1.6,e5=.8,e6=2.6,e7=3.6)
t=.35; o=[]; Q=[]
for k in ordem:
    g,a,b,x=I[k]; y=Y[g][max(0,int((a-.03)*SR)):int((b+.07)*SR)].copy(); f=int(.012*SR); y[:f]*=np.linspace(0,1,f); y[-f*3:]*=np.linspace(1,0,f*3); d=len(y)/SR; o.append(dict(k=k,ini=round(t,3),fim=round(t+d,3),t=x)); Q.append((t,y)); t+=d+GAP.get(k,.32)
m=np.zeros(int((t+.5)*SR),np.float32)
for a,y in Q: i=int(a*SR); m[i:i+len(y)]+=y
for i,x in enumerate(o): x["ate"]=o[i+1]["ini"] if i+1<len(o) else round(t,3)
o[0]["ini"]=0.0; w=wave.open("alvorada/voz.wav","wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(m,-1,1)*32767).astype("<i2").tobytes()); w.close()
json.dump(o,open("alvorada/linha.json","w"),ensure_ascii=False,indent=0); h=SR//24; e=np.array([np.sqrt((m[i:i+h]**2).mean()) for i in range(0,len(m)-h,h)]); e=np.clip((e-.012)/.13,0,1)**.7; json.dump([round(float(q),2) for q in e]+[0]*60,open("alvorada/voz_env.json","w")); print("duração",round(t/60,2),"min;",len(o),"falas; pico",round(float(np.abs(m).max()),2))
