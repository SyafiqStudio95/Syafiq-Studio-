// node thumbnail/make.cjs : builds the vertical cover (1080x1920)
const {chromium}=require('playwright'),path=require('path'),fs=require('fs');const D=__dirname,F='file://'+path.join(D,'../assets/fonts/');
const face=(n,f,w,r)=>`@font-face{font-family:${n};src:url(${F}${f}.woff2);font-weight:${w};${r?'unicode-range:U+0100-02BA':''}}`;
const T={A:['_152655.jpg','50% 58%','top:170px'],B:['_152139.jpg','50% 40%','top:170px']};
(async()=>{const b=await chromium.launch({args:['--allow-file-access-from-files']});for(const k in T){const[p,pos,top]=T[k];const h=path.join(D,`_${k}.html`);
fs.writeFileSync(h,`<meta charset=utf-8><style>${face('G','EBGaramond-700',700)}${face('G','EBGaramondExt-700',700,1)}${face('I','Inter-700',700)}${face('I','InterExt-700',700,1)}
*{margin:0;box-sizing:border-box}body{width:1080px;height:1920px;overflow:hidden;position:relative;color:#f6ecd6;text-align:center}
.bg{position:absolute;inset:0;background:url(${p}) ${pos}/cover}
.sh{position:absolute;inset:0;background:linear-gradient(180deg,rgba(6,12,15,.8),rgba(6,12,15,.5) 32%,rgba(6,12,15,0) 48%,rgba(6,12,15,0) 74%,rgba(6,12,15,.85))}
.t{position:absolute;left:60px;right:60px;${k=='A'?'top:200px':'top:200px'}}
.k{font:700 50px/1 I;letter-spacing:.2em;text-shadow:0 3px 18px #000}
h1{font:700 218px/.95 G;color:#f0c063;letter-spacing:-.025em;margin:26px 0 20px;text-shadow:0 8px 40px rgba(0,0,0,.75)}
.s{font:700 76px/1.05 G;text-shadow:0 4px 24px #000}
.f{position:absolute;left:0;right:0;top:715px}.f span{display:inline-block;background:#f0c063;color:#0b1418;font:700 42px/1 I;padding:20px 36px;border-radius:99px;box-shadow:0 14px 40px rgba(0,0,0,.5)}
</style><div class=bg></div><div class=sh></div><div class=t><div class=k>KOTA PURBA</div><h1>Sagalassos</h1><div class=s>tersembunyi di Türkiye</div></div><div class=f><span>Ağlasun, Burdur</span></div>`);
const g=await b.newPage({viewport:{width:1080,height:1920}});await g.goto('file://'+h);await g.evaluate(()=>document.fonts.ready);await g.waitForTimeout(400);
console.log(k,await g.evaluate(()=>{const r=document.createRange();r.selectNodeContents(document.querySelector('h1'));return r.getBoundingClientRect().width}));
await g.screenshot({path:path.join(D,`thumbnail-${k}.jpg`),type:'jpeg',quality:93})}await b.close()})()
