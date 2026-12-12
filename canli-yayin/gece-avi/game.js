// GECE AVI — Tıkla Bakalım TikTok canlı yayın oyunu (3D). Hediye = av, 4 bölge takımı yarışır.
// Olaylar TikFinity'nin yerel WebSocket'inden gelir (varsayılan ws://localhost:21213/). ?ws=... ile değişir.
// Adres parametreleri: ?demo=1 (sahte izleyiciler) · ?test=1 (test paneli) · ?tur=300 (tur saniyesi) · ?hedef=5000 (beğeni hedefi) · ?ses=0
import * as THREE from "three";
import { RoomEnvironment } from "./lib/RoomEnvironment.js";

const Q = new URLSearchParams(location.search);
const CFG = { ws: Q.get("ws") || "ws://localhost:21213/", tur: +(Q.get("tur") || 300), hedef: +(Q.get("hedef") || 5000), demo: Q.get("demo") === "1", ses: Q.get("ses") !== "0" };
const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), lerp = (a, b, t) => a + (b - a) * t, sm = t => { t = clamp(t); return t * t * (3 - 2 * t); };
const eo = t => 1 - Math.pow(1 - clamp(t), 3), back = t => { t = clamp(t); const s = 1.7, v = t - 1; return 1 + (s + 1) * v * v * v + s * v * v; };
const V = (x, y, z) => new THREE.Vector3(x, y, z), rnd = Math.random;

// ------------------------------------------------------------------ ekran ölçeği (OBS / LIVE Studio penceresine sığdır)
const wrap = document.getElementById("wrap");
function fit() { const s = Math.min(innerWidth / 1080, innerHeight / 1920); wrap.style.transform = `scale(${s})`; wrap.style.marginLeft = (innerWidth - 1080 * s) / 2 + "px"; }
addEventListener("resize", fit); fit();
// telefonda (Mobil oyun yayını) ekrana bir dokunuş → tam ekran: adres çubuğu ve tuşlar gizlenir
addEventListener("pointerdown", e => { const d = document.documentElement; if (e.target.closest && e.target.closest("#test")) return; if (!document.fullscreenElement && d.requestFullscreen) d.requestFullscreen({ navigationUI: "hide" }).then(() => screen.orientation && screen.orientation.lock && screen.orientation.lock("portrait").catch(() => {})).catch(() => {}); });

// ------------------------------------------------------------------ 3D sahne
const renderer = new THREE.WebGLRenderer({ canvas: document.getElementById("gl"), antialias: true });
renderer.setSize(1080, 1920, false); renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.toneMappingExposure = 1.0; renderer.outputColorSpace = THREE.SRGBColorSpace;
const scene = new THREE.Scene(); scene.fog = new THREE.FogExp2(0x16304f, .0055);
{ const pm = new THREE.PMREMGenerator(renderer); scene.environment = pm.fromScene(new RoomEnvironment(), .04).texture; }
const camera = new THREE.PerspectiveCamera(56, 1080 / 1920, .5, 9000);
scene.add(new THREE.HemisphereLight(0x8fb0e0, 0x0a1420, .7));
const moonL = new THREE.DirectionalLight(0xbcd2ff, 1.4); moonL.position.set(-300, 400, -500); scene.add(moonL);
const DOT = (() => { const c = document.createElement("canvas"); c.width = c.height = 64; const g = c.getContext("2d"); const r = g.createRadialGradient(32, 32, 0, 32, 32, 32);
  r.addColorStop(0, "rgba(255,255,255,1)"); r.addColorStop(.4, "rgba(255,255,255,.5)"); r.addColorStop(1, "rgba(255,255,255,0)"); g.fillStyle = r; g.fillRect(0, 0, 64, 64); return new THREE.CanvasTexture(c); })();

// gökyüzü
const sky = new THREE.Mesh(new THREE.SphereGeometry(8000, 32, 16), new THREE.ShaderMaterial({ side: THREE.BackSide, depthWrite: false, fog: false,
  uniforms: { uTop: { value: new THREE.Color(0x040a18) }, uHor: { value: new THREE.Color(0x1b3556) } },
  vertexShader: `varying vec3 vD; void main(){ vD = normalize(position); gl_Position = projectionMatrix*modelViewMatrix*vec4(position,1.); }`,
  fragmentShader: `uniform vec3 uTop,uHor; varying vec3 vD; void main(){ float h = clamp(vD.y,0.,1.); gl_FragColor = vec4(mix(uHor, uTop, pow(h,.5)),1.); }` }));
sky.renderOrder = -10; scene.add(sky);
const STARS = new THREE.Points(new THREE.BufferGeometry(), new THREE.PointsMaterial({ color: 0xffffff, size: 2.4, map: DOT, transparent: true, fog: false, sizeAttenuation: false, depthWrite: false }));
{ const p = []; for (let i = 0; i < 500; i++) { const a = (rnd() - .5) * 1.8, e = .06 + rnd() * .7; p.push(Math.sin(a) * Math.cos(e) * 3000, Math.sin(e) * 3000, -Math.cos(a) * Math.cos(e) * 3000); } STARS.geometry.setAttribute("position", new THREE.Float32BufferAttribute(p, 3)); }
STARS.frustumCulled = false; scene.add(STARS);
const moon = new THREE.Mesh(new THREE.CircleGeometry(1, 48), new THREE.MeshBasicMaterial({ color: 0xfff6dc, fog: false })); scene.add(moon);
const moonHalo = new THREE.Mesh(new THREE.CircleGeometry(1, 48), new THREE.MeshBasicMaterial({ color: 0x6f8fc4, transparent: true, opacity: .14, fog: false, depthWrite: false })); scene.add(moonHalo);

// deniz (Gerstner dalgaları)
const WAVES = [[1, .2, 60, .9], [.7, .6, 34, .55], [-.3, 1, 21, .35], [.9, -.5, 13, .2], [.2, .9, 8, .12]];
const seaU = { uT: { value: 0 }, uAmp: { value: .7 }, uDeep: { value: new THREE.Color(0x07304e) }, uHor: { value: new THREE.Color(0x1b3556) }, uTop: { value: new THREE.Color(0x040a18) },
  uSun: { value: V(-.35, .32, -.7) }, uSunC: { value: new THREE.Color(0x9fbcff) }, uFogC: { value: new THREE.Color(0x16304f) }, uFogD: { value: .0055 } };
const waveGLSL = `uniform float uT,uAmp; vec3 gerst(vec2 p, out vec3 N){ vec3 o = vec3(p.x,0.,p.y); vec3 n = vec3(0.,1.,0.);
  ${WAVES.map(([dx, dz, L, a]) => `{ vec2 d=normalize(vec2(${dx.toFixed(2)},${dz.toFixed(2)})); float k=6.2832/${L.toFixed(1)}; float A=${a.toFixed(2)}*uAmp; float f=k*(dot(d,p)-sqrt(9.8/k)*uT);
    o.x+=.5*d.x*A*cos(f); o.z+=.5*d.y*A*cos(f); o.y+=A*sin(f); n.x-=d.x*k*A*cos(f); n.z-=d.y*k*A*cos(f); }`).join("\n")} N = normalize(n); return o; }`;
const seaGeo = new THREE.PlaneGeometry(2400, 2400, 260, 260); seaGeo.rotateX(-Math.PI / 2);
const sea = new THREE.Mesh(seaGeo, new THREE.ShaderMaterial({ uniforms: seaU, transparent: true,
  vertexShader: `${waveGLSL} varying vec3 vW; varying vec3 vN; void main(){ vec4 w = modelMatrix*vec4(position,1.); vec3 N; vec3 g = gerst(w.xz,N); vW = g; vN = N; gl_Position = projectionMatrix*viewMatrix*vec4(g,1.); }`,
  fragmentShader: `uniform vec3 uDeep,uHor,uTop,uSun,uSunC,uFogC; uniform float uFogD; varying vec3 vW; varying vec3 vN;
  void main(){ vec3 N = normalize(vN); vec3 Vv = normalize(cameraPosition - vW); float fr = .03 + .97*pow(1.-max(dot(N,Vv),0.),5.);
    vec3 R = reflect(-Vv,N); vec3 sk = mix(uHor,uTop,pow(clamp(R.y,0.,1.),.6)); float d0 = length(cameraPosition - vW);
    vec3 c = mix(mix(uDeep*1.5+vec3(0.,.05,.07), uDeep, clamp(d0/700.,0.,1.)), sk, fr*.85);
    vec3 L = normalize(uSun); c += uSunC*pow(max(dot(reflect(-L,N),Vv),0.),200.)*1.6;
    c = mix(c, uFogC, clamp(1.-exp(-uFogD*d0),0.,1.)); gl_FragColor = vec4(c,.62); }` }));
sea.frustumCulled = false; sea.renderOrder = 2; scene.add(sea);
function waveY(x, z, t) { let y = 0; for (const [dx, dz, L, a] of WAVES) { const l = Math.hypot(dx, dz), k = 6.2832 / L; y += a * .7 * Math.sin(k * ((dx * x + dz * z) / l - Math.sqrt(9.8 / k) * t)); } return y; }
const abyss = new THREE.Mesh(new THREE.PlaneGeometry(4000, 4000), new THREE.MeshBasicMaterial({ color: 0x0a3152 })); abyss.rotation.x = -Math.PI / 2; abyss.position.y = -40; scene.add(abyss);
const moonPath = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.MeshBasicMaterial({ map: DOT, color: 0xbfd8ff, transparent: true, opacity: .45, depthWrite: false, blending: THREE.AdditiveBlending })); moonPath.rotation.x = -Math.PI / 2; moonPath.renderOrder = 4; scene.add(moonPath);

// tekne
function makeBoat(stripe) {
  const g = new THREE.Group(); const NS = 34, NK = 16, pos = [], col = [], idx = []; const X0 = -12, X1 = 13;
  const cRed = new THREE.Color(0x7d1a17), cWhite = new THREE.Color(0xeef1f3), cStr = new THREE.Color(stripe);
  for (let i = 0; i <= NS; i++) { const u = i / NS, x = lerp(X0, X1, u); const bow = clamp((u - .62) / .38), w = 4.3 * (1 - Math.pow(bow, 1.8)) * (u < .1 ? .88 + u * 1.2 : 1) + .15;
    const deck = 2.0 + 1.4 * Math.pow(bow, 2), keel = -2.3 + 1.2 * Math.pow(bow, 2.2);
    for (let k = 0; k <= NK; k++) { const th = lerp(-Math.PI / 2, Math.PI / 2, k / NK), z = w * Math.sin(th), y = deck - (deck - keel) * Math.pow(Math.cos(th), .55); pos.push(x, y, z); const c = y < -.25 ? cRed : (y > deck - .55 ? cStr : cWhite); col.push(c.r, c.g, c.b); } }
  for (let i = 0; i < NS; i++) for (let k = 0; k < NK; k++) { const a = i * (NK + 1) + k, b = a + NK + 1; idx.push(a, b, a + 1, b, b + 1, a + 1); }
  const hg = new THREE.BufferGeometry(); hg.setAttribute("position", new THREE.Float32BufferAttribute(pos, 3)); hg.setAttribute("color", new THREE.Float32BufferAttribute(col, 3)); hg.setIndex(idx); hg.computeVertexNormals();
  g.add(new THREE.Mesh(hg, new THREE.MeshStandardMaterial({ vertexColors: true, roughness: .55, metalness: .05, side: THREE.DoubleSide })));
  const deck = new THREE.Mesh(new THREE.BoxGeometry(22, .3, 7.6), new THREE.MeshStandardMaterial({ color: 0x8a6a4a, roughness: .9 })); deck.position.set(-.5, 1.9, 0); g.add(deck);
  const white = new THREE.MeshStandardMaterial({ color: 0xf2f4f5, roughness: .45 });
  const cab = new THREE.Mesh(new THREE.BoxGeometry(6.5, 3.4, 5.2), white); cab.position.set(3.5, 3.8, 0); g.add(cab);
  const cab2 = new THREE.Mesh(new THREE.BoxGeometry(4.6, 2.2, 4.4), white); cab2.position.set(4, 6.5, 0); g.add(cab2);
  const win = new THREE.Mesh(new THREE.BoxGeometry(4.7, .9, 4.5), new THREE.MeshStandardMaterial({ color: 0x0d1720, roughness: .1, metalness: .6 })); win.position.set(4.05, 6.8, 0); g.add(win);
  const roof = new THREE.Mesh(new THREE.BoxGeometry(5.2, .25, 5), new THREE.MeshStandardMaterial({ color: stripe, roughness: .5 })); roof.position.set(4, 7.7, 0); g.add(roof);
  const steel = new THREE.MeshStandardMaterial({ color: 0x5b6670, metalness: .7, roughness: .4 });
  const mast = new THREE.Mesh(new THREE.CylinderGeometry(.18, .25, 9, 8), steel); mast.position.set(6.5, 12, 0); g.add(mast);
  const drum = new THREE.Mesh(new THREE.CylinderGeometry(1.5, 1.5, 4.2, 18), new THREE.MeshStandardMaterial({ color: 0x2f6b4f, roughness: .9 })); drum.rotation.x = Math.PI / 2; drum.position.set(-6.5, 3.6, 0); g.add(drum);
  const lamp = new THREE.Mesh(new THREE.SphereGeometry(.8, 12, 8), new THREE.MeshBasicMaterial({ color: 0xfff0c0 })); lamp.position.set(-3, 9, 0); g.add(lamp);
  const pl = new THREE.PointLight(0xffc070, 450, 0, 1.6); pl.position.set(0, 10, 0); g.add(pl); g.userData.light = pl;
  g.scale.setScalar(.8); return g; }
// palamut
function palGeo() { const P = [], C = [], push = (a, b, c, ca, cb, cc) => { P.push(...a, ...b, ...c); C.push(...ca, ...cb, ...cc); };
  const NS = 24, NK = 12, L0 = -1.1, L1 = 1.3, R = u => .03 + .27 * Math.pow(Math.sin(Math.PI * Math.pow(u, .82)), .9);
  const pt = (u, k) => { const x = lerp(L0, L1, u), r = R(u), th = k / NK * Math.PI * 2; return [x, Math.sin(th) * r, Math.cos(th) * r * .6]; };
  const col = (p, u) => { const h = p[1] / (R(u) + 1e-4); return h > .2 ? [.25, .45, .7] : h > -.2 ? [.8, .88, .95] : [1, 1, 1]; };
  for (let i = 0; i < NS; i++) for (let k = 0; k < NK; k++) { const u0 = i / NS, u1 = (i + 1) / NS, a = pt(u0, k), b = pt(u1, k), c = pt(u1, k + 1), d = pt(u0, k + 1); push(a, b, c, col(a, u0), col(b, u1), col(c, u1)); push(a, c, d, col(a, u0), col(c, u1), col(d, u0)); }
  P.push(-1.08, 0, 0, -1.5, .5, 0, -1.26, 0, 0, -1.08, 0, 0, -1.26, 0, 0, -1.5, -.5, 0); for (let i = 0; i < 6; i++) C.push(.3, .5, .75);
  const g = new THREE.BufferGeometry(); g.setAttribute("position", new THREE.Float32BufferAttribute(P, 3)); g.setAttribute("color", new THREE.Float32BufferAttribute(C, 3)); g.computeVertexNormals(); return g; }
const PALG = palGeo(), NS_ = 420;
const SCH = new THREE.InstancedMesh(PALG, new THREE.MeshStandardMaterial({ vertexColors: true, metalness: .5, roughness: .25, emissive: 0x2a6aa0, emissiveIntensity: .9, side: THREE.DoubleSide }), NS_); SCH.frustumCulled = false; scene.add(SCH);
const SI = []; for (let i = 0; i < NS_; i++) SI.push([rnd(), rnd(), rnd(), rnd()]);
const schoolGlow = new THREE.Mesh(new THREE.SphereGeometry(1, 32, 16), new THREE.MeshBasicMaterial({ color: 0x3fd0ff, transparent: true, opacity: .16, depthWrite: false, blending: THREE.AdditiveBlending })); schoolGlow.scale.set(14, 3.5, 9); scene.add(schoolGlow);
const beam = new THREE.Mesh(new THREE.CylinderGeometry(1.2, 5.5, 1, 24, 1, true), new THREE.MeshBasicMaterial({ color: 0xff4b4b, transparent: true, opacity: .22, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide })); scene.add(beam);
// zıplayan balıklar (hediyeler)
const FISHM = new THREE.MeshStandardMaterial({ vertexColors: true, metalness: .6, roughness: .25, side: THREE.DoubleSide, emissive: 0x0a1830, envMapIntensity: 1.5 });
const jumpers = []; // {mesh, t0, from, to, size, big}
const SPL = []; // sıçrama parçacıkları
function splash(p, n = 120, big = false) { const g = new THREE.BufferGeometry(), arr = []; const vel = [];
  for (let i = 0; i < n; i++) { arr.push(p.x, .2, p.z); const a = rnd() * 6.283, s = (big ? 9 : 4) * (.4 + rnd() * .8); vel.push(Math.cos(a) * s, (big ? 22 : 12) * (.5 + rnd()), Math.sin(a) * s); }
  g.setAttribute("position", new THREE.Float32BufferAttribute(arr, 3)); const m = new THREE.Points(g, new THREE.PointsMaterial({ color: 0xdff6ff, size: big ? 1.1 : .7, map: DOT, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending }));
  m.frustumCulled = false; scene.add(m); SPL.push({ m, vel, t0: now(), p: p.clone() }); }
// ağ (tur sonu)
const NETF = new THREE.InstancedMesh(new THREE.SphereGeometry(.7, 8, 6), new THREE.MeshStandardMaterial({ color: 0xffb21a, roughness: .5, emissive: 0x3a2400 }), 60); NETF.frustumCulled = false; scene.add(NETF);

// ------------------------------------------------------------------ oyun durumu
const PORTS = [ // [bölge, renk, kısa ad]
  ["DOĞU KARADENİZ", "#1fbf5b", "D. KARADENİZ"], ["BATI KARADENİZ", "#2f7bff", "B. KARADENİZ"], ["MARMARA", "#e3141b", "MARMARA"], ["EGE-AKDENİZ", "#ffb01f", "EGE-AKDENİZ"]];
const norm = s => s.toLocaleUpperCase("tr-TR").replace(/[^A-ZÇĞİÖŞÜ]/g, "");
const asc = s => s.replace(/Ç/g, "C").replace(/Ğ/g, "G").replace(/İ/g, "I").replace(/Ö/g, "O").replace(/Ş/g, "S").replace(/Ü/g, "U");
const CITIES = {
  "DOĞU KARADENİZ": ["RİZE", "TRABZON", "ARTVİN", "GİRESUN", "ORDU", "HOPA", "ÇAYELİ", "PAZAR", "ARDEŞEN", "FINDIKLI", "AKÇAABAT", "SÜRMENE", "OF", "GÜMÜŞHANE", "BAYBURT"],
  "BATI KARADENİZ": ["SAMSUN", "SİNOP", "KASTAMONU", "ZONGULDAK", "BARTIN", "AMASRA", "İNEBOLU", "DÜZCE", "AKÇAKOCA", "KARASU", "SAKARYA", "BOLU", "ÇORUM", "AMASYA", "TOKAT", "KARABÜK"],
  "MARMARA": ["İSTANBUL", "TEKİRDAĞ", "KOCAELİ", "İZMİT", "BURSA", "BALIKESİR", "ÇANAKKALE", "YALOVA", "BANDIRMA", "ERDEK", "GELİBOLU", "EDİRNE", "KIRKLARELİ", "MUDANYA", "GEMLİK", "AYVALIK"],
  "EGE-AKDENİZ": ["İZMİR", "MUĞLA", "AYDIN", "ANTALYA", "MERSİN", "BODRUM", "FETHİYE", "MARMARİS", "DATÇA", "KUŞADASI", "ÇEŞME", "FOÇA", "DİKİLİ", "KAŞ", "ALANYA", "ADANA", "HATAY", "İSKENDERUN", "MANİSA", "DENİZLİ"]};
const CITY = {}; for (const [r, cs] of Object.entries(CITIES)) for (const c of cs) CITY[c] = r;
const CITYKEYS = Object.keys(CITY).sort((a, b) => b.length - a.length);
const REGKEY = { DOĞUKARADENİZ: "DOĞU KARADENİZ", DOGUKARADENIZ: "DOĞU KARADENİZ", BATIKARADENİZ: "BATI KARADENİZ", BATIKARADENIZ: "BATI KARADENİZ", MARMARA: "MARMARA", EGE: "EGE-AKDENİZ", AKDENİZ: "EGE-AKDENİZ", AKDENIZ: "EGE-AKDENİZ", EGEAKDENİZ: "EGE-AKDENİZ" };
const PORT = {}; PORTS.forEach(([n, c, sh]) => PORT[n] = { name: n, short: sh, css: c, col: new THREE.Color(c), round: 0, night: 0, members: 0, boat: null, slot: -1, lastAct: 0, cities: {}, topCity: null });
const cap1 = c => c.charAt(0) + c.slice(1).toLocaleLowerCase("tr-TR");
const USERS = {}; // id -> {nick, port, night, round, rank}
const RANKS = [[0, "MİÇO"], [10, "TAYFA"], [50, "AĞCI"], [150, "REİS"], [400, "KAPTAN"], [1000, "AMİRAL"]];
const rankOf = k => RANKS.filter(r => k >= r[0]).pop()[1];
const FISH = [ // [minDiamond, ad, kasa, boy]
  [0, "HAMSİ", 1, 1.2], [2, "İSTAVRİT", 3, 1.6], [10, "PALAMUT", 10, 2.4], [30, "TORİK", 20, 3.2], [100, "LÜFER", 30, 3.6], [200, "KALKAN", 50, 4.2], [500, "ORKİNOS", 100, 7]];
const fishOf = d => FISH.filter(f => d >= f[0]).pop();
const S = { roundNo: 1, roundStart: 0, likes: 0, goal: CFG.hedef, poyrazUntil: 0, lodosUntil: 0, lodosDir: 0, captain: null, ended: 0, winner: null, lastGift: 0, nextIdle: 15, quiz: null, shake: 0 };
const now = () => performance.now() / 1000;
const popups = [], toasts = [], welcomes = [];
// duyurular sırayla, tek tek çıkar (üst üste binmesin); kuyrukta en fazla 3 bekler
function toast(txt, col = "#ffd23a", dur = 3.2) { const t = now(); for (let i = toasts.length - 1; i >= 0; i--) if (t - toasts[i].t0 > toasts[i].dur) toasts.splice(i, 1);
  if (toasts.length > 3) toasts.splice(1, 1); const prev = toasts[toasts.length - 1]; toasts.push({ txt, col, t0: prev ? Math.max(t, prev.t0 + prev.dur) : t, dur: toasts.length ? Math.min(dur, 2.4) : dur }); }
function user(d) { const id = d.uniqueId || d.userId || d.nickname || "misafir"; let u = USERS[id]; if (!u) { u = USERS[id] = { id, nick: (d.nickname || id).slice(0, 18), port: null, city: null, night: 0, round: 0, rank: "MİÇO", seen: now() }; welcome(u); } return u; }
function welcome(u) { welcomes.push({ txt: `Hoş geldin ${u.nick}! ⚓ Şehrini yaz, bölge takımına katıl.`, t0: now() }); if (welcomes.length > 2) welcomes.shift(); }
// sohbetten şehir bul: tek kelime şehir adı (OF gibi kısa adlar ancak mesajın tamamıysa)
function findPort(text) { const words = (text || "").toLocaleUpperCase("tr-TR").split(/[^A-ZÇĞİÖŞÜa-zçğıöşü]+/).filter(Boolean).map(norm); const whole = norm(text || "");
  if (REGKEY[whole]) return { region: REGKEY[whole], city: null };
  for (const c of CITYKEYS) { const n = norm(c), a = asc(n); if (c.length <= 3 ? (whole === n || whole === a) : words.some(w => w === n || w === a || (n.length >= 5 && (w.startsWith(n) || w.startsWith(a))))) return { region: CITY[c], city: c }; }
  return null; }
function cityAdd(P, c, k) { if (!c) return; P.cities[c] = (P.cities[c] || 0) + k; const top = Object.entries(P.cities).sort((a, b) => b[1] - a[1])[0];
  if (top && top[1] > 0 && top[0] !== P.topCity) { const old = P.topCity; P.topCity = top[0]; if (old && !S.ended) toast(`${P.short}: ${cap1(top[0])} öne geçti, ${cap1(old)} geride!`, P.css, 3.2); } }
function joinPort(u, f) { const p = f.region, c = f.city || u.city && CITY[u.city] === p && u.city || null; if (u.port === p && u.city === c) { if (!(now() - (u.sameT || -99) < 20)) { u.sameT = now(); toast(`${u.nick} zaten ${p} ekibinde ⚓`, PORT[p].css, 2); } return; } const live = !S.ended;
  if (u.port) { const O = PORT[u.port]; O.members--; if (live) { O.round -= u.round; cityAdd(O, u.city, -u.round); } O.night -= u.night; }
  u.port = p; u.city = c; const P = PORT[p]; P.members++; P.lastAct = now(); if (live) { P.round += u.round; cityAdd(P, c, u.round); } P.night += u.night;
  toast(`${u.nick}${c ? " (" + cap1(c) + ")" : ""} ${p} ekibine katıldı!`, P.css, 2.6); }
function onChat(d) { const u = user(d); const p = findPort(d.comment || ""); if (p) joinPort(u, p);
  if (S.quiz && !S.quiz.done && norm(d.comment || "").includes(norm(S.quiz.a))) { S.quiz.done = true; addKasa(u, 5, "DOĞRU CEVAP"); toast(`✅ ${u.nick} bildi: ${S.quiz.a}! +5 kasa`, "#1fbf5b", 4); } }
function addKasa(u, k, why) { const live = !S.ended; u.night += k; if (live) u.round += k; if (u.port) { if (live) { PORT[u.port].round += k; cityAdd(PORT[u.port], u.city, k); } PORT[u.port].night += k; PORT[u.port].lastAct = now(); }
  const r = rankOf(u.night); if (r !== u.rank) { u.rank = r; if (r !== "MİÇO" && r !== "TAYFA") toast(`⭐ ${u.nick} ${r} oldu!`, "#ffd23a", 3.5); }
  const top = Object.values(USERS).sort((a, b) => b.night - a.night)[0]; if (top && top.night > 0 && S.captain !== top.id) { const old = S.captain && USERS[S.captain]; S.captain = top.id; if (old) toast(`⚓ ${top.nick} dümeni ${old.nick}'dan aldı!`, "#ffd23a", 4); } }
function onGift(d) {
  if (d.giftType === 1 && d.repeatEnd === false) return; // seri hediye: bitince say
  const u = user(d); const dia = (d.diamondCount || 1), rep = Math.max(1, d.repeatCount || 1); const f = fishOf(dia * Math.min(rep, 1) || dia);
  const mul = now() < S.poyrazUntil ? 2 : 1; const k = f[2] * rep * mul; addKasa(u, k);
  popups.push({ u, fish: f, k, rep, t0: now(), big: f[2] >= 30, gift: d.giftName || "Hediye" }); if (popups.length > 3) popups.shift();
  S.lastGift = now(); S.nextIdle = 25 + rnd() * 10;
  if (!u.port) welcomes.push({ txt: `${u.nick}, şehrini yaz ki avın bölgene yazılsın!`, t0: now() });
  launchFish(u.port, f, Math.min(rep, 6)); beep(f[2] >= 30 ? "big" : "gift"); if (f[2] >= 100) S.shake = now();
}
function onLike(d) { const n = d.likeCount || 1; S.likes += n; if (S.likes >= S.goal) { S.likes -= S.goal; S.goal = Math.round(S.goal * 1.3 / 100) * 100; toast("🎉 GIRGIR AĞI DOLDU! Hepinize teşekkürler!", "#ff2d55", 5); confetti(now()); beep("win"); } }
function onFollow(d) { const u = user(d); toast(`➕ ${u.nick} kaptanlarımıza katıldı! ⛵`, "#2f7bff", 3); }

// ------------------------------------------------------------------ tekneler ve yuvalar
const SLOTS = [[-27, -46, .7], [27, -44, 2.4], [-25, -2, -.5], [25, 2, -2.6]];
PORTS.forEach(([n], i) => { const P = PORT[n]; const b = makeBoat(P.col.getHex()); scene.add(b); P.boat = b; P.slot = i; P.enter = 0; });
const shoal = { x: 0, z: -18 };
function boatPos(P) { const [x, z, h] = SLOTS[P.slot]; return { x, z, h }; }

// ------------------------------------------------------------------ zıplayan balık
function launchFish(port, f, n) { const P = port && PORT[port]; const start = P && P.boat ? V(P.boat.position.x * .6 + shoal.x * .4, 0, P.boat.position.z * .6 + shoal.z * .4) : V(shoal.x, 0, shoal.z);
  for (let i = 0; i < n; i++) { const m = new THREE.Mesh(PALG, FISHM); const s = f[3] * (f[2] >= 100 ? 1 : 1); m.scale.setScalar(s); scene.add(m);
    const a = rnd() * 6.283, r = 2 + rnd() * 4; jumpers.push({ m, t0: now() + i * .18, p0: start.clone().add(V(Math.cos(a) * r, 0, Math.sin(a) * r)), h: 6 + f[3] * 2.2, dur: 1.0 + f[3] * .08, dir: rnd() * 6.283, big: f[2] >= 100 }); } }
// konfeti (2D)
let confT = -99; function confetti(t) { confT = t; }

// ------------------------------------------------------------------ olaylar (sessiz anlarda da hareket)
const QUIZ = [["Palamudun en büyüğüne ne denir?", "TORİK"], ["Hamsi en çok hangi denizde avlanır?", "KARADENİZ"], ["Kalkan balığı nerede yaşar: yüzeyde mi dipte mi?", "DİP"],
  ["Gırgır ağı sürünün etrafını ne şekilde çevirir?", "DAİRE"], ["Lüferin küçüğüne ne denir?", "ÇİNEKOP"], ["Orkinosun en büyükleri kaç kiloya çıkar: 50 mi 500 mü?", "500"]];
function event(kind) { const t = now();
  if (kind === "poyraz") { S.poyrazUntil = t + 30; toast("🌬️ POYRAZ ÇIKTI! 30 saniye AV 2 KAT!", "#22c1ff", 4); beep("wind"); }
  if (kind === "lodos") { S.lodosUntil = t + 20; S.lodosDir = rnd() * 6.283; toast("🌊 LODOS! Sürü kaçıyor!", "#2f7bff", 3.5); beep("wind"); }
  if (kind === "yunus") { S.dolphins = t; toast("🐬 Yunus sürüsü geçiyor!", "#7ad1ff", 3); }
  if (kind === "quiz") { const q = QUIZ[Math.floor(rnd() * QUIZ.length)]; S.quiz = { q: q[0], a: q[1], t0: t, done: false }; }
}
function idleTick(t) { if (t - S.lastGift > S.nextIdle && t - S.lastIdle > 20) { S.lastIdle = t; const k = ["poyraz", "lodos", "yunus", "quiz", "quiz"][Math.floor(rnd() * 5)]; event(k); } }
S.lastIdle = 0;

// ------------------------------------------------------------------ tur
function roundTime(t) { return Math.max(0, CFG.tur - (t - S.roundStart)); }
function endRound(t) { const w = Object.values(PORT).filter(p => p.round > 0).sort((a, b) => b.round - a.round)[0]; S.ended = t; S.winner = w ? { name: w.name, k: w.round, css: w.css, city: w.topCity } : null; beep("win"); confetti(t); }
function newRound(t) { S.roundNo++; S.roundStart = t; S.ended = 0; S.winner = null; for (const p of Object.values(PORT)) { p.round = 0; p.cities = {}; p.topCity = null; } for (const u of Object.values(USERS)) u.round = 0; S.howT = t; }

// ------------------------------------------------------------------ ses (WebAudio, yumuşak)
let AC = null; function beep(kind) { if (!CFG.ses) return; try { AC = AC || new AudioContext(); const t = AC.currentTime; const o = AC.createOscillator(), g = AC.createGain(); o.connect(g); g.connect(AC.destination);
  const f = { gift: [880, 1320], big: [220, 660], win: [523, 1046], wind: [180, 90] }[kind] || [600, 900]; o.type = kind === "wind" ? "sawtooth" : "triangle"; o.frequency.setValueAtTime(f[0], t); o.frequency.exponentialRampToValueAtTime(f[1], t + .25);
  g.gain.setValueAtTime(.0001, t); g.gain.exponentialRampToValueAtTime(kind === "wind" ? .04 : .12, t + .02); g.gain.exponentialRampToValueAtTime(.0001, t + (kind === "win" ? .9 : .35)); o.start(t); o.stop(t + 1); } catch (e) { } }

// ------------------------------------------------------------------ TikFinity bağlantısı
const stEl = document.getElementById("st"); let wsOK = false;
function connect() { let ws; try { ws = new WebSocket(CFG.ws); } catch (e) { setTimeout(connect, 3000); return; }
  ws.onopen = () => { wsOK = true; stEl.textContent = "TikFinity bağlı ✓"; };
  ws.onclose = () => { wsOK = false; stEl.textContent = "bağlı değil (3 sn sonra tekrar)"; setTimeout(connect, 3000); };
  ws.onerror = () => { };
  ws.onmessage = e => { let m; try { m = JSON.parse(e.data); } catch (_) { return; } const ev = String(m.event || m.type || "").toLowerCase(); let d = m.data || m;
    // farklı biçimler: kullanıcı bilgisi data.user içinde de gelebilir
    if (d.user && typeof d.user === "object") d = { ...d.user, ...d, uniqueId: d.uniqueId || d.user.uniqueId || d.user.userId, nickname: d.nickname || d.user.nickname };
    if (d.giftDetails && !d.diamondCount) d.diamondCount = d.giftDetails.diamondCount; if (d.giftDetails && !d.giftName) d.giftName = d.giftDetails.giftName;
    if (ev) { stEl.textContent = "TikFinity bağlı ✓ · son olay: " + ev; }
    if (ev === "chat" || ev === "comment") onChat(d); else if (ev === "gift") onGift(d); else if (ev === "like") onLike(d);
    else if (ev === "follow" || (ev === "social" && /follow/i.test(d.displayType || ""))) onFollow(d); else if (ev === "member" || ev === "join") user(d); }; }
connect();

// ------------------------------------------------------------------ test paneli + demo
const panel = document.getElementById("test"); if (Q.get("test") === "1") panel.style.display = "flex";
addEventListener("keydown", e => { if (e.key === "t" || e.key === "T") panel.style.display = panel.style.display === "flex" ? "none" : "flex"; });
const NAMES = ["Ayşe", "Mehmet", "Ali", "Zeynep", "Kemal", "Fatma", "Hasan", "Elif", "Murat", "Emre", "Selin", "Burak", "Deniz", "Reis Osman", "Kaptan Yusuf"];
const fake = () => { const n = NAMES[Math.floor(rnd() * NAMES.length)]; return { uniqueId: n, nickname: n }; };
const DEMOC = ["RİZE", "TRABZON", "SAMSUN", "SİNOP", "İSTANBUL", "ÇANAKKALE", "İZMİR", "BODRUM", "ANTALYA", "ORDU", "BURSA", "ZONGULDAK"]; const fakePort = () => DEMOC[Math.floor(rnd() * DEMOC.length)];
const ACT = {
  join: () => { const d = fake(); onChat({ ...d, comment: fakePort() }); },
  rose: () => onGift({ ...fake(), diamondCount: 1, repeatCount: 1 + Math.floor(rnd() * 3), giftName: "Gül" }),
  mid: () => onGift({ ...fake(), diamondCount: 10 + Math.floor(rnd() * 40), repeatCount: 1, giftName: "Hediye" }),
  big: () => onGift({ ...fake(), diamondCount: 100 + Math.floor(rnd() * 300), repeatCount: 1, giftName: "Büyük hediye" }),
  orca: () => onGift({ ...fake(), diamondCount: 1000, repeatCount: 1, giftName: "Aslan" }),
  like: () => onLike({ likeCount: 300 }), follow: () => onFollow(fake()),
  poyraz: () => event("poyraz"), lodos: () => event("lodos"), quiz: () => event("quiz"), end: () => { S.roundStart = now() - CFG.tur; },
  demo: () => { CFG.demo = !CFG.demo; },
};
panel.addEventListener("click", e => { const a = e.target.dataset && e.target.dataset.a; if (a && ACT[a]) ACT[a](); });
let demoNext = 0;
function demoTick(t) { if (!CFG.demo || t < demoNext) return; demoNext = t + .6 + rnd() * 1.6; const r = rnd();
  if (r < .3) ACT.join(); else if (r < .62) { const d = fake(); if (!USERS[d.uniqueId] || !USERS[d.uniqueId].port) onChat({ ...d, comment: fakePort() }); onGift({ ...d, diamondCount: 1, repeatCount: 1 + Math.floor(rnd() * 4) }); }
  else if (r < .8) { const d = fake(); onGift({ ...d, diamondCount: 10 + Math.floor(rnd() * 60), repeatCount: 1 }); } else if (r < .9) onLike({ likeCount: 50 + Math.floor(rnd() * 200) });
  else if (r < .96) { const d = fake(); onGift({ ...d, diamondCount: 100 + Math.floor(rnd() * 300), repeatCount: 1 }); } else onGift({ ...fake(), diamondCount: 1000, repeatCount: 1 }); }

// ------------------------------------------------------------------ HUD (2D)
const hud = document.getElementById("hud"), G = hud.getContext("2d");
function rr(x, y, w, h, r) { G.beginPath(); G.roundRect(x, y, w, h, r); }
function gold(y0, y1) { const g = G.createLinearGradient(0, y0, 0, y1); g.addColorStop(0, "#fff6c2"); g.addColorStop(.45, "#ffd23a"); g.addColorStop(.55, "#f3a50a"); g.addColorStop(1, "#ffdf6b"); return g; }
function T(s, x, y, size, fill, stroke = "#000", sw = 8, al = "center", font = "AN") { G.save(); G.font = `${size}px ${font}`; G.textAlign = al; G.lineJoin = "round";
  if (sw) { G.shadowColor = "rgba(0,0,0,.6)"; G.shadowBlur = 16; G.shadowOffsetY = 5; G.lineWidth = sw; G.strokeStyle = stroke; G.strokeText(s, x, y); G.shadowColor = "transparent"; } G.fillStyle = fill; G.fillText(s, x, y); G.restore(); }
function panelBox(x, y, w, h, r = 28, border = "rgba(255,210,80,.85)") { G.save(); rr(x, y, w, h, r); const g = G.createLinearGradient(0, y, 0, y + h); g.addColorStop(0, "rgba(18,40,72,.92)"); g.addColorStop(1, "rgba(6,16,32,.94)");
  G.shadowColor = "rgba(0,0,0,.55)"; G.shadowBlur = 24; G.shadowOffsetY = 8; G.fillStyle = g; G.fill(); G.shadowColor = "transparent"; G.lineWidth = 4; G.strokeStyle = border; G.stroke(); G.restore(); }
function medal(x, y, n) { const c = [["#fff3b0", "#e0a400"], ["#f4f7fb", "#9aa6b3"], ["#ffd2a8", "#b8652a"]][n - 1] || ["#7aa0c8", "#2a4a70"]; const g = G.createRadialGradient(x - 8, y - 8, 2, x, y, 30); g.addColorStop(0, c[0]); g.addColorStop(1, c[1]);
  G.beginPath(); G.arc(x, y, 26, 0, 7); G.fillStyle = g; G.fill(); T(String(n), x, y + 11, 32, "#2a1600", "", 0); }
function proj(p) { const v = p.clone().project(camera); return [(v.x + 1) / 2 * 1080, (1 - v.y) / 2 * 1920, v.z]; }
const RULES = "Şehrini yaz: RİZE, SAMSUN, İSTANBUL, İZMİR…  ●  Şehrin bölge takımına katılır: DOĞU KARADENİZ · BATI KARADENİZ · MARMARA · EGE-AKDENİZ  ●  Hediye at, sürüyü bölgene çek  ●  🌹 Gül = hamsi · 🎁 = palamut · 💎 = kalkan · 🦁 = ORKİNOS  ●  Süre bitince en çok kasa getiren bölge kazanır  ●  Bölgenin içinde şehirler de yarışır  ●  ❤️ Beğen, gırgır ağını hep birlikte doldurun  ●  ";
function drawHUD(t) {
  G.clearRect(0, 0, 1080, 1920);
  // başlık
  G.save(); const rib = G.createLinearGradient(0, 190, 0, 250); rib.addColorStop(0, "#ff3b3b"); rib.addColorStop(1, "#b30d12");
  G.beginPath(); G.moveTo(250, 196); G.lineTo(830, 196); G.lineTo(800, 222); G.lineTo(830, 248); G.lineTo(250, 248); G.lineTo(280, 222); G.closePath(); G.fillStyle = rib; G.fill(); G.restore();
  T("BÖLGELER YARIŞIYOR", 540, 236, 38, "#fff", "#5a0004", 6); T("GECE AVI", 540, 172, 150, gold(60, 172), "#2a1200", 14);
  panelBox(40, 60, 170, 78, 24); T(`TUR ${S.roundNo}`, 125, 115, 46, "#fff", "#000", 6);
  const ev = now() < S.poyrazUntil ? ["🌬️ POYRAZ 2X", "#22c1ff", "#1060ff"] : now() < S.lodosUntil ? ["🌊 LODOS", "#2f7bff", "#1b3a8a"] : null;
  if (ev) { G.save(); rr(40, 150, 240, 62, 31); const g = G.createLinearGradient(40, 0, 280, 0); g.addColorStop(0, ev[1]); g.addColorStop(1, ev[2]); G.fillStyle = g; G.shadowColor = ev[1]; G.shadowBlur = 20 + 10 * Math.sin(t * 8); G.fill(); G.restore(); T(ev[0], 160, 193, 34, "#fff", "#00264d", 5); }
  const rem = S.ended ? 0 : roundTime(t), mm = Math.floor(rem / 60), ss = Math.floor(rem % 60), hot = rem < 30 && !S.ended;
  G.save(); G.translate(950, 110); const sc = hot ? 1 + .06 * Math.sin(t * 12) : 1; G.scale(sc, sc); G.beginPath(); for (let i = 0; i < 6; i++) { const a = i / 6 * 6.283 + Math.PI / 6; G.lineTo(Math.cos(a) * 78, Math.sin(a) * 78); } G.closePath();
  const tg = G.createLinearGradient(0, -78, 0, 78); tg.addColorStop(0, hot ? "#ff2020" : "#ff4040"); tg.addColorStop(1, "#8a0a0e"); G.fillStyle = tg; G.shadowColor = "rgba(255,60,60,.8)"; G.shadowBlur = hot ? 40 : 22; G.fill(); G.lineWidth = 5; G.strokeStyle = "#ffd23a"; G.stroke(); G.restore();
  T(`${String(mm).padStart(2, "0")}:${String(ss).padStart(2, "0")}`, 950, 130, 56, "#fff", "#3a0003", 6); T("KALAN", 950, 82, 22, "#ffe08a", "#3a0003", 4, "center", "PS");
  if (hot) T("SON 30 SANİYE!", 540, 320, 60, "#ff4040", "#2a0000", 8);
  // tekne etiketleri
  const lead = Object.values(PORT).filter(p => p.boat).sort((a, b) => b.round - a.round)[0];
  for (const P of Object.values(PORT)) { if (!P.boat) continue; const [x, y] = proj(P.boat.position.clone().add(V(0, 12, 0))); const L = P === lead && P.round > 0; const w = L ? 330 : 250, h = L ? 92 : 70;
    const ent = sm((t - P.enter) / .5); G.save(); G.globalAlpha = ent; rr(x - w / 2, y - h, w, h, h / 2); const g = G.createLinearGradient(0, y - h, 0, y); g.addColorStop(0, P.css); g.addColorStop(1, "#140a20"); G.fillStyle = g; G.shadowColor = P.css; G.shadowBlur = L ? 36 : 16; G.fill();
    G.lineWidth = L ? 5 : 3; G.strokeStyle = L ? "#ffd23a" : "rgba(255,255,255,.7)"; G.stroke(); G.restore();
    T(P.name, x, y - h + (L ? 42 : 31), L ? 34 : 25, "#fff", "#000", 5); T(`🐟 ${P.round} kasa · ${P.members} kişi${P.topCity ? " · " + cap1(P.topCity) : ""}`, x, y - (L ? 14 : 11), L ? 26 : 20, L ? "#ffe066" : "#dfe9ff", "#000", 4, "center", "PS");
    if (L) T("👑", x, y - h - 12, 50, "#fff", "", 0); }
  // hediye kartları
  let py = 1090; for (let i = popups.length - 1; i >= 0; i--) { const p = popups[i], k = t - p.t0; if (k > 3.2) continue; const a = sm(k / .2) * (1 - sm((k - 2.8) / .4)); const s = p.big ? back(k / .35) : 1;
    G.save(); G.globalAlpha = a; G.translate(70, py); G.scale(s, s); rr(0, 0, 640, p.big ? 120 : 96, 60); const hg = G.createLinearGradient(0, 0, 640, 0);
    if (p.big) { hg.addColorStop(0, "#ff2d55"); hg.addColorStop(1, "#ff7a1a"); } else { hg.addColorStop(0, "rgba(255,255,255,.97)"); hg.addColorStop(1, "rgba(230,240,255,.97)"); }
    G.fillStyle = hg; G.shadowColor = p.big ? "#ff2d55" : "rgba(0,0,0,.4)"; G.shadowBlur = p.big ? 36 : 14; G.fill(); G.restore();
    G.save(); G.globalAlpha = a; T(`${p.u.nick} → ${p.fish[1]}!${p.rep > 1 ? " x" + p.rep : ""}`, 110, py + (p.big ? 54 : 44), p.big ? 44 : 36, p.big ? "#fff" : "#111", p.big ? "#5a0010" : "", p.big ? 5 : 0, "left");
    T(`+${p.k} kasa${p.u.port ? " · " + (p.u.city ? cap1(p.u.city) + " → " : "") + p.u.port : ""}`, 110, py + (p.big ? 96 : 78), 26, p.big ? "#fff3a8" : "#555", "", 0, "left", "PS"); T(p.big ? "💎" : "🐟", 60, py + (p.big ? 76 : 62), 44, "#fff", "", 0); G.restore(); py -= p.big ? 134 : 108; }
  // büyük +kasa yazısı
  const lb = popups.length && popups[popups.length - 1]; if (lb && lb.big && t - lb.t0 < 1.6) { const k = t - lb.t0; G.save(); G.globalAlpha = 1 - sm((k - 1.2) / .4); T(`+${lb.k} KASA!`, 540, 1000 - k * 40, Math.round(92 * back(k / .3)), gold(900, 1000), "#2a1200", 12); G.restore(); }
  // duyurular (dümen, rütbe, poyraz...)
  let ty = 1240; for (const o of toasts) { const k = t - o.t0; if (k < 0 || k > o.dur) continue; const a = sm(k / .2) * (1 - sm((k - o.dur + .3) / .3)); G.save(); G.globalAlpha = a; G.font = "34px PS"; const w = Math.min(980, G.measureText(o.txt).width + 70);
    rr(540 - w / 2, ty, w, 64, 32); G.fillStyle = o.col; G.shadowColor = o.col; G.shadowBlur = 18; G.fill(); G.restore(); G.save(); G.globalAlpha = a; T(o.txt, 540, ty + 44, 34, "#111", "", 0, "center", "PS"); G.restore(); ty += 74; }
  // hoş geldin
  const wl = welcomes.filter(w => t - w.t0 < 4); wl.forEach((w, i) => { const k = t - w.t0, a = sm(k / .25) * (1 - sm((k - 3.6) / .4)); G.save(); G.globalAlpha = a; G.font = "30px PS"; const ww = Math.min(1000, G.measureText(w.txt).width + 60);
    rr(540 - ww / 2, 350 + i * 64, ww, 54, 27); G.fillStyle = "rgba(4,16,30,.85)"; G.fill(); G.lineWidth = 2; G.strokeStyle = "#ffd23a"; G.stroke(); G.restore(); G.save(); G.globalAlpha = a; T(w.txt, 540, 386 + i * 64, 30, "#fff", "", 0, "center", "PS"); G.restore(); });
  // soru
  if (S.quiz && t - S.quiz.t0 < 20) { const k = t - S.quiz.t0, a = sm(k / .3) * (1 - sm((k - 19.5) / .5)); G.save(); G.globalAlpha = a; panelBox(60, 470, 960, 150, 30, "#22c1ff"); G.restore();
    G.save(); G.globalAlpha = a; T("❓ SORU · ilk bilen +5 kasa", 540, 520, 30, "#22c1ff", "", 0, "center", "PS"); T(S.quiz.q, 540, 580, 40, "#fff", "#000", 5); if (S.quiz.done) T("✅ BİLİNDİ: " + S.quiz.a, 540, 660, 40, "#1fbf5b", "#000", 5); G.restore(); }
  // nasıl oynanır (tur başında)
  if (S.howT && t - S.howT < 7) { const k = t - S.howT, a = sm(k / .3) * (1 - sm((k - 6.5) / .5)); G.save(); G.globalAlpha = a; panelBox(60, 420, 960, 330, 34);
    T("NASIL OYNANIR?", 540, 490, 56, gold(440, 490), "#2a1200", 8); ["① Sohbete ŞEHRİNİ yaz (Rize, İzmir…)", "② Hediye at → balığı bölgene çek", "③ En çok kasa getiren bölge kazanır"].forEach((s, i) => T(s, 540, 560 + i * 62, 40, "#fff", "#000", 5, "center", "PS")); G.restore(); }
  // tablo + reis (alt)
  const B = 1335; panelBox(40, B, 600, 300, 30); T("⚓ BÖLGELER · BU TUR", 70, B + 54, 38, gold(B + 20, B + 54), "#1a0d00", 6, "left");
  const rows = Object.values(PORT).sort((a, b) => b.round - a.round); const mx = Math.max(1, ...rows.map(r => r.round));
    rows.forEach((P, i) => { const y = B + 108 + i * 50; medal(90, y - 11, i + 1); T(P.short, 132, y - 6, 27, "#fff", "#000", 4, "left", "PS"); T(P.topCity ? "önde: " + cap1(P.topCity) : "şehrini yaz!", 132, y + 18, 19, P.topCity ? "#ffe066" : "#9fc3e0", "", 0, "left", "PS");
    G.save(); rr(350, y - 26, 190, 24, 12); G.fillStyle = "rgba(255,255,255,.1)"; G.fill(); rr(350, y - 26, Math.max(10, 190 * P.round / mx), 24, 12); const bg = G.createLinearGradient(350, 0, 540, 0); bg.addColorStop(0, P.css); bg.addColorStop(1, "#fff"); G.fillStyle = bg; G.fill(); G.restore();
    T(String(P.round), 610, y, 32, "#ffe066", "#000", 4, "right"); });
  panelBox(660, B, 380, 300, 30); T("GECENİN REİSİ", 850, B + 54, 36, gold(B + 20, B + 54), "#1a0d00", 6);
  const cap = S.captain && USERS[S.captain];
  if (cap) { G.save(); const av = G.createRadialGradient(830, B + 130, 10, 850, B + 150, 60); av.addColorStop(0, "#ff9ec0"); av.addColorStop(1, "#c2185b"); G.beginPath(); G.arc(850, B + 150, 56, 0, 7); G.fillStyle = av; G.shadowColor = "#ffd23a"; G.shadowBlur = 26; G.fill(); G.lineWidth = 6; G.strokeStyle = "#ffd23a"; G.stroke(); G.restore();
    T(cap.nick.charAt(0).toLocaleUpperCase("tr-TR"), 850, B + 174, 66, "#fff", "#5a0020", 6); T("👑", 912, B + 112, 42, "#fff", "", 0); T(cap.nick.toLocaleUpperCase("tr-TR").slice(0, 12), 850, B + 248, 44, "#fff", "#000", 6); T(`${cap.rank} · ${cap.night} kasa`, 850, B + 284, 26, "#ffe066", "#000", 4, "center", "PS"); }
  else T("Dümen boş!", 850, B + 170, 40, "#9fc3e0", "#000", 4);
  // beğeni (gırgır ağı)
  const lk = clamp(S.likes / S.goal); G.save(); rr(40, 1650, 1000, 66, 33); G.fillStyle = "rgba(8,20,40,.9)"; G.fill(); G.lineWidth = 4; G.strokeStyle = "rgba(255,255,255,.25)"; G.stroke();
  if (lk > 0) { rr(48, 1658, Math.max(52, 984 * lk), 50, 25); const lg = G.createLinearGradient(48, 0, 1032, 0); lg.addColorStop(0, "#ff2d55"); lg.addColorStop(1, "#ffb21a"); G.fillStyle = lg; G.shadowColor = "#ff2d55"; G.shadowBlur = 20; G.fill(); }
  G.restore(); T(`❤️ GIRGIR AĞI  ${S.likes.toLocaleString("tr-TR")} / ${S.goal.toLocaleString("tr-TR")}`, 540, 1696, 36, "#fff", "#4a0010", 5);
  // kurallar bandı (alt haber bandı)
  G.save(); G.fillStyle = "#0a0f1a"; G.fillRect(0, 1740, 1080, 86); G.fillStyle = "#ffd23a"; G.fillRect(0, 1740, 1080, 5);
  G.fillStyle = "#e3141b"; G.beginPath(); G.moveTo(0, 1745); G.lineTo(250, 1745); G.lineTo(225, 1826); G.lineTo(0, 1826); G.closePath(); G.fill(); G.restore();
  T("⚓ KURALLAR", 112, 1800, 38, "#fff", "#5a0004", 5);
  G.save(); G.beginPath(); G.rect(250, 1745, 830, 81); G.clip(); G.font = "36px PS"; const tw = G.measureText(RULES).width; const off = (t * 110) % tw;
  for (const x0 of [270 - off, 270 - off + tw]) T(RULES, x0, 1800, 36, "#fff", "#000", 3, "left", "PS"); G.restore();
  // tur sonu
  if (S.ended) { const k = t - S.ended, a = sm(k / .4); G.save(); G.globalAlpha = a; rr(60, 520, 960, 300, 34); G.fillStyle = S.winner ? S.winner.css : "#333"; G.shadowColor = "#000"; G.shadowBlur = 40; G.fill(); G.lineWidth = 8; G.strokeStyle = "#ffd23a"; G.stroke(); G.restore();
    G.save(); G.globalAlpha = a; if (S.winner) { T("AĞ KAPANDI! 🎣", 540, 600, 54, "#fff", "#000", 6); T(`${S.winner.name} ${S.winner.k} KASA`, 540, 700, 72, gold(620, 700), "#2a1200", 12); T(S.winner.city ? `TURUN KAZANANI! · en çok kasa: ${cap1(S.winner.city)}` : "TURUN KAZANANI!", 540, 780, 40, "#fff", "#000", 6); }
    else { T("Bu tur av çıkmadı", 540, 690, 60, "#fff", "#000", 6); } G.restore(); }
  // konfeti
  const ck = t - confT; if (ck >= 0 && ck < 4) for (let i = 0; i < 160; i++) { const r = (i * 7919) % 1000 / 1000, x = (i * 89) % 1080, y = ck * (300 + r * 600) + (i * 37) % 400 - 300; G.save(); G.globalAlpha = 1 - sm((ck - 3) / 1); G.fillStyle = ["#ffd54a", "#e3141b", "#3fa06a", "#2aa8ff", "#fff"][i % 5]; G.translate(x, y); G.rotate(t * 5 + i); G.fillRect(-6, -10, 12, 20); G.restore(); }
  // bağlantı noktası (sadece test panelinde görünür)
}

// ------------------------------------------------------------------ döngü
let last = now(); S.roundStart = now(); S.howT = now();
function frame() {
  const t = now(), dt = Math.min(.1, t - last); last = t;
  demoTick(t); idleTick(t);
  if (!S.ended && roundTime(t) <= 0) endRound(t); if (S.ended && t - S.ended > 10) newRound(t);
  // kamera (+ büyük hediyede sarsıntı)
  const sk = t - S.shake < .7 ? (1 - (t - S.shake) / .7) : 0; camera.position.set(Math.sin(t * .07) * 6 + Math.sin(t * 60) * sk * 1.2, 54 + Math.sin(t * .11) * 2, 116 + Math.cos(t * 50) * sk); camera.lookAt(0, -2, -22); camera.updateMatrixWorld();
  seaU.uT.value = t; sea.position.set(Math.round(camera.position.x / 20) * 20, 0, Math.round(camera.position.z / 20) * 20); sky.position.copy(camera.position); STARS.position.copy(camera.position);
  const cp = camera.position; moon.position.set(cp.x - 300, cp.y - 30, cp.z - 1500); moon.scale.setScalar(26); moon.lookAt(cp); moonHalo.position.copy(moon.position); moonHalo.scale.setScalar(55); moonHalo.lookAt(cp);
  moonPath.position.set(cp.x - 160, .4, cp.z - 600); moonPath.scale.set(50, 1000, 1); moonPath.rotation.z = -.24;
  // sürünün hedefi: bu turda önde giden liman (lodosta kaçar)
  const active = Object.values(PORT).filter(p => p.boat); const lead = active.slice().sort((a, b) => b.round - a.round)[0];
  let tx = 0, tz = -24; if (lead && lead.round > 0) { const b = boatPos(lead); const tot = active.reduce((s, p) => s + p.round, 0) || 1; const pull = clamp(.25 + .45 * lead.round / tot, 0, .7); tx = b.x * pull; tz = -24 + (b.z + 24) * pull; }
  if (t < S.lodosUntil) { tx += Math.cos(S.lodosDir) * 22; tz += Math.sin(S.lodosDir) * 14; }
  shoal.x += (tx - shoal.x) * dt * .8; shoal.z += (tz - shoal.z) * dt * .8;
  // tekneler: önde olan sürüye yaklaşır
  for (const P of active) { const b = boatPos(P), isL = P === lead && P.round > 0; const k = isL ? .22 : 0; const x = lerp(b.x, shoal.x, k), z = lerp(b.z, shoal.z, k);
    const y = waveY(x, z, t) * .6 - .2 + (1 - sm((t - P.enter) / .8)) * -6; P.boat.position.set(x, y, z); P.boat.rotation.set(Math.sin(t * .9 + x) * .025, b.h, (waveY(x + 6, z, t) - waveY(x - 6, z, t)) * .04);
    P.boat.userData.light.intensity = isL ? 900 : 420; }
  // ışın
  beam.visible = !!(lead && lead.round > 0); if (beam.visible) { const C = V(shoal.x, -4.5, shoal.z), B0 = lead.boat.position; beam.position.copy(C.clone().add(B0).multiplyScalar(.5)); beam.scale.set(1, C.distanceTo(B0), 1); beam.lookAt(B0); beam.rotateX(Math.PI / 2); beam.material.color.set(lead.css); }
  // sürü
  const gold_ = S.ended ? 1 : 0; const dm = new THREE.Object3D();
  for (let i = 0; i < NS_; i++) { const r = SI[i], a = r[0] * 6.283 + t * (.6 + r[1] * .4), R = (2 + r[1] * 11) * (S.ended ? lerp(1, .35, sm((t - S.ended) / 1.2)) : 1);
    dm.position.set(shoal.x + Math.cos(a) * R * 1.2, -4.5 + (r[2] - .5) * 4, shoal.z + Math.sin(a) * R * .8 - r[3] * 6); dm.rotation.set(0, -a, Math.sin(t * 9 + i) * .1); dm.scale.setScalar(1.1 + r[3] * .5); dm.updateMatrix(); SCH.setMatrixAt(i, dm.matrix); }
  SCH.instanceMatrix.needsUpdate = true; SCH.material.emissive.set(gold_ ? 0x806010 : 0x2a6aa0); schoolGlow.position.set(shoal.x, -4.5, shoal.z); schoolGlow.material.color.set(gold_ ? 0xffd23a : 0x3fd0ff);
  // ağ şamandıraları
  NETF.visible = !!S.ended; if (NETF.visible) { const k = sm((t - S.ended) / 1.5); for (let i = 0; i < 60; i++) { const a = i / 60 * 6.283 * k, R = lerp(26, 15, k); dm.position.set(shoal.x + Math.cos(a) * R, waveY(0, 0, t) * .3, shoal.z + Math.sin(a) * R * .8); dm.rotation.set(0, 0, 0); dm.scale.setScalar(i / 60 <= k ? 1 : 0); dm.updateMatrix(); NETF.setMatrixAt(i, dm.matrix); } NETF.instanceMatrix.needsUpdate = true; }
  // zıplayan balıklar
  for (let i = jumpers.length - 1; i >= 0; i--) { const j = jumpers[i], k = (t - j.t0) / j.dur; if (k < 0) { j.m.visible = false; continue; } j.m.visible = true;
    if (k > 1) { splash(V(j.p1x ?? j.p0.x, 0, j.p1z ?? j.p0.z), j.big ? 300 : 60, j.big); scene.remove(j.m); jumpers.splice(i, 1); continue; }
    if (k < .02 && !j.sp) { j.sp = 1; splash(j.p0, j.big ? 220 : 40, j.big); }
    const dx = Math.cos(j.dir) * 8 * k, dz = Math.sin(j.dir) * 6 * k; j.p1x = j.p0.x + Math.cos(j.dir) * 8; j.p1z = j.p0.z + Math.sin(j.dir) * 6;
    j.m.position.set(j.p0.x + dx, Math.sin(Math.PI * k) * j.h, j.p0.z + dz); j.m.rotation.set(0, -j.dir, Math.cos(Math.PI * k) * 1.1); }
  for (let i = SPL.length - 1; i >= 0; i--) { const s = SPL[i], k = t - s.t0; if (k > 1.4) { scene.remove(s.m); s.m.geometry.dispose(); SPL.splice(i, 1); continue; } const p = s.m.geometry.attributes.position;
    for (let n = 0; n < p.count; n++) { p.setXYZ(n, s.p.x + s.vel[n * 3] * k, Math.max(0, s.vel[n * 3 + 1] * k - 9.8 * 2 * k * k), s.p.z + s.vel[n * 3 + 2] * k); } p.needsUpdate = true; s.m.material.opacity = 1 - k / 1.4; }
  renderer.render(scene, camera); drawHUD(t); requestAnimationFrame(frame);
}
document.fonts.ready.then(() => { requestAnimationFrame(frame); window.ready = true; });
