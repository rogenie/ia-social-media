# Silent YouTube Short from a carousel's 9:16 slides (no voiceover, no AI audio).
# python3 tools/short.py <slug> [<slug> ...]  -> YYYY-MM/<slug>/yt-short.mp4
# Uses <slug>/short/slide*.jpg (5-slide carousels), else <slug>/slide*.jpg.
import glob, os, subprocess, sys

BASE = os.path.join(os.path.dirname(__file__), "..", "2026-12")
HOLD, FADE = 3.2, 0.4  # seconds per slide, crossfade


def build(slug, base=BASE):
    d = os.path.join(base, slug)
    slides = sorted(glob.glob(f"{d}/short/slide*.jpg")) or sorted(glob.glob(f"{d}/slide[0-9].jpg"))
    if not slides:
        sys.exit(f"no slides for {slug}")
    n = len(slides)
    args, flt = [], ""
    for i, s in enumerate(slides):
        args += ["-loop", "1", "-t", f"{HOLD + FADE:.2f}", "-i", s]
        flt += f"[{i}:v]scale=1080:1920,setsar=1,fps=30,format=yuv420p[v{i}];"
    prev = "v0"
    for i in range(1, n):
        flt += f"[{prev}][v{i}]xfade=transition=fade:duration={FADE}:offset={i * HOLD:.2f}[x{i}];"
        prev = f"x{i}"
    total = n * HOLD + FADE
    out = f"{d}/yt-short.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *args,
                    "-f", "lavfi", "-t", f"{total:.2f}", "-i", "anullsrc=r=44100:cl=stereo",
                    "-filter_complex", flt.rstrip(";"), "-map", f"[{prev}]", "-map", f"{n}:a",
                    "-c:v", "libx264", "-crf", "26", "-preset", "medium", "-maxrate", "1500k", "-bufsize", "3000k",
                    "-c:a", "aac", "-b:a", "64k", "-t", f"{total:.2f}", "-movflags", "+faststart", out], check=True)
    print(slug, f"{total:.1f}s", os.path.getsize(out) // 1024, "KB")


if __name__ == "__main__":
    for s in sys.argv[1:]:
        build(s)
