const {chromium}=require('playwright');const {spawn}=require('child_process');
const [sc,dur]=[process.argv[2],parseFloat(process.argv[3])];
(async()=>{const br=await chromium.launch();const p=await br.newPage({viewport:{width:720,height:400}});
p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto('file:///tmp/claude-0/s/348687101602/scratchpad/ov/ov.html');await p.evaluate(()=>window.READY);
if(process.argv[4]){for(const t of process.argv[4].split(',')){await p.evaluate(([t,sc,d])=>window.draw(t,sc,d),[+t,sc,dur]);await p.locator('#c').screenshot({path:`ov/${sc}_${t}.png`,omitBackground:true})}await br.close();return}
const ff=spawn('ffmpeg',['-y','-f','image2pipe','-framerate','30','-c:v','png','-i','-','-c:v','qtrle',`ov/${sc}.mov`],{stdio:['pipe','ignore','ignore']});
const n=Math.round(dur*30);for(let i=0;i<n;i++){await p.evaluate(([t,sc,d])=>window.draw(t,sc,d),[i/30,sc,dur]);const buf=await p.locator('#c').screenshot({type:'png',omitBackground:true});if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r));}
ff.stdin.end();await new Promise(r=>ff.on('close',r));await br.close();console.log(sc,'done')})();
