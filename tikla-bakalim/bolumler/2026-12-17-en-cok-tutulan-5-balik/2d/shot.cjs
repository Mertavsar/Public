const { chromium } = require("playwright"); const fs=require("fs"), path=require("path"); const W=__dirname;
(async()=>{const br=await chromium.launch(); const pg=await br.newPage({viewport:{width:1080,height:1920}}); pg.on("pageerror",e=>console.log("ERR",e.message)); pg.on("console",m=>m.type()=="error"&&console.log("CON",m.text()));
await pg.route("http://s.local/**",r=>{const p=path.join(W,decodeURIComponent(new URL(r.request().url()).pathname)); if(!fs.existsSync(p)) return r.fulfill({status:404,body:""}); r.fulfill({status:200,body:fs.readFileSync(p),contentType:{html:"text/html",woff2:"font/woff2",js:"text/javascript",jpg:"image/jpeg"}[p.split(".").pop()]||"application/octet-stream"});});
await pg.goto("http://s.local/film.html"); await pg.waitForFunction(()=>window.ready===true);
const save=async(f)=>{const u=await pg.evaluate(()=>document.getElementById("c").toDataURL("image/jpeg",.9)); fs.writeFileSync(f,Buffer.from(u.split(",")[1],"base64"));};
const m=process.argv[2];
if(m=="at"){fs.mkdirSync("k",{recursive:true}); for(const a of process.argv[3].split(",")){const [id,t]=a.split(":"); await pg.evaluate(([i,t])=>window.shot(i,+t),[id,t]); await save(`k/${id}_${t}.jpg`);}}
if(m=="frames"){const A=+process.argv[3],B=+process.argv[4],dir=process.argv[5]; fs.mkdirSync(dir,{recursive:true}); for(let f=A;f<B;f++){await pg.evaluate(T=>window.frame(T),f/30); await save(`${dir}/f${String(f).padStart(5,"0")}.jpg`);}}
if(m=="total") console.log(await pg.evaluate(()=>window.total()));
await br.close();})();
