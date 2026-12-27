// Butun dizilerin kapak kalibi: node kapak.js <bolum>/kapak.json [onizleme.png]
// kapak.json: gorsel, yakin (buyutme), x, y (kaydirma px), ton (parlaklik), baslik, alt, dizi, bolum. Cikti: ayni klasorde kapak.jpg
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const J=path.resolve(process.argv[2]),D=path.dirname(J),k=JSON.parse(fs.readFileSync(J));
const b=(f)=>fs.readFileSync(f).toString('base64'),F=path.resolve(__dirname,'../videolar/seri/ortak/font');
const f=['latin','latin-ext'].map(n=>`${F}/inter-tight-${n}-wght-normal.woff2`).filter(fs.existsSync);
const font=f.map((x,i)=>`@font-face{font-family:IT${i};font-weight:100 900;src:url(data:font/woff2;base64,${b(x)})}`).join('');
const Y='#ffc53d',W='#f6f3ee',K='#0b0c10';
// gorsel yalniz logo renklerine cekilir: siyah -> sari -> kirik beyaz
const ST=[[11,12,16],[58,42,16],[158,112,28],[255,197,61],[255,214,120],[246,243,238]],t=i=>ST.map(s=>(s[i]/255).toFixed(3)).join(' ');
const im=`<svg width="78" viewBox="-24 -24 536 620"><g stroke-linejoin="round" stroke-width="40"><path d="M0 0V244H404Z" fill="${W}" stroke="${W}"/><path d="M84 572V328H488Z" fill="${Y}" stroke="${Y}"/></g></svg>`;
const html=`<style>${font}*{margin:0;box-sizing:border-box}body{width:1080px;height:1920px;background:${K};overflow:hidden;position:relative;font-family:${f.map((_,i)=>'IT'+i).join(',')};color:${W}}
img{position:absolute;left:0;top:0;width:1080px;height:1920px;object-fit:cover;transform:translate(${k.x||0}px,${k.y||0}px) scale(${k.yakin||1});filter:brightness(${k.ton||1}) url(#d)}
.g{position:absolute;inset:0;background:linear-gradient(180deg,${K} 0,#0b0c1000 20%,#0b0c1000 52%,#0b0c10d8 66%,${K} 82%)}
.y{position:absolute;left:96px;right:96px;top:${k.ust||1130}px}
h1{font-size:${k.punto||172}px;font-weight:750;line-height:.94;letter-spacing:-.022em}
h2{font-size:${k.puntoAlt||80}px;font-weight:650;line-height:1.05;letter-spacing:-.025em;color:${Y};margin-top:26px}
.m{display:flex;align-items:center;gap:26px;margin-top:58px;font-size:46px;font-weight:600;letter-spacing:-.01em;line-height:1.12}.m span{display:block;color:#f6f3eeb0;font-weight:500}</style>
<svg width="0" height="0" style="position:absolute"><filter id="d" color-interpolation-filters="sRGB"><feColorMatrix type="matrix" values=".3 .59 .11 0 0 .3 .59 .11 0 0 .3 .59 .11 0 0 0 0 0 1 0"/><feComponentTransfer><feFuncR type="table" tableValues="${t(0)}"/><feFuncG type="table" tableValues="${t(1)}"/><feFuncB type="table" tableValues="${t(2)}"/></feComponentTransfer></filter></svg>
<img src="data:image/jpeg;base64,${b(path.join(D,k.gorsel))}"><div class="g"></div>
<div class="y"><h1>${k.baslik}</h1><h2>${k.alt}</h2><div class="m">${im}<div>${k.dizi}<span>${k.bolum}</span></div></div></div>`;
(async()=>{const br=await chromium.launch(),p=await br.newPage({viewport:{width:1080,height:1920}});await p.setContent(html);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(200);
await p.screenshot({path:D+'/kapak.jpg',type:'jpeg',quality:94});
if(process.argv[3]){const c=b(D+'/kapak.jpg'),l=b(__dirname+'/profil.png');await p.setViewportSize({width:1000,height:760});await p.setContent(`<body style="margin:0;background:#fff;display:flex;gap:30px;padding:30px;align-items:flex-start"><img height="700" src="data:image/jpeg;base64,${c}"><img src="data:image/jpeg;base64,${c}" style="width:270px;height:360px;object-fit:cover"><img width="150" style="border-radius:50%" src="data:image/png;base64,${l}">`);await p.screenshot({path:process.argv[3]})}
await br.close()})();
