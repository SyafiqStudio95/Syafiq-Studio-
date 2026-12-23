// node thumb/render.cjs : illustration stills, then the three thumbnails
const {chromium}=require('playwright'),path=require('path'),D=__dirname;
(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+path.join(D,'../art/murid.html'));await p.evaluate(()=>document.fonts.load('80px P'));
// close-ups: [file, pupil, mood, wall warmth, zoom, look up]
for(const [f,i,m,k,z,u] of [['sedih',0,0,0,2.2,0],['lega',0,1,1,2.2,0]]){await p.evaluate(([i,m,k,z,u])=>{const c=document.getElementById('cam');c.innerHTML=wall(k)+pupil(i,.3,m,0,u);c.setAttribute('transform',`translate(540 960) scale(${z}) translate(${-X[i]} -955)`)},[i,m,k,z,u]);await p.screenshot({path:path.join(D,f+'.jpg'),type:'jpeg',quality:94})}
await p.evaluate(()=>at(1.6,'sorak'));await p.screenshot({path:path.join(D,'sorak.jpg'),type:'jpeg',quality:94});
for(const v of ['','-B','-C']){await p.goto('file://'+path.join(D,'thumb'+v+'.html'));await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:path.join(D,'../set-keceriaan-kelas-2027-v20-thumb'+v+'.jpg'),type:'jpeg',quality:93})}
await b.close()})()
