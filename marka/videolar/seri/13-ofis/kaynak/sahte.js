(()=>{let T=0,id=1;const B=+(window.__BAZ||0),D=Date,q=new Map;let raf=[];let sd=5;Math.random=()=>(sd=sd*16807%2147483647)/2147483647;
const base=()=>window.__BAZ0;performance.now=()=>T;
window.Date=class extends D{constructor(...a){a.length?super(...a):super(base()+T)}static now(){return base()+T}};
window.setTimeout=(f,d=0)=>{q.set(id,{f,t:T+d});return id++};window.setInterval=(f,d)=>{q.set(id,{f,t:T+d,d});return id++};window.clearTimeout=window.clearInterval=i=>q.delete(i);
window.requestAnimationFrame=f=>{raf.push(f);return id++};
window.__adim=ms=>{T+=ms;for(const[i,o]of[...q])if(o.t<=T){if(o.d)o.t=T+o.d;else q.delete(i);o.f()}const r=raf;raf=[];r.forEach(f=>f(T))};
window.claude=undefined})();
