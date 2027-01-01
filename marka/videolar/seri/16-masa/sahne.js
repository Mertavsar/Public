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
 const isaret=(p,sal=0)=>({x:.1,y:1.1+sal*.03,z:.47+sal*.02,ry:0,rx:-.08-sal*.12,isaret:1,p});            // sana uzanan parmak
 const salla=p=>({x:.17+.035*Math.sin(now*11),y:1.16,z:.34,ry:-.2,rx:-1.25,isaret:1,p});                  // "olmaz" parmağı
 const acik=(p,f=0)=>({x:.29,y:1.0+.05*nab(6,f),z:.36,ry:.5,rx:-.55,yum:-.05,p});                         // iki yana açık el
 const vur=(p,t0)=>{const q=now-t0,y=q<0?1.13*1:q<.1?lerp(1.13,YM+.045,q/.1):YM+.045;return{x:.17,y,z:.44,ry:-.15,rx:.05,yum:.1,p}}; // masaya el vurma
 const TAR={rakip:'hesapci',hesapci:'rakip',cesur:'supheci',supheci:'cesur',musteri:'hakem',hakem:'cesur'};
 const kavga=(id,g=1)=>{const n=kim.indexOf(id),f=n*1.9,y={konus:nab(3.1,f)>.35?1:0,bak:kafa(TAR[id]),egil:.1+.05*Math.sin(now*3+f),kas:-.004};
  if(id=='rakip')y.el=[null,isaret(g,Math.sin(now*9))];if(id=='hesapci')y.el=[vur(g,Math.floor((now+.25)/.9)*.9+.1),acik(g)];if(id=='cesur')y.el=[acik(g),acik(g,1)];if(id=='supheci')y.el=[salla(g),null];if(id=='musteri')y.el=[acik(g,2),null];if(id=='hakem'){y.el=[{x:.2,y:1.12,z:.4,rx:-1.1,ry:0,p:g},{x:.2,y:1.12,z:.4,rx:-1.1,ry:0,p:g}];y.konus=0;y.kas=.005}return y};
 const s=i=>S(i),OY=W(11,'oyunu'),YP=S(13);
 w.YONET=(id,k)=>{const c=gozum,t=now;let y={w:0,konus:0,bak:c};
  if(t<s(1))return kavga(id);
  if(t<s(3)){if(id!='rakip')return{...kavga(id),konus:0};const d=W(2,'neden');return{w:0,bak:c,kas:-.005,egil:t>d-.1?.3*ss(d-.1,d+.35,t):.1,konus:0,el:[null,isaret(1-ss(s(2),s(2)+.3,t),.4*Math.sin(t*5))]}}
  if(t<s(4)){if(id=='musteri')y.el=[{x:.24+.05*Math.sin(t*12),y:1.27,z:.25,ry:0,rx:-1.5,p:1},null];if(id=='hakem')y.egil=.12;return y}
  if(t<s(5))return y;
  if(t<s(6))return t<W(5,'kahve')+.1?y:{w:1,konus:0,egil:0};
  const calis={w:1,konus:0};
  if(t<s(7))return id=='hesapci'?{w:0,konus:konus(W(6,'açtığın'),s(7)-.25),bak:c,kas:.004,egil:.14,el:[null,{...isaret(ic(s(6),s(7)),.6*Math.sin(t*7)),x:.16,y:1.06,rx:.2}]}:calis;
  if(t<s(8))return id=='supheci'?{w:0,konus:konus(W(7,'paran'),s(8)-.25),bak:c,kas:-.004,egil:.1,el:[salla(ic(s(7),s(8))),null]}:calis;
  if(t<s(10)){if(id!='rakip')return calis;const d=W(8,'sen');return t<s(9)?{w:0,konus:konus(W(8,'ben'),s(9)-.3),bak:c,kas:-.006,egil:.12+.14*ss(d-.1,d+.2,t),el:[vur(1-ss(d-.1,d+.1,t)*0,s(8)+.12),isaret(ss(d-.15,d+.1,t),.5*Math.sin(t*8))]}:{w:0,konus:0,bak:c,kas:.003,egil:.1}}
  if(t<s(11)){if(id=='cesur')return{w:0,konus:konus(W(10,'küçük'),s(11)-.2),bak:c,kas:.007,egil:.16,el:[acik(1),acik(1,1.5)]};return{w:0,konus:0,bak:kafa('cesur')}}
  if(t<s(12)){if(id=='musteri')return{w:0,konus:t>OY?1:0,bak:c,kas:t>OY?.005:-.002,egil:.12,el:[{x:.2,y:1.3,z:.28,ry:0,rx:-1.5,p:ss(s(11),s(11)+.3,t)},null]};return{w:0,bak:kafa('musteri'),kas:.007}}
  if(t<s(14)){if(id=='hakem')return{w:0,konus:konus(YP,YP+.5)||konus(W(13,'plan'),s(14)-.3),bak:c,kas:-.003,egil:.1+.14*ss(YP-.25,YP+.1,t),el:[t>YP-.5?vur(ss(YP-.5,YP-.25,t),YP-.02):null,null]};return{w:0,bak:kafa('hakem')}}
  if(t<s(15))return{w:0,konus:t<W(14,'yanılabilir')-.2?1:0,bak:c,egil:.06};
  return{w:0,konus:0,bak:c,egil:t>s(16)?.1:0,el:id=='musteri'&&t>s(16)?[{x:.24+.05*Math.sin(t*12),y:1.27,z:.25,ry:0,rx:-1.5,p:1},null]:null}};

 // ---- kamera: [başlangıç, (u 0..1, sn)=>[konum,bakış,açı]] ----
 const yak=(id,r0=.3,r1=.42,y0=1.3,fv=40,yan0=0)=>(u,d)=>{const b=kafa(id),r=lerp(r0,r1,u),p=yer(id,r,1.4),a=A[id]*Math.PI/180;p.x+=Math.cos(a)*yan0;p.z-=Math.sin(a)*yan0;b.y=1.42-.02-2*(1.6-r)*Math.tan(fv*Math.PI/360)*.05;return[p,b,fv]};
 const SH=[];const c=(t,g,ad='vu',gs=.6)=>{SH.push([t,g]);if(t>0)ses(t-.06,ad,gs)};
 const genis=(u,y=1.72,z=2.5,f=66)=>[V(0,y,lerp(z,z-.3,u)),V(0,1.02,-.6),f];
 c(0,u=>[V(lerp(.14,-.06,u),1.42,lerp(2.0,1.5,ss(0,1,u))),V(0,1.2,-.9),62]);
 c(W(0,'altı',1)-.05,u=>[V(lerp(-.3,.3,u),1.0,lerp(1.02,.94,u)),V(0,1.16,-.9),62]);
 c(W(0,'kavga')-.1,u=>genis(u,1.9,2.55,68),'gum',.5);
 c(s(1),yak('rakip',.1,.35,0,44,.12),'vu',1);
 c(s(2),u=>{const p=yer('rakip',lerp(.1,-.9,ss(0,.5,u)),lerp(1.35,1.6,ss(0,.5,u)));return[p,kafa('rakip').setY(1.24),46]});
 c(W(2,'neden')-.08,yak('rakip',.45,.6,0,42),'vu',1);
 c(s(3),yak('musteri',.1,.2,0,46));c(W(3,'danışman')-.08,yak('hakem',.1,.2,0,46));
 c(s(4),u=>{const q=1-Math.pow(1-u,3);return[V(0,lerp(1.35,1.85,q),lerp(.5,2.5,q)),V(0,1.04,-.7),66]},'gum',1);
 c(s(5),u=>[V(0,1.52,1.06),V(0,YM,.78),46]);
 c(W(5,'mı')+.35,u=>[V(lerp(-.5,.5,u),1.66,1.5),V(0,.98,-.7),62]);
 c(s(6),u=>{const p=yer('hesapci',lerp(-.95,-.75,u),1.5);return[p,yer('hesapci',.62,1.26),56]},'vu',1);
 c(W(6,'altmış')-.12,yak('hesapci',.05,.2,0,46,-.06),'gum',.6);
 c(s(7),yak('supheci',.1,.34,0,46,.08),'vu',1);
 c(s(8),yak('rakip',0,.15,0,46,-.1),'vu',1);c(W(8,'sen')-.1,yak('rakip',.36,.5,0,44),'gum',.8);
 c(s(9),u=>{const q=ss(0,1,u);return[yer('rakip',lerp(.3,-.95,q),lerp(1.32,1.62,q)),kafa('rakip').setY(1.22),44]});
 c(s(10),yak('cesur',0,.2,0,48,.1),'vu',1);
 c(s(11),u=>[V(lerp(.1,0,u),1.62,1.9),V(-.45,1.05,-.8),58],'vu',.8);c(OY-.08,yak('musteri',.15,.38,0,46),'gum',1);
 c(s(12),yak('hakem',-.1,.15,0,46),'vu',.9);c(W(12,'aç')-.1,yak('hakem',.25,.42,0,46),'tik',1);
 c(YP-.06,yak('hakem',.42,.48,0,42),'damga',1.4);
 c(s(14),u=>genis(u,1.8,2.55,66),'vu',.8);
 c(s(15),u=>[V(0,1.52,1.06),V(0,YM,.78),46]);
 c(W(15,'sen')-.1,u=>[GOZ.clone().setZ(lerp(2.2,2.0,u)),V(0,1.02,-.6),62]);
 c(s(16),u=>genis(u,1.75,2.55,66),'gum',.8);
 // kağıda yazılanlar
 const soru='Kahve dükkanı açayım mı? 600 bin TL birikimim var, kira 45 bin TL.',ya=s(5)+.15,yb=W(5,'mı')+.25;let eski=null;
 const KG=()=>{if(now<s(5))return'';if(now<s(15))return soru.slice(0,Math.round(soru.length*cl((now-ya)/(yb-ya))));return now<W(15,'iş')-.05?'Araba alayım mı?':now<W(15,'ev')-.05?'İşten ayrılayım mı?':'Ev alayım mı, kirada mı kalayım?'};
 // para: 600 bin, açılış masrafı çıkınca 65 bin
 const p0=W(6,'açtığın'),p1=W(6,'altmış')-.05,z0=W(7,'paran'),z1=s(8)-.35;
 const PR=()=>{para.visible=now<s(8);D.forEach((g,i)=>{const o=g.userData,x=59-i;let q=0;if(x<53)q=cl((now-(p0+(p1-p0-.35)*x/53))/.4);else q=cl((now-(z0+(z1-z0-.3)*(x-53)/7))/.4);const a=i*2.4;g.position.set(o.x+Math.cos(a)*q*1.1,o.y+q*1.3,o.z+Math.sin(a)*q*.7);g.rotation.x=q*4;g.visible=q<1;g.scale.setScalar(1-.5*q);if(i==6&&q==0&&now>p1)g.scale.x=.5})};
 const sayi=$('#say');FR.push(t=>{const q=cl((t-p0)/(p1-p0)),n=Math.round((600-535*q)/5)*5;sayi.textContent=n+' bin'+(t>=p1?'':'');sayi.style.color=t>=p1?'#ff7a70':'#fff'});
 // her kare: simülasyonu o ana kadar yürüt, kamerayı kur, çiz
 let adim=-1;FR.push(t=>{const h=Math.round(t*30);if(h<adim)adim=h-1;const cek=t=>{let i=0;SH.forEach((x,j)=>{if(t>=x[0]-1e-3)i=j});const a=SH[i][0],b=SH[i+1]?SH[i+1][0]:Z.dur;return SH[i][1](cl((t-a)/(b-a)),t-a)};while(adim<h){adim++;now=adim/30;gozum.copy(cek(now)[0]);M.ilerle(1/30)}now=t;
  const n=KG();if(n!==eski){eski=n;M.kagit(n)}PR();const [p,l,fv]=cek(t);
  const sar=[[.1,1],[YP,1.6],[OY,.7],[s(8)+.22,.9]].reduce((q,[x,g])=>t>=x&&t<x+.35?q+g*(1-(t-x)/.35):q,0);p.x+=Math.sin(t*95)*.011*sar;p.y+=Math.cos(t*83)*.013*sar;
  kam.position.copy(p);kam.fov=fv;kam.aspect=1080/1920;kam.updateProjectionMatrix();kam.lookAt(l);M.ben.g.visible=p.z>2;M.ciz()});

 // ---- yazılar ----
 goster('#bas',0,s(1));tl.fromTo('#bas',{scale:1.1},{scale:1,duration:.3,ease:'power3.out'},0);ses(0,'gum',1.1);ses(.1,'damga',1);
 const D2=W(3,'danışman')-.08;goster('#y1',s(3),D2);goster('#y2',D2,s(4));[['#y1',s(3)+.45],['#y2',D2+.45]].forEach(([q,a])=>{tl.fromTo(q+' u',{scaleX:0},{scaleX:1,duration:.2},a);ses(a,'kalem',3)});
 goster('#yz',s(4),s(5));pat('#yz',s(4),{dr:0,s:.7,ses:0});
 for(let q=ya;q<yb;q+=.085)ses(q,'tik',.8);for(let q=yb+.2;q<s(6)-.1;q+=.11)ses(q,'tik',.7);
 const ad=(q,a,b,g=1)=>{goster(q,a,b);pat(q,a+.02,{dr:0,s:.75,g})};
 ad('#a1',s(6),s(7));goster('#say',p0-.1,s(7));for(let q=p0;q<p1;q+=.09)ses(q,'kagit',.55);
 ad('#a2',s(7),s(8));ad('#a3',s(8),s(9));ad('#a4',s(10),s(11));const DN=W(11,'değiştiriyor')-.02;ad('#a5',OY-.08,DN);goster('#a6',DN,s(12));tl.fromTo('#a6',{scale:1.25},{scale:1,duration:.3,ease:'back.out(2)'},DN);ses(DN,'damga',1.3);
 const AC=W(12,'aç')-.1;goster('#sec',AC,YP-.05);pat('#sec b:first-child',AC,{dr:0});pat('#sec b:last-child',W(12,'açma'),{dr:0});for(let q=s(12)+.2;q<YP-.3;q+=.62)ses(q,'kalp',1.1);
 const KR=W(13,'plan')-.3;goster('#kart',KR,s(14));tl.fromTo('#kart',{y:1500,rotation:5},{y:0,rotation:0,duration:.45,ease:'back.out(1.2)'},KR);ses(KR,'kagit',1.5);
 goster('#isik',YP-.05,YP+.3);tl.fromTo('#isik',{opacity:.55},{opacity:0,duration:.3},YP-.05);
 [s(15),W(15,'iş')-.05,W(15,'ev')-.05].forEach(a=>ses(a,'kagit',1.2));goster('#sen',W(15,'sen')-.1,s(16));pat('#sen',W(15,'sen')-.1,{dr:0,s:.8});
 goster('#son',s(16),Z.dur);pat('#son',s(16),{dr:0,s:.8,y:50,ses:'damga',ease:'back.out(1.5)'});ses(W(16,'masa'),'pir',.7);
 window.ALTGIZ=[KR,s(14)];
});
