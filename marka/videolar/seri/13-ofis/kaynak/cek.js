// node cek.js <zaman.json> still|kare [ad,...]   her sahne ofisin kendisinden cekilir
const ac=require('./ac.js'),fs=require('fs');const Z=JSON.parse(fs.readFileSync(process.argv[2])),mod=process.argv[3],sec=process.argv[4]&&process.argv[4].split(',');
const S=i=>i<Z.satir.length?Z.satir[i][0].t:Z.dur,W=(i,n)=>Z.satir[i][n].t;
const V=JSON.parse(fs.readFileSync(__dirname+'/veri.json'));
const G='2026-11-13T15:16:35Z',N='2026-11-13T18:46:35Z';
// c: [x,y,z, hx,hy,hz, fov] bas ve son; et: etiket boyu; bas: oda basliklari
const masa=(x,z,ters)=>[[x+(ters?-2.5:2.5),2.75,z+3.3,x+(ters?.12:-.12),1.12,z+.3,46],[x+(ters?-1.9:1.9),2.45,z+3.05,x+(ters?.15:-.15),1.18,z+.25,44]];
const TUM=['senarist','kurgu','grafik','ses','animasyon','reklam'];
const SH=[
{ad:'a1',t:[0,W(0,3)],c:[[-2.1,2.0,7.9,-2.75,1.5,4.8,36],[-2.35,1.85,7.0,-2.8,1.5,4.8,33]],et:0,hiz:1.7},
{ad:'n1',t:[W(0,3),S(1)],c:[[-11.3,2.5,7.4,-8.0,1.1,5.1,42],[-10.9,2.2,6.9,-8.0,1.15,5.1,38]],et:0,hiz:1.4},
{ad:'a2',t:[S(1),S(2)],c:[[-4.7,2.5,9.3,-3.0,1.05,5.8,43],[-4.4,2.3,8.9,-3.0,1.08,5.8,41]],et:0,hiz:1.7},
{ad:'g',t:[S(2),S(3)],panel:'akis'},
{ad:'n2',t:[S(3),S(4)],c:[[-2.35,1.8,6.9,-3.05,1.5,4.8,31],[-2.45,1.75,6.7,-2.98,1.52,4.8,25]],et:0,hiz:1.7},
{ad:'n3',t:[S(4),W(4,2)],kisi:3,aci:-1.05,et:0},
{ad:'n4',t:[W(4,2),S(5)],kisi:4,aci:.35,et:0},
{ad:'a3',t:[S(5),S(6)],hizli:1,c:[[-2.35,1.85,7.4,-2.8,1.4,5.2,34],[20,19,14.5,-1.8,0,1.6,42]],et:0},
{ad:'d0',t:[S(6),W(6,4)],c:[[2.7,2.5,2.1,-.1,.95,-.1,42],[2.2,2.1,1.6,-.1,1.0,-.15,40]],et:0,oda:0},
{ad:'d1',t:[W(6,4),S(7)],panel:'yaz'},
{ad:'e0',t:[S(7),W(7,3)],c:[[-.9,2.8,9.9,-3,1,5.6,38],[-.6,3.0,9.4,-3,1,4.9,38]],kalk:0,et:.8,hiz:1.3},
{ad:'e1',t:[W(7,3),W(7,3)+(S(8)-W(7,3))*.55],izle:1,kalk:5.2,et:.8,hiz:1.5},
{ad:'e2',t:[W(7,3)+(S(8)-W(7,3))*.55,S(8)],c:[[-6.5,3.0,-1.9,-8.8,1.1,-5.0,46],[-6.8,2.7,-2.2,-8.8,1.15,-5.2,46]],kalk:14,et:.8,hiz:1.3},
{ad:'f',t:[S(8),S(9)],panel:'sonuc'},
{ad:'c1',t:[S(9),S(10)],c:masa(-3,-5.6,1),is:TUM,et:.68},
{ad:'c2',t:[S(10),S(11)],c:masa(2.8,-5.6),is:TUM,et:.68},
{ad:'c3',t:[S(11),S(12)],c:masa(8.7,-5.6,1),is:TUM,et:.68},
{ad:'j',t:[S(12),S(13)],is:TUM,c:[[1.5,2.5,-1.5,-.02,1.25,.65,46],[1.2,2.2,-.95,-.02,1.3,.65,46]],et:0,oda:0},
{ad:'h0',t:[S(13),S(14)],aziz:-1.3,c:[[-4.9,2.5,-1.9,-1.75,1.4,-4.4,48],[-4.6,2.3,-2.3,-1.8,1.45,-4.4,46]],is:TUM,et:.68},
{ad:'h1',t:[S(14),S(15)],aziz:.05,c:[[.7,2.7,-1.6,-2.4,1.45,-4.7,46],[.4,2.5,-2.0,-2.4,1.5,-4.7,45]],is:TUM,et:.85},
{ad:'i',t:[S(15),S(16)],gece:1,is:TUM,c:[[10,11,12,-1,0,-1,40],[20,20,16,-1,0,.2,40]],et:.5,oda:0},
{ad:'m',t:[S(16),S(17)],gece:1,is:TUM,c:[[12.5,8.5,7,2.6,.6,-3.6,44],[4.5,8,8,-2.6,.6,-3.6,44]],et:0,oda:.5},
{ad:'k',t:[S(17),Z.dur],gece:1,is:TUM,c:[[20,20,16,-1,-2,1.0,43],[25,23,8,-1,-2,.2,43]],et:0,oda:.6},
];
if(mod==='liste'){console.log(JSON.stringify(SH.map(s=>[s.ad,s.t[0],s.t[1]])));process.exit()}
(async()=>{for(const s of SH){if(sec&&!sec.includes(s.ad))continue;const panel=!!s.panel,{p,kapat}=await ac(panel?540:1080,panel?960:1920,s.gece?N:G,panel?2:1);
const n=Math.max(1,Math.ceil((s.t[1]-s.t[0])*30-1e-6)+1),K=__dirname+'/k/'+s.ad+'/';if(mod==='kare'){fs.rmSync(K,{recursive:true,force:true});fs.mkdirSync(K,{recursive:true})}
await p.evaluate(({s,V,panel})=>{const O=window.O;for(const x of O.STAFF){const on=(s.is||[]).includes(x.id);O.state[x.id]={durum:on?'calisiyor':'bos',is:V.is[x.id],t:on?Date.now():0}}
 if(!s.gece){window.__sabah=9.5*36e5;O.drawSky()}
 O.ready();const R=O.renderer.render.bind(O.renderer);window.__ciz=true;O.renderer.render=(...a)=>{if(!window.__ciz)return;const q=window.__s;if(q&&!q.panel&&!q.et&&!q.oda)O.scene.traverse(o=>{if(o.isSprite)o.visible=false});R(...a)};window.__ciz=false;
 window.__ic=()=>{const T=O.THREE,O2=[O.az,O.bossP,O.safa,...O.people],kisi=new Set(O2.map(q=>q.root)),es=[],out={};O.scene.updateMatrixWorld(true);
  O.scene.traverse(o=>{if(!o.isMesh||!/Box|Sphere|Cylinder/.test(o.geometry.type+o.geometry.constructor.name))return;let q=o;while(q){if(kisi.has(q))return;q=q.parent}const b=new T.Box3().setFromObject(o);if(b.max.y<.06)return;o.geometry.computeBoundingBox();es.push([o,b,o.matrixWorld.clone().invert()])});
  O2.forEach((P,pi)=>{if(!P.root.visible)return;P.root.traverse(m=>{if(!m.isMesh||!m.visible)return;const a=m.geometry.attributes.position,v=new T.Vector3(),pb=new T.Box3().setFromObject(m);for(const[o,b,inv]of es){if(!b.intersectsBox(pb))continue;let d=0;const g=o.geometry.boundingBox,sc=new T.Vector3().setFromMatrixScale(o.matrixWorld);for(let i=0;i<a.count;i++){v.fromBufferAttribute(a,i).applyMatrix4(m.matrixWorld).applyMatrix4(inv);let k;if(/Sphere/.test(o.geometry.type))k=(g.max.y-v.length())*Math.min(sc.x,sc.y,sc.z);else if(/Cyl/.test(o.geometry.type))k=Math.min(g.max.y-v.y,v.y-g.min.y,g.max.x-Math.hypot(v.x,v.z));else k=Math.min(g.max.x-v.x,v.x-g.min.x,g.max.y-v.y,v.y-g.min.y,g.max.z-v.z,v.z-g.min.z);if(k>d)d=k}
   if(d>.015){const w=m.getWorldPosition(new T.Vector3()),e=o.getWorldPosition(new T.Vector3());out[pi+' '+m.geometry.type+'@'+w.toArray().map(x=>x.toFixed(2))+' > '+o.geometry.type+'@'+e.toArray().map(x=>x.toFixed(2))]=+d.toFixed(3)}}})});return out};
 if(!panel){window.__kayit=1;O.setSize(1080,1920);O.controls.enabled=false;O.controls.update=()=>{}}
 window.__s=s;const sp=[];
 window.__poz=(u,ham)=>{const c=O.camera,e=s.hizli?1-Math.pow(1-u,3.2):u*u*(3-2*u)*.5+u*.5;let a=s.c&&s.c[0],b=s.c&&s.c[1];if(s.kisi!=null){const q=O.people[s.kisi].root,g=q.rotation.y+s.aci,X=q.position.x,Y=q.position.z,r=3.1;a=[X+Math.sin(g)*r,2.1,Y+Math.cos(g)*r,X,1.2,Y,40];b=[X+Math.sin(g)*r*.82,1.95,Y+Math.cos(g)*r*.82,X,1.2,Y,38]}
  if(s.izle){const q=O.people[0].root.position,d=O.people[0].root.rotation.y;a=b=[q.x+.35,2.75,q.z+3.9,q.x,1.2,q.z,38]}
  const g=a.map((x,i)=>x+(b[i]-x)*e);c.fov=g[6];c.updateProjectionMatrix();c.position.set(g[0],g[1],g[2]);O.controls.target.set(g[3],g[4],g[5]);c.lookAt(g[3],g[4],g[5]);
  O.scene.traverse(o=>{if(!o.isSprite)return;const k=o.parent===O.scene?(s.oda??0):(o.userData.b?(s.et??1):(s.oda||0));o.userData.a||=[o.scale.x,o.scale.y];o.visible=k>0;if(!k)o.scale.set(1e-4,1e-4,1);if(k)o.scale.set(o.userData.a[0]*k,o.userData.a[1]*k,1)});if(s.aziz!=null){const b=O.people[1].bubble;b.position.y=2.62;b.visible=s.aziz>0}};
 for(let i=0;i<4;i++)__adim(33);
 if(s.kalk!=null){O.state.senarist={durum:'calisiyor',is:'Tanıtım metnini yazıyor',t:Date.now()};for(let i=0;i<s.kalk*30;i++)__adim(1000/30)}
 if(s.aziz!=null){const w=[O.X(505),O.Z(220)];O.az.root.position.set(O.X(470),0,O.Z(295));Object.assign(O.azS,{path:[[O.X(470),O.Z(295)],[O.X(450),O.Z(295)],w],seg:0,node:'V1',victim:1,quip:''});let g=0;while(O.azS.path&&g++<400)__adim(1000/30);if(s.aziz<0)0;for(let i=0;i<s.aziz*30;i++)__adim(1000/30)}
},{s:{...s},V,panel});
if(panel)await p.evaluate(({s,V})=>{const O=window.O,st=document.createElement('style');st.textContent='::-webkit-scrollbar{display:none}html{background:#1d1826 url(/arka.jpg) center/cover no-repeat fixed!important}body{padding:0!important;background:none!important;min-height:100vh}.wrap{gap:0}header,.stage,.legend{display:none!important}';document.head.append(st);const q=x=>document.querySelector(x);
 const emir='Bu sistemi anlattığım bir video için seslendirme metni yaz';
 const metin=V.sonuc;
 if(s.panel==='yaz'){q('.orders').style.display='none';q('.cols').style.display='none';q('.boss').style.cssText='zoom:1.18;margin:130px 14px 0;box-shadow:0 20px 50px #0008;border-radius:22px';q('#emir').rows=4;q('#sendState').textContent='Hazır. Gönderdiğin emir doğrudan ekibe gider.';q('#send').disabled=false;const ch=[...document.querySelectorAll('.chips button')];ch.forEach(b=>b.setAttribute('aria-pressed',/Metin/.test(b.textContent)));
  window.__panel=u=>{const k=Math.min(1,u/.72);q('#emir').value=emir.slice(0,Math.ceil(emir.length*k));const b=q('#send');b.style.transform=u>.82&&u<.92?'scale(.93)':'';if(u>.88){q('#sendState').textContent='Gönderildi. Ekip işe koyuluyor.';b.disabled=true}}}
 if(s.panel==='sonuc'){q('.bossForm').style.display='none';q('.cols').style.display='none';q('.boss').style.cssText='zoom:1.18;margin:120px 14px 0;box-shadow:0 20px 50px #0008;border-radius:22px;display:block';q('#orders').style.maxHeight='none';O.renderOrders([{departman:'senarist',metin:emir,durum:'bitti',t:1794593596327,not:'Metin hazır, ~50 sn dikey Shorts.',sonuc:metin}]);const r=q('.resText');r.style.maxHeight='165px';r.style.overflow='hidden';window.__panel=u=>{r.scrollTop=Math.max(0,u-.35)*330}}
 if(s.panel==='akis'){q('.boss').style.display='none';q('.cols').style.cssText='display:block;zoom:1.18;margin:120px 14px 0';q('.cols section').style.display='none';document.querySelectorAll('.cols h2').forEach(h=>h.style.color='#fff');q('.feed').style.maxHeight='none';O.setFeed(V.akis);const r=[...document.querySelectorAll('.feed .row')],hd=[0,4];r.forEach(x=>x.style.cssText+='padding-left:10px;padding-right:10px;border-radius:10px');window.__panel=u=>{hd.forEach((h,i)=>r[h]&&(r[h].style.background=u>.32+i*.3?'#dff6ea':''))}}
},{s,V});
for(let i=0;i<n;i++){const u=n>1?i/(n-1):0;if(mod==='still'&&![Math.floor(n*.12),Math.floor(n*.85)].includes(i)){await p.evaluate(({h,panel})=>{if(!panel)__adim(1000/30*h)},{h:s.hiz||1,panel});continue}
 if(!panel&&process.env.IC&&(mod==="still"||i%8==0)){console.log(s.ad,i,JSON.stringify(await p.evaluate(()=>__ic()),null,1))}
 let buf;if(panel){await p.evaluate(u=>__panel(u),u);buf=await p.screenshot({type:'jpeg',quality:94})}
 else{const d=await p.evaluate(({u,h})=>{__poz(u);__ciz=true;__poz(u);__adim(1000/30*h);const d=O.renderer.domElement.toDataURL('image/jpeg',.94);__ciz=false;return d},{u,h:s.hiz||1});buf=Buffer.from(d.split(',')[1],'base64')}
 fs.writeFileSync(mod==='still'?`st_${s.ad}_${i>n/2?1:0}.jpg`:K+String(i+1).padStart(4,'0')+'.jpg',buf)}
console.log(s.ad,n);await kapat()}})();
