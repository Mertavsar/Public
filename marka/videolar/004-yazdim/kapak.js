// node kapak.js : kapak.jpg (1080x1920; izgarada gorunen alan ortadaki 1080x1440)
const {chromium}=require('playwright'),http=require('http'),fs=require('fs'),path=require('path');
const kit=path.resolve(__dirname,'../../../.claude/kit/node_modules/three/');
(async()=>{const s=http.createServer((q,r)=>{const u=path.posix.normalize(q.url.split('?')[0]);const f=u.startsWith('/three/')?kit+'/'+u.slice(7):path.join(__dirname,u);fs.readFile(f,(e,d)=>{r.writeHead(e?404:200,{'content-type':{'.html':'text/html','.js':'text/javascript'}[path.extname(f)]||'application/octet-stream'});r.end(d)})}).listen(0,'127.0.0.1');await new Promise(o=>s.once('listening',o));
const b=await chromium.launch({args:['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']}),p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.log(e.message));
await p.goto(`http://127.0.0.1:${s.address().port}/sahne.html?w=1080`);await p.waitForFunction(()=>window.ready,null,{timeout:60000});
const u=await p.evaluate(()=>{const c=[[0,1.45,10.6],[0,3.05,0]],on={cam:0,isik:1,yagmur:1,gece:1,deniz:1,ahsap:1,ev:1,kutu:0},of={cam:0,isik:0,yagmur:0,gece:0,deniz:0,ahsap:0,ev:1,kutu:1};
 const A=ham({c,k:of},22),B=ham({c,k:on},22),o=document.createElement('canvas');o.width=1080;o.height=1920;const g=o.getContext('2d');
 const x0=610,x1=470; // kesim cizgisi ust / alt
 const yari=sag=>{g.beginPath();if(sag){g.moveTo(x0,0);g.lineTo(1080,0);g.lineTo(1080,1920);g.lineTo(x1,1920)}else{g.moveTo(0,0);g.lineTo(x0,0);g.lineTo(x1,1920);g.lineTo(0,1920)}g.closePath();g.clip()};
 const yazi=(ince,kalin,golge)=>{g.textAlign='center';g.textBaseline='alphabetic';if(golge){g.shadowColor='rgba(0,0,0,.6)';g.shadowBlur=30}g.font='400 60px Slab';let z=60;const t='YAPAY ZEKA KÖTÜ YAPMIYOR';while(g.measureText(t).width>880)g.font=`400 ${--z}px Slab`;g.fillStyle=ince;g.fillText(t,540,318);g.fillStyle=kalin;let y=280;g.font=`400 ${y}px Slab`;g.fillText('SUÇ',540,592);y=250;g.font=`400 ${y}px Slab`;while(g.measureText('CÜMLENDE').width>940)g.font=`400 ${--y}px Slab`;g.fillText('CÜMLENDE',540,800)};
 g.save();yari(false);g.drawImage(A,0,0);g.restore();g.save();yari(true);g.drawImage(B,0,0);g.restore();
 g.save();g.strokeStyle='#fff';g.lineWidth=9;g.shadowColor='rgba(255,200,110,.9)';g.shadowBlur=26;g.beginPath();g.moveTo(x0,-10);g.lineTo(x1,1930);g.stroke();g.restore();
 g.save();yari(false);yazi('#2a2829','#2a2829',false);g.restore();g.save();yari(true);yazi('#fff4dc','#ffb52e',true);g.restore();return o.toDataURL('image/jpeg',.94)});
fs.writeFileSync('kapak.jpg',Buffer.from(u.split(',')[1],'base64'));await b.close();s.close()})();
