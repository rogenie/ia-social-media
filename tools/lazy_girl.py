"""Lazy Girl AI Tips renderer (layout v2, Dec 8 2026: her feedback).
Hook box (narrow, safe-zone margins) for the first 3 s; spoken captions sit directly UNDER the hook box,
same width, whole video; 1.5 s hold with "anyway. goodnight." at the end.
Usage: python3 lazy_girl.py config.json   (keys: src, out, hook [lines], tag (optional), caps [[start,end,text]], speech_end)"""
import sys, json, subprocess, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from overlay import inter, wrap
from PIL import Image, ImageDraw, ImageFont
W, H = 1080, 1920
BOX_L, BOX_R = 150, 930          # narrow: clear of TikTok's side UI
TOP = 250
def emoji(ch, size):
    f = ImageFont.truetype("/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf", 109)
    im = Image.new("RGBA", (160, 160), (0, 0, 0, 0)); ImageDraw.Draw(im).text((0, 0), ch, font=f, embedded_color=True)
    im = im.crop(im.getbbox()); r = size / im.height; return im.resize((int(im.width * r), size))
def hook(lines, tag, out):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im); sz = 54
    while sz > 34 and max(d.textlength(l, font=inter(sz, 800)) + (68 if i == len(lines) - 1 else 0) for i, l in enumerate(lines)) > BOX_R - BOX_L - 70: sz -= 2
    f = inter(sz, 800); lh = int(sz * 1.26); h = len(lines) * lh + 44
    d.rounded_rectangle([BOX_L, TOP, BOX_R, TOP + h], 24, fill=(20, 17, 14, 215), outline=(196, 165, 116, 255), width=4)
    y = TOP + 22; ew = int(sz * 1.07)
    for i, l in enumerate(lines):
        last = i == len(lines) - 1
        tw = d.textlength(l, font=f); x = (W - tw - (ew + 10 if last else 0)) / 2
        d.text((x, y), l, font=f, fill=(244, 239, 230))
        if last: im.alpha_composite(emoji("🛌", ew - 8), (int(x + tw + 10), y + int(sz*0.11)))
        y += lh
    bottom = TOP + h
    if tag:
        ft = inter(36, 700); d.text(((W - d.textlength(tag, font=ft)) / 2, bottom + 10), tag, font=ft, fill=(255, 255, 255), stroke_width=4, stroke_fill=(0, 0, 0)); bottom += 56
    im.save(out); return bottom
def cap(text, out, y, size=52):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im); f = inter(size, 700)
    for l in wrap(d, text, f, BOX_R - BOX_L - 20):
        d.text(((W - d.textlength(l, font=f)) / 2, y), l, font=f, fill=(255, 255, 255), stroke_width=6, stroke_fill=(0, 0, 0)); y += size + 12
    im.save(out)
def main(cfg):
    c = json.load(open(cfg)); wd = os.path.dirname(os.path.abspath(c["out"])); os.chdir(wd)
    bottom = hook(c["hook"], c.get("tag"), "hook.png"); cy = bottom + 30
    caps = c["caps"]; se = c["speech_end"]; END = round(se + 1.5, 2)
    for i, (a, b, t) in enumerate(caps): cap(t, f"c{i}.png", cy)
    cap("anyway. goodnight.", "gn.png", cy, size=64)
    inputs = ["-i", c["src"], "-loop", "1", "-i", "hook.png", "-loop", "1", "-i", "gn.png"]
    for i in range(len(caps)): inputs += ["-loop", "1", "-i", f"c{i}.png"]
    f = "[0:v]scale=1080:1920,eq=brightness=0.03:gamma=1.08,fps=30,tpad=stop_mode=clone:stop_duration=3,trim=duration=%s,setpts=PTS-STARTPTS[bg];" % END
    f += "[bg][1:v]overlay=enable='between(t,0,3)'[a0];[a0][2:v]overlay=enable='between(t,%s,%s)'[v0];" % (se, END)
    prev = "v0"
    for i, (a, b, t) in enumerate(caps):
        f += f"[{prev}][{3+i}:v]overlay=enable='between(t,{a},{b})'[v{i+1}];"; prev = f"v{i+1}"
    f += f"[{prev}]format=yuv420p,trim=duration={END}[vout];[0:a]apad,atrim=duration={END}[aout]"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error"] + inputs + ["-filter_complex", f, "-map", "[vout]", "-map", "[aout]", "-c:v", "libx264", "-crf", "24", "-preset", "medium", "-c:a", "aac", "-b:a", "160k", "-t", str(END), "-movflags", "+faststart", os.path.basename(c["out"])], check=True)
if __name__ == "__main__": main(sys.argv[1])
