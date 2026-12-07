from PIL import Image, ImageDraw, ImageFont
import sys
F="/tmp/fonts/"
def inter(size,w):
    f=ImageFont.truetype(F+"Inter.ttf",size); f.set_variation_by_axes([32,w]); return f
def wrap(d,t,f,mw):
    ws=t.split();L=[];c=""
    for w in ws:
        s=(c+" "+w).strip()
        if d.textlength(s,font=f)<=mw: c=s
        else: L.append(c);c=w
    L.append(c);return L
def hook(text,out,W=1080,H=1920):
    im=Image.new("RGBA",(W,H),(0,0,0,0)); d=ImageDraw.Draw(im); f=inter(76,800)
    L=wrap(d,text,f,900); lh=92; top=260; h=len(L)*lh+60
    d.rounded_rectangle([60,top,W-60,top+h],28,fill=(20,17,14,215),outline=(196,165,116,255),width=4)
    y=top+30
    for l in L: d.text(((W-d.textlength(l,font=f))/2,y),l,font=f,fill=(244,239,230)); y+=lh
    im.save(out)
def cap(text,out,W=1080,H=1920):
    im=Image.new("RGBA",(W,H),(0,0,0,0)); d=ImageDraw.Draw(im); f=inter(62,700)
    L=wrap(d,text,f,860); y=1180
    for l in L:
        x=(W-d.textlength(l,font=f))/2
        d.text((x,y),l,font=f,fill=(255,255,255),stroke_width=7,stroke_fill=(0,0,0)); y+=78
    im.save(out)
if __name__=="__main__":
    hook(sys.argv[1],"hook.png")
    for i,c in enumerate(sys.argv[2:]): cap(c,f"cap{i}.png")
