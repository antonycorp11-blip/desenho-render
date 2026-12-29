# grava um grupo por pedido:  python3 azk/grava.py f|l n1 ...
import sys,wave,os,time; sys.path[:0]=["../personagem_teste/ep3d","pov"]; from vapi import *; from roteiro import *
mod={"f":"gemini-3.8-flash-tts","l":"gemini-3.8-flash-lite-tts"}[sys.argv[1]]
for i,k in enumerate(sys.argv[2:]):
    a=f"pov/voz/{k}.wav"; q,L=TUDO[k]
    if os.path.exists(a): print(k,"já tem"); continue
    if i: time.sleep(21)
    try:
        d=chama("interactions",{"model":mod,"input":[{"type":"user_input","content":[{"type":"text","text":x,"annotations":[{"type":"speech_metadata","style":s}]} for _k,s,x in L]}],"response_format":{"type":"audio"},"generation_config":{"speech_config":[{"voice":VZ[q]}]}},240,1)
        b=[c for s in d["steps"] if s["type"]=="model_output" for c in s["content"] if c["type"]=="audio"][-1]; open(a,"wb").write(base64.b64decode(b["data"])); w=wave.open(a); print(k,mod[-4:],round(w.getnframes()/w.getframerate(),1),"s; palavras",sum(len(x.split()) for _,_,x in L),flush=True)
    except Exception as e: print(k,str(e)[:330],flush=True)
