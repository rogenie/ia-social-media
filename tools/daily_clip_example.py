import sys, subprocess
sys.path.insert(0,"/home/user/ia-social-media/tools")
from overlay import hook, cap
H="POV: SI is here and there is no going back"
C=[(0.0,"In September, a US executive order"),(2.72,"made Super Intelligence the official federal term"),(5.5,"for what most of us still call AI."),(7.87,"So the real question isn't whether it's coming."),(11.13,"It's whether you'll use it well."),(12.64,"Start small. Ask it one clear question."),(16.2,"Check anything important against a real source."),(18.96,"Never hand it a password or your bank details."),(22.51,"Calm beats panic."),(24.18,"Free beginner guides: intelligentiaantiqua.com")]
END=28.6
hook(H,"hook.png")
src="/mnt/user-data/uploads/16916983-POV_-_SI_is_here_and_there_is_no_going_back.mov"
inputs=["-loop","1","-i","still.png","-i","vo.mp3","-loop","1","-i","hook.png"]
for i,(t,txt) in enumerate(C):
    cap(txt,f"c{i}.png"); inputs+=["-loop","1","-i",f"c{i}.png"]
f=("[0:v]scale=1440:1920,crop=1080:1920,eq=brightness=0.05:gamma=1.15:saturation=1.1,fps=30,trim=duration=%s,setpts=PTS-STARTPTS[bg];"%END)
f+="[bg][2:v]overlay=shortest=0[v0];"
prev="v0"
for i,(t,txt) in enumerate(C):
    e=C[i+1][0] if i+1<len(C) else END
    f+=f"[{prev}][{3+i}:v]overlay=enable='between(t,{t},{e})'[v{i+1}];"; prev=f"v{i+1}"
f+=f"[{prev}]format=yuv420p,trim=duration={END}[vout]"
cmd=["ffmpeg","-y","-loglevel","error"]+inputs+["-filter_complex",f,"-map","[vout]","-map","1:a","-c:v","libx264","-crf","20","-preset","medium","-c:a","aac","-b:a","160k","-t",str(END),"-movflags","+faststart","still.mp4"]
subprocess.run(cmd,check=True)
