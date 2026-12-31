// Mert'in boyama tarzi cizim avatari (fotograf kullanilmaz, hepsi koddan cizilir). Arayuz avatar.js ile ayni.
window.avatar=(hedef,{x=0,y=0,g=800,agiz,Z,bak=()=>[0,0],kas=()=>0,egil=()=>0})=>{
const W=800,H=700,Q=1.5;let sd=7;const R=()=>((sd=(sd*16807)%2147483647)/2147483647),rr=(a,b)=>a+(b-a)*R();
const yeni=()=>{const c=document.createElement('canvas');c.width=W*Q;c.height=H*Q;const k=c.getContext('2d');k.scale(Q,Q);k.lineCap='round';return[c,k]};
const P=s=>new Path2D(s),dol=(k,p,f)=>{k.fillStyle=f;k.fill(p)};
const yum=(k,p,f,b,a=1,m='source-over')=>{k.save();k.filter=`blur(${b*Q}px)`;k.globalAlpha=a;k.globalCompositeOperation=m;dol(k,p,f);k.restore()};
const el=(cx,cy,rx,ry,r=0)=>{const p=new Path2D();p.ellipse(cx,cy,rx,ry,r,0,7);return p};
const lin=(k,a,b,c,d,...s)=>{const l=k.createLinearGradient(a,b,c,d);s.forEach(([o,f])=>l.addColorStop(o,f));return l};
const icinde=(k,p,f)=>{k.save();k.clip(p);f();k.restore()};
// kil: bolge icinden rastgele kok, yon fonksiyonu ile kivrilan tel
const kil=(k,p,[x0,y0,x1,y1],n,yon,boy,renk,kal=1.1,yog)=>{k.save();for(let i=0;i<n;i++){const a=rr(x0,x1)/2,b=rr(y0,y1)/2;if(!k.isPointInPath(p,a*Q,b*Q)||(yog&&R()>yog(a,b)))continue;
 const t=yon(a,b)+rr(-.28,.28),L=boy(a,b)*rr(.6,1.2),e=t+rr(-.5,.5);k.strokeStyle=renk(a,b);k.lineWidth=kal*rr(.55,1.25);k.globalAlpha=rr(.45,.95);k.beginPath();k.moveTo(a,b);k.quadraticCurveTo(a+Math.cos(t)*L*.55,b+Math.sin(t)*L*.55,a+Math.cos(t)*L*.6+Math.cos(e)*L*.4,b+Math.sin(t)*L*.6+Math.sin(e)*L*.4);k.stroke()}k.restore()};
const sec=l=>l[Math.floor(R()*l.length)];
const sakalR=(a,b)=>{const isik=(a<360?.3:.07)+(b<345?.08:0);return R()<isik?sec(['#74452a','#87532f','#5f3722','#96623c']):sec(['#23150e','#2e1c12','#3a2417','#1a0f0a'])};
// ---- govde
const [gc,gk]=yeni();{const k=gk;
 const boyun=P('M304 370 C306 430 300 470 282 500 H518 C500 470 494 430 496 370Z');dol(k,boyun,lin(k,300,0,500,0,[0,'#c07a50'],[.45,'#9a5a3a'],[1,'#5e3423']));
 icinde(k,boyun,()=>{yum(k,el(400,420,120,62),'#3a1c12',16,.85);yum(k,P('M340 440 L372 520 H300Z'),'#e0a070',9,.35)});
 const g=P('M292 462 C238 486 150 492 104 532 C58 574 40 650 30 760 H770 C760 650 742 574 696 532 C650 492 562 486 508 462 C492 512 308 512 292 462Z');dol(k,g,lin(k,60,0,740,0,[0,'#30343b'],[.35,'#1d2025'],[1,'#0b0c0f']));
 icinde(k,g,()=>{yum(k,P('M120 520 C200 486 260 486 300 480 L320 520 C240 520 170 540 110 600Z'),'#5a616c',14,.6);
  [['M190 548 C214 600 208 660 196 740 L222 740 C236 660 236 600 190 548Z',.8],['M330 516 C360 570 390 590 420 640 L400 650 C370 600 340 580 330 516Z',.7],['M620 540 C590 600 600 660 612 740 L580 740 C570 660 566 600 620 540Z',.9],['M470 516 C450 560 440 590 452 660 L432 660 C424 590 436 556 470 516Z',.7]].forEach(([p,a])=>yum(k,P(p),'#000',7,a));
  [['M232 560 C250 610 246 650 240 700 L252 700 C262 650 262 606 232 560Z'],['M352 520 C390 570 410 590 440 630 L444 622 C420 584 396 562 352 520Z']].forEach(([p])=>yum(k,P(p),'#6b7380',5,.45))});
 k.strokeStyle='#08090b';k.lineWidth=11;k.beginPath();k.moveTo(294,466);k.bezierCurveTo(312,518,488,518,506,466);k.stroke();k.strokeStyle='#4a505a';k.lineWidth=2;k.beginPath();k.moveTo(300,476);k.bezierCurveTo(320,524,440,524,470,505);k.stroke();
 const kol=(p,x0,x1,d)=>{const q=P(p);icinde(k,g,()=>yum(k,q,'#000',10,.6));dol(k,q,lin(k,0,590,0,700,[0,d?'#8f5638':'#e2a272'],[.45,d?'#6d3e28':'#c07c52'],[1,'#5a3221']));icinde(k,q,()=>kil(k,q,[x0*Q,600*Q,x1*Q,700*Q].map(v=>v),0,()=>0,()=>8,()=>'#000'));
  k.save();k.clip(q);for(let i=0;i<420;i++){const a=rr(x0,x1),b=rr(596,700);k.strokeStyle='#2c1810';k.globalAlpha=rr(.15,.5);k.lineWidth=rr(.6,1.2);k.beginPath();k.moveTo(a,b);k.quadraticCurveTo(a+(d?-6:6),b+2,a+(d?-11:11),b+rr(3,8));k.stroke()}k.restore()};
}
// ---- yuz
const yuzP=P('M284 190 C272 250 276 306 290 350 C306 410 346 456 400 458 C454 456 494 410 510 350 C524 306 528 250 516 190Z');
const [yc,yk]=yeni();{const k=yk;
 [[P('M290 252 C262 234 250 262 257 296 C262 326 280 338 296 326Z'),'#cf8a5e','#8d4f33',1],[P('M510 252 C538 234 550 262 543 296 C538 326 520 338 504 326Z'),'#8a5036','#4d291b',-1]].forEach(([p,a,b,s])=>{dol(k,p,a);icinde(k,p,()=>{yum(k,el(400-s*122,292,9,24),b,4,.95);yum(k,el(400-s*138,270,5,16),s>0?'#f0b88c':'#a8694a',3,.8)})});
 dol(k,yuzP,lin(k,276,0,524,0,[0,'#c98657'],[.22,'#e6ab7e'],[.5,'#d4946a'],[.72,'#a9694a'],[1,'#6c3d2a']));
 icinde(k,yuzP,()=>{const D='#6b3320';
  yum(k,P('M270 180 H530 V226 C450 240 350 240 270 226Z'),'#3d1d12',11,.9);              // sapka golgesi
  yum(k,el(349,262,34,17),D,8,.55);yum(k,el(451,262,34,17),'#4a2317',8,.7);               // goz cukurlari
  yum(k,P('M424 250 C430 290 446 312 448 336 L424 344 C430 310 416 290 424 250Z'),'#6d3725',7,.7); // burun yani
  yum(k,P('M378 250 C374 286 362 306 358 322 L370 326 C380 300 384 280 386 250Z'),'#9c5b3c',6,.45);
  yum(k,P('M392 232 C390 270 388 300 386 318 C392 326 406 326 410 318 C408 290 406 260 406 232Z'),'#f8cfa6',5,.75);
  yum(k,el(396,318,17,12),'#f3b98d',6,.8);yum(k,el(398,324,26,10),'#c96f50',8,.35);
  yum(k,el(328,306,30,19,-.3),'#f7c79c',10,.8);yum(k,el(334,318,28,15),'#cc6a4c',12,.38);yum(k,el(468,310,26,15,.3),'#b8704e',10,.6);
  yum(k,P('M362 318 C350 330 340 342 332 360 L322 356 C334 336 346 324 362 318Z'),'#7a3f29',5,.55);yum(k,P('M440 318 C452 330 462 342 470 360 L480 356 C468 336 454 324 440 318Z'),'#4b2417',5,.6);
  yum(k,P('M320 282 C334 294 358 294 372 284 C360 302 336 302 320 282Z'),'#8d4c34',3.5,.6);yum(k,P('M428 284 C442 294 466 294 480 282 C464 302 440 302 428 284Z'),'#532a1c',3.5,.65);
  yum(k,P('M394 226 L391 250 L396 250Z'),'#5a2a1b',2,.7);yum(k,P('M407 226 L410 250 L405 250Z'),'#5a2a1b',2,.7);  // catik kas cizgileri
  for(let i=0;i<900;i++){const a=rr(282,518),b=rr(228,360);k.globalAlpha=rr(.04,.16);k.fillStyle=sec(['#7a3b26','#ffd9b8','#93482f']);k.beginPath();k.arc(a,b,rr(.5,1.5),0,7);k.fill()}k.globalAlpha=1});
 // burun kanatlari ve delikleri
 yum(k,P('M366 322 C360 336 374 342 382 338 C390 346 410 346 418 338 C428 342 440 336 434 322 C430 332 424 334 416 334 C408 341 392 341 384 334 C376 334 370 332 366 322Z'),'#64301f',2.2,.85);yum(k,el(384,335,7,3.4,-.2),'#2a100a',1.2,.95);yum(k,el(417,335,7,3.4,.2),'#200b06',1.2,.95);
 // sakak: kisa tiras
 const sk=P('M282 196 H312 C308 240 306 270 304 304 L286 330Z M518 196 H488 C492 240 494 270 496 304 L514 330Z');yum(k,sk,'#2a170f',6,.6);kil(k,sk,[560,392,1040,660],2600,(a)=>1.55,()=>6,()=>sec(['#24140d','#3a2216','#513020']),1);}
// ---- sakal: yanak (sabit) + cene (agizla iner)
const yanak=P('M283 286 C290 312 300 330 318 340 C334 350 346 352 352 366 L344 420 C312 410 288 360 283 286Z M517 286 C510 312 500 330 482 340 C466 350 454 352 448 366 L456 420 C488 410 512 360 517 286Z');
const ceneP=P('M290 340 C304 356 326 366 342 378 C352 388 368 385 400 385 C432 385 448 388 458 378 C474 366 496 356 510 340 C508 396 494 430 464 452 C442 468 420 473 400 473 C380 473 358 468 336 452 C306 430 292 396 290 340Z');
const yn=(a,b)=>1.57+(400-a)/400*(b>400?1.1:-.25)*(b>400?1:1);
const [bc,bk]=yeni();{icinde(bk,yuzP,()=>yum(bk,yanak,'#24140d',7,.82));kil(bk,yanak,[560,560,1040,850],15000,yn,(a,b)=>9+(b-280)*.06,sakalR,1.15,(a,b)=>Math.min(1,(b-280)/50))}
const [jc,jk]=yeni();{dol(jk,ceneP,'#1f110a');icinde(jk,ceneP,()=>{yum(jk,P('M296 350 C306 420 330 462 372 480 L380 440 C340 420 320 390 296 350Z'),'#6d4127',12,.6)});
 kil(jk,ceneP,[570,670,1030,985],21000,yn,(a,b)=>b<396?6:11,sakalR,1.25)}
const biyikP=P('M400 344 C384 340 358 346 342 366 C334 378 332 390 334 402 C350 400 364 381 400 376 C436 381 450 400 466 402 C468 390 466 378 458 366 C442 346 416 340 400 344Z');
const [mc,mk]=yeni();{yum(mk,biyikP,'#1f110a',3,.95);kil(mk,biyikP,[660,676,940,806],7000,(a,b)=>a<400?Math.PI-.75-(400-a)/140:.75+(a-400)/140,()=>12,sakalR,1.2)}
// ---- kas
const kasC=(p,b,s)=>{const[c,k]=yeni();yum(k,p,'#2a170e',2.5,.85);kil(k,p,b,2600,()=>s<0?Math.PI+.25:-.25,()=>11,()=>sec(['#1d0f09','#321d12','#4b2d1c','#6a4026']),1.2);return c};
const k1=kasC(P('M384 246 C366 234 340 230 316 242 C312 246 310 250 312 254 C334 243 360 245 383 258Z'),[610,450,780,526],-1),k2=kasC(P('M416 246 C434 234 460 230 484 242 C488 246 490 250 488 254 C466 243 440 245 417 258Z'),[820,450,990,526],1);
// ---- sapka
const [sc,ck]=yeni();{const k=ck,t=P('M276 206 C256 96 324 50 400 50 C476 50 544 96 524 206 C450 180 350 180 276 206Z');dol(k,t,lin(k,270,0,530,0,[0,'#3a3d44'],[.3,'#24262b'],[.65,'#121316'],[1,'#07080a']));
 icinde(k,t,()=>{yum(k,P('M290 180 C280 110 320 74 356 64 C326 96 312 130 316 186Z'),'#7d848f',14,.55);yum(k,P('M400 50 C396 90 396 140 400 190 H412 C408 140 408 90 400 50Z'),'#000',4,.6);yum(k,P('M264 176 C350 150 450 150 536 176 V214 H264Z'),'#000',10,.55);
  for(let i=0;i<5200;i++){k.globalAlpha=rr(.03,.12);k.fillStyle=R()<.5?'#fff':'#000';k.fillRect(rr(264,536),rr(48,206),1.2,1.2)}k.globalAlpha=1});
 k.setLineDash([4,3]);k.strokeStyle='rgba(150,156,168,.4)';k.lineWidth=1.1;['M394 52 C390 92 390 140 393 184','M406 52 C402 92 402 140 407 184','M346 62 C318 98 308 144 312 190','M454 62 C482 98 492 144 488 190'].forEach(p=>k.stroke(P(p)));k.setLineDash([]);dol(k,el(400,51,14,5),'#2b2e34');
 const b=P('M256 220 C262 178 330 160 400 160 C470 160 538 178 544 220 C547 236 534 239 518 232 C450 208 350 208 282 232 C266 239 253 236 256 220Z');dol(k,b,lin(k,256,0,544,0,[0,'#4a4e57'],[.3,'#2c2f35'],[.7,'#15161a'],[1,'#08090b']));
 icinde(k,b,()=>{yum(k,P('M262 214 C290 178 360 168 420 168 C360 176 300 188 270 222Z'),'#9299a5',6,.6);yum(k,P('M256 236 C350 200 450 200 544 236 V250 H256Z'),'#000',5,.7)});
 k.setLineDash([4,3]);k.strokeStyle='rgba(160,166,178,.38)';[0,9,18].forEach(d=>k.stroke(P(`M${270+d*.4} ${210+d*.5} C${290+d} ${180+d*.6} 340 ${170+d} 400 ${170+d} C460 ${170+d} ${510-d} ${180+d*.6} ${530-d*.4} ${210+d*.5}`)));k.setLineDash([])}
const d=document.createElement('canvas');d.id='avatar';d.width=W*Q;d.height=H*Q;d.style.cssText=`position:absolute;left:${x}px;top:${y}px;width:${g}px;height:${g*H/W}px;z-index:40`;hedef.append(d);
const C=d.getContext('2d'),[tc,T]=yeni(),[ec,E]=yeni();
const UN={a:[1,30],e:[.72,34],ı:[.45,31],i:[.4,37],o:[.8,20],ö:[.7,18],u:[.5,15],ü:[.45,14]},HE=[];
for(const l of Z.satir)for(const w of l){const v=[...w.w.toLocaleLowerCase('tr')].filter(c=>UN[c]);v.forEach((c,i)=>HE.push([w.t+w.d*(i+.5)/v.length,UN[c]]))}
const guc=t=>{const i=t*30,j=Math.floor(i),a=agiz[j]||0,b=agiz[j+1]||0;return a+(b-a)*(i-j)},ko=(k,c,dx=0,dy=0)=>k.drawImage(c,dx,dy,W,H);
const goz=(cx,s,kp,bx,by)=>{const y=265,ust=-11*(1-kp),alt=7*(1-kp*.6),p=P(`M${cx-23} ${y+1} C${cx-12} ${y+ust} ${cx+11} ${y+ust} ${cx+23} ${y+1} C${cx+11} ${y+alt} ${cx-12} ${y+alt} ${cx-23} ${y+1}Z`);
 if(kp<.85){dol(T,p,s<0?'#e9ddd0':'#bfaea0');icinde(T,p,()=>{const ix=cx+bx*6,iy=y-1+by*3;dol(T,el(ix,iy,10,10),'#24120b');dol(T,el(ix,iy+1,8,8),lin(T,0,iy-8,0,iy+9,[0,'#2c160c'],[1,s<0?'#8a5530':'#5c351f']));dol(T,el(ix,iy,4,4),'#080403');dol(T,el(ix-3.5,iy-4,2.4,2),'#fff');yum(T,P(`M${cx-26} ${y-16} H${cx+26} V${y-4} C${cx+10} ${y-9} ${cx-10} ${y-9} ${cx-26} ${y-2}Z`),'#1a0a05',2.5,.75);yum(T,el(cx-s*20,y+2,4,3),'#b4614a',1.5,.7)})}
 else dol(T,p,'#9a5c3e');
 T.strokeStyle='#1d0e08';T.lineWidth=3.2;T.beginPath();T.moveTo(cx-24,y+2);T.bezierCurveTo(cx-12,y+ust-1,cx+11,y+ust-1,cx+24,y+2);T.stroke();T.strokeStyle='rgba(70,32,20,.6)';T.lineWidth=1.6;T.beginPath();T.moveTo(cx-20,y+3);T.bezierCurveTo(cx-11,y+alt+1,cx+11,y+alt+1,cx+20,y+3);T.stroke();T.strokeStyle='rgba(80,38,24,.55)';T.lineWidth=2;T.beginPath();T.moveTo(cx-23,y-5);T.bezierCurveTo(cx-12,y-16+kp*4,cx+11,y-16+kp*4,cx+23,y-5);T.stroke()};
return t=>{
 const e=guc(t+.02);let G=0,PP=0,O=0;for(const h of HE){const k=Math.exp(-(((h[0]-t)/.075)**2));G+=k;PP+=k*h[1][1];O+=k*h[1][0]}const w=G>.02?PP/G:28,oc=(G>.02?O/G:.5)*Math.min(1,e*1.25),h=oc*27,m=26+(w-26)*Math.min(1,e*2);
 let kp=0;for(const z of[1.35,3.9,6.05,9.3,12.05,15.6,18.7,21.9,25,28.3,31.2,33.15,36.1,38.7])kp=Math.max(kp,1-Math.abs(t-z-.07)/.09);kp=.12+.88*Math.max(0,kp);
 const[bx,by]=bak(t),K=kas(t),aci=(egil(t)+Math.sin(t*1.7)*1.3+Math.sin(t*4.3)*.7*e)*Math.PI/180,nef=Math.sin(t*2)*1.5;
 T.clearRect(0,0,W,H);T.save();T.translate(0,nef);ko(T,gc);T.restore();T.save();T.translate(400+Math.sin(t*1.1)*3,450-e*4+nef);T.rotate(aci);T.scale(1.09,1);T.translate(-400,-450);
 ko(T,yc);goz(349,-1,kp,bx,by);goz(451,1,kp,bx,by);ko(T,k1,K*1.5,2-K*8-e*1.5);ko(T,k2,-K*1.5,2-K*5-e*1.5);
 const y0=380;yum(T,P(`M344 372 H456 L450 ${402+h*.8} H350Z`),'#24140c',4,.96);ko(T,jc,0,h*.78);ko(T,bc);
 const a=P(`M${400-m} ${y0} C${400-m*.5} ${y0-4} ${400+m*.5} ${y0-4} ${400+m} ${y0} C${400+m*.8} ${y0+h*1.15+3} ${400-m*.8} ${y0+h*1.15+3} ${400-m} ${y0}Z`);
 yum(T,a,'#120605',2,.9);dol(T,a,'#2a0b0b');if(h>3)icinde(T,a,()=>{yum(T,el(400,y0+h+4,m*.7,9),'#a94a42',3,.9);dol(T,P(`M${400-m*.8} ${y0-8} H${400+m*.8} V${y0+Math.min(7,h*.36)} Q400 ${y0+Math.min(10,h*.46)} ${400-m*.8} ${y0+Math.min(7,h*.36)}Z`),'#e6d9c8');yum(T,P(`M${400-m} ${y0-8} H${400+m} V${y0+1} H${400-m}Z`),'#1a0806',2,.8)});
 const la=y0+h*.86,ld=P(`M${400-m*.82} ${la-h*.3} C${400-m*.45} ${la+2} ${400+m*.45} ${la+2} ${400+m*.82} ${la-h*.3} C${400+m*.5} ${la+12} ${400-m*.5} ${la+12} ${400-m*.82} ${la-h*.3}Z`);dol(T,ld,lin(T,370,0,430,0,[0,'#c4745f'],[1,'#8a4437']));yum(T,el(394,la+4.5,m*.35,1.8),'#efab98',1.6,.7);
 ko(T,mc,0,-oc*2);T.drawImage(sc,0,W?200*.1:0,W,H*.9);T.restore();
 // acik kagit kenari
 E.globalCompositeOperation='source-over';E.clearRect(0,0,W,H);for(let i=0;i<20;i++)ko(E,tc,Math.cos(i/20*6.283)*6,Math.sin(i/20*6.283)*6);E.globalCompositeOperation='source-in';E.fillStyle='#f7f1e4';E.fillRect(0,0,W,H);
 C.setTransform(1,0,0,1,0,0);C.clearRect(0,0,W*Q,H*Q);C.shadowColor='rgba(0,0,0,.45)';C.shadowBlur=18;C.shadowOffsetY=12;C.drawImage(ec,0,0);C.shadowColor='transparent';C.drawImage(tc,0,0);
}};
