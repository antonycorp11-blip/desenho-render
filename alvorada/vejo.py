import json,glob,numpy as np
for f in sorted(glob.glob("alvorada/voz/*.json")):
    o=json.load(open(f)); md=np.median([x["hz"] for x in o if x["hz"]]); print(f[-7:-5],"tom",md)
    for x in o:
        r=[]
        if x["ok"]<=.84: r.append("palavras %s"%x["ok"])
        if not x["p0"]: r.append("sem 1a")
        if not x["p1"]: r.append("sem ultima")
        if not x["hz"] or abs(12*np.log2(x["hz"]/md))>=4: r.append("tom %s"%x["hz"])
        if x["pps"]<2 or x["pps"]>4.6: r.append("ritmo %s"%x["pps"])
        if r: print("  ",x["k"],x["a"],x["b"],r,x["t"])
    print("   ritmo médio",round(float(np.mean([x["pps"] for x in o])),2))
