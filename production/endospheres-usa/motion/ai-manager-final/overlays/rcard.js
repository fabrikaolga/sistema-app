const {chromium}=require('playwright');const {spawn}=require('child_process');
(async()=>{const br=await chromium.launch();const p=await br.newPage({viewport:{width:720,height:1280}});p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto('file:///tmp/claude-0/s/348687101602/scratchpad/vf/card.html');
if(process.argv[2]){await p.evaluate(t=>window.draw(t),+process.argv[2]);await p.locator('#c').screenshot({path:'card.png'});await br.close();return}
const ff=spawn('ffmpeg',['-y','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-c:v','libx264','-pix_fmt','yuv420p','-crf','18','-preset','veryfast','card.mp4'],{stdio:['pipe','ignore','ignore']});
for(let i=0;i<19*30;i++){await p.evaluate(t=>window.draw(t),i/30);const b=await p.locator('#c').screenshot({type:'jpeg',quality:92});if(!ff.stdin.write(b))await new Promise(r=>ff.stdin.once('drain',r))}
ff.stdin.end();await new Promise(r=>ff.on('close',r));await br.close();console.log('ok')})();
