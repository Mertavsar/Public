const EN = false;
// ================= ORKİNOS — takip kamerası + Pixar tarzı =================
const NETAT = V(0, 0, 0), CAGEAT = V(58, 0, 0), GATEP = V(29, -12, 0);
const FEED = pts(500, 0xdfe9f0, .45, .9);
// takip kamerası: kahraman orkinos H konumunda, dir yönüne yüzer; kamera arkasında-üstünde
function chase(H, dir, back = 9, up = 3.2, look = 24, fov = 58) { const d = dir.clone().normalize(), side = V(-d.z, 0, d.x); camSet(H.clone().sub(d.clone().multiplyScalar(10)).add(side.multiplyScalar(4)).add(V(0, 4.5, 0)), H.clone().add(d.multiplyScalar(5)).add(V(0, 1.2, 0)), fov); }
const U = p => UW0.clone().add(p);
// Pixar karakter çekimi: kamera önden-yandan, karakter tam kadrajda
function toonCam(P, ang = .35, dist = 15, up = .4, fov = 45) { camSet(P.clone().add(V(Math.sin(ang) * dist, up, Math.cos(ang) * dist)), P.clone().add(V(0, -.2, 0)), fov); }
const TK = (o) => K(Object.assign({ set: "uw", netC: 1, netAt: NETAT, close: .25 }, o));
const S9 = {
  hayal: (lt, d) => { const P = U(V(0, -8, 8)), u = sm(lt / d), z = sm((lt - d + .6) / .6); toonCam(P.clone().add(V(.7 * z * 2.3, .1 * z * 2.3, 0)), lerp(.5, .3, u), lerp(15, 15 - 12 * z, 1), .4, 45);
    return TK({ toon: P, toonRot: -.45, school: 1, flashOut: z, close: 0 }); },
  izle: (lt, d) => { const H = U(V(-6 + lt * 2, -9, 18 - lt * 3)); chase(H, V(.3, 0, -1)); return TK({ hero: H, heroDir: V(.3, 0, -1), school: 1, flashIn: 1 - sm(lt / .35), close: 0 }); },
  agkap: (lt, d) => { const H = U(V(-3 + lt * 2, -9, 8 - lt * 3)); chase(H, V(.25, .05, -1), 10, 4); return TK({ hero: H, heroDir: V(.25, 0, -1), school: 1, close: lerp(0, .15, lt / d) }); },
  acele: (lt, d) => { const P = U(V(-4, -9, 6)); toonCam(P, lerp(.9, .7, sm(lt / d)), 16); return TK({ toon: P, toonRot: -1.1, school: 1, flashIn: 1 - sm(lt / .25), close: .2 }); },
  canli: (lt, d) => { const P = U(V(-4, -9, 6)); toonCam(P, lerp(.2, .05, sm(lt / d)), lerp(14, 12.5, sm(lt / d))); return TK({ toon: P, toonRot: -.15, school: 1, close: .2 }); },
  cta: (lt, d) => { const H = U(V(-10 + lt * 2.5, -8, 20 - lt * 2)); chase(H, V(.5, 0, -1), 12, 5, 26, 64); return TK({ hero: H, heroDir: V(.5, 0, -1), school: 1, flashIn: 1 - sm(lt / .25), close: .2, cta: lt, ctaD: d }); },
  mayis: (lt, d) => { const H = U(V(-2 + lt * 2, -10, 10 - lt * 2)); chase(H, V(.6, 0, -1)); return TK({ hero: H, heroDir: V(.6, 0, -1), school: 1, netC: 0 }); },
  akdeniz: (lt, d) => { const H = U(V(1 + lt * 2, -10, 6 - lt * 2)); chase(H, V(.6, 0, -1)); return TK({ hero: H, heroDir: V(.6, 0, -1), school: 1, netC: 0 }); },
  suru: (lt, d) => { const H = U(V(0, -10, 10 - lt * 3)); chase(H, V(0, 0, -1), 8, 2.6, 22, 64); return TK({ hero: H, heroDir: V(0, 0, -1), school: 2, netC: 0 }); },
  gemi: (lt, d) => { const H = U(V(0, -14, 20)); camSet(H.clone().add(V(6, -3, 12)), H.clone().add(V(0, 14, -26)), 62); return TK({ hero: H, heroDir: V(.2, .4, -1), school: 1, hull: V(lerp(-24, 12, lt / d), 0, -34), close: .05 }); },
  duvar: (lt, d) => { const H = U(V(0, -10, 14 - lt * 3)); chase(H, V(0, 0, -1), 9, 3, 30, 62); return TK({ hero: H, heroDir: V(0, 0, -1), school: 1, close: .1 }); },
  buz: (lt, d) => { const u = sm(lt / d); UWc(V(lerp(-70, -60, u), -16, lerp(75, 68, u)), V(0, -16, 0), 52); return TK({ tuna: "circle", tC: U(V(0, -14, 0)), tR: 24, tD: 10, tScale: 1.4, close: lerp(.2, .95, u), flashIn: 1 - sm(lt / .25) }); },
  garip: (lt, d) => { const P = U(V(-4, -12, 4)); toonCam(P, lerp(-.3, -.15, sm(lt / d)), 14); return TK({ toon: P, toonRot: .4, school: 1, close: .95, flashIn: 1 - sm(lt / .25) }); },
  cekmiyor: (lt, d) => { const u = sm(lt / d); UWc(V(29, lerp(-10, -14, u), lerp(105, 95, u)), V(29, -14, 0), 52); return TK({ tuna: "circle", tC: U(V(0, -12, 0)), tR: 24, tD: 8, tScale: 1.3, close: .95, cageAt: CAGEAT, flashIn: 1 - sm(lt / .25) }); },
  gecis: (lt, d) => { const s = sm(lt / d), H = U(V(lerp(10, 48, s), -12, Math.sin(s * 3) * 1.5)); chase(H, V(1, 0, 0), 9, 3, 24, 62); return TK({ hero: H, heroDir: V(1, 0, 0), tuna: "transfer", tA: U(V(-10, -12, 0)), tG: U(GATEP), tB: U(V(60, -12, 0)), tScale: 1.3, close: .95, cageAt: CAGEAT, scamAt: V(29, -8, 5) }); },
  kayit: (lt, d) => { const P = U(V(26, -12, 0)); toonCam(P.clone().add(V(1.5, 0, 0)), lerp(.55, .45, sm(lt / d)), 17); return TK({ toon: P, toonRot: 0, close: .95, cageAt: CAGEAT, scamAt: V(30, -8.5, 2), flashIn: 1 - sm(lt / .25), rec: 1 }); },
  gozlemci: (lt, d) => { const u = sm(lt / d); camSet(V(lerp(55, 48, u), lerp(26, 22, u), lerp(62, 55, u)), V(0, 5, 0), 50); return K({ ship: { p: V(0, 0, 0), h: .3 }, obs: true, flashIn: 1 - sm(lt / .25) }); },
  like: (lt, d) => { const P = U(V(-4, -10, 6)); toonCam(P, lerp(.4, .25, sm(lt / d)), 15); return TK({ toon: P, toonRot: -.3, school: 1, close: .95, netC: 0, chip: ["like", fadeIO(lt, d)], flashIn: 1 - sm(lt / .25) }); },
  nereye: (lt, d) => { const P = U(V(58, -16, 0)); camSet(P.clone().add(V(8, -4, 14)), P.clone().add(V(0, 5, 0)), 52); return TK({ toon: P, toonRot: .6, toonUp: .5, netC: 0, cageAt: CAGEAT }); },
  cekme: (lt, d) => { const u = sm(lt / d); camSet(V(lerp(-110, -95, u), lerp(75, 68, u), lerp(120, 105, u)), V(-40, 0, 0), 50); return K({ mood: "day", cage: { x: 0, z: 0 }, tug: { p: V(-70, 0, 0), h: 0, run: true }, tow: true, flashIn: 1 - sm(lt / .25) }); },
  stereo: (lt, d) => { const P = U(V(26, -12, 0)); toonCam(P.clone().add(V(1, 0, 0)), lerp(.7, .55, sm(lt / d)), 17); return TK({ toon: P, toonRot: 0, netC: 0, cageAt: CAGEAT, scamAt: V(30, -8.5, 2), scan: lt, flashIn: 1 - sm(lt / .25) }); },
  kota: (lt, d) => { const H = U(V(lerp(44, 62, sm(lt / d)), -12, 6)); chase(H, V(1, 0, -.3), 10, 4, 24, 62); return TK({ hero: H, heroDir: V(1, 0, -.3), netC: 0, cageAt: CAGEAT, tuna: "circle", tC: U(V(58, -12, 0)), tR: 16, tD: 8, tScale: 1.2, flashIn: 1 - sm(lt / .25) }); },
  izmir: (lt, d) => { const u = sm(lt / d); camSet(V(lerp(60, 40, u), lerp(170, 150, u), lerp(230, 210, u)), V(0, 0, -20), 50); return K({ farm: true, mood: "day", flashIn: 1 - sm(lt / .25) }); },
  besi: (lt, d) => { const P = U(V(58, -14, 0)); toonCam(P, lerp(.5, .3, sm(lt / d)), 15, 1.5); return TK({ toon: P, toonRot: -.4, toonUp: .25, netC: 0, cageAt: CAGEAT, feed: 1, school: 1, flashIn: 1 - sm(lt / .25) }); },
  kis: (lt, d) => { const P = U(V(58, -14, 0)); toonCam(P, lerp(.1, -.1, sm(lt / d)), 16, 1); return TK({ toon: P, toonRot: .2, netC: 0, cageAt: CAGEAT, winter: 1, school: 1 }); },
  japon: (lt, d) => { camSet(V(0, 300, 1), V(0, 0, 0)); return K({ map: ["export", lt + .3], flashIn: 1 - sm(lt / .25) }); },
  comment: (lt, d) => { const P = U(V(-4, -10, 6)); toonCam(P, lerp(.3, .15, sm(lt / d)), 15); return TK({ toon: P, toonRot: -.25, school: 1, netC: 0, chip: ["comment", fadeIO(lt, d + 1)], flashIn: 1 - sm(lt / .25) }); },
  comment2: (lt, d) => { const P = U(V(-4, -10, 6)); toonCam(P, .15, 15); return TK({ toon: P, toonRot: -.25, school: 1, netC: 0, chip: ["comment", fadeIO(lt + 1, d + 1)] }); },
};
for (const k in S9) S[k] = S9[k];
CHIPS.like = "<i>❤</i> Yeni duyduysan beğen"; CHIPS.comment = "<i>💬</i> Orkinosu nasıl yerdin?";
const _apply6 = apply; apply = (st, T) => { _apply6(st, T);
  if (st.set === "uw") {
    // sürü: kahramanın etrafında
    if (st.school) { const c = st.hero || st.toon || U(V(0, -9, 0)); const back = c.clone().sub(camera.position).setY(0).normalize(); placeTuna({ tuna: "circle", tC: c.clone().add(back.multiplyScalar(34)).add(V(0, 4, 0)), tR: st.school > 1 ? 20 : 24, tD: 10, tScale: 1.3, nTuna: st.school > 1 ? 170 : 120 }, T); }
    if (st.hero) { HERO.visible = true; HERO.position.copy(st.hero); const d = st.heroDir.clone().normalize(); HERO.rotation.set(0, Math.atan2(-d.z, d.x) + Math.sin(T * 6) * .06, Math.asin(clamp(d.y, -1, 1))); HERO.scale.setScalar(2.1); }
    if (st.toon) { TOON.visible = true; TOON.position.copy(st.toon); TOON.position.y += Math.sin(T * 1.4) * .15; TOON.rotation.set(Math.sin(T * 1.1) * .03, (st.toonRot || 0) + Math.sin(T * .9) * .06, st.toonUp || 0); TOON.scale.setScalar(2.4); }
    if (st.winter) { const g = new THREE.Color(0x1a4f6e); scene.background = g; scene.fog.color.copy(g); }
    FEED.visible = !!st.feed; if (st.feed) { const p = FEED.geometry.attributes.position, c = U(CAGEAT); for (let i = 0; i < 500; i++) { const r = PR[i + 5000], k = (r[0] + T * .12) % 1; p.setXYZ(i, c.x + (r[1] - .5) * 30, c.y + 18 - k * 30, c.z + (r[2] - .5) * 30); } p.needsUpdate = true; }
    if (st.scan != null && st.toon) { const [x, y] = proj(st.toon.clone().add(V(-.3, 0, 0))); const w = 560, h = 300, a = sm(st.scan / .3); LN.save(); LN.globalAlpha = a; LN.strokeStyle = "#ffd54a"; LN.lineWidth = 6; const k = 50;
      for (const [sx, sy] of [[-1, -1], [1, -1], [-1, 1], [1, 1]]) { const cx = x + sx * w / 2, cy = y + sy * h / 2; LN.beginPath(); LN.moveTo(cx, cy - sy * -k); LN.lineTo(cx, cy); LN.lineTo(cx - sx * k, cy); LN.stroke(); }
      const sl = y - h / 2 + ((st.scan * .8) % 1) * h; LN.strokeStyle = "rgba(255,213,74,.6)"; LN.lineWidth = 3; LN.beginPath(); LN.moveTo(x - w / 2, sl); LN.lineTo(x + w / 2, sl); LN.stroke(); LN.restore(); }
  } else { FEED.visible = false; }
  if (st.rec) { LN.save(); LN.fillStyle = (T * 2) % 1 < .6 ? "#ff2020" : "rgba(255,32,32,.3)"; LN.beginPath(); LN.arc(92, 300, 16, 0, 7); LN.fill(); LN.font = "34px PS"; LN.fillStyle = "#fff"; LN.fillText("REC", 120, 312); LN.restore(); }
  // geçiş: gözden içeri beyaz parlama / beyazdan açılış
  const f = Math.max(st.flashOut || 0, st.flashIn || 0); if (f > 0) { LN.save(); LN.globalAlpha = clamp(f); LN.fillStyle = "#ffffff"; LN.fillRect(0, 0, 1080, 1920); LN.restore(); }
};
