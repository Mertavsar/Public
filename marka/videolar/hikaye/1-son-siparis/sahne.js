let KR=1e9;window.ALTTOP=t=>t<S(1)-.08||(t>KR&&t<S(8)-.2)?-400:t>=W(5,'Ama')-.06&&t<S(6)-.06?850:236;const KO=41,KP=47,KG=71;
kur(async()=>{
 // telefon ekranini 3D telefonun koselerine oturt
 const oturt=async(q,f)=>{const [p0,p1,p2,p3]=await(await fetch('/gecici/'+f+'.json')).json(),w=688,h=1528;
  const [x0,y0]=p0,[x1,y1]=p1,[x2,y2]=p2,[x3,y3]=p3,dx1=x1-x2,dx2=x3-x2,dy1=y1-y2,dy2=y3-y2,sx=x0-x1+x2-x3,sy=y0-y1+y2-y3,n=dx1*dy2-dx2*dy1,g=(sx*dy2-dx2*sy)/n,k=(dx1*sy-sx*dy1)/n;
  const a=x1-x0+g*x1,b=x3-x0+k*x3,d=y1-y0+g*y1,e=y3-y0+k*y3;const z=document.createElement('div');z.style.cssText='position:absolute;left:-7px;top:-7px;width:702px;height:1542px;background:#050506;transform-origin:7px 7px';$(q).before(z);z.style.transform=$(q).style.transform=`matrix3d(${a/w},${d/w},0,${g/w},${b/h},${e/h},0,${k/h},0,0,1,0,${x0},${y0},0,1)`};
 await oturt('#ae','motor');await oturt('#ee','el');await oturt('#he','el2');
 const n=(t,s)=>Math.sin(t*1.7+s)*.5+Math.sin(t*2.9+s*2.3)*.3+Math.sin(t*5.3+s*1.1)*.12;
 // elde kamera: a..b arasi z0->z1 yaklasma + titreme
 const kamera=(q,a,b,z0,z1,g=7,sert=[])=>FR.push(t=>{if(t<a-.1||t>b+.1)return;const u=cl((t-a)/(b-a)),z=lerp(z0,z1,u*u*(3-2*u)*.5+u*.5);let s=0;sert.forEach(x=>{if(t>=x)s+=Math.exp(-(t-x)*7)});const e=g+s*26;$(q).style.transform=`translate(${n(t,1)*e+Math.sin(t*71)*s*9}px,${n(t,4)*e+Math.sin(t*83)*s*9}px) rotate(${n(t,7)*(.12+s*.5)}deg) scale(${z+s*.02})`});
 const gel=(q,t)=>tl.fromTo(q,{opacity:0,y:36},{opacity:1,y:0,duration:.3,ease:'power3.out'},t);
 const [s1,s2,s3,s4,s5,s6,s7,s8]=[1,2,3,4,5,6,7,8].map(i=>S(i)-.06),bit=i=>{const w=Z.satir[i].at(-1);return w.t+w.d};
 // 1 ilk saniye: not ekrani dolduruyor, sonra geri cekilip adresi gosteriyor
 goster('#A',0,s2);const u0=W(1,'Adres')-.35;
 FR.push(t=>{if(t>s2+.1)return;const v=cl((t-u0)/.7),e=v*v*(3-2*v),z=lerp(1.60+.05*t,1.05+.02*(t-u0),e),y=lerp(215,0,e),s=Math.exp(-t*7);$('#as').style.transform=`translate(${n(t,1)*6+Math.sin(t*71)*s*16}px,${y+n(t,4)*6+Math.sin(t*83)*s*16}px) rotate(${n(t,7)*.14+s*.8*Math.sin(t*60)}deg) scale(${z})`});
 ses(0,'vurus',1);ses(0,'titre',1);['a4','a5','a6'].forEach((q,i)=>{if(i)tl.fromTo('#'+q,{opacity:.3},{opacity:1,duration:.12},W(0,['','içerideki','uyanmasın'][i])-.04)});
 gel('#a1',W(1,'Adres')-.1);gel('#a2',W(1,'benim')-.05);ses(W(1,'benim')-.05,'kalp',.9);
 // 2 bina + jenerik, sonra pencere
 const p=s3;goster('#B',s2,p);kamera('#bs',s2,p,1.02,1.2,5);goster('#C',p,s4);kamera('#cs',p,s4,1.04,1.12,5);goster('#yag',0,s4);ses(s2,'vurus',.5);
 const jt=bit(2)+.2;goster('#J',jt,p);tl.fromTo('#j1',{opacity:0,letterSpacing:'.12em'},{opacity:1,letterSpacing:'.2em',duration:1.1,ease:'power2.out'},jt);tl.fromTo('#j2',{opacity:0},{opacity:1,duration:.4},jt+.35);ses(jt,'vurus',1);
 klip('#ci','/gecici/ype/',KP,p+.1,15);ses(W(3,'Çıkarken'),'kalp',.8);
 // 3 koridor, mesaj
 const m=W(4,'Telefon')-.06;goster('#D',s4,m);klip('#di','/gecici/yko/',KO,m-1.7,24);kamera('#ds',s4,m,1.03,1.03,4);for(let i=0;s4+.1+i*.42<m-.1;i++)ses(s4+.1+i*.42,'adim',.7);
 goster('#E',m,s5);const sg=W(4,'Seni')-.12;kamera('#es',m,s5,1.02,1.12,6,[m,sg]);ses(m,'titre',1);gel('#e1',sg);ses(sg,'vurus',.9);const y=sg+1.15;gel('#e2',y);FR.push(t=>$('#e0').textContent=t>=y?'yazıyor…':'çevrimiçi');
 // 4 kapi acilir, bakis ayakkabiya iner, sonra kendi ayagi
 const g=W(5,'Ama')-.06;goster('#F',s5,g);klip('#fi','/gecici/ygi/',KG,s5+.1,Math.max(16,KG/(g-s5-.25)));kamera('#fs',s5,g,1.03,1.06,4);ses(s5+.02,'gicir',1);
 goster('#G',g,s6);kamera('#gs',g,s6,1.04,1.16,6);ses(g,'vurus',1);ses(g+.6,'kalp',.9);ses(g+1.4,'kalp',.9);
 // 5 isim
 goster('#H',s6,s7);const ka=W(6,'Kendi')-.05;kamera('#hs',s6,s7,1.02,1.11,6,[ka]);tl.fromTo('#h2',{opacity:0},{opacity:1,duration:.12},ka);ses(ka,'vurus',1);
 // 6 golge, karanlik, golge yaklasti
 const kr=bit(7)+.25,r=s8-.28;KR=kr;goster('#I',s7,999);kamera('#is',s7,kr,1.08,1.42,5,[]);kamera('#is',r,Z.dur,1.12,1.24,6,[r]);ses(s7,'ugul',1);
 FR.push(t=>{$('#i2').style.opacity=t>=r-.05?1:0});ses(kr,'anahtar',1);ses(kr+.3,'kalp',1);ses(r,'anahtar',.8);ses(r+.02,'vurus',1.2);ses(Z.dur-1,'kalp',.8);
 tl.fromTo('#i3',{opacity:0},{opacity:1,duration:.12},W(8,'Girer'));tl.fromTo('#i5',{opacity:0},{opacity:1,duration:.12},W(8,'kaçar')-.1);tl.fromTo('#i4',{opacity:0},{opacity:1,duration:.12},W(8,'kaçar'));
 // isik kesintileri: [bas, son]
 const kes=[[s2,.05],[s3-.02,.10],[s4,.06],[m-.02,.05],[s5-.02,.14],[s6,.05],[s7,.14],[kr,r-kr]];FR.push(t=>{let k=0;kes.forEach(([a,d])=>{if(t>=a&&t<a+d)k=1});if(t>Z.dur-.12)k=1;$('#kar').style.opacity=k});
 // yagmur
 const c=$('#yag').getContext('2d'),R=rs(5),D=[...Array(260)].map(()=>[R()*1240-80,R()*2200,R()*.7+.3,R()]);
 FR.push(t=>{if(t>=s4)return;c.clearRect(0,0,1080,1920);D.forEach(([x,y0,d,o])=>{const v=2600*d+900,y=(y0+t*v)%2200-140,l=40+80*d;c.strokeStyle=`rgba(190,205,230,${.05+.13*o*d})`;c.lineWidth=1+1.6*d;c.beginPath();c.moveTo(x+y*.06,y);c.lineTo(x+(y+l)*.06,y+l);c.stroke()})});
 // film tanesi
 const gc=$('#gr').getContext('2d'),T=[0,1,2,3].map(k=>{const r=rs(k+11),e=document.createElement('canvas');e.width=256;e.height=256;const x=e.getContext('2d'),im=x.createImageData(256,256);for(let i=0;i<im.data.length;i+=4){im.data[i]=im.data[i+1]=im.data[i+2]=r()*255;im.data[i+3]=255}x.putImageData(im,0,0);return e});
 FR.push(t=>{const f=Math.floor(t*24),r=rs(f),e=T[f%4],ox=-r()*256,oy=-r()*256;for(let x=ox;x<668;x+=256)for(let y=oy;y<1088;y+=256)gc.drawImage(e,x,y)});
});
