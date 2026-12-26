// node kayit.js oyun <seed> <sn> <cikti klasoru> [hiz]  |  node kayit.js site a|b2 <klasor>
const {chromium}=require('playwright'),fs=require('fs');const D=__dirname;
(async()=>{const[m,x,y,z]=process.argv.slice(2);const b=await chromium.launch();
const ad=(k,i)=>`${k}/${String(i).padStart(4,'0')}.jpg`;
if(m==='oyun'){const p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.log('HATA',e.message));
 await p.addInitScript(s=>{window.__seed=s;window.__elle=true;window.__oto=true},+x);await p.goto('file://'+D+'/oyun/index.html');await p.waitForTimeout(400);
 fs.mkdirSync(z,{recursive:true});const n=Math.round(+y*30);
 for(let i=1;i<=n;i++){await p.evaluate(()=>__adim(1000/30));fs.writeFileSync(ad(z,i),await p.screenshot({type:'jpeg',quality:92}))}
 fs.writeFileSync(z+'/olay.json',JSON.stringify(await p.evaluate(()=>({o:__olaylar,d:__durum()}))));console.log(JSON.stringify(await p.evaluate(()=>__durum())))}
else{const p=await b.newPage({viewport:{width:400,height:711},deviceScaleFactor:2.7});const c=await p.context().newCDPSession(p);
 await p.goto('file://'+D+'/site/'+x+'.html');await p.waitForTimeout(1200);
 const adim=ms=>new Promise(o=>{c.once('Emulation.virtualTimeBudgetExpired',o);c.send('Emulation.setVirtualTimePolicy',{policy:'advance',budget:ms})});
 await c.send('Emulation.setVirtualTimePolicy',{policy:'pause'});fs.mkdirSync(y,{recursive:true});let i=0;
 const cek=async()=>{await adim(1000/30);const r=await c.send('Page.captureScreenshot',{format:'jpeg',quality:92});fs.writeFileSync(ad(y,++i),Buffer.from(r.data,'base64'))};
 const kaydir=async(a,h,n)=>{for(let k=1;k<=n;k++){const u=k/n,e=u*u*(3-2*u);await p.evaluate(v=>scrollTo({top:v,behavior:'instant'}),a+(h-a)*e);await cek()}};
 if(x==='a'){for(let k=0;k<12;k++)await cek();await kaydir(0,650,28);await kaydir(650,1500,30);await kaydir(1500,3000,40)}
 else{for(let k=0;k<30;k++)await cek();console.log('cek',i);await p.evaluate(()=>document.querySelector('#ac').click());for(let k=0;k<75;k++)await cek();console.log('acildi',i,await p.evaluate(()=>scrollY));await kaydir(await p.evaluate(()=>scrollY),650,26);for(let k=0;k<8;k++)await cek();await kaydir(650,1560,34);
  await p.evaluate(()=>{const e=document.querySelector('#not');e.value='';e.dispatchEvent(new Event('input',{bubbles:true}))});console.log('yazi',i);const s='Canım annem';for(let k=1;k<=s.length;k++){await p.evaluate(v=>{const e=document.querySelector('#not');e.value=v;e.dispatchEvent(new Event('input',{bubbles:true}))},s.slice(0,k));await cek();await cek();await cek()}for(let k=0;k<20;k++)await cek()}
 console.log(x,i)}
await b.close()})().catch(e=>{console.error(e);process.exit(1)});
