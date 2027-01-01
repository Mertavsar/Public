// node paket.js girdi.html cikti.html   three.js'i dosyanin icine gomer, 3B acilmazsa is vermeyi ayakta tutar
const fs=require('fs'),path=require('path');const S=process.env.OFIS||process.cwd();const es=require(process.env.ESBUILD||'esbuild');
let h=fs.readFileSync(process.argv[2],'utf8');const im=h.match(/<script type="importmap">[\s\S]*?<\/script>\n?/);h=h.replace(im[0],'');
const a=h.indexOf('<script type="module">'),b=h.indexOf('</script>',a);if(a<0)throw 'modul yok';
const kod=h.slice(a+22,b)+'\nwindow.__ofis = 1;';
const r=es.buildSync({stdin:{contents:kod,resolveDir:S,loader:'js'},bundle:true,write:false,format:'esm',minify:true,charset:'utf8',legalComments:'inline',target:'es2022',plugins:undefined,alias:{'three/addons':path.join(S,'package/examples/jsm'),'three':path.join(S,'package/build/three.module.min.js')}});
const js=r.outputFiles[0].text.replace(/<\/script/g,'<\\/script');
const yedek=`<script>
// 3 boyutlu ofis bu cihazda acilmazsa is verme yine calisir
setTimeout(function () { if (window.__ofis) return;
  var e = document.getElementById("emir"), s = document.getElementById("sendState"), n = document.getElementById("nowtxt"), b = document.getElementById("send");
  if (n) n.textContent = "3 boyutlu ofis bu cihazda açılmadı. İş vermeye devam edebilirsin.";
  b.addEventListener("click", function () { var t = e.value.trim(); if (!t) { s.textContent = "Önce ne istediğini yaz."; return; }
    var u = "https://claude.ai/new?q=" + encodeURIComponent("İşim: " + t + "\\n\\nSonucu kullanmaya hazır halde ver. Eksik bilgi varsa önce bana sor.");
    s.textContent = ""; var l = document.createElement("a"); l.href = u.length < 6000 ? u : "https://claude.ai/new"; l.target = "_blank"; l.rel = "noopener"; l.textContent = "Claude açılmadıysa buraya bas"; s.append(l); l.click(); });
}, 4000);
</script>`;
h=h.slice(0,a)+'<script type="module">'+js+h.slice(b,b+9)+'\n'+yedek+h.slice(b+9);fs.writeFileSync(process.argv[3],h);console.log(h.length);
