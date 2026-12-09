# Render short-form carousels from data_punch.py: 5 JPEG slides, huge text, TikTok safe zone.
# python3 tools/punch.py [slug ...]
import sys, os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import render as R
from PIL import Image, ImageDraw
from data_punch import CAR
S=R.SAFE; W=S["x1"]-S["x0"]
def layout(d,k,hd,src,big,draw):
    y=S["y0"]+(40 if big>=150 else 0)
    if draw: d.text((S["x0"],y),k,font=R.font("Cinzel.ttf",38,700),fill=R.COPPER)
    y+=90
    f=R.font("CormorantGaramond.ttf",big,700)
    for ln in R.wrap(d,hd,f,W):
        if draw: d.text((S["x0"],y),ln,font=f,fill=R.PARCH)
        y+=int(big*1.0)
    y+=int(big*0.22)
    if draw: d.line([S["x0"],y,S["x0"]+220,y],fill=R.GOLD,width=8)
    y+=50
    if src:
        fs=R.font("CormorantGaramond.ttf",40,500)
        for ln in R.wrap(d,src,fs,W):
            if draw: d.text((S["x0"],y),ln,font=fs,fill=(170,150,120))
            y+=48
    return y
def slide(slides,i,out):
    k,hd,src=slides[i]
    im=Image.new("RGB",(1080,1920),R.DEEP); d=ImageDraw.Draw(im)
    big=200 if i==0 else 160; limit=S["y1"]-96-40
    while (layout(d,k,hd,src,big,False)>limit or any(d.textlength(w,font=R.font("CormorantGaramond.ttf",big,700))>W for w in hd.split())) and big>70: big-=6
    layout(d,k,hd,src,big,True)
    R.slide_footer(im,d,i,len(slides))
    im.save(out,"JPEG",quality=92,optimize=True)
if __name__=="__main__":
    base=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","2026-12")
    for slug,sl in CAR.items():
        if sys.argv[1:] and slug not in sys.argv[1:]: continue
        od=os.path.join(base,slug,"short"); os.makedirs(od,exist_ok=True)
        for i in range(len(sl)): slide(sl,i,f"{od}/slide{i+1}.jpg")
        print("rendered",slug)
