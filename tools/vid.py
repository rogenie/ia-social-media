import json,sys,subprocess,os
sys.path.insert(0,"/home/user/week")
from data import PACKS
J=json.load(open(sys.argv[1]))
print("all_completed",J.get("all_completed"),"fail",J.get("has_failures"))
media=J["media"]
for p in PACKS:
    full=" ".join(p["vo"])
    m=[x for x in media if x["prompt"].strip()==full.strip()]
    if not m: print("MISSING",p["slug"]); continue
    m=m[0]; od=f"/home/user/ia-social-media/2026-12/{p['slug']}"
    mp3=f"/home/user/week/{p['slug']}.mp3"
    subprocess.run(["curl","-s","-m","60","-o",mp3,m["url"]],check=True)
    words=[w for w in m["words"] if w["type"]=="word"]
    # slide start times from segment word counts
    T=[0.0]; n=0
    for seg in p["vo"][:-1]:
        n+=len(seg.split()); T.append(max(words[min(n,len(words)-1)]["start"]-0.15,T[-1]+0.8))
    END=words[-1]["end"]+1.2; T.append(END); X=0.4
    args=[];flt=""
    for i in range(7):
        d=T[i+1]-T[i]+X; fr=int(d*30)+2
        args+=["-i",f"{od}/slide{i+1}.png"]
        flt+=f"[{i}:v]scale=1188:2112,zoompan=z='min(zoom+0.0004,1.07)':d={fr}:x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':s=1080x1920:fps=30,format=yuv420p,setpts=PTS-STARTPTS[v{i}];"
    prev="v0"
    for i in range(1,7):
        flt+=f"[{prev}][v{i}]xfade=transition=fade:duration={X}:offset={T[i]:.2f}[x{i}];"; prev=f"x{i}"
    out=f"{od}/video.mp4"
    subprocess.run(["ffmpeg","-y","-loglevel","error",*args,"-i",mp3,"-filter_complex",flt.rstrip(";"),"-map",f"[{prev}]","-map","7:a","-c:v","libx264","-crf","26","-preset","medium","-maxrate","1500k","-bufsize","3000k","-c:a","aac","-b:a","128k","-t",f"{END:.2f}","-movflags","+faststart",out],check=True)
    print(p["slug"],round(END,1),os.path.getsize(out)//1024,"KB")
