// Ortak motor: her video kelime zamanlarina baglanir, renderAt(t) tek kareyi cizer.
const $=(q,k=document)=>k.querySelector(q),$$=(q,k=document)=>[...k.querySelectorAll(q)];
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),lerp=(a,b,t)=>a+(b-a)*t,ss=(a,b,x)=>{x=cl((x-a)/(b-a));return x*x*(3-2*x)};
const geri=x=>{x=cl(x);const c=2.2;return 1+(c+1)*(x-1)**3+c*(x-1)**2};
const rs=n=>{let a=n;return()=>{a|=0;a=a+0x6D2B79F5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}};
const FR=[],SFX=[],VIS=[],BEK=[];let Z,tl;
const S=i=>i<Z.satir.length?Z.satir[i][0].t:Z.dur,E=i=>S(i+1);
const ku=s=>s.toLocaleLowerCase('tr').replace(/[^a-zçğıöşü0-9]/g,'');
const W=(i,k,n=0)=>{const l=Z.satir[i];if(typeof k=='number')return l[k].t;const f=l.filter(x=>ku(x.w).startsWith(ku(k)));if(!f[n])throw Error('kelime yok: '+i+' '+k);return f[n].t};
const goster=(q,a,b)=>{(typeof q=='string'?$$(q):[q]).forEach(e=>VIS.push([e,a,b]))};
const ses=(t,ad,g=1)=>SFX.push([+t.toFixed(3),ad,g]);
// t aninda yaylanarak gelir
const pat=(q,t,o={})=>{const e=typeof q=='string'?$$(q):[q];tl.fromTo(e,{scale:o.s??.3,rotation:(o.r??0)+(o.dr??-8),opacity:0,y:o.y??0},{scale:1,rotation:o.r??0,opacity:1,y:0,duration:o.d??.36,ease:o.ease??'back.out(2.1)',stagger:o.st??0},t);if(o.ses!==0)ses(t,o.ses??'pop',o.g??1)};
const kay=(q,t,f,to={},d=.45,ease='power3.out')=>tl.fromTo(q,f,{x:0,y:0,rotation:0,...to,duration:d,ease},t);
const cik=(q,t,to,d=.35)=>tl.to(q,{...to,duration:d,ease:'power2.in'},t);
const klip=(img,yol,n,t0,fps=30,dongu=false)=>{const im=typeof img=='string'?$(img):img;let son=-1;FR.push(t=>{let i=Math.floor((t-t0)*fps);i=dongu?((i%n)+n)%n:cl(i,0,n-1);const g=VIS.find(v=>v[0]===im||v[0].contains(im));if(g&&(t<g[1]-.05||t>=g[2]))return;if(i===son)return;son=i;im.src=`${yol}${String(i+1).padStart(4,'0')}.jpg`;BEK.push(im.decode().catch(()=>{}))})};
function altyazi(){const A=[];Z.satir.forEach((l,i)=>{let c=[];const at=()=>{if(c.length)A.push(c);c=[]};l.forEach(w=>{const u=c.map(x=>x.w).join(' ');if(c.length&&(c.length>=3||(u+' '+w.w).length>19))at();c.push(w);if(/[.?!,:]"?$/.test(w.w))at()});at()});
 const d=document.createElement('div');d.id='alt';$('#s').append(d);let on=-1;
 FR.push(t=>{let i=-1;A.forEach((c,j)=>{if(t>=c[0].t-.04)i=j});if(i<0)i=0;const c=A[i],bit=c.at(-1).t+c.at(-1).d,sg=A[i+1]?A[i+1][0].t:Z.dur;if(window.ALTTOP)d.style.top=ALTTOP(t)+'px';d.style.opacity=t>bit+.7&&sg-t>.05?0:1;
  if(i!==on){on=i;d.innerHTML=c.map(w=>`<span>${w.w.replace(/[.,:]$/,'')}</span>`).join(' ')}
  const sp=d.children;c.forEach((w,j)=>{const a=t>=w.t-.04;sp[j].className=a&&(j==c.length-1||t<c[j+1].t-.04)?'v':'';sp[j].style.transform=a&&sp[j].className?'scale(1.06)':''});
 })}
async function kur(f){Z=await(await fetch('zaman.json')).json();await Promise.all(['400 40px Anton','800 40px Bri','600 40px Bri','400 40px El'].flatMap(x=>[document.fonts.load(x,'Aa'),document.fonts.load(x,'ğşİ')]));
 tl=gsap.timeline({paused:true});if(window.ALT!==0)altyazi();await f();tl.set({},{},Z.dur);
 $$('.an').forEach(e=>{if(!e.classList.contains('a')||!e.offsetWidth)return;const L=e.offsetLeft,m=1020-L;if(e.offsetWidth>m){const z=m/e.offsetWidth;e.style.zoom=z;const T=parseFloat(e.style.top)||e.offsetTop;e.style.left=L/z+'px';e.style.top=T/z+'px'}});
 window.renderAt=async t=>{BEK.length=0;VIS.forEach(([e,a,b])=>e.style.visibility=t>=a-1e-4&&t<b-1e-4?'inherit':'hidden');tl.seek(Math.max(t,1e-4),false);for(const c of FR)c(t);await Promise.all(BEK)};
 window.DUR=Z.dur;await renderAt(0);window.ready=1}
