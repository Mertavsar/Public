// node ortak/render.js <klasor> stills 0,1,2 out.jpg [sutun] | video out.mp4 parca toplam | ses out.json
const {chromium}=require('playwright'),http=require('http'),fs=require('fs'),path=require('path'),{spawn}=require('child_process');
const R=path.resolve(__dirname,'..'),kit=path.resolve(R,'../../../.claude/kit');
const mt={'.html':'text/html','.js':'text/javascript','.css':'text/css','.woff2':'font/woff2','.json':'application/json','.jpg':'image/jpeg','.png':'image/png','.svg':'image/svg+xml'};
(async()=>{const[K,m,a,b,c]=process.argv.slice(2);const dis={'/kit/':kit+'/','/gecici/':(process.env.GECICI||'/tmp')+'/'};
const s=http.createServer((q,r)=>{const u=decodeURIComponent(path.posix.normalize(q.url.split('?')[0]));let f=u.startsWith('/ortak/')?R+u:path.join(R,K,u);for(const k in dis)if(u.startsWith(k))f=dis[k]+u.slice(k.length);fs.readFile(f,(e,d)=>{if(e)console.log('[yok]',u);r.writeHead(e?404:200,{'content-type':mt[path.extname(f)]||'application/octet-stream'});r.end(d)})}).listen(0,'127.0.0.1');await new Promise(o=>s.once('listening',o));
const br=await chromium.launch({args:['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});const p=await br.newPage({viewport:{width:1080,height:1920}});
let nl=0;p.on('console',x=>{if(nl++<4&&['error','warning'].includes(x.type())&&!/GPU stall|ReadPixels|favicon|404/.test(x.text()))console.log('[sayfa]',x.text().slice(0,300))});p.on('pageerror',x=>console.log('[hata]',x.message));
await p.goto(`http://127.0.0.1:${s.address().port}/sahne.html`);await p.waitForFunction(()=>window.ready,null,{timeout:60000});
const ck=q=>p.screenshot({type:'jpeg',quality:q,animations:'allow',caret:'initial'});
if(m==='ses')fs.writeFileSync(a,JSON.stringify({dur:await p.evaluate(()=>DUR),sfx:await p.evaluate(()=>SFX.sort((a,b)=>a[0]-b[0]))}));
else if(m==='js')fs.writeFileSync(a,JSON.stringify(await p.evaluate(b)));
else if(m==='kapak'){await p.evaluate(async([t,js])=>{await renderAt(t);const a=document.querySelector('#alt');if(a)a.style.display='none';eval(js)},[+a,process.env.KJS||'']);fs.writeFileSync(b,await ck(94))}
else if(m==='stills'){const d=fs.mkdtempSync('/tmp/st');let i=0;const T=a.split(',');for(const t of T){await p.evaluate(t=>renderAt(t),+t);fs.writeFileSync(`${d}/${String(i++).padStart(3,'0')}.jpg`,await ck(90))}
 const n=+c||Math.min(6,T.length);await new Promise(o=>spawn('ffmpeg',['-v','error','-y','-i',d+'/%03d.jpg','-vf',`scale=${T.length==1?1080:360}:-1,tile=${n}x${Math.ceil(T.length/n)}`,'-frames:v','1',b],{stdio:'inherit'}).on('close',o));fs.rmSync(d,{recursive:true})}
else{const k=+b||0,n=+c||1,N=Math.round(await p.evaluate(()=>DUR)*30),A=Math.floor(N*k/n),B=Math.floor(N*(k+1)/n);const ff=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-c:v','mjpeg','-r','30','-i','-','-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p','-r','30',a],{stdio:['pipe','inherit','inherit']});
 for(let i=A;i<B;i++){await p.evaluate(t=>renderAt(t),i/30);if(!ff.stdin.write(await ck(95)))await new Promise(o=>ff.stdin.once('drain',o))}ff.stdin.end();await new Promise(o=>ff.on('close',o));console.log(K,k,B-A,'kare')}
await br.close();s.close()})().catch(e=>{console.error(e);process.exit(1)});
