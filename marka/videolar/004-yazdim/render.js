// node render.js stages out/ [w] | stills 1,5,9 out/ [w] | video out.mp4 [w] [fps] [parca] [toplam]
const {chromium}=require('playwright'),http=require('http'),fs=require('fs'),path=require('path'),{spawn}=require('child_process');
const kit=path.resolve(__dirname,'../../../.claude/kit'),map={'/three/':kit+'/node_modules/three/','/fonts/':kit+'/fonts/'};
const mt={'.html':'text/html','.js':'text/javascript','.woff2':'font/woff2','.ttf':'font/ttf','.json':'application/json'};
(async()=>{const s=http.createServer((q,r)=>{const u=path.posix.normalize(q.url.split('?')[0]);let f=path.join(__dirname,u);for(const k in map)if(u.startsWith(k))f=map[k]+u.slice(k.length);fs.readFile(f,(e,d)=>{r.writeHead(e?404:200,{'content-type':mt[path.extname(f)]||'application/octet-stream'});r.end(d)})}).listen(0,'127.0.0.1');await new Promise(o=>s.once('listening',o));
const[m,a,b,c,d,e]=process.argv.slice(2);const w=+(m==='stills'?c:b)||1080,h=Math.round(w*16/9);
const br=await chromium.launch({args:['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});const p=await br.newPage({viewport:{width:w,height:h}});
p.on('console',x=>{if(['error','warning'].includes(x.type())&&!/GPU stall|ReadPixels/.test(x.text()))console.log('[page]',x.text().slice(0,300))});p.on('pageerror',x=>console.log('[hata]',x.message));
await p.goto(`http://127.0.0.1:${s.address().port}/sahne.html?w=${w}`);await p.waitForFunction(()=>window.ready,null,{timeout:115000});
const shot=async(f,q=.95)=>{const u=await p.evaluate(q=>document.getElementById('c').toDataURL('image/jpeg',q),q);const B=Buffer.from(u.split(',')[1],'base64');if(f)fs.writeFileSync(f,B);return B};
if(m==='stages'){fs.mkdirSync(a,{recursive:true});for(let i=0;i<=8;i++){const t=Date.now();await p.evaluate(i=>stageAt(i,3),i);await shot(`${a}/s${i}.jpg`);console.log(i,Date.now()-t,'ms')}}
else if(m==='stills'){fs.mkdirSync(b,{recursive:true});for(const t of a.split(',').map(Number)){const z=Date.now();await p.evaluate(t=>renderAt(t),t);await shot(`${b}/t${String(t).padStart(5,'0')}.jpg`);console.log(t,Date.now()-z,'ms')}}
else{const fps=+c||30,k=+d||0,n=+e||1,N=Math.round(await p.evaluate(()=>DUR)*fps),A=Math.floor(N*k/n),Z=Math.floor(N*(k+1)/n);
const ff=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-c:v','mjpeg','-r',fps,'-i','-','-c:v','libx264','-preset','medium','-crf','17','-pix_fmt','yuv420p','-r',fps,a],{stdio:['pipe','inherit','inherit']});
for(let i=A;i<Z;i++){await p.evaluate(t=>renderAt(t),i/fps);if(!ff.stdin.write(await shot(null,.96)))await new Promise(o=>ff.stdin.once('drain',o));if((i-A)%60==0)console.log(k,i-A,'/',Z-A)}ff.stdin.end();await new Promise(o=>ff.on('close',o))}
await br.close();s.close()})().catch(e=>{console.error(e);process.exit(1)});
