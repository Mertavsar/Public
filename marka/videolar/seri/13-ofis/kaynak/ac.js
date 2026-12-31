const {chromium}=require('playwright'),http=require('http'),fs=require('fs'),path=require('path');
module.exports=async(w,h,baz,dsf=1)=>{const mt={'.html':'text/html','.js':'text/javascript','.woff2':'font/woff2','.json':'application/json','.jpg':'image/jpeg'};
const s=http.createServer((q,r)=>fs.readFile(path.join(__dirname,path.posix.normalize(q.url.split('?')[0])),(e,d)=>{r.writeHead(e?404:200,{'content-type':mt[path.extname(q.url)]||'text/plain'});r.end(d)})).listen(0,'127.0.0.1');await new Promise(o=>s.once('listening',o));
const br=await chromium.launch({args:['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});const c=await br.newContext({viewport:{width:w,height:h},deviceScaleFactor:dsf,timezoneId:'Europe/Istanbul',locale:'tr-TR'});const p=await c.newPage();
p.on('pageerror',x=>console.log('[hata]',x.message));p.on('console',x=>x.type()=='error'&&console.log('[s]',x.text().slice(0,200)));
await p.addInitScript(`window.__BAZ0=${+new Date(baz)};`+fs.readFileSync(__dirname+'/sahte.js','utf8'));
await p.goto(`http://127.0.0.1:${s.address().port}/ofis.html`);await p.evaluate(()=>Promise.all(['700 20px Fredoka','700 20px Inter'].map(f=>document.fonts.load(f,'Aığş'))));await p.waitForFunction('window.O',null,{polling:200});
return{p,kapat:async()=>{await br.close();s.close()}}};
