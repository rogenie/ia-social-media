import sys, subprocess
sys.path.insert(0,"/home/user/ia-social-media/tools")
from overlay import inter, wrap
from PIL import Image, ImageDraw, ImageFont
W,H=1080,1920
def emoji(ch,size):
    f=ImageFont.truetype("/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf",109)
    im=Image.new("RGBA",(160,160),(0,0,0,0)); ImageDraw.Draw(im).text((0,0),ch,font=f,embedded_color=True)
    im=im.crop(im.getbbox()); r=size/im.height; return im.resize((int(im.width*r),size))
def hook(out):
    im=Image.new("RGBA",(W,H),(0,0,0,0)); d=ImageDraw.Draw(im); f=inter(64,800)
    L=["Day 3 exploiting AI","so I can stay lazy"]; lh=88; top=230; h=len(L)*lh+56
    d.rounded_rectangle([40,top,W-40,top+h],28,fill=(20,17,14,215),outline=(196,165,116,255),width=4)
    y=top+28
    for i,l in enumerate(L):
        tw=d.textlength(l,font=f); ex=80 if i==1 else 0; x=(W-tw-ex)/2
        d.text((x,y),l,font=f,fill=(244,239,230))
        if i==1: im.alpha_composite(emoji("🛌",70),(int(x+tw+14),y+6))
        y+=lh
    tg=""; ft=inter(44,700); d.text(((W-d.textlength(tg,font=ft))/2,top+h+14),tg,font=ft,fill=(255,255,255),stroke_width=5,stroke_fill=(0,0,0))
    im.save(out)
def cap(text,out,y=1500,size=66):
    im=Image.new("RGBA",(W,H),(0,0,0,0)); d=ImageDraw.Draw(im); f=inter(size,700)
    for l in wrap(d,text,f,900):
        d.text(((W-d.textlength(l,font=f))/2,y),l,font=f,fill=(255,255,255),stroke_width=7,stroke_fill=(0,0,0)); y+=size+16
    im.save(out)
hook("hook.png")
C=[(0.2,1.78,"if someone gives you access"),(1.78,4.2,"to an awesome dashboard at work"),(4.2,6.55,"and you want to rebuild it yourself,"),(6.55,8.1,"just take a screenshot,"),(8.1,9.05,"send it to Claude,"),(9.05,10.3,"and rebuild it yourself.")]
for i,(a,b,t) in enumerate(C): cap(t,f"c{i}.png")
cap("anyway. goodnight.","gn.png",y=330,size=84)
SRC=sys.argv[1]; END=11.8
inputs=["-i",SRC,"-loop","1","-i","hook.png","-loop","1","-i","gn.png"]
for i in range(len(C)): inputs+=["-loop","1","-i",f"c{i}.png"]
f="[0:v]scale=1080:1920,eq=brightness=0.03:gamma=1.08,fps=30,tpad=stop_mode=clone:stop_duration=1.5,trim=duration=%s,setpts=PTS-STARTPTS[bg];"%END
f+="[bg][1:v]overlay=enable='between(t,0,3)'[a0];[a0][2:v]overlay=enable='between(t,10.3,%s)'[v0];"%END
prev="v0"
for i,(a,b,t) in enumerate(C):
    f+=f"[{prev}][{3+i}:v]overlay=enable='between(t,{a},{b})'[v{i+1}];"; prev=f"v{i+1}"
f+=f"[{prev}]format=yuv420p,trim=duration={END}[vout];[0:a]apad,atrim=duration={END}[aout]"
subprocess.run(["ffmpeg","-y","-loglevel","error"]+inputs+["-filter_complex",f,"-map","[vout]","-map","[aout]","-c:v","libx264","-crf","24","-preset","medium","-c:a","aac","-b:a","160k","-t",str(END),"-movflags","+faststart","lazy-tips-day3.mp4"],check=True)
