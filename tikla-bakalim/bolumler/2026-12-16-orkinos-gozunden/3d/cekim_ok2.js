// ================= ORKİNOS — sinematik derin deniz =================
const PR = []; for (let i = 0; i < 9000; i++) PR.push([rnd(), rnd(), rnd(), rnd()]);
const DOT = (() => { const c = document.createElement("canvas"); c.width = c.height = 64; const g = c.getContext("2d"); const r = g.createRadialGradient(32, 32, 0, 32, 32, 32);
  r.addColorStop(0, "rgba(255,255,255,1)"); r.addColorStop(.45, "rgba(255,255,255,.5)"); r.addColorStop(1, "rgba(255,255,255,0)"); g.fillStyle = r; g.fillRect(0, 0, 64, 64); return new THREE.CanvasTexture(c); })();
function pts(n, col, size, op) { const g = new THREE.BufferGeometry(); g.setAttribute("position", new THREE.Float32BufferAttribute(new Float32Array(n * 3), 3));
  const m = new THREE.Points(g, new THREE.PointsMaterial({ color: col, size, map: DOT, transparent: true, opacity: op, depthWrite: false })); m.frustumCulled = false; m.visible = false; scene.add(m); return m; }
// --- su altı seti ---
const UW0 = V(3000, -40, 0), SURF = -.6;
const uwBedG = new THREE.PlaneGeometry(1600, 1600, 120, 120); uwBedG.rotateX(-Math.PI / 2);
{ const p = uwBedG.attributes.position, c = []; for (let i = 0; i < p.count; i++) { const x = p.getX(i), z = p.getZ(i); p.setY(i, Math.sin(x * .05 + z * .03) * 1.5); const k = .85 + .15 * Math.sin(x * .7 + z * .9); c.push(.5 * k, .52 * k, .48 * k); }
  uwBedG.setAttribute("color", new THREE.Float32BufferAttribute(c, 3)); uwBedG.computeVertexNormals(); }
const uwBed = new THREE.Mesh(uwBedG, new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 1, envMapIntensity: .1 })); uwBed.position.copy(UW0).add(V(0, -30, 0)); scene.add(uwBed);
// yüzey (alttan): Snell penceresi parlaklığı
const ceilT = (() => { const c = document.createElement("canvas"); c.width = c.height = 512; const g = c.getContext("2d"); const r = g.createRadialGradient(256, 256, 20, 256, 256, 256);
  r.addColorStop(0, "#c8f4ff"); r.addColorStop(.35, "#6fd2f0"); r.addColorStop(1, "#1d8fc0"); g.fillStyle = r; g.fillRect(0, 0, 512, 512);
  g.globalAlpha = .18; g.strokeStyle = "#ffffff"; g.lineWidth = 3; for (let i = 0; i < 90; i++) { g.beginPath(); const x = Math.random() * 512, y = Math.random() * 512; g.ellipse(x, y, 20 + Math.random() * 40, 8 + Math.random() * 14, Math.random() * 3, 0, 7); g.stroke(); }
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t; })();
const ceil = new THREE.Mesh(new THREE.PlaneGeometry(500, 500), new THREE.MeshBasicMaterial({ map: ceilT, side: THREE.DoubleSide, fog: true })); ceil.rotation.x = Math.PI / 2; ceil.position.set(UW0.x, SURF, UW0.z); scene.add(ceil);
// güneş huzmeleri
const rayM = new THREE.MeshBasicMaterial({ color: 0xcff6ff, transparent: true, opacity: .07, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide, fog: false });
const GOD = new THREE.Group(); scene.add(GOD); for (let i = 0; i < 14; i++) { const m = new THREE.Mesh(new THREE.PlaneGeometry(3 + PR[i][0] * 6, 90), rayM); m.position.set(UW0.x - 60 + PR[i][1] * 120, -45, UW0.z - 40 + PR[i][2] * 60); m.rotation.set(0, PR[i][3] * 3, .18); GOD.add(m); }
const PLK = pts(2600, 0xe8fbff, .25, .55), BUB = pts(300, 0xffffff, .5, .8);
// gırgır ağı (su altı): perde + şamandıra halkası + alt halka
const netT = (() => { const c = document.createElement("canvas"); c.width = c.height = 256; const g = c.getContext("2d"); g.clearRect(0, 0, 256, 256); g.strokeStyle = "rgba(20,30,40,.85)"; g.lineWidth = 3;
  for (let i = 0; i <= 256; i += 16) { g.beginPath(); g.moveTo(i, 0); g.lineTo(i + 128, 256); g.stroke(); g.beginPath(); g.moveTo(i, 0); g.lineTo(i - 128, 256); g.stroke(); }
  const t = new THREE.CanvasTexture(c); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(24, 3); return t; })();
const NETR = 32, NETH = 28;
const net = new THREE.Mesh(new THREE.CylinderGeometry(NETR, NETR, NETH, 96, 12, true), new THREE.MeshBasicMaterial({ map: netT, transparent: true, side: THREE.DoubleSide, depthWrite: false })); scene.add(net);
const FLO = new THREE.InstancedMesh(new THREE.SphereGeometry(.9, 12, 8), new THREE.MeshStandardMaterial({ color: 0xff7a00, roughness: .4, emissive: 0x401800 }), 120); FLO.frustumCulled = false; scene.add(FLO);
const RINGB = new THREE.Mesh(new THREE.TorusGeometry(NETR, .35, 8, 96), new THREE.MeshStandardMaterial({ color: 0x2b2f33, metalness: .6 })); RINGB.rotation.x = Math.PI / 2; scene.add(RINGB);
function placeNet(c, close, T) { net.visible = FLO.visible = RINGB.visible = true; const p = net.geometry.attributes.position; if (!net.userData.o) net.userData.o = p.array.slice();
  const o = net.userData.o; for (let i = 0; i < p.count; i++) { const x = o[i * 3], y = o[i * 3 + 1], z = o[i * 3 + 2]; const v = (NETH / 2 - y) / NETH; const k = 1 - close * Math.pow(v, 2.2) * .85;
    p.setXYZ(i, x * k + Math.sin(T * .8 + y * .3 + x * .1) * .3, y, z * k); } p.needsUpdate = true;
  net.position.set(c.x, SURF - NETH / 2 - .3, c.z); RINGB.position.set(c.x, SURF - NETH - .3, c.z); RINGB.scale.setScalar(1 - close * .85);
  for (let i = 0; i < 120; i++) { const a = i / 120 * 6.283; dummy.position.set(c.x + Math.cos(a) * NETR, SURF + Math.sin(T * 1.5 + i) * .15, c.z + Math.sin(a) * NETR); dummy.scale.setScalar(1); dummy.rotation.set(0, 0, 0); dummy.updateMatrix(); FLO.setMatrixAt(i, dummy.matrix); } FLO.instanceMatrix.needsUpdate = true; }
// taşıma kafesi (su altı): halka + perde, kapı
const cageNet = new THREE.Mesh(new THREE.CylinderGeometry(22, 22, 22, 72, 1, true), new THREE.MeshBasicMaterial({ map: netT, transparent: true, side: THREE.DoubleSide, depthWrite: false })); scene.add(cageNet);
const cageRing = new THREE.Mesh(new THREE.TorusGeometry(22, .8, 10, 72), new THREE.MeshStandardMaterial({ color: 0x1f2326, roughness: .5 })); cageRing.rotation.x = Math.PI / 2; scene.add(cageRing);
// stereo kamera + dalgıç
const SCAM = new THREE.Group(); scene.add(SCAM);
{ const b = new THREE.Mesh(new THREE.BoxGeometry(1.6, 1.0, 3), new THREE.MeshStandardMaterial({ color: 0xffc21a, roughness: .4 })); SCAM.add(b);
  for (const z of [-1, 1]) { const l = new THREE.Mesh(new THREE.CylinderGeometry(.32, .32, .4, 16), new THREE.MeshStandardMaterial({ color: 0x111111, metalness: .8, roughness: .2 })); l.rotation.z = Math.PI / 2; l.position.set(.95, 0, z); SCAM.add(l); }
  const led = new THREE.Mesh(new THREE.SphereGeometry(.15, 8, 6), new THREE.MeshBasicMaterial({ color: 0xff2020 })); led.position.set(.6, .55, 0); SCAM.add(led); SCAM.userData.led = led; }
// gemi gövdesi (alttan siluet) ve yüzeydeki gemi
const hullB = makeBoat(0xe3141b); hullB.scale.setScalar(1.8); scene.add(hullB);

// ---- çekimler ----
const K = (o) => base(Object.assign({ mood: "day", xray: 1, tuna: "hide" }, o));
const UWc = (p, t, fov = 55) => camSet(UW0.clone().add(p), UW0.clone().add(t), fov);
let SPLITST = null;
const SPL = (top, bot, camA, camB) => { const st = K(top); st.splitB = K(Object.assign({ set: "uw" }, bot)); st.camA = camA; st.camB = camB; return st; };
function apply3(st, T) {
  [predator, plank, bigH, harbor, kulac, brail, crates, pblock, sCone, RINGS, pline, LEADS, HAM].forEach(o => { if (o) o.visible = false; }); crew.forEach(o => o.visible = false); pulses.forEach(o => o.visible = false);
  const uw = st.set === "uw";
  [uwBed, ceil, GOD].forEach(o => o.visible = uw); PLK.visible = BUB.visible = uw; net.visible = FLO.visible = RINGB.visible = false; cageNet.visible = cageRing.visible = SCAM.visible = false; hullB.visible = false;
  if (uw) { sea.visible = sky.visible = bed.visible = abyss.visible = false; [ship, skiff, tug, cage].forEach(o => o.visible = false); farm.forEach(c => c.visible = false); tows.forEach(t => t.visible = false);
    const g = new THREE.Color(0x0b4f7a); scene.background = g; scene.fog.color.copy(g); scene.fog.density = .016; renderer.toneMappingExposure = 1.05;
    GOD.children.forEach((m, i) => { m.position.x = UW0.x - 60 + PR[i][1] * 120 + Math.sin(T * .2 + i) * 4; }); rayM.opacity = .06 + .02 * Math.sin(T * .7);
    const p = PLK.geometry.attributes.position; for (let i = 0; i < 2600; i++) { const r = PR[i + 100]; p.setXYZ(i, UW0.x + (r[0] - .5) * 120 + Math.sin(T * .3 + i) * .5, UW0.y - 28 + r[1] * 66, UW0.z + (r[2] - .5) * 90); } p.needsUpdate = true;
    const b = BUB.geometry.attributes.position; for (let i = 0; i < 300; i++) { const r = PR[i + 3000], k = (r[0] + T * .15 * (.5 + r[1])) % 1; b.setXYZ(i, UW0.x + (r[2] - .5) * 60, UW0.y - 20 + k * 58, UW0.z + (r[3] - .5) * 50); } b.needsUpdate = true;
    if (st.netC) placeNet(UW0.clone().add(st.netAt || V(0, 0, 0)), st.close ?? .5, T);
    if (st.cageAt) { const c = UW0.clone().add(st.cageAt); cageNet.visible = cageRing.visible = true; cageNet.position.set(c.x, SURF - 11.5, c.z); cageRing.position.set(c.x, SURF, c.z); cageNet.material.color.set(0xffffff); }
    if (st.scamAt) { SCAM.visible = true; SCAM.position.copy(UW0).add(st.scamAt); SCAM.rotation.y = Math.PI; SCAM.scale.setScalar(.6); SCAM.userData.led.visible = (T * 2) % 1 < .5; }
    if (st.hull) { hullB.visible = true; const h = UW0.clone().add(st.hull); hullB.position.set(h.x, SURF - 1.2, h.z); hullB.rotation.set(0, .5, 0); }
  } else { scene.background = null; }
}
const _apply3 = apply; apply = (st, T) => { if (st.splitB) { SPLITST = { st, T }; camSet(...st.camA); } else SPLITST = null; _apply3(st, T); apply3(st, T); };
const _rr = renderer.render.bind(renderer);
renderer.render = (sc, cam) => { if (!SPLITST) return _rr(sc, cam); const { st, T } = SPLITST; SPLITST = null;
  renderer.setScissorTest(true); renderer.setScissor(0, 960, 1080, 960); _rr(sc, cam);
  const top = document.createElement("canvas"); top.width = 1080; top.height = 1920; top.getContext("2d").drawImage(LN.canvas, 0, 0);
  camSet(...st.camB); apply(st.splitB, T); renderer.setScissor(0, 0, 1080, 960); _rr(sc, cam); renderer.setScissorTest(false);
  LN.save(); LN.beginPath(); LN.rect(0, 0, 1080, 960); LN.clip(); LN.drawImage(top, 0, 0); LN.restore();
  const g = LN.createLinearGradient(0, 930, 0, 1000); g.addColorStop(0, "rgba(255,255,255,0)"); g.addColorStop(.5, "rgba(210,245,255,.35)"); g.addColorStop(1, "rgba(20,90,130,0)"); LN.fillStyle = g; LN.fillRect(0, 930, 1080, 70);
  LN.save(); LN.strokeStyle = "rgba(255,255,255,.9)"; LN.lineWidth = 5; LN.beginPath(); for (let x = 0; x <= 1080; x += 12) { const y = 960 + Math.sin(x * .02 + T * 2.2) * 6; x ? LN.lineTo(x, y) : LN.moveTo(x, y); } LN.stroke(); LN.restore(); };
