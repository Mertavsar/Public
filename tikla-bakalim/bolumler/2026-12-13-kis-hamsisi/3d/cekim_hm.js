// ================= KIŞ HAMSİSİ (dikey 1080×1920, 3D) =================
const EN = false;
const DOT = (() => { const c = document.createElement("canvas"); c.width = c.height = 64; const g = c.getContext("2d"); const r = g.createRadialGradient(32, 32, 0, 32, 32, 32);
  r.addColorStop(0, "rgba(255,255,255,1)"); r.addColorStop(.45, "rgba(255,255,255,.55)"); r.addColorStop(1, "rgba(255,255,255,0)"); g.fillStyle = r; g.fillRect(0, 0, 64, 64); return new THREE.CanvasTexture(c); })();
function pts(n, col, size, op) { const g = new THREE.BufferGeometry(); g.setAttribute("position", new THREE.Float32BufferAttribute(new Float32Array(n * 3), 3));
  const m = new THREE.Points(g, new THREE.PointsMaterial({ color: col, size, map: DOT, transparent: true, opacity: op, depthWrite: false })); m.frustumCulled = false; m.visible = false; scene.add(m); return m; }
const PR = []; for (let i = 0; i < 9000; i++) PR.push([rnd(), rnd(), rnd(), rnd()]);
const backE = (u, s = 1.7) => { u = clamp(u); const v = u - 1; return 1 + (s + 1) * v * v * v + s * v * v; };
const STD = (c, o = {}) => new THREE.MeshStandardMaterial(Object.assign({ color: c, roughness: .6 }, o));

// ---------- gece teknesi (gırgır ışıkları) ----------
const boats = [0x1d3f7a, 0xe3141b, 0x1d6f4a].map(c => { const b = makeBoat(c); b.scale.setScalar(1.25); scene.add(b);
  const L = new THREE.PointLight(0xfff0c8, 0, 0, 1.6); L.position.set(2, 14, 0); b.add(L); b.userData.L = L;
  const bulb = new THREE.Mesh(new THREE.SphereGeometry(.9, 12, 8), new THREE.MeshBasicMaterial({ color: 0xfff3c8 })); bulb.position.set(2, 12.5, 0); b.add(bulb); b.userData.bulb = bulb; return b; });
const glow = new THREE.Mesh(new THREE.CircleGeometry(60, 48), new THREE.MeshBasicMaterial({ color: 0xffe39a, transparent: true, opacity: 0, depthWrite: false, blending: THREE.AdditiveBlending }));
glow.rotation.x = -Math.PI / 2; glow.position.y = .6; scene.add(glow);

// ---------- SU ALTI seti (x = 3000) ----------
const UW0 = V(3000, -24, 0);
const uwBedG = new THREE.PlaneGeometry(2400, 2400, 160, 160); uwBedG.rotateX(-Math.PI / 2);
{ const p = uwBedG.attributes.position, c = []; for (let i = 0; i < p.count; i++) { const x = p.getX(i), z = p.getZ(i); p.setY(i, Math.sin(x * .12 + z * .07) * .6 + Math.sin(x * .9) * .08); const k = .9 + .1 * Math.sin(x * 1.7 + z * 1.3); c.push(.62 * k, .58 * k, .46 * k); }
  uwBedG.setAttribute("color", new THREE.Float32BufferAttribute(c, 3)); uwBedG.computeVertexNormals(); }
const uwBed = new THREE.Mesh(uwBedG, new THREE.MeshStandardMaterial({ vertexColors: true, color: 0x8a8070, roughness: 1, envMapIntensity: .1 })); uwBed.position.copy(UW0); uwBed.position.y -= 14; scene.add(uwBed);
const ceil = new THREE.Mesh(new THREE.PlaneGeometry(3000, 3000), new THREE.MeshBasicMaterial({ color: 0x8fdcf0, side: THREE.DoubleSide })); ceil.rotation.x = Math.PI / 2; ceil.position.y = -.35; scene.add(ceil);
const PLK = pts(2400, 0xd8f7ff, .18, .6);

// ---------- röntgen hamsi: yarı saydam beden, içinde altın yağ + mavi su damlaları ----------
const RH = u => .02 + .2 * Math.pow(Math.sin(Math.PI * Math.pow(u, .75)), .9);
function inside(n, seed) { const a = new Float32Array(n * 3); for (let i = 0; i < n; i++) { const r = PR[(i + seed) % 9000], u = .1 + r[0] * .72, th = r[1] * 6.283, rf = Math.sqrt(r[2]) * .82, R = RH(u);
    a.set([lerp(-.9, 1.0, u), Math.sin(th) * R * 1.05 * rf, Math.cos(th) * R * .55 * rf], i * 3); } return a; }
function dropPts(n, col, size, seed) { const g = new THREE.BufferGeometry(); g.setAttribute("position", new THREE.Float32BufferAttribute(inside(n, seed), 3));
  const m = new THREE.Points(g, new THREE.PointsMaterial({ color: col, size, map: DOT, transparent: true, opacity: 1, depthWrite: false, depthTest: false })); m.renderOrder = 9; m.frustumCulled = false; return m; }
function makeHero() { const g = new THREE.Group();
  const skin = new THREE.Mesh(hamsiG, new THREE.MeshPhysicalMaterial({ color: 0xffffff, vertexColors: true, metalness: .75, roughness: .16, transparent: true, side: THREE.DoubleSide, envMapIntensity: 1.8 })); g.add(skin);
  for (const s of [-1, 1]) { const e = new THREE.Mesh(new THREE.SphereGeometry(.035, 10, 8), new THREE.MeshBasicMaterial({ color: 0x0a0a0a })); e.position.set(.84, .045, s * .065); g.add(e); }
  const fat = dropPts(520, 0xffb000, .6, 11), wat = dropPts(520, 0x0a5cff, .4, 4111); g.add(fat, wat);
  g.userData = { skin, fat, wat }; g.visible = false; scene.add(g); return g; }
const HERO = [makeHero(), makeHero()];
// o: {p, s, plump, fat, wat, xray, rot}
function setHero(h, o, T) { if (!o) { h.visible = false; return; } h.visible = true; const pl = o.plump ?? .5;
  h.position.copy(o.p); h.position.y += Math.sin(T * 1.3 + o.p.x) * .12; h.rotation.set(Math.sin(T * 1.7) * .03, (o.rot ?? 0) + Math.sin(T * 1.1 + o.p.y) * .1, Math.sin(T * 2.3 + o.p.y) * .03);
  h.scale.set(o.s, o.s * (.86 + .34 * pl), o.s * (.86 + .5 * pl));
  const x = o.xray ?? 0, U = h.userData; U.skin.material.opacity = 1 - .72 * x; U.skin.material.depthWrite = x < .05;
  U.fat.visible = x > .02 && (o.fat ?? 0) > 0; U.fat.material.opacity = x; U.fat.geometry.setDrawRange(0, Math.floor(300 * clamp(o.fat ?? 0)));
  U.fat.material.size = (.35 + .35 * clamp(o.fat ?? 0)) * (1 + .06 * Math.sin(T * 5));
  U.wat.visible = x > .02 && (o.wat ?? 0) > 0; U.wat.material.opacity = x; U.wat.material.size = .4; U.wat.geometry.setDrawRange(0, Math.floor(260 * clamp(o.wat ?? 0))); }

// ---------- STÜDYO (grafik + kavanoz) x = -3000 ----------
const ST0 = V(-3000, 0, 0); const studio = new THREE.Group(); studio.position.copy(ST0); scene.add(studio);
{ const fl = new THREE.Mesh(new THREE.PlaneGeometry(400, 400), STD(0x0d2a40, { roughness: .8, metalness: .05 })); fl.rotation.x = -Math.PI / 2; studio.add(fl);
  const gr = new THREE.GridHelper(400, 100, 0x2a5f86, 0x17405e); gr.position.y = .03; studio.add(gr);
  const wall = new THREE.Mesh(new THREE.PlaneGeometry(400, 160), new THREE.MeshBasicMaterial({ color: 0x0a2134 })); wall.position.set(0, 60, -40); studio.add(wall);
  const key = new THREE.PointLight(0xffffff, 900, 0, 1.6); key.position.set(-10, 40, 40); studio.add(key);
  const rim = new THREE.PointLight(0x6fd0ff, 500, 0, 1.6); rim.position.set(20, 20, -20); studio.add(rim); }
// K1: Trabzon 2021-22 aylık yağ (%)
const MON = ["EYL", "EKİ", "KAS", "ARA", "OCA", "ŞUB", "MAR", "NİS", "MAY", "HAZ", "TEM", "AĞU"];
const K1 = [7.93, 12.50, 13.03, 14.36, 14.51, 13.59, 14.00, 12.11, 9.08, 8.72, 8.82, 5.29];
const BH = 1.9, BX = i => (i - 5.5) * 2.9;
const bars = K1.map((v, i) => { const t = clamp((v - 5) / 9.6); const c = new THREE.Color().setHSL(lerp(.56, .12, t), .85, lerp(.5, .55, t));
  const m = new THREE.Mesh(new THREE.BoxGeometry(2.1, 1, 2.1), STD(c, { roughness: .3, metalness: .2, emissive: c.clone().multiplyScalar(.25) })); m.position.set(BX(i), .5, 0); studio.add(m); return m; });
// K2: 2008-09 ekim / nisan
const bars2 = [[16.32, 0xffc23a], [6.49, 0x3aa8ff]].map(([v, c], i) => { const m = new THREE.Mesh(new THREE.BoxGeometry(5, 1, 5), STD(c, { roughness: .3, metalness: .2, emissive: new THREE.Color(c).multiplyScalar(.25) })); m.position.set(i ? 5 : -5, .5, 0); studio.add(m); return m; });
// kavanozlar (su oranı)
const jars = [[-5, .6461, "OCAK"], [5, .7312, "EYLÜL"]].map(([x, v, n]) => { const g = new THREE.Group(); g.position.set(x, 0, 0); studio.add(g);
  const gl = new THREE.Mesh(new THREE.CylinderGeometry(3.4, 3.4, 16, 40, 1, true), new THREE.MeshPhysicalMaterial({ color: 0xdff4ff, transparent: true, opacity: .22, roughness: .05, metalness: 0, side: THREE.DoubleSide, depthWrite: false })); gl.position.y = 8; g.add(gl);
  const bt = new THREE.Mesh(new THREE.CylinderGeometry(3.45, 3.45, .4, 40), STD(0x9fc8e0, { transparent: true, opacity: .5 })); bt.position.y = .2; g.add(bt);
  const rimM = new THREE.Mesh(new THREE.TorusGeometry(3.4, .12, 8, 40), STD(0xe8f6ff, { metalness: .2 })); rimM.rotation.x = Math.PI / 2; rimM.position.y = 16; g.add(rimM);
  const w = new THREE.Mesh(new THREE.CylinderGeometry(3.2, 3.2, 1, 40), new THREE.MeshPhysicalMaterial({ color: 0x2a9fff, transparent: true, opacity: .78, roughness: .1, emissive: 0x062a55 })); w.position.y = .5; g.add(w);
  return { g, w, v, n, x }; });

// ---------- TAVA seti (x = 4000, y = 300) ----------
const P_TV = V(4000, 300, 0); const tava = new THREE.Group(); tava.position.copy(P_TV); scene.add(tava);
{ const wood = new THREE.Mesh(new THREE.BoxGeometry(90, 1, 90), STD(0x5a341f, { roughness: .55 })); wood.position.y = -.5; tava.add(wood);
  const wall = new THREE.Mesh(new THREE.PlaneGeometry(220, 130), STD(0x2f2620, { roughness: 1 })); wall.position.set(0, 30, -42); tava.add(wall);
  const pan = new THREE.Mesh(new THREE.LatheGeometry([new THREE.Vector2(0, 0), new THREE.Vector2(6.6, 0), new THREE.Vector2(7.6, .4), new THREE.Vector2(8.3, 1.5), new THREE.Vector2(8.5, 1.65), new THREE.Vector2(8.25, 1.6), new THREE.Vector2(7.4, .5), new THREE.Vector2(0, .35)], 72),
    STD(0x1d1e20, { roughness: .45, metalness: .6, side: THREE.DoubleSide })); tava.add(pan);
  const hnd = new THREE.Mesh(new THREE.BoxGeometry(9, .6, 1.3), STD(0x1d1e20, { roughness: .45, metalness: .6 })); hnd.position.set(12.5, 1.6, 0); tava.add(hnd);
  const oil = new THREE.Mesh(new THREE.CircleGeometry(7.4, 64), STD(0x7a4a14, { roughness: .12, metalness: .3, emissive: 0x2a1200 })); oil.rotation.x = -Math.PI / 2; oil.position.y = .45; tava.add(oil);
  const cm = STD(0xd28a38, { roughness: .42, emissive: 0x2a1200 }), cm2 = STD(0xb86e26, { roughness: .45, emissive: 0x200c00 });
  const ring = (n, r, y, m, s) => { for (let k = 0; k < n; k++) { const a = k / n * Math.PI * 2; const f = new THREE.Mesh(hamsiG, m); f.scale.set(s, s * .8, s);
      f.position.set(Math.cos(a) * r, y, Math.sin(a) * r); f.rotation.set(-Math.PI / 2 + .08, 0, -a + Math.PI); tava.add(f); } };
  ring(22, 4.9, .95, cm, 2.4); ring(14, 2.9, 1.15, cm2, 2.1);
  const lem = new THREE.Mesh(new THREE.SphereGeometry(1.1, 20, 10, 0, Math.PI * 2, 0, Math.PI / 2), STD(0xffd21a, { emissive: 0x3a3000 })); lem.rotation.set(Math.PI / 2 + .3, .4, 0); lem.position.set(0, 1.6, 0); tava.add(lem);
  for (let k = 0; k < 40; k++) { const a = PR[k + 50][0] * 6.28, r = 1.2 + PR[k + 50][1] * 5.5; const pr = new THREE.Mesh(new THREE.SphereGeometry(.13, 6, 4), STD(0x3fae35, { emissive: 0x0a2a08 })); pr.position.set(Math.cos(a) * r, 1.5, Math.sin(a) * r); tava.add(pr); }
  for (let k = 0; k < 4; k++) { const r = new THREE.Mesh(new THREE.TorusGeometry(.9, .14, 6, 20), STD(0xf0e0ff, { roughness: .4 })); r.rotation.x = Math.PI / 2; r.position.set(-15 + k * .7, .2, 6 + k * .4); tava.add(r); }
  const lamp = new THREE.PointLight(0xffd29a, 220, 0, 1.6); lamp.position.set(4, 18, 12); tava.add(lamp); const rim = new THREE.PointLight(0x9fd0ff, 60, 0, 1.6); rim.position.set(-8, 7, -10); tava.add(rim); }
tava.visible = false;
const STEAM = pts(260, 0xffffff, .9, .12);

// ---------- KIŞ | YAZ fonu (su altı) ----------
const splitG = new THREE.PlaneGeometry(500, 400, 160, 1); { const p = splitG.attributes.position, c = [], A = new THREE.Color(0x10305e), B = new THREE.Color(0x3cc6c4), t = new THREE.Color();
  for (let i = 0; i < p.count; i++) { const k = sm((p.getX(i) + 2) / 4); t.copy(A).lerp(B, k); c.push(t.r, t.g, t.b); } splitG.setAttribute("color", new THREE.Float32BufferAttribute(c, 3)); }
const split = new THREE.Mesh(splitG, new THREE.MeshBasicMaterial({ vertexColors: true, fog: false })); split.position.copy(UW0).add(V(0, 0, -34)); split.visible = false; scene.add(split);
const SNOW = pts(500, 0xffffff, .35, .9), SUNB = pts(260, 0xfff2a0, .3, .8), SIZ = pts(240, 0xfff8e0, .28, .9);
const MONF = ["EYLÜL", "EKİM", "KASIM", "ARALIK", "OCAK", "ŞUBAT", "MART", "NİSAN", "MAYIS", "HAZİRAN", "TEMMUZ", "AĞUSTOS"];
function battery(mf, a) { if (a <= 0) return; const i0 = Math.floor(clamp(mf, 0, 11)), i1 = Math.min(11, i0 + 1), v = lerp(K1[i0], K1[i1], mf - i0), mi = Math.round(clamp(mf, 0, 11)), fr = clamp(v / 14.51);
  const x = 250, y = 450, w = 520, h = 140; LN.save(); LN.globalAlpha = a; LN.shadowColor = "rgba(0,0,0,.5)"; LN.shadowBlur = 24;
  LN.fillStyle = "rgba(6,20,36,.55)"; LN.beginPath(); LN.roundRect(x, y, w, h, 26); LN.fill(); LN.shadowBlur = 0; LN.lineWidth = 10; LN.strokeStyle = "#ffffff"; LN.stroke();
  LN.fillStyle = "#ffffff"; LN.beginPath(); LN.roundRect(x + w + 8, y + 40, 22, 60, 8); LN.fill();
  const g = LN.createLinearGradient(x, 0, x + w, 0); g.addColorStop(0, "#ff9a1a"); g.addColorStop(1, "#ffd54a"); LN.fillStyle = g; LN.beginPath(); LN.roundRect(x + 14, y + 14, Math.max(8, (w - 28) * fr), h - 28, 16); LN.fill();
  LN.textAlign = "center"; LN.font = "84px AN"; LN.fillStyle = "#ffffff"; LN.shadowColor = "rgba(0,0,0,.7)"; LN.shadowBlur = 12; LN.fillText(pctS(Math.round(v * 10) / 10) + " YAĞ", x + w / 2, y + 104);
  LN.font = "120px AN"; LN.fillStyle = "#ffd54a"; LN.fillText(MONF[mi], 540, 380); LN.restore(); LN.textAlign = "left"; }

// ================= çekimler =================
const K = (o) => base(Object.assign({ tuna: "hide", mood: "night", xray: 1, set: "sea" }, o));
const UWc = (dx, dy, dz, tx, ty, tz, fov = 48) => camSet(UW0.clone().add(V(dx, dy, dz)), UW0.clone().add(V(tx, ty, tz)), fov);
const STc = (dx, dy, dz, tx, ty, tz, fov = 50) => camSet(ST0.clone().add(V(dx, dy, dz)), ST0.clone().add(V(tx, ty, tz)), fov);
const big = (txt, a, y = 380, col = "#ffd54a", size = 150) => { if (a <= 0) return; LN.save(); LN.globalAlpha = a; LN.textAlign = "center"; LN.font = `${size}px AN`; LN.fillStyle = col; LN.shadowColor = "rgba(0,0,0,.55)"; LN.shadowBlur = 30; LN.fillText(txt, 540, y); LN.restore(); LN.textAlign = "left"; };
const lbl3 = (p, txt, a, size = 40, col = "#fff") => { if (a <= 0) return; const [x, y, z] = proj(p); if (z > 1) return; LN.save(); LN.globalAlpha = a; LN.textAlign = "center"; LN.font = `${size}px AN`; LN.fillStyle = col; LN.shadowColor = "rgba(0,0,0,.6)"; LN.shadowBlur = 14; LN.fillText(txt, x, y); LN.restore(); LN.textAlign = "left"; };
const pctS = v => "%" + v.toFixed(v % 1 ? 1 : 0).replace(".", ",");
// iki hamsi üst üste: üstte OCAK (dolgun), altta AĞUSTOS (ince)
const PAIR = (lt, o = {}) => ({ heroes: [{ p: UW0.clone().add(V(.4, 4.6, 0)), s: 7.6, plump: 1, fat: o.fat0 ?? 1, wat: o.wat0 ?? .55, xray: o.xray ?? 0 }, { p: UW0.clone().add(V(.4, -4.2, 0)), s: 7.6, plump: 0, fat: o.fat1 ?? .22, wat: o.wat1 ?? 1, xray: o.xray ?? 0 }], pairLab: o.lab ?? 1, pairTxt: o.txt });
const ONE = (o = {}) => ({ heroes: [{ p: UW0.clone().add(V(.5, .6, 0)), s: 7.8, plump: o.plump ?? .7, fat: o.fat ?? .8, wat: o.wat ?? .5, xray: o.xray ?? 1, rot: o.rot ?? 0 }] });
const CHC = (lt, d, k = 0) => { const u = sm(lt / d); STc(lerp(-2, 2, u) * (1 - k), 16, lerp(80, 76, u), 0, 8, 0, 50); };
const SWIM = (x, rot, xr) => { const k = sm((-x + 3) / 6); return { split: 1, heroes: [{ p: UW0.clone().add(V(x, .6, 0)), s: 6.6, plump: k, fat: lerp(.2, 1, k), wat: lerp(1, .5, k), xray: xr, rot }] }; };
const CH = (o) => Object.assign({ set: "studio", chart: 1 }, o);
const S5 = {
  hook: (lt, d) => { const u = sm(lt / d), a = lerp(.3, .5, u); const C0 = P_TV.clone().add(V(0, -6, 0)); camSet(C0.clone().add(V(Math.cos(a) * lerp(33, 31, u), lerp(34, 32, u), Math.sin(a) * lerp(33, 31, u))), C0, 50); return K({ set: "tava", sizzle: 1 }); },
  hook2: (lt, d) => { const u = sm(lt / d); UWc(lerp(-0.6, 0.3, u), 1.2, lerp(42, 38, u), 0, .6, 0); return K(Object.assign({ set: "uw", plk: 1 }, ONE({ xray: sm((lt - .2) / .8), fat: .9, plump: .9 }))); },
  cta: (lt, d) => { const u = sm(lt / d); UWc(lerp(-6, 4, u), 2, 46, 0, 1, 0, 52); return K({ set: "uw", plk: 1, ham: "ball", hC: UW0.clone().add(V(0, 1, 0)), hR: 14, hS: 1.5, hN: 900, cta: lt, ctaD: d }); },
  same: (lt, d) => { const u = ease(clamp((lt - .2) / (d - .4))); UWc(0, 1, 44, 0, .6, 0); return K(Object.assign({ set: "uw" }, SWIM(lerp(5.5, -5.5, u), Math.PI, sm(lt / .5)))); },
  three: (lt, d) => { const u = ease(clamp(lt / (d * .8))); const tr = sm(lt / .5); UWc(0, 1, 44, 0, .6, 0); return K(Object.assign({ set: "uw", bigT: ["≈ 3 KAT YAĞ", sm((lt - .4) / .3), "#ffd54a", 120] }, SWIM(lerp(-5.5, 5.5, u), Math.PI * (1 - tr), 1))); },
  step: (lt, d) => { const u = sm(lt / d); UWc(0, 1, lerp(44, 50, u), 0, .6, 0); return K(Object.assign({ set: "uw", plk: 1 }, PAIR(lt, { xray: 1 }))); },
  step2: (lt, d) => { const u = sm(lt / d); UWc(0, lerp(1, 6, u), lerp(50, 58, u), 0, lerp(.6, 8, u), 0); return K(Object.assign({ set: "uw", plk: 1 }, PAIR(lt, { xray: 1 - u, lab: 1 - u }))); },
  trab: (lt, d) => { const u = sm(lt / d); camSet(V(lerp(-60, -40, u), lerp(46, 40, u), lerp(140, 120, u)), V(0, 4, -60), 52); return K({ boatsOn: 1, xray: .5, ham: "stream", hC: V(0, -7, 10), hR: 34, hH: 5, hS: 2.2, hN: 1200, bigT: ["TRABZON AÇIKLARI", sm((lt - .3) / .3), "#ffffff", 90], date: ["EYLÜL 2021 – AĞUSTOS 2022", lt, "#ffd54a", 74] }); },
  olc: (lt, d) => { const u = sm(lt / d); UWc(lerp(-.3, .3, u), 1.2, lerp(40, 37, u), 0, .6, 0); return K(Object.assign({ set: "uw", plk: 1, bigT: ["HER AY ÖLÇÜLDÜ", sm(lt / .3), "#ffffff", 110] }, ONE({ xray: sm(lt / .6), fat: .6, plump: .6, wat: .7 }))); },
  aug: (lt, d) => { CHC(lt, d); return K(CH({ grow: lt / (d * .55), labs: 1, hl: [11], dim: sm((lt - d * .6) / .3), bigT: ["AĞUSTOS %5,3", sm((lt - .2) / .3), "#7fd3ff"] })); },
  jan: (lt, d) => { CHC(lt, d); return K(CH({ grow: 9, labs: 1, hl: [4, 11], dim: 1, bigT: ["OCAK %14,5", sm((lt - .1) / .3)] })); },
  fill: (lt, d) => { const u = sm(lt / d); UWc(lerp(-0.6, 0.0, u), 1.2, lerp(40, 38, u), 0, -.6, 0); const mf = lerp(0, 1.6, u); const k = clamp(K1[Math.round(mf)] / 14.51); return K(Object.assign({ set: "uw", plk: 1, bat: [mf, sm(lt / .3)] }, ONE({ fat: k, plump: k, wat: lerp(1, .6, k) }))); },
  fill2: (lt, d) => { const u = sm(lt / d); UWc(lerp(0.0, 0.6, u), 1.2, lerp(38, 36, u), 0, -.6, 0); const mf = lerp(1.6, 4, u); const k = clamp((lerp(K1[Math.floor(mf)], K1[Math.min(11, Math.floor(mf) + 1)], mf % 1)) / 14.51); return K(Object.assign({ set: "uw", plk: 1, bat: [mf, 1] }, ONE({ fat: k, plump: k, wat: lerp(1, .5, k) }))); },
  water: (lt, d) => { const u = sm(lt / d); UWc(lerp(0.6, -0.3, u), 1.2, 36, 0, .6, 0); return K(Object.assign({ set: "uw", plk: 1, bigT: ["YAĞ ↑   SU ↓", sm(lt / .3), "#ffffff", 120] }, ONE({ fat: 1, plump: 1, wat: lerp(1, .5, u), rot: .15 * u }))); },
  w1: (lt, d) => { const u = sm(lt / d); UWc(lerp(-.3, .3, u), 1.2, 37, 0, .6, 0); return K(Object.assign({ set: "uw", plk: 1, bigT: ["OCAK: %65 SU", sm(lt / .3), "#7fd3ff"] }, ONE({ fat: 1, plump: 1, wat: .45 }))); },
  w2: (lt, d) => { const u = sm(lt / d); UWc(lerp(.3, -.3, u), 1.2, 37, 0, .6, 0); return K(Object.assign({ set: "uw", plk: 1, bigT: ["EYLÜL: %73 SU", sm(lt / .3), "#7fd3ff"] }, ONE({ fat: .25, plump: .1, wat: 1 }))); },
  like: (lt, d) => { const u = sm(lt / d); UWc(lerp(-8, 8, u), 2, 44, 0, 1, 0, 54); return K({ set: "uw", plk: 1, ham: "ball", hC: UW0.clone().add(V(0, 1, 0)), hR: 13, hS: 1.5, hN: 900, chip: ["like", fadeIO(lt, d)] }); },
  spring: (lt, d) => { const u = sm(lt / d); camSet(V(lerp(60, 40, u), lerp(40, 34, u), lerp(110, 90, u)), V(0, 2, -20), 52); return K({ mood: "dawn", xray: .5, ham: "stream", hC: V(0, -7, 8), hR: 34, hH: 5, hS: 2.2, hN: 900, bigT: ["BAHAR", sm(lt / .3), "#ffb23a"] }); },
  burn: (lt, d) => { const u = sm(lt / d); UWc(lerp(0.3, -0.6, u), 1.2, lerp(37, 39, u), 0, -.6, 0); const mf = lerp(5.6, 11, u); const v = lerp(K1[Math.floor(mf)], K1[Math.min(11, Math.floor(mf) + 1)], mf % 1), k = clamp(v / 14.51); return K(Object.assign({ set: "uw", warm: u, plk: 1, bat: [mf, sm(lt / .3)] }, ONE({ fat: k, plump: k, wat: lerp(1, .5, k) }))); },
  low: (lt, d) => { const u = sm(lt / d); camSet(V(lerp(60, 45, u), lerp(38, 32, u), lerp(110, 95, u)), V(0, 0, -20), 52); return K({ mood: "day", xray: .5, ham: "stream", hC: V(0, -7, 8), hR: 34, hH: 5, hS: 2.0, hN: 900, bigT: ["AĞUSTOS: EN DİP", sm(lt / .3), "#ffffff", 110] }); },
  luck: (lt, d) => { const u = sm(lt / d); camSet(V(lerp(70, 62, u), lerp(60, 56, u), lerp(120, 110, u)), V(0, -4, 0), 50); return K({ boatsOn: 1, xray: .45, ham: "stream", hC: V(0, -7, 8), hR: 34, hH: 5, hS: 2.2, hN: 1400 }); },
  no: (lt, d) => { camSet(V(62, 56, 110), V(0, -4, 0), 50); return K({ boatsOn: 1, xray: .45, ham: "stream", hC: V(0, -7, 8), hR: 34, hH: 5, hS: 2.2, hN: 1400 }); },
  old: (lt, d) => { const u = sm(lt / d); UWc(0, 1, lerp(44, 48, u), 0, .6, 0); return K(Object.assign({ set: "uw", plk: 1, date: ["2008–2009 ÇALIŞMASI", lt, "#ffffff", 80], bigT: ["2,5 KAT YAĞ", sm((lt - d * .5) / .3)] }, PAIR(lt, { xray: sm((lt - .3) / .6), txt: ["EKİM", "NİSAN"], fat1: .4 }))); },
  omega: (lt, d) => { const u = sm(lt / d); UWc(lerp(-6, 6, u), 2, 44, 0, 1, 0, 52); return K({ set: "uw", plk: 1, gold: 1, ham: "ball", hC: UW0.clone().add(V(0, 1, 0)), hR: 14, hS: 1.5, hN: 900, bigT: ["OMEGA-3 ZİRVESİ", sm(lt / .3), "#ffd54a", 110], bigT2: ["OCAK – ŞUBAT", sm((lt - .5) / .3)] }); },
  answer: (lt, d) => { const u = sm(lt / d); UWc(lerp(-0.6, 0.6, u), 1.2, lerp(38, 34, u), 0, .6, 0); return K(Object.assign({ set: "uw", plk: 1, gold: sm(lt / d) }, ONE({ fat: 1, plump: 1, wat: .4, rot: lerp(0, .5, u) }))); },
  kd: (lt, d) => { const u = sm(lt / d), a = lerp(.2, .45, u); const C0 = P_TV.clone().add(V(0, -6, 0)); camSet(C0.clone().add(V(Math.cos(a) * 30, lerp(34, 31, u), Math.sin(a) * 30)), C0, 50); return K({ set: "tava" }); },
  comment: (lt, d) => { const u = sm(lt / d), a = lerp(.45, .65, u); const C0 = P_TV.clone().add(V(0, -6, 0)); camSet(C0.clone().add(V(Math.cos(a) * 30, 31, Math.sin(a) * 30)), C0, 50); return K({ set: "tava", chip: ["comment", fadeIO(lt, d + 1.2)] }); },
  comment2: (lt, d) => { const u = sm(lt / d), a = lerp(.65, .75, u); const C0 = P_TV.clone().add(V(0, -6, 0)); camSet(C0.clone().add(V(Math.cos(a) * 30, 31, Math.sin(a) * 30)), C0, 50); return K({ set: "tava", chip: ["comment", fadeIO(lt + 1.2, d + 1.2)] }); },
};
for (const k in S5) S[k] = S5[k];
CHIPS.like = "<i>❤</i> İşine yaradıysa beğen"; CHIPS.comment = "<i>💬</i> Hangi ayda yersin?";

function apply2(st, T) {
  [predator, plank, bigH, kulac, brail, crates, pblock, sCone, RINGS, pline, LEADS].forEach(o => { if (o && o.visible !== undefined) o.visible = false; }); crew.forEach(o => o.visible = false); pulses.forEach(o => o.visible = false);
  harbor.visible = !!st.harbor;
  const set = st.set; studio.visible = set === "studio"; tava.visible = set === "tava"; uwBed.visible = set === "uw";
  if (set === "sea") { sea.visible = true; sky.visible = true; scene.background = null; }
  else { sea.visible = false; bed.visible = false; abyss.visible = false; sky.visible = false; }
  if (set === "uw") { const w = st.warm || 0, c = new THREE.Color(0x2f9cc4).lerp(new THREE.Color(0x3bb59a), w); if (st.gold) c.lerp(new THREE.Color(0x3c8fa0), st.gold * .5); scene.background = c; ceil.material.color.set(0x8fdcf0).lerp(new THREE.Color(0xc8f0c0), w); }
  const under = camera.position.y < 0; ceil.visible = under; if (under) { ceil.position.set(camera.position.x, -.35, camera.position.z); scene.fog.color.copy(scene.background); scene.fog.density = .012; renderer.toneMappingExposure = 1.0; }
  if (set === "studio") { scene.background = new THREE.Color(0x081a2b); scene.fog.color.set(0x081a2b); scene.fog.density = .006; renderer.toneMappingExposure = 1.0; }
  if (set === "tava") { scene.background = new THREE.Color(0x1a1410); scene.fog.density = 0; renderer.toneMappingExposure = 1.05; }
  // tekneler
  boats.forEach((b, i) => { putBoat(b, st.boatsOn ? { p: V([-26, 30, 4][i], 0, [-10, 6, -48][i]), h: [.4, -2.7, 1.2][i] } : null, T + i);
    b.userData.L.intensity = st.mood === "night" ? 2200 : 0; b.userData.bulb.visible = st.mood === "night"; });
  glow.visible = !!st.boatsOn && st.mood === "night"; glow.material.opacity = .12;
  // hamsi sürüsü
  placeHamsi(st, T); if (st.gold) HAM.material.emissive.set(0x0e2a34).lerp(new THREE.Color(0x5a3a00), st.gold); else HAM.material.emissive.set(0x0e2a34);
  // plankton
  PLK.visible = !!st.plk && set === "uw"; if (PLK.visible) { const p = PLK.geometry.attributes.position; for (let i = 0; i < 2400; i++) { const r = PR[i + 3000]; p.setXYZ(i, UW0.x + (r[0] - .5) * 80 + Math.sin(T * .3 + i) * .4, UW0.y - 12 + r[1] * 30, UW0.z + (r[2] - .5) * 40); } p.needsUpdate = true; PLK.material.color.set(st.gold ? 0xffe6a0 : 0xd8f7ff); }
  // röntgen hamsiler
  HERO.forEach((h, i) => setHero(h, st.heroes && st.heroes[i], T));
  if (st.heroes && st.pairLab) { const a = st.pairLab; const tx = st.pairTxt || ["OCAK", "AĞUSTOS"]; lbl3(st.heroes[0].p.clone().add(V(0, 3.1, 0)), tx[0], a, 70, "#ffd54a"); if (st.heroes[1]) lbl3(st.heroes[1].p.clone().add(V(0, 2.6, 0)), tx[1], a, 70, "#7fd3ff"); }
  // grafik
  bars.forEach(b => b.visible = !!st.chart); bars2.forEach(b => b.visible = st.chart2 != null); jars.forEach(j => j.g.visible = !!st.jars);
  if (st.chart) { const g = st.grow ?? 9; bars.forEach((b, i) => { const k = backE(clamp(g * 12 - i * 1.0), 1.2); const h = Math.max(.05, K1[i] * BH * k); b.scale.y = h; b.position.y = h / 2;
      const hl = !st.hl || st.hl.includes(i); b.material.opacity = hl || !st.dim ? 1 : .28; b.material.transparent = !hl && !!st.dim;
      const p0 = ST0.clone().add(V(BX(i), -1.3, 1.5)); lbl3(p0, MON[i], (st.labs ?? 1) * (hl || !st.dim ? 1 : .45), 44, i >= 3 && i <= 5 ? "#ffd54a" : "#dbe9f5");
      if (st.hl && st.hl.includes(i) && k > .9) lbl3(ST0.clone().add(V(BX(i), h + 1.6, 0)), pctS(K1[i]), 1, 46, "#fff"); }); }
  if (st.chart2 != null) { const L2 = [["EKİM", 16.32], ["NİSAN", 6.49]]; bars2.forEach((b, i) => { const k = backE(clamp(st.chart2 * 2 - i), 1.2); const h = Math.max(.05, L2[i][1] * 1.4 * k); b.scale.y = h; b.position.y = h / 2;
      lbl3(ST0.clone().add(V(b.position.x, -1.6, 3)), L2[i][0], 1, 56, i ? "#7fd3ff" : "#ffd54a"); if (k > .9) lbl3(ST0.clone().add(V(b.position.x, h + 1.4, 0)), pctS(L2[i][1]), 1, 60); }); }
  if (st.jars) jars.forEach((j, i) => { const f = st.jars[i]; const h = Math.max(.02, 15.4 * j.v * f); j.w.scale.y = h; j.w.position.y = .4 + h / 2;
    lbl3(ST0.clone().add(V(j.x, -1.8, 4)), j.n, 1, 56, i ? "#7fd3ff" : "#ffd54a"); if (f > .05) lbl3(ST0.clone().add(V(j.x, .4 + h + 2.2, 0)), "%" + Math.round(j.v * 100 * f), f, 60, "#fff"); });
  // tava buharı
  STEAM.visible = set === "tava"; if (STEAM.visible) { const p = STEAM.geometry.attributes.position; for (let i = 0; i < 260; i++) { const r = PR[i + 6000], k = (r[0] + T * .25 * (.6 + r[1] * .6)) % 1;
      p.setXYZ(i, P_TV.x + (r[2] - .5) * 12 + Math.sin(T + i) * k * 1.5, P_TV.y + 2 + k * 14, P_TV.z + (r[3] - .5) * 12); } p.needsUpdate = true; }
  split.visible = !!st.split && set === "uw"; SNOW.visible = SUNB.visible = split.visible; if (split.visible) { uwBed.visible = false; ceil.visible = false; PLK.visible = false; }
  if (split.visible) { const p = SNOW.geometry.attributes.position; for (let i = 0; i < 500; i++) { const r = PR[i + 7000], k = (r[0] + T * .08 * (.6 + r[1])) % 1; p.setXYZ(i, UW0.x - 2 - r[2] * 22 + Math.sin(T + i) * .4, UW0.y + 14 - k * 28, UW0.z - 20 + r[3] * 26); } p.needsUpdate = true;
    const q2 = SUNB.geometry.attributes.position; for (let i = 0; i < 260; i++) { const r = PR[i + 7600], k = (r[0] + T * .06 * (.6 + r[1])) % 1; q2.setXYZ(i, UW0.x + 2 + r[2] * 22, UW0.y - 14 + k * 28, UW0.z - 20 + r[3] * 26); } q2.needsUpdate = true;
    LN.save(); LN.textAlign = "center"; LN.font = "110px AN"; LN.shadowColor = "rgba(0,0,0,.5)"; LN.shadowBlur = 20; LN.fillStyle = "#bfe4ff"; LN.fillText("KIŞ", 270, st.bigT ? 560 : 380); LN.fillStyle = "#ffe27a"; LN.fillText("YAZ", 810, st.bigT ? 560 : 380); LN.restore(); LN.textAlign = "left"; }
  SIZ.visible = !!st.sizzle && set === "tava"; if (SIZ.visible) { const p = SIZ.geometry.attributes.position; for (let i = 0; i < 240; i++) { const r = PR[i + 8000], fl = Math.floor(T * 14 + r[0] * 50); const rr = PR[(fl * 7 + i) % 9000];
      const a = rr[0] * 6.283, d0 = 1 + rr[1] * 6.3; p.setXYZ(i, P_TV.x + Math.cos(a) * d0, P_TV.y + .7 + rr[2] * .9, P_TV.z + Math.sin(a) * d0); } p.needsUpdate = true; STEAM.material.opacity = .22; } else STEAM.material.opacity = .12;
  if (st.bat) battery(st.bat[0], st.bat[1]);
  // 2D yazılar
  if (st.place) lbl3(st.place[0], st.place[1], st.place[2], 64, "#ffffff");
  if (st.date) big(st.date[0], sm(st.date[1] / .3), 330, st.date[2] || "#ffd54a", st.date[3] || 110);
  if (st.bigT) big(st.bigT[0], st.bigT[1], st.date ? 470 : 360, st.bigT[2] || "#ffd54a", st.bigT[3] || 130);
  if (st.bigT2) big(st.bigT2[0], st.bigT2[1], 500, "#ffffff", 100);
}
const _applyBase = apply; apply = (st, T) => { _applyBase(st, T); apply2(st, T); };
