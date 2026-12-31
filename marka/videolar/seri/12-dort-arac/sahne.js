// Kesim matı üstünde yırtık kağıt başlık, bantlı kartlar. Bütün görüntüler araçların kendi örnekleri.
window.ALTTOP=()=>1208;
const G='/gecici/dort/g/',sah=$('#sah'),D=(h,p=sah)=>{const e=document.createElement('div');e.innerHTML=h.trim();const x=e.firstChild;p.append(x);return x};
let sd=3;const yirtik=e=>{const R=rs(sd++),P=[];const n=26,k=9;for(let i=0;i<=n;i++)P.push([i/n*100+'%',R()*k+'px']);for(let i=1;i<6;i++)P.push([`calc(100% - ${R()*k}px)`,i/6*100+'%']);for(let i=n;i>=0;i--)P.push([i/n*100+'%',`calc(100% - ${R()*k}px)`]);for(let i=5;i>0;i--)P.push([R()*k+'px',i/6*100+'%']);e.style.clipPath='polygon('+P.map(x=>x.join(' ')).join(',')+')'};
// ortalanmis kagit: cx, ust
const kagit=(h,cx,y,c='p',st='')=>{const g=D(`<div class="g" style="left:${cx}px;top:${y}px"><div class="${c}" style="${st}">${h}</div></div>`);yirtik(g.firstChild);g.style.marginLeft=-g.offsetWidth/2+'px';return g};
const kart=(x,y,w,h,ic='',c='')=>D(`<div class="m ${c}" style="left:${x}px;top:${y}px;width:${w}px;height:${h}px">${ic||'<img>'}</div>`);
const N={pg:[120,20],act:[225,25],ates:[120,20],portal:[120,20],delik:[120,20],red_riding_hood:[115,10.7],little_horse:[156,11],linear_algebra:[106,10.4],perkform:[82,12],ais:[228,10],bee:[67,12],octopus:[65,12],scorpion:[66,12],v8a:[102,30],v8b:[63,30]};
const film=(k,ad,t0,bas=0,hiz=1,don=true)=>{const[n,f]=N[ad];klip($('img',k),G+ad+'/',n,t0-bas/f/hiz,f*hiz,don)};
const nefes=(e,a,b,s0=1,s1=1.07)=>tl.fromTo($$('img',e),{scale:s0},{scale:s1,duration:b-a,ease:'none'},a);
const gel=(e,a,b,r=0,o={})=>{goster(e,a,b);pat(e,a,{r,dr:o.dr??(r>0?7:-7),s:o.s??.55,y:o.y??90,d:.42,ses:o.ses??'pop',g:o.g??.7,ease:'back.out(1.5)'});if(o.cik!==0)tl.to(e,{y:'-=70',opacity:0,scale:.94,duration:.13,ease:'power2.in'},b-.13)};
const tikS='<svg viewBox="0 0 24 24"><path d="M4 13l5.5 5.5L20.500 6" pathLength="1" fill="none" stroke="#1f9d6b" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="1" stroke-dashoffset="1"/></svg>';
const AD=['Pixelfx','Papermorph','Scroll-craft','Teardown'];
function liste(a,b,sira,{son=false,bas='4 ücretsiz araç'}={}){const g=kagit(`<h2>${bas}</h2>`+AD.map((x,i)=>`<div class="r"><u></u><i>${i+1}</i><span>${i<sira||son?x:i==sira?x:'? ? ?'}</span>${tikS}</div>`).join(''),540,430,'ls');gel(g,a,b,-1.5,{ses:'kagit',g:.9});
 $$('.r',g).forEach((r,i)=>{const u=$('u',r),p=$('path',r);gsap.set(u,{scaleX:0});if(son){tl.to(p,{strokeDashoffset:0,duration:.16},a+.3+i*.16);ses(a+.3+i*.16,'tik',1.4)}else{if(i<sira)gsap.set(p,{strokeDashoffset:0});if(i==sira){tl.to(u,{scaleX:1,duration:.26,ease:'power2.out'},a+.26);ses(a+.26,'kalem',1.6)}}});return g}
function soru(a,b,y,m,t0,t1){const q=D(`<div class="q" style="top:${y}px"><span></span><b><svg width="54" height="54" viewBox="0 0 24 24"><path d="M12 19V5M5.500 11.500 12 5l6.500 6.500" fill="none" stroke="#fff" stroke-width="2.600" stroke-linecap="round" stroke-linejoin="round"/></svg></b></div>`);gel(q,a,b,0,{y:60,s:.9});const s=$('span',q);FR.push(t=>{const n=Math.floor(cl((t-t0)/(t1-t0))*m.length);s.textContent=m.slice(0,n)+(t<t1+.1?'|':'')});for(let t=t0;t<t1;t+=.09)ses(t,'tik',.55);tl.to($('b',q),{scale:.84,duration:.08,yoyo:true,repeat:1},t1+.1);ses(t1+.1,'kap',.7);return q}

kur(async()=>{
 // icerik yukari alinir, altta avatar konusur
 sah.style.cssText='position:absolute;inset:0;transform-origin:540px 0;transform:translateY(-62px) scale(.9)';
 {const agiz=await(await fetch('agiz.json')).json(),i=[3,7,10,13].map(S),son=S(16),so=[[S(0)+1.3,S(1)],[S(6),S(6)+.9],[S(14),W(14,'sana')]],sasi=[[S(2),S(3)],[S(5),S(6)],[S(13)-.1,S(14)],[S(15),S(16)],[S(17),Z.dur]];
  const ic=(L,t,h=.18)=>Math.max(0,...L.map(([a,b])=>Math.min(ss(a-h,a+.05,t),1-ss(b-h,b,t))));
  const yukari=i.map(a=>[a+.15,a+1.05]).concat([[W(5,'portal'),S(6)],[S(15)+.1,S(15)+1.2]]);
  const ciz=avatar($('#s'),{x:110,y:1262,g:860,agiz,Z,bak:t=>[.35*Math.sin(t*.8)*(1-ic(yukari,t)),-1.25*ic(yukari,t)],kas:t=>Math.max(ic(so,t),.8*ic(sasi,t)),egil:t=>4*ic(so,t)-3*ic(sasi,t)});FR.push(ciz)}
 FR.push(t=>{mat.style.transform=`translate(${Math.sin(t*.23)*22}px,${-(t*7)%36}px)`});
 const e=i=>S(i)-.06,U=230;
 // 0-2 acilis: dort ornek ayni anda
 {const b=e(3),L=[['bee',60,560,470,390,-2,28],['ates',550,560,470,390,2,20],['perkform',60,975,470,390,1.5,8],['red_riding_hood',550,975,470,390,-1.5,52]];
  L.forEach(([ad,x,y,w,h,r,f],i)=>{const k=kart(x,y,w,h,'',ad=='ates'?'px':'');film(k,ad,0,f);nefes(k,0,b,1.02,1.12);goster(k,0,b);gsap.set(k,{rotation:r});tl.fromTo(k,{scale:.95,y:16},{scale:1,y:0,duration:.4,ease:'back.out(1.8)'},.02+i*.07);tl.to(k,{opacity:0,y:-70,duration:.13},b-.13)});
  ses(.02,'vu',1);ses(.12,'pop',.6);ses(.26,'pop',.6);
  const t=kagit("Claude'a bunları<br><em>yaptırabilirsin</em>",540,U,'p','font-size:112px');goster(t,0,b);gsap.set(t,{rotation:-1.5});tl.fromTo(t,{scale:.92},{scale:1,duration:.35,ease:'back.out(2)'},0);tl.to(t,{opacity:0,y:-70,duration:.13},b-.13);
  const x=kagit('dördü de ücretsiz',540,908,'e','font-size:62px');gel(x,W(1,'dördü')-.04,W(2,0)-.05,3,{ses:'damga',g:.6});
  const y=kagit('4. araca dikkat',540,908,'e','font-size:62px;background:#ffcf5c;color:#1b1f22');gel(y,W(2,0)-.03,b,-3,{ses:'damga',g:.6})}
 const bas=(i,j,ad)=>{const g=kagit(ad,540,U,'p','font-size:104px');gel(g,e(i),e(j),-1.5,{ses:0});return g};
 // 1 Pixelfx
 liste(e(3),e(4),0);bas(4,7,'Pixelfx');
 {const k=kart(100,440,880,930,'','px');film(k,'pg',e(4));nefes(k,e(4),e(5),1,1.09);gel(k,e(4),e(5),0);
  const x=kagit('0 efekt',540,1250,'e','font-size:92px'),tt=W(4,'iki');x.firstChild.textContent='244 efekt';x.style.marginLeft=-x.offsetWidth/2+'px';gel(x,tt-.05,e(5),-3,{ses:'damga',g:.8});FR.push(t=>{x.firstChild.textContent=Math.round(244*ss(0,.8,t-tt))+' efekt'})}
 [['ates','Ateş'],['portal','portal'],['delik','kara']].forEach(([ad,w],i)=>{const a=W(5,w)-.05,b=i<2?W(5,['portal','kara'][i])-.05:e(6),k=kart(70,440,940,930,'','px');film(k,ad,a,30);nefes(k,a,b,1,1.14);gel(k,a,b,[-1.5,1.5,-1][i],{ses:'gum',g:.35,s:.8,y:0,cik:0})});
 {const k=kart(148,440,784,852,'','px');film(k,'act',e(6),20);gel(k,e(6),e(7),1);const q=W(6,'Yenisini');soru(q-.05,e(7),1010,'Alevli bir kılıç efekti yap',q+.05,q+.75)}
 // 2 Papermorph
 liste(e(7),e(8),1);bas(8,10,'Papermorph');
 {const m=W(8,'sana')-.05,a=e(8),k=kart(190,440,700,930,`<img src="${G}raf.jpg" style="object-position:50% 0;height:128.500%">`);gel(k,a,m,-1.5);tl.fromTo($('img',k),{y:0},{y:-250,duration:m-a,ease:'power1.inOut'},a);
  const K=[['red_riding_hood',55,430,970,500,-1,0],['little_horse',55,950,475,420,1.5,30],['linear_algebra',550,950,475,420,-1.5,50]];K.forEach(([ad,x,y,w,h,r,f],i)=>{const t=[m,W(8,'sesli')-.05,W(8,'hareketli')-.05][i],c=kart(x,y,w,h);film(c,ad,m,f,1.1);nefes(c,t,e(9),1,1.08);gel(c,t,e(9),r)});
  const c=kart(55,440,970,930);film(c,'red_riding_hood',e(9),66,1.2);nefes(c,e(9),e(10),1.02,1.14);gel(c,e(9),e(10),0)}
 // 3 Scroll-craft
 liste(e(10),e(11),2);bas(11,13,'Scroll-craft');
 {const o=e(12),a=e(11),k=kart(55,430,970,546),c=kart(55,1000,970,390);film(k,'perkform',a,9,.62);film(c,'ais',a,0,1);gel(k,a,o,0);gel(c,a+.5,o,0);
  const f=kart(55,440,970,930);film(f,'perkform',o,10,.3,false);nefes(f,o,e(13),1,1.1);$('img',f).style.objectPosition='78% 50%';gel(f,o,e(13),0);const x=kagit('kendi fotoğrafınla ücretsiz',540,1290,'e','font-size:60px');gel(x,W(12,'fotoğraflarını')-.05,e(13),-2,{ses:'damga',g:.7})}
 // 4 Teardown
 liste(e(13),e(14),3);bas(14,16,'Teardown');
 {const a=e(14),b=W(14,'sana')-.05,c=W(14,'üç')-.05,d=e(15),t2=W(15,'Toplaması')-.05;
  soru(a,b,470,'Motor nasıl çalışıyor?',a+.25,b-.35);const o=kart(130,760,820,600);film(o,'v8a',a,0,.8);nefes(o,a,b,1,1.06);gel(o,a+.12,b,1.5);
  const k=kart(40,440,1000,930);film(k,'v8b',b,0,.9,false);gel(k,b,c,0,{ses:'gum',g:.5});const l=kart(40,440,1000,930);film(l,'v8a',c,40,1,false);gel(l,c,d,0,{ses:'vu',g:.8});
  const p=kart(40,440,1000,930);film(p,'bee',d,18,1.1);nefes(p,d,t2,1.12,1.3);gel(p,d,t2,0,{ses:'gum',g:.7});const r=kart(40,440,1000,930);film(r,'bee',t2,44,1,false);nefes(r,t2,e(16),1.22,1.12);gel(r,t2,e(16),0,{ses:'vu',g:.8})}
 // kapanis: yoruma ARAÇ yaz, dordu de gelsin
 {const a=e(16),b=e(17),t=kagit('Yoruma <em>ARAÇ</em> yaz',540,U+20,'p','font-size:112px');gel(t,a,b,-1.5,{ses:'kagit'});soru(a+.1,b,1130,'ARAÇ',W(16,'araç'),W(16,'araç')+.4);
  [['bee',60,500,470,300,-2,40],['portal',550,500,470,300,2,20],['perkform',60,815,470,300,1.5,14],['v8a',550,815,470,300,-1.5,10]].forEach(([ad,x,y,w,h,r,f],i)=>{const k=kart(x,y,w,h,'',ad=='portal'?'px':'');film(k,ad,a,f);gel(k,a+i*.05,b,r,{ses:0})})}
 liste(e(17),Z.dur+1,4,{son:true,bas:'Dördü de sana gelsin'});
});
