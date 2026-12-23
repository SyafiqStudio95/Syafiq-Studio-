// node art/render.cjs  -> assets/video/a9.mp4 (sofa) and a10.mp4 (tea close-up), 30 fps
const {chromium}=require('playwright'),{spawn}=require('child_process'),path=require('path');
(async()=>{const b=await chromium.launch();await Promise.all([['sofa','a9',5],['teh','a10',2.6]].map(async([shot,out,sec])=>{
 const p=await b.newPage({viewport:{width:1080,height:1920}});await p.goto('file://'+path.join(__dirname,'cuti.html'));await p.evaluate(()=>document.fonts.ready);
 const f=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-crf','16','-g','30','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709',path.join(__dirname,'../assets/video/'+out+'.mp4')],{stdio:['pipe','inherit','inherit']});
 for(let i=0;i<sec*30;i++){await p.evaluate(([t,s])=>at(t,s),[i/30,shot]);const j=await p.screenshot({type:'jpeg',quality:95});if(!f.stdin.write(j))await new Promise(r=>f.stdin.once('drain',r))}
 f.stdin.end();await new Promise(r=>f.on('close',r))}));await b.close()})()
