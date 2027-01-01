# python3 alvorada/grava.py f|l n1 p1 ...   (rodar em canal_sobrevivencia)
import sys,wave,os,time; sys.path[:0]=["../personagem_teste/ep3d","alvorada"]; from vapi import *; from roteiro import *
mod={"f":"gemini-3.8-flash-tts","l":"gemini-3.8-flash-lite-tts"}[sys.argv[1]]
for i,k in enumerate(sys.argv[2:]):
    a=f"alvorada/voz/{k}.wav"
    if os.path.exists(a): print(k,"já tem"); continue
    if i: time.sleep(21)
    if k in NARR: C=[{"type":"text","text":x,"annotations":[{"type":"speech_metadata","style":s}]} for _k,s,x in NARR[k]]; S=[{"voice":VZ["NARR"]}]
    else: C=[{"type":"text","text":x,"annotations":[{"type":"speech_metadata","speaker":w,"style":s}]} for _k,w,s,x in DUO[k]]; S={"speakers":[{"speaker":w,"voice":VZ[w]} for w in sorted({q[1] for q in DUO[k]})]}
    try:
        d=chama("interactions",{"model":mod,"input":[{"type":"user_input","content":C}],"response_format":{"type":"audio"},"generation_config":{"speech_config":S}},400,1)
        b=[c for s in d["steps"] if s["type"]=="model_output" for c in s["content"] if c["type"]=="audio"][-1]; open(a,"wb").write(base64.b64decode(b["data"])); w=wave.open(a); print(k,mod[-4:],round(w.getnframes()/w.getframerate(),1),"s",flush=True)
    except Exception as e: print(k,str(e)[:330],flush=True)
