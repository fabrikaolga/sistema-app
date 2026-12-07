const {chromium}=require('playwright');const {spawn}=require('child_process');
(async()=>{const br=await chromium.launch();const p=await br.newPage({viewport:{width:720,height:1280}});
await p.goto('file:///tmp/claude-0/s/348687101602/scratchpad/poster/index.html');await p.evaluate(()=>window.READY);await p.waitForTimeout(300);
const ff=spawn('ffmpeg',['-y','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-c:v','libx264','-pix_fmt','yuv420p','-crf','17','-preset','veryfast','intro.mp4'],{stdio:['pipe','ignore','ignore']});
for(let i=0;i<165;i++){await p.evaluate(t=>window.draw(t),i/30);const buf=await p.locator('#c').screenshot({type:'jpeg',quality:93});if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r));}
ff.stdin.end();await new Promise(r=>ff.on('close',r));await br.close();console.log('done')})();
