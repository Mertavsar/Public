// yanma ve hizli marti
const {chromium}=require('playwright'),fs=require('fs');const D=__dirname;
const ad=(k,i)=>`${k}/${String(i).padStart(4,'0')}.jpg`;
(async()=>{const b=await chromium.launch();const h=fs.readFileSync(D+'/oyun/index.html','utf8');
const e='S.hiz=310+Math.min(270,S.mt*3.2)';if(!h.includes(e))throw 1;fs.writeFileSync(D+'/kay/hizli.html',h.replace(e,'S.hiz=700+Math.min(270,S.mt*3.2)'));fs.writeFileSync(D+'/kay/normal.html',h);
await Promise.all([['yan','normal.html',3,18,false],['hizli','hizli.html',11,8,true]].map(async([k,f,s,sn,oto])=>{
const p=await b.newPage({viewport:{width:1080,height:1920}});await p.addInitScript(([s,o])=>{window.__seed=s;window.__elle=true;window.__oto=o},[s,oto]);await p.goto('file://'+D+'/kay/'+f);await p.waitForTimeout(300);
fs.mkdirSync(D+'/kay/'+k,{recursive:true});await p.evaluate(()=>__basla());
for(let i=1;i<=sn*30;i++){await p.evaluate(()=>__adim(1000/30));fs.writeFileSync(ad(D+'/kay/'+k,i),await p.screenshot({type:'jpeg',quality:92}))}
console.log(k,JSON.stringify(await p.evaluate(()=>[__durum(),__olaylar.filter(x=>/vurul|bitti/.test(x.tip))])))}));await b.close()})();
