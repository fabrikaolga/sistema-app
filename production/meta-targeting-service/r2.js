const {chromium}=require('playwright');const {spawn}=require('child_process');
(async()=>{const dur=+process.argv[2]||36.4,out=process.argv[3]||'silent2.mp4',fps=30;
const b=await chromium.launch({args:['--allow-file-access-from-files']});const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+process.cwd()+'/v2.html');await p.waitForFunction(()=>window.ready&&window.ready(),null,{timeout:30000});await p.waitForTimeout(300);
if(process.argv[4]){for(const t of process.argv[4].split(',')){await p.evaluate(t=>draw(t),+t);await p.screenshot({path:'fr_'+t+'.png'})}await b.close();return}
const ff=spawn('ffmpeg',['-y','-f','image2pipe','-framerate',String(fps),'-i','-','-c:v','libx264','-crf','17','-preset','veryfast','-pix_fmt','yuv420p',out],{stdio:['pipe','inherit','inherit']});
const n=Math.round(dur*fps);for(let i=0;i<n;i++){await p.evaluate(t=>draw(t),i/fps);const buf=await p.screenshot({type:'jpeg',quality:92});if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r))}
ff.stdin.end();await new Promise(r=>ff.on('close',r));await b.close()})();
