import * as T from 'three';import {RoundedBoxGeometry} from 'three/addons/geometries/RoundedBoxGeometry.js';
window.ALTTOP=t=>t<window.KEL(0,'Az')-.08||t>=window.KEL(6,'Sıradakini')-.05?-400:1500;
const W=20.25,H=26,Q=26.6,G='/gecici/',V=(...a)=>new T.Vector3(...a);
const r=new T.WebGLRenderer({canvas:document.querySelector('#c'),antialias:true,preserveDrawingBuffer:true});r.setSize(1080,1920,false);r.shadowMap.enabled=true;r.shadowMap.type=T.PCFSoftShadowMap;
const sc=new T.Scene();sc.background=new T.Color('#101014');sc.fog=new T.Fog('#101014',84,150);const cam=new T.PerspectiveCamera(32,1080/1920,.5,400);
sc.add(new T.HemisphereLight('#fff6ea','#3a332c',1.25));const g=new T.DirectionalLight('#fff1dc',2.5);g.position.set(-26,44,18);g.castShadow=true;g.shadow.mapSize.set(2048,2048);g.shadow.radius=9;g.shadow.blurSamples=16;Object.assign(g.shadow.camera,{left:-45,right:45,top:45,bottom:-45,far:130});g.shadow.bias=-.0006;g.shadow.normalBias=.05;sc.add(g);
const yuk=(u,srgb=1)=>new Promise((o,x)=>new T.TextureLoader().load(G+u,t=>{if(srgb)t.colorSpace=T.SRGBColorSpace;t.anisotropy=8;o(t)},0,x));
const js=u=>fetch(G+u).then(x=>x.json());
// koyu masa
function masa(){const c=document.createElement('canvas');c.width=c.height=1024;const x=c.getContext('2d'),R=rs(7),d=x.createImageData(1024,1024);for(let i=0;i<1024*1024;i++){const n=(R()-.5)*13;d.data.set([41+n,42+n,47+n,255],i*4)}x.putImageData(d,0,0);x.globalAlpha=.06;for(let i=0;i<500;i++){x.strokeStyle=R()<.5?'#000':'#99a';x.beginPath();const a=R()*1024,b=R()*1024,k=R()*6.3;x.moveTo(a,b);x.lineTo(a+Math.cos(k)*18,b+Math.sin(k)*18);x.stroke()}
 const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.wrapS=t.wrapT=T.RepeatWrapping;t.repeat.set(9,9);t.anisotropy=8;const m=new T.Mesh(new T.PlaneGeometry(260,260),new T.MeshStandardMaterial({map:t,roughness:.95}));m.rotation.x=-Math.PI/2;m.receiveShadow=true;sc.add(m)}
const RENK=new T.Color(1.24,1.33,1.56);
function yaprak(map,w,h,renk){const e=new T.PlaneGeometry(w,h,30,38);e.rotateX(-Math.PI/2);const p=e.attributes.position;for(let i=0;i<p.count;i++){const x=p.getX(i)/w*2,z=p.getZ(i)/h*2;p.setY(i,.06+.9*Math.max(0,x*.7+z*.8-1.0)**1.6+.5*Math.max(0,-x*.6-z*.9-1.05)**1.5)}e.computeVertexNormals();
 const m=new T.Mesh(e,new T.MeshStandardMaterial({map,color:renk,roughness:1,side:T.DoubleSide}));m.receiveShadow=m.castShadow=true;return m}
// saydam kareli karakter; arkasinda ince karton payi
function kukla(kl,parlak){const map=new T.Texture();map.colorSpace=T.SRGBColorSpace;map.generateMipmaps=false;map.minFilter=T.LinearFilter;const o=new T.Group(),ge=new T.PlaneGeometry(Q,Q);ge.translate(0,Q*(kl.taban-.5),0);
 const on=new T.Mesh(ge,new T.MeshBasicMaterial({map,transparent:true,alphaTest:.35,color:parlak,side:T.DoubleSide}));
 on.castShadow=true;on.customDepthMaterial=new T.MeshDepthMaterial({depthPacking:T.RGBADepthPacking,map,alphaTest:.5});o.add(on);
 for(let i=1;i<4;i++){const a=new T.Mesh(ge,new T.MeshBasicMaterial({map,transparent:true,alphaTest:.5,color:new T.Color(.42,.4,.38)}));a.position.z=-.05*i;a.renderOrder=-i;o.add(a)}
 o.renderOrder=2;let son='';o.kare=(k,i)=>{const u=`${G}${k}/${String(i+1).padStart(4,'0')}.png`;if(u===son)return;son=u;BEK.push(fetch(u).then(x=>x.blob()).then(b=>createImageBitmap(b,{imageOrientation:'flipY',premultiplyAlpha:'none'})).then(b=>{map.image?.close?.();map.image=b;map.flipY=false;map.needsUpdate=true}))};sc.add(o);return o}
const NS='http://www.w3.org/2000/svg',el=(n,a,p=document.querySelector('#v'))=>{const e=document.createElementNS(NS,n);for(const k in a)e.setAttribute(k,a[k]);p.append(e);return e};
const N={k_dans:339,k_dans2:234,k_domuz:125,k_el:280,k_jj:125,k_yuru:300,k_zipla:126};
kur(async()=>{
 masa();const[tk,tb,td,ek,de,yx]=await Promise.all([yuk('v/kagit.jpg'),yuk('v/bos.jpg'),yuk('v/domuz.png'),js('v/ek.json'),js('v/domuz.json'),js('k_yuru/x.json')]);
 const dolu=yaprak(tk,W,H,RENK),bos=yaprak(tb,W,H,RENK),dom=yaprak(td,26,19.5,new T.Color(.8,.85,.95));sc.add(dolu,bos,dom);dom.position.set(60,0,0);
 const a=kukla({taban:.735},new T.Color(1.5,1.52,1.66)),dz=kukla({taban:.79},new T.Color(1,1,1.02));
 // tukenmez kalem
 const kal=new T.Group(),mm=(c,ro=.35,me=0)=>new T.MeshStandardMaterial({color:c,roughness:ro,metalness:me});const sil=(r1,r2,h,y,m)=>{const x=new T.Mesh(new T.CylinderGeometry(r1,r2,h,32),m);x.position.y=y;x.castShadow=true;kal.add(x)};
 sil(.36,.36,11,0,mm('#2b2f86'));sil(.36,.1,1.7,-6.35,mm('#c9ccd2',.25,.6));sil(.38,.38,.5,2,mm('#c9ccd2',.25,.6));sil(.2,.2,.9,5.9,mm('#c9ccd2',.25,.6));{const k=new T.Mesh(new RoundedBoxGeometry(.22,4,.14,3,.05),mm('#c9ccd2',.25,.6));k.position.set(0,3.4,.45);k.castShadow=true;kal.add(k)}
 kal.rotation.set(Math.PI/2,0,.42,'YXZ');kal.rotation.y=.35;kal.position.set(14.2,.42,4);sc.add(kal);
 // telefon
 const tel=new T.Group(),gv=new T.Mesh(new RoundedBoxGeometry(11,1,22.6,6,.48),mm('#15161a',.4,.4));gv.castShadow=true;const ekr=new T.Mesh(new T.PlaneGeometry(10.2,21.6),new T.MeshBasicMaterial({color:'#000'}));ekr.rotation.x=-Math.PI/2;ekr.position.y=.505;
 const gor=new T.Mesh(new T.PlaneGeometry(10.2,13.09),new T.MeshBasicMaterial({map:tk,color:new T.Color(1.15,1.17,1.28)}));gor.rotation.x=-Math.PI/2;gor.position.set(0,.52,-1.2);const dug=new T.Mesh(new T.RingGeometry(.95,1.15,48),new T.MeshBasicMaterial({color:'#fff'}));dug.rotation.x=-Math.PI/2;dug.position.set(0,.53,8.1);const dg2=new T.Mesh(new T.CircleGeometry(.8,48),dug.material);dg2.rotation.x=-Math.PI/2;dg2.position.set(0,.53,8.1);tel.add(gv,ekr,gor,dug,dg2);sc.add(tel);
 const bak=(p,h)=>{cam.position.copy(p);cam.up.set(0,Math.abs(p.x-h.x)+Math.abs(p.z-h.z)<.4?0:1,Math.abs(p.x-h.x)+Math.abs(p.z-h.z)<.4?-1:0);cam.lookAt(h)};
 const ust=(x,z,y,egik=0)=>bak(V(x,y,z+egik),V(x,0,z));
 const ek2=(u,v,m,w,h)=>{const p=V((u-.5)*w+m.position.x,.1,(v-.5)*h+m.position.z).project(cam);return[(p.x+1)*540,(1-p.y)*960]};
 // zamanlar
 const tAz=window.KEL(0,'Az'),tFo=window.KEL(1,'fotoğrafımı'),tCek=window.KEL(1,'çekip'),tYa=window.KEL(1,'yapay'),tKa=window.KEL(2,'Kafamı'),tKo=window.KEL(2,'Kollarımı'),tBa=window.KEL(2,'bacaklarımı'),tZi=window.KEL(3,'Zıpladım'),tDa=window.KEL(3,'Dans'),tDo=S(4),tY2=window.KEL(4,'Yapay'),tKu=window.KEL(4,'kuyruğunu'),tKl=window.KEL(4,'kol'),tIk=window.KEL(4,'İki'),tAr=S(5),tUc=window.KEL(5,'Meta'),tAd=window.KEL(5,'Adresi'),tGi=S(6),tKg=window.KEL(6,'kağıt'),tSi=window.KEL(6,'Sıradakini');
 goster('#t0',0,tAz-.05);goster('#t1',tAr+.1,tGi-.04);goster('#t2',tUc-.05,tGi-.04);goster('#t3',tSi-.05,999);
 for(const[q,t]of[['#t1',tAr+.1],['#t2',tUc-.05],['#t3',tSi-.05]])tl.fromTo(q,{opacity:0,y:26},{opacity:1,y:0,duration:.4,ease:'power3.out'},t);
 // iskelet cizgileri
 const C='#7df0c8',K='#ff5a4d',cz=[];const cizgi=(E,p,c,t0,renk,bit)=>{const l=el('line',{stroke:renk,'stroke-width':7,'stroke-linecap':'round'}),n=el('circle',{r:13,fill:'#0b0b0d',stroke:renk,'stroke-width':6}),n0=el('circle',{r:13,fill:'#0b0b0d',stroke:renk,'stroke-width':6});cz.push([E,p,c,t0,bit,l,n0,n])};
 const zin=(E,L,t0,renk,bit,ad=.13)=>L.slice(1).forEach((c,i)=>cizgi(E,L[i],c,t0+i*ad,renk,bit));
 for(const y of['left','right']){zin('s',[y+'_shoulder',y+'_elbow',y+'_hand'],tKo+.05,C);zin('s',[y+'_hip',y+'_knee',y+'_foot'],tBa+.05,C)}
 for(const y of['left'])zin('d',[y+'_shoulder',y+'_elbow',y+'_hand'],tY2+.05,C);zin('d',['torso','neck'],tY2+.05,C);for(const y of['left','right'])zin('d',[y+'_hip',y+'_knee',y+'_foot'],tY2+.2,C);
 zin('d',['right_shoulder','right_elbow','right_hand'],tKu+.05,K);
 const kt=el('ellipse',{fill:'none',stroke:C,'stroke-width':6,'stroke-linecap':'round',pathLength:1}),yz=el('text',{'text-anchor':'middle'});yz.textContent='kol?';yz.style.fontSize='92px';
 // sesler
 ses(.02,'pop',.6);ses(tCek+.12,'kap',1.1);ses(tCek+.16,'vu',.4);ses(tKa,'tik',1.6);ses(tKo,'tik',1.6);ses(tKo+.13,'tik',1.4);ses(tBa,'tik',1.6);ses(tBa+.13,'tik',1.4);ses(tZi-.02,'kagit',1);ses(tZi+.62,'damga',.45);ses(tDo,'kagit',.8);ses(tY2,'tik',1.4);ses(tKu,'tik',1.6);ses(tKl,'delik',.9);ses(tIk,'pop',.6);ses(tAr,'kagit',.6);ses(tSi,'pop',.6);for(let i=0;i<7;i++)ses(tGi+.15+i*.21,'kalem',.8);
 const kare=(o,k,t,h=30,b=0)=>{let i=Math.floor(b+Math.max(0,t)*h),n=N[k];i%=2*n-2;if(i>=n)i=2*n-2-i;o.kare(k,i)};
 const don=(o)=>{o.rotation.set(0,Math.atan2(cam.position.x-o.position.x,cam.position.z-o.position.z),0)};
 // karakterin kagit ustundeki ayak noktasi
 const ay=V((ek.kutu[0]+ek.kutu[2])/2*W-W/2,.12,(ek.kutu[3])*H-H/2);
 FR.push(t=>{dolu.visible=bos.visible=a.visible=true;dom.visible=dz.visible=tel.visible=false;kal.visible=true;kal.position.set(14.2,.42,4);a.scale.setScalar(1);kt.style.display=yz.style.display='none';fl.style.opacity=0;a.position.set(0,.1,2);a.rotation.set(0,0,0);let sin=null;
  if(t<tAz-.05){dolu.visible=false;const x=t/tAz;kare(a,'k_dans',t,34,18);bak(V(lerp(-11,-4,x),lerp(13,14,x),lerp(68,60,x)),V(0,9.6,0));don(a)}
  else if(t<S(1)-.05){bos.visible=a.visible=false;const x=ss(tAz-.05,S(1),t);ust(lerp(.7,-.2,x),lerp(.5,-1.2,x),lerp(62,50,x),.01)}
  else if(t<S(2)-.06){bos.visible=a.visible=false;tel.visible=true;const x=ss(S(1)-.05,tCek,t),z=ss(tYa-.1,S(2)-.06,t);tel.position.set(lerp(9,0,x),lerp(8,12,x),lerp(34,3,x));tel.rotation.set(0,lerp(-.5,-.04,x),0);
    ust(0,lerp(1.5,1.9,z),lerp(62,34,z),.01);cam.position.x=0;if(t>tCek+.12)fl.style.opacity=.9*Math.exp(-(t-tCek-.12)*9)}
  else if(t<S(3)-.05){bos.visible=a.visible=false;sin='s';const x=(t-S(2))/(S(3)-S(2));ust(-.3,lerp(-1.2,-.4,x),lerp(47,52,x),.01)}
  else if(t<tZi-.05){dolu.visible=false;const x=ss(S(3),tZi,t);kare(a,'k_el',t-S(3)+.05,34,142);a.rotation.set(-Math.PI/2,0,0);a.position.set(ay.x-.2,.14,ay.z);ust(-.3,lerp(-.6,-1,x),lerp(48,44,x),.01)}
  else if(t<tDa-.05){dolu.visible=false;const x=cl((t-tZi+.05)/.68),k=x*x*(3-2*x);a.position.set(lerp(ay.x,0,k),.12+4.6*4*x*(1-x),lerp(ay.z,3,k));kare(a,'k_zipla',t-tZi,34,30);const c=ss(tZi-.1,tZi+.5,t);bak(V(lerp(0,6,c),lerp(48,15,c),lerp(14,60,c)),V(0,lerp(0,8.2,c),0));a.rotation.set(lerp(-Math.PI/2,0,ss(0,.7,x)),lerp(0,.1,c),0)}
  else if(t<tDo-.05){dolu.visible=false;const o=(tDa+tDo)/2+.05;if(t<o){const x=(t-tDa)/(o-tDa);kare(a,'k_dans2',t-tDa,34,8);bak(V(lerp(-20,-15,x),9,lerp(53,50,x)),V(0,6.6,2))}else{const x=(t-o)/(tDo-o);kare(a,'k_dans',t-o,34,40);bak(V(lerp(13,17,x),lerp(26,24,x),lerp(48,51,x)),V(0,6.6,1))}don(a)}
  else if(t<tIk-.05){a.visible=dolu.visible=bos.visible=kal.visible=false;dom.visible=true;const x=ss(tDo,tY2,t),z=ss(tKu-.15,tKl+.2,t);if(t>=tY2-.03)sin='d';ust(lerp(lerp(60.6,60,x),53.2,z),lerp(1,-1.6,z),lerp(lerp(80,73,x),32,z),.01);
    if(t>=tKl-.04){const p=ek2(...de.right_elbow,dom,26,19.5),e=geri((t-tKl+.04)/.3);yz.style.display='';yz.setAttribute('transform',`translate(${p[0]+20} ${p[1]-150}) scale(${Math.max(.01,e)})`)}}
  else if(t<tAr-.05){dolu.visible=false;dz.visible=true;const x=(t-tIk)/(tAr-tIk);kare(dz,'k_domuz',t-tIk,42);kare(a,'k_jj',t-tIk,42,6);a.position.set(-4.7,.1,3);dz.position.set(5.2,.1,2);a.scale.setScalar(.58);dz.scale.setScalar(.62);kal.visible=false;bak(V(lerp(-3,3,x),12,lerp(70,66,x)),V(.2,4.5,0));don(a);don(dz)}
  else if(t<tGi-.05){dolu.visible=false;const x=(t-tAr)/(tGi-tAr);kare(a,'k_dans',t-tAr,32,150);bak(V(lerp(6,-5,x),14,lerp(68,64,x)),V(0,9.3,0));a.position.z=2;don(a)}
  else if(t<tKg-.05){dolu.visible=false;const s=t-tGi,i=Math.min(299,40+s*95),xx=(yx[Math.floor(i)]-yx[40])*21.1;a.kare('k_yuru',Math.floor(i));a.position.set(-3+xx*2.1,.1,4);bak(V(2,17,58),V(2,7,0));}
  else{dolu.visible=a.visible=false;const x=ss(tKg,Z.dur,t);kal.position.set(4.6,.5,4.5);const y=ss(tKg+.5,tSi+.2,t);ust(0,lerp(0,-5.2,y),lerp(60,76,y)-x,.01)}
  cam.updateMatrixWorld();cam.updateProjectionMatrix();
  for(const[E,p,c,t0,,l,n0,n]of cz){const w=sin===E&&t>=t0;for(const q of[l,n0,n])q.style.display=w?'':'none';if(!w)continue;const J=E=='s'?ek.ek:de,m=E=='s'?dolu:dom,z=E=='s'?[W,H]:[26,19.5],P=ek2(J[p][0],J[p][1],m,...z),R=ek2(J[c][0],J[c][1],m,...z),k=ss(0,.16,t-t0),X=lerp(P[0],R[0],k),Y=lerp(P[1],R[1],k);l.setAttribute('x1',P[0]);l.setAttribute('y1',P[1]);l.setAttribute('x2',X);l.setAttribute('y2',Y);n0.setAttribute('cx',P[0]);n0.setAttribute('cy',P[1]);n.setAttribute('cx',X);n.setAttribute('cy',Y)}
  if(sin==='s'&&t>=tKa){const P=ek2(ek.ek.neck[0],ek.ek.neck[1],dolu,W,H),k=ss(0,.45,t-tKa);kt.style.display='';kt.setAttribute('cx',P[0]);kt.setAttribute('cy',P[1]+70);kt.setAttribute('rx',215);kt.setAttribute('ry',235);kt.setAttribute('stroke-dasharray',`${k} 2`)}
  BEK.push(Promise.all([...BEK]).then(()=>r.render(sc,cam)));
 });
});

