// Palamut Hattı — yönetim: zamanlar seslendirmeden (timeline.json, cümle başı/sonu), kamera, balık sürüleri,
// basılı notlar, Tıkla Bakalım katmanı (CTA, beğen, yorum). Bütün sayılar FACTS: ../analiz.md (P1–P5).
import { clamp, lerp, seg, ss, eio, eo, ei, back, monotone, hash } from '/core/lib.js';

const TLJ = await (await fetch('timeline.json')).json();
const SN = {}; for (const s of TLJ.S) SN[s.id] = s;
const T = id => SN[id].s, E = id => SN[id].e;
const DUR = TLJ.END;
const W = v => v * 100;
const RED = '#E3002B', BLUE = '#0094D8', GREEN = '#7CC242', NAVY = '#24346e';

// ------------------------------------------------------------------ büyüme evreleri
const P = (path, a, b, t0, t1, extra = {}) => ({ path, a, b, t0, t1, year: 0, ...extra });
const PHASES = [
  P('S', 'KDZ', 'BOG', 0, 0, { keys: [[.35, 'KDZ'], [2.1, 'RMF'], [3.9, 'BOG']] }),                         // 0 kanca: sonbahar yolu
  P('I', 'EGE', 'KDZ', 0, 0, { keys: [[T('up') + .1, 'EGE'], [T('up') + 1.0, 'CNK'], [T('up') + 1.9, 'MRM'], [T('up') + 2.95, 'BOG'], [T('up') + 3.5, 'RMF'], [E('up') - .05, 'KDZ']] }), // 1
  P('Y', 'KDZ', 'BES', T('grow') + .2, E('grow') - .3),                                                    // 2 yavrular
  P('S', 'BOG', 'MRM', T('peak') + .1, E('peak') - .2),                                                    // 3 yoğun göç
  P('S', 'MRM', 'EGE', T('answer') + 2.6, E('answer') - .2),                                               // 4 kışlama
];

let H = null;
const st = id => { const n = H.SNODE[id]; return [n.cx, n.cy]; };
const PHD = (o, t) => t <= o.t0 ? o.s0 : t >= o.t1 ? o.s1 : lerp(o.s0, o.s1, clamp(o.f(t)));
function tipAt(i, t) { const o = H.PH[i]; return H.pointAt(o.path, PHD(o, t)); }
function smoothTip(i, t, span = .4) { let x = 0, y = 0; for (let k = -4; k <= 4; k++) { const q = tipAt(i, t + k * span / 4); x += q[0]; y += q[1]; } return [x / 9, y / 9]; }

// ------------------------------------------------------------------ kamera
const lz = (a, b, u) => Math.exp(lerp(Math.log(a), Math.log(b), u));
const mix = (a, b, u) => ({ x: lerp(a.x, b.x, u), y: lerp(a.y, b.y, u), z: lz(a.z, b.z, u), tilt: lerp(a.tilt, b.tilt, u), head: lerp(a.head || 0, b.head || 0, u), ap: lerp(a.ap || 0, b.ap || 0, u), far: Math.max(a.far || 5, b.far || 5) });
const PANEL = { x: 1050, y: -250 };
const WIDE = { x: 60, y: -120, z: .52, tilt: 0, head: 0, ap: 0 };
function shot(t) {
  if (t < T('names') - .2) { const tp = smoothTip(0, Math.max(t, .4), .5); return { x: 215, y: tp[1] + 170, z: 1.25, tilt: 36, head: -6, ap: 14 }; }
  if (t < T('whyq')) return { x: 205, y: -250 - 60 * seg(t, T('names'), T('whyq')), z: 1.35, tilt: 44, head: lerp(-6, 8, seg(t, T('names'), T('whyq'))), ap: 18 };
  if (t < T('this')) return { ...WIDE, y: WIDE.y - 40 * seg(t, T('whyq'), T('this')) };
  if (t < T('spring')) return { x: PANEL.x, y: PANEL.y, z: .74, tilt: 0, head: 0, ap: 0 };
  if (t < T('up')) return { x: -330, y: 720, z: 1.05, tilt: 26, head: 0, ap: 10 };
  if (t < T('spawn')) { const tp = smoothTip(1, t, .5); return { x: tp[0] + 30, y: tp[1] - 170, z: 1.05, tilt: 30, head: 0, ap: 14 }; }
  if (t < T('grow')) return { x: 260, y: -880, z: 1.0, tilt: 20, head: 0, ap: 8 };
  if (t < T('like')) return { x: 380, y: -960, z: .85, tilt: 22, head: 0, ap: 8 };
  if (t < T('autumn')) { const u = seg(t, T('like'), T('autumn')); return { x: 330, y: -820, z: .95, tilt: 44, head: lerp(22, -12, ss(u)), ap: 20, far: 6 }; }
  if (t < T('gather')) return { x: 230, y: -720, z: .72, tilt: 8, head: 0, ap: 2 };
  if (t < T('rumeli')) return { x: 210, y: -840, z: 1.35, tilt: 30, head: 0, ap: 12 };
  if (t < T('peak')) return { x: 205, y: -520, z: 1.55, tilt: 60, head: 0, ap: 24, far: 8 };
  if (t < T('istanbul')) { const tp = smoothTip(3, t, .5); return { x: tp[0] + 40, y: tp[1] + 120, z: 1.05, tilt: 30, head: 0, ap: 14 }; }
  if (t < T('whyq2')) { const u = seg(t, T('istanbul'), T('whyq2')); return { x: 200, y: lerp(-420, -120, u), z: 1.0, tilt: 58, head: lerp(16, -16, ss(u)), ap: 24, far: 8 }; }
  if (t < T('answer')) return { ...WIDE };
  if (t < T('comment')) return { ...WIDE, y: WIDE.y + 60 * seg(t, T('answer'), T('comment')) };
  if (t < T('loop')) return { ...WIDE, y: -60 };
  return { x: 205, y: -470 + 120 * seg(t, T('loop'), DUR), z: 1.25, tilt: 36, head: -6, ap: 14 };
}
// kesmeler arası yumuşak geçiş (0.55 sn), kanca→isim ve döngü sert değil
const CUTS = ['names', 'whyq', 'this', 'spring', 'up', 'spawn', 'grow', 'like', 'autumn', 'gather', 'rumeli', 'peak', 'istanbul', 'whyq2', 'answer', 'comment', 'loop'];
function camera(t) {
  const c = shot(t);
  for (const id of CUTS) { const k = T(id) - (id === 'this' || id === 'spring' ? .1 : 0); if (t >= k && t < k + .6) { const a = shot(k - .001); const u = eio(seg(t, k, k + .6)); const m = mix(a, c, u);
      if (id === 'this' || id === 'spring' || id === 'whyq2') { m.tilt += 24 * Math.sin(Math.PI * u); m.ap += 8 * Math.sin(Math.PI * u); } return m; } }
  return c;
}

// ------------------------------------------------------------------ basılı kâğıt: karto, kara adları, lejant paneli, su tonları
const SHEET = [-1100, -1700, 1550, 1850];
function poly(c, pts) { c.beginPath(); pts.forEach((q, i) => c[i ? 'lineTo' : 'moveTo'](W(q[0]), W(q[1]))); c.closePath(); }
const KARADENIZ = [[-9, -17], [12, -17], [12, -7.4], [3, -7.4], [2.4, -6.8], [1.6, -6.8], [1, -7.4], [-9, -7.4]];
const MARMARA = [[-3.2, -.2], [1.4, -.2], [1.6, -.4], [2.4, -.4], [2.4, 2.2], [1.6, 3.0], [-2.2, 3.0], [-3.2, 2.0]];
const EGE = [[-11, 6], [-1.6, 6], [-.6, 7], [-.6, 18], [-11, 18]];
function fish(c, x, y, ang, len, a = 1, col = '#c9d3dc') {
  c.save(); c.globalAlpha *= a; c.translate(x, y); c.rotate(ang); const L = len, h = L * .26;
  c.beginPath(); c.moveTo(-L * .5, 0); c.lineTo(-L * .72, -h * .9); c.lineTo(-L * .64, 0); c.lineTo(-L * .72, h * .9); c.closePath(); c.fillStyle = '#5d6f80'; c.fill();
  const g = c.createLinearGradient(0, -h, 0, h); g.addColorStop(0, '#2c4a66'); g.addColorStop(.45, col); g.addColorStop(1, '#f4f6f8');
  c.beginPath(); c.ellipse(0, 0, L * .52, h, 0, 0, 7); c.fillStyle = g; c.fill();
  c.strokeStyle = 'rgba(30,50,70,.55)'; c.lineWidth = L * .025; for (let k = 0; k < 4; k++) { c.beginPath(); c.moveTo(-L * .25 + k * L * .13, -h * .9); c.lineTo(-L * .1 + k * L * .13, -h * .2); c.stroke(); }
  c.beginPath(); c.arc(L * .33, -h * .15, L * .045, 0, 7); c.fillStyle = '#111'; c.fill();
  c.restore();
}
function furniture(c, t, view, K) { const { F, INK, MUTED } = K;
  // mevsim tonu: soğuk Karadeniz, ılık Marmara ve Ege (cevap bölümü)
  const cold = ss(seg(t, T('cold') - .2, T('cold') + .6)) * (1 - ss(seg(t, T('comment') + .5, T('comment') + 1.2)));
  if (cold > 0) { c.save(); c.globalAlpha = cold; poly(c, KARADENIZ); c.fillStyle = 'rgba(236,246,255,.75)'; c.fill(); poly(c, MARMARA); c.fillStyle = 'rgba(92,200,190,.55)'; c.fill(); poly(c, EGE); c.fillStyle = 'rgba(92,200,190,.55)'; c.fill(); c.restore(); }
  // deniz adları
  c.save(); c.fillStyle = '#5f88ad'; c.textAlign = 'center'; c.textBaseline = 'middle';
  c.font = F(800, 58); c.fillText('KARADENİZ', W(0), W(-12.6)); c.font = F(800, 40); c.fillText('MARMARA', W(-.6), W(.6)); c.font = F(800, 58); c.fillText('EGE', W(-6.4), W(9.6));
  c.save(); c.translate(W(2.42), W(-4.2)); c.rotate(-Math.PI / 2); c.font = F(700, 20); c.fillText('İSTANBUL BOĞAZI', 0, 0); c.restore();
  c.save(); c.translate(W(-3.82), W(5.4)); c.rotate(-Math.PI / 2); c.font = F(700, 18); c.fillText('ÇANAKKALE BOĞAZI', 0, 0); c.restore();
  c.restore();
  // kara adları
  c.save(); c.fillStyle = 'rgba(74,71,64,.55)'; c.textAlign = 'center'; c.font = F(700, 34); c.fillText('T R A K Y A', W(-4.2), W(-3.6)); c.fillText('A N A D O L U', W(6.4), W(3.2)); c.restore();
  // karto: haritanın adı = filmin adı
  c.save(); c.textAlign = 'left'; c.textBaseline = 'alphabetic'; c.fillStyle = INK; const kx = W(.3), ky = W(6.3);
  c.fillRect(kx, ky - 70, 90, 10); c.font = F(900, 70); c.fillText('PALAMUT HATTI', kx, ky + 10);
  c.font = F(600, 30); c.fillStyle = MUTED; c.fillText('Karadeniz – Ege göç yolu · şematik', kx, ky + 54);
  c.font = F(600, 24); c.fillText('Kaynak: FAO; TRJFAS; Hürriyet', kx, ky + 92);
  // hat lejantı
  [['I', BLUE, '↑ İlkbahar: Karadeniz yönü'], ['S', RED, '↓ Sonbahar: Ege yönü'], ['Y', GREEN, 'Yavrular']].forEach(([id, col, s], i) => { const y = ky + 150 + i * 56;
    c.strokeStyle = col; c.lineWidth = 15; c.lineCap = 'round'; c.beginPath(); c.moveTo(kx + 6, y); c.lineTo(kx + 86, y); c.stroke(); c.fillStyle = INK; c.font = F(700, 30); c.fillText(s, kx + 112, y + 11); });
  c.restore();
  // isim paneli (doğuda, karada): aynı balık, üç ad
  panel(c, t, K);
}
function panel(c, t, K) { const { F, INK, MUTED } = K;
  const x0 = W(6.8), y0 = W(-6.4), w = W(7.4), h = W(7.6);
  c.save(); c.strokeStyle = 'rgba(27,28,30,.55)'; c.lineWidth = 3; c.strokeRect(x0, y0, w, h);
  c.fillStyle = INK; c.fillRect(x0 + 40, y0 + 50, 90, 10); c.textAlign = 'left'; c.textBaseline = 'alphabetic';
  c.font = F(900, 58); c.fillText('BOYUNA GÖRE ADI', x0 + 40, y0 + 130);
  c.font = F(600, 28); c.fillStyle = MUTED; c.fillText('Hepsi aynı tür: Sarda sarda', x0 + 40, y0 + 172);
  const rows = [['Çingene palamudu', 150, T('sizes') + .2], ['Palamut', 230, T('sizes') + 1.6], ['Torik', 320, T('sizes') + 3.2]];
  rows.forEach(([nm, L, t0], i) => { const a = clamp(seg(t, t0, t0 + .35)) || (t > E('byz') ? 1 : 0); const y = y0 + 300 + i * 160; const sc = back(seg(t, t0, t0 + .45), 2.2);
    c.save(); c.globalAlpha = Math.max(a, t > T('spring') ? 1 : 0); if (c.globalAlpha > 0) { fish(c, x0 + 60 + L * .6 * Math.max(sc, t > T('spring') ? 1 : 0), y, 0, L * Math.max(.001, t > T('spring') ? 1 : sc));
      c.fillStyle = INK; c.font = F(800, 44); c.fillText(nm, x0 + 60 + L * 1.25 + 20, y + 15); } c.restore(); });
  // aynı balık: köşeli parantez + mühür
  const sa = seg(t, T('same') + .1, T('same') + .5); if (sa > 0) { c.save(); c.globalAlpha = Math.min(1, sa * 1.6); c.strokeStyle = RED; c.lineWidth = 8;
    const bx = x0 + w - 70; c.beginPath(); c.moveTo(bx - 20, y0 + 240); c.lineTo(bx, y0 + 240); c.lineTo(bx, y0 + 660); c.lineTo(bx - 20, y0 + 660); c.stroke();
    c.fillStyle = RED; c.font = F(900, 46); c.textAlign = 'right'; c.fillText('= AYNI BALIK', bx - 30, y0 + 730); c.restore(); }
  // Bizans: palamydes → palamut
  const ba = seg(t, T('byz') + .2, T('byz') + .7); if (ba > 0) { c.save(); c.globalAlpha = ba; const by = y0 + 800; c.fillStyle = RED; c.fillRect(x0 + 40, by - 50, 10, 110);
    c.fillStyle = INK; c.font = F(900, 52); c.textAlign = 'left'; c.fillText('palamydes → palamut', x0 + 70, by); c.font = F(600, 28); c.fillStyle = MUTED; c.fillText('Bizans dönemi adı (söylenir)', x0 + 70, by + 44); c.restore(); }
  c.restore();
}

// ------------------------------------------------------------------ notlar (kâğıda basılı, hattın üstünde)
function callout(c, t, K, t0, t1, x, y, big, small, col = RED) { const { F, INK, MUTED } = K;
  const a = seg(t, t0, t0 + .45) * (1 - seg(t, t1 - .3, t1)); if (a <= 0) return;
  c.save(); c.globalAlpha = Math.min(1, a * 1.4); c.font = F(900, 64); const w = Math.max(c.measureText(big).width, small ? (c.font = F(600, 32), c.measureText(small).width) : 0) + 70;
  c.beginPath(); c.rect(x - 20, y - 110, (w + 40) * eo(clamp(a * 1.2)), 220); c.clip();
  c.fillStyle = 'rgba(244,240,231,.96)'; c.shadowColor = 'rgba(0,0,0,.16)'; c.shadowBlur = 16; c.shadowOffsetY = 5; c.beginPath(); c.roundRect(x - 10, y - 78, w, small ? 150 : 104, 10); c.fill(); c.shadowColor = 'transparent';
  c.fillStyle = col; c.fillRect(x + 6, y - 58, 10, small ? 112 : 66);
  c.fillStyle = INK; c.textAlign = 'left'; c.textBaseline = 'alphabetic'; c.font = F(900, 64); c.fillText(big, x + 34, y + 4);
  if (small) { c.font = F(600, 32); c.fillStyle = '#3d3a34'; c.fillText(small, x + 34, y + 50); }
  c.restore();
}
function annotations(c, t, view, K) {
  callout(c, t, K, T('spring'), T('up') + .6, W(-5.6), W(7.0), 'İLKBAHAR', 'Karadeniz yönüne', BLUE);
  callout(c, t, K, T('spawn') + .1, T('grow'), W(-.6), W(-9.6), 'MAYIS–TEMMUZ', 'Karadeniz\'de yumurtlama', BLUE);
  callout(c, t, K, T('grow') + .6, T('like'), W(2.6), W(-12.6), 'BOL YEM', 'yavrular hızla büyür', GREEN);
  callout(c, t, K, T('autumn'), T('gather'), W(-1.8), W(-11.0), 'SONBAHAR', 'geri dönüş başlıyor');
  callout(c, t, K, T('gather') + .4, T('rumeli'), W(-.4), W(-10.2), 'EYLÜL SONU', 'sürüler toplanıyor');
  callout(c, t, K, T('peak') + .1, T('istanbul'), W(-2.4), W(-2.0), 'KASIM–ARALIK', 'göçün en yoğun zamanı');
  callout(c, t, K, T('answer') + .2, T('cold'), W(-5.0), W(-9.4), '↑ YUMURTLAMA', 've beslenme: Karadeniz', BLUE);
  callout(c, t, K, T('answer') + 2.4, T('cold'), W(-5.1), W(7.4), '↓ KIŞLAMA', 'Marmara ve Ege', RED);
  const ca = seg(t, T('cold'), T('cold') + .5) * (1 - seg(t, T('comment') + .5, T('comment') + 1)); if (ca > 0) { const { F } = K; c.save(); c.globalAlpha = ca; c.textAlign = 'center';
    c.font = F(900, 120); c.fillStyle = '#4a86c0'; c.fillText('SOĞUK', W(-1.2), W(-9.0)); c.fillStyle = '#1f8f86'; c.fillText('ILIK', W(-3.0), W(7.6)); c.restore(); }
}

// ------------------------------------------------------------------ balık sürüleri (trenlerin yerine)
function headS(PH, phaseHead, key, t) { let hi = -1; for (const o of PH) { if (o.path.key !== key || t <= o.t0) continue; hi = Math.max(hi, phaseHead(o, t)); } return hi; }
function stream(c, t, path, head, n, v, seed, a, len = 30, from = 0) {
  if (head <= from + 10 || a <= 0) return; const Lp = head - from;
  for (let i = 0; i < n; i++) { const r = hash(seed + i * 7.3), r2 = hash(seed + i * 3.1), r3 = hash(seed + i * 1.7);
    const s = from + ((r * Lp + v * t * (.85 + .3 * r2)) % Lp); const q = H.pointAt(path, s), q2 = H.pointAt(path, Math.min(path.total, s + 4));
    const ang = Math.atan2(q2[1] - q[1], q2[0] - q[0]), off = (r3 - .5) * 34 + Math.sin(t * 3 + i) * 3;
    const fade = clamp((head - s) / 40) * clamp((s - from) / 30);
    fish(c, q[0] - Math.sin(ang) * off, q[1] + Math.cos(ang) * off, ang + Math.sin(t * 9 + i) * .08, len * (.85 + .3 * r2), a * fade); }
}
function trains(c, t, { PATHS, PH, phaseHead }) {
  const pS = PATHS['S'], pI = PATHS['I'], pY = PATHS['Y'];
  // sonbahar sürüsü: kanca, toplanma sonrası, yoğun göç, döngü
  const sA = (1 - seg(t, T('whyq2') + 1.2, T('whyq2') + 1.8)) * (t < T('spring') ? 1 : seg(t, T('rumeli'), T('rumeli') + .5)) + (t >= T('loop') ? seg(t, T('loop'), T('loop') + .4) : 0) + (t >= T('answer') && t < T('loop') ? .8 * seg(t, T('answer') + 2.6, T('answer') + 3.2) : 0);
  const hS = headS(PH, phaseHead, 'S', t); if (hS > 0) stream(c, t, pS, hS, t > T('peak') ? 70 : 34, 95, 11, clamp(sA), t > T('istanbul') && t < T('whyq2') ? 34 : 30);
  // ilkbahar sürüsü (Ege → Karadeniz)
  const iA = seg(t, T('up'), T('up') + .3) * (1 - seg(t, T('like'), T('like') + .6)); const hI = headS(PH, phaseHead, 'I', t); if (hI > 0 && iA > 0) stream(c, t, pI, hI, 46, 110, 29, iA);
  // yavrular
  const yA = seg(t, T('grow'), T('grow') + .3) * (1 - seg(t, T('autumn'), T('autumn') + .5)); const hY = headS(PH, phaseHead, 'Y', t); if (hY > 0 && yA > 0) stream(c, t, pY, hY, 40, 60, 51, yA, 14 + 12 * seg(t, T('grow'), T('like')));
  // yumurtalar: Karadeniz'de parlayan noktalar
  const eA = seg(t, T('spawn') + .3, T('spawn') + 1) * (1 - seg(t, T('like'), T('like') + .5)); if (eA > 0) { const [x, y] = [W(3.4), W(-10.2)]; c.save();
    for (let i = 0; i < 160; i++) { const r = hash(i * 1.3), r2 = hash(i * 2.9), k = seg(t, T('spawn') + .3 + r * 1.6, T('spawn') + .6 + r * 1.6); if (k <= 0) continue;
      const px = x + (r - .5) * W(4.6), py = y + (r2 - .5) * W(2.4) + Math.sin(t * 2 + i) * 4; c.globalAlpha = eA * k; c.fillStyle = 'rgba(255,190,80,.35)'; c.beginPath(); c.arc(px, py, 11, 0, 7); c.fill(); c.fillStyle = '#ffb347'; c.beginPath(); c.arc(px, py, 5, 0, 7); c.fill(); }
    c.restore(); }
  // toplanma: KDZ etrafında dönen sürü
  const gA = seg(t, T('gather'), T('gather') + .5) * (1 - seg(t, T('peak'), T('peak') + .4)); if (gA > 0) { const [cx, cy] = st('KDZ');
    for (let i = 0; i < 70; i++) { const r = hash(i * 4.1), r2 = hash(i * 5.7), R = 60 + r * 150, an = r2 * 6.283 + t * (1.1 - R / 400); const ga = gA * clamp(seg(t, T('gather') + r * 2, T('gather') + r * 2 + .4));
      fish(c, cx + Math.cos(an) * R, cy - 80 + Math.sin(an) * R * .7, an + Math.PI / 2, 28, ga); } }
}

// ------------------------------------------------------------------ Tıkla Bakalım katmanı (ekran uzayı: 1080 birim yüksek, x 960 merkezli)
let logo = null; { const im = new Image(); im.src = 'logo.jpg'; im.onload = () => { logo = im; }; }
function chip(c, t, t0, t1, icon, text, F) { const a = seg(t, t0, t0 + .3) * (1 - seg(t, t1 - .3, t1)); if (a <= 0) return;
  c.save(); c.globalAlpha = a; c.font = F(600, 24); const w = c.measureText(text).width + 104, x = 960 - w / 2, y = 610 + (1 - eo(a)) * 20;
  c.shadowColor = 'rgba(0,0,0,.3)'; c.shadowBlur = 14; c.fillStyle = '#fff'; c.beginPath(); c.roundRect(x, y, w, 56, 28); c.fill(); c.shadowColor = 'transparent';
  c.fillStyle = RED; c.beginPath(); c.roundRect(x + 12, y + 10, 56, 36, 18); c.fill(); c.fillStyle = '#fff'; c.font = F(700, 22); c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText(icon, x + 40, y + 29);
  c.fillStyle = '#111'; c.textAlign = 'left'; c.font = F(600, 24); c.fillText(text, x + 80, y + 30); c.restore(); }
function cta(c, t, F) { const t0 = T('cta') + .05, d = Math.min(3.4, E('cta') - T('cta')); const k = t - t0; if (k < 0 || k > d) return;
  const a = seg(k, 0, .25) * (1 - seg(k, d - .25, d)); const x = 960 - 290, y = 790 + (1 - eo(seg(k, 0, .35))) * 30, w = 580, h = 150;
  c.save(); c.globalAlpha = a; c.shadowColor = 'rgba(0,0,0,.35)'; c.shadowBlur = 20; c.fillStyle = '#fff'; c.beginPath(); c.roundRect(x, y, w, h, 22); c.fill(); c.shadowColor = 'transparent';
  if (logo) { c.save(); c.beginPath(); c.arc(x + 62, y + 52, 38, 0, 7); c.clip(); c.drawImage(logo, x + 24, y + 14, 76, 76); c.restore(); }
  c.fillStyle = '#111'; c.textAlign = 'left'; c.textBaseline = 'alphabetic'; c.font = F(800, 32); c.fillText('Tıkla Bakalım', x + 116, y + 50); c.font = F(500, 18); c.fillStyle = '#666'; c.fillText('Merak edilen her şey, basitçe', x + 116, y + 76);
  const sub = k > 1.9, sh = k > 2.7;
  c.fillStyle = sub ? '#e8e8e8' : RED; c.beginPath(); c.roundRect(x + 24, y + 98, 250, 40, 20); c.fill(); c.fillStyle = sub ? '#111' : '#fff'; c.font = F(700, 20); c.textAlign = 'center'; c.fillText(sub ? '✓ Abone olundu' : 'Abone ol', x + 149, y + 125);
  c.fillStyle = sh ? RED : '#111'; c.beginPath(); c.roundRect(x + 290, y + 98, 200, 40, 20); c.fill(); c.fillStyle = '#fff'; c.fillText('↗ Paylaş', x + 390, y + 125);
  // imleç: aboneye, sonra paylaşa tıklar
  const P0 = [1240, 1000], P1 = [x + 149, y + 118], P2 = [x + 390, y + 118];
  const u1 = eio(seg(k, .3, 1.6)), u2 = eio(seg(k, 2.1, 2.6)); const cx = lerp(lerp(P0[0], P1[0], u1), P2[0], u2), cy = lerp(lerp(P0[1], P1[1], u1), P2[1], u2);
  for (const ct of [1.8, 2.65]) { const e = k - ct; if (e > 0 && e < .45) { c.globalAlpha = a * (1 - e / .45); c.strokeStyle = '#fff'; c.lineWidth = 3; c.beginPath(); c.arc(ct < 2 ? P1[0] : P2[0], P1[1], 14 + e * 70, 0, 7); c.stroke(); } }
  c.globalAlpha = a; c.save(); c.translate(cx, cy); c.beginPath(); c.moveTo(0, 0); c.lineTo(0, 34); c.lineTo(9, 26); c.lineTo(15, 38); c.lineTo(21, 35); c.lineTo(15, 23); c.lineTo(27, 23); c.closePath(); c.fillStyle = '#fff'; c.fill(); c.lineWidth = 2.5; c.strokeStyle = '#111'; c.stroke(); c.restore();
  c.restore(); }
function overlay(c, t, O) { const { F } = O;
  cta(c, t, F);
  chip(c, t, T('like') + .05, E('like') + .5, '❤', 'İşine yaradıysa beğen', F);
  chip(c, t, T('comment') + .05, E('comment2') + .6, '💬', 'Izgara mı, buğulama mı?', F);
}

export const DATA = {
  DUR, SHEET, PHASES, camera, furniture, annotations, overlay, trains,
  riverLabels: () => {}, roundelAlpha: () => 0, noRoundel: ['I', 'S', 'Y'],
  drops: { KDZ: true },
  labelOnly: t => t < T('this') ? ['KDZ', 'RMF', 'BOG'] : null,
  LABEL_PREF: { KDZ: 'w', RMF: 'w', BOG: 'w', MRM: 's', CNK: 'w', EGE: 'w', YUM: 'n', BES: 'e' },
  cues: [],
  init(h) { H = h; for (const p of Object.values(h.PATHS)) { p.minor = []; p.minorT = []; } },
};
