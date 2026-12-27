window.ALTTOP=()=>236;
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
 const [s3,s4,s5,s6,s7]=[3,4,5,6,7].map(i=>S(i)-.06);
 // 1 motor
 goster('#A',0,s3);kamera('#as',0,s3,1.02,1.10,6,[0.02]);ses(0,'vurus',.8);ses(0,'titre',.8);
 gel('#a2',W(0,'evimdi')-.35);ses(W(0,'evimdi')-.35,'tik',.8);gel('#a3',S(2)+.15);ses(S(2)+.15,'titre',.6);
 // 2 bina, sonra pencere
 const p=W(3,'Salonun')-.08;goster('#B',s3,p);kamera('#bs',s3,p,1.03,1.16,5);goster('#C',p,s4);kamera('#cs',p,s4,1.04,1.10,5);goster('#yag',0,s4);
 klip('#ci','/gecici/pe/',48,p+.1,18);ses(p,'vurus',.75);ses(W(3,'Çıkarken'),'kalp',.7);
 // 3 koridor
 const m=W(4,'Telefon')-.06;goster('#D',s4,m);klip('#di','/gecici/ko/',42,m-1.75,24);kamera('#ds',s4,m,1.03,1.03,4);for(let i=0;i<4;i++)ses(s4+.1+i*.42,'adim',.7);
 goster('#E',m,s5);kamera('#es',m,s5,1.02,1.10,6,[m,W(4,'Seni')]);ses(m,'titre',1);gel('#e1',W(4,'Seni')-.12);ses(W(4,'Seni')-.12,'vurus',.9);const y=W(4,'gördüm')+.55;gel('#e2',y);FR.push(t=>$('#e0').textContent=t>=y?'yazıyor…':'çevrimiçi');
 // 4 kapi aciliyor, bakis ayakkabiya iner
 const g=W(5,'Ayağımdakinin')-.08;goster('#F',s5,g);klip('#fi','/gecici/gi/',72,s5+.1,Math.max(16,72/(g-s5-.35)));kamera('#fs',s5,g,1.03,1.04,4);ses(s5+.02,'gicir',1);
 goster('#G',g,s6);kamera('#gs',g,s6,1.04,1.16,6);ses(g,'vurus',1);ses(g+.55,'kalp',.9);ses(g+1.35,'kalp',.9);
 // 5 isim
 goster('#H',s6,s7);kamera('#hs',s6,s7,1.02,1.11,6,[W(6,'Kendi')]);tl.fromTo('#h2',{opacity:0},{opacity:1,duration:.12},W(6,'Kendi')-.05);ses(W(6,'Kendi')-.05,'vurus',1);
 // 6 secim: isik gider gelir, golge yaklasir
 const q=W(7,'Yoruma')-.05,r=W(7,'İkinci');goster('#I',s7,999);kamera('#is',s7,Z.dur,1.03,1.12,5,[r+.2]);ses(s7,'ugul',1);
 FR.push(t=>{$('#i2').style.opacity=t>=r+.2?1:0});
 tl.fromTo('#i3',{opacity:0},{opacity:1,duration:.12},W(7,'Girer'));tl.fromTo('#i5',{opacity:0},{opacity:1,duration:.12},W(7,'kaçar')-.1);tl.fromTo('#i4',{opacity:0},{opacity:1,duration:.12},W(7,'kaçar'));
 ses(r-.12,'anahtar',1);ses(r+.2,'anahtar',.8);ses(r+.22,'vurus',1.1);ses(r+.9,'kalp',.8);
 // isik kesintileri: [bas, son]
 const kes=[[s3,.05],[m-.02,.05],[s5-.02,.10],[s6,.05],[s7,.10],[r-.12,.32]];FR.push(t=>{let k=0;kes.forEach(([a,d])=>{if(t>=a&&t<a+d)k=1});if(t>Z.dur-.12)k=1;$('#kar').style.opacity=k});
 // yagmur
 const c=$('#yag').getContext('2d'),R=rs(5),D=[...Array(260)].map(()=>[R()*1240-80,R()*2200,R()*.7+.3,R()]);
 FR.push(t=>{if(t>=s4)return;c.clearRect(0,0,1080,1920);D.forEach(([x,y0,d,o])=>{const v=2600*d+900,y=(y0+t*v)%2200-140,l=40+80*d;c.strokeStyle=`rgba(190,205,230,${.05+.13*o*d})`;c.lineWidth=1+1.6*d;c.beginPath();c.moveTo(x+y*.06,y);c.lineTo(x+(y+l)*.06,y+l);c.stroke()})});
 // film tanesi
 const gc=$('#gr').getContext('2d'),T=[0,1,2,3].map(k=>{const r=rs(k+11),e=document.createElement('canvas');e.width=256;e.height=256;const x=e.getContext('2d'),im=x.createImageData(256,256);for(let i=0;i<im.data.length;i+=4){im.data[i]=im.data[i+1]=im.data[i+2]=r()*255;im.data[i+3]=255}x.putImageData(im,0,0);return e});
 FR.push(t=>{const f=Math.floor(t*24),r=rs(f),e=T[f%4],ox=-r()*256,oy=-r()*256;for(let x=ox;x<668;x+=256)for(let y=oy;y<1088;y+=256)gc.drawImage(e,x,y)});
});
