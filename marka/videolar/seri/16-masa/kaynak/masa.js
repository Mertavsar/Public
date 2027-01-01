// Karar Masası: birinci tekil şahıs. Kullanıcı masada oturur, uzmanlara kendi gözünden bakar.
import * as THREE from "three";
import { RoundedBoxGeometry } from "three/examples/jsm/geometries/RoundedBoxGeometry.js";
import { RoomEnvironment } from "three/examples/jsm/environments/RoomEnvironment.js";
import { kisiYap } from "./insan.js";

const $ = id => document.getElementById(id);
const UZ = window.UZMANLAR, METIN = window.METINLER;
const depo = { oku(k, v) { try { const x = localStorage.getItem("masa_" + k); return x == null ? v : JSON.parse(x); } catch (e) { return v; } }, yaz(k, v) { try { localStorage.setItem("masa_" + k, JSON.stringify(v)); } catch (e) {} } };

// ---------- Claude'u açma ----------
async function kopyala(t) { try { await navigator.clipboard.writeText(t); return true; } catch (e) { const a = document.createElement("textarea"); a.value = t; a.style.cssText = "position:fixed;top:0;left:0;opacity:0"; document.body.append(a); a.select(); let ok = false; try { ok = document.execCommand("copy"); } catch (e2) {} a.remove(); return ok; } }
const adres = t => { const u = "https://claude.ai/new?q=" + encodeURIComponent(t); return u.length < 6000 ? u : "https://claude.ai/new"; };
function yazi(kim, karar) { return METIN[kim].replace("{KARAR}", karar.replace(/[«»]/g, '"')); }

const kutu = $("karar"), durum = $("durum"), elle = $("elle"), elleLink = $("elleLink");
const ILKYER = kutu.placeholder; let secili = null, sonKim = "masa";
async function sor(kim) {
  if (ICERDE) { if (!ornek) { durum.textContent = "Masa bağlanıyor…"; await Promise.race([hazir, new Promise(c => setTimeout(c, 15000))]); } if (ornek) return masadaSor(kim); }
  const karar = kutu.value.trim();
  if (karar.length < 8) { durum.textContent = "Önce kararını yaz. Örnek: Dükkan açayım mı? 300 bin TL birikimim var."; kutu.focus(); return; }
  depo.yaz("karar", karar);
  const t = yazi(kim, karar), u = adres(t), kisa = u.length > 30;
  const kop = kopyala(t); let w = null; try { w = window.open(u, "_blank"); if (w) w.opener = null; } catch (e) {}
  sec(null); sonKim = kim;
  const ok = await Promise.race([kop, new Promise(c => setTimeout(() => c(false), 700))]); // pano cevap vermezse bekleme
  elleLink.href = u; elle.hidden = false;
  const ad = kim === "masa" ? "Masa" : UZ.find(x => x.id === kim).ad;
  durum.textContent = (w ? ad + " için Claude yeni sekmede açıldı. Orada Gönder'e bas." : "Claude açılamadı. Aşağıdaki \"Claude'da aç\" yazısına bas.") + (kisa ? (ok ? " Kutu boşsa yapıştır, yazın kopyalandı." : "") : ok ? " Yazın uzun olduğu için kopyaladık, kutuya sen yapıştır." : " Ama yazın fazla uzun, biraz kısaltıp tekrar dene.");
  if (sahne && w) sahne.dinle(kim);
}
elleLink.addEventListener("click", () => { if (sahne) sahne.dinle(sonKim); });
$("sor").addEventListener("click", () => sor("masa"));
$("derin").addEventListener("click", () => { if (secili) sor(secili); });
$("kapat").addEventListener("click", () => sec(null));
kutu.value = depo.oku("karar", "");
kutu.addEventListener("input", () => { depo.yaz("karar", kutu.value); if (sahne && !gecmis.length) sahne.kagit(kutu.value); });

function sec(id) {
  secili = id; const k = $("kart");
  if (!id) { k.hidden = true; if (sahne) sahne.odak(null); return; }
  const u = UZ.find(x => x.id === id);
  $("kAd").textContent = u.ad; $("kUnvan").textContent = u.unvan; $("kSoz").textContent = "“" + u.soz + "”";
  const l = $("kBakar"); l.textContent = ""; u.bakar.forEach(b => { const li = document.createElement("li"); li.textContent = b; l.append(li); });
  $("derin").textContent = u.ad + " ile derin analiz";
  k.style.setProperty("--renk", u.renk); k.hidden = false; if (sahne) sahne.odak(id);
}
// ---------- Masanın içinden cevap ----------
// Sayfa Claude'da açıldıysa (window.claude) soru ve cevap masada kalır. İndirilen dosyada eski yol çalışır: Claude yeni sekmede açılır.
const ICERDE = !!(window.claude && window.claude.use), cevap = $("cevap");
let ornek = null; const hazir = ICERDE ? Promise.resolve(window.claude.use("sample")).then(s => (ornek = s || null), () => null) : Promise.resolve(null);
let gecmis = [], kes = null; // gecmis: {kim, soru, mesaj, cevap}
// Her uzmanın mesleki el kitabı. Yalnız masanın içinden sorunca eklenir, adres satırına sığmaz.
const BILGI = window.BILGILER, UZMANLIK = ids => "\n\nPROFESSIONAL HANDBOOKS. Each specialist works strictly from their own handbook: pick the one or two tools and the question type that fit THIS decision, apply them to my facts, show the result in plain Turkish (do not recite the handbook or name tools in English). Specialists must sound like different professions, not one voice. If the handbook shows an expert is needed or a rate must be checked, say so.\n\n" + ids.map(i => BILGI[i]).join("\n\n");
const FIKIR = "\n\nBefore the Görüşüm line, each of the five specialists adds one line starting \"Fikrim: \" with one concrete, original idea from their own profession that improves this decision for me (something to do, change or ask; not a repeat of their analysis or of another's idea).";
const BICIM = "\n\nOutput layout, follow exactly: each heading alone on its own line, in capitals: 1. TUR / HESAPÇI / ŞÜPHECİ / MÜŞTERİ / RAKİP / CESUR / 2. TUR: ÇAPRAZ SORGU (then one line per specialist, \"HESAPÇI: ...\") / HAKEM / KARAR KARTI. No tables. The first sentence of each specialist is under 12 words, because it is shown in a speech balloon.";
const DEVAM = "\n\n(Kurallar ve yazım düzeni aynı. Eksik bilgileri şimdi aldıysan masayı baştan sona çalıştır. Masa zaten görüş verdiyse yalnız ilgili uzmanlar kendi başlığı altında kısaca cevap versin; görüş değiştiyse KARAR KARTI'nı yeniden yaz.)";
const HATA = { not_granted: "Claude'a izin verilmedi. Sayfayı yenile, sorunca çıkan kutuda izin ver.", sampling_disabled: "Bu hesapta Claude bu sayfada çalışmıyor.", rate_limited: "Claude kullanım hakkın şimdilik doldu. Bir süre sonra tekrar dene.", session_expired: "Claude oturumun kapanmış. Giriş yapıp tekrar dene.", refused: "Claude bu soruya cevap vermedi. Başka türlü yazıp dene.", empty_completion: "Cevap boş geldi. Biraz kısaltıp tekrar dene." };

function satirlar(m) { return m.replace(/([^\n*\s])[ \t]+(\**Görüşüm:)/g, "$1\n$2").replace(/([.!?)])[ \t]+(\**Fikrim:)/g, "$1\n$2").split("\n").map(h => h.replace(/[*#`>]/g, "").replace(/^\s*[-•]\s+/, "• ").trim()); }
function ayristir(m) {
  const b = []; let s = null, tur = 1; const ac = o => { s = { satir: [], ...o }; b.push(s); };
  for (const l of satirlar(m)) {
    if (!l || /^[-_=]{3,}$/.test(l)) continue;
    if (/^[12]\. ?TUR/.test(l)) { tur = +l[0]; if (tur === 2) ac({ tip: "sorgu" }); else s = null; continue; }
    if (/^KARAR KARTI/.test(l)) { ac({ tip: "kart" }); continue; }
    const y = l.replace(/^• /, ""), u = UZ.find(u => y.startsWith(u.ad) && /^\s*($|[:(–—-])/.test(y.slice(u.ad.length)));
    if (u) { const kalan = y.slice(u.ad.length).replace(/^[\s:.,–—-]+/, "");
      if (s && s.tip === "sorgu" && u.id !== "hakem") { s.satir.push({ id: u.id, y: kalan }); continue; }
      ac({ tip: "uzman", id: u.id }); if (kalan) s.satir.push(kalan); continue; }
    if (s && s.tip === "kart" && !/^(Masanın görüşü|Puan|Neden|En büyük risk|Fikrimi|Yarın|30 gün)/.test(l)) ac({ tip: "dip" });
    if (!s) ac({ tip: "soru" });
    if (s.tip === "sorgu" && s.satir.length) s.satir[s.satir.length - 1].y += " " + l; else if (s.tip === "sorgu") s.satir.push({ id: null, y: l }); else s.satir.push(l);
  }
  return b;
}
const D = (e, c, y) => { const o = document.createElement(e); if (c) o.className = c; if (y != null) o.textContent = y; return o; };
const uz = id => UZ.find(u => u.id === id), oyBul = s => { const x = s.map(l => /^Görüşüm:\s*(.+)$/.exec(typeof l === "string" ? l : "")).find(Boolean); return x ? x[1].replace(/[.\s]+$/, "") : ""; };
const oyRenk = o => /KÜÇÜK/.test(o) ? "#f2b33d" : /YAPMA/.test(o) ? "#ff7a70" : "#5fd39a";
function uzmanKutusu(id, satir, derin) {
  const u = uz(id), k = D("section", "uk"), bas = D("button", "ub"), oy = oyBul(satir); k.style.setProperty("--renk", u.renk2 || u.renk); bas.append(D("b", "", u.ad), D("span", "", derin ? "Derin analiz" : u.unvan)); bas.addEventListener("click", () => { if (sahne) sahne.odak(id); });
  if (oy) { const e = D("em", "oy", oy); e.style.background = oyRenk(oy); bas.append(e); }
  k.append(bas); satir.forEach(l => { if (/^Fikrim:/.test(l)) { const f = D("p", "fikir"); f.append(D("b", "", "Fikrim: "), l.slice(7).trim()); k.append(f); } else if (!/^Görüşüm:/.test(l)) k.append(D("p", derin && /^\d+\. [^a-zçğıöşü]{3}/.test(l) ? "bas" : "", l)); }); return k;
}
function kartKutusu(satir) {
  const k = D("section", "kk"); k.append(D("h2", "", "Karar kartı"));
  satir.forEach(l => { const i = l.indexOf(":"); if (i < 0) { k.append(D("p", "", l)); return; } const a = l.slice(0, i), d = l.slice(i + 1).trim(); if (/^Masanın/.test(a)) { const v = D("div", "hukum"); v.append(D("span", "", a), D("strong", "", d)); v.style.setProperty("--oy", oyRenk(d)); k.append(v); } else { const r = D("div", "kr"); r.append(D("span", "", a), D("p", "", d)); k.append(r); } }); return k;
}
function cevapCiz(yaziliyor) {
  cevap.querySelectorAll(".tur").forEach(x => x.remove()); const yer = $("cIc");
  [...gecmis].reverse().forEach((g, n) => { const o = D("div", "tur"); o.append(D("p", "sen", "Sen: " + g.soru));
    if (g.kim !== "masa") { if (g.cevap) o.append(uzmanKutusu(g.kim, satirlar(g.cevap).filter(l => l && !/^[-_=]{3,}$/.test(l)), true)); }
    else { const b = ayristir(g.cevap), kart = b.find(x => x.tip === "kart"); if (kart && !(yaziliyor && !n)) o.append(kartKutusu(kart.satir));
      b.forEach(x => { if (x.tip === "uzman") o.append(uzmanKutusu(x.id, x.satir)); else if (x.tip === "sorgu") { const k = D("section", "uk sorgu"); k.append(D("h3", "", "Birbirlerine itirazları")); x.satir.forEach(s => { const p = D("p"); if (s.id) { const a = D("b", "", uz(s.id).ad + ": "); p.append(a); } p.append(s.y); k.append(p); }); o.append(k); } else if (x.tip === "soru") { const k = D("section", "uk soru"); k.append(D("h3", "", "Masanın sana sözü")); x.satir.forEach(l => k.append(D("p", "", l))); o.append(k); } else if (x.tip === "dip") x.satir.forEach(l => o.append(D("p", "dip", l))); }); }
    if (g.not) o.append(D("p", "dip", g.not)); yer.append(o); });
  document.body.classList.toggle("acik", gecmis.some(g => g.cevap));
}
function kipAyarla() {
  const var1 = gecmis.length > 0; $("sor").textContent = kes ? "Durdur" : var1 ? "Gönder" : "Masaya sor"; $("yeni").hidden = !var1 || !!kes;
  $("etiket").textContent = kes ? "Masa çalışıyor, biraz bekle." : var1 ? "Masaya cevap ver ya da sor." : "Kararın ne? Rakamlarını da yaz, yazmazsan tahmin eder.";
  kutu.placeholder = var1 ? "Aklına takılanı yaz" : ILKYER;
}
const ozet = s => { const oy = oyBul(s), ilk = (s.find(l => typeof l === "string" && !/^Görüşüm:/.test(l)) || "").split(/(?<=[.!?])\s/)[0]; let k = ilk; if (k.length > 78) k = k.slice(0, 78).replace(/\s+\S*$/, "") + "…"; return k + (oy ? " Bence: " + oy + "." : ""); };

async function masadaSor(kim) {
  if (kes) { kes.abort(); return; }
  let soru = kutu.value.trim(); const devam = gecmis.length > 0;
  if (kim !== "masa" && devam && soru.length < 8) soru = gecmis[0].soru;
  if (soru.length < (devam ? 1 : 8)) { durum.textContent = devam ? "Önce cevabını ya da sorunu yaz." : "Önce kararını yaz. Örnek: Dükkan açayım mı? 300 bin TL birikimim var."; kutu.focus(); return; }
  const turlar = []; gecmis.forEach(g => { if (g.cevap) turlar.push({ role: "user", content: g.mesaj }, { role: "assistant", content: g.cevap }); });
  const mesaj = kim !== "masa" ? yazi(kim, soru) + UZMANLIK([kim]) : turlar.length ? soru + DEVAM : yazi("masa", soru) + UZMANLIK(UZ.map(u => u.id)) + FIKIR + BICIM; turlar.push({ role: "user", content: mesaj });
  const g = { kim, soru, mesaj, cevap: "" }, ctl = kes = new AbortController(); gecmis.push(g); sec(null); elle.hidden = true; kipAyarla();
  durum.textContent = kim === "masa" ? "Altısı birden çalışıyor. Cevap 1-2 dakika sürebilir." : uz(kim).ad + " çalışıyor. Cevap 1-2 dakika sürebilir.";
  if (sahne) sahne.dinle(kim, true); setTimeout(() => { if (kes === ctl && !ctl.signal.aborted) ozelSozler(kim, soru, ctl.signal); }, 50); const dedi = new Set();
  const konustur = (m, son) => { if (kim !== "masa" || !sahne) return; const b = ayristir(m); b.forEach((x, i) => { if (x.tip === "uzman" && x.satir.length && (son || i < b.length - 1) && !dedi.has(x.id)) { dedi.add(x.id); sahne.soyle(x.id, ozet(x.satir)); } }); };
  let bitisSozu = "", tamam = false;
  try {
    const s = await sonuc(turlar, ctl.signal, m => { g.cevap = m; cevapCiz(true); konustur(m, false); });
    g.cevap = s.text; if (s.truncated) g.not = "Cevap uzun geldi, sonu kesildi. \"Devam et\" yazıp gönderebilirsin."; konustur(s.text, true); tamam = true;
    const kartVar = kim === "masa" && ayristir(s.text).some(x => x.tip === "kart");
    if (kim !== "masa") { bitisSozu = "Analizim hazır. Yanılabilirim, son karar senin."; durum.textContent = "Analiz hazır. Yanlış gelen yeri yaz, tekrar baksın."; }
    else if (kartVar) { bitisSozu = "Görüşümüz hazır. Yanılabiliriz, son karar senin."; durum.textContent = "Karar kartın hazır. Aklına takılanı yaz, masa devam etsin."; }
    else if (!dedi.size) { bitisSozu = "Önce sana sorularımız var."; durum.textContent = "Masa sana soru sordu. Cevaplarını yaz, Gönder'e bas."; }
    else { bitisSozu = "Cevabımız hazır. Yanılabiliriz."; durum.textContent = "Cevap hazır. Devam etmek istersen yaz."; }
    kutu.value = "";
  } catch (e) {
    const kod = e && e.code; if (e && e.text) g.cevap = e.text; if (kod === "refused") g.cevap = "";
    durum.textContent = kod === "cancelled" ? "Durduruldu." : HATA[kod] || "Bağlantı koptu. Tekrar dene.";
    if (!g.cevap) gecmis.pop(); else g.not = "Cevap yarım kaldı."; kutu.value = soru;
  }
  kes = null; cevapCiz(false); cevap.scrollTop = 0; kipAyarla(); sakla(); if (sahne) { sahne.kagit(gecmis.length ? gecmis[0].soru : kutu.value); sahne.bitir(bitisSozu, kim, tamam); }
}
// Uzmanlar çalışırken bu karara özel şeyler söylesin. Gelmezse hazır sözler döner, ana cevabı etkilemez.
function ozelSozler(kim, soru, signal) {
  if (!sahne || !ornek) return; const ids = kim === "masa" ? UZ.map(u => u.id) : [kim], n = kim === "masa" ? 4 : 8;
  ornek.json(`Kararım: «${soru}»\n\nA panel is examining this decision. Write what each panel member mutters while working, in natural spoken Turkish, first person, under 9 words each, each about a concrete detail of THIS decision (its own numbers, place, people). They are questions or things being checked, never conclusions, never invented facts, no "kesin" or "garanti". All lines different. Members: ${ids.map(i => i + " = " + uz(i).unvan).join(", ")}. Reply with only a JSON object: {${ids.map(i => `"${i}": [${n} strings]`).join(", ")}}`, { modelTier: "default", effort: "low", signal })
    .then(o => { if (!signal.aborted && o && typeof o === "object") sahne.mirildan(o); }, () => {});
}
const sonuc = (turlar, signal, yaz) => ornek(turlar, { signal, cache: false, onText: ({ text }) => yaz(text) });
const sakla = () => depo.yaz("gecmis", gecmis.slice(-6));
if (ICERDE) {
  document.body.classList.add("icerde"); kutu.maxLength = 2000; $("calisSoz").textContent = "Masa düşünüyor";
  durum.textContent = "Cevap burada, masada çıkar. Claude ilk seferde izin ister, izin ver.";
  $("yeni").addEventListener("click", () => { gecmis = []; kutu.value = ""; sakla(); cevapCiz(false); kipAyarla(); durum.textContent = "Yeni kararını yaz."; if (sahne) { sahne.kagit(""); sahne.sus(); } kutu.focus(); });
}

// 3 boyut açılmazsa da her şey çalışsın diye düz liste
{ const l = $("liste"); UZ.forEach(u => { const b = document.createElement("button"); b.className = "kisi"; b.style.setProperty("--renk", u.renk); const a = document.createElement("b"); a.textContent = u.ad; const s = document.createElement("span"); s.textContent = u.unvan; b.append(a, s); b.addEventListener("click", () => sec(u.id)); l.append(b); }); }

// ---------- Sahne ----------
let sahne = null;
try { sahne = kur(); document.body.classList.add("uc"); } catch (e) { document.body.classList.add("duz"); }
$("yukleniyor").remove();
if (ICERDE) { // son konuşma kapanıp açılınca da masada dursun
  const hot = window.claude.hot; try { hot && hot.snapshot(() => ({ k: kutu.value, g: gecmis.filter(g => g.cevap) })); } catch (e) {}
  const kur2 = v => { const g = v && v.g || depo.oku("gecmis", []); if (!gecmis.length && Array.isArray(g)) gecmis = g.filter(x => x && typeof x.cevap === "string" && x.cevap && METIN[x.kim]); if (v && v.k) kutu.value = v.k; else if (gecmis.length) kutu.value = ""; cevapCiz(false); kipAyarla(); if (sahne) sahne.kagit(gecmis.length ? gecmis[0].soru : kutu.value); };
  kur2(hot && hot.data);
}

function kur() {
  const cv = $("sahne");
  const r = new THREE.WebGLRenderer({ canvas: cv, antialias: true, preserveDrawingBuffer: false });
  r.setPixelRatio(Math.min(devicePixelRatio || 1, 2)); r.toneMapping = THREE.ACESFilmicToneMapping; r.toneMappingExposure = 0.86; r.shadowMap.enabled = true; r.shadowMap.type = THREE.PCFSoftShadowMap;
  const sc = new THREE.Scene(); sc.background = new THREE.Color("#171421");
  { const pm = new THREE.PMREMGenerator(r); sc.environment = pm.fromScene(new RoomEnvironment(), 0.04).texture; sc.environmentIntensity = 0.3; }
  const kam = new THREE.PerspectiveCamera(50, 1, 0.05, 40), GOZ = new THREE.Vector3(0, 1.5, 2.36); kam.position.copy(GOZ);
  const M = (c, o = {}) => new THREE.MeshStandardMaterial({ color: c, roughness: 0.7, ...o }), RB = (w, h, d, q = 0.01) => new RoundedBoxGeometry(w, h, d, 3, q);
  const ekle = (g, m, x = 0, y = 0, z = 0, p = sc) => { const o = new THREE.Mesh(g, m); o.position.set(x, y, z); p.add(o); return o; };
  const golge = o => { o.traverse(q => { if (q.isMesh) { q.castShadow = q.receiveShadow = true; } }); return o; };
  let toh = 7; const rnd = () => (toh = (toh * 16807) % 2147483647) / 2147483647;
  const doku = (w, h, ciz) => { const c = document.createElement("canvas"); c.width = w; c.height = h; ciz(c.getContext("2d"), w, h); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t; };
  const ahsap = (a, b, n) => doku(1024, 1024, (x, w, h) => { x.fillStyle = a; x.fillRect(0, 0, w, h); for (let i = 0; i < n; i++) { const y = rnd() * h, g = 4 + rnd() * 16, f = rnd() * 6; x.strokeStyle = b; x.globalAlpha = 0.04 + rnd() * 0.13; x.lineWidth = 0.6 + rnd() * 2.6; x.beginPath(); for (let k = 0; k <= w; k += 32) x.lineTo(k, y + Math.sin(k * 0.006 + f) * g + Math.sin(k * 0.021 + f * 2) * 2); x.stroke(); } x.globalAlpha = 1; });

  // oda: ahşap çıtalar, geniş pencere, sıcak ışık şeridi
  const zemin = ekle(new THREE.CircleGeometry(7, 64), M("#fff", { map: ahsap("#3a2a22", "#120b08", 260), roughness: 0.42 })); zemin.rotation.x = -Math.PI / 2; zemin.receiveShadow = true;
  const hali = ekle(new THREE.CylinderGeometry(2.75, 2.75, 0.012, 72), M("#2c3350", { roughness: 1 }), 0, 0.006, 0); hali.receiveShadow = true;
  ekle(new THREE.TorusGeometry(2.62, 0.016, 8, 96), M("#c89b5a", { roughness: 0.9 }), 0, 0.012, 0).rotation.x = Math.PI / 2;
  const RD = 5, PA = 1.02; // pencere yarım açısı
  ekle(new THREE.CylinderGeometry(RD + 0.12, RD + 0.12, 4.4, 72, 1, true), M("#2a2230", { side: THREE.BackSide, roughness: 1 }), 0, 2.2, 0);
  { const n = 132, c = new THREE.InstancedMesh(RB(0.075, 4.2, 0.07, 0.012), M("#fff", { map: ahsap("#8a5c3c", "#3a2113", 220), roughness: 0.6 }), n), m = new THREE.Matrix4(), q = new THREE.Quaternion(), yy = new THREE.Vector3(0, 1, 0), bir = new THREE.Vector3(1, 1, 1); let k = 0; for (let i = 0; i < n; i++) { const a = i / n * Math.PI * 2 + 0.01, f = Math.abs(Math.atan2(Math.sin(a - Math.PI), Math.cos(a - Math.PI))); if (f < PA + 0.03) continue; m.compose(new THREE.Vector3(Math.sin(a) * RD, 2.1, Math.cos(a) * RD), q.setFromAxisAngle(yy, a), bir); c.setMatrixAt(k++, m); } c.count = k; c.receiveShadow = true; sc.add(c); }
  { const t = doku(2048, 768, (x, w, h) => { const g = x.createLinearGradient(0, 0, 0, h); g.addColorStop(0, "#16204a"); g.addColorStop(0.45, "#4a3f78"); g.addColorStop(0.72, "#c8685f"); g.addColorStop(0.86, "#f4a765"); g.addColorStop(1, "#f9c98a"); x.fillStyle = g; x.fillRect(0, 0, w, h);
      for (let i = 0; i < 90; i++) { x.fillStyle = "rgba(255,255,255," + (0.2 + rnd() * 0.6) + ")"; x.fillRect(rnd() * w, rnd() * h * 0.3, 2, 2); }
      for (let i = 0; i < 16; i++) { const y = h * (0.35 + rnd() * 0.35), q = 150 + rnd() * 320, bx = rnd() * w, gg = x.createRadialGradient(0, 0, 0, 0, 0, 1); gg.addColorStop(0, "rgba(255,190,150,.28)"); gg.addColorStop(1, "rgba(255,190,150,0)"); x.save(); x.translate(bx, y); x.scale(q, 16 + rnd() * 16); x.fillStyle = gg; x.fillRect(-1, -1, 2, 2); x.restore(); }
      [["#7c4a68", 0.4, 30], ["#3f2d52", 0.36, 46], ["#1b1a33", 0.3, 60]].forEach(([c, yk, n], k) => { let bx = -20; while (bx < w) { const bw = 26 + rnd() * 62, bh = h * (0.12 + rnd() * yk); x.fillStyle = c; x.fillRect(bx, h - bh, bw, bh); if (rnd() < 0.2) x.fillRect(bx + bw / 2 - 2, h - bh - 30, 4, 30); if (k) for (let yy = h - bh + 10; yy < h - 8; yy += 13) for (let xx = bx + 6; xx < bx + bw - 7; xx += 11) if (rnd() < (k === 2 ? 0.42 : 0.25)) { x.fillStyle = rnd() < 0.85 ? "#ffd28a" : "#cfe4ff"; x.globalAlpha = 0.5 + rnd() * 0.5; x.fillRect(xx, yy, 5, 7); x.globalAlpha = 1; } bx += bw + rnd() * 10; } }); });
    t.wrapS = THREE.RepeatWrapping; t.repeat.x = -1; ekle(new THREE.CylinderGeometry(RD + 0.05, RD + 0.05, 2.75, 64, 1, true, Math.PI - PA, PA * 2), new THREE.MeshBasicMaterial({ map: t, side: THREE.BackSide, toneMapped: false, color: "#c9c4cf" }), 0, 2.12, 0);
    const cer = M("#1c1822", { roughness: 0.4, metalness: 0.5 }); for (let i = 0; i <= 6; i++) { const a = Math.PI - PA + i / 6 * PA * 2, o = ekle(RB(0.06, 2.8, 0.09), cer, Math.sin(a) * (RD - 0.02), 2.12, Math.cos(a) * (RD - 0.02)); o.rotation.y = a; }
    [0.74, 3.5].forEach(y => ekle(new THREE.CylinderGeometry(RD, RD, 0.08, 64, 1, true, Math.PI - PA, PA * 2), M("#1c1822", { side: THREE.DoubleSide }), 0, y, 0)); ekle(new THREE.CylinderGeometry(RD, RD, 0.7, 64, 1, true, Math.PI - PA, PA * 2), M("#6b4630", { side: THREE.BackSide, roughness: 0.6 }), 0, 0.35, 0); ekle(new THREE.CylinderGeometry(RD, RD, 0.9, 64, 1, true, Math.PI - PA, PA * 2), M("#3a2d38", { side: THREE.BackSide }), 0, 3.98, 0); }
  const tavan = ekle(new THREE.CircleGeometry(RD + 0.1, 64), M("#2c2530", { roughness: 1 }), 0, 4.2, 0); tavan.rotation.x = Math.PI / 2;
  ekle(new THREE.TorusGeometry(RD - 0.14, 0.022, 8, 120), new THREE.MeshBasicMaterial({ color: "#ffcf8f" }), 0, 4.1, 0).rotation.x = Math.PI / 2;
  // bitkiler
  const yaprakM = M("#3f7a4a", { roughness: 0.6, side: THREE.DoubleSide }); { const yg = new THREE.PlaneGeometry(0.15, 0.62, 4, 10), p = yg.attributes.position; for (let i = 0; i < p.count; i++) { const k = (p.getY(i) + 0.31) / 0.62; p.setXYZ(i, p.getX(i) * Math.sin(Math.PI * Math.min(1, 0.06 + k * 0.94)), k * 0.62, -k * k * 0.22 + Math.abs(p.getX(i)) * 0.5); } yg.computeVertexNormals();
    [112, 248].forEach(d => { const a = d * Math.PI / 180, g = new THREE.Group(); g.position.set(Math.sin(a) * 4.1, 0, Math.cos(a) * 4.1); sc.add(g); ekle(new THREE.CylinderGeometry(0.24, 0.18, 0.5, 32), M("#d9cfc0", { roughness: 0.5 }), 0, 0.25, 0, g); ekle(new THREE.CylinderGeometry(0.215, 0.215, 0.02, 32), M("#2a1c14"), 0, 0.505, 0, g); for (let i = 0; i < 22; i++) { const o = ekle(yg, yaprakM, 0, 0.5 + rnd() * 0.25, 0, g); o.rotation.set(-0.15 - rnd() * 0.75, i * 2.4, 0, "YXZ"); o.scale.setScalar(1 + rnd() * 0.9); } golge(g); }); }

  // ışık
  sc.add(new THREE.HemisphereLight("#cfd6ff", "#4a3326", 0.55));
  const ana = new THREE.SpotLight("#ffe2b8", 34, 9, 0.98, 0.65, 1.7); ana.position.set(0, 3.35, 0.55); ana.target.position.set(0, 0.8, -0.25); ana.castShadow = true; ana.shadow.mapSize.set(2048, 2048); ana.shadow.bias = -0.0004; ana.shadow.normalBias = 0.012; ana.shadow.radius = 5; ana.shadow.camera.near = 0.5; ana.shadow.camera.far = 6; sc.add(ana, ana.target);
  const yuzI = new THREE.DirectionalLight("#fff0dc", 0.95); yuzI.position.set(0.9, 2.3, 4); sc.add(yuzI);
  [[-3.4, 2.6, -3, "#ff9d66", 7], [3.4, 2.6, -3, "#8fa4ff", 7]].forEach(([x, y, z, c, g]) => { const l = new THREE.PointLight(c, g, 8, 1.8); l.position.set(x, y, z); sc.add(l); });
  { const pr = M("#c79a52", { metalness: 0.9, roughness: 0.25 }); const o = ekle(new THREE.TorusGeometry(0.72, 0.022, 14, 96), pr, 0, 3.05, 0); o.rotation.x = Math.PI / 2; const q = ekle(new THREE.TorusGeometry(0.72, 0.014, 10, 96), new THREE.MeshBasicMaterial({ color: "#fff0cf" }), 0, 3.026, 0); q.rotation.x = Math.PI / 2; [0, 2.09, 4.19].forEach(a => ekle(new THREE.CylinderGeometry(0.004, 0.004, 1.15, 6), pr, Math.sin(a) * 0.72, 3.62, Math.cos(a) * 0.72)); }

  // masa
  const RM = 1.32, YM = 0.76;
  const ust = new THREE.LatheGeometry([[0, -0.06], [RM - 0.04, -0.06], [RM - 0.008, -0.045], [RM, -0.022], [RM - 0.006, -0.006], [RM - 0.02, 0], [0, 0]].map(p => new THREE.Vector2(...p)), 128); { const p = ust.attributes.position, uv = ust.attributes.uv; for (let i = 0; i < p.count; i++) uv.setXY(i, p.getX(i) / 2.7 + 0.5, p.getZ(i) / 2.7 + 0.5); }
  golge(ekle(ust, new THREE.MeshPhysicalMaterial({ map: ahsap("#8a5430", "#341a0c", 420), roughness: 0.5, clearcoat: 0.35, clearcoatRoughness: 0.35, side: THREE.DoubleSide }), 0, YM, 0));
  const pirinc = M("#d0a158", { metalness: 0.95, roughness: 0.28 }); ekle(new THREE.RingGeometry(0.5, 0.507, 96), pirinc, 0, YM + 0.0012, 0).rotation.x = -Math.PI / 2;
  golge(ekle(new THREE.CylinderGeometry(0.2, 0.26, 0.64, 48), M("#3b2418", { roughness: 0.5 }), 0, 0.38, 0)); golge(ekle(new THREE.CylinderGeometry(0.62, 0.66, 0.05, 64), pirinc, 0, 0.04, 0));
  { const g = new THREE.Group(); g.position.set(0, YM, 0); sc.add(g); ekle(new THREE.CylinderGeometry(0.085, 0.07, 0.07, 32), M("#efe7da", { roughness: 0.4 }), 0, 0.035, 0, g); ekle(new THREE.CylinderGeometry(0.076, 0.076, 0.004, 32), M("#2a1c14"), 0, 0.069, 0, g); for (let i = 0; i < 16; i++) { const a = i * 2.4, o = ekle(new THREE.ConeGeometry(0.014, 0.085, 6), M("#5d9a63"), Math.sin(a) * 0.04, 0.095, Math.cos(a) * 0.04, g); o.rotation.set(Math.cos(a) * 0.75, 0, -Math.sin(a) * 0.75); } golge(g); }

  // önündeki kağıt ve kalem
  const kc = document.createElement("canvas"); kc.width = 820; kc.height = 1060; const kx = kc.getContext("2d"), kt = new THREE.CanvasTexture(kc); kt.colorSpace = THREE.SRGBColorSpace; kt.anisotropy = 8;
  const kagitG = new THREE.Group(); kagitG.position.set(0, YM, 0.84); sc.add(kagitG); ekle(RB(0.43, 0.01, 0.54, 0.004), M("#2b2130", { roughness: 0.55 }), 0, 0.0055, 0, kagitG); const kg = ekle(new THREE.PlaneGeometry(0.39, 0.504), M("#fff", { map: kt, roughness: 0.95 }), 0, 0.0118, 0, kagitG); kg.rotation.x = -Math.PI / 2; golge(kagitG);
  const F = "px system-ui,Segoe UI,Arial";
  function kagit(t) { kx.fillStyle = "#fffdf7"; kx.fillRect(0, 0, 820, 1060); kx.fillStyle = "#1b2240"; kx.font = "800 112" + F; kx.fillText("KARARIM", 56, 132); kx.fillStyle = "#d0a158"; kx.fillRect(56, 164, 708, 8); kx.font = "600 82" + F; kx.fillStyle = t ? "#222" : "#8f897c";
    const ws = (t || "Aklındaki kararı aşağıya yaz, burada görünsün.").split(/\s+/); let s = "", y = 268; for (const w of ws) { const d = s ? s + " " + w : w; if (kx.measureText(d).width > 708 && s) { kx.fillText(s, 56, y); y += 100; s = w; if (y > 980) { s = "…"; break; } } else s = d; } kx.fillText(s, 56, y); kt.needsUpdate = true; }
  kagit(kutu.value);
  const kalemYap = () => { const k = new THREE.Group(); ekle(new THREE.CylinderGeometry(0.0065, 0.0065, 0.12, 14), M("#1d2340", { roughness: 0.25 }), 0, 0.075, 0, k); ekle(new THREE.ConeGeometry(0.0065, 0.018, 14), pirinc, 0, 0.006, 0, k).rotation.x = Math.PI; ekle(new THREE.CylinderGeometry(0.007, 0.007, 0.006, 14), pirinc, 0, 0.105, 0, k); return golge(k); };
  { const k = kalemYap(); k.rotation.set(Math.PI / 2, 0, 0.35); k.position.set(0.27, YM + 0.0075, 0.78); sc.add(k); }

  // kendi kolların
  const ben = kisiYap({ id: "ben", renk: "#2e3a5c", ten: "#e3ae8c", gomlek: "#f4f5fa", ust: "blazer", sac: "yok", en: 1, cene: 0.5, burun: 1, goz: "#333", kapak: 0, kas: 0, gul: 0, sacRenk: "#222" }); ben.nefes.visible = false; ben.g.position.set(0, -0.19, 1.67); ben.g.rotation.y = Math.PI; sc.add(ben.g);
  const benKur = t => ben.kollar.forEach(k => { v1.set(k.s * 0.3, YM + 0.19 + 0.022 + 0.0012 * Math.sin(t + k.s), 0.455); k.kur(v1, -k.s * 0.35); }); const v1 = new THREE.Vector3();

  // uzmanlar
  const RK = 1.68, kisiler = {}, hedefler = [];
  const ec = doku(256, 512, x => { x.fillStyle = "#f6f8ff"; x.fillRect(0, 0, 256, 512); for (let i = 0; i < 24; i++) { x.fillStyle = ["#3b6fd8", "#9aa5c4", "#9aa5c4", "#2f9c7a"][i % 4]; x.fillRect(18, 10 + i * 21.33, 60 + rnd() * 150, 8); } }); ec.wrapT = THREE.RepeatWrapping;
  const ekranM = new THREE.MeshBasicMaterial({ map: ec, color: "#dfe6ff" }), kapali = new THREE.MeshBasicMaterial({ color: "#11131c" });
  const belge = doku(360, 480, x => { x.fillStyle = "#fffdf7"; x.fillRect(0, 0, 360, 480); x.fillStyle = "#2b3150"; x.fillRect(30, 30, 170, 16); for (let i = 0; i < 15; i++) { x.fillStyle = "#a9adbd"; x.fillRect(30, 70 + i * 17, 200 + rnd() * 100, 6); } [70, 120, 90, 150, 60].forEach((h, i) => { x.fillStyle = i === 3 ? "#e07a1f" : "#5b78b8"; x.fillRect(40 + i * 56, 460 - h * 0.75, 36, h * 0.75); }); });
  const belgeM = M("#fff", { map: belge, roughness: 0.95, side: THREE.DoubleSide });
  UZ.forEach((u, no) => {
    const a = u.aci * Math.PI / 180, k = kisiYap(u), g = k.g; g.position.set(Math.sin(a) * RK, 0, Math.cos(a) * RK); g.rotation.y = a + Math.PI; sc.add(g);
    const deri = M(u.id === "hakem" ? "#4a2a26" : "#2b2c38", { roughness: 0.5 }), krom = M("#7d8290", { metalness: 0.8, roughness: 0.45 }), sn = new THREE.Group(); g.add(sn);
    const yk = u.id === "hakem" ? 0.84 : 0.66; const sirt = ekle(RB(0.54, yk, 0.1, 0.045), deri, 0, 0.56 + yk / 2, -0.24, sn); sirt.rotation.x = -0.06; ekle(RB(0.54, 0.11, 0.5, 0.045), deri, 0, 0.45, 0.0, sn); ekle(new THREE.CylinderGeometry(0.03, 0.03, 0.36, 16), krom, 0, 0.22, 0, sn); ekle(new THREE.CylinderGeometry(0.27, 0.29, 0.03, 32), krom, 0, 0.03, 0, sn);
    golge(sn);
    // masadaki eşyalar (z: 0.44 masa kenarı). Hepsi ayrı yerde, üst üste binmez.
    const es = new THREE.Group(); es.position.z = -0.06; g.add(es); let ekran = null, sayfa = null, kalem = null; const isYer = new THREE.Vector3(0, YM + 0.1, 0.74);
    if (u.cihaz === "pc") { const al = M("#c3c8d4", { metalness: 0.85, roughness: 0.3 }); ekle(RB(0.31, 0.014, 0.215, 0.006), al, 0, YM + 0.008, 0.66, es); ekle(RB(0.27, 0.003, 0.1, 0.001), M("#20222c"), 0, YM + 0.016, 0.69, es); { const ts = new THREE.InstancedMesh(new THREE.BoxGeometry(0.0195, 0.003, 0.0185), M("#3a3d4b"), 44), mm = new THREE.Matrix4(); for (let i = 0; i < 44; i++) ts.setMatrixAt(i, mm.makeTranslation((i % 11 - 5) * 0.0238, YM + 0.0182, 0.655 + Math.floor(i / 11) * 0.0235)); es.add(ts); } ekle(RB(0.09, 0.002, 0.055, 0.0009), M("#aab0bf", { metalness: 0.7, roughness: 0.35 }), 0, YM + 0.0155, 0.592, es);
      const kp = new THREE.Group(); kp.position.set(0, YM + 0.014, 0.768); kp.rotation.x = 0.3; es.add(kp); ekle(RB(0.31, 0.2, 0.008, 0.0038), al, 0, 0.102, 0.002, kp); ekran = ekle(new THREE.PlaneGeometry(0.288, 0.176), kapali, 0, 0.103, -0.0032, kp); ekran.rotation.y = Math.PI; ekle(new THREE.CircleGeometry(0.014, 24), M(u.renk, { roughness: 0.3 }), 0, 0.1, 0.0068, kp); }
    else { ekle(RB(0.3, 0.012, 0.37, 0.005), deri, 0, YM + 0.0065, 0.68, es); [0, 1, 2].forEach(i => { const q = ekle(new THREE.BoxGeometry(0.25, 0.0016, 0.33), belgeM, i * 0.003, YM + 0.0136 + i * 0.0018, 0.68, es); q.rotation.y = Math.PI + (i - 1) * 0.02; }); sayfa = new THREE.Group(); sayfa.position.set(0.125, YM + 0.0195, 0.68); es.add(sayfa); const q = ekle(new THREE.PlaneGeometry(0.25, 0.33, 10, 1), belgeM, -0.125, 0, 0, sayfa); q.rotation.set(-Math.PI / 2, 0, Math.PI); isYer.set(0, YM + 0.02, 0.64); kalem = kalemYap(); g.add(kalem); }
    // yan kağıtlar
    const yn = u.cihaz === "pc" ? 0.245 : 0.27; [0, 1].forEach(i => { const q = ekle(new THREE.BoxGeometry(0.13, 0.0016, 0.18), belgeM, -yn - i * 0.006, YM + 0.001 + i * 0.0018, 0.69, es); q.rotation.y = Math.PI + 0.12 + i * 0.13; });
    const ex = yn + 0.01;
    if (u.esya === "hesap") { const h = new THREE.Group(); ekle(RB(0.095, 0.014, 0.15, 0.006), M("#2a2d3a"), 0, 0.008, 0, h); ekle(new THREE.BoxGeometry(0.075, 0.003, 0.028), M("#b5e8c5", { emissive: "#4c9f74", emissiveIntensity: 0.5 }), 0, 0.016, 0.05, h); for (let i = 0; i < 16; i++) ekle(RB(0.015, 0.006, 0.015, 0.002), M(i % 4 === 0 ? "#e8902f" : "#e7e9f0"), -0.0285 + (i % 4) * 0.019, 0.017, 0.016 - Math.floor(i / 4) * 0.023, h); h.position.set(ex, YM, 0.69); h.rotation.y = -0.15; es.add(h); }
    if (u.esya === "kupa" || u.esya === "bardak") { const h = new THREE.Group(), m = M(u.esya === "kupa" ? "#f3efe6" : "#2b2f3d", { roughness: 0.25 }); ekle(new THREE.LatheGeometry([[0, 0], [0.03, 0], [0.037, 0.01], [0.039, 0.085], [0.036, 0.085], [0.034, 0.012], [0, 0.01]].map(p => new THREE.Vector2(...p)), 36), m, 0, 0.001, 0, h); ekle(new THREE.CylinderGeometry(0.0355, 0.0355, 0.002, 28), M("#3b2012", { roughness: 0.2 }), 0, 0.072, 0, h); ekle(new THREE.TorusGeometry(0.022, 0.0055, 10, 24), m, 0.055, 0.045, 0, h); h.position.set(ex, YM, 0.7); es.add(h); }
    if (u.esya === "canta") { const c = new THREE.Group(), m = M("#e9b949", { roughness: 0.45 }); ekle(RB(0.13, 0.125, 0.06, 0.016), m, 0, 0.064, 0, c); ekle(RB(0.134, 0.055, 0.066, 0.016), M("#cf9c2f", { roughness: 0.45 }), 0, 0.103, 0, c); ekle(RB(0.022, 0.016, 0.006, 0.002), pirinc, 0, 0.08, 0.035, c); ekle(new THREE.TorusGeometry(0.038, 0.0055, 10, 28, Math.PI), m, 0, 0.126, 0, c); c.position.set(ex + 0.01, YM, 0.7); c.rotation.y = -0.25; es.add(c); }
    if (u.esya === "tokmak") { const t = new THREE.Group(), w = M("#6e4023", { roughness: 0.35 }); ekle(new THREE.CylinderGeometry(0.048, 0.054, 0.02, 32), w, 0, 0.01, 0, t); const b = ekle(new THREE.CylinderGeometry(0.025, 0.025, 0.08, 28), w, 0, 0.046, 0, t); b.rotation.z = Math.PI / 2; [-0.03, 0.03].forEach(x => { const q = ekle(new THREE.CylinderGeometry(0.0262, 0.0262, 0.008, 28), pirinc, x, 0.046, 0, t); q.rotation.z = Math.PI / 2; }); const s = ekle(new THREE.CylinderGeometry(0.007, 0.009, 0.15, 16), w, 0, 0.046, -0.09, t); s.rotation.x = Math.PI / 2; t.position.set(ex, YM, 0.74); t.rotation.y = 0.2; es.add(t); }
    const lt = doku(640, 150, x => { x.fillStyle = "#1a1620"; x.fillRect(0, 0, 640, 150); x.fillStyle = u.renk2 || u.renk; x.fillRect(0, 0, 16, 150); x.fillStyle = "#fff"; x.font = "800 86" + F; x.textAlign = "center"; x.textBaseline = "middle"; x.fillText(u.ad, 328, 80); });
    const lv = new THREE.Group(); lv.position.set(0, YM + 0.0015, u.cihaz === "pc" ? 0.93 : 0.95); ekle(RB(0.3, 0.072, 0.012, 0.004), pirinc, 0, 0.038, 0, lv); ekle(new THREE.PlaneGeometry(0.29, 0.063), new THREE.MeshBasicMaterial({ map: lt }), 0, 0.038, 0.0066, lv); lv.rotation.x = -0.12; es.add(lv);
    golge(es);
    const h = ekle(new THREE.SphereGeometry(0.46, 8, 6), new THREE.MeshBasicMaterial({ visible: false }), 0, 1.2, 0.1, g); h.userData.id = u.id; hedefler.push(h);
    g.updateMatrixWorld(true); g.localToWorld(isYer);
    kisiler[u.id] = Object.assign(k, { u, no, ekran, sayfa, kalem, isYer, faz: no * 1.7 + 0.4, kirp: 1 + no * 0.7, konus: 0, is: 0, basYer: new THREE.Vector3() });
  });

  // bakış
  let yaw = 0, pit = -0.18, hYaw = 0, hPit = -0.18, PB = -0.18, odakId = null; const YMAX = 1.25, clamp = (v, a, b) => Math.max(a, Math.min(b, v));
  let b0 = null, suruk = false;
  cv.addEventListener("pointerdown", e => { b0 = { x: e.clientX, y: e.clientY, yaw: hYaw, pit: hPit }; suruk = false; cv.setPointerCapture(e.pointerId); });
  cv.addEventListener("pointermove", e => { if (!b0) return; const dx = e.clientX - b0.x, dy = e.clientY - b0.y; if (Math.abs(dx) + Math.abs(dy) > 6) suruk = true; if (suruk) { hYaw = clamp(b0.yaw + dx * 0.0036, -YMAX, YMAX); hPit = clamp(b0.pit + dy * 0.0026, -0.6, 0.25); } });
  const ray = new THREE.Raycaster(), fare = new THREE.Vector2();
  cv.addEventListener("pointerup", e => { if (b0 && !suruk) { const b = cv.getBoundingClientRect(); fare.set((e.clientX - b.left) / b.width * 2 - 1, -((e.clientY - b.top) / b.height) * 2 + 1); ray.setFromCamera(fare, kam); const v = ray.intersectObjects(hedefler)[0]; sec(v ? v.object.userData.id : null); } b0 = null; });
  cv.addEventListener("pointercancel", () => { b0 = null; });
  addEventListener("keydown", e => { if (e.target === kutu) return; if (e.key === "ArrowLeft") hYaw = clamp(hYaw + 0.25, -YMAX, YMAX); if (e.key === "ArrowRight") hYaw = clamp(hYaw - 0.25, -YMAX, YMAX); });
  function odak(id) { odakId = id; if (id) { const p = kisiler[id].g.position; hYaw = clamp(Math.atan2(-(p.x - GOZ.x), -(p.z - GOZ.z)) * 0.8, -YMAX, YMAX); hPit = -0.1; } }

  // Soru sorulunca hepsi aynı anda işe koyulur. Sen bu sekmeye dönünce başlarını kaldırırlar.
  let soz = [], sozT = 0, icte = false, bitSoz = "", bitKim = "hakem"; let dT = -1, dKim = null, calis = false, cT = 0, gittin = false, bitti = -1;
  // çalışırken söylenenler: herkes karışık sırayla konuşur, sözler bitmeden aynı söz dönmez
  let mir = null, mirT = 0, kisiSira = [], sonKonusan = null, havuz = {};
  const karis = a => { a = [...a]; for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
  function siradaki() { if (dKim !== "masa") kisiSira = [dKim]; else if (!kisiSira.length) { do kisiSira = karis(UZ.map(u => u.id)); while (kisiSira[0] === sonKonusan); } const id = sonKonusan = kisiSira.shift(); if (!havuz[id] || !havuz[id].length) havuz[id] = karis(kisiler[id].u.isler); return { id, y: havuz[id].shift() }; }
  function mirildan(o) { for (const id in kisiler) if (Array.isArray(o[id])) { const s = o[id].filter(x => typeof x === "string" && x.trim()).map(x => x.trim().slice(0, 70)).slice(0, 8); havuz[id] = [...s, ...karis(kisiler[id].u.isler)]; } }
  function soyle(id, y) { soz.push({ id, y, s: Math.min(6, 2.4 + y.length * 0.035) }); }
  function sus() { soz = []; sozT = 0; calis = false; bitti = -1; }
  function dinle(kim, ic = false) { mir = null; mirT = 0; kisiSira = []; havuz = {}; soz = []; sozT = 0; icte = ic; bitSoz = ""; dT = 0; dKim = kim; calis = true; cT = 0; gittin = document.hidden; bitti = -1; odakId = null; hYaw = 0; hPit = PB; }
  function bitir(y = "", kim = "masa", tamam = true) { if (calis) { calis = false; bitSoz = y; bitKim = kim === "masa" ? "hakem" : kim; bitti = tamam ? 0 : -1; if (!tamam) soz = []; } }
  document.addEventListener("visibilitychange", () => { if (document.hidden) gittin = true; else if (calis && !icte && gittin && cT > 4) bitir(); });

  const balon = $("balon"), calisYazi = $("calisiyor"), ipucu = $("ipucu"); let sonW = 0, sonH = 0, dikey = null;
  function boyut() { const pn = $("panel").offsetHeight, ck = document.body.classList.contains("acik") && !cevap.hidden, yan = ck && innerWidth >= 900, H = Math.max(ck && !yan ? 190 : 240, innerHeight - pn - (ck && !yan ? cevap.offsetHeight : 0)), W = innerWidth - (yan ? cevap.offsetWidth : 0); if (ck && !yan) cevap.style.bottom = pn + "px"; else cevap.style.bottom = ""; if (W === sonW && H === sonH) return; sonW = W; sonH = H; cv.style.height = H + "px"; cv.style.width = W + "px"; r.setSize(W, H, false); kam.aspect = W / H; const yatay = kam.aspect > 1.9 ? 84 : kam.aspect > 1.2 ? 78 : 52; kam.fov = clamp(2 * Math.atan(Math.tan(yatay * Math.PI / 360) / kam.aspect) * 180 / Math.PI, 30, kam.aspect < 1 ? 54 : 62); if (kam.aspect < 1 !== dikey) { dikey = kam.aspect < 1; PB = dikey ? -0.09 : -0.18; hPit = pit = PB; } kam.updateProjectionMatrix(); }
  boyut();

  const saat = new THREE.Clock(), v3 = new THREE.Vector3(), q = new THREE.Quaternion(), pq = new THREE.Quaternion(), q0 = new THREE.Quaternion(), m4 = new THREE.Matrix4(), hb = new THREE.Vector3(), UST = new THREE.Vector3(0, 1, 0), el = new THREE.Vector3();
  let t = 0; const ilerle = dt => { boyut(); t += dt;
    yaw += (hYaw - yaw) * Math.min(1, dt * 5); pit += (hPit - pit) * Math.min(1, dt * 5);
    kam.position.set(Math.sin(t * 0.45) * 0.008, GOZ.y + Math.sin(t * 1.05) * 0.005, GOZ.z); kam.rotation.set(pit, yaw + Math.sin(t * 0.21) * 0.01, 0, "YXZ"); kam.updateMatrixWorld(); benKur(t);
    if (dT >= 0) dT += dt; if (calis) { cT += dt; if (cT > 240 && !icte) bitir(); } if (soz.length) { sozT += dt; if (sozT > soz[0].s) { soz.shift(); sozT = 0; } } else if (bitti >= 0) { bitti += dt; if (bitti > 9) bitti = -1; }
    let konusan = null; if (soz.length) { konusan = soz[0].id; mir = null; } else if (calis && dT > 1.2) { mirT -= dt; if (mirT <= 0) { if (mir) { mir = null; mirT = 0.9; } else { mir = siradaki(); mirT = 1.7 + mir.y.length * 0.03; } } if (mir) konusan = mir.id; } else mir = null;
    ec.offset.y = -Math.floor(t * 5) * 0.0416;
    for (const id in kisiler) { const k = kisiler[id], u = k.u, isde = calis && (dKim === "masa" || dKim === id), ko = id === konusan, f = k.faz, Y = window.YONET ? window.YONET(id, k, t) || {} : null; // YONET: yalnız tanıtım videosu çekilirken
      k.is += ((isde ? 1 : 0) - k.is) * Math.min(1, dt * 4.5); k.konus += ((ko ? 1 : 0) - k.konus) * Math.min(1, dt * 8); if (Y) { k.is = Y.w ?? 0; k.konus = Y.konus ?? 0; } const w = k.is;
      k.nefes.scale.y = 1 + Math.sin(t * 1.4 + f) * 0.0035; k.nefes.rotation.x = 0.015 + w * 0.15 + Math.sin(t * 0.55 + f) * 0.008; k.nefes.rotation.z = Math.sin(t * 0.4 + f) * 0.008; if (Y) { k.nefes.rotation.x += Y.egil ?? 0; k.kaslar.forEach((o, i) => { o.position.y = Y.kas ?? 0; }); } k.nefes.updateWorldMatrix(true, false); k.bas.getWorldPosition(k.basYer);
      const yana = isde && Math.sin(t * 0.8 + f * 5) > 0.94, kom = UZ[(k.no + 1) % UZ.length].id;
      if (Y || ko) hb.copy(GOZ); else if (isde) { if (yana) kisiler[kom].bas.getWorldPosition(hb); else hb.copy(k.isYer); } else if (konusan) kisiler[konusan].bas.getWorldPosition(hb); else if (bitti < 0 && Math.sin(t * 0.23 + f * 3) > 0.93) hb.set(0, YM, 0.9); else hb.copy(kam.position);
      if (Y && Y.bak) hb.copy(Y.bak);
      m4.lookAt(hb, k.basYer, UST); q.setFromRotationMatrix(m4); k.nefes.getWorldQuaternion(pq); q.premultiply(pq.invert()); const ac = q.angleTo(q0), SN = 0.7; if (ac > SN) q.slerp(q0, 1 - SN / ac); q.normalize(); k.bas.quaternion.slerp(q, 1 - Math.exp(-dt * (Y ? 11 : 6)));
      k.kirp -= dt; if (k.kirp < 0) k.kirp = 2 + rnd() * 3; const kp = k.kirp < 0.16 ? Math.sin(k.kirp / 0.16 * Math.PI) : 0, asagi = isde && !ko && !yana ? 0.28 : 0; k.kapaklar.forEach(o => o.rotation.x = o.userData.acik + asagi + (0.78 - o.userData.acik - asagi) * kp); k.bebekler.forEach(o => { o.rotation.x += ((asagi ? 0.3 : 0) - o.rotation.x) * Math.min(1, dt * 8); o.rotation.y = Math.sin(t * 0.7 + f * 2) > 0.8 ? 0.12 : 0; });
      const ac2 = k.konus * (0.35 + 0.65 * Math.abs(Math.sin(t * 9) * Math.sin(t * 5.3 + 1))); k.altD.position.y = -0.011 * ac2; k.icAgiz.scale.y = 0.002 + 0.0085 * ac2; k.icAgiz.position.y = k.icAgiz.userData.y ?? (k.icAgiz.userData.y = k.icAgiz.position.y); k.icAgiz.position.y -= 0.006 * ac2;
      // eller
      k.kollar.forEach((c, i) => { const s = c.s, by = YM + 0.021; let x, y, z, ry, rx = 0.06;
        const bosX = s * (u.kol === "kenet" ? 0.045 : 0.15), bosZ = u.kol === "kenet" ? 0.43 + (s > 0 ? 0.0 : 0.014) : 0.42, bosR = -s * (u.kol === "kenet" ? 0.95 : 0.3);
        if (k.ekran) { const tus = Math.sin(t * 2.3 + f + i * 2) * 0.014; x = s * 0.07 + tus; y = YM + 0.05; z = 0.528 + Math.sin(t * 1.7 + i + f) * 0.008; ry = -s * 0.12; rx = 0.12; }
        else if (i === 0) { const sat = (t * 0.55 + f) % 1, str = (Math.floor(t * 0.55 + f) % 5) * 0.014; x = 0.02 - sat * 0.1 - 0.0; x = -x; x = -(0.0 + 0.0) + (0.05 - sat * 0.11); y = YM + 0.05; z = 0.53 - str * 0.6 + Math.sin(t * 15) * 0.003; ry = 0.35; rx = 0.14; }
        else { x = 0.135; y = YM + 0.042 + 0.0; z = 0.47; ry = -0.25; }
        if (!k.ekran && i === 1) { const c = (t * 0.22 + f) % 1, p = c < 0.3 ? Math.sin(c / 0.3 * Math.PI) : 0; x = 0.15 - p * 0.05; y += p * 0.05; }
        el.set(bosX + (x - bosX) * w, by + (y - by) * w, bosZ + (z - bosZ) * w); const ara = Math.sin(Math.PI * w) * 0.03; el.y += ara; let dn = bosR + (ry - bosR) * w, yt = rx * w; const J = Y && Y.el && Y.el[i]; if (J) { const p = J.p; el.x += (J.x * s - el.x) * p; el.y += (J.y - el.y) * p; el.z += (J.z - el.z) * p; dn += ((J.ry ?? 0) * s - dn) * p; yt += ((J.rx ?? 0) - yt) * p; } c.kur(el, dn, yt, k.nefes.rotation.x);
        c.parmak.forEach((p, n) => { const vur = k.ekran ? Math.max(0, Math.sin(t * (10 + n * 1.3) + n * 2.1 + i * 1.3 + f)) : 0; p.rotation.x = 0.1 + w * (k.ekran ? 0.06 + vur * 0.3 : i === 0 ? 0.55 : 0.1); if (J) { const gos = n === (s > 0 ? 0 : 3); p.rotation.x += ((J.isaret && !gos ? 1.5 : J.isaret ? -0.35 : J.yum ?? 0) - p.rotation.x) * J.p; } });
        if (i === 0 && k.kalem) { k.kalem.visible = true; if (w > 0.4 && !J) { c.el.updateMatrix(); k.kalem.position.set(0.012, -0.046, 0.086).applyMatrix4(c.el.matrix); k.kalem.position.y = Math.max(YM + 0.0215, k.kalem.position.y); k.kalem.rotation.set(-0.55, 0.3, -0.25); } else { k.kalem.position.set(-0.172, YM + 0.0075, 0.6); k.kalem.rotation.set(Math.PI / 2, 0, 0); } } });
      if (k.ekran) k.ekran.material = w > 0.3 ? ekranM : kapali;
      if (k.sayfa) { const c = (t * 0.22 + f) % 1; k.sayfa.rotation.z = w > 0.6 && c > 0.02 && c < 0.3 ? -Math.sin((c - 0.02) / 0.28 * Math.PI) * 1.25 : 0; } }
    let bId = null, bS = "";
    if (calis && dT >= 0 && dT < 1.2) { bId = dKim === "masa" ? "hakem" : dKim; bS = "Aldık, çalışıyoruz."; } else if (konusan) { bId = konusan; bS = soz.length ? soz[0].y : mir.y; } else if (bitti >= 0) { bId = bitKim; bS = bitSoz || "Cevabın Claude sekmesinde. Yanılabiliriz, son karar senin."; } else if (!calis && odakId) { bId = odakId; bS = kisiler[odakId].u.soz; }
    calisYazi.hidden = !(calis && dT > 1.2); ipucu.style.visibility = calis ? "hidden" : "";
    let gor = false; if (bId) { const k = kisiler[bId]; v3.copy(k.basYer); v3.y += 0.25; v3.project(kam); const uzak = Math.abs(v3.x) > 1; if (uzak && Math.abs(v3.x) < 3) bS = k.u.ad + ": " + bS; if (v3.z < 1 && Math.abs(v3.x) < 3) { const yr = Math.min(132, sonW / 2); balon.style.transform = `translate(${clamp((v3.x * 0.5 + 0.5) * sonW, yr, sonW - yr)}px,${Math.max(balon.offsetHeight + 8, (-v3.y * 0.5 + 0.5) * sonH)}px) translate(-50%,-100%)`; if (balon.textContent !== bS) balon.textContent = bS; balon.style.borderColor = k.u.renk2 || k.u.renk; gor = true; } } balon.hidden = !gor;
  };
  let yavas = 0, kareNo = 0, hafif = 0;
  function kare() { const gd = saat.getDelta(); ilerle(Math.min(gd, 0.05)); r.render(sc, kam);
    // zayıf cihaz: önce çözünürlüğü, sonra gölgeyi hafiflet
    if (++kareNo > 20 && gd < 0.5 && hafif < 2) { yavas += gd > 0.04 ? 1 : -0.5; if (yavas < 0) yavas = 0; if (yavas > 40) { yavas = 0; hafif++; if (hafif === 1) { r.setPixelRatio(1); sonW = 0; } else { r.shadowMap.autoUpdate = false; } } }
    if (!window.__dur) requestAnimationFrame(kare); }
  ilerle(0.016); r.render(sc, kam); requestAnimationFrame(kare);
  window.__masa = { THREE, ben, kagit, YM, sc, r, kisiler, kam, GOZ, mirildan, bak: (y, p) => { hYaw = yaw = y; hPit = pit = p; }, dinle, bitir, ilerle, ciz: () => r.render(sc, kam), atla: s => { for (let i = 0; i < s * 30; i++) ilerle(1 / 30); r.render(sc, kam); } };
  return { odak, dinle, kagit, mirildan, soyle, bitir, sus };
}
