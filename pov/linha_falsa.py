import json; from roteiro import *
D={"b5":"X1","d1":"L1","d2":"L2","f4":"L3","g8":"L4","g13":"Y1","h7":"L5","h11":"T1"}; X={k:x for _,L in TUDO.values() for k,_,x in L}; o=[];t=.3
for L in NARR.values():
    for k,_,_ in L:
        for kk in [k]+([D[k]] if k in D else []): d=len(X[kk].split())/2.75+.25; o.append(dict(k=kk,ini=round(t,3),fim=round(t+d,3),t=X[kk])); t+=d+.45
for i,x in enumerate(o): x["ate"]=o[i+1]["ini"] if i+1<len(o) else t+3
o[0]["ini"]=0; json.dump(o,open("linha.json","w"),ensure_ascii=False); import math; json.dump([round(abs(math.sin(i*.9))*.8,2) for i in range(int(t*24)+100)],open("voz_env.json","w")); print(t/60)
