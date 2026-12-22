# Render "They Said It" packs from data_said.py.
# python3 tools/said.py [slug ...] -> 2026-12/<slug>/short/slide1-4.jpg (9:16), ig/slide1-4.jpg (4:5, Facebook), pin.png
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render as R
from PIL import Image, ImageDraw
from data_said import PACKS

INK, MUTE = (28, 22, 18), (110, 94, 78)
COL = {"CALLED IT": (29, 100, 66), "MISSED": (163, 38, 28), "DATE MOVED": (176, 92, 20),
       "LATE, BUT RIGHT": (29, 100, 66), "TICKING": (40, 66, 120)}
SERIF, CAPS = "CormorantGaramond.ttf", "Cinzel.ttf"


def fit(d, text, name, wght, size, w, h, lh=1.0, floor=44):
    """Largest size whose wrapped text fits w x h."""
    while size > floor:
        f = R.font(name, size, wght)
        lines = R.wrap(d, text, f, w)
        if (len(lines) * lh + 0.3) * size <= h and all(d.textlength(l, font=f) <= w for l in lines):
            break
        size -= 4
    return R.font(name, size, wght), R.wrap(d, text, R.font(name, size, wght), w)


def put(d, x, y, f, lines, fill, lh=1.0):
    for l in lines:
        d.text((x, y), l, font=f, fill=fill)
        y += int(f.size * lh)
    return y


def stamp(im, text, cx, cy, w, h=330):
    col = COL[text]
    s = Image.new("RGBA", (w, w), (0, 0, 0, 0))
    d = ImageDraw.Draw(s)
    f, lines = fit(d, text, CAPS, 900, 190, w - 130, h, 1.1)
    h = int(len(lines) * f.size * 1.1) + 90
    top = (w - h) // 2
    d.rounded_rectangle([16, top, w - 16, top + h], 26, outline=col, width=14)
    y = top + 38
    for l in lines:
        d.text(((w - d.textlength(l, font=f)) / 2, y), l, font=f, fill=col)
        y += int(f.size * 1.1)
    s = s.rotate(7, resample=Image.BICUBIC)
    im.paste(s, (cx - w // 2, cy - w // 2), s)


def footer(im, d, x0, x1, y, n):
    lg = R.LOGO.resize((84, 84))
    im.paste(lg, (x0, y), lg)
    f = R.font(CAPS, 30, 700)
    d.text((x0 + 104, y + 24), "intelligentiaantiqua.com", font=f, fill=MUTE)
    t = f"{n}/4"
    d.text((x1 - d.textlength(t, font=f), y + 24), t, font=f, fill=MUTE)


def slide(p, n, out, fb):
    size = (1080, 1350) if fb else (1080, 1920)
    x0, x1, y0, y1 = (90, 990, 110, 1250) if fb else (R.SAFE["x0"], R.SAFE["x1"], R.SAFE["y0"], R.SAFE["y1"])
    w = x1 - x0
    im = Image.new("RGB", size, R.PARCH)
    d = ImageDraw.Draw(im)
    body = y1 - 84 - 40
    if n in (1, 2):
        f, ls = fit(d, p["who"], CAPS, 800, 84, w, 100)
        y = put(d, x0, y0, f, ls, R.COPPER, 1.15)
        d.text((x0, y), "SAID IN " + p["year"], font=R.font(CAPS, 40, 700), fill=MUTE)
        y += 74
        d.line([x0, y, x1, y], fill=INK, width=6)
        y += 36
        if n == 1:
            f, ls = fit(d, p["claim"], SERIF, 700, 210, w, body - y, 0.95)
            put(d, x0, y, f, ls, INK, 0.95)
        else:
            f, ls = fit(d, p["quote"], SERIF, 700, 140, w, body - y - 130, 1.0)
            y = put(d, x0, y, f, ls, INK, 1.0) + 34
            f, ls = fit(d, p["qsrc"], SERIF, 600, 40, w, 100, 1.15, 30)
            put(d, x0, y, f, ls, MUTE, 1.15)
    elif n == 3:
        stamp(im, p["verdict"], (x0 + x1) // 2, y0 + 230, w)
        y = y0 + 500
        f, ls = fit(d, p["why"], SERIF, 700, 110, w, body - y - 110, 1.0)
        y = put(d, x0, y, f, ls, INK, 1.0) + 26
        f, ls = fit(d, p["vsrc"], SERIF, 600, 40, w, 100, 1.15, 30)
        put(d, x0, y, f, ls, MUTE, 1.15)
    else:
        f, ls = fit(d, p["vote"], SERIF, 700, 190, w, 640, 0.95)
        y = put(d, x0, y0 + 30, f, ls, INK, 0.95) + 90
        d.text((x0, y), "TELL US IN THE COMMENTS", font=R.font(CAPS, 44, 800), fill=R.COPPER)
        y += 90
        put(d, x0, y, R.font(SERIF, 52, 600), ["Full guide: link in the caption" if fb else "Full guide + our book: link in bio"], MUTE)
    footer(im, d, x0, x1, y1 - 84, n)
    im.save(out, "JPEG", quality=92)


def pin(p, out):
    im = Image.new("RGB", (1000, 1500), R.PARCH)
    d = ImageDraw.Draw(im)
    x, w = 80, 840
    f, ls = fit(d, p["who"], CAPS, 800, 78, w, 90)
    y = put(d, x, 90, f, ls, R.COPPER, 1.15)
    d.text((x, y), "SAID IN " + p["year"], font=R.font(CAPS, 36, 700), fill=MUTE)
    y += 66
    d.line([x, y, x + w, y], fill=INK, width=6)
    f, ls = fit(d, p["claim"], SERIF, 700, 150, w, 420, 0.95)
    put(d, x, y + 26, f, ls, INK, 0.95)
    stamp(im, p["verdict"], 500, 890, 760, 200)
    f, ls = fit(d, p["why"], SERIF, 700, 62, w, 200, 1.05)
    y = put(d, x, 1110, f, ls, INK, 1.05) + 14
    f, ls = fit(d, p["vsrc"], SERIF, 600, 34, w, 80, 1.1, 28)
    put(d, x, y, f, ls, MUTE, 1.1)
    lg = R.LOGO.resize((84, 84))
    im.paste(lg, (x, 1376), lg)
    d.text((x + 104, 1400), "intelligentiaantiqua.com", font=R.font(CAPS, 30, 700), fill=MUTE)
    im.save(out)


if __name__ == "__main__":
    base = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "2026-12")
    for slug in sys.argv[1:] or PACKS:
        p = PACKS[slug]
        for sub, fb in (("short", False), ("ig", True)):
            od = os.path.join(base, slug, sub)
            os.makedirs(od, exist_ok=True)
            for n in range(1, 5):
                slide(p, n, f"{od}/slide{n}.jpg", fb)
        pin(p, os.path.join(base, slug, "pin.png"))
        print("rendered", slug)
