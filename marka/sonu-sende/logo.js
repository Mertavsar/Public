// node logo.js [onizleme.png] -> profil.png (1080), yazili-logo.png (saydam), svg'ler
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');process.chdir(__dirname);
const F=path.resolve('../videolar/seri/ortak/font/inter-tight-latin-wght-normal.woff2');
const font=`@font-face{font-family:IT;font-weight:100 900;src:url(data:font/woff2;base64,${fs.readFileSync(F).toString('base64')})}`;
const Y='#ffc53d',W='#f6f3ee',K='#0b0c10';
// tek oynat isareti, iki son: alt yari ileri kayar
const im=k=>`<g stroke-linejoin="round" stroke-width="40"><path d="M0 0V244H404Z" fill="${W}" stroke="${W}"/><path d="M${k} 572V328H${404+k}Z" fill="${Y}" stroke="${Y}"/></g>`;
const pr=k=>`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 1080"><rect width="1080" height="1080" fill="${K}"/><g transform="translate(${372-k/2} 254)">${im(k)}</g></svg>`;
const S={duz:pr(0),kayik:pr(84)};
(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1080}});
const set=async h=>{await p.setContent(`<style>${font}*{margin:0}svg{display:block}</style>${h}`);await p.evaluate(()=>document.fonts.ready)};
const SEC='kayik';fs.writeFileSync('profil.svg',S[SEC]);await set(S[SEC]);await p.screenshot({path:'profil.png'});
const yazi=`<div style="display:flex;align-items:center;gap:56px;width:1600px;height:480px;justify-content:center"><svg width="300" viewBox="-24 -24 536 620">${im(84)}</svg><div style="font:650 206px/.92 IT;letter-spacing:-.022em;color:${W}">sonu<br>sende</div></div>`;
await p.setViewportSize({width:1600,height:480});await set(yazi);await p.screenshot({path:'yazili-logo.png',omitBackground:true});
if(process.argv[2]){await p.setViewportSize({width:1500,height:1200});await set(`<body style="background:#fff"><div style="display:flex;gap:50px;padding:40px">${Object.values(S).map(s=>`<div style="width:680px;display:flex;flex-wrap:wrap;gap:24px;align-items:center">${[420,110,44].map(w=>s.replace('<svg','<svg style="border-radius:50%" width="'+w+'"')).join('')}</div>`).join('')}</div><div style="background:${K};width:1500px;display:flex;justify-content:center">${yazi}</div>`);await p.screenshot({path:process.argv[2]})}
await b.close()})();
