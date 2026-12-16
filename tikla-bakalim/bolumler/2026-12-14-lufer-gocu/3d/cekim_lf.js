// ================= LÜFER GÖÇÜ (palamut motorundan) (dikey 1080×1920, 3D) =================
const EN = location.search.includes("en=1");
const DOT = (() => { const c = document.createElement("canvas"); c.width = c.height = 64; const g = c.getContext("2d"); const r = g.createRadialGradient(32, 32, 0, 32, 32, 32);
  r.addColorStop(0, "rgba(255,255,255,1)"); r.addColorStop(.45, "rgba(255,255,255,.55)"); r.addColorStop(1, "rgba(255,255,255,0)"); g.fillStyle = r; g.fillRect(0, 0, 64, 64); return new THREE.CanvasTexture(c); })();
function pts(n, col, size, op) { const g = new THREE.BufferGeometry(); g.setAttribute("position", new THREE.Float32BufferAttribute(new Float32Array(n * 3), 3));
  const m = new THREE.Points(g, new THREE.PointsMaterial({ color: col, size, map: DOT, transparent: true, opacity: op, depthWrite: false })); m.frustumCulled = false; m.visible = false; scene.add(m); return m; }
const PR = []; for (let i = 0; i < 9000; i++) PR.push([rnd(), rnd(), rnd(), rnd()]);
const backE = (u, s = 1.7) => { u = clamp(u); const v = u - 1; return 1 + (s + 1) * v * v * v + s * v * v; };
const STD = (c, o = {}) => new THREE.MeshStandardMaterial(Object.assign({ color: c, roughness: .6 }, o));

// ---------- palamut geometrisi: ince uzun, sırtı lacivert, sırtta eğik koyu çizgiler, gümüş karın ----------
function palGeo(cooked = false) {
  const P = [], C = [], push = (a, b, c, ca, cb, cc) => { P.push(...a, ...b, ...c); C.push(...ca, ...cb, ...cc); };
  const cBack = cooked ? [.45, .25, .1] : [.14, .36, .40], cStr = cooked ? [.16, .08, .04] : [.03, .07, .14], cSide = cooked ? [.86, .55, .24] : [.66, .72, .79], cBelly = cooked ? [.92, .72, .42] : [.95, .96, .97], cFin = cooked ? [.25, .14, .08] : [.12, .16, .22];
  const NS = 34, NK = 16, L0 = -1.1, L1 = 1.3;
  const R = u => .03 + .3 * Math.pow(Math.sin(Math.PI * Math.pow(u, .7)), .9);
  const pt = (u, k) => { const x = lerp(L0, L1, u), r = R(u), th = k / NK * Math.PI * 2; return [x, Math.sin(th) * r * 1.05, Math.cos(th) * r * .62]; };
  const col = (p, u) => { const r = R(u), h = p[1] / (r * 1.05 + 1e-4);
    if (h > .2) { return cBack; }
    if (h > -.2) return cSide.map((v, i) => lerp(v, cBack[i], clamp((h + .2) / .4) * .35)); return cBelly; };
  for (let i = 0; i < NS; i++) for (let k = 0; k < NK; k++) {
    const u0 = i / NS, u1 = (i + 1) / NS, a = pt(u0, k), b = pt(u1, k), c = pt(u1, k + 1), d = pt(u0, k + 1);
    push(a, b, c, col(a, u0), col(b, u1), col(c, u1)); push(a, c, d, col(a, u0), col(c, u1), col(d, u0)); }
  const tri = (a, b, c, cl) => push(a, b, c, cl, cl, cl);
  tri([-1.08, 0, 0], [-1.48, .5, 0], [-1.26, 0, 0], cFin); tri([-1.08, 0, 0], [-1.26, 0, 0], [-1.48, -.5, 0], cFin);
  tri([.35, .27, 0], [-.35, .27, 0], [.1, .55, 0], cFin); tri([-.4, .22, 0], [-.62, .18, 0], [-.48, .42, 0], cFin); tri([-.4, -.2, 0], [-.62, -.16, 0], [-.48, -.4, 0], cFin);
  tri([.6, -.08, .18], [.25, -.1, .22], [.12, -.2, .42], cFin); tri([.6, -.08, -.18], [.25, -.1, -.22], [.12, -.2, -.42], cFin);
  for (let i = 0; i < 6; i++) { const x = -.68 - i * .06, r = R((x - L0) / (L1 - L0)) * 1.05; tri([x, r, 0], [x - .05, r, 0], [x - .025, r + .06, 0], cFin); tri([x, -r, 0], [x - .05, -r, 0], [x - .025, -r - .06, 0], cFin); }
  // göz
  const g = new THREE.BufferGeometry(); g.setAttribute("position", new THREE.Float32BufferAttribute(P, 3)); g.setAttribute("color", new THREE.Float32BufferAttribute(C, 3)); g.computeVertexNormals(); return g; }
const PALG = palGeo(), palMat = new THREE.MeshStandardMaterial({ vertexColors: true, metalness: .6, roughness: .28, side: THREE.DoubleSide, envMapIntensity: 1.25 });
const NPAL = 700, PAL = new THREE.InstancedMesh(PALG, palMat, NPAL); PAL.frustumCulled = false; scene.add(PAL);
const PI_ = []; for (let i = 0; i < NPAL; i++) PI_.push({ a: rnd(), b: rnd(), c: rnd(), ph: rnd() * 6.283, sc: .85 + rnd() * .3, sp: .8 + rnd() * .4 });
const eyeMat = new THREE.MeshBasicMaterial({ color: 0x111111 });
function heroPal(cooked = false) { const g = new THREE.Group(); g.add(new THREE.Mesh(cooked ? palGeo(true) : PALG, cooked ? STD(0xffffff, { vertexColors: true, roughness: .45 }) : palMat));
  for (const s of [-1, 1]) { const e = new THREE.Mesh(new THREE.SphereGeometry(.07, 10, 8), eyeMat); e.position.set(1.02, .06, s * .11); g.add(e); } scene.add(g); g.visible = false; return g; }

// ---------- BOĞAZ seti (deniz başlangıçta: x 0, z -500…500; kanal |x| < 45) ----------
const strait = new THREE.Group(); scene.add(strait);
function bank(side) { const g = new THREE.PlaneGeometry(420, 1400, 84, 140); g.rotateX(-Math.PI / 2); const p = g.attributes.position, c = [];
  for (let i = 0; i < p.count; i++) { const x = p.getX(i), z = p.getZ(i); const d = x * side + 210; // kıyıdan uzaklık (0 = kıyı)
    const coast = 45 + 10 * Math.sin(z * .013) + 6 * Math.sin(z * .041 + side);
    const e = d - (coast - 45); const h = e < 0 ? -6 : Math.min(26, e * .5) + 7 * Math.sin(x * .03 + z * .02) * clamp(e / 30) + 3 * Math.sin(z * .09) * clamp(e / 20);
    p.setY(i, h); const k = .9 + .1 * Math.sin(x * .3 + z * .2); c.push(...(h < .6 ? [.72, .66, .52] : h < 10 ? [.3 * k, .46 * k, .22 * k] : [.26 * k, .4 * k, .2 * k])); }
  g.setAttribute("color", new THREE.Float32BufferAttribute(c, 3)); g.computeVertexNormals();
  const m = new THREE.Mesh(g, new THREE.MeshStandardMaterial({ vertexColors: true, roughness: .95, flatShading: true, envMapIntensity: .3 })); m.position.x = side * 255 - side * 0; m.position.x = side * (45 + 210 - 45) + side * 0; return m; }
const bankW = bank(-1), bankE = bank(1); bankW.position.x = -255; bankE.position.x = 255; strait.add(bankW, bankE);
// evler (yalı ve şehir dokusu)
const HOUSE = new THREE.InstancedMesh(new THREE.BoxGeometry(1, 1, 1), STD(0xffffff, { roughness: .8 }), 900); HOUSE.frustumCulled = false; strait.add(HOUSE);
const ROOF = new THREE.InstancedMesh(new THREE.ConeGeometry(.75, .5, 4), STD(0xb5532d, { roughness: .8 }), 900); ROOF.frustumCulled = false; strait.add(ROOF);
{ const col = new THREE.Color(); let n = 0;
  for (let i = 0; i < 900; i++) { const side = i % 2 ? 1 : -1, r = PR[i]; const z = -650 + r[0] * 1300, coast = 45 + 10 * Math.sin(z * .013) + 6 * Math.sin(z * .041 + side), d = 4 + Math.pow(r[1], 1.6) * 110;
    const x = side * (coast + d), y = Math.min(26, d * .5) - 1 + 7 * Math.sin(x * .03 + z * .02) * clamp(d / 30); const w = 6 + r[2] * 7, h = 5 + r[3] * 9;
    dummy.position.set(x, y + h / 2, z); dummy.rotation.set(0, r[2] * .4, 0); dummy.scale.set(w, h, w * .8); dummy.updateMatrix(); HOUSE.setMatrixAt(n, dummy.matrix);
    col.set([0xf4efe6, 0xe9dcc4, 0xf6f1e8, 0xdcc9a8, 0xe7e2da][i % 5]); HOUSE.setColorAt(n, col);
    dummy.position.set(x, y + h + .2, z); dummy.scale.set(w * 1.05, w * .5, w * .85); dummy.rotation.set(0, Math.PI / 4 + r[2] * .4, 0); dummy.updateMatrix(); ROOF.setMatrixAt(n, dummy.matrix); n++; } }
// köprü (z = 0)
const bridge = new THREE.Group(); strait.add(bridge);
{ const stl = STD(0xd9dde0, { roughness: .4, metalness: .5 });
  for (const s of [-1, 1]) { for (const dz of [-3, 3]) { const t = new THREE.Mesh(new THREE.BoxGeometry(2.5, 70, 2.5), stl); t.position.set(s * 58, 35, dz); bridge.add(t); }
    const beam = new THREE.Mesh(new THREE.BoxGeometry(2.5, 3, 8.5), stl); beam.position.set(s * 58, 66, 0); bridge.add(beam); }
  const deck = new THREE.Mesh(new THREE.BoxGeometry(260, 2.4, 9), STD(0x8a8f94, { metalness: .4, roughness: .5 })); deck.position.set(0, 22, 0); bridge.add(deck);
  const cab = new THREE.MeshBasicMaterial({ color: 0x9aa3aa });
  for (const dz of [-3.5, 3.5]) { const P = []; for (let k = 0; k <= 40; k++) { const x = -130 + k * 6.5; const y = Math.abs(x) <= 58 ? 22 + 44 * Math.pow(x / 58, 2) : 66 - (Math.abs(x) - 58) * .55; P.push(new THREE.Vector3(x, Math.max(22, y), dz)); }
    const tube = new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(P), 80, .35, 5), cab); bridge.add(tube);
    for (let k = -54; k <= 54; k += 6) { const y = 22 + 44 * Math.pow(k / 58, 2); const h = new THREE.Mesh(new THREE.BoxGeometry(.2, y - 22, .2), cab); h.position.set(k, 22 + (y - 22) / 2, dz); bridge.add(h); } }
  const LAMP = new THREE.InstancedMesh(new THREE.SphereGeometry(.7, 6, 4), new THREE.MeshBasicMaterial({ color: 0xfff1b0 }), 40); LAMP.frustumCulled = false;
  for (let k = 0; k < 40; k++) { dummy.position.set(-125 + k * 6.4, 24, k % 2 ? 4.6 : -4.6); dummy.scale.setScalar(1); dummy.rotation.set(0, 0, 0); dummy.updateMatrix(); LAMP.setMatrixAt(k, dummy.matrix); } bridge.add(LAMP); bridge.userData.lamp = LAMP; }
// Rumelifeneri (kuzey ağzı, batı yaka)
const light = new THREE.Group(); strait.add(light); light.position.set(-52, 6, -520);
{ const tw = new THREE.Mesh(new THREE.CylinderGeometry(3.2, 4.2, 26, 20), STD(0xf7f5ef, { roughness: .5 })); tw.position.y = 13; light.add(tw);
  for (const y of [7, 17]) { const r = new THREE.Mesh(new THREE.CylinderGeometry(4.25 - y * .03, 4.3 - y * .03, 3, 20), STD(0xc7362c)); r.position.y = y; light.add(r); }
  const lan = new THREE.Mesh(new THREE.CylinderGeometry(2.6, 2.6, 4, 12), new THREE.MeshBasicMaterial({ color: 0xfff3c0 })); lan.position.y = 28; light.add(lan);
  const cap = new THREE.Mesh(new THREE.ConeGeometry(3.4, 3.5, 16), STD(0xc7362c)); cap.position.y = 31.8; light.add(cap);
  const rock = new THREE.Mesh(new THREE.DodecahedronGeometry(12, 1), STD(0x7a7c76, { flatShading: true, roughness: 1 })); rock.scale.y = .5; rock.position.y = -3; light.add(rock);
  const beam = new THREE.Mesh(new THREE.ConeGeometry(14, 120, 24, 1, true), new THREE.MeshBasicMaterial({ color: 0xfff3c0, transparent: true, opacity: .12, depthWrite: false, side: THREE.DoubleSide })); beam.rotation.z = Math.PI / 2; beam.position.set(60, 28, 0); light.add(beam); light.userData.beam = beam; }
// sandallar
const boats = [0x1f3fa8, 0xe3141b, 0x1d6f4a, 0xf2f2f2].map(c => { const b = makeBoat(c); b.scale.setScalar(.45); scene.add(b); return b; });
const GULL = new THREE.InstancedMesh(new THREE.ConeGeometry(.5, 3, 3), new THREE.MeshBasicMaterial({ color: 0xffffff }), 24); GULL.frustumCulled = false; scene.add(GULL);

// ---------- SU ALTI seti (x = 3000) ----------
const UW0 = V(3000, -24, 0);
const uwBedG = new THREE.PlaneGeometry(2400, 2400, 160, 160); uwBedG.rotateX(-Math.PI / 2);
{ const p = uwBedG.attributes.position, c = []; for (let i = 0; i < p.count; i++) { const x = p.getX(i), z = p.getZ(i); p.setY(i, Math.sin(x * .12 + z * .07) * .6 + Math.sin(x * .9) * .08); const k = .9 + .1 * Math.sin(x * 1.7 + z * 1.3); c.push(.62 * k, .58 * k, .46 * k); }
  uwBedG.setAttribute("color", new THREE.Float32BufferAttribute(c, 3)); uwBedG.computeVertexNormals(); }
const uwBed = new THREE.Mesh(uwBedG, new THREE.MeshStandardMaterial({ vertexColors: true, color: 0x8a8070, roughness: 1, envMapIntensity: .1 })); uwBed.position.copy(UW0); uwBed.position.y -= 4; scene.add(uwBed);
const ceil = new THREE.Mesh(new THREE.PlaneGeometry(3000, 3000), new THREE.MeshBasicMaterial({ color: 0x8fdcf0, side: THREE.DoubleSide })); ceil.rotation.x = Math.PI / 2; ceil.position.y = -.35; scene.add(ceil);
const EGGS = pts(1600, 0xffc066, .5, .95), PLK = pts(2400, 0xd8f7ff, .22, .7), SNOWP = pts(700, 0xffffff, 1.6, .9);
const H1 = heroPal(), H2 = heroPal(), H3 = heroPal();

// ---------- TABAKLAR (ızgara + buğulama) ----------
const P_PL = V(4000, 300, 0); const plates = new THREE.Group(); plates.position.copy(P_PL); scene.add(plates);
{ const wood = new THREE.Mesh(new THREE.BoxGeometry(90, 1, 90), STD(0x5a341f, { roughness: .55 })); wood.position.y = -.5; plates.add(wood);
  const wall = new THREE.Mesh(new THREE.PlaneGeometry(220, 130), STD(0x2f2620, { roughness: 1 })); wall.position.set(0, 30, -42); plates.add(wall);
  const plateG = new THREE.LatheGeometry([new THREE.Vector2(0, 0), new THREE.Vector2(5.2, 0), new THREE.Vector2(6.0, .25), new THREE.Vector2(6.4, .45), new THREE.Vector2(6.3, .35), new THREE.Vector2(5.0, .12), new THREE.Vector2(0, .1)], 64);
  const cookedG = palGeo(true), cm = STD(0xd9a066, { vertexColors: true, roughness: .45, envMapIntensity: .3 });
  // ızgara (sol)
  const p1 = new THREE.Mesh(plateG, STD(0xf4f1ea, { roughness: .2 })); p1.position.set(-7, 0, 0); plates.add(p1);
  const f1 = new THREE.Mesh(cookedG, cm); f1.scale.set(2.5, 2.5, 2.5); f1.rotation.set(-Math.PI / 2, 0, .3); f1.position.set(-7, .75, 0); plates.add(f1);
  for (let k = 0; k < 6; k++) { const m = new THREE.Mesh(new THREE.BoxGeometry(.06, .5, .02), STD(0x1a0d06)); m.position.set(-.7 + k * .28, 0, .17); m.rotation.z = .5; f1.add(m); }
  for (let k = 0; k < 3; k++) { const r = new THREE.Mesh(new THREE.TorusGeometry(.7, .12, 6, 20), STD(0xf0e0ff, { roughness: .4 })); r.rotation.x = Math.PI / 2; r.position.set(-4.4 + k * .6, .5, 3 + k * .3); plates.add(r); }
  const lem = new THREE.Mesh(new THREE.SphereGeometry(.9, 20, 10, 0, Math.PI * 2, 0, Math.PI / 2), STD(0xffd21a, { emissive: 0x3a3000 })); lem.rotation.set(Math.PI / 2 + .3, .4, 0); lem.position.set(-3.6, 1.0, -2.6); plates.add(lem);
  for (let k = 0; k < 30; k++) { const a = rnd() * 6.28, r = 2 + rnd() * 3.5; const pr = new THREE.Mesh(new THREE.SphereGeometry(.08, 6, 4), STD(0x3fae35, { emissive: 0x0a2a08 })); pr.position.set(-7 + Math.cos(a) * r, .35, Math.sin(a) * r); plates.add(pr); }
  // buğulama (sağ): derin tabak, domatesli sos
  const b2 = new THREE.Mesh(new THREE.LatheGeometry([new THREE.Vector2(0, 0), new THREE.Vector2(5.2, 0), new THREE.Vector2(6.2, 1.4), new THREE.Vector2(6.5, 1.6), new THREE.Vector2(6.3, 1.5), new THREE.Vector2(5.0, .2), new THREE.Vector2(0, .15)], 64), STD(0x1f4f7a, { roughness: .2, side: THREE.DoubleSide })); b2.position.set(7.5, 0, 0); plates.add(b2);
  const sauce = new THREE.Mesh(new THREE.CircleGeometry(5.4, 48), STD(0xc0331d, { roughness: .2, emissive: 0x2a0500 })); sauce.rotation.x = -Math.PI / 2; sauce.position.set(7.5, 1.0, 0); plates.add(sauce);
  const f2 = new THREE.Mesh(cookedG, cm); f2.scale.set(2.2, 2.2, 2.2); f2.rotation.set(-Math.PI / 2, 0, -.4); f2.position.set(7.5, 1.3, 0); plates.add(f2);
  for (let k = 0; k < 14; k++) { const tm = new THREE.Mesh(new THREE.BoxGeometry(.6, .4, .6), STD(k % 3 ? 0xe0412a : 0x3c9a3a, { roughness: .4 })); const a = PR[k + 70][0] * 6.28, r = 1.5 + PR[k + 70][1] * 3.4; tm.position.set(7.5 + Math.cos(a) * r, 1.2, Math.sin(a) * r); tm.rotation.y = a; plates.add(tm); }
  const lamp = new THREE.PointLight(0xffd29a, 150, 0, 1.6); lamp.position.set(4, 16, 10); plates.add(lamp); const rim = new THREE.PointLight(0x9fd0ff, 60, 0, 1.6); rim.position.set(-8, 7, -10); plates.add(rim); }
plates.visible = false;

// ---------- harita: Ege – Çanakkale – Marmara – Boğaz – Karadeniz ----------
const ROUTE = [[25.4, 38.9], [26.0, 39.7], [26.4, 40.15], [26.9, 40.45], [27.6, 40.7], [28.6, 40.85], [29.05, 41.05], [29.1, 41.25], [29.3, 41.6], [30.4, 42.3], [32.0, 42.8]];
function mapRoute(t, a, o) {
  const c = $("map"); c.style.opacity = a; const g = MP; g.clearRect(0, 0, 1080, 1920); if (a <= 0) return;
  const lon0 = 23.3, lat0 = 44.6, span = 11, k = 1080 / span, py = 250; const X = lo => (lo - lon0) * k, Y = la => py + (lat0 - la) * k * 1.27;
  const gr = g.createLinearGradient(0, 0, 0, 1920); gr.addColorStop(0, "#1f86b8"); gr.addColorStop(1, "#155f88"); g.fillStyle = gr; g.fillRect(0, 0, 1080, 1920);
  // deniz tonları (cevap bölümü): Karadeniz soğuk, Marmara + Ege ılık
  if (o.cold) { g.save(); g.globalAlpha = o.cold; g.fillStyle = "#cfe9fb"; g.fillRect(0, 0, 1080, Y(41.2)); g.fillStyle = "#2fb7a6"; g.fillRect(0, Y(41.0), 1080, 1920); g.restore(); }
  for (const p of DUNYA) { const xs = p.r; if (xs.every(([lo]) => lo < lon0 - 6 || lo > lon0 + span + 6)) continue;
    g.beginPath(); xs.forEach(([lo, la], i) => i ? g.lineTo(X(lo), Y(la)) : g.moveTo(X(lo), Y(la))); g.closePath(); g.fillStyle = p.c === "TUR" ? "#f1ebdc" : "#8d9a9e"; g.fill(); g.strokeStyle = "#0e3550"; g.lineWidth = 1.5; g.stroke(); }
  g.textAlign = "center"; g.shadowColor = "rgba(0,0,0,.5)"; g.shadowBlur = 12; g.fillStyle = "#fff";
  g.font = "64px AN"; g.fillText(EN ? "BLACK SEA" : "KARADENİZ", X(31.8), Y(43.6)); g.fillText(EN ? "AEGEAN" : "EGE", X(24.6), Y(38.3));
  g.font = "46px AN"; g.fillText("MARMARA", X(27.9), Y(40.6) + 70); g.font = "38px AN"; g.fillText(EN ? "BOSPHORUS" : "İSTANBUL BOĞAZI", X(29.05) + 210, Y(41.1) + 8);
  g.font = "34px AN"; g.fillText(EN ? "DARDANELLES" : "ÇANAKKALE", X(26.4) - 130, Y(40.15) + 10);
  if (o.ice) { g.font = "110px AN"; g.fillStyle = "#dff3ff"; g.globalAlpha = o.ice; g.fillText(EN ? "COLD" : "SOĞUK", X(31.3), Y(42.9) + 180); g.fillStyle = "#c9fff5"; g.fillText(EN ? "WARM" : "ILIK", X(25.2), Y(38.9) + 220); g.globalAlpha = 1; }
  g.shadowBlur = 0;
  // rota oku + sürü noktaları
  const P = ROUTE.map(([lo, la]) => [X(lo), Y(la)]); const L = []; let tot = 0; for (let i = 0; i < P.length; i++) { if (i) tot += Math.hypot(P[i][0] - P[i - 1][0], P[i][1] - P[i - 1][1]); L.push(tot); }
  const at = s => { s = clamp(s, 0, tot); for (let i = 1; i < P.length; i++) if (L[i] >= s) { const f = (s - L[i - 1]) / (L[i] - L[i - 1] || 1); return [lerp(P[i - 1][0], P[i][0], f), lerp(P[i - 1][1], P[i][1], f), Math.atan2(P[i][1] - P[i - 1][1], P[i][0] - P[i - 1][0])]; } return [...P[P.length - 1], 0]; };
  for (const r of o.routes || []) { const dir = r.dir, prog = clamp(r.p); if (prog <= 0) continue; const s0 = dir > 0 ? 0 : tot, s1 = dir > 0 ? tot * prog : tot * (1 - prog);
    g.save(); g.strokeStyle = r.col; g.lineWidth = 16; g.lineCap = "round"; g.globalAlpha = .9; g.beginPath(); const n = 80; for (let k = 0; k <= n; k++) { const q = at(lerp(s0, s1, k / n)); k ? g.lineTo(q[0], q[1]) : g.moveTo(q[0], q[1]); } g.stroke();
    const h = at(s1), ang = h[2] + (dir > 0 ? 0 : Math.PI); g.translate(h[0], h[1]); g.rotate(ang); g.fillStyle = r.col; g.beginPath(); g.moveTo(30, 0); g.lineTo(-10, -22); g.lineTo(-10, 22); g.closePath(); g.fill(); g.restore();
    // gümüş balıklar rota boyunca akar
    for (let i = 0; i < 26; i++) { const u = ((i / 26 + t * .12 * (dir > 0 ? 1 : -1)) % 1 + 1) % 1; const s = lerp(s0, s1, u); const q = at(s); const off = Math.sin(i * 2.3) * 14;
      g.save(); g.translate(q[0] + Math.cos(q[2] + 1.57) * off, q[1] + Math.sin(q[2] + 1.57) * off); g.rotate(q[2] + (dir > 0 ? 0 : Math.PI)); g.fillStyle = "#e9f1f8"; g.beginPath(); g.ellipse(0, 0, 13, 4.5, 0, 0, 7); g.fill(); g.beginPath(); g.moveTo(-12, 0); g.lineTo(-19, -5); g.lineTo(-19, 5); g.closePath(); g.fill(); g.restore(); } }
  for (const [lo, la, t0] of o.pins || []) { const e = sm((t - t0) / .3); if (e <= 0) continue; g.globalAlpha = e; g.fillStyle = "#e3141b"; g.beginPath(); g.arc(X(lo), Y(la), 15, 0, 7); g.fill();
    const rr = 18 + 40 * (((t * 1.1 + t0) % 1) + 1) % 1; g.strokeStyle = `rgba(255,213,74,${1 - (rr - 18) / 40})`; g.lineWidth = 5; g.beginPath(); g.arc(X(lo), Y(la), rr, 0, 7); g.stroke(); g.globalAlpha = 1; }
  if (o.date) { g.globalAlpha = sm(o.date[1] / .3); g.textAlign = "center"; g.font = "150px AN"; g.fillStyle = o.date[2] || "#ffd54a"; g.shadowColor = "rgba(0,0,0,.55)"; g.shadowBlur = 24; g.fillText(o.date[0], 540, 1150); g.shadowBlur = 0; g.globalAlpha = 1; }
  if (o.note) { g.globalAlpha = o.note[1] * .85; g.textAlign = "right"; g.font = "30px PS"; g.fillStyle = "#ffffff"; g.fillText(o.note[0], 1040, 1880); g.globalAlpha = 1; }
  g.textAlign = "left";
}

// ================= çekimler =================
const K = (o) => base(Object.assign({ tuna: "hide", ham: "hide", mood: "day", xray: 1, set: "strait" }, o));
const UWc = (dx, dy, dz, tx, ty, tz, fov = 50) => camSet(UW0.clone().add(V(dx, dy, dz)), UW0.clone().add(V(tx, ty, tz)), fov);
const big = (txt, a, y = 380, col = "#ffd54a", size = 150) => { if (a <= 0) return; LN.save(); LN.globalAlpha = a; LN.textAlign = "center"; LN.font = `${size}px AN`; LN.fillStyle = col; LN.shadowColor = "rgba(0,0,0,.55)"; LN.shadowBlur = 30; LN.fillText(txt, 540, y); LN.restore(); LN.textAlign = "left"; };
const S5 = {
  hook: (lt, d) => { const u = sm(lt / d); camSet(V(lerp(30, 10, u), lerp(70, 58, u), lerp(-170, -110, u)), V(0, -2, lerp(-40, 10, u)), 52); return K({ school: "strait", xray: .5 }); },
  names: (lt, d) => { const u = sm(lt / d); camSet(V(-24, 30, lerp(-150, -130, u)), V(0, -4, -80), 50); return K({ school: "strait", xray: .5 }); },
  whyq: (lt, d) => { const u = sm(lt / d); camSet(V(lerp(60, 80, u), lerp(150, 190, u), -260), V(0, 0, -40), 50); return K({ school: "strait", xray: .55 }); },
  step: (lt, d) => { const u = sm(lt / d); camSet(V(lerp(80, 100, u), 210, lerp(-300, -340, u)), V(0, 0, -60), 50); return K({ school: "strait", xray: .55 }); },
  cta: (lt, d) => { const u = sm(lt / d); camSet(V(lerp(-40, -60, u), 120, lerp(-200, -240, u)), V(0, 10, -20), 52); return K({ school: "strait", xray: .55, cta: lt, ctaD: d }); },
  this: (lt, d) => { UWc(lerp(0, 1, lt / d), 2.2, 15, 0, 2.2, 0, 48); return K({ set: "uw", heroes: 1, hn: 3, hgrow: 1 }); },
  sizes: (lt, d) => { UWc(0, 2.2, 15, 0, 2.2, 0, 48); return K({ set: "uw", heroes: 1, hn: 3, hgrow: lt / (d * .85), hstep: 1 }); },
  same: (lt, d) => { UWc(0, 2.2, 15, 0, 2.2, 0, 48); return K({ set: "uw", heroes: 1, hn: 3, hgrow: 1, same: lt }); },
  byz: (lt, d) => { const u = sm(lt / d); UWc(lerp(0, 3, u), 2.4, lerp(15, 13, u), 0, 2.2, 0, 48); return K({ set: "uw", heroes: 1, hn: 3, hgrow: 1 }); },
  spring: (lt) => { camSet(V(0, 300, 1), V(0, 0, 0)); return K({ set: "map", rt: { routes: [], pins: [[25.4, 38.9, .2]] }, maplt: lt }); },
  up: (lt, d) => { camSet(V(0, 300, 1), V(0, 0, 0)); return K({ set: "map", rt: { routes: [{ dir: 1, p: lt / (d * .9), col: "#2aa8ff" }], pins: [[25.4, 38.9, -9], [32.0, 42.8, d * .85]] }, maplt: lt + 1 }); },
  spawn: (lt, d) => { const u = sm(lt / d); UWc(lerp(-4, 2, u), 3, 16, 0, 4, 0, 52); return K({ set: "uw", eggs: lt, school: "uw", n: 120, date: [EN ? "MAY–JULY" : "MAYIS–TEMMUZ", lt] }); },
  grow: (lt, d) => { const u = sm(lt / d); UWc(lerp(2, -2, u), 4, 18, 0, 4, 0, 52); return K({ set: "uw", eggs: 9, plk: 1, fry: u }); },
  like: (lt, d) => { const u = sm(lt / d); UWc(lerp(-6, 6, u), 3.5, 16, 0, 4, 0, 54); return K({ set: "uw", school: "uw", n: 260, plk: 1, chip: ["like", fadeIO(lt, d)] }); },
  autumn: (lt, d) => { const u = sm(lt / d); camSet(V(lerp(40, 25, u), 70, -700), V(-40, 10, -520), 50); return K({ gulls: 1, boats: 1 }); },
  gather: (lt, d) => { const u = sm(lt / d); UWc(0, 6 + u * 4, 30 + u * 10, 0, 5, 0, 56); return K({ set: "uw", school: "ball", n: 600, date: [EN ? "LATE SEPT" : "EYLÜL SONU", lt] }); },
  rumeli: (lt, d) => { const u = sm(lt / d); camSet(V(lerp(25, 10, u), 42, lerp(-610, -590, u)), V(-40, 8, -510), 50); return K({ school: "entry", xray: .5, boats: 1, gulls: 1 }); },
  peak: (lt, d) => { camSet(V(0, 300, 1), V(0, 0, 0)); return K({ set: "map", rt: { routes: [{ dir: -1, p: lt / (d * .9), col: "#ff4d4d" }], date: [EN ? "NOV–DEC" : "KASIM–ARALIK", lt] }, maplt: lt }); },
  istanbul: (lt, d) => { const u = sm(lt / d); camSet(V(lerp(70, 40, u), lerp(40, 34, u), lerp(-130, -60, u)), V(0, 22, 0), 52); return K({ mood: "day", school: "strait", xray: .5, boats: 1, lamps: 1 }); },
  whyq2: (lt, d) => { const u = sm(lt / d); camSet(V(lerp(90, 110, u), 230, -320), V(0, 0, -60), 50); return K({ school: "strait", xray: .55 }); },
  answer: (lt, d) => { camSet(V(0, 300, 1), V(0, 0, 0)); return K({ set: "map", rt: { routes: [{ dir: 1, p: lt / (d * .4), col: "#2aa8ff" }, { dir: -1, p: (lt - d * .45) / (d * .4), col: "#ff4d4d" }] }, maplt: lt }); },
  cold: (lt, d) => { camSet(V(0, 300, 1), V(0, 0, 0)); return K({ set: "map", rt: { routes: [{ dir: -1, p: 1, col: "#ff4d4d" }], cold: sm(lt / .8), ice: sm((lt - .6) / .5) }, maplt: lt + 5, snow: 1 }); },
  comment: (lt, d) => { const u = sm(lt / d), a = .3 + u * .35; const C0 = P_PL.clone().add(V(0, .5, 0)); camSet(C0.clone().add(V(Math.cos(a) * 19, lerp(26, 23, u), Math.sin(a) * 19)), C0, 50); return K({ set: "plates", chip: ["comment", fadeIO(lt, d + 1.2)] }); },
  comment2: (lt, d) => { const a = .65; const C0 = P_PL.clone().add(V(0, .5, 0)); camSet(C0.clone().add(V(Math.cos(a) * 19, 23, Math.sin(a) * 19)), C0, 50); return K({ set: "plates", chip: ["comment", fadeIO(lt + 1.2, d + 1.2)] }); },
  loop: (lt, d) => { const u = sm(lt / d); camSet(V(lerp(50, 30, u), lerp(80, 70, u), lerp(-230, -170, u)), V(0, -2, lerp(-70, -40, u)), 52); return K({ school: "strait", xray: .5 }); },
};
for (const k in S5) S[k] = S5[k];
CHIPS.like = "<i>❤</i> İşine yaradıysa beğen"; CHIPS.comment = "<i>💬</i> Lüferi nerede yedin?";

function apply2(st, T) {
  placeHamsi({ ham: "hide" }, T);
  [predator, plank, bigH, harbor, kulac, brail, crates, pblock, sCone, RINGS, pline, LEADS].forEach(o => { if (o && o.visible !== undefined) o.visible = false; }); crew.forEach(o => o.visible = false); pulses.forEach(o => o.visible = false);
  const set = st.set; strait.visible = set === "strait"; if (set === "uw") { sea.visible = false; bed.visible = false; abyss.visible = false; sky.visible = false; scene.background = new THREE.Color(0x2f9cc4); } else { sea.visible = true; sky.visible = true; scene.background = null; } plates.visible = set === "plates"; uwBed.visible = set === "uw";
  const under = camera.position.y < 0; ceil.visible = under; if (under) { ceil.position.set(camera.position.x, -.35, camera.position.z); scene.fog.color.set(0x2f9cc4); scene.fog.density = .045; renderer.toneMappingExposure = 1.0; }
  if (set === "plates") { scene.fog.density = 0; renderer.toneMappingExposure = 1.05; }
  if (set === "strait") { scene.fog.density = .0012; bed.visible = false; renderer.toneMappingExposure = .92; }
  [EGGS, PLK, SNOWP].forEach(p => p.visible = false); [H1, H2, H3].forEach(h => h.visible = false);
  bridge.userData.lamp.material.color.set(st.lamps ? 0xfff1b0 : 0xcfd3d6); light.userData.beam.visible = !!st.gulls;
  // sandallar ve martılar
  boats.forEach((b, i) => putBoat(b, st.boats ? { p: V([-22, 18, -10, 25][i], 0, [-560, -470, -80, 30][i] + (T * 3 + i * 20) % 40), h: [.3, -2.6, .1, 3][i], run: true } : null, T + i));
  GULL.visible = !!st.gulls; if (GULL.visible) { for (let i = 0; i < 24; i++) { const r = PR[i + 300], a = T * (.4 + r[0] * .3) + r[1] * 6.28; dummy.position.set(-40 + Math.cos(a) * (20 + r[2] * 30), 30 + r[3] * 15 + Math.sin(T * 3 + i) * 1.5, -560 + Math.sin(a) * (20 + r[2] * 30)); dummy.rotation.set(Math.PI / 2, 0, -a); dummy.scale.setScalar(1.2 + Math.sin(T * 8 + i) * .3); dummy.updateMatrix(); GULL.setMatrixAt(i, dummy.matrix); } GULL.instanceMatrix.needsUpdate = true; }
  // palamut sürüleri
  let n = 0; const put = (x, y, z, ang, pitch, sc, roll = 0) => { if (n >= NPAL) return; dummy.position.set(x, y, z); dummy.rotation.set(roll, ang, pitch); dummy.scale.setScalar(sc); dummy.updateMatrix(); PAL.setMatrixAt(n++, dummy.matrix); };
  const sch = st.school;
  if (sch === "strait" || sch === "entry") { const N = 520; for (let i = 0; i < N; i++) { const f = PI_[i], L = 900, z0 = sch === "entry" ? -720 : -520;
      const z = z0 + ((((f.a * L + T * 14 * f.sp * (st.sdir || 1)) % L) + L) % L), x = (f.b - .5) * 50 + Math.sin(z * .02 + f.ph) * 4, y = -1.6 - f.c * 5;
      if (sch === "entry" && z > -380) continue; put(x, y, z, (st.sdir < 0 ? Math.PI / 2 : -Math.PI / 2) + Math.sin(T * 2 + f.ph) * .08, 0, 3.6 * f.sc, Math.sin(T * 9 + f.ph) * .1); } }
  if (sch === "uw") { const N = st.n || 200; for (let i = 0; i < N; i++) { const f = PI_[i]; const x = -40 + ((f.a * 80 + T * 4 * f.sp) % 80), y = 1.5 + f.c * 8, z = (f.b - .5) * 12 + Math.sin(T + f.ph) * .6;
      put(UW0.x + x, UW0.y + y, UW0.z + z, Math.sin(T * 1.5 + f.ph) * .06, 0, .9 * f.sc, Math.sin(T * 9 + f.ph) * .12); } }
  if (sch === "ball") { const N = st.n || 600; for (let i = 0; i < N; i++) { const f = PI_[i]; const R = 4 + f.a * 11, an = f.b * 6.283 + T * (1.1 - R / 30) * f.sp, y = 1 + f.c * 12;
      put(UW0.x + Math.cos(an) * R, UW0.y + y, UW0.z + Math.sin(an) * R, -an, 0, .85 * f.sc, Math.sin(T * 9 + f.ph) * .1); } }
  if (st.fry != null) { for (let i = 0; i < 260; i++) { const f = PI_[i]; const x = (f.a - .5) * 30 + Math.sin(T * .8 + f.ph) * 1.5, y = 2 + f.c * 7, z = (f.b - .5) * 16;
      put(UW0.x + x, UW0.y + y, UW0.z + z, Math.sin(T + f.ph) * 1.2, 0, (.15 + .5 * st.fry) * f.sc, Math.sin(T * 12 + f.ph) * .15); } }
  for (let i = n; i < NPAL; i++) { dummy.scale.setScalar(0); dummy.updateMatrix(); PAL.setMatrixAt(i, dummy.matrix); } PAL.instanceMatrix.needsUpdate = true; PAL.visible = n > 0;
  // üç büyüklük (çingene palamudu – palamut – torik)
  if (st.heroes) { const sizes = [.9, 1.5, 2.3], xs = [-3.6, -.2, 4.2], ys = [3.4, 1.9, .2];
    [H1, H2, H3].forEach((h, i) => { const g = st.hstep ? clamp(st.hgrow * 3 - i) : 1; if (g <= 0) return; h.visible = true; const s = sizes[i] * (st.hstep ? backE(g, 2) : 1);
      h.position.set(UW0.x + xs[i] * 0 + (i - 1) * 0, UW0.y + 1.2 + i * 1.6 + Math.sin(T * 1.3 + i) * .08, UW0.z); h.position.x = UW0.x - sizes[i] * .1; h.position.y = UW0.y + [5.0, 2.6, -.4][i] + Math.sin(T * 1.3 + i) * .08;
      h.rotation.set(Math.sin(T * 6 + i) * .05, Math.sin(T * 1.1 + i) * .12, Math.sin(T * 1.7 + i) * .03); h.scale.setScalar(s); }); }
  if (st.same != null) big(EN ? "SAME FISH" : "AYNI BALIK", sm(st.same / .3), 330, "#ffd54a", 130);
  // yumurtalar ve plankton
  if (st.eggs != null) { EGGS.visible = true; const p = EGGS.geometry.attributes.position; for (let i = 0; i < 1600; i++) { const r = PR[i + 1000], k = clamp((st.eggs - r[0] * 2) / .6);
      p.setXYZ(i, UW0.x + (r[1] - .5) * 40, UW0.y + 2 + r[2] * 10 + Math.sin(T * .8 + i) * .2 + (1 - k) * -3, UW0.z + (r[3] - .5) * 20); } p.needsUpdate = true; EGGS.material.opacity = .95 * (st.fry != null ? 1 - st.fry * .9 : 1); EGGS.material.size = .5; }
  if (st.plk) { PLK.visible = true; const p = PLK.geometry.attributes.position; for (let i = 0; i < 2400; i++) { const r = PR[i + 3000]; p.setXYZ(i, UW0.x + (r[0] - .5) * 60 + Math.sin(T * .3 + i) * .4, UW0.y + r[1] * 14, UW0.z + (r[2] - .5) * 30); } p.needsUpdate = true; }
  // harita
  if (st.set === "map") mapRoute(st.maplt, sm(st.maplt / .3), st.rt);
  if (st.date && st.set !== "map") big(st.date[0], sm(st.date[1] / .3), 380);
  if (st.snow) { }
}
const _applyBase = apply; apply = (st, T) => { _applyBase(st, T); apply2(st, T); };

// ================= LÜFER ekleri =================
// low-poly ağaçlar (kıyılarda)
const TREE = new THREE.InstancedMesh(new THREE.IcosahedronGeometry(1, 0), new THREE.MeshStandardMaterial({ color: 0x3f8a3a, flatShading: true, roughness: .9 }), 700); TREE.frustumCulled = false; strait.add(TREE);
{ const col = new THREE.Color(); for (let i = 0; i < 700; i++) { const side = i % 2 ? 1 : -1, r = PR[i + 1500]; const z = -650 + r[0] * 1300, coast = 45 + 10 * Math.sin(z * .013) + 6 * Math.sin(z * .041 + side), d = 20 + Math.pow(r[1], 1.3) * 150;
    const x = side * (coast + d), y = Math.min(26, d * .5) + 7 * Math.sin(x * .03 + z * .02) * clamp(d / 30); const sc = 3 + r[2] * 4;
    dummy.position.set(x, y + sc * .9, z); dummy.rotation.set(r[3], r[2] * 3, 0); dummy.scale.set(sc, sc * 1.4, sc); dummy.updateMatrix(); TREE.setMatrixAt(i, dummy.matrix); col.setHSL(.28 + r[3] * .06, .5, .3 + r[2] * .12); TREE.setColorAt(i, col); } }
// en dar yer: iki hisar (low-poly)
const coastAt = (z, side) => 45 + 10 * Math.sin(z * .013) + 6 * Math.sin(z * .041 + side);
const ZN = -121; const hisar = new THREE.Group(); strait.add(hisar);
{ const st = new THREE.MeshStandardMaterial({ color: 0xcfc4ad, flatShading: true, roughness: .9 }), rf = new THREE.MeshStandardMaterial({ color: 0x5a6470, flatShading: true });
  for (const side of [-1, 1]) { const x = side * (coastAt(ZN, side) + 10);
    for (const [dx, dz, r, h] of [[0, 0, 5, 22], [side * 12, -14, 4, 16], [side * 10, 14, 4, 18]]) { const t = new THREE.Mesh(new THREE.CylinderGeometry(r, r * 1.1, h, 8), st); t.position.set(x + dx, h / 2 + 2, ZN + dz); hisar.add(t);
      const c = new THREE.Mesh(new THREE.ConeGeometry(r * 1.15, r * 1.3, 8), rf); c.position.set(x + dx, h + 2 + r * .65, ZN + dz); hisar.add(c); }
    const wall = new THREE.Mesh(new THREE.BoxGeometry(3, 8, 30), st); wall.position.set(x + side * 6, 6, ZN); hisar.add(wall); } }
// deniz dibi alıcısı + sinyal halkaları
const RX = new THREE.Group(); scene.add(RX); RX.position.copy(UW0).add(V(5, -3.9, -1));
{ const base = new THREE.Mesh(new THREE.BoxGeometry(2.4, .7, 2.4), new THREE.MeshStandardMaterial({ color: 0x6d6f6a, flatShading: true })); base.position.y = .35; RX.add(base);
  const body = new THREE.Mesh(new THREE.CylinderGeometry(.38, .38, 2.6, 10), new THREE.MeshStandardMaterial({ color: 0xffc21a, roughness: .4, metalness: .2 })); body.position.y = 2; RX.add(body);
  const cap = new THREE.Mesh(new THREE.CylinderGeometry(.42, .42, .4, 10), new THREE.MeshStandardMaterial({ color: 0x222628 })); cap.position.y = 3.4; RX.add(cap);
  const led = new THREE.Mesh(new THREE.SphereGeometry(.13, 8, 6), new THREE.MeshBasicMaterial({ color: 0x4dff9a })); led.position.set(0, 3.1, .4); RX.add(led); RX.userData.led = led;
  const rope = new THREE.Mesh(new THREE.CylinderGeometry(.04, .04, 7, 4), new THREE.MeshStandardMaterial({ color: 0x2a2d30 })); rope.position.y = 7; RX.add(rope);
  const fl = new THREE.Mesh(new THREE.IcosahedronGeometry(.7, 0), new THREE.MeshStandardMaterial({ color: 0xff6a00, flatShading: true })); fl.position.y = 10.7; RX.add(fl); }
RX.visible = false;
const RINGS2 = [0, 1, 2].map(() => { const m = new THREE.Mesh(new THREE.RingGeometry(.9, 1, 64), new THREE.MeshBasicMaterial({ color: 0x6affc4, transparent: true, depthWrite: false, side: THREE.DoubleSide })); m.visible = false; scene.add(m); return m; });
const STATIONS = [[25.3, 40.0], [25.7, 40.3], [25.0, 39.6], [26.0, 39.9], [26.4, 40.55], [26.75, 40.6], [26.25, 40.05], [26.42, 40.2], [26.6, 40.36], [27.2, 40.45], [27.9, 40.4], [28.6, 40.45], [29.0, 40.5],
  [27.5, 40.85], [28.2, 40.95], [28.8, 40.95], [29.0, 41.03], [29.05, 41.12], [29.08, 41.2], [30.2, 41.2], [29.6, 41.22], [29.1, 41.3], [28.6, 41.45], [28.2, 41.65], [27.98, 41.85]];
const lbl3 = (p, txt, a, size = 60, col = "#fff") => { if (a <= 0) return; const [x, y, z] = proj(p); if (z > 1) return; LN.save(); LN.globalAlpha = a; LN.textAlign = "center"; LN.font = `${size}px AN`; LN.fillStyle = col; LN.shadowColor = "rgba(0,0,0,.6)"; LN.shadowBlur = 14; LN.fillText(txt, x, y); LN.restore(); LN.textAlign = "left"; };
const MAPC = () => camSet(V(0, 300, 1), V(0, 0, 0));
const S6 = {
  hook: S5.hook,
  names: (lt, d) => { const u = sm(lt / d); UWc(lerp(-.5, .5, u), 2.4, 16, 0, 2.4, 0, 48); return K({ set: "uw", two: 1, grow: 1, plk: 1 }); },
  whyq: S5.whyq, step: S5.step, cta: S5.cta,
  sizes: (lt, d) => { UWc(0, 2.4, 16, 0, 2.4, 0, 48); return K({ set: "uw", two: 1, grow: clamp(lt / (d * .7)), labs: 1, plk: 1 }); },
  spring: S5.spring,
  up: (lt, d) => { MAPC(); return K({ set: "map", rt: { routes: [{ dir: 1, p: .1 + .45 * lt / d, col: "#2aa8ff" }], pins: [[25.4, 38.9, -9]] }, maplt: lt + 1 }); },
  strait: (lt, d) => { const u = sm(lt / d); camSet(V(lerp(70, 50, u), lerp(70, 60, u), lerp(60, 0, u)), V(0, 0, lerp(-60, -110, u)), 52); return K({ school: "strait", sdir: -1, xray: .5 }); },
  narrow: (lt, d) => { const u = sm(lt / d); camSet(V(lerp(10, 0, u), lerp(150, 140, u), ZN + 95), V(0, 0, ZN - 5), 50); return K({ school: "strait", sdir: -1, xray: .5, span: sm((lt - .3) / .5), bigT: ["31 KM", sm(lt / .3), "#ffffff", 110] }); },
  out: (lt, d) => { const u = sm(lt / d); camSet(V(lerp(25, 10, u), 42, lerp(-610, -590, u)), V(-40, 8, -510), 50); return K({ school: "strait", sdir: -1, xray: .5, boats: 1, gulls: 1 }); },
  there: (lt, d) => { const u = sm(lt / d); UWc(lerp(-6, 6, u), 4, 22, 0, 4, 0, 52); return K({ set: "uw", school: "uw", n: 260, plk: 1 }); },
  spawn: (lt, d) => { const u = sm(lt / d); UWc(lerp(-4, 2, u), 3, 16, 0, 4, 0, 52); return K({ set: "uw", eggs: lt, school: "uw", n: 120, date: ["MAYIS – AĞUSTOS", lt] }); },
  peak: (lt, d) => { const u = sm(lt / d); UWc(lerp(2, 4, u), 3, 15, 0, 4, 0, 52); return K({ set: "uw", eggs: 9, school: "uw", n: 160, date: ["TEMMUZ", lt] }); },
  like: S5.like, autumn: S5.autumn,
  cold: (lt, d) => { MAPC(); return K({ set: "map", rt: { routes: [], cold: sm(lt / .8) }, maplt: lt + 5 }); },
  back: (lt, d) => { MAPC(); return K({ set: "map", rt: { routes: [{ dir: -1, p: lt / (d * .9), col: "#ff4d4d" }], cold: 1 }, maplt: lt + 5 }); },
  down: (lt, d) => { const u = sm(lt / d); camSet(V(lerp(-70, -50, u), lerp(70, 60, u), lerp(-60, 0, u)), V(0, 0, lerp(-160, -100, u)), 52); return K({ school: "strait", sdir: 1, xray: .5 }); },
  secret: (lt, d) => { const u = sm(lt / d); UWc(lerp(-4, 2, u), lerp(1, -1, u), lerp(20, 15, u), 4, -1.6, -1, 50); return K({ set: "uw", rx: sm(lt / .6), ping: lt, plk: 1 }); },
  stations: (lt, d) => { MAPC(); const n = Math.min(25, Math.floor(clamp(lt / (d * .8)) * 25.99)); return K({ set: "map", rt: { routes: [{ dir: 1, p: 1, col: "rgba(42,168,255,.45)" }], pins: STATIONS.slice(0, n).map((p, i) => [p[0], p[1], i * d * .8 / 25]), date: [`${n} ALICI`, lt, "#ffd54a"], note: ["noktalar temsili", sm(lt / .3)] }, maplt: lt + 5 }); },
  aim: (lt, d) => { const u = sm(lt / d); UWc(lerp(-6, 4, u), 1.5, 24, 3, 0, 0, 52); return K({ set: "uw", rx: 1, ping: lt, school: "uw", n: 220, plk: 1 }); },
  answer: S5.answer,
  south: (lt, d) => { MAPC(); return K({ set: "map", rt: { routes: [{ dir: -1, p: lt / (d * .9), col: "#ff4d4d" }], cold: 1 }, maplt: lt + 5 }); },
  each: S5.loop, comment: S5.comment, comment2: S5.comment2,
};
for (const k in S6) S[k] = S6[k];
const _apply2 = apply; apply = (st, T) => { _apply2(st, T);
  // iki boy: çinekop (küçük) → lüfer (büyük)
  if (st.two) { [H1, H2, H3].forEach(h => h.visible = false); const g = st.grow ?? 1;
    const P = [[H1, .95, 5.2, "ÇİNEKOP", 0], [H3, 2.3, -.6, "LÜFER", 1]]; for (const [h, sz, y, nm, i] of P) { const k = i ? backE(clamp(g * 1.6 - .5), 2) : 1; if (k <= 0) continue; h.visible = true;
      h.position.set(UW0.x, UW0.y + y + Math.sin(T * 1.3 + i) * .08, UW0.z); h.rotation.set(Math.sin(T * 6 + i) * .05, Math.sin(T * 1.1 + i) * .12, 0); h.scale.setScalar(sz * k);
      if (st.labs) lbl3(h.position.clone().add(V(0, i ? 2.0 : 1.3, 0)), nm, i ? sm((g - .5) / .3) : sm(g / .2), 72, i ? "#ffd54a" : "#7fd3ff"); } }
  // en dar yer ölçüsü
  if (st.span) { const a = V(-coastAt(ZN, -1), 2, ZN), b = V(coastAt(ZN, 1), 2, ZN); const [x1, y1] = proj(a), [x2, y2] = proj(b), k = st.span;
    LN.save(); LN.globalAlpha = k; LN.strokeStyle = "#ffd54a"; LN.lineWidth = 8; LN.beginPath(); LN.moveTo(x1, y1); LN.lineTo(lerp(x1, x2, k), lerp(y1, y2, k)); LN.stroke();
    for (const [x, y] of [[x1, y1], [x2, y2]]) { LN.beginPath(); LN.moveTo(x, y - 26); LN.lineTo(x, y + 26); LN.stroke(); } LN.restore();
    lbl3(a.clone().lerp(b, .5).add(V(0, 14, 0)), "698 M", k, 120, "#ffd54a"); lbl3(a.clone().lerp(b, .5).add(V(0, 4, 0)), "EN DAR YER", k, 54, "#ffffff"); }
  // alıcı + sinyal
  RX.visible = !!st.rx && st.set === "uw"; if (RX.visible) { RX.scale.setScalar(backE(st.rx, 1.6)); RX.userData.led.visible = (T * 2) % 1 < .5; }
  RINGS2.forEach((r, i) => { r.visible = RX.visible && st.ping != null; if (!r.visible) return; const k = ((st.ping * .7 + i / 3) % 1); r.position.copy(RX.position).add(V(0, 3.2, 0)); r.lookAt(camera.position); r.scale.setScalar(1 + k * 9); r.material.opacity = (1 - k) * .8; });
  // 25 nokta sayacı + not
  if (st.cnt) { big(`${st.cnt[0]} ALICI`, st.cnt[1], 380, "#ffd54a", 150); LN.save(); LN.globalAlpha = st.cnt[1] * .8; LN.font = "30px PS"; LN.textAlign = "right"; LN.fillStyle = "#fff"; LN.fillText("noktalar temsili", 1040, 1180); LN.restore(); LN.textAlign = "left"; }
  if (st.bigT) big(st.bigT[0], st.bigT[1], 380, st.bigT[2] || "#ffd54a", st.bigT[3] || 130);
};

// ================= LOW-POLY İZOMETRİK İSTANBUL ADACIĞI (giriş + döngü) =================
const ISO0 = V(-6000, 0, 0); const iso = new THREE.Group(); iso.position.copy(ISO0); scene.add(iso); iso.visible = false;
const HR = 2.6, HS = 2.75, chX = z => 3.5 * Math.sin(z * .06);
const TILES = [];
for (let r = -15; r <= 15; r++) for (let c = -6; c <= 6; c++) { const x = c * Math.sqrt(3) * HS + (r & 1 ? Math.sqrt(3) / 2 * HS : 0), z = r * 1.5 * HS;
  const dx = Math.abs(x - chX(z)); const edge = Math.hypot(x / 21, z / 44); if (edge > 1) continue; const water = dx < 6.5;
  const n = PR[(r + 20) * 31 + c + 10]; TILES.push({ x, z, water, d: dx, h: water ? .6 : 1.6 + Math.min(3, Math.floor((dx - 6.5) / 5 + n[0] * 1.5)) * 1.1, n, dist: Math.hypot(x, z) }); }
const TLAND = new THREE.InstancedMesh(new THREE.CylinderGeometry(HR, HR, 1, 6), new THREE.MeshStandardMaterial({ flatShading: true, roughness: .85, envMapIntensity: .2 }), TILES.length); TLAND.frustumCulled = false; iso.add(TLAND);
const TWAT = new THREE.InstancedMesh(new THREE.CylinderGeometry(HR, HR, 1, 6), new THREE.MeshStandardMaterial({ flatShading: true, roughness: .25, metalness: 0, envMapIntensity: .3, transparent: true, opacity: .5, depthWrite: false }), TILES.length); TWAT.frustumCulled = false; iso.add(TWAT);
const HOUSES = [], TREES = [];
TILES.forEach((t, i) => { if (t.water) return; const near = t.d < 13; if (near && t.n[1] < .7) HOUSES.push({ t, w: 1.8 + t.n[2] * 1.2, h: 1.6 + t.n[3] * 2.4, col: [0xf6f1e8, 0xffe7c2, 0xf3d9c9, 0xe8eef2][i % 4], roof: [0xe86a3a, 0xc7362c, 0xf09a3e][i % 3] });
  else if (t.n[1] < .85) TREES.push({ t, s: 1.2 + t.n[2] }); });
const HB = new THREE.InstancedMesh(new THREE.BoxGeometry(1, 1, 1), new THREE.MeshStandardMaterial({ flatShading: true, roughness: .8, envMapIntensity: .2 }), HOUSES.length); HB.frustumCulled = false; iso.add(HB);
const HRF = new THREE.InstancedMesh(new THREE.ConeGeometry(.78, .7, 4), new THREE.MeshStandardMaterial({ flatShading: true, roughness: .8, envMapIntensity: .2 }), HOUSES.length); HRF.frustumCulled = false; iso.add(HRF);
const TR = new THREE.InstancedMesh(new THREE.ConeGeometry(1, 2.6, 6), new THREE.MeshStandardMaterial({ flatShading: true, color: 0x2f8a3e, roughness: .9, envMapIntensity: .2 }), TREES.length); TR.frustumCulled = false; iso.add(TR);
// köprü
const isoBr = new THREE.Group(); iso.add(isoBr);
{ const m = new THREE.MeshStandardMaterial({ color: 0x4a5562, flatShading: true, envMapIntensity: .2 }), cm = new THREE.MeshBasicMaterial({ color: 0xe3141b });
  for (const s of [-1, 1]) { const t = new THREE.Mesh(new THREE.BoxGeometry(1.2, 14, 1.2), m); t.position.set(chX(0) + s * 9, 9, 0); isoBr.add(t); }
  const deck = new THREE.Mesh(new THREE.BoxGeometry(26, .9, 2.4), new THREE.MeshStandardMaterial({ color: 0x2f3842, flatShading: true, envMapIntensity: .2 })); deck.position.set(chX(0), 6, 0); isoBr.add(deck);
  const P = []; for (let k = 0; k <= 20; k++) { const x = -13 + k * 1.3; P.push(new THREE.Vector3(chX(0) + x, Math.abs(x) <= 9 ? 6 + 9.5 * Math.pow(x / 9, 2) : 15.5 - (Math.abs(x) - 9) * 2.2, 0)); }
  for (const dz of [-1, 1]) { const tb = new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(P.map(p => p.clone().add(V(0, 0, dz)))), 40, .22, 5), cm); isoBr.add(tb); } }
// köşeli lüferler
const LPM = new THREE.MeshStandardMaterial({ vertexColors: true, flatShading: true, metalness: .3, roughness: .35, envMapIntensity: .6, emissive: 0x6a8a95 });
const NLP = 90, LPF = new THREE.InstancedMesh(PALG, LPM, NLP); LPF.frustumCulled = false; iso.add(LPF);
const SPLI = pts(300, 0xffffff, .5, .9);
const ISOBG = (() => { const c = document.createElement("canvas"); c.width = 8; c.height = 512; const g = c.getContext("2d"); const gr = g.createLinearGradient(0, 0, 0, 512);
  gr.addColorStop(0, "#0d2b4a"); gr.addColorStop(.6, "#1b5a7a"); gr.addColorStop(1, "#2d7d8f"); g.fillStyle = gr; g.fillRect(0, 0, 8, 512); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t; })();
function isoCam(ang, dist, ty = 0, fov = 15) { const d = V(Math.cos(ang), .95, Math.sin(ang)).normalize(); camSet(ISO0.clone().add(V(0, ty, 0)).add(d.multiplyScalar(dist)), ISO0.clone().add(V(0, ty, 0)), fov); }
function updIso(st, T) {
  const b = st.build ?? 99, col = new THREE.Color();
  const pop = t => backE(clamp((b - t.dist * .022) / .45), 1.8);
  TILES.forEach((t, i) => { const k = pop(t); const M = t.water ? TWAT : TLAND, O = t.water ? TLAND : TWAT; const h = t.h * Math.max(.001, k);
    dummy.position.set(t.x, (t.water ? -.3 + Math.sin(T * 1.6 + t.z * .3 + t.x * .2) * .12 : 0) + h / 2 - (t.water ? .3 : 0), t.z); dummy.rotation.set(0, Math.PI / 6, 0); dummy.scale.set(1, h, 1); dummy.updateMatrix(); M.setMatrixAt(i, dummy.matrix);
    dummy.scale.set(0, 0, 0); dummy.updateMatrix(); O.setMatrixAt(i, dummy.matrix);
    if (t.water) col.setHSL(.58, .95, .24 + t.n[0] * .04); else if (t.d < 8.5) col.set(0xc08a36); else col.setHSL(.3 + t.n[2] * .04, .7, .2 + t.n[0] * .05); M.setColorAt(i, col); });
  [TLAND, TWAT].forEach(m => { m.instanceMatrix.needsUpdate = true; m.instanceColor.needsUpdate = true; });
  HOUSES.forEach((o, i) => { const k = pop(o.t) * backE(clamp((b - o.t.dist * .022 - .25) / .4), 2), top = o.t.h * pop(o.t);
    dummy.rotation.set(0, Math.PI / 6, 0); dummy.position.set(o.t.x, top + o.h * k / 2, o.t.z); dummy.scale.set(o.w, Math.max(.001, o.h * k), o.w); dummy.updateMatrix(); HB.setMatrixAt(i, dummy.matrix); HB.setColorAt(i, col.set(o.col));
    dummy.rotation.set(0, Math.PI / 4 + Math.PI / 6, 0); dummy.position.set(o.t.x, top + o.h * k + .35 * o.w * k, o.t.z); dummy.scale.set(o.w * 1.25 * k + .001, o.w * k + .001, o.w * 1.25 * k + .001); dummy.updateMatrix(); HRF.setMatrixAt(i, dummy.matrix); HRF.setColorAt(i, col.set(o.roof)); });
  TREES.forEach((o, i) => { const k = pop(o.t) * backE(clamp((b - o.t.dist * .022 - .35) / .4), 2), top = o.t.h * pop(o.t); dummy.rotation.set(0, o.t.n[3], 0); dummy.position.set(o.t.x, top + 1.3 * o.s * k, o.t.z); dummy.scale.setScalar(o.s * k + .001); dummy.updateMatrix(); TR.setMatrixAt(i, dummy.matrix); });
  [HB, HRF, TR].forEach(m => { m.instanceMatrix.needsUpdate = true; if (m.instanceColor) m.instanceColor.needsUpdate = true; });
  isoBr.scale.setScalar(Math.max(.001, backE(clamp((b - .5) / .5), 1.6)));
  // lüfer sürüsü kanalda (yön: -z kuzey) + sıçrayanlar
  const fk = sm((b - .6) / .5), dir = st.sdir || -1; let n = 0;
  for (let i = 0; i < NLP; i++) { const f = PI_[i]; const L = 90, z = (((f.a * L + T * 6 * f.sp * dir) % L) + L) % L - 45, x = chX(z) + (f.b - .5) * 8; const jump = i % 15 === 0;
    let y = -.25 - f.c * .2, pitch = 0; if (jump) { const ph = ((T * .45 + f.ph) % 1.6); if (ph < 1) { y = Math.sin(Math.PI * ph) * 5; pitch = Math.cos(Math.PI * ph) * .9 * -dir; } }
    dummy.position.set(x, y, z); dummy.rotation.set(0, dir < 0 ? Math.PI / 2 : -Math.PI / 2, pitch); dummy.scale.setScalar((jump ? 2.6 : 2.0) * f.sc * fk + .001); dummy.updateMatrix(); LPF.setMatrixAt(n++, dummy.matrix); }
  LPF.instanceMatrix.needsUpdate = true;
  SPLI.visible = true; { const p = SPLI.geometry.attributes.position; let k = 0; for (let i = 0; i < NLP && k < 300; i += 15) { const f = PI_[i], ph = ((T * .45 + f.ph) % 1.6); const L = 90, z = (((f.a * L + T * 6 * f.sp * dir) % L) + L) % L - 45, x = chX(z) + (f.b - .5) * 8;
      for (let j = 0; j < 50; j++, k++) { const r = PR[j + i * 7], e = ph < 1 ? (ph < .15 ? ph / .15 : ph > .85 ? (ph - .85) / .15 : 0) : 0; const R = e * (1 + r[0] * 2.5); p.setXYZ(k, ISO0.x + x + Math.cos(r[1] * 6.28) * R, (e > 0 ? Math.sin(e * Math.PI) * (1 + r[2] * 2) : -50), ISO0.z + z + Math.sin(r[1] * 6.28) * R); } } p.needsUpdate = true; }
}
const S7 = {
  hook: (lt, d) => { isoCam(lerp(.55, .75, sm(lt / d)), lerp(300, 270, sm(lt / d)), 0, 15); return K({ set: "iso", build: lt * 1.1 }); },
  names: (lt, d) => { isoCam(lerp(.75, .9, sm(lt / d)), 250, 2, 13); return K({ set: "iso" }); },
  whyq: (lt, d) => { isoCam(lerp(.9, 1.1, sm(lt / d)), lerp(250, 300, sm(lt / d)), 0, 15); return K({ set: "iso", arrow: sm(lt / (d * .7)) }); },
  step: (lt, d) => { isoCam(lerp(1.1, 1.25, sm(lt / d)), 300, 0, 15); return K({ set: "iso", arrow: 1 }); },
  cta: (lt, d) => { isoCam(lerp(1.25, 1.45, sm(lt / d)), 300, 0, 15); return K({ set: "iso", cta: lt, ctaD: d }); },
  each: (lt, d) => { isoCam(lerp(.35, .55, sm(lt / d)), lerp(320, 300, sm(lt / d)), 0, 15); return K({ set: "iso", sdir: 1 }); },
};
for (const k in S7) S[k] = S7[k];
const _apply3 = apply; apply = (st, T) => { _apply3(st, T); const on = st.set === "iso"; iso.visible = on; SPLI.visible = false; hemi.intensity = on ? .55 : 1.1; sun.intensity = on ? 3.2 : 2.2; if (on) sun.position.set(-200, 400, 300);
  if (!on) return; sea.visible = sky.visible = bed.visible = abyss.visible = false; scene.background = ISOBG; scene.fog.density = 0; renderer.toneMappingExposure = .95; updIso(st, T);
  if (st.arrow) { const P = []; for (let k = 0; k <= 40; k++) { const z = 40 - k * 2; P.push(ISO0.clone().add(V(chX(z) - 2.2, 1.2, z))); } const n = Math.floor(40 * st.arrow); LN.save(); LN.strokeStyle = "#ffd54a"; LN.lineWidth = 12; LN.setLineDash([26, 18]); LN.beginPath();
    for (let k = 0; k <= n; k++) { const [x, y] = proj(P[k]); k ? LN.lineTo(x, y) : LN.moveTo(x, y); } LN.stroke(); LN.setLineDash([]); if (n > 1) { const [x1, y1] = proj(P[n - 1]), [x2, y2] = proj(P[n]); const a = Math.atan2(y2 - y1, x2 - x1); LN.translate(x2, y2); LN.rotate(a); LN.fillStyle = "#ffd54a"; LN.beginPath(); LN.moveTo(34, 0); LN.lineTo(-10, -24); LN.lineTo(-10, 24); LN.closePath(); LN.fill(); } LN.restore(); }
};

// ================= YARI SU ÜSTÜ / YARI SU ALTI (giriş, gerçekçi) =================
let SPLITST = null;
const SPL = (top, bot, camA, camB) => { const st = K(Object.assign({ set: "strait" }, top)); st.splitB = K(Object.assign({ set: "uw" }, bot)); st.camA = camA; st.camB = camB; return st; };
const S8 = {
  // yan: yarı su üstü / yarı su altı
  hook: (lt, d) => { const u = sm(lt / d); return SPL({ school: "strait", sdir: -1, xray: 1 }, { school: "uw", n: 320, plk: 1 },
    [V(lerp(40, 28, u), 3.2, lerp(150, 130, u)), V(0, 16, 0), 52], [UW0.clone().add(V(lerp(-3, 3, u), -3, 20)), UW0.clone().add(V(0, 9, 0)), 54]); },
  names: (lt, d) => { const u = sm(lt / d); return SPL({ xray: 1 }, { two: 1, grow: 1, plk: 1 },
    [V(lerp(28, 22, u), 3.2, lerp(130, 120, u)), V(0, 16, 0), 52], [UW0.clone().add(V(0, -6, 17)), UW0.clone().add(V(0, 7.5, 0)), 50]); },
  // üst: tam tepeden, sürü suyun içinden görünür
  whyq: (lt, d) => { const u = sm(lt / d); camSet(V(lerp(-6, 6, u), lerp(170, 150, u), lerp(-40, -60, u) + 1), V(lerp(-6, 6, u), 0, lerp(-40, -60, u)), 50); return K({ school: "strait", sdir: -1, xray: .35 }); },
  // yan, karşı kıyıdan
  step: (lt, d) => { const u = sm(lt / d); return SPL({ school: "strait", sdir: -1, xray: 1 }, { school: "uw", n: 320, plk: 1 },
    [V(lerp(-36, -46, u), 3.2, lerp(140, 155, u)), V(0, 16, 0), 52], [UW0.clone().add(V(-3, -3, lerp(22, 26, u))), UW0.clone().add(V(0, 9, 0)), 54]); },
  // üst-çapraz: köprünün üstünden
  cta: (lt, d) => { const u = sm(lt / d); camSet(V(lerp(60, 40, u), lerp(95, 85, u), lerp(70, 50, u)), V(0, 0, lerp(-30, -50, u)), 52); return K({ school: "strait", sdir: -1, xray: .4, cta: lt, ctaD: d }); },
  each: (lt, d) => { const u = sm(lt / d); return SPL({ school: "strait", sdir: 1, xray: 1 }, { school: "uw", n: 320, plk: 1 },
    [V(lerp(50, 38, u), 3.2, lerp(160, 140, u)), V(0, 16, 0), 52], [UW0.clone().add(V(lerp(3, -3, u), -3, 20)), UW0.clone().add(V(0, 9, 0)), 54]); },
};
for (const k in S8) S[k] = S8[k];
const _apply4 = apply; apply = (st, T) => { if (st.splitB) { SPLITST = { st, T }; camSet(...st.camA); } else SPLITST = null; _apply4(st, T); };
const _rr = renderer.render.bind(renderer);
renderer.render = (sc, cam) => { if (!SPLITST) return _rr(sc, cam);
  const { st, T } = SPLITST; SPLITST = null;
  renderer.setScissorTest(true); renderer.setScissor(0, 960, 1080, 960); _rr(sc, cam);
  const lnTop = document.createElement("canvas"); lnTop.width = 1080; lnTop.height = 1920; lnTop.getContext("2d").drawImage(LN.canvas, 0, 0);
  camSet(...st.camB); _apply4(st.splitB, T); renderer.setScissor(0, 0, 1080, 960); _rr(sc, cam); renderer.setScissorTest(false);
  // üst yarının 2D katmanını geri koy, su çizgisi
  LN.save(); LN.beginPath(); LN.rect(0, 0, 1080, 960); LN.clip(); LN.drawImage(lnTop, 0, 0); LN.restore();
  const g = LN.createLinearGradient(0, 930, 0, 1010); g.addColorStop(0, "rgba(255,255,255,0)"); g.addColorStop(.45, "rgba(200,240,255,.35)"); g.addColorStop(1, "rgba(20,90,130,0)"); LN.fillStyle = g; LN.fillRect(0, 930, 1080, 80);
  LN.save(); LN.strokeStyle = "rgba(255,255,255,.9)"; LN.lineWidth = 5; LN.beginPath(); for (let x = 0; x <= 1080; x += 12) { const y = 960 + Math.sin(x * .02 + T * 2.2) * 6 + Math.sin(x * .053 - T * 3.1) * 3; x ? LN.lineTo(x, y) : LN.moveTo(x, y); } LN.stroke(); LN.restore();
  SPLITST = null; };

// ================= ortadaki sahneler de yan/üst görünüm =================
const S9 = {
  sizes: (lt, d) => { const u = sm(lt / d); return SPL({ xray: 1 }, { two: 1, grow: clamp(lt / (d * .7)), labs: 1, plk: 1 },
    [V(lerp(-20, -10, u), 3.2, lerp(125, 115, u)), V(0, 16, 0), 52], [UW0.clone().add(V(0, -6, 17)), UW0.clone().add(V(0, 7.5, 0)), 50]); },
  strait: (lt, d) => { const u = sm(lt / d); return SPL({ school: "strait", sdir: -1, xray: 1 }, { school: "uw", n: 320, plk: 1 },
    [V(lerp(30, 18, u), 3.2, lerp(-130, -115, u)), V(0, 16, 0), 52], [UW0.clone().add(V(lerp(-4, 4, u), -3, 21)), UW0.clone().add(V(0, 9, 0)), 54]); },
  out: (lt, d) => { const u = sm(lt / d); return SPL({ school: "entry", sdir: -1, xray: 1, boats: 1, gulls: 1 }, { school: "uw", n: 260, plk: 1 },
    [V(lerp(10, 0, u), 3.2, lerp(-430, -445, u)), V(-40, 16, -520), 54], [UW0.clone().add(V(lerp(3, -3, u), -3, 22)), UW0.clone().add(V(0, 9, 0)), 54]); },
  like: (lt, d) => { const u = sm(lt / d); return SPL({ xray: 1, boats: 1 }, { school: "ball", n: 600, plk: 1, chip: ["like", fadeIO(lt, d)] },
    [V(lerp(-10, 5, u), 3.2, lerp(-440, -450, u)), V(-40, 16, -520), 54], [UW0.clone().add(V(lerp(-5, 5, u), 0, 34)), UW0.clone().add(V(0, 9, 0)), 56]); },
  autumn: (lt, d) => { const u = sm(lt / d); return SPL({ xray: 1, gulls: 1, boats: 1, mood: "dusk" }, { school: "ball", n: 600, plk: 1 },
    [V(lerp(15, 5, u), 3.2, lerp(-440, -450, u)), V(-40, 16, -520), 54], [UW0.clone().add(V(lerp(5, -5, u), 0, 34)), UW0.clone().add(V(0, 9, 0)), 56]); },
  down: (lt, d) => { const u = sm(lt / d); return SPL({ school: "strait", sdir: 1, xray: 1, mood: "dusk" }, { school: "uw", n: 320, plk: 1, warm: 0 },
    [V(lerp(-30, -20, u), 3.2, lerp(150, 135, u)), V(0, 16, 0), 52], [UW0.clone().add(V(lerp(4, -4, u), -3, 21)), UW0.clone().add(V(0, 9, 0)), 54]); },
};
for (const k in S9) S[k] = S9[k];
