const {chromium}=require('playwright'),fs=require('fs');
const star=(x,y,r,f)=>`<path fill="${f}" d="M${x} ${y-r}C${x+r*.13} ${y-r*.3} ${x+r*.3} ${y-r*.13} ${x+r} ${y}C${x+r*.3} ${y+r*.13} ${x+r*.13} ${y+r*.3} ${x} ${y+r}C${x-r*.13} ${y+r*.3} ${x-r*.3} ${y+r*.13} ${x-r} ${y}C${x-r*.3} ${y-r*.13} ${x-r*.13} ${y-r*.3} ${x} ${y-r}Z"/>`;
const D=f=>`<path fill="${f}" stroke="${f}" stroke-width="90" stroke-linejoin="round" d="M310 285H505A255 255 0 0 1 505 795H310Z"/>`;
const S=(bg,b)=>`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 1080"><rect width="1080" height="1080" fill="${bg}"/>${b}</svg>`;
const ink='#14161f',am='#ffb52e',cr='#fff6e3',gr='#1fae5b',bl='#2f5bff';
const dp=(a,b,c)=>`<circle cx="372" cy="625" r="137" fill="none" stroke="${a}" stroke-width="106"/><circle cx="708" cy="455" r="137" fill="none" stroke="${b}" stroke-width="106"/><rect x="487" y="215" width="106" height="650" rx="53" fill="${c}"/>`;
const V={
'a-yildiz':S(am,D(ink)+star(500,540,205,cr)),
'b-yuz':S(bl,D(cr)+`<rect x="420" y="415" width="74" height="170" rx="37" fill="${ink}"/><rect x="590" y="415" width="74" height="170" rx="37" fill="${ink}"/><path d="M455 665Q542 745 629 665" fill="none" stroke="${ink}" stroke-width="42" stroke-linecap="round"/>`),
'c-dp':S(cr,dp(gr,bl,ink))};
(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1080}});
for(const k in V){fs.writeFileSync(k+'.svg',V[k]);await p.setContent(`<style>*{margin:0}svg{display:block;width:1080px}</style>`+V[k]);await p.screenshot({path:k+'.png'})}
await p.setViewportSize({width:1240,height:460});await p.setContent('<body style="margin:0;background:#fff;display:flex;gap:30px;padding:30px">'+Object.keys(V).map(k=>'<div>'+[260,84,40].map(s=>`<div style="width:${s}px;height:${s}px;border-radius:50%;overflow:hidden;display:inline-block;margin:6px">${V[k]}</div>`).join('')+'</div>').join(''));await p.screenshot({path:process.argv[2]});await b.close()})();
