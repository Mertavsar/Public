// ================= AĞ SAHNELERİ (anlatımla birebir) =================
const NR2 = 24, NH2 = 22;
const net2 = new THREE.Mesh(new THREE.BufferGeometry(), new THREE.MeshBasicMaterial({ map: netT, transparent: true, side: THREE.DoubleSide, depthWrite: false })); net2.frustumCulled = false; scene.add(net2);
const lead2 = new THREE.Mesh(new THREE.TorusGeometry(1, .03, 6, 96), new THREE.MeshStandardMaterial({ color: 0x2b2f33, metalness: .6 })); lead2.rotation.x = Math.PI / 2; scene.add(lead2);
const FLO2 = new THREE.InstancedMesh(new THREE.SphereGeometry(.7, 10, 8), new THREE.MeshStandardMaterial({ color: 0xff7a00, roughness: .4, emissive: 0x401800 }), 140); FLO2.frustumCulled = false; scene.add(FLO2);
// deploy: halkanın ne kadarının serildiği (0–1), drop: perdenin ne kadar indiği (0–1), purse: altın büzülmesi (0–1)
function net2Place(c, deploy, drop, purse, T, surfY = SURF, R = NR2, H = NH2) {
  net2.visible = lead2.visible = FLO2.visible = deploy > .01;
  if (!net2.visible) return;
  const th = Math.PI * 2 * clamp(deploy, .02, 1), segH = 14, segR = 96;
  const g = new THREE.CylinderGeometry(R, R, H, segR, segH, true, Math.PI / 2, th); const p = g.attributes.position, uv = g.attributes.uv;
  for (let i = 0; i < p.count; i++) { const x = p.getX(i), y = p.getY(i), z = p.getZ(i); const v = (H / 2 - y) / H; // 0 üst, 1 dip
    const vv = v * clamp(drop, .02, 1); const k = 1 - purse * Math.pow(v, 2) * .85; const lift = purse * Math.pow(v, 2) * H * .35;
    p.setXYZ(i, x * k + Math.sin(T * .8 + v * 3 + x * .1) * .25, -vv * H + lift * clamp(drop, 0, 1), z * k); uv.setY(i, 1 - vv * 1.0); }
  p.needsUpdate = true; g.computeBoundingSphere(); net2.geometry.dispose(); net2.geometry = g; net2.position.set(c.x, surfY - .2, c.z);
  lead2.visible = drop > .05; lead2.scale.setScalar(R * (1 - purse * .85)); lead2.position.set(c.x, surfY - .2 - drop * H + purse * H * .35 * drop, c.z);
  const n = Math.floor(140 * clamp(deploy)); for (let i = 0; i < 140; i++) { const a = Math.PI / 2 + i / 140 * Math.PI * 2; const on = i < n;
    dummy.position.set(c.x + Math.sin(a) * R, surfY + Math.sin(T * 1.5 + i) * .12, c.z + Math.cos(a) * R); dummy.scale.setScalar(on ? 1 : 0); dummy.rotation.set(0, 0, 0); dummy.updateMatrix(); FLO2.setMatrixAt(i, dummy.matrix); }
  FLO2.instanceMatrix.needsUpdate = true; }
// su üstü (asıl dünya) şamandıra halkası + gemi
const SFLO = new THREE.InstancedMesh(new THREE.SphereGeometry(1.1, 10, 8), new THREE.MeshStandardMaterial({ color: 0xff7a00, roughness: .4, emissive: 0x401800 }), 160); SFLO.frustumCulled = false; scene.add(SFLO);
function surfRing(deploy, T, R = 42) { SFLO.visible = true; const n = Math.floor(160 * clamp(deploy));
  for (let i = 0; i < 160; i++) { const a = Math.PI / 2 + i / 160 * Math.PI * 2; const x = Math.sin(a) * R, z = Math.cos(a) * R; dummy.position.set(x, waveY(x, z, T, seaU.uAmp.value) * .6 + .2, z); dummy.scale.setScalar(i < n ? 1 : 0); dummy.rotation.set(0, 0, 0); dummy.updateMatrix(); SFLO.setMatrixAt(i, dummy.matrix); }
  SFLO.instanceMatrix.needsUpdate = true; const a = Math.PI / 2 + clamp(deploy) * Math.PI * 2; return { p: V(Math.sin(a) * (R + 4), 0, Math.cos(a) * (R + 4)), h: -a, run: true }; }
const W = (x, y, z) => V(UW0.x + x, y, UW0.z + z);      // y mutlak (yüzey ≈ 0)
const NC = W(0, 0, 0);
const SCH = (o = {}) => Object.assign({ tuna: "circle", tC: W(0, -5, 0), tR: 15, tD: 9, tScale: 1.25, nTuna: 140 }, o);
const WIDE = (ang, dist, y, ty, fov = 52) => camSet(W(Math.sin(ang) * dist, y, Math.cos(ang) * dist), W(0, ty, 0), fov);
const NN = (o) => K(Object.assign({ set: "uw", netC: 0, wideFog: 1 }, o));
const S10 = {
  agkap: (lt, d) => { const u = sm(lt / d); WIDE(lerp(-.25, .15, u), lerp(84, 76, u), -24, -9); return NN(Object.assign(SCH(), { n2: [1, lerp(.1, .55, u), 0] })); },
  gemi: (lt, d) => { const u = clamp(lt / (d * .95)); return SPL({ surfDeploy: u }, Object.assign(SCH(), { n2: [u, .2 * u, 0], wideFog: 1, netC: 0 }),
      [V(95, 70, 115), V(0, 0, 0), 50], [W(10, -24, 80), W(0, -8, 0), 52]); },
  duvar: (lt, d) => { const u = sm(lt / d); WIDE(lerp(.2, .35, u), 80, -24, -9); return NN(Object.assign(SCH(), { n2: [1, lerp(.25, 1, u), 0] })); },
  buz: (lt, d) => { const u = sm(lt / d); WIDE(lerp(.35, .45, u), 78, -30, -13); return NN(Object.assign(SCH({ tC: W(0, lerp(-5, -3, u), 0), tR: lerp(15, 10, u) }), { n2: [1, 1, u] })); },
  cekmiyor: (lt, d) => { const u = sm(lt / d); camSet(W(lerp(24, 28, u), -24, 100), W(25, -8, 0), 52); return NN(Object.assign(SCH({ tC: W(0, -3, 0), tR: 10 }), { n2: [1, 1, 1], cageAt: V(50, 0, 0) })); },
  gecis: (lt, d) => { const u = sm(lt / d); const H = W(lerp(10, 44, u), -8, 1); const k = sm((lt - d * .55) / (d * .3));
    if (k <= 0) camSet(W(lerp(22, 26, u), -16, 88), W(25, -8, 0), 52); else chase(H, V(1, 0, 0));
    return NN({ hero: k > 0 ? H : null, heroDir: V(1, 0, 0), tuna: "transfer", tA: W(-2, -7, 0), tG: W(25, -8, 0), tB: W(52, -8, 0), tScale: 1.2, nTuna: 120, n2: [1, 1, 1], cageAt: V(50, 0, 0), scamAt: V(25, 32, 5), flashIn: k > 0 && k < .25 ? 1 - k / .25 : 0 }); },
};
for (const k in S10) S[k] = S10[k];
const _apply7 = apply; apply = (st, T) => { _apply7(st, T);
  if (st.set === "uw" && st.n2) net2Place(NC, st.n2[0], st.n2[1], st.n2[2], T); else { net2.visible = lead2.visible = FLO2.visible = false; }
  if (st.set === "uw" && st.wideFog) scene.fog.density = .0055;
  if (st.surfDeploy != null && st.set !== "uw") { const sh = surfRing(st.surfDeploy, T); putBoat(ship, sh, T); ship.visible = true; sea.visible = sky.visible = true; scene.background = null; } else SFLO.visible = false;
};
