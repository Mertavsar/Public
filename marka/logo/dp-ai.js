const {chromium}=require('playwright'),fs=require('fs');
const ink='#14161f',am='#ffb52e',cr='#fff6e3',gr='#1fae5b',bl='#2f5bff';
const star=(x,y,r,f)=>`<path fill="${f}" d="M${x} ${y-r}C${x+r*.13} ${y-r*.3} ${x+r*.3} ${y-r*.13} ${x+r} ${y}C${x+r*.3} ${y+r*.13} ${x+r*.13} ${y+r*.3} ${x} ${y+r}C${x-r*.13} ${y+r*.3} ${x-r*.3} ${y+r*.13} ${x-r} ${y}C${x-r*.3} ${y-r*.13} ${x-r*.13} ${y-r*.3} ${x} ${y-r}Z"/>`;
const dp=`<circle cx="372" cy="610" r="137" fill="none" stroke="${gr}" stroke-width="106"/><circle cx="708" cy="400" r="137" fill="none" stroke="${bl}" stroke-width="106"/><rect x="487" y="180" width="106" height="720" rx="53" fill="${ink}"/>`;
const ai=(c,w)=>`<g fill="none" stroke="${c}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round"><path d="M662 830L735 660L808 830M694 780H776"/><path d="M892 660V830"/></g>`;
const S=b=>`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 1080"><rect width="1080" height="1080" fill="${cr}"/>${b}</svg>`;
const g=(x,s=.96)=>`<g transform="translate(${540-540*s-8} ${540-540*s}) scale(${s})">${x}</g>`;
const V={'dp-ai':S(g(dp+ai(ink,56)+star(352,300,104,am)))};
(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1080}});
for(const k in V){fs.writeFileSync(k+'.svg',V[k]);await p.setContent(`<style>*{margin:0}svg{display:block;width:1080px}</style>`+V[k]);await p.screenshot({path:k+'.png'})}
await p.setViewportSize({width:1100,height:520});await p.setContent('<body style="margin:0;background:#fff;display:flex;gap:30px;padding:30px">'+Object.keys(V).map(k=>'<div>'+[300,84,40].map(s=>`<div style="width:${s}px;height:${s}px;border-radius:50%;overflow:hidden;display:inline-block;margin:6px;box-shadow:0 0 0 1px #ccc">${V[k]}</div>`).join('')+'</div>').join(''));await p.screenshot({path:process.argv[2]});await b.close()})();
