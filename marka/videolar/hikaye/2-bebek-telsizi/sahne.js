window.ALTTOP=t=>250;
kur(async()=>{
 const bit=i=>{const w=Z.satir[i].at(-1);return w.t+w.d},B=i=>S(i)-.06,KAD=[0,15,20];
 // duzlemi 3D ekranin koselerine oturt
 const oturt=async(q,f,w,h)=>{const [[x0,y0],[x1,y1],[x2,y2],[x3,y3]]=await(await fetch('gorsel/'+f+'.json')).json(),dx1=x1-x2,dx2=x3-x2,dy1=y1-y2,dy2=y3-y2,sx=x0-x1+x2-x3,sy=y0-y1+y2-y3,n=dx1*dy2-dx2*dy1,g=(sx*dy2-dx2*sy)/n,k=(dx1*sy-sx*dy1)/n;
  $(q).style.transform=`matrix3d(${(x1-x0+g*x1)/w},${(y1-y0+g*y1)/w},0,${g/w},${(x3-x0+k*x3)/h},${(y3-y0+k*y3)/h},0,${k/h},0,0,1,0,${x0},${y0},0,1)`};
 await oturt('#ce','cihaz',744,834);await oturt('#te','telefon',688,1528);
 const n=(t,s)=>Math.sin(t*1.7+s)*.5+Math.sin(t*2.9+s*2.3)*.3+Math.sin(t*5.3+s*1.1)*.12;
 const kamera=(q,a,b,z0,z1,g=6,sert=[],y0=0,y1=0,x0=0,x1=0)=>FR.push(t=>{if(t<a-.1||t>b+.1)return;const u=cl((t-a)/(b-a)),e=u*u*(3-2*u)*.5+u*.5,z=lerp(z0,z1,e);let s=0;sert.forEach(x=>{if(t>=x)s+=Math.exp(-(t-x)*7)});const m=g+s*24;$(q).style.transform=`translate(${lerp(x0,x1,e)+n(t,1)*m+Math.sin(t*71)*s*9}px,${lerp(y0,y1,e)+n(t,4)*m+Math.sin(t*83)*s*9}px) rotate(${n(t,7)*(.12+s*.5)}deg) scale(${z+s*.02})`});
 const PZ=[],pz=(t,d,g=1)=>{PZ.push([t,d,g]);ses(t,'parazit',.5*g)};   // parazit ani
 // telsizdeki ses cubuklari
 const N=11,cu=[...Array(N)].map((_,i)=>{const e=document.createElement('div');e.className='cu';e.style.left=132+i*44+'px';e.style.height='240px';$('#ce').append(e);return e});
 const sesli=t=>{let k=.06;[0,4].forEach(i=>{if(t>=S(i)-.03&&t<bit(i)+.1)k=i?.55:1});if(t>=S(4)&&t<S(5))k=Math.max(k,.5);return k};
 FR.push(t=>{const k=sesli(t),f=Math.floor(t*14);cu.forEach((e,i)=>{const r=rs(f*31+i)(),v=k*(1-Math.abs(i-(N-1)/2)/8)*(.45+.55*r);e.style.transform=`scaleY(${Math.max(.05,v)})`;e.style.background=v>.55?'#ff5a3c':v>.3?'#ffc53d':'#7fae9c'})});
 // 0-1 telsiz
 FR.push(t=>{$('#A').style.display=t<B(2)||(t>=B(4)&&t<B(5))?'block':'none'});kamera('#as',0,B(1),1.42,1.5,6,[0],150,150);kamera('#as',B(1),B(2),1.2,1.08,5,[],60,0);ses(0,'parazit',.8);ses(0,'nefes',.8);ses(B(1),'vurus',.9);
 // 2-3 yatak odasi, jenerik, goz kapaklari
 goster('#yk',B(2),B(4));kamera('#ys',B(2),B(3),1.02,1.12,5);kamera('#ys',B(3),B(4),1.16,1.3,14,[],0,40,0,-60);
 const jt=bit(2)+.08;goster('#J',jt,B(3)-.1);tl.fromTo('#j1',{opacity:0,letterSpacing:'.10em'},{opacity:1,letterSpacing:'.16em',duration:.45,ease:'power2.out'},jt);tl.fromTo('#j2',{opacity:0},{opacity:1,duration:.3},jt+.15);ses(jt,'vurus',1);
 FR.push(t=>{const a=B(3),b=B(4),u=cl((t-a)/(b-a));let k=0;if(t>=a){k=.35+.25*Math.sin(u*9)+.4*Math.exp(-(((u-.45)/.07)**2))+.5*Math.exp(-(((u-.97)/.05)**2))+.4*Math.exp(-(((u-.02)/.05)**2))}$('#g1').style.transform=`translateY(${lerp(-960,0,cl(k))}px)`;$('#g2').style.transform=`translateY(${lerp(960,0,cl(k))}px)`;$('#ys').style.filter=t>=a?`blur(${2+7*cl(k)}px)`:'none'});
 ses(B(3),'kalp',.9);ses(W(3,'Başım'),'kalp',1);ses(W(3,'Başım')+.8,'kalp',1);ses(W(3,'gözümü')+.2,'kalp',.9);
 // 4 ninni
 kamera('#as',B(4),B(5),1.05,1.42,6,[],0,130);ses(B(4),'ninni',1);ses(S(11)-.35,'ninnison',1);
 // 5-7 telefon
 const kes=B(7);goster('#T',B(5),B(8));kamera('#ts',B(5),kes,1.05,1.2,6);kamera('#ts',kes,B(8),1.22,1.26,6,[kes]);ses(B(5),'cal',.8);ses(kes,'hat',1);
 const ac=W(5,'Eve')-.2;FR.push(t=>{const s=Math.max(0,Math.floor((t-ac)*1.0));$('#td').textContent=t<ac?'aranıyor…':t<kes?`00:0${Math.min(9,s)}`:'Arama sonlandı';$('#td').style.color=t<kes?'#a3a9b2':'#ff5a4a'});ses(W(6,'O')-.1,'ugul',1);
 // 8-10 bebek
 const g=W(8,'Gülüyor')-.08,ir=B(8);goster('#b1',ir,g);kamera('#b1 .sal',ir,g,1.02,1.16,0,[],0,-10);pz(ir,.3);
 goster('#b2',g,B(10));kamera('#b2 .sal',g,B(10),1.0,1.22,0,[],0,30);ses(g,'vurus',.8);
 goster('#b3',B(10),B(12));kamera('#b3 .sal',B(10),B(12),1.0,1.07,0);pz(B(10),.12,.6);ses(S(11)+.4,'kalp',1);ses(S(11)+1.3,'kalp',1);
 // 12-14 kamera doner
 const pk=W(13,'Kapıda');goster('#pa',B(12),pk+.25);FR.push(t=>{if(t<B(12)-.05||t>pk+.3)return;const N=[[B(12)+.5,0],[W(13,'Beşiği')+.1,9],[W(13,'Dolabı')-.1,17],[W(13,'Dolabı')+.7,25],[pk,39]];let i=0;for(let k=0;k<4;k++){const [a,x]=N[k],[b,y]=N[k+1];if(t>=a)i=Math.round(lerp(x,y,cl((t-a)/(b-a))))}const im=$('#pi'),s=`gorsel/pan/${String(i).padStart(4,'0')}.jpg`;if(im.dataset.s!==s){im.dataset.s=s;im.src=s;BEK.push(im.decode().catch(()=>{}))}});
 pz(B(12),.12,.5);for(let t=B(12)+.5;t<pk-.2;t+=.62)ses(t,'servo',.8);ses(pk,'anahtar',.8);
 goster('#kp',pk+.25,B(16));kamera('#kp .sal',pk+.25,B(15),1.08,1.2,0,[],-70,-150);kamera('#kp .sal',B(15),B(16),1.3,1.42,0,[B(15)],-130,-150);pz(pk+.25,.15,.6);ses(B(15),'nefes',1);ses(B(15),'vurus',.9);
 // 16-17 kapi acilir
 const o=B(16),y=W(17,'Arkama')-.08;goster('#oda',o,B(18));FR.push(t=>{$('#o2').style.opacity=t>=y?1:0});kamera('#os',o,y,1.02,1.2,7);kamera('#os',y,B(18),1.04,1.14,7,[y],20,40);ses(o,'gicir',1);ses(y,'vurus',.9);ses(y+.7,'kalp',1);ses(y+1.4,'kalp',1);
 // 18-20 ekranda iki kisi
 const e=B(18),r=B(19),u=B(20);goster('#k1',e,r);kamera('#k1 .sal',e,r,1.0,1.14,0);pz(e,.2,.7);
 goster('#k2',r,u);const ku=W(19,'Kulağıma')-.1;kamera('#k2 .sal',r,ku,1.0,1.1,0,[r]);kamera('#k2 .sal',ku,u,1.75,1.95,0,[ku],270,300,40,40);pz(r-.12,.2,1.2);ses(r,'vurus',1.3);ses(r,'ciglik',.7);
 goster('#k3',u,999);kamera('#k3 .sal',u,B(21),1.06,1.32,0,[u],20,120,30,120);kamera('#k3 .sal',B(21),Z.dur,1.34,1.5,0,[],120,40,120,150);pz(u-.1,.16,1.2);ses(u,'nefes',1);ses(u+.05,'vurus',1.3);ses(bit(20)+.3,'kalp',1);ses(B(21),'ugul',1);
 goster('#Q',B(21),999);[['#i3',W(21,'Arkama')],['#i5',W(21,'kızıma')-.1],['#i4',W(21,'kızıma')]].forEach(([q,t])=>tl.fromTo(q,{opacity:0},{opacity:1,duration:.12},t));ses(Z.dur-1,'kalp',.8);
 // telsiz ekrani ustu
 const IR=[[ir,o],[e,B(21)]];FR.push(t=>{$('#hud').style.display=IR.some(([a,b])=>t>=a&&t<b)?'flex':'none';$('#hs').textContent=t<e?'02:51':'02:53';$('#hud i').style.opacity=t%1<.6?1:.15});
 FR.push(t=>{const a=$('#alt');a.className=KAD.some(i=>t>=S(i)-.05&&t<S(i+1)-.1)?'kad':''});
 // parazit, karanlik kesmeler, tane
 const pc=$('#pz').getContext('2d'),im=pc.createImageData(270,480);FR.push(t=>{const irde=IR.some(([a,b])=>t>=a&&t<b)||t>=e;let k=irde?.10:0;PZ.forEach(([a,d,g])=>{if(t>=a&&t<a+d)k=.95*Math.min(1,g)});if(irde&&rs(Math.floor(t*8)+3)()>.95)k=Math.max(k,.3);$('#pz').style.opacity=k?1:0;if(!k)return;const R=rs(Math.floor(t*30)+7),bant=R()*480;for(let j=0,p=0;j<480;j++){const s=Math.abs(j-bant)<14?1.8:1;for(let i=0;i<270;i++,p+=4){const v=R()*255;im.data[p]=im.data[p+1]=im.data[p+2]=v;im.data[p+3]=255*Math.min(1,k*s)*(k>.5?.9:R())}}pc.putImageData(im,0,0)});
 const kk=[[B(2),.06],[B(4),.05],[B(5),.05],[o,.22],[e-.02,.05],[u-.02,.06]];FR.push(t=>{let k=0;kk.forEach(([a,d])=>{if(t>=a&&t<a+d)k=1});if(t>Z.dur-.12)k=1;$('#kar').style.opacity=k});
 const gc=$('#gr').getContext('2d'),T=[0,1,2,3].map(k=>{const r=rs(k+11),c=document.createElement('canvas');c.width=c.height=256;const x=c.getContext('2d'),m=x.createImageData(256,256);for(let i=0;i<m.data.length;i+=4){m.data[i]=m.data[i+1]=m.data[i+2]=r()*255;m.data[i+3]=255}x.putImageData(m,0,0);return c});
 FR.push(t=>{const f=Math.floor(t*24),r=rs(f),c=T[f%4],ox=-r()*256,oy=-r()*256;for(let x=ox;x<668;x+=256)for(let y=oy;y<1088;y+=256)gc.drawImage(c,x,y)});
});
