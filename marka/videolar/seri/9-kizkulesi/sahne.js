window.ALTTOP=t=>(t>=S(2)-.05&&t<S(3)-.05)||(t>=W(5,'uzun')-.05&&t<S(6)-.05)?926:1490;
kur(()=>{
 const yaz=(q,t,y=26)=>tl.fromTo(q,{opacity:0,y},{opacity:1,y:0,duration:.45,ease:'power3.out'},t);
 const daktilo=(q,m,a,b)=>FR.push(t=>{$(q).textContent=m.slice(0,Math.floor(cl((t-a)/(b-a))*m.length))});
 // yatay perde: asagidan yukari acar
 const perde=(o,c,a,b)=>{const x={v:0};tl.fromTo(x,{v:0},{v:1,duration:b-a,ease:'power2.inOut'},a);FR.push(()=>{const y=1920*(1-x.v);$(o).style.clipPath=`inset(${y}px 0 0 0)`;$(c).style.top=y-2+'px';$(c).style.opacity=x.v>0&&x.v<1?1:0})};
 // x,y odagini (1080 genislikli resimde) panelin ortasina koyar, g: gorunen genislik
 const koy=(im,x,y,g)=>{const s=1080/g;im.style.width=1080*s+'px';im.style.left=540-x*s+'px';im.style.top=478-y*s+'px'};
 // 1 kanit: goruntunun altindan model cikiyor
 goster('#A',0,S(1));tl.fromTo('#az',{scale:1.02},{scale:1.13,duration:S(1),ease:'none'},0);
 perde('#at','#ac',W(0,'değil')-.1,W(0,'cümleyle')+.2);ses(W(0,'değil')-.05,'vu',.4);
 // 2 istek, sonra kurulus
 goster('#B',S(1),S(2));tl.fromTo('#bt',{opacity:.35},{opacity:1,duration:.6},W(1,'Blender')-.5);
 daktilo('#b1','“Kız Kulesi yap, gerçekçi olsun.”',S(1),W(1,'dedim')+.1);perde('#bi','#bc',W(1,'Blender')+.1,E(1)-.35);
 // 3 ayni yer, iki goruntu
 goster('#C',S(2),S(3)-.05);
 KARS.forEach(([k,a,b],i)=>{
  const d=document.createElement('div');d.className='k';
  d.innerHTML='<div class="ya" style="top:0"><img src="/gecici/ge/ilk.jpg"><div class="et" style="top:236px">Claude’un yaptığı</div></div><div class="ya" style="top:964px"><img src="/gecici/ge/foto.jpg"><div class="et" style="top:110px">Gerçek fotoğraf</div></div>';
  $('#C').append(d);const m=$$('img',d);koy(m[0],...a);koy(m[1],...b);
  const t0=i?W(2,k)-.06:S(2),t1=i<KARS.length-1?W(2,KARS[i+1][0])-.06:S(3);
  goster(d,t0,t1);m.forEach(e=>tl.fromTo(e,{scale:1},{scale:1.04,x:-22,y:-19,duration:t1-t0,ease:'none'},t0));if(i)ses(t0,'pop',.35)});
 // 4 fotografi verdim
 goster('#D',S(3)-.05,S(4)-.12);tl.fromTo('#df',{scale:1.02},{scale:1.1,duration:E(3)-S(3),ease:'none'},S(3));yaz('#d0',S(3)+.1);
 daktilo('#d1','“Buna benzet.”',W(3,'Buna')-.1,W(3,'dedim')+.05);
 // 5 sonuc
 goster('#E',S(4)-.12,W(5,'uzun')-.05);const x={v:0};tl.fromTo(x,{v:0},{v:1086,duration:.5,ease:'power2.inOut'},S(4)-.12);
 FR.push(()=>{$('#ei').style.clipPath=`inset(0 ${1080-x.v}px 0 0)`;$('#ec').style.left=x.v-2+'px'});ses(S(4),'vu',.5);yaz('#e1',S(4)+.1);
 // 6 yan yana
 goster('#F',W(5,'uzun')-.05,S(6)-.05);koy($('#fa'),...FOTO);koy($('#fb'),...SON);yaz('#f2',W(5,'uzun')+.1,40);
 // 7 son
 goster('#G',S(6)-.05,999);yaz('#g1',S(6)+.1);
 klip('#es','/gecici/ge/an/',KN,S(4),24);klip('#gs','/gecici/ge/an/',KN,S(6)-1.2,24);
});
