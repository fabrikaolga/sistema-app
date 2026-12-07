import subprocess
cards=[('c09',2.0,6.0,720,545),('c14',21.0,25.0,440,545),('c13',72.3,76.0,720,555),('c05',81.0,85.5,620,550)]
IN='/root/.claude/uploads/5e9f2c9a-1e3a-531a-9f68-34d6030d7e5c/352b46e7-FINAL_AI_MANAGER_ENGLISH_SUBS_2026.mp4'
args=['ffmpeg','-y','-loglevel','error','-i',IN]
for c in cards: args+=['-loop','1','-framerate','30','-t','96','-i',f'docimg/{c[0]}.png']
OV=[('money',35.6,8,'ov/ov/money.mov'),('tired',8.2,3.2,'ov/ov/tired.mov'),('tired',25.2,3.2,'ov/ov/tired.mov'),('hub',46.0,8.5,'ov/ov/hub.mov'),('strip_exp',12.2,4.2,'ov/ov/strip_exp.mov'),('strip_t247',28.6,3.0,'ov/ov/strip_t247.mov'),('strip_x10',43.7,2.1,'ov/ov/strip_x10.mov'),('strip_ret',76.2,4.6,'ov/ov/strip_ret.mov')]
for o in OV: args+=['-i',o[3]]
f=[];last='[0:v]'
for i,(n,s,e,w,y) in enumerate(cards):
    f.append(f"[{i+1}:v]scale={w}:-1,format=rgba,fade=t=in:st={s}:d=0.35:alpha=1,fade=t=out:st={e-.35:.2f}:d=0.3:alpha=1[k{i}]")
    f.append(f"{last}[k{i}]overlay=x=(W-w)/2:y={y}+max(0\\,{s+.4:.2f}-t)*120:enable=between(t\\,{s}\\,{e})[v{i}]")
    last=f'[v{i}]'
n0=len(cards)+1
for j,(nm,st,d,fn) in enumerate(OV):
    f.append(f"[{n0+j}:v]setpts=PTS+{st}/TB,format=rgba[o{j}]")
    f.append(f"{last}[o{j}]overlay=x=0:y=540:enable=between(t\\,{st}\\,{st+d})[w{j}]")
    last=f'[w{j}]'
fc=';'.join(f)
open('fc.txt','w').write(fc)
args+=['-filter_complex_script','fc.txt','-map',last,'-map','0:a','-c:v','libx264','-crf','18','-preset','veryfast','-pix_fmt','yuv420p','-r','30','-c:a','copy','-t','94.93','mid.mp4']
r=subprocess.run(args,capture_output=True,text=True);print(r.stderr[-600:])
