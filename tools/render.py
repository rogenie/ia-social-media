import sys, textwrap
from PIL import Image, ImageDraw, ImageFont
F="/tmp/fonts/"
def font(name, size, wght):
    f=ImageFont.truetype(F+name, size)
    try: f.set_variation_by_axes([wght] if name!="Inter.ttf" else [14 if size<30 else 32, wght])
    except Exception as e: print("var fail",name,e)
    return f
DEEP=(20,17,14); STONE=(36,30,24); PARCH=(244,239,230); GOLD=(196,165,116); LGOLD=(226,195,154); COPPER=(165,107,69)
LOGO=Image.open("/mnt/project-files/brand/seal-final/IA-Seal-logo-mark.png").convert("RGBA")

def wrap(d, text, f, maxw):
    words=text.split(); lines=[]; cur=""
    for w in words:
        t=(cur+" "+w).strip()
        if d.textlength(t,font=f)<=maxw: cur=t
        else: lines.append(cur); cur=w
    lines.append(cur); return lines

def block(d, text, f, x, y, maxw, fill, lh=1.18, center=False, W=None):
    for ln in wrap(d,text,f,maxw):
        xx = (W-d.textlength(ln,font=f))/2 if center else x
        d.text((xx,y),ln,font=f,fill=fill); y+=int(f.size*lh)
    return y

def frame(W,H):
    im=Image.new("RGB",(W,H),DEEP); d=ImageDraw.Draw(im)
    m=int(W*0.04); d.rectangle([m,m,W-m,H-m],outline=GOLD,width=3)
    d.rectangle([m+12,m+12,W-m-12,H-m-12],outline=(90,74,52),width=1)
    return im,d

def footer(im,d,W,H,text="intelligentiaantiqua.com"):
    lg=LOGO.resize((int(W*0.11),int(W*0.11)))
    y=H-int(H*0.115)
    im.paste(lg,(int(W*0.09),y),lg)
    f=font("Cinzel.ttf",int(W*0.034),600)
    d.text((int(W*0.09)+lg.width+24,y+lg.height/2-f.size/2-4),text,font=f,fill=LGOLD)

def pin(out):
    W,H=1000,1500; im,d=frame(W,H)
    k=font("Cinzel.ttf",34,600); d.text((90,120),"SUPER INTELLIGENCE (AI) SCAM SAFETY",font=k,fill=COPPER)
    h=font("CormorantGaramond.ttf",112,700)
    y=block(d,"Your grandson’s voice is no longer proof.",h,90,190,820,PARCH,1.02)
    y+=30; d.line([90,y,300,y],fill=GOLD,width=4); y+=50
    s=font("CormorantGaramond.ttf",54,500)
    y=block(d,"In one study cited by the International AI Safety Report 2026, listeners mistook cloned voices for the real speaker 80% of the time.",s,90,y,820,LGOLD,1.15)
    y+=50
    card=[90,y,910,y+420]; d.rounded_rectangle(card,18,fill=PARCH)
    t=font("Cinzel.ttf",36,700); d.text((130,y+36),"THE 3-STEP CHECK",font=t,fill=STONE)
    b=font("CormorantGaramond.ttf",50,600); yy=y+110
    for i,st in enumerate(["Don’t pay on the call.","Hang up.","Call back on a number you already had."],1):
        d.ellipse([130,yy+6,180,yy+56],fill=COPPER); d.text((146,yy+4),str(i),font=font("Cinzel.ttf",36,700),fill=PARCH)
        yy=block(d,st,b,205,yy,660,STONE,1.1)+22
    footer(im,d,W,H,"Read the full guide")
    im.save(out)

SLIDES=[
 ("SUPER INTELLIGENCE (AI) SCAMS","Your grandson’s voice is no longer proof.",None),
 ("WHAT THE RESEARCH SAYS","80% of the time","listeners in one study mistook a cloned voice for the real speaker.\nSource: International AI Safety Report 2026"),
 ("WHY IT WORKS","Panic is the product.","The call wants money before you can think: bail, a hospital, a wire that ‘has to’ leave now."),
 ("STEP 1","Don’t pay on the call.","No money, no codes read aloud, no switching to a payment app."),
 ("STEP 2","Hang up.","A video call isn’t proof either. It’s still the caller’s channel."),
 ("STEP 3","Call back on a number you already had.","If the emergency is real, they’ll still answer that number."),
 ("SAVE THIS FOR YOUR PARENTS","Full guide, every source:","intelligentiaantiqua.com\n/articles/ai-scams-voice-clones-and-deepfakes"),
]
# TikTok safe zone (Dec 9, 2026). On phones TikTok crops photo posts to about
# y 225-1695 of a 1080x1920 slide, lays its search bar over the top ~110 px of
# that, its like/comment/share icons over the right ~140 px and its dots and
# caption over the bottom. Keep EVERY mark inside SAFE; the background is plain
# so nothing at the edges can look cut off. No edge border on slides.
SAFE=dict(x0=96,x1=900,y0=400,y1=1530)
def slide_footer(im,d,i,n):
    S=SAFE; lg=LOGO.resize((96,96)); y=S["y1"]-96
    im.paste(lg,(S["x0"],y),lg)
    f=font("Cinzel.ttf",34,600)
    d.text((S["x0"]+96+22,y+48-f.size/2-4),"intelligentiaantiqua.com",font=f,fill=LGOLD)
    pf=font("Cinzel.ttf",34,600); t=f"{i+1}/{n}"
    d.text((S["x1"]-d.textlength(t,font=pf),y+48-pf.size/2-4),t,font=pf,fill=(150,125,90))
    return y
def _slide_body(d,k,hd,body,big,bs,draw=True):
    S=SAFE; W=S["x1"]-S["x0"]; y=S["y0"]
    dd=d if draw else ImageDraw.Draw(Image.new("RGB",(1,1)))
    ks=40
    while dd.textlength(k,font=font("Cinzel.ttf",ks,700))>W and ks>26: ks-=2
    dd.text((S["x0"],y),k,font=font("Cinzel.ttf",ks,700),fill=COPPER); y+=80
    y=block(dd,hd,font("CormorantGaramond.ttf",big,700),S["x0"],y,W,PARCH,1.02)
    if body:
        y+=36; dd.line([S["x0"],y,S["x0"]+200,y],fill=GOLD,width=5); y+=52
        for para in body.split("\n"):
            small = para.startswith("Source") or para.startswith("/articles")
            y=block(dd,para,font("CormorantGaramond.ttf",int(bs*0.73) if small else bs,500),S["x0"],y,W,(170,150,120) if small else LGOLD,1.2)+18
    return y
def slide(i,out,W=1080,H=1920):
    k,hd,body=SLIDES[i]
    im=Image.new("RGB",(W,H),DEEP); d=ImageDraw.Draw(im)
    big = 180 if hd[:1].isdigit() and len(hd)<20 else 112; bs=62
    limit=SAFE["y1"]-96-50
    while _slide_body(d,k,hd,body,big,bs,draw=False)>limit and big>60:
        big-=6; bs=max(44,bs-3)
    _slide_body(d,k,hd,body,big,bs)
    slide_footer(im,d,i,len(SLIDES))
    # TikTok (via Metricool) rejects PNG: carousel slides must be JPEG.
    out=out[:-4]+".jpg" if out.lower().endswith(".png") else out
    im.save(out,"JPEG",quality=92,optimize=True)

if __name__=="__main__":
    pin("pin.png")
    for i in range(len(SLIDES)): slide(i,f"slide{i+1}.jpg")
