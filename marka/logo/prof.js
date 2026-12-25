const {chromium}=require('playwright'),fs=require('fs');
const F=fs.readFileSync(__dirname+'/sora-latin-600-normal.woff2').toString('base64');
const star=(x,y,r,f)=>`<path fill="${f}" d="M${x} ${y-r}Q${x+r*.12} ${y-r*.12} ${x+r} ${y}Q${x+r*.12} ${y+r*.12} ${x} ${y+r}Q${x-r*.12} ${y+r*.12} ${x-r} ${y}Q${x-r*.12} ${y-r*.12} ${x} ${y-r}Z"/>`;
const S=(bg,b)=>`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 1080"><style>@font-face{font-family:Sora;src:url(data:font/woff2;base64,${F})}text{font-family:Sora;font-weight:600}</style><rect width="1080" height="1080" fill="${bg}"/>${b}</svg>`;
// ortak govdeli dp: ince halka, keskin uc
const dp=(a,b,c,w=58)=>{const r=150,x=515;return `<g fill="none" stroke-width="${w}"><circle cx="${x-r}" cy="600" r="${r}" stroke="${a}"/><circle cx="${x+r}" cy="420" r="${r}" stroke="${b}"/></g><rect x="${x-w/2}" y="190" width="${w}" height="700" fill="${c}"/>`};
const ai=(f,s=196)=>`<text x="594" y="${815}" font-size="${s}" letter-spacing="2" fill="${f}">AI</text>`;
const nv='#0f2747',gr='#2f9e58',bl='#2450a6',wh='#ffffff';
const V={
'dp-ai':S(wh,dp(gr,bl,nv)+ai(nv)),
'dp-ai-lacivert':S(nv,dp(wh,wh,wh)+ai('#5fd08a'))};
(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1080}});
for(const k in V){const n=k;fs.writeFileSync(n+'.svg',V[k]);await p.setContent(`<style>*{margin:0}svg{display:block;width:1080px}</style>`+V[k]);await p.evaluate(async()=>{const f=await document.fonts.load('600 100px Sora','AI');if(!f.length)throw 'font yok';await document.fonts.ready});await p.screenshot({path:n+'.png'})}
await p.setViewportSize({width:1300,height:460});await p.setContent('<body style="margin:0;background:#fff;display:flex;gap:24px;padding:24px">'+Object.keys(V).map(k=>'<div>'+[270,84,40].map(s=>`<div style="width:${s}px;height:${s}px;border-radius:50%;overflow:hidden;display:inline-block;margin:6px;box-shadow:0 0 0 1px #ccc">${V[k]}</div>`).join('')+'</div>').join(''));await p.evaluate(async()=>{const f=await document.fonts.load('600 100px Sora','AI');if(!f.length)throw 'font yok';await document.fonts.ready});await p.screenshot({path:process.argv[2]+'sheet.png'});await b.close()})();
