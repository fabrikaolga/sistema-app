const {chromium}=require('playwright');const {spawn}=require('child_process');
(async()=>{const dur=+process.argv[2]||42,out=process.argv[3]||'silent.mp4',fps=30;
const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+process.cwd()+'/v.html');await p.waitForTimeout(500);
const ff=spawn('ffmpeg',['-y','-f','image2pipe','-framerate',String(fps),'-i','-','-c:v','libx264','-crf','18','-preset','veryfast','-pix_fmt','yuv420p',out],{stdio:['pipe','inherit','inherit']});
const n=Math.round(dur*fps);for(let i=0;i<n;i++){await p.evaluate(t=>draw(t),i/fps);const buf=await p.screenshot({type:'jpeg',quality:92});if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r))}
ff.stdin.end();await new Promise(r=>ff.on('close',r));await b.close()})();
