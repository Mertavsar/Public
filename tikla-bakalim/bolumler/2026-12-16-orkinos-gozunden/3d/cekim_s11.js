// ================= HER CÜMLEYE AYRI SAHNE =================
// düşen yem balıkları (hamsi modeli ile gerçek küçük balıklar)
function feedFish(c, T, on) { if (!on) return; const N = 260;
  for (let i = 0; i < NH; i++) { if (i >= N) { dummy.position.set(0, -900, 0); dummy.scale.setScalar(0); dummy.updateMatrix(); HAM.setMatrixAt(i, dummy.matrix); continue; }
    const r = PR[i + 4000], k = (r[0] + T * (.18 + r[1] * .1)) % 1; const x = c.x + (r[2] - .5) * 26, z = c.z + (r[3] - .5) * 26, y = -1 - k * 26;
    dummy.position.set(x, y, z); dummy.rotation.set(Math.sin(T * 3 + i) * .6, r[1] * 6.28, -1.2 + Math.sin(T * 4 + i) * .3); dummy.scale.setScalar(.9); dummy.updateMatrix(); HAM.setMatrixAt(i, dummy.matrix); }
  HAM.instanceMatrix.needsUpdate = true; HAM.visible = true; }
// sayım çerçeveleri (rakamsız): geçen orkinosların etrafında
function countBoxes(n, T) { LN.save(); LN.strokeStyle = "#ffd54a"; LN.lineWidth = 4; let c = 0;
  for (let i = 0; i < 170 && c < n; i++) { tuna.getMatrixAt(i, m4); const p = V(0, 0, 0).applyMatrix4(m4); if (p.y < -400) continue; const [x, y, z] = proj(p); if (z > 1 || x < 90 || x > 990 || y < 300 || y > 1150) continue;
    const w = 2200 / camera.position.distanceTo(p), h = w * .45; LN.strokeRect(x - w / 2, y - h / 2, w, h); c++; } LN.restore(); }
const NR3 = 18;
const WIDE2 = (ang, dist, ty, fov = 56) => camSet(W(Math.sin(ang) * dist, -4, Math.cos(ang) * dist), W(0, ty, 0), fov);
const SC2 = (o = {}) => Object.assign({ tuna: "circle", tC: W(0, -3, 0), tR: 11, tD: 9, tScale: 1.15, nTuna: 130 }, o);
const S11 = {
  agkap: (lt, d) => { const u = sm(lt / d); WIDE2(lerp(-.3, .1, u), lerp(66, 60, u), -11); return NN(Object.assign(SC2(), { n3: [1, lerp(.05, .6, u), 0] })); },
  acele: (lt, d) => { const P = W(-2, -9, 8); toonCam(P, lerp(1.2, 1.0, sm(lt / d)), 16, .4); return TK({ toon: P, toonRot: -1.4, school: 1, netC: 0, flashIn: 1 - sm(lt / .25) }); },
  cta: (lt, d) => { const u = sm(lt / d); camSet(V(lerp(80, 60, u), lerp(110, 100, u), lerp(90, 70, u)), V(0, 0, 0), 50); return K({ surfDeploy: 1, flashIn: 1 - sm(lt / .25), cta: lt, ctaD: d }); },
  mayis: (lt, d) => { const H = W(0, -14, 6); camSet(W(2, -22, 14), W(-2, 0, -6), 64); return TK({ hero: H, heroDir: V(.2, .5, -1), school: 1, netC: 0 }); },
  akdeniz: (lt, d) => { const H = W(lt * 3, -12, 4 - lt * 3); chase(H, V(.6, 0, -1)); return TK({ hero: H, heroDir: V(.6, 0, -1), school: 1, netC: 0 }); },
  suru: (lt, d) => { const H = W(-4 + lt * 2, -10, 10 - lt * 3); chase(H, V(.4, 0, -1)); return TK({ hero: H, heroDir: V(.4, 0, -1), school: 2, netC: 0 }); },
  gemi: (lt, d) => { const u = clamp(lt / (d * .95)); return SPL({ surfDeploy: u }, Object.assign(SC2(), { n3: [u, .15 * u, 0], wideFog: 1, netC: 0 }), [V(95, 70, 115), V(0, 0, 0), 50], [W(8, -4, 64), W(0, -10, 0), 56]); },
  duvar: (lt, d) => { const u = sm(lt / d); WIDE2(lerp(.15, .3, u), 62, -12); return NN(Object.assign(SC2(), { n3: [1, lerp(.3, 1, u), 0] })); },
  buz: (lt, d) => { const u = sm(lt / d); camSet(W(30, -30, 52), W(0, -14, 0), 56); return NN(Object.assign(SC2({ tC: W(0, lerp(-3, -1, u), 0), tR: lerp(11, 8, u) }), { n3: [1, 1, u] })); },
  garip: (lt, d) => { const P = W(-2, -12, 2); camSet(P.clone().add(V(5, -3, 17)), P.clone().add(V(0, 1.5, 0)), 50); return TK({ toon: P, toonRot: -.5, toonUp: .35, netC: 0, n3: [1, 1, 1], flashIn: 1 - sm(lt / .25) }); },
  cekmiyor: (lt, d) => { const u = sm(lt / d); camSet(V(lerp(30, 25, u), lerp(120, 110, u), lerp(110, 100, u)), V(25, 0, 0), 50); return K({ surfDeploy: 1, cage: { x: lerp(80, 52, u), z: 0 }, tug: { p: V(lerp(110, 82, u), 0, 0), h: Math.PI, run: true }, tow: true, flashIn: 1 - sm(lt / .25) }); },
  gecis: (lt, d) => { const u = sm(lt / d); const k = sm((lt - d * .55) / (d * .3)); const H = W(lerp(14, 44, u), -8, 1);
    if (k <= 0) camSet(W(lerp(22, 26, u), -5, 74), W(25, -9, 0), 56); else chase(H, V(1, 0, 0));
    return NN({ hero: k > 0 ? H : null, heroDir: V(1, 0, 0), tuna: "transfer", tA: W(0, -7, 0), tG: W(25, -8, 0), tB: W(50, -8, 0), tScale: 1.1, nTuna: 120, n3: [1, 1, 1], cageAt: V(50, 0, 0), flashIn: k > 0 && k < .25 ? 1 - k / .25 : 0 }); },
  kayit: (lt, d) => { const P = W(24, -9, 0); toonCam(P.clone().add(V(1.5, 0, 0)), lerp(.55, .45, sm(lt / d)), 17); return NN({ toon: P, toonRot: 0, cageAt: V(50, 0, 0), n3: [1, 1, 1], scamAt: V(30, 31.5, 4), flashIn: 1 - sm(lt / .25), rec: 1 }); },
  like: (lt, d) => { const P = W(50, -10, 2); toonCam(P, lerp(.4, .2, sm(lt / d)), 15); return NN({ toon: P, toonRot: -.3, cageAt: V(50, 0, 0), tuna: "circle", tC: W(50, -6, -14), tR: 10, tD: 8, tScale: 1, nTuna: 60, chip: ["like", fadeIO(lt, d)], flashIn: 1 - sm(lt / .25) }); },
  nereye: (lt, d) => { const P = W(50, -16, 0); camSet(P.clone().add(V(7, -4, 17)), P.clone().add(V(0, 5, 0)), 52); return NN({ toon: P, toonRot: .6, toonUp: .5, cageAt: V(50, 0, 0) }); },
  cekme: (lt, d) => { const u = sm(lt / d); camSet(V(lerp(-110, -95, u), lerp(75, 68, u), lerp(120, 105, u)), V(-40, 0, 0), 50); return K({ mood: u < .5 ? "day" : "dusk", cage: { x: 0, z: 0 }, tug: { p: V(-70, 0, 0), h: 0, run: true }, tow: true, flashIn: 1 - sm(lt / .25) }); },
  kota: (lt, d) => { const u = sm(lt / d); camSet(W(lerp(-8, 8, u), -8, 34), W(0, -9, 0), 56); return NN({ tuna: "transfer", tA: W(-40, -8, 0), tG: W(0, -9, 0), tB: W(40, -8, 0), tScale: 1.2, nTuna: 90, count: sm((lt - .3) / .4), flashIn: 1 - sm(lt / .25) }); },
  izmir: (lt, d) => { const u = sm(lt / d); camSet(V(lerp(60, 40, u), lerp(170, 150, u), lerp(230, 210, u)), V(0, 0, -20), 50); return K({ farm: true, land: true, mood: "day", flashIn: 1 - sm(lt / .25) }); },
  besi: (lt, d) => { const P = W(0, -16, 0); camSet(P.clone().add(V(10, -3, 18)), P.clone().add(V(0, 6, 0)), 54); return NN({ toon: P, toonRot: -.4, toonUp: .3, cageAt: V(0, 0, 0), feedAt: W(0, 0, 0), tuna: "circle", tC: W(0, -9, -6), tR: 12, tD: 8, tScale: 1, nTuna: 50, flashIn: 1 - sm(lt / .25) }); },
  kis: (lt, d) => { const u = sm(lt / d); camSet(V(lerp(70, 55, u), lerp(60, 50, u), lerp(90, 75, u)), V(0, 0, 0), 50); return K({ farm: true, mood: "storm", flashIn: 1 - sm(lt / .25) }); },
};
for (const k in S11) S[k] = S11[k];
const _apply8 = apply; apply = (st, T) => { _apply8(st, T);
  if (st.set === "uw" && st.n3) { net2Place(W(0, 0, 0), st.n3[0], st.n3[1], st.n3[2], T, SURF, NR3, 20); } else if (!(st.set === "uw" && st.n2)) { net2.visible = lead2.visible = FLO2.visible = false; }
  if (st.set === "uw") { scene.fog.density = st.n3 || st.cageAt ? .007 : scene.fog.density; }
  if (st.feedAt) feedFish(st.feedAt, T, true);
  if (st.count) countBoxes(Math.round(6 * st.count), T);
  if (st.set === "uw" && st.cageAt) { cageNet.material.opacity = 1; }
};
