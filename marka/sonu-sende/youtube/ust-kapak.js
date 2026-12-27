// node ust-kapak.js <zemin.jpg> [onizleme.png] -> ust-kapak.jpg (2560x1440). Yazi her ekranda gorunen ortadaki 1235x338 alanda.
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const b=f=>fs.readFileSync(f).toString('base64'),F=path.resolve(__dirname,'../../videolar/seri/ortak/font');
const font=['latin','latin-ext'].map((n,i)=>`@font-face{font-family:IT${i};font-weight:100 900;src:url(data:font/woff2;base64,${b(`${F}/inter-tight-${n}-wght-normal.woff2`)})}`).join('');
const Y='#ffc53d',W='#f6f3ee',K='#0b0c10';
const ST=[[11,12,16],[58,42,16],[158,112,28],[255,197,61],[255,214,120],[246,243,238]],t=i=>ST.map(s=>(s[i]/255).toFixed(3)).join(' ');
const html=`<style>${font}*{margin:0;box-sizing:border-box}body{width:2560px;height:1440px;background:${K};overflow:hidden;position:relative;font-family:IT0,IT1;color:${W}}
img{position:absolute;inset:0;width:2560px;height:1440px;filter:brightness(1.12) url(#d)}
.g{position:absolute;inset:0;background:radial-gradient(ellipse 560px 250px at 50% 50%,#0b0c10b0 40%,#0b0c1000 100%)}
.o{position:absolute;left:0;right:0;top:551px;height:338px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:34px}
.l{display:flex;align-items:center;gap:42px;font-size:142px;font-weight:650;line-height:.9;letter-spacing:-.022em}
.a{font-size:56px;font-weight:600;letter-spacing:-.012em;line-height:1}.a b{color:${Y};font-weight:600}</style>
<svg width="0" height="0" style="position:absolute"><filter id="d" color-interpolation-filters="sRGB"><feColorMatrix type="matrix" values=".3 .59 .11 0 0 .3 .59 .11 0 0 .3 .59 .11 0 0 0 0 0 1 0"/><feComponentTransfer><feFuncR type="table" tableValues="${t(0)}"/><feFuncG type="table" tableValues="${t(1)}"/><feFuncB type="table" tableValues="${t(2)}"/></feComponentTransfer></filter></svg>
<img src="data:image/jpeg;base64,${b(process.argv[2])}"><div class="g"></div>
<div class="o"><div class="l"><svg width="196" viewBox="-24 -24 536 620"><g stroke-linejoin="round" stroke-width="40"><path d="M0 0V244H404Z" fill="${W}" stroke="${W}"/><path d="M84 572V328H488Z" fill="${Y}" stroke="${Y}"/></g></svg><div>sonu<br>sende</div></div><div class="a">Mini diziler. <b>Sonunu sen seç.</b></div></div>`;
(async()=>{const br=await chromium.launch(),p=await br.newPage({viewport:{width:2560,height:1440}});await p.setContent(html);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(200);
const o=__dirname+'/ust-kapak.jpg';await p.screenshot({path:o,type:'jpeg',quality:93});
if(process.argv[3]){const c=b(o),k=(ad,w,h,g)=>`<p>${ad}</p><div style="width:${g}px;height:${g*h/w}px;overflow:hidden;position:relative"><img src="data:image/jpeg;base64,${c}" style="position:absolute;width:${2560*g/w}px;left:${-(2560-w)/2*g/w}px;top:${-(1440-h)/2*g/w}px"></div>`;
await p.setViewportSize({width:1400,height:1240});await p.setContent(`<body style="margin:20px;font:18px sans-serif;background:#fff">${k('Bilgisayar',2560,423,1360)}${k('Tablet',1855,423,820)}${k('Telefon',1546,423,390)}${k('En dar',1235,338,390)}${k('TV',2560,1440,600)}`);await p.screenshot({path:process.argv[3],fullPage:true})}
await br.close()})();
