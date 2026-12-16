// ---- stil denemeleri ----
const HERO = new THREE.Mesh(tunaGeo(), new THREE.MeshStandardMaterial({ vertexColors: true, metalness: .55, roughness: .28, side: THREE.DoubleSide, envMapIntensity: 1.4 })); HERO.visible = false; scene.add(HERO);
const TOON = new THREE.Group(); { const b = new THREE.Mesh(tunaGeo(), new THREE.MeshToonMaterial({ vertexColors: true, side: THREE.DoubleSide })); TOON.add(b);
  for (const s of [-1, 1]) { const w = new THREE.Mesh(new THREE.SphereGeometry(.13, 20, 14), new THREE.MeshToonMaterial({ color: 0xffffff })); w.position.set(.95, .1, s * .2); TOON.add(w);
    const p = new THREE.Mesh(new THREE.SphereGeometry(.075, 16, 10), new THREE.MeshBasicMaterial({ color: 0x111111 })); p.position.set(1.02, .11, s * .26); TOON.add(p);
    const h = new THREE.Mesh(new THREE.SphereGeometry(.025, 8, 6), new THREE.MeshBasicMaterial({ color: 0xffffff })); h.position.set(1.06, .15, s * .3); TOON.add(h); } }
TOON.visible = false; scene.add(TOON);
function sonar(T, t) { const g = LN, cx = 540, cy = 860, R = 470; g.save(); g.fillStyle = "#020b14"; g.fillRect(0, 0, 1080, 1920);
  const bg = g.createRadialGradient(cx, cy, 0, cx, cy, R); bg.addColorStop(0, "#06304a"); bg.addColorStop(1, "#021522"); g.fillStyle = bg; g.beginPath(); g.arc(cx, cy, R, 0, 7); g.fill();
  g.strokeStyle = "rgba(90,220,255,.35)"; g.lineWidth = 2; for (let r = 1; r <= 4; r++) { g.beginPath(); g.arc(cx, cy, R * r / 4, 0, 7); g.stroke(); }
  for (let a = 0; a < 12; a++) { g.beginPath(); g.moveTo(cx, cy); g.lineTo(cx + Math.cos(a * Math.PI / 6) * R, cy + Math.sin(a * Math.PI / 6) * R); g.stroke(); }
  // sürü (kırmızı-sarı yankı bulutu)
  const sx = cx + 150, sy = cy - 120; for (let i = 0; i < 900; i++) { const r = PR[i], rr = Math.pow(r[0], .7) * 95, a = r[1] * 6.283; const x = sx + Math.cos(a) * rr * 1.2, y = sy + Math.sin(a) * rr * .8;
    const k = 1 - rr / 95; g.fillStyle = k > .6 ? "#ff3b2f" : k > .3 ? "#ffb21a" : "#ffe45a"; g.globalAlpha = .55 + .4 * k; g.fillRect(x, y, 5, 5); } g.globalAlpha = 1;
  // ağ halkası (kesik turuncu, kapanıyor)
  g.setLineDash([18, 12]); g.strokeStyle = "#ff7a00"; g.lineWidth = 7; g.beginPath(); g.arc(sx, sy, 160, 0, 6.283 * .82); g.stroke(); g.setLineDash([]);
  // gemi (merkez) ve tarama çizgisi
  const sw = (T * 1.2) % 6.283; const sg = g.createConicGradient ? g.createConicGradient(sw - .6, cx, cy) : null;
  if (sg) { sg.addColorStop(0, "rgba(90,255,200,0)"); sg.addColorStop(.095, "rgba(90,255,200,.35)"); sg.addColorStop(.1, "rgba(90,255,200,0)"); g.fillStyle = sg; g.beginPath(); g.arc(cx, cy, R, 0, 7); g.fill(); }
  g.fillStyle = "#ffffff"; g.beginPath(); g.moveTo(cx, cy - 26); g.lineTo(cx + 14, cy + 18); g.lineTo(cx - 14, cy + 18); g.closePath(); g.fill();
  g.font = "34px PS"; g.fillStyle = "#5fe7ff"; g.textAlign = "left"; g.fillText("SONAR · 360°", 80, 300); g.textAlign = "right"; g.fillText("DERİNLİK 0–200 m", 1000, 300);
  g.textAlign = "center"; g.font = "44px AN"; g.fillStyle = "#ffb21a"; g.fillText("SÜRÜ", sx, sy - 120); g.restore(); }
const _apply5 = apply; apply = (st, T) => { _apply5(st, T);
  if (!st.splitB && st.set !== "uw" && st.set !== "sonar") { sea.visible = true; sky.visible = true; }
  HERO.visible = false;
  TOON.visible = false;
  if (st.set === "sonar") { scene.background = new THREE.Color(0x020b14); [sea, sky, bed, abyss, uwBed, ceil, GOD, PLK, BUB, net, FLO, RINGB].forEach(o => o.visible = false); placeTuna({ tuna: "hide" }, T); sonar(T, st.sonarT); }
};
