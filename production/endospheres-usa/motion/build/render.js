const {chromium}=require('playwright');const {spawn}=require('child_process');
const [a,b,out]=[+process.argv[2],+process.argv[3],process.argv[4]];
(async()=>{
const br=await chromium.launch();const p=await br.newPage({viewport:{width:1080,height:1920}});
await p.goto('file:///home/user/sistema-app/production/endospheres-usa/motion/agent-review2.html');await p.evaluate(()=>window.READY);await p.waitForTimeout(300);
const ff=spawn('ffmpeg',['-y','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-c:v','libx264','-pix_fmt','yuv420p','-crf','18','-preset','veryfast',out],{stdio:['pipe','ignore','ignore']});
for(let i=a;i<b;i++){await p.evaluate(t=>window.draw(t),i/30);const buf=await p.locator('#c').screenshot({type:'jpeg',quality:92});if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r));}
ff.stdin.end();await new Promise(r=>ff.on('close',r));await br.close();console.log('done',out);})();
