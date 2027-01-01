// Görüntüler yalnızca CUMLELER.txt ile yapılan sayfalardan çekilir (kaynak/cek.js). Burada sıralama, yazı ve ses var.
window.ALT=0;
kur(async()=>{
 const G='/gecici/v/',P=[]; // [sahne, başlangıç, geçiş süresi]
 const ek=(a,t,g=.55)=>P.push([a,t,g]);
 ek('v8',0,0);ek('z8g',W(0,'ürününü')-.12,.32);ek('v8a',S(1)-.1,.35);ek('v0',S(2)-.1,.6);ek('v1',S(4));ek('v2',S(5));ek('v3',S(7));ek('v4',S(8));ek('v5',S(9));ek('v6',S(10));ek('v7',S(11));ek('v8b',S(12));
 ek('z0',W(15,'kendi')-.15,.4);ek('z8',W(15,'zeytin')-.2,.4);ek('f8',W(15,'dükkan')-.25,.4);ek('v8c',S(16)-.1,.45);
 window.PLAN=P.map(([a,t,g],i)=>[a,Math.max(0,t-.1),(P[i+1]?P[i+1][1]+P[i+1][2]:Z.dur)+.1]);const ay=S(13);PLAN.push(['v0b',ay-.1,S(14)+.8]);
 const im={};for(const [a,b,c] of PLAN){const e=document.createElement('img');$('#film').append(e);im[a]=e;e.dataset.k=a[0]+a[1];e.style.zIndex=a=='v0b'?50:P.findIndex(x=>x[0]==a)}
 const cz=$('#cizgi'),son={};
 FR.push(t=>{let x=-99;for(const [a,b,c] of PLAN){const e=im[a],o=t>=b&&t<=c;e.style.visibility=o?'visible':'hidden';if(!o)continue;const f=Math.round(t*30);if(son[a]!==f){son[a]=f;e.src=`${G}${e.dataset.k}/${String(f).padStart(4,'0')}.jpg`;BEK.push(e.decode().catch(()=>{console.warn('kare yok '+e.src)}))}
   if(a=='v0b'){const p=t<ay+.7?ss(ay,ay+.7,t)*.5:t<S(14)+.1?.5+.16*Math.sin((t-ay-.7)*2.4):lerp(.5+.16*Math.sin((S(14)+.1-ay-.7)*2.4),0,ss(S(14)+.1,S(14)+.6,t));e.style.clipPath=`inset(0 ${100-100*p}% 0 0)`;x=p*1080;continue}
   const q=P.find(r=>r[0]==a);if(q[2]){const p=ss(q[1],q[1]+q[2],t);e.style.clipPath=`inset(0 ${100-100*p}% 0 0)`;if(p>0&&p<1)x=p*1080}}
  cz.style.left=x+'px';cz.style.opacity=x>2&&x<1078?1:0;
  // kamera sabit, yalnızca çok hafif yaklaşma; itirazda suya eğil
  const su=ss(S(6),S(6)+.4,t)*(1-ss(S(7)-.1,S(7)+.35,t)),gir=t<S(2)?1.14-.10*ss(0,S(2),t)-.04*ss(S(2)-.3,S(2),t):1;$('#film').style.transform=`scale(${gir+.55*su}) translateY(${-230*su}px)`;const kr=ss(W(16,'cümle')-.05,W(16,'cümle')+.35,t);$('#film').style.filter=kr?`brightness(${1-.5*kr}) blur(${9*kr}px)`:''});
 const yaz=(i,h,a=S(i),b=S(i+1))=>{const d=document.createElement('div');d.className='y';d.innerHTML=h;$('#s').append(d);goster(d,a,b);if(a>0)tl.fromTo(d,{y:26,opacity:0},{y:0,opacity:1,duration:.26,ease:'power3.out'},a);return d};
 yaz(0,'Ürününü <em>böyle</em><br>tanıtmak ister misin?',0).style.cssText='font-size:94px;right:40px;white-space:nowrap';const ky=W(1,'kamera'),vb=W(1,'vapur',1);yaz(1,'Bu vapuru <em>kimse</em> çekmedi',S(1),ky);yaz(1,'Kamera yok, <em>deniz yok</em>',ky,vb);yaz(1,'Vapur <em>bile</em> yok',vb,S(2));yaz(2,'Claude sana önce <em>bunu</em> veriyor');
 const ge=W(3,'onun');const d3=yaz(3,'<i>Bunu yazma:</i><s>Daha gerçekçi yap</s>',S(3),ge);tl.fromTo(d3.querySelector('s'),{'--c':'0%'},{'--c':'100%',duration:.35,ease:'power2.inOut'},W(3,'yazma')-.1);yaz(3,'<em>8 şeyi</em> tek tek iste',ge,S(4));
 [[4,'1. Gerçek <em>ölçüleriyle</em> kur'],[7,'3. Su <em>dalgalansın</em>, vapuru yansıtsın'],[8,'4. Arkasına <em>Boğaz’ı</em> kur'],[9,'5. <em>Gün batımı</em> her yere vursun'],[10,'6. Uzaklar <em>puslansın</em>'],[11,'7. <em>Yolcular</em>, martılar, duman'],[12,'8. <em>Kamerayla</em> çekilmiş gibi dursun'],[13,'Aynı vapur. <em>8 cümle</em> sonra.'],[14,'Hepsini birden isteme. <em>Tek tek</em> iste.']].forEach(([i,h])=>yaz(i,h));
 yaz(5,'2. Boyası solsun, <em>pas</em> aksın',S(5),S(6)+.1);const zy=W(15,'zeytin')-.05,dk=W(15,'dükkan')-.05;yaz(15,'Vapurun yerine<br><em>senin ürünün</em>',S(15),zy);yaz(15,'<em>Zeytinyağın</em>',zy,dk);yaz(15,'<em>Dükkanın</em>',dk,S(16));yaz(16,'Yoruma <em>MARKA</em> yaz',S(16),Z.dur);
 const bal=(h,c,top,a,b)=>{const d=document.createElement('div');d.className='b '+c;d.style.top=top+'px';d.innerHTML=h;$('#s').append(d);goster(d,a,b);pat(d,a,{dr:0,s:.6,ses:'pop',g:.7,ease:'back.out(1.6)'})};
 bal('Deniz hâlâ plastik gibi!','sol',1330,S(6)+.15,S(7)+.1);
 const et=(h,css,a,b)=>{const d=document.createElement('div');d.className='et';d.style.cssText=css;d.textContent=h;$('#s').append(d);goster(d,a,b)};et('İlk hali','left:70px',ay+.5,S(14)+.1);et('8 cümle sonra','right:70px',ay+.5,S(14)+.1);
 // gidecek dosyanın gerçek görüntüsü
 const dz=document.createElement('img');dz.id='dosya';dz.src='/gecici/dosya.png';$('#s').append(dz);await dz.decode();goster(dz,W(16,'cümle')-.05,Z.dur);tl.fromTo(dz,{y:160,opacity:0,rotation:0},{y:0,opacity:1,rotation:-3,duration:.45,ease:'power3.out'},W(16,'cümle')-.05);ses(W(16,'cümle')-.05,'kagit',1);
 // yorum kutusu
 const y=document.createElement('div');y.id='yaz';y.innerHTML='<span></span><u>Gönder</u>';$('#s').append(y);goster(y,S(16)+.1,Z.dur);pat(y,S(16)+.1,{dr:0,s:.85,y:40,ses:0,ease:'power3.out'});const mk=W(16,'marka');FR.push(t=>{const n=cl(Math.floor((t-mk)/.09)+1,0,5);y.firstChild.innerHTML='MARKA'.slice(0,n)+(t%1<.5?'<span style="color:#ff6a3c;font-weight:300">|</span>':'')||'&nbsp;'});for(let i=0;i<5;i++)ses(mk+i*.09,'tik',1.1);
 ses(0,'gum',.8);ses(S(1)-.05,'vu',.6);P.slice(1).forEach(([a,t])=>ses(t,'vu',.95));ses(S(3)+.02,'pop',.5);ses(W(3,'yazma')-.1,'kalem',1.5);ses(ge,'pop',.6);ses(ay,'vu',.9);ses(ay+.65,'gum',.6);ses(S(12)+.5,'pir',.5);
});
