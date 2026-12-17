const { chromium } = require("playwright"); const fs=require("fs"), path=require("path"); const W=__dirname;
(async()=>{const br=await chromium.launch(); const pg=await br.newPage({viewport:{width:1080,height:1920}}); pg.on("pageerror",e=>console.log("ERR",e.message));
await pg.route("http://s.local/**",r=>{const p=path.join(W,decodeURIComponent(new URL(r.request().url()).pathname)); if(!fs.existsSync(p)) return r.fulfill({status:404,body:""}); r.fulfill({status:200,body:fs.readFileSync(p),contentType:{html:"text/html",woff2:"font/woff2"}[p.split(".").pop()]||"application/octet-stream"});});
await pg.goto("http://s.local/film.html"); await pg.waitForFunction(()=>window.ready===true); fs.mkdirSync("k",{recursive:true});
for(const id of (process.argv[2]||"hook,mezgit,istavrit,sardalya,caca,palamut,hamsi,chart,kasa").split(",")){await pg.evaluate(i=>window.shot(i,4),id); await pg.screenshot({path:`k/${id}.jpg`,type:"jpeg",quality:90});}
await br.close();})();
