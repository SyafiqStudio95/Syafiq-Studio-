// node art/render.cjs [shot...]  -> assets/video/a9.mp4 (dekat), a10.mp4 (debar), a11.mp4 (lega), a12.mp4 (pandang), a13.mp4 (sorak), 30 fps
const {chromium}=require('playwright'),{spawn}=require('child_process'),path=require('path');
const ALL=[['dekat','a9',3.2],['debar','a10',5.6],['lega','a11',2.6],['pandang','a12',3.2],['sorak','a13',4.6]],pick=process.argv.slice(2);
(async()=>{const b=await chromium.launch();await Promise.all(ALL.filter(a=>!pick.length||pick.includes(a[0])).map(async([shot,out,sec])=>{
 const p=await b.newPage({viewport:{width:1080,height:1920}});await p.goto('file://'+path.join(__dirname,'murid.html'));await p.evaluate(()=>document.fonts.load('80px P'));await p.evaluate(()=>document.fonts.ready);
 const f=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-crf','16','-g','30','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709',path.join(__dirname,'../assets/video/'+out+'.mp4')],{stdio:['pipe','inherit','inherit']});
 for(let i=0;i<Math.round(sec*30);i++){await p.evaluate(([t,s])=>at(t,s),[i/30,shot]);const j=await p.screenshot({type:'jpeg',quality:95});if(!f.stdin.write(j))await new Promise(r=>f.stdin.once('drain',r))}
 f.stdin.end();await new Promise(r=>f.on('close',r))}));await b.close()})()
