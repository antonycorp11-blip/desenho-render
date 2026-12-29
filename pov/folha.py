import sys,glob,os; from PIL import Image,ImageDraw
d,sai,col=sys.argv[1],sys.argv[2],int(sys.argv[3]); a,b=(int(sys.argv[4]),int(sys.argv[5])) if len(sys.argv)>5 else (0,999); F=sorted(glob.glob(d+"/**/p_*.jpg",recursive=True),key=os.path.basename); F=[f for f in F if a<=int(os.path.basename(f)[2:5])<b]; w=1920//col; h=w*9//16; I=Image.new("RGB",(w*col,h*((len(F)+col-1)//col)))
for i,f in enumerate(F): q=Image.open(f).resize((w,h),1); ImageDraw.Draw(q).text((4,h-14),os.path.basename(f)[2:-4],fill=(120,255,120)); I.paste(q,(i%col*w,i//col*h))
I.save(sai,quality=88); print(len(F))
