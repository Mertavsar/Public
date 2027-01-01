// Görüntü gönderilen dosyanın kendisi (karar-masasi.html). Burada kamera, oyunculuk, yazı ve ses yönetilir.
window.ALTTOP=()=>1400;
kur(async()=>{
 const f=$('#f'),w=f.contentWindow;await new Promise(o=>{const b=()=>w.__masa?o():setTimeout(b,100);b()});w.__dur=1;
 const st=w.document.createElement('style');st.textContent='#panel,#ust,#balon,#calisiyor,#cevap,#kart{display:none!important}';w.document.head.append(st);
 const M=w.__masa,T=M.THREE,K=M.kisiler,V=(x,y,z)=>new T.Vector3(x,y,z),YM=M.YM,A={hesapci:130,supheci:163,hakem:197,musteri:230,rakip:264,cesur:96},kim=Object.keys(A);M.r.setPixelRatio(1);
 const yer=(id,r,y)=>{const a=A[id]*Math.PI/180;return V(Math.sin(a)*r,y,Math.cos(a)*r)};
 // masanın ortasında 600 bin lira: 60 deste
 const pc=document.createElement('canvas');pc.width=512;pc.height=256;{const x=pc.getContext('2d');x.fillStyle='#bfe3c8';x.fillRect(0,0,512,256);x.strokeStyle='#2f7d55';x.lineWidth=12;x.strokeRect(14,14,484,228);x.lineWidth=3;x.strokeRect(30,30,452,196);x.fillStyle='#2f7d55';x.beginPath();x.arc(256,128,74,0,7);x.fill();x.fillStyle='#e9f7ec';x.font='800 110px IT,sans-serif';x.textAlign='center';x.textBaseline='middle';x.fillText('₺',256,134)}
 const pt=new T.CanvasTexture(pc);pt.colorSpace=T.SRGBColorSpace;pt.anisotropy=8;const ust=new T.MeshStandardMaterial({map:pt,roughness:.8}),yan=new T.MeshStandardMaterial({color:'#d5ecd9',roughness:.9}),bant=new T.MeshStandardMaterial({color:'#f2b33d',roughness:.6});
 const para=new T.Group();M.sc.add(para);const D=[];const rg=rs(5);
 for(let i=0;i<60;i++){const kat=Math.floor(i/12),j=i%12,g=new T.Group(),a=new T.Mesh(new T.BoxGeometry(.15,.026,.075),[yan,yan,ust,yan,yan,yan]),b=new T.Mesh(new T.BoxGeometry(.03,.0268,.0758),bant);b.position.x=-.045;g.add(a,b);a.castShadow=a.receiveShadow=b.castShadow=true;g.position.set((j%3-1)*.162,YM+.0145+kat*.0268,(Math.floor(j/3)-1.5)*.086+.12);g.rotation.y=(rg()-.5)*.1;g.userData=g.position.clone();para.add(g);D.push(g)}
 // saksı yerine para dursun
 M.sc.children.forEach(o=>{if(o.isGroup&&o!==para&&Math.abs(o.position.x)<.01&&Math.abs(o.position.z)<.01&&Math.abs(o.position.y-YM)<.01)o.visible=false});


 // ---- oyunculuk ----
 let now=0;const kam=M.kam,GOZ=V(0,1.5,2.36),kafa=id=>yer(id,1.6,1.42),gozum=V(0,1.5,2.36),nab=(h,f=0)=>.5+.5*Math.sin(now*h+f);
 const konus=(a,b)=>now>=a&&now<b?1:0,ic=(a,b,g=.22)=>ss(a,a+g,now)*(1-ss(b-g,b,now));
 const isaret=(p,sal=0)=>({x:.235,y:1.13+sal*.025,z:.4+sal*.02,ry:-.25,rx:-.62-sal*.12,isaret:1,p});            // sana uzanan parmak
 const salla=p=>({x:.17+.035*Math.sin(now*11),y:1.16,z:.34,ry:-.2,rx:-1.25,isaret:1,p});                  // "olmaz" parmağı
 const acik=(p,f=0)=>({x:.29,y:1.0+.05*nab(6,f),z:.36,ry:.5,rx:-.55,yum:-.05,p});                         // iki yana açık el
 const vur=(p,t0)=>{const q=now-t0,y=q<0?1.13*1:q<.1?lerp(1.13,YM+.045,q/.1):YM+.045;return{x:.17,y,z:.44,ry:-.15,rx:.05,yum:.1,p}}; // masaya el vurma
 const TAR={rakip:'hesapci',hesapci:'rakip',cesur:'supheci',supheci:'cesur',musteri:'hakem',hakem:'cesur'};
 const kavga=(id,g=1)=>{const n=kim.indexOf(id),f=n*1.9,y={gul:-.3,agiz:id=='hakem'?0:.15+.7*Math.abs(Math.sin(now*9+f))*nab(2.3,f),bak:kafa(TAR[id]),egil:.1+.05*Math.sin(now*3+f),kas:-.004};
  if(id=='rakip')y.el=[null,isaret(g,Math.sin(now*9))];if(id=='hesapci'){y.konus=1;y.kas=-.006}if(id=='hesapci')y.el=[vur(g,Math.floor((now+.25)/.9)*.9+.1),acik(g)];if(id=='cesur')y.el=[acik(g),acik(g,1)];if(id=='supheci')y.el=[salla(g),null];if(id=='musteri')y.el=[acik(g,2),null];if(id=='hakem'){y.el=[{x:.2,y:1.12,z:.4,rx:-1.1,ry:0,p:g},{x:.2,y:1.12,z:.4,rx:-1.1,ry:0,p:g}];y.konus=0;y.kas=.005}return y};
 const s=i=>S(i),OY=W(11,'fikrini'),H1=W(12,'yap'),H2=W(12,'yapma'),H3=W(12,'küçük'),GR=W(10,'gerçeğinden');
 const buyutec=p=>({x:.085,y:1.245,z:.37,ry:-.35,rx:-1.2,yum:1.15,p}),el5=(p,f=12)=>({x:.24+.05*Math.sin(now*f),y:1.27,z:.25,ry:0,rx:-1.5,p});
 const sesA=()=>AGIZ[Math.min(AGIZ.length-1,Math.round(now*30))]||0;
 w.YONET=(id,k)=>{const y=oyna(id,k);if(y.agiz==null)y.agiz=y.konus?Math.min(1,sesA()*1.05):0;return y};
 const oyna=(id,k)=>{const c=gozum,t=now;let y={w:0,konus:0,bak:c};
  if(t<s(1)){const y=kavga(id),f=kim.indexOf(id)*1.7;y.egil=.16+.13*Math.sin(t*7+f);y.kas=-.007;y.gul=-.35;y.agiz=.25+.75*Math.abs(Math.sin(t*11+f));if(id=='hakem'){const e=a=>({x:.24,y:1.12+.13*Math.sin(t*13+a),z:.4,rx:-.9,ry:0,p:1});y.el=[e(0),e(1.2)]}if(id=='supheci')y.el=[salla(1),isaret(1,Math.sin(t*12))];if(id=='musteri')y.el=[salla(1),acik(1,2)];return y}
  if(t<s(3)){if(id!='rakip')return{...kavga(id),konus:0};const d=W(2,'neden');return{w:0,bak:c,kas:-.005,egil:t>d-.1?.3*ss(d-.1,d+.35,t):.1,konus:0,el:[null,isaret(1-ss(s(2),s(2)+.3,t),.4*Math.sin(t*5))]}}
  if(t<s(4)){if(id=='musteri')y.el=[el5(1),null];if(id=='hakem')y.egil=.12;return y}
  if(t<s(5))return y;
  if(t<s(6))return t<W(5,'altısı')-.25?y:{w:1,konus:0,egil:0};
  const calis={w:1,konus:0};
  if(t<s(7))return id=='hesapci'?{w:1,konus:0,egil:.06}:calis;
  if(t<s(8))return id=='supheci'?{w:0,konus:0,bak:c,kas:t>W(7,'ters')?-.005:.003,egil:.16+.05*Math.sin(t*2.2),el:[null,buyutec(1)]}:calis;
  if(t<s(9)){const b=W(8,'ben')-.05;return id=='musteri'?{w:0,konus:konus(b,W(8,'almam')+.45),bak:c,kas:t>b?-.005:0,egil:t>b?.16:.02,el:[salla(ss(b-.15,b+.1,t)),null]}:calis}
  if(t<s(10))return id=='cesur'?{w:0,konus:0,bak:c,kas:.007,egil:.14,el:[acik(1),acik(1,1.5)]}:calis;
  if(t<s(11)){if(id!='rakip')return calis;return t<GR-.1?{w:0,konus:konus(W(10,'beni'),GR-.35),bak:c,kas:-.006,egil:.14+.1*ss(W(10,'yeneceğini')-.1,W(10,'yeneceğini')+.2,t),el:[vur(1,s(10)+.12),isaret(ss(W(10,'beni')-.1,W(10,'beni')+.15,t),.5*Math.sin(t*8))]}:{w:0,konus:0,bak:c,kas:.003,egil:.1}}
  if(t<OY-.08)return kavga(id);
  if(t<s(12)){if(id=='musteri')return{w:0,konus:1,bak:c,kas:.005,egil:.12,el:[el5(1,6),null]};return{w:0,bak:kafa('musteri'),kas:.007}}
  if(t<s(13)){if(id=='hakem'){const q=t<H2-.16?H1:t<H3-.16?H2:H3;return{w:0,konus:konus(H1,H1+.3)||konus(H2,H2+.4)||konus(H3,H3+.7),bak:c,kas:-.003,egil:.1+.08*ss(H1-.25,H1+.1,t),el:[vur(ss(H1-.5,H1-.25,t),q-.02),null]}}return{w:0,bak:kafa('hakem')}}
  if(t<s(14))return{w:0,konus:t<W(13,'yanılabilir')-.2&&t>W(13,'hepsi')?1:0,bak:c,egil:.06};
  if(t>W(14,'onlar')-.1&&t<s(15))return kavga(id);
  return{w:0,konus:0,bak:c,egil:t>s(15)?.1:0,el:id=='musteri'&&t>s(15)?[el5(1),null]:null}};
 // Şüphecinin büyüteci: eline bağlı
 const by=new T.Group(),met=new T.MeshStandardMaterial({color:'#d9a441',metalness:.8,roughness:.25}),sap=new T.Mesh(new T.CylinderGeometry(.009,.011,.1,20),new T.MeshStandardMaterial({color:'#2a1c14',roughness:.5})),hal=new T.Mesh(new T.TorusGeometry(.05,.0055,14,48),met),cam=new T.Mesh(new T.CircleGeometry(.05,40),new T.MeshPhysicalMaterial({color:'#dff1ff',transparent:true,opacity:.2,roughness:.03,side:2}));
 hal.position.y=cam.position.y=.105;by.add(sap,hal,cam);by.traverse(o=>{if(o.isMesh&&o!==cam)o.castShadow=true});M.sc.add(by);const _q=new T.Vector3(),_d=new T.Vector3();

 // ---- kamera: [başlangıç, (u 0..1, sn)=>[konum,bakış,açı]] ----
 const tek=(id,g)=>{g.kim=[].concat(id);return g}; // bu planda yalnız bu kişi görünür, kenardan başka kol girmez
 const yak=(id,r0=.3,r1=.42,y0=1.3,fv=40,yan0=0)=>tek(id,(u,d)=>{const b=kafa(id),r=lerp(r0,r1,u),p=yer(id,r,1.4),a=A[id]*Math.PI/180;p.x+=Math.cos(a)*yan0;p.z-=Math.sin(a)*yan0;b.y=1.42-2*(1.6-r)*Math.tan(fv*Math.PI/360)*.1;return[p,b,fv]});
 const SH=[];const c=(t,g,ad='vu',gs=.6)=>{SH.push([t,g]);if(t>0)ses(t-.06,ad,gs)};
 const genis=u=>[V(0,3.2,lerp(3.3,3.15,u)),V(0,.95,-.2),80];
 const iki=(u,x=0)=>[V(x,1.52,lerp(1.95,1.83,u)),V(0,1.14,-1.5),52]; // Hakem ile Şüpheci, ikisi de tam kadrajda
 c(0,tek(['hakem','supheci'],u=>iki(u)));
 c(W(0,'vermeden')-.02,yak('musteri',-.36,-.26,0,52));
 c(W(0,'altı')-.1,yak('hesapci',-.34,-.24,0,52));
 c(W(0,'kavga')-.1,u=>genis(u),'gum',.5);
 c(s(1),yak('rakip',-.52,-.4,0,50,-.1),'vu',1);
 c(s(2),tek('rakip',u=>{const p=yer('rakip',lerp(-.5,-.85,ss(0,.5,u)),lerp(1.45,1.6,ss(0,.5,u)));return[p,kafa('rakip').setY(1.2),50]}));
 c(W(2,'neden')-.08,yak('rakip',.3,.42,0,46),'vu',1);
 c(s(3),yak('musteri',-.62,-.54,0,52));c(W(3,'danışman')-.08,yak('hakem',-.05,.05,0,52));
 c(s(4),u=>genis(u),'gum',1);
 c(s(5),u=>[V(0,1.52,1.06),V(0,YM,.78),46]);
 c(W(5,'altısı')-.1,u=>genis(u));
 c(s(6),tek('hesapci',u=>{const p=yer('hesapci',lerp(-.55,-.35,u),1.52);return[p,yer('hesapci',.95,1.25),54]}),'vu',1);
 c(s(7),yak('supheci',-.42,-.32,0,50),'vu',1);
 c(s(8),yak('musteri',-.48,-.4,0,52),'vu',1);
 c(s(9),yak('cesur',-.44,-.34,0,52),'vu',1);
 c(s(10),yak('rakip',-.78,-.72,0,50,-.1),'vu',1);c(W(10,'yeneceğini')-.1,yak('rakip',-.62,-.54,0,48,-.1),'gum',.8);
 c(GR-.1,tek('rakip',u=>{const q=ss(0,1,u);return[yer('rakip',lerp(.1,-.75,q),lerp(1.4,1.6,q)),kafa('rakip').setY(1.2),50]}));
 c(s(11),u=>genis(u),'vu',.9);c(OY-.08,yak('musteri',-.62,-.52,0,52),'gum',1);
 c(s(12),yak('hakem',-.5,-.4,0,50),'vu',.9);c(H1-.06,tek('hakem',(u,d)=>{const q=yak('hakem',-.72,-.64,0,50)(u,d);q[1].y+=.11;return q}),'vu',.3);
 c(s(13),u=>genis(u),'vu',.8);
 c(s(14),u=>[V(0,1.52,1.06),V(0,YM,.78),46]);
 c(W(14,'onlar')-.1,tek(['hakem','supheci'],u=>iki(u)));
 c(s(15),u=>genis(u),'gum',.8);
 // kağıda yazılanlar
 const soru='İşimi değiştireyim mi?',ya=s(5)+.1,yb=W(5,'altısı')-.3;let eski=null;
 const KG=()=>{if(now<s(5))return'';if(now<s(14))return soru.slice(0,Math.round(soru.length*cl((now-ya)/(yb-ya))));return now<W(14,'iş')-.05?'Araba alayım mı?':now<W(14,'ev')-.05?'İşten ayrılayım mı?':'Ev alayım mı, kirada mı kalayım?'};
 // Hesapçının önünde büyüyen para desteleri
 const p0=s(6)+.15,p1=s(7)-.45,mr=V(0,0,0);{const a=A.hesapci*Math.PI/180;para.rotation.y=a+Math.PI;const m=yer('hesapci',.44,0);para.position.set(m.x,0,m.z)}
 const PR=()=>{para.visible=now>=s(6)&&now<s(7);D.forEach((g,i)=>{const o=g.userData,n=Math.floor(i/12)<3,x=p0+(p1-p0)*(i%36)/36,q=cl((now-x)/.16);g.visible=n&&q>0;g.position.set(o.x,o.y+(1-q)*(1-q)*.25,o.z-.12);g.rotation.x=0;g.scale.setScalar(1)})};
 const BY=()=>{by.visible=now>=s(7)&&now<s(8);if(!by.visible)return;const e=K.supheci.kollar[1].el;e.updateWorldMatrix(true,false);_q.set(-.002,-.004,.07).applyMatrix4(e.matrixWorld);by.position.copy(_q);_d.copy(gozum).sub(_q);by.rotation.set(0,Math.atan2(_d.x,_d.z),0)};
 M.sc.children.forEach(o=>{if(o.position.y>2.9&&o.position.y<4&&!o.isLight&&Math.abs(o.position.x)<1&&Math.abs(o.position.z)<1)o.visible=false});
 // giriş kavgasında masanın ortasında uçuşan kağıtlar
 const UC=[],ukm=new T.MeshStandardMaterial({color:'#fffdf7',roughness:.9,side:2});for(let i=0;i<8;i++){const m=new T.Mesh(new T.PlaneGeometry(.12,.165),ukm);m.castShadow=true;M.sc.add(m);UC.push(m)}
 const UK=()=>UC.forEach((m,i)=>{const t=now-(i%5)*.07+.35,a=i*Math.PI*2/7,r=i==7?0:.56;m.visible=t>0&&(now<W(0,'vermeden')-.02||now>=W(0,'kavga')-.1)&&now<s(1);const y=.84+.95*t*Math.exp(-t*.55)*(.5+.5*((i*7)%5)/4)-.16*t*t;m.position.set(Math.sin(a)*r*Math.min(1,.5+t*.4),Math.max(YM+.1,y),Math.cos(a)*r*Math.min(1,.5+t*.4)-.15);m.rotation.set(t*3+i,t*2.2+i*2,t*1.4)});
 // her kare: simülasyonu o ana kadar yürüt, kamerayı kur, çiz
 let adim=-1;FR.push(t=>{const h=Math.round(t*30);if(h<adim)adim=h-1;const cek=t=>{let i=0;SH.forEach((x,j)=>{if(t>=x[0]-1e-3)i=j});const q=SH[i][1].kim;kim.forEach(k=>K[k].g.visible=!q||q.includes(k));const a=SH[i][0],b=SH[i+1]?SH[i+1][0]:Z.dur;return SH[i][1](cl((t-a)/(b-a)),t-a)};while(adim<h){adim++;now=adim/30;gozum.copy(cek(now)[0]);M.ilerle(1/30)}now=t;
  const n=KG();if(n!==eski){eski=n;M.kagit(n)}PR();BY();UK();const [p,l,fv]=cek(t);
  const sar=[[.1,1],[H1,.8],[H2,.8],[H3,.9],[OY,.7]].reduce((q,[x,g])=>t>=x&&t<x+.35?q+g*(1-(t-x)/.35):q,0);p.x+=Math.sin(t*95)*.011*sar;p.y+=Math.cos(t*83)*.013*sar;
  kam.position.copy(p);kam.fov=fv;kam.aspect=1080/1920;kam.updateProjectionMatrix();kam.lookAt(l);M.ben.g.visible=false;M.ciz()});

 // ---- yazılar ----
 goster('#bas',0,s(1));tl.fromTo('#bas',{scale:1.05},{scale:1,duration:.3,ease:'power3.out'},0);ses(0,'gum',1.1);ses(.1,'damga',1);
 const D2=W(3,'danışman')-.08;goster('#y1',s(3),D2);goster('#y2',D2,s(4));[['#y1',s(3)+.45],['#y2',D2+.45]].forEach(([q,a])=>{tl.fromTo(q+' u',{scaleX:0},{scaleX:1,duration:.2},a);ses(a,'kalem',3)});
 goster('#yz',s(4),s(5));pat('#yz',s(4),{dr:0,s:.7,ses:0});
 for(let q=ya;q<yb;q+=.085)ses(q,'kalem',1.2);for(let q=yb+.2;q<s(6)-.1;q+=.11)ses(q,'tik',.7);
 const ad=(q,a,b,g=1)=>{goster(q,a,b);pat(q,a+.02,{dr:0,s:.75,g})};
 for(let i=1;i<6;i++)ad('#a'+i,s(5+i),i==5?GR-.1:s(6+i));for(let q=p0;q<p1;q+=.09)ses(q,'kagit',.5);
 const DN=W(11,'değiştiren')-.02;ad('#a6',OY-.08,DN);goster('#a7',DN,s(12));tl.fromTo('#a7',{scale:1.25},{scale:1,duration:.3,ease:'back.out(2)'},DN);ses(DN,'damga',1.3);
 [H1,H2,H3].forEach((a,i)=>{const q='#sec b:nth-child('+(i+1)+')';tl.fromTo(q,{opacity:0,scale:1.5},{opacity:1,scale:1,duration:.16,ease:'power3.out'},a-.02);ses(a,'damga',1.2)});goster('#sec',H1-.05,s(13));
 goster('#tek',W(13,'hepsi')-.05,W(13,'yanılabilir')-.1);pat('#tek',W(13,'hepsi')-.05,{dr:0,s:.8});goster('#yan',W(13,'yanılabilir')-.1,s(14));pat('#yan',W(13,'yanılabilir')-.1,{dr:0,s:.8});
 [s(14),W(14,'iş')-.05,W(14,'ev')-.05].forEach(a=>ses(a,'kagit',1.2));goster('#sen',W(14,'onlar')-.1,s(15));pat('#sen',W(14,'onlar')-.1,{dr:0,s:.8});
 goster('#son',s(15),Z.dur);pat('#son',s(15),{dr:0,s:.8,y:50,ses:'damga',ease:'back.out(1.5)'});ses(W(15,'masa'),'pir',.7);
});
