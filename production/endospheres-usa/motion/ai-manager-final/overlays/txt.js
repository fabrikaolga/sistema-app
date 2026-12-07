const {chromium}=require('playwright');const {spawn}=require('child_process');
const [sc,dur,still]=[process.argv[2],+process.argv[3],process.argv[4]];
(async()=>{const br=await chromium.launch();const p=await br.newPage({viewport:{width:720,height:1280}});p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto('file:///tmp/claude-0/s/348687101602/scratchpad/txt.html');await p.evaluate(()=>window.READY);
if(still){for(const t of still.split(',')){await p.evaluate(([s,t])=>window.draw(s,t),[sc,+t]);await p.locator('#c').screenshot({path:`txt_${sc}_${t}.png`,omitBackground:true})}await br.close();return}
const ff=spawn('ffmpeg',['-y','-f','image2pipe','-framerate','30','-c:v','png','-i','-','-c:v','qtrle',`txt_${sc}.mov`],{stdio:['pipe','ignore','ignore']});
for(let i=0;i<Math.round(dur*30);i++){await p.evaluate(([s,t])=>window.draw(s,t),[sc,i/30]);const b=await p.locator('#c').screenshot({type:'png',omitBackground:true});if(!ff.stdin.write(b))await new Promise(r=>ff.stdin.once('drain',r))}
ff.stdin.end();await new Promise(r=>ff.on('close',r));await br.close();console.log(sc,'ok')})();
