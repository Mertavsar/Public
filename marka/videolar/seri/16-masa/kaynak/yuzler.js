// yüz denetimi: node yuzler.js cikis.jpg [agiz 0..1]  -> altı kişinin yakın planı, önden ve yandan
const {chromium}=require('playwright'),path=require('path'),fs=require('fs'),{execFileSync}=require('child_process');(async()=>{
const b=await chromium.launch({args:['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
const p=await b.newPage({viewport:{width:560,height:680}});p.on('pageerror',e=>console.log('HATA',e.message));await p.addInitScript(()=>{window.__dur=1});
await p.goto('file://'+path.resolve(__dirname,'../karar-masasi.html'));await p.waitForFunction(()=>window.__masa);await p.addStyleTag({content:'body>*:not(canvas):not(:has(canvas)),#panel,#ust,#balon{visibility:hidden!important}'});
const F=[];const ids=['hesapci','supheci','hakem','musteri','rakip','cesur'];
for(const yan of [0,1])for(const id of ids){const d=await p.evaluate(([id,yan,ag])=>{const M=window.__masa,T=M.THREE,k=M.kisiler[id],A=Math.atan2(k.g.position.x,k.g.position.z);window.YONET=(i)=>({w:0,bak:window.__c,agiz:i==id?ag:0});
 const a=A+(yan?.55:0),r=yan?0:0,c=new T.Vector3(Math.sin(A)*1.6,1.4,Math.cos(A)*1.6),q=new T.Vector3(Math.sin(A)*.75,1.42,Math.cos(A)*.75);if(yan){q.sub(c).applyAxisAngle(new T.Vector3(0,1,0),.75).add(c)}window.__c=new T.Vector3(Math.sin(A)*.5,1.42,Math.cos(A)*.5);
 for(let i=0;i<25;i++)M.ilerle(1/30);M.kam.aspect=560/680;M.kam.fov=36;M.kam.updateProjectionMatrix();M.kam.position.copy(q);M.kam.lookAt(c);M.ben.g.visible=false;M.r.setPixelRatio(1);M.r.setSize(560,680,false);M.r.render(M.sc,M.kam);return M.r.domElement.toDataURL('image/jpeg',.92)},[id,yan,+(process.argv[3]||0)]);const f=`${process.argv[2]}.${F.length}.jpg`;fs.writeFileSync(f,Buffer.from(d.split(',')[1],'base64'));F.push(f)}
await b.close();execFileSync('montage',[...F,'-tile','6x2','-geometry','420x+3+3',process.argv[2]]);F.forEach(f=>fs.unlinkSync(f))})();
