const {chromium}=require('playwright'),fs=require('fs');const D=__dirname;
(async()=>{const b=await chromium.launch();fs.mkdirSync(D+'/kay/yazi',{recursive:true});
let p=await b.newPage({viewport:{width:400,height:711},deviceScaleFactor:2.7});await p.goto('file://'+D+'/site/a.html');await p.waitForTimeout(1200);await p.screenshot({path:D+'/kay/a-tam.jpg',type:'jpeg',quality:92,fullPage:true});
p=await b.newPage({viewport:{width:400,height:711},deviceScaleFactor:2.7});await p.goto('file://'+D+'/site/b2.html');await p.waitForTimeout(1200);await p.evaluate(()=>document.querySelector('#ac').click());await p.waitForTimeout(3000);
await p.screenshot({path:D+'/kay/b-tam.jpg',type:'jpeg',quality:92,fullPage:true});
await p.evaluate(()=>document.querySelector('#not').scrollIntoView({block:'end',behavior:'instant'}));await p.waitForTimeout(500);console.log('y',await p.evaluate(()=>scrollY));
const s='Canım annem';for(let k=0;k<=s.length;k++){await p.evaluate(v=>{const e=document.querySelector('#not');e.value=v;e.dispatchEvent(new Event('input',{bubbles:true}))},s.slice(0,k));await p.waitForTimeout(150);await p.screenshot({path:`${D}/kay/yazi/${String(k+1).padStart(4,'0')}.jpg`,type:'jpeg',quality:92})}
await b.close()})();
