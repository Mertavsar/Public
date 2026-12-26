const {chromium}=require('playwright'),fs=require('fs');const D=__dirname;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});await p.addInitScript(()=>{window.__seed=3;window.__elle=true;window.__oto=false});
await p.goto('file://'+D+'/kay/normal.html');await p.waitForTimeout(300);await p.evaluate(()=>{window.__oto=true;__basla();__adim(6500);window.__oto=false;});
const k=D+'/kay/vur';fs.mkdirSync(k,{recursive:true});
for(let i=1;i<=330;i++){await p.evaluate(()=>{const {S,semsiye}=__g();if(S.mod==='oyun'){const o=S.k.filter(o=>o.teyze&&o.x-S.kam>80&&o.x-S.kam<1000)[0];if(o){const s=semsiye(o);S.b.hx=s.x2;S.b.hy=s.y2-(S.b.dok>0?260:0)}else{S.b.hx=420;S.b.hy=700}}__adim(1000/30)});fs.writeFileSync(`${k}/${String(i).padStart(4,'0')}.jpg`,await p.screenshot({type:'jpeg',quality:92}))}
console.log(JSON.stringify(await p.evaluate(()=>__olaylar.filter(x=>/vurul|bitti/.test(x.tip)).map(x=>[x.tip,Math.round((x.ms-6500)/1000*30)]))));await b.close()})();
