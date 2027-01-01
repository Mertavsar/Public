// Modellenmiş karakter: yüz tek parça yontulur, saç ve sakal yüzün üstünden çıkar, ceket dokuyla boyanır, kollar dirsekten bükülür.
import * as THREE from "three";
const V = (x, y, z) => new THREE.Vector3(x, y, z), G = (d, s) => Math.exp(-(d * d) / (2 * s * s));
const yum = (a, b, x) => { const t = Math.min(1, Math.max(0, (x - a) / (b - a))); return t * t * (3 - 2 * t); };
const std = (c, o = {}) => new THREE.MeshStandardMaterial({ color: c, roughness: 0.7, ...o });

// birim küredeki yönden yüz yüzeyine
function yuz(d, u, o = V()) {
  const { x, y, z } = d, on = Math.max(0, z), ax = Math.abs(x);
  let w = 0.124 * u.en, h = 0.166, dp = 0.142;
  const cene = yum(0.05, -0.95, y); w *= 1 - cene * (0.34 - 0.16 * u.cene); dp *= 1 - cene * 0.12;
  if (y > 0.35) w *= 1 + 0.03 * yum(0.35, 0.8, y);
  let px = x * w, py = y * h, pz = z * dp;
  pz -= on * on * 0.012 * G(y - 0.1, 0.5);                                             // yüz önü düzleşir
  pz -= on * 0.017 * G(ax - 0.37, 0.15) * G(y - 0.1, 0.11);                             // göz çukuru
  pz += on * 0.007 * G(ax - 0.34, 0.22) * G(y - 0.32, 0.08);                            // kaş kemeri
  pz += on * 0.009 * G(ax - 0.5, 0.17) * G(y + 0.2, 0.15); px += Math.sign(x) * 0.005 * G(ax - 0.62, 0.2) * G(y + 0.15, 0.2); // elmacık
  const b = yum(0.2, -0.2, y) * G(x, 0.085 + 0.03 * yum(0, -0.25, y)) * yum(-0.33, -0.24, y); pz += on * (0.012 + 0.023 * b * u.burun) * G(x, 0.1) * yum(0.3, 0.05, y) * yum(-0.34, -0.25, y);
  pz += on * 0.007 * G(ax - 0.13, 0.05) * G(y + 0.24, 0.05);                            // burun kanadı
  pz += on * 0.007 * G(x, 0.26) * G(y + 0.48, 0.13);                                    // ağız çevresi
  pz += on * (0.012 + 0.008 * u.cene) * G(x, 0.24) * G(y + 0.84, 0.15);                 // çene ucu
  return o.set(px, py, pz);
}
function kabuk(u, ek, na = 96, nb = 72) {
  const g = new THREE.SphereGeometry(1, na, nb), p = g.attributes.position, d = V(), o = V();
  for (let i = 0; i < p.count; i++) { d.fromBufferAttribute(p, i).normalize(); yuz(d, u, o); if (ek) { const k = ek(d); o.addScaledVector(d, k); } p.setXYZ(i, o.x, o.y, o.z); }
  g.computeVertexNormals(); // dikişi kapat
  const n = g.attributes.normal; for (let j = 0; j <= nb; j++) { const a = j * (na + 1), b = a + na, x = n.getX(a) + n.getX(b), y = n.getY(a) + n.getY(b), z = n.getZ(a) + n.getZ(b), l = Math.hypot(x, y, z) || 1; n.setXYZ(a, x / l, y / l, z / l); n.setXYZ(b, x / l, y / l, z / l); }
  return g;
}
const yon = (x, y) => V(x, y, Math.sqrt(Math.max(0, 1 - x * x - y * y)));
function cizgi(u, pts, r, kalk, mat, uc = 0.35) { // yüz üstünde incelen şerit
  const c = new THREE.CatmullRomCurve3(pts.map(([x, y]) => { const d = yon(x, y); return yuz(d, u).addScaledVector(d, kalk); })), n = 24, g = new THREE.TubeGeometry(c, n, 1, 10, false), p = g.attributes.position, m = V();
  for (let i = 0; i <= n; i++) { c.getPointAt(i / n, m); const k = r * (uc + (1 - uc) * Math.sin(Math.PI * (0.12 + 0.76 * i / n))); for (let j = 0; j <= 10; j++) { const q = i * 11 + j; p.setXYZ(q, m.x + (p.getX(q) - m.x) * k, m.y + (p.getY(q) - m.y) * k, m.z + (p.getZ(q) - m.z) * k); } }
  g.computeVertexNormals(); return new THREE.Mesh(g, mat);
}

function ceketDoku(u) {
  const c = document.createElement("canvas"); c.width = c.height = 1024; const x = c.getContext("2d"), k = new THREE.Color(u.renk), ton = f => "#" + k.clone().multiplyScalar(f).getHexString();
  x.fillStyle = ton(1); x.fillRect(0, 0, 1024, 1024);
  for (let i = 0; i < 1024; i += 4) { x.fillStyle = i % 8 ? "rgba(255,255,255,.035)" : "rgba(0,0,0,.05)"; x.fillRect(0, i, 1024, 2); x.fillRect(i, 0, 2, 1024); }
  const M = 512, poli = (f, p) => { x.fillStyle = f; x.beginPath(); p.forEach(([a, b], i) => i ? x.lineTo(a, b) : x.moveTo(a, b)); x.closePath(); x.fill(); };
  if (u.ust === "takim" || u.ust === "blazer") {
    const dip = 660;
    poli(u.gomlek, [[M - 92, 0], [M + 92, 0], [M, dip]]);
    if (u.ust === "takim") { poli(u.kravat, [[M - 18, 150], [M + 18, 150], [M + 30, 470], [M, 540], [M - 30, 470]]); poli(u.kravat, [[M - 26, 92], [M + 26, 92], [M + 15, 156], [M - 15, 156]]); x.strokeStyle = "rgba(255,255,255,.22)"; x.lineWidth = 5; for (let i = 0; i < 7; i++) { x.beginPath(); x.moveTo(M - 24, 210 + i * 42); x.lineTo(M + 24, 190 + i * 42); x.stroke(); } }
    [-1, 1].forEach(s => { x.shadowColor = "rgba(0,0,0,.55)"; x.shadowBlur = 22; poli(ton(1.22), [[M + s * 84, 0], [M + s * 176, 60], [M + s * 186, 250], [M + s * 132, 262], [M + s * 150, 312], [M, dip + 12]]); x.shadowBlur = 0; x.strokeStyle = ton(0.6); x.lineWidth = 3; x.beginPath(); x.moveTo(M + s * 186, 250); x.lineTo(M + s * 132, 262); x.lineTo(M + s * 150, 312); x.lineTo(M, dip + 12); x.stroke(); });
    x.strokeStyle = ton(0.5); x.lineWidth = 4; x.beginPath(); x.moveTo(M, dip); x.lineTo(M + 6, 1024); x.stroke(); x.fillStyle = ton(0.35); [720, 850].forEach(y => { x.beginPath(); x.arc(M - 16, y, 11, 0, 7); x.fill(); });
    poli("#ffffff", [[M + 196, 300], [M + 252, 292], [M + 240, 268], [M + 222, 284], [M + 208, 262]]); x.fillStyle = ton(0.6); x.fillRect(M + 190, 300, 70, 5);
  } else if (u.ust === "yelek") {
    x.fillStyle = u.gomlek; x.fillRect(0, 0, 1024, 1024); poli(ton(1), [[M - 250, 0], [M - 80, 0], [M, 420], [M + 80, 0], [M + 250, 0], [M + 300, 400], [M + 330, 1024], [M - 330, 1024], [M - 300, 400]]);
    for (let i = 0; i < 300; i++) { x.strokeStyle = "rgba(0,0,0,.09)"; x.beginPath(); x.moveTo(M - 320 + i * 8, 60); x.lineTo(M - 320 + i * 8, 1024); x.stroke(); if (i > 78) break; }
    x.strokeStyle = ton(0.6); x.lineWidth = 12; x.beginPath(); x.moveTo(M - 80, 0); x.lineTo(M, 420); x.lineTo(M + 80, 0); x.stroke(); x.fillStyle = "#c9ccd6"; [70, 170, 270].forEach(y => { x.beginPath(); x.arc(M, y, 7, 0, 7); x.fill(); });
  } else { // kazak
    for (let i = 0; i < 1024; i += 14) { x.fillStyle = "rgba(0,0,0,.08)"; x.fillRect(i, 0, 5, 1024); }
    x.fillStyle = ton(0.72); x.fillRect(0, 0, 1024, 46);
  }
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t;
}
function govdeGeo() { // halkalar: y, yarı en, yarı derinlik, z
  const H = [[0.5, 0.17, 0.125, 0], [0.62, 0.172, 0.13, 0], [0.76, 0.175, 0.128, 0.004], [0.9, 0.198, 0.136, 0.008], [1.02, 0.218, 0.138, 0.006], [1.1, 0.222, 0.126, 0], [1.155, 0.2, 0.108, -0.006], [1.19, 0.15, 0.09, -0.008], [1.215, 0.098, 0.076, -0.006], [1.235, 0.07, 0.066, -0.002]];
  const e = new THREE.CatmullRomCurve3(H.map(h => V(h[1], h[0], h[2]))), ez = new THREE.CatmullRomCurve3(H.map(h => V(h[3], h[0], 0))), R = 44, S = 64, p = [], uv = [], ix = [];
  for (let j = 0; j <= R; j++) { const q = e.getPoint(j / R), zz = ez.getPoint(j / R).x; for (let i = 0; i <= S; i++) { const a = i / S * Math.PI * 2 - Math.PI, s = Math.sin(a), c = Math.cos(a), us = 0.84; p.push(Math.sign(s) * Math.pow(Math.abs(s), us) * q.x, q.y, Math.sign(c) * Math.pow(Math.abs(c), us) * q.z + zz); uv.push(i / S, (q.y - 0.5) / 0.735); } }
  for (let j = 0; j < R; j++) for (let i = 0; i < S; i++) { const a = j * (S + 1) + i, b = a + S + 1; ix.push(a, a + 1, b, b, a + 1, b + 1); }
  const g = new THREE.BufferGeometry(); g.setAttribute("position", new THREE.Float32BufferAttribute(p, 3)); g.setAttribute("uv", new THREE.Float32BufferAttribute(uv, 2)); g.setIndex(ix); g.computeVertexNormals(); return g;
}
let GOV = null;

export function kisiYap(u) {
  const g = new THREE.Group(), ekle = (geo, m, x = 0, y = 0, z = 0, p = g) => { const o = new THREE.Mesh(geo, m); o.position.set(x, y, z); p.add(o); return o; };
  const ten = new THREE.MeshPhysicalMaterial({ color: u.ten, roughness: 0.52, sheen: 0.5, sheenColor: new THREE.Color("#ff9a7a"), sheenRoughness: 0.5 }), sacM = std(u.sacRenk, { roughness: 0.55 }), kumas = std(u.renk, { roughness: 0.88 }), gomlek = std(u.gomlek || "#f4f5fa", { roughness: 0.8 }), dudak = std(new THREE.Color(u.ten).lerp(new THREE.Color(u.kadin ? "#b3283f" : "#a2453c"), u.kadin ? 0.8 : 0.62), { roughness: 0.4 });
  const nefes = new THREE.Group(); nefes.position.y = 0.5; g.add(nefes); const ic = new THREE.Group(); ic.position.y = -0.5; nefes.add(ic);
  GOV = GOV || govdeGeo(); ekle(GOV, new THREE.MeshStandardMaterial({ map: ceketDoku(u), roughness: 0.85 }), 0, 0, 0, ic);
  ekle(new THREE.CylinderGeometry(0.05, 0.06, 0.15, 24), ten, 0, 1.275, 0.002, ic);
  if (u.ust !== "kazak") { const y = ekle(new THREE.CylinderGeometry(0.063, 0.074, 0.045, 32, 1, true, 0.42, Math.PI * 2 - 0.84), std(u.gomlek, { side: THREE.DoubleSide, roughness: 0.8 }), 0, 1.25, 0, ic); y.rotation.x = 0.16; } else ekle(new THREE.TorusGeometry(0.066, 0.015, 12, 32), kumas, 0, 1.245, 0, ic).rotation.x = Math.PI / 2 - 0.12;
  const bas = new THREE.Group(); bas.position.set(0, 1.438, 0.02); bas.scale.setScalar(1.14); ic.add(bas);
  ekle(kabuk(u), ten, 0, 0, 0, bas);
  // kulak
  [-1, 1].forEach(s => { const e = new THREE.Group(); e.position.set(s * 0.121 * u.en, 0.0, -0.008); e.rotation.y = s * 0.35; bas.add(e); ekle(new THREE.SphereGeometry(1, 20, 16), ten, 0, 0, 0, e).scale.set(0.011, 0.034, 0.021); ekle(new THREE.TorusGeometry(0.02, 0.0055, 8, 24), ten, s * 0.006, 0.004, 0, e).rotation.y = Math.PI / 2; });
  // gözler
  const kapaklar = [], bebekler = [];
  [-1, 1].forEach(s => { const y = yuz(yon(s * 0.37, 0.1), u), o = new THREE.Group(); o.position.set(y.x, y.y, y.z - 0.0165); o.rotation.y = s * 0.1; bas.add(o); const R = 0.0305;
    ekle(new THREE.SphereGeometry(R, 28, 20), new THREE.MeshPhysicalMaterial({ color: "#f8f6f2", roughness: 0.18, clearcoat: 1 }), 0, 0, 0, o);
    const b = new THREE.Group(); o.add(b); bebekler.push(b);
    const dk = (r, c, z, m) => { const q = ekle(new THREE.SphereGeometry(R + z, 24, 12, 0, Math.PI * 2, 0, r), m || new THREE.MeshStandardMaterial({ color: c, roughness: 0.2 }), 0, 0, 0, b); q.rotation.x = Math.PI / 2; };
    dk(0.56, "#1d1410", 0.0003); dk(0.49, u.goz, 0.0006); dk(0.25, "#050507", 0.0009); ekle(new THREE.SphereGeometry(0.0036, 10, 8), new THREE.MeshBasicMaterial({ color: "#fff" }), 0.0075, 0.009, R - 0.0012, b);
    const k = ekle(new THREE.SphereGeometry(R + 0.0022, 28, 14, 0, Math.PI * 2, 0, Math.PI / 2), ten, 0, 0, 0, o), alt = ekle(new THREE.SphereGeometry(R + 0.0014, 28, 14, 0, Math.PI * 2, 0, Math.PI / 2), ten, 0, 0, 0, o); alt.rotation.x = Math.PI + 0.62; 
    const kr = ekle(new THREE.TorusGeometry(R + 0.0024, u.kadin ? 0.0022 : 0.0011, 6, 28, Math.PI), std("#171016"), 0, 0, 0, k); kr.rotation.x = Math.PI / 2; k.userData.acik = -0.62 + u.kapak; k.rotation.x = k.userData.acik; kapaklar.push(k); });
  // kaş
  const kasM = std(u.kasRenk || u.sacRenk, { roughness: 0.9 });
  const kaslar = []; [-1, 1].forEach(s => { const t = u.kas; kaslar.push(cizgi(u, [[s * 0.17, 0.315 + t * 0.13], [s * 0.32, 0.375], [s * 0.45, 0.365 - t * 0.05], [s * 0.56, 0.3 - t * 0.08]], u.kadin ? 0.0052 : 0.0078, 0.001, kasM)); bas.add(kaslar.at(-1)); });
  // ağız: koyu iç + üst ve alt dudak, konuşunca alt dudak iner
  const g0 = u.gul, agizY = -0.5, aD = yon(0, agizY), aP = yuz(aD, u), ag = new THREE.Group(); bas.add(ag);
  const icAgiz = ekle(new THREE.SphereGeometry(1, 20, 14), std("#3a0f14", { roughness: 0.6 }), aP.x, aP.y - 0.001, aP.z - 0.0035, ag); icAgiz.scale.set(0.029, 0.002, 0.007);
  const uy = k => [[-0.32, agizY + 0.075 * g0], [-0.14, agizY + 0.014 - 0.012 * g0], [0, agizY + 0.002 - 0.028 * g0], [0.14, agizY + 0.014 - 0.012 * g0], [0.32, agizY + 0.075 * g0]];
  ag.add(cizgi(u, uy(0), 0.0046, 0.0005, dudak, 0.2)); const altD = cizgi(u, uy(0).map(([x, y]) => [x * 0.86, y - 0.038]), 0.0056, 0, dudak, 0.15); ag.add(altD);
  // saç ve sakal: kabuk saç çizgisinin altında yüzün içine girer, o yüzden kenarı doğal durur
  const serit = (d, f) => Math.sin(Math.atan2(d.x + 0.25 * d.y, d.z + 1.2) * f + d.y * 5) * 0.5 + Math.sin((d.x * 1.3 + d.z * 0.5) * f * 1.1) * 0.5;
  if (u.sac !== "yok") { const kad = u.sac === "uzun", al = u.alin;
    ekle(kabuk(u, d => { const on = yum(-0.15, 0.75, d.z), yan = Math.abs(d.x), cz = on * (al + 0.1 * Math.cos(d.x * 2.6 + 0.5) - (yan > 0.55 ? (yan - 0.55) * (kad ? 1.9 : 1.1) : 0)) + (1 - on) * (kad ? -0.75 : -0.42 + 0.3 * yum(0.2, -0.2, d.z) * 0), h = d.y - cz, k = yum(-0.02, kad ? 0.3 : 0.24, h); return -0.012 + k * (0.026 + u.hacim * (0.5 + 0.5 * yum(0.1, 0.9, d.y)) * (1 + 0.35 * Math.sin(d.x * 2.2 + 0.9))) + k * 0.0028 * serit(d, 34); }, 160, 110), sacM, 0, 0, 0, bas);
    if (kad) { const t = (pts, r) => { const c = new THREE.CatmullRomCurve3(pts.map(p => V(...p))), n = 30, q = new THREE.TubeGeometry(c, n, 1, 18), p = q.attributes.position, m = V(); for (let i = 0; i <= n; i++) { c.getPointAt(i / n, m); const w = r * (0.55 + 0.6 * Math.sin(Math.PI * Math.min(1, 0.12 + i / n * 0.85))); for (let j = 0; j <= 18; j++) { const a = i * 19 + j, b = w * (1 + 0.09 * Math.sin(j / 18 * Math.PI * 2 * 5 + i * 0.15)); p.setXYZ(a, m.x + (p.getX(a) - m.x) * b, m.y + (p.getY(a) - m.y) * b, m.z + (p.getZ(a) - m.z) * b); } } q.computeVertexNormals(); return ekle(q, sacM, 0, 0, 0, bas); };
      [-1, 1].forEach(s => { t([[s * 0.1, 0.09, -0.02], [s * 0.138, 0, -0.022], [s * 0.14, -0.1, -0.03], [s * 0.125, -0.2, -0.035], [s * 0.105, -0.275, -0.02]], 0.034); t([[s * 0.06, 0.08, -0.09], [s * 0.085, -0.04, -0.115], [s * 0.085, -0.16, -0.12], [s * 0.07, -0.29, -0.13]], 0.052); }); t([[0, 0.08, -0.1], [0, -0.05, -0.135], [0, -0.17, -0.14], [0, -0.3, -0.15]], 0.056); } }
  if (u.sakal) { const kr = u.sakal === "kisa" ? 0.8 : 1; ekle(kabuk(u, d => { const ax = Math.abs(d.x), ust = -0.34 + 0.42 * yum(0.42, 0.92, ax) - 0.02 * Math.cos(d.x * 9), agz = Math.min(1, Math.hypot(d.x / 0.25, (d.y + 0.515) / 0.1)), h = Math.min(ust - d.y, 1), on = yum(-0.15, 0.15, d.z), k = yum(0, 0.2, h) * on * yum(0.8, 1, agz); return -0.006 + k * (0.0135 * kr) + k * k * 0.0011 * serit(d, 40); }, 200, 160), kasM, 0, 0, 0, bas); }
  if (u.gozluk) { const m = std("#1a1c26", { roughness: 0.25, metalness: 0.5 }), z = yuz(yon(0, 0.1), u).z + 0.0125, yy = 0.0155, cam = new THREE.MeshPhysicalMaterial({ color: "#fff", transparent: true, opacity: 0.1, roughness: 0.02, clearcoat: 1 }); [-1, 1].forEach(s => { const q = ekle(new THREE.TorusGeometry(0.039, 0.0032, 10, 44), m, s * 0.046, yy, z, bas); q.scale.y = 0.88; q.rotation.y = s * 0.12; const l = ekle(new THREE.CircleGeometry(0.039, 32), cam, s * 0.046, yy, z, bas); l.scale.y = 0.88; l.rotation.y = s * 0.12; const k = new THREE.TubeGeometry(new THREE.CatmullRomCurve3([V(s * 0.084, yy + 0.006, z - 0.004), V(s * 0.126 * u.en + s * 0.004, yy + 0.008, z * 0.55), V(s * 0.13 * u.en, yy, -0.015)]), 14, 0.0026, 8); ekle(k, m, 0, 0, 0, bas); }); const kp = ekle(new THREE.TorusGeometry(0.0085, 0.0028, 8, 16, Math.PI), m, 0, yy + 0.004, z + 0.001, bas); kp.scale.y = 0.6; }
  if (u.kadin) [-1, 1].forEach(s => ekle(new THREE.SphereGeometry(0.0075, 14, 12), std("#e8c35a", { metalness: 0.9, roughness: 0.2 }), s * 0.124 * u.en, -0.045, 0.004, bas));

  // bacaklar: koltuğun üstünde, masanın altında
  if (u.id !== "ben") { const pan = std(u.ust === "takim" ? u.renk : "#262a38", { roughness: 0.9 }), ayk = std("#1a1512", { roughness: 0.35 }); [-1, 1].forEach(s => { ekle(new THREE.CapsuleGeometry(0.07, 0.34, 8, 18), pan, s * 0.088, 0.578, 0.19).rotation.x = Math.PI / 2; ekle(new THREE.CapsuleGeometry(0.052, 0.4, 8, 18), pan, s * 0.092, 0.33, 0.375); const a = ekle(new THREE.SphereGeometry(1, 20, 14), ayk, s * 0.094, 0.05, 0.42); a.scale.set(0.047, 0.042, 0.115); }); }
  // kollar
  const L1 = 0.285, L2 = 0.275, kolK = u.ust === "yelek" ? gomlek : kumas, yay = V(), eks = V(0, 1, 0);
  const kollar = [-1, 1].map(s => { const omuz = V(s * 0.186, 1.088, 0), a = ekle(new THREE.CylinderGeometry(0.046, 0.058, L1, 20), kolK), b = ekle(new THREE.CylinderGeometry(0.036, 0.046, L2, 20), kolK), om = ekle(new THREE.SphereGeometry(0.0615, 22, 16), kolK), di = ekle(new THREE.SphereGeometry(0.0468, 24, 18), kolK), ms = ekle(new THREE.CylinderGeometry(0.034, 0.034, 0.028, 20), gomlek);
    const el = new THREE.Group(); g.add(el); const av = ekle(new THREE.SphereGeometry(1, 20, 16), ten, 0, 0.002, 0.034, el); av.scale.set(0.033, 0.0165, 0.042); const parmak = [];
    for (let i = 0; i < 4; i++) { const p = new THREE.Group(); p.position.set((i - 1.5) * 0.0155, 0.003, 0.064 - Math.abs(i - 1.5) * 0.004); el.add(p); const u1 = 0.026 - Math.abs(i - 1.3) * 0.003, q = ekle(new THREE.CapsuleGeometry(0.0082, u1, 5, 10), ten, 0, 0, u1 / 2, p); q.rotation.x = Math.PI / 2; const p2 = new THREE.Group(); p2.position.z = u1 + 0.003; p2.rotation.x = 0.5; p.add(p2); const q2 = ekle(new THREE.CapsuleGeometry(0.0075, u1 * 0.75, 5, 10), ten, 0, 0, u1 * 0.4, p2); q2.rotation.x = Math.PI / 2; p.rotation.x = 0.12; parmak.push(p); }
    const bp = ekle(new THREE.CapsuleGeometry(0.0092, 0.032, 5, 10), ten, -s * 0.034, 0, 0.032, el); bp.rotation.set(Math.PI / 2, 0, s * 0.65);
    const kemik = (m, p, q) => { m.position.copy(p).add(q).multiplyScalar(0.5); m.quaternion.setFromUnitVectors(eks, yay.copy(p).sub(q).normalize()); };
    const dr = V(), d = V(), bk = V(), bil = V(), kutup = V(s * 0.75, -0.62, -0.35);
    return { s, el, parmak, hedef: V(), kur(h, ry, rx = 0, egim = 0) { omuz.z = 0.588 * Math.sin(egim); omuz.y = 0.5 + 0.588 * Math.cos(egim); bil.copy(h); d.copy(h).sub(omuz); let l = d.length(); const mx = (L1 + L2) * 0.995; if (l > mx) { d.multiplyScalar(mx / l); l = mx; bil.copy(omuz).add(d); } d.normalize(); const x = (L1 * L1 - L2 * L2 + l * l) / (2 * l), y = Math.sqrt(Math.max(0, L1 * L1 - x * x)); bk.copy(kutup).addScaledVector(d, -kutup.dot(d)).normalize(); dr.copy(omuz).addScaledVector(d, x).addScaledVector(bk, y); kemik(a, omuz, dr); a.rotateX(Math.PI); kemik(b, dr, bil); b.rotateX(Math.PI); kemik(ms, bil, bil.clone().addScaledVector(yay.copy(dr).sub(bil).normalize(), -0.012)); om.position.copy(omuz); di.position.copy(dr); el.position.copy(bil); el.rotation.set(rx, ry, 0); } }; });
  g.traverse(o => { if (o.isMesh) { o.castShadow = true; o.receiveShadow = true; } });
  return { g, nefes, bas, kaslar, kapaklar, bebekler, altD, icAgiz, kollar };
}
