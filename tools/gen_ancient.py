# Render "Ancient or AI?" packs (tools/data_ancient.py): 7 JPEG slides + 1 PNG pin each.
import sys, os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import render as R
from data_ancient import PACKS
def pin2(P,out):
    W,H=1000,1500; im,d=R.frame(W,H)
    d.text((90,120),P["kicker"],font=R.font("Cinzel.ttf",30,600),fill=R.COPPER)
    y=R.block(d,P["head"],R.font("CormorantGaramond.ttf",96,700),90,180,820,R.PARCH,1.02)
    y+=30; d.line([90,y,300,y],fill=R.GOLD,width=4); y+=45
    y=R.block(d,P["sub"],R.font("CormorantGaramond.ttf",48,500),90,y,820,R.LGOLD,1.15)+40
    yy=y+100; b=R.font("CormorantGaramond.ttf",46,600)
    # measure card height
    import PIL.ImageDraw
    hh=110+sum(len(R.wrap(d,s,b,660))*int(46*1.1)+22 for s in P["items"])+20
    d.rounded_rectangle([90,y,910,y+hh],18,fill=R.PARCH)
    d.text((130,y+36),P["card"],font=R.font("Cinzel.ttf",34,700),fill=R.STONE)
    for i,st in enumerate(P["items"],1):
        d.ellipse([130,yy+6,180,yy+56],fill=R.COPPER); d.text((146,yy+4),str(i),font=R.font("Cinzel.ttf",36,700),fill=R.PARCH)
        yy=R.block(d,st,b,205,yy,660,R.STONE,1.1)+22
    R.footer(im,d,W,H,"Read the full guide")
    im.save(out)
if __name__=="__main__":
    only=sys.argv[1:]
    for p in PACKS:
        if only and p["slug"] not in only: continue
        od=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","2026-12",p["slug"]); os.makedirs(od,exist_ok=True)
        R.SLIDES=p["slides"]
        for i in range(len(p["slides"])): R.slide(i,f"{od}/slide{i+1}.jpg")
        pin2(p["pin"],f"{od}/pin.png")
        print("rendered",p["slug"])
