# baixa os blocos da nuvem já conferidos em pov/partes/NN.mp4 e monta HD + celular (rodar em canal_sobrevivencia)
import subprocess as S,glob,os,json
r=lambda *a:S.run(["ffmpeg","-loglevel","error","-y",*a],check=True); nf=lambda p:int(S.run(["ffprobe","-v","error","-select_streams","v","-show_entries","stream=nb_frames","-of","csv=p=0",p],capture_output=True,text=True).stdout.strip().strip(","))
P=sorted(glob.glob("pov/partes/[0-9][0-9].mp4")); assert [int(os.path.basename(p)[:2]) for p in P]==list(range(len(P))),"falta bloco"
T=json.load(open("pov/linha.json"))[-1]["ate"]; n=sum(map(nf,P)); print(len(P),"blocos",n,"quadros; esperado",round(T*24)); assert abs(n-T*24)<4
open("pov/partes/l.txt","w").write("".join(f"file '{os.path.basename(p)}'\n" for p in P)); hd="pov/pronto/toda_noite_alguem_some_HD.mp4"
r("-f","concat","-safe","0","-i","pov/partes/l.txt","-i","pov/mix.wav","-map","0:v","-map","1:a","-c:v","copy","-af","loudnorm=I=-14:TP=-1.5:LRA=11","-ar","48000","-c:a","aac","-b:a","192k","-movflags","+faststart",hd)
k=int(28.3*8192/T)-100; base=["-i",hd,"-vf","scale=960:-2","-c:v","libx264","-preset","fast","-b:v",f"{k}k","-threads","3","-passlogfile","pov/partes/p"]
r(*base,"-pass","1","-an","-f","null","/dev/null"); r(*base,"-pass","2","-c:a","aac","-b:a","96k","-movflags","+faststart","pov/pronto/toda_noite_celular.mp4")
for f in glob.glob("pov/pronto/*.mp4"): print(f,round(os.path.getsize(f)/2**20,1),"MB")
