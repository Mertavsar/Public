import * as T from 'three';import {RoundedBoxGeometry} from 'three/addons/geometries/RoundedBoxGeometry.js';
window.ALTTOP=()=>1500;
const W=20.25,H=26,Q=26.6,G='/gecici/',V=(...a)=>new T.Vector3(...a);
const r=new T.WebGLRenderer({canvas:document.querySelector('#c'),antialias:true,preserveDrawingBuffer:true});r.setSize(1080,1920,false);r.shadowMap.enabled=true;r.shadowMap.type=T.PCFSoftShadowMap;
const sc=new T.Scene();sc.background=new T.Color('#101014');sc.fog=new T.Fog('#101014',84,150);const cam=new T.PerspectiveCamera(32,1080/1920,.5,400);
sc.add(new T.HemisphereLight('#fff6ea','#3a332c',1.25));const g=new T.DirectionalLight('#fff1dc',2.5);g.position.set(-26,44,18);g.castShadow=true;g.shadow.mapSize.set(2048,2048);g.shadow.radius=9;g.shadow.blurSamples=16;Object.assign(g.shadow.camera,{left:-45,right:45,top:45,bottom:-45,far:130});g.shadow.bias=-.0006;g.shadow.normalBias=.05;sc.add(g);
const yuk=(u,srgb=1)=>new Promise((o,x)=>new T.TextureLoader().load(G+u,t=>{if(srgb)t.colorSpace=T.SRGBColorSpace;t.anisotropy=8;o(t)},0,x));
const js=u=>fetch(G+u).then(x=>x.json());
// koyu masa
function masa(){const c=document.createElement('canvas');c.width=c.height=1024;const x=c.getContext('2d'),R=rs(7),d=x.createImageData(1024,1024);for(let i=0;i<1024*1024;i++){const n=(R()-.5)*13;d.data.set([41+n,42+n,47+n,255],i*4)}x.putImageData(d,0,0);x.globalAlpha=.06;for(let i=0;i<500;i++){x.strokeStyle=R()<.5?'#000':'#99a';x.beginPath();const a=R()*1024,b=R()*1024,k=R()*6.3;x.moveTo(a,b);x.lineTo(a+Math.cos(k)*18,b+Math.sin(k)*18);x.stroke()}
 const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.wrapS=t.wrapT=T.RepeatWrapping;t.repeat.set(9,9);t.anisotropy=8;const m=new T.Mesh(new T.PlaneGeometry(260,260),new T.MeshStandardMaterial({map:t,roughness:.95}));m.rotation.x=-Math.PI/2;m.receiveShadow=true;sc.add(m)}
const RENK=new T.Color(1.62,1.66,1.78),B=H/1670;
function yaprak(map,w,h,renk){const e=new T.PlaneGeometry(w,h,30,38);e.rotateX(-Math.PI/2);const p=e.attributes.position;for(let i=0;i<p.count;i++){const x=p.getX(i)/w*2,z=p.getZ(i)/h*2;p.setY(i,.06+.9*Math.max(0,x*.7+z*.8-1.0)**1.6+.5*Math.max(0,-x*.6-z*.9-1.05)**1.5)}e.computeVertexNormals();
 const m=new T.Mesh(e,new T.MeshStandardMaterial({map,color:renk,roughness:1,side:T.DoubleSide}));m.receiveShadow=m.castShadow=true;return m}

// karakter: skill'in urettigi saydam kareler, duz kagit gibi
function kukla(ad,o,parlak=1.42){const map=new T.Texture();map.colorSpace=T.SRGBColorSpace;map.generateMipmaps=false;map.minFilter=T.LinearFilter;const k=new T.Group(),w=o.W*B,h=o.H*B,ge=new T.PlaneGeometry(w,h);ge.translate((o.W/2-o.cx)*B,(o.alt-o.H/2)*B,0);
 const on=new T.Mesh(ge,new T.MeshBasicMaterial({map,transparent:true,alphaTest:.35,color:new T.Color(parlak,parlak*1.01,parlak*1.06),side:T.DoubleSide}));on.castShadow=true;on.customDepthMaterial=new T.MeshDepthMaterial({depthPacking:T.RGBADepthPacking,map,alphaTest:.5});k.add(on);
 for(let i=1;i<3;i++){const a=new T.Mesh(ge,new T.MeshBasicMaterial({map,transparent:true,alphaTest:.5,side:T.DoubleSide,color:new T.Color(.5,.48,.45)}));a.position.z=-.05*i;a.renderOrder=-i;k.add(a)}
 k.renderOrder=2;let son='';k.oy=(h,n,t)=>{const u=`${G}n/${ad}_${h}/${String(Math.floor(Math.max(0,t)*30+1e-4)%n).padStart(4,'0')}.png`;k.visible=true;if(u===son)return;son=u;BEK.push(fetch(u).then(x=>x.blob()).then(b=>createImageBitmap(b,{imageOrientation:'flipY',premultiplyAlpha:'none'})).then(b=>{map.image?.close?.();map.image=b;map.flipY=false;map.needsUpdate=true}))};k.visible=false;sc.add(k);return k}
const NS='http://www.w3.org/2000/svg',el=(n,a,p=document.querySelector('#v'))=>{const e=document.createElementNS(NS,n);for(const k in a)e.setAttribute(k,a[k]);p.append(e);return e};
kur(async()=>{
 masa();const[tk,tb,o]=await Promise.all([yuk('n/dolu.jpg'),yuk('n/bos.jpg'),js('n/olcu.json')]);
 const dolu=yaprak(tk,W,H,RENK),bos=yaprak(tb,W,H,RENK);sc.add(dolu,bos);
 const a=kukla('seker',o.seker),b=kukla('adam',o.adam),c=kukla('kiz',o.kiz,1.3);
 const mm=(c,ro=.35,me=0)=>new T.MeshStandardMaterial({color:c,roughness:ro,metalness:me});
 // telefon
 const tel=new T.Group(),gv=new T.Mesh(new RoundedBoxGeometry(11,1,22.6,6,.48),mm('#15161a',.4,.4));gv.castShadow=true;const ekr=new T.Mesh(new T.PlaneGeometry(10.2,21.6),new T.MeshBasicMaterial({color:'#000'}));ekr.rotation.x=-Math.PI/2;ekr.position.y=.505;
 const gor=new T.Mesh(new T.PlaneGeometry(10.2,13.09),new T.MeshBasicMaterial({map:tk,color:new T.Color(1.5,1.52,1.6)}));gor.rotation.x=-Math.PI/2;gor.position.set(0,.52,-1.2);const dug=new T.Mesh(new T.RingGeometry(.95,1.15,48),new T.MeshBasicMaterial({color:'#fff'}));dug.rotation.x=-Math.PI/2;dug.position.set(0,.53,8.1);const dg2=new T.Mesh(new T.CircleGeometry(.8,48),dug.material);dg2.rotation.x=-Math.PI/2;dg2.position.set(0,.53,8.1);tel.add(gv,ekr,gor,dug,dg2);sc.add(tel);
 const bak=(p,h)=>{cam.position.copy(p);cam.up.set(0,Math.abs(p.x-h.x)+Math.abs(p.z-h.z)<.4?0:1,Math.abs(p.x-h.x)+Math.abs(p.z-h.z)<.4?-1:0);cam.lookAt(h)};
 const ust=(x,z,y,egik=0)=>bak(V(x,y,z+egik),V(x,0,z));
 const ek2=(u,v,m,w,h)=>{const p=V((u-.5)*w+m.position.x,.1,(v-.5)*h+m.position.z).project(cam);return[(p.x+1)*540,(1-p.y)*960]};

 const tKal=S(1),tF=S(2),tCek=window.KEL(2,'çek'),tS=S(3),tFy=window.KEL(3,'fotoğrafı'),tEk=window.KEL(3,'ekle'),tBu=window.KEL(3,'bunu'),tC=S(4),tKo=window.KEL(4,'kolları'),tBa=window.KEL(4,'bacakları'),tSk=window.KEL(4,'Skill'),tY=S(5),tCo=window.KEL(5,'Çocuğun'),tE=S(6),tYu=window.KEL(6,'yürüyor'),tDa=window.KEL(6,'dans'),tU=S(7),tSe=window.KEL(7,'ses'),tO=S(8);
 const KALK=.45;goster('#t0',0,tF-.05);goster('#ek',tS-.05,tC-.05);goster('#t3',tO-.05,999);tl.fromTo('#t3',{opacity:0,y:26},{opacity:1,y:0,duration:.4,ease:'power3.out'},tO-.05);
 const C='#28d79b',cz=[];const zin=(L,t0)=>L.slice(1).forEach((q,i)=>{const l=el('line',{stroke:C,'stroke-width':8,'stroke-linecap':'round'}),n0=el('circle',{r:14,fill:'#0b0b0d',stroke:C,'stroke-width':7}),n=el('circle',{r:14,fill:'#0b0b0d',stroke:C,'stroke-width':7});cz.push([L[i],q,t0+i*.13,l,n0,n])});
 for(const y of['sol','sag']){zin([y+'_omuz',y+'_dirsek',y+'_el'],tKo+.05);zin([y+'_kalca',y+'_diz',y+'_ayak'],tBa+.05)}
 ses(KALK,'kagit',1);ses(tCek+.12,'kap',1.1);ses(tS,'pop',.5);ses(tEk+.1,'tik',1.6);ses(tFy,'pop',.7);for(let i=0;i<11;i++)ses(tBu+i*.075,'tik',.7);ses(tBu+1.02,'pop',.8);ses(tKo,'tik',1.6);ses(tKo+.13,'tik',1.4);ses(tBa,'tik',1.6);ses(tBa+.13,'tik',1.4);ses(tSk,'kagit',1);ses(tY,'kagit',.6);ses(tCo,'pop',.6);ses(tE,'pop',.6);ses(tYu,'pop',.6);ses(tDa,'pop',.6);ses(tU,'kagit',.7);ses(tO,'pop',.7);
 const orta=(o.seker.cx+o.kagit.ox-650)*B,ay=(o.seker.alt+o.kagit.oy-835)*B;
 const don=(k,y=0)=>k.rotation.set(0,Math.atan2(cam.position.x-k.position.x,cam.position.z-k.position.z)+y,0);
 // kagittan kalkis: s=0 yatik, s=1 ayakta
 const kalk=(s,p,q)=>{const k=ss(0,1,s);a.rotation.set(lerp(-Math.PI/2,0,k),0,0);a.position.set(lerp(orta,0,k),.16,lerp(ay,3,k));bak(V(lerp(p[0],q[0],k),lerp(p[1],q[1],k),lerp(p[2],q[2],k)),V(0,lerp(0,q[3],k),lerp(p[3]||0,0,k)))};
 FR.push(t=>{dolu.visible=false;bos.visible=true;a.visible=b.visible=c.visible=tel.visible=false;for(const k of[a,b,c]){k.scale.setScalar(1);k.position.set(0,.12,2);k.rotation.set(0,0,0)}fl.style.opacity=0;let sin=0;
  if(t<tF-.05){if(t<KALK){dolu.visible=true;bos.visible=false;kalk(0,[0,80,-2,-4.5],[0,15,76,8.6])}else{const s=(t-KALK)/.75;a.oy('zipla',90,Math.max(0,t-KALK-.45));const w=ss(1.4,tF,t);kalk(s,[0,80,-2,-4.5],[lerp(0,-13,w),15,lerp(76,72,w),8.6]);if(s>1)don(a)}}
  else if(t<tS-.05){dolu.visible=true;bos.visible=false;tel.visible=true;const x=ss(tF-.05,tCek,t);tel.position.set(lerp(9,0,x),lerp(8,12,x),lerp(34,1.6,x));tel.rotation.set(0,lerp(-.5,-.04,x),0);ust(0,0,62-ss(tCek+.1,tS,t)*10,.01);if(t>tCek+.12)fl.style.opacity=.9*Math.exp(-(t-tCek-.12)*9)}
  else if(t<tC-.05){{const u=cl((t-tEk)/.22);sw.style.background=u>.5?'#c9674a':'#4a4743';nk.style.transform=`translateX(${u*44}px)`;kt2.style.opacity=ss(tFy-.25,tFy,t)}fo.style.opacity=ss(tFy-.05,tFy+.2,t);fo.style.transform=`scale(${lerp(.92,1,ss(tFy-.05,tFy+.25,t))})`;ya.textContent='Bunu zıplat'.slice(0,Math.max(0,Math.floor((t-tBu)/.075)+1));go.style.transform=`scale(${1-.14*Math.exp(-((t-tBu-1.05)**2)*160)})`;return}
  else if(t<tSk-.05){dolu.visible=true;bos.visible=false;sin=1;ust(0,lerp(1,1.6,cl((t-tC)/(tSk-tC))),lerp(50,45,cl((t-tC)/(tSk-tC))),.01)}
  else if(t<tY-.05){const s=(t-tSk+.05)/.6;a.oy('zipla',90,Math.max(0,t-tSk-.25));kalk(s,[0,45,1.6],[8,13,60,7]);if(s>1)don(a)}
  else if(t<tCo-.05){dolu.visible=true;bos.visible=false;const x=(t-tY)/(tCo-tY);ust(orta,lerp(2.2,1.6,x),lerp(34,30,x),.01)}
  else if(t<tE-.05){const x=(t-tCo)/(tE-tCo);a.oy('dans',90,t-tCo+.2);bak(V(lerp(-5,5,x),7.5,lerp(41,37,x)),V(0,6.4,2));don(a)}
  else if(t<tYu-.05){const x=(t-tE)/(tYu-tE);c.oy('salla',120,t-tE+.2);bak(V(lerp(6,2,x),11,lerp(50,47,x)),V(0,6,2));don(c)}
  else if(t<tDa-.05){const x=(t-tYu)/(tDa-tYu);b.oy('yuru',90,(t-tYu)*1.1);b.position.x=lerp(-4,4.5,x);bak(V(0,11,52),V(0,6,2));}
  else if(t<tU-.05){const x=(t-tDa)/(tU-tDa);a.oy('dans',90,t-tDa);bak(V(lerp(-9,-3,x),12,lerp(54,50,x)),V(0,6,2));don(a)}
  else if(t<tO-.05){const x=(t-tU)/(tO-tU);a.oy('salla',120,t-tU);bak(V(0,11,54),V(0,6,2));a.rotation.y=Math.PI*ss(.05,.62,x)*2*.5+Math.PI*ss(.62,1,x)}
  else{const x=(t-tO)/(Z.dur-tO);a.oy('dans',90,t-tO);b.oy('dans',60,t-tO+.5);c.oy('dans',60,t-tO+.25);c.position.set(-5.8,.12,0);b.position.set(5.8,.12,0);a.position.set(0,.12,5.5);a.scale.setScalar(.72);b.scale.setScalar(.72);c.scale.setScalar(.72);bak(V(lerp(-5,4,x),17,lerp(74,70,x)),V(0,6.6,1));for(const k of[a,b,c])don(k)}
  cam.updateMatrixWorld();cam.updateProjectionMatrix();
  const P=k=>{const p=V((o.ek[k][0]-.5)*W,.1,(o.ek[k][1]-.5)*H).project(cam);return[(p.x+1)*540,(1-p.y)*960]};
  for(const[p,q,t0,l,n0,n]of cz){const w=sin&&t>=t0;for(const z of[l,n0,n])z.style.display=w?'':'none';if(!w)continue;const A=P(p),R=P(q),k=ss(0,.16,t-t0),X=lerp(A[0],R[0],k),Y=lerp(A[1],R[1],k);l.setAttribute('x1',A[0]);l.setAttribute('y1',A[1]);l.setAttribute('x2',X);l.setAttribute('y2',Y);n0.setAttribute('cx',A[0]);n0.setAttribute('cy',A[1]);n.setAttribute('cx',X);n.setAttribute('cy',Y)}
  BEK.push(Promise.all([...BEK]).then(()=>r.render(sc,cam)));
 });
});
