# Ornek ofisten, tek basina calisan hazir dosyayi uretir
import re,sys
s=open(sys.argv[1]).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
def satir(bas,yeni):
    global s
    L=s.split('\n');k=[i for i,l in enumerate(L) if l.startswith(bas)];assert len(k)==1,(len(k),bas);L[k[0]]=yeni;s='\n'.join(L)
# --- ayar blogu
i=s.index('const STAFF = [');j=s.index('];',i)+2
s=s[:i]+'''// BURAYI DEĞİŞTİR: ofisin adı, çalışan adları ve görevleri. Başka bir yere dokunman gerekmez.
const AYAR = {
  ofis: "Yapay Zeka Ofisi",
  ekip: [
    { ad: "Selin", rol: "Araştırma ve Metin" },
    { ad: "Emre", rol: "Video Editörü" },
    { ad: "Deniz", rol: "Grafik ve Kapak" },
    { ad: "Kaan", rol: "Ses Editörü" },
    { ad: "Ece", rol: "3D Animasyon" },
    { ad: "Burak", rol: "Reklam ve Analiz" },
  ],
};
// Sayfadan yapılan değişiklikler ve emirler bu tarayıcıda saklanır, hiçbir yere gönderilmez.
const depo = (() => { try { localStorage.setItem("ofis-deneme", "1"); localStorage.removeItem("ofis-deneme"); return { var: true, al: k => { try { return JSON.parse(localStorage.getItem("ofis-" + k)); } catch (e) { return null; } }, yaz: (k, v) => { try { localStorage.setItem("ofis-" + k, JSON.stringify(v)); } catch (e) {} } }; } catch (e) { return { var: false, al: () => null, yaz: () => {} }; } })();
{ const k = depo.al("ayar"); if (k && Array.isArray(k.ekip) && k.ekip.length === 6) { AYAR.ofis = k.ofis || AYAR.ofis; AYAR.ekip = AYAR.ekip.map((a, i) => ({ ad: k.ekip[i].ad || a.ad, rol: k.ekip[i].rol || a.rol })); } }
document.querySelector("h1").textContent = document.title = AYAR.ofis;
'''+s[i:j]+'\nSTAFF.forEach((s, i) => Object.assign(s, AYAR.ekip[i]));'+s[j:]
r(' && Date.now() - state[id].t < STALE','');satir('const STALE','')
# oda basliklari gorev adindan
r('ROOMS.forEach((R, i) => header(R.ad,','ROOMS.forEach((R, i) => header(STAFF[i].rol.toLocaleUpperCase("tr"),')
# Aziz: gorev degisse de uyan sozler
satir('const QUIP = {','const QUIP_IS = ["%s, hâlâ bitmedi mi?", "%s, ben yapsam çoktan biterdi", "%s, bence olmamış", "%s, bir mola ver ya", "%s, patron bunu beğenmez"];\nconst QUIP = {}; STAFF.forEach(s => QUIP[s.id] = QUIP_IS.map(q => q.replace("%s", s.ad)));')
r('T1: "kurgu odasını gözetliyor"','T1: "odaları gözetliyor"');r('T2: "grafikçileri gözetliyor"','T2: "odaları gözetliyor"');r('T3: "ses stüdyosuna kulak veriyor"','T3: "kapıyı dinliyor"')
r('''STAFF[azS.victim].ad + "'e doğru gidiyor"''','STAFF[azS.victim].ad + " ile uğraşmaya gidiyor"')
r('''(azS.victim === "safa" ? "Safa" : STAFF[azS.victim].ad) + "'ya laf atıyor"''','(azS.victim === "safa" ? "Safa" : STAFF[azS.victim].ad) + " ile uğraşıyor"')
r('kafasını kurşuna uzatıyor','kurşun döktürüyor',2);r('"Safa, kafanı yakacaksın"','"Safa, elini yakacaksın"')
# metinler
r('Bir çalışana 30 dakika iş gelmezse molaya çıkar. ','İşi biten molaya çıkar. ')
r('<p class="sub">Emrini yaz, ekibe gönder. İşi Claude sohbette yapar, ilerlemesini yukarıdaki ofiste ve emir listesinde izlersin.</p>','<p class="sub">1. Ne istediğini yaz, "Ekibe ver"e bas. 2. Claude yeni sekmede açılır, yazın hazır durur. Gönder\'e bas, işi o yapar. 3. İş bitince buraya dön, Bitti\'ye bas, çalışan molaya çıkar. Claude kırmızı bir uyarı gösterebilir, linkle gelen yazılarda çıkar. Yazı senin yazdığınsa gönder. Claude hesabın yoksa ücretsiz aç.</p>')
r('<button id="send" type="button" disabled>Ekibe gönder</button></div>','<button id="send" type="button">Ekibe ver</button></div>\n      <details class="ekipAyar" id="ekipAyar"><summary>Ofisin adını ve ekibi değiştir</summary><div id="ayarForm"></div></details>')
r('Bağlanıyor…</span></div>\n  </header>','Ofis açılıyor…</span></div>\n  </header>');r('class="state">Bağlanıyor…','class="state">')
r('Örn: Yeni video için üç farklı kapak hazırla','Örn: Dükkanım için 5 gönderi fikri bul')
r('İlk emrini soldan gönder.','İlk emrini yaz, ekibe ver.')
r('"Örnek ofis: ekip çalışıyor"','"Ekip şu an çalışıyor"')
r('#orders { max-height: 640px; }','''#orders { max-height: 640px; }
.ekipAyar { margin-top: 14px; border-top: 1px solid var(--line); padding-top: 12px; }
.ekipAyar summary { cursor: pointer; font-weight: 600; font-size: 14px; padding: 4px 0; }
#ayarForm { display: grid; gap: 8px; margin-top: 10px; }
#ayarForm .cift { display: grid; grid-template-columns: 1fr 1.5fr; gap: 8px; }
#ayarForm input { min-width: 0; width: 100%; box-sizing: border-box; font: 16px var(--f-body); border: 1px solid #d9ccb8; border-radius: 10px; padding: 9px 11px; background: #fffdf9; color: var(--ink); }
.dugmeler { display: flex; flex-wrap: wrap; gap: 8px; margin-top: 6px; }
.dugme { font: 600 13px var(--f-body); border: 1px solid var(--line); background: #fff; color: var(--ink); border-radius: 10px; padding: 9px 14px; cursor: pointer; }
.dugme.ana { background: #22a86b; border-color: #22a86b; color: #fff; }
.order textarea { font-size: 16px; padding: 9px 11px; }''')
# --- panel: kendi basina calisan emir akisi
i=s.index('const SEND_MSG = {');j=s.index('const DURUM = {');k=s.index('function renderOrders(list)');m=s.index('(async () => { try { commentsApi');n=s.index('const ready = ()')
s=s[:i]+'''let emirler = depo.al("emirler") || []; feed = depo.al("akis") || [];
const el = (t, c, x) => { const e = document.createElement(t); if (c) e.className = c; if (x != null) e.textContent = x; return e; };
const dugme = (x, c, f) => { const b = el("button", c, x); b.type = "button"; b.addEventListener("click", () => f(b)); return b; };
async function kopyala(t) { try { await navigator.clipboard.writeText(t); return true; } catch (e) { const a = el("textarea"); a.value = t; a.style.cssText = "position:fixed;top:0;left:0;opacity:0"; document.body.append(a); a.select(); let ok = false; try { ok = document.execCommand("copy"); } catch (e) {} a.remove(); return ok; } }
// Claude'u yazı hazır halde açar. Çok uzun yazı adrese sığmaz, o zaman kopyalanan yazı yapıştırılır.
const claudeAdres = t => { const u = "https://claude.ai/new?q=" + encodeURIComponent(t); return u.length < 6000 ? u : "https://claude.ai/new"; };
const claudeAc = t => { const w = window.open(claudeAdres(t), "_blank"); if (w) { try { w.opener = null; } catch (e) {} } return !!w; };
// Otomatik: boşta olan ilk çalışanı seçer, önce görev adı emirde geçene bakar
function kimYapar(metin) { if (dep !== "oto") return dep; const m = metin.toLocaleLowerCase("tr"); const bul = STAFF.find(s => s.rol.toLocaleLowerCase("tr").split(/[^a-zçğıöşü0-9]+/).some(w => w.length > 2 && m.includes(w))); return (bul || STAFF.find(s => !isWorking(s.id)) || STAFF[0]).id; }
const istek = o => { const s = STAFF.find(x => x.id === o.departman); return "Sen benim ekibimdesin. Adın " + s.ad + ", görevin " + s.rol + ".\\n\\nİşin: " + o.metin + "\\n\\nSonucu kullanmaya hazır halde ver. Yapamadığın bir şey varsa uydurma, yapabildiğin en yakın şeyi söyle. Eksik bilgi varsa önce bana sor."; };
function esitle() { STAFF.forEach(s => { const acik = emirler.find(o => o.departman === s.id && o.durum === "yapiliyor"), son = emirler.find(o => o.departman === s.id); state[s.id] = acik ? { durum: "calisiyor", is: acik.metin, t: acik.t } : { durum: "bos", is: son ? son.metin : "", t: son ? son.bitis || son.t : 0 }; }); depo.yaz("emirler", emirler); depo.yaz("akis", feed); renderCards(); renderOrders(emirler); if (!feed.length) { const b = document.getElementById("feed"); b.textContent = ""; b.append(el("div", "empty", "Akış boş. İlk iş başladığında burada görünecek.")); } renderFeed(); }
const akisa = (kim, metin) => { feed = [{ kim, metin, t: Date.now() }, ...feed].slice(0, 25); };
sendBtn.addEventListener("click", async () => {
  const metin = emirEl.value.trim(); if (!metin) { stEl.textContent = "Önce emrini yaz."; emirEl.focus(); return; }
  const o = { no: Date.now(), t: Date.now(), metin, departman: kimYapar(metin), durum: "yapiliyor" }, ad = STAFF.find(s => s.id === o.departman).ad;
  const yazi = istek(o), kop = kopyala(yazi), acildi = claudeAc(yazi), ok = await kop; emirler = [o, ...emirler].slice(0, 40); akisa(o.departman, "İşe başladı: " + metin); emirEl.value = ""; esitle();
  stEl.textContent = ad + " masasına geçiyor. " + (acildi ? "Claude yeni sekmede açıldı, orada Gönder'e bas." + (ok ? " Kutu boşsa yapıştır, yazın kopyalandı." : "") : "Aşağıdaki Claude'da aç düğmesine bas.");
});
{ const f = document.getElementById("ayarForm"), alan = (v, ad) => { const x = el("input"); x.value = v; x.maxLength = 28; x.setAttribute("aria-label", ad); return x; };
  const of = alan(AYAR.ofis, "Ofisin adı"); f.append(of); const sat = STAFF.map((s, i) => { const d = el("div", "cift"), a = alan(s.ad, (i + 1) + ". çalışanın adı"), b = alan(s.rol, (i + 1) + ". çalışanın görevi"); d.append(a, b); f.append(d); return [a, b]; });
  const not = el("small", "state", depo.var ? "Değişiklik bu cihazda saklanır." : "Burada saklanamıyor. Claude'a yeni isimleri söyle, dosyayı o değiştirsin."), d = el("div", "dugmeler");
  const kaydet = dugme("Kaydet", "dugme ana", () => { depo.yaz("ayar", { ofis: of.value.trim(), ekip: sat.map(([a, b]) => ({ ad: a.value.trim(), rol: b.value.trim() })) }); location.reload(); }); kaydet.disabled = !depo.var; if (!depo.var) kaydet.hidden = true;
  d.append(kaydet); f.append(d, not); }
'''+s[j:k]+'''function renderOrders(list) { const box = document.getElementById("orders"); box.textContent = ""; if (!list.length) { box.append(el("div", "empty", "Henüz emir yok. İlk emrini yaz, ekibe ver.")); return; }
  list.forEach(o => { const d = DURUM[o.durum] || DURUM.bekliyor, s = STAFF.find(x => x.id === o.departman), k = el("div", "order"), top = el("div", "top", s.ad + " · " + new Date(o.t).toLocaleString("tr-TR", { day: "2-digit", month: "short", hour: "2-digit", minute: "2-digit" }));
    const st = el("span", "st", d[0]); st.style.background = d[1]; st.style.color = d[2]; top.append(st); k.append(top, el("p", "", o.metin)); const b = el("div", "dugmeler");
    if (o.durum === "yapiliyor") { const t = el("textarea"); t.rows = 2; t.placeholder = "İstersen Claude'un cevabını burada sakla"; t.value = o.taslak || ""; t.addEventListener("input", () => { o.taslak = t.value; depo.yaz("emirler", emirler); });
      b.append(dugme("Claude'da aç", "dugme ana", () => claudeAc(istek(o))), dugme("Bitti", "dugme", () => { o.sonuc = t.value.trim(); delete o.taslak; o.durum = "bitti"; o.bitis = Date.now(); akisa(o.departman, "Bitirdi: " + o.metin); esitle(); stEl.textContent = s.ad + " işi bitirdi."; }), dugme("Emri kopyala", "dugme", async x => { x.textContent = await kopyala(istek(o)) ? "Kopyalandı" : "Kopyalanamadı"; setTimeout(() => x.textContent = "Emri kopyala", 2000); }));
      k.append(t); }
    else if (o.sonuc) { const det = el("details", "res"), cp = dugme("Kopyala", "copy", async x => { x.textContent = await kopyala(o.sonuc) ? "Kopyalandı" : "Kopyalanamadı"; setTimeout(() => x.textContent = "Kopyala", 2000); }); det.append(el("summary", "", "Sonucu gör"), cp, el("div", "resText", o.sonuc)); k.append(det); }
    b.append(dugme("Sil", "dugme", () => { emirler = emirler.filter(x => x !== o); esitle(); })); k.append(b); box.append(k); }); }
'''+s[n:]
r('let dep = "oto", commentsApi = null, dbRef = null;','let dep = "oto";')
i=s.index('// ORNEK MOD');j=s.index('</script>',i);s=s[:i]+'esitle(); ready();\n'+s[j:]
s=s.rstrip()+'''
<script>setTimeout(function () { var y = document.getElementById("loading"); if (y) y.textContent = "Ofis açılamadı. İnternetini kontrol et, sayfayı yenile. Telefondaysan bilgisayarda Chrome ile aç."; }, 20000);</script>
</body></html>
'''
open(sys.argv[2],'w').write(s)
