//@@OLD 14-47
//@@OLD 49-111
const D2R = Math.PI / 180;
// ---- göl dibi: çayır öbekleri (merkez r<11 boş: kahraman alanı) + çakıllar ----
{ const N = 2600, bl = new THREE.ConeGeometry(.09, 1, 4); bl.translate(0, .5, 0); const im = new THREE.InstancedMesh(bl, new THREE.MeshStandardMaterial({ roughness: 1 }), N), o = new THREE.Object3D(), col = new THREE.Color(), cl = [];
  for (let c = 0; c < 70; c++) { const a = rnd() * 6.283, r = 22 + rnd() * 55; cl.push([Math.cos(a) * r, Math.sin(a) * r, 1.5 + rnd() * 3]); }
  for (let i = 0; i < N; i++) { const c = cl[i % 70], a = rnd() * 6.283, r = Math.sqrt(rnd()) * c[2]; o.position.set(c[0] + Math.cos(a) * r, DEPTH, c[1] + Math.sin(a) * r); o.scale.set(1, .7 + rnd() * 1.6, 1); o.rotation.set((rnd() - .5) * .4, rnd() * 6, (rnd() - .5) * .4); o.updateMatrix(); im.setMatrixAt(i, o.matrix); col.setHSL(.33 + rnd() * .06, .55, .22 + rnd() * .14); im.setColorAt(i, col); }
  LAKE.add(im);
  const peb = new THREE.InstancedMesh(new THREE.IcosahedronGeometry(1, 0), new THREE.MeshStandardMaterial({ roughness: 1, flatShading: true }), 160);
  for (let i = 0; i < 160; i++) { const a = rnd() * 6.283, r = 3 + rnd() * 55, s = .12 + rnd() * .35; o.position.set(Math.cos(a) * r, DEPTH + s * .2, Math.sin(a) * r); o.scale.set(s, s * .55, s * .8); o.rotation.set(rnd(), rnd() * 6, rnd()); o.updateMatrix(); peb.setMatrixAt(i, o.matrix); col.setHSL(.09 + rnd() * .05, .12, .42 + rnd() * .2); peb.setColorAt(i, col); }
  LAKE.add(peb); }
//@@OLD 117-132
{ const wd = new THREE.MeshStandardMaterial({ color: 0xc89a5a, roughness: .9 }), wh = new THREE.MeshStandardMaterial({ color: 0xf4f6f8, roughness: .6 }), rd = new THREE.MeshStandardMaterial({ color: 0xe3141b, roughness: .6 });
  const well = new THREE.Mesh(new THREE.BoxGeometry(8.3, .06, 2.0), wd); well.position.set(.3, 1.38, 0); boat.add(well);
  for (const z of [-1.42, 1.42]) { const r = new THREE.Mesh(new THREE.BoxGeometry(8.4, .22, .2), wh); r.position.set(.2, 1.42, z); boat.add(r); const w = new THREE.Mesh(new THREE.BoxGeometry(8.2, .22, .06), rd); w.position.set(.2, .45, z * 1.11); boat.add(w); }
  for (const x of [-2.4, 2.2]) { const b = new THREE.Mesh(new THREE.BoxGeometry(.5, .2, 2.4), wh); b.position.set(x, 1.5, 0); boat.add(b); }
  const cr = new THREE.Mesh(new THREE.BoxGeometry(1.3, .8, 1.1), new THREE.MeshStandardMaterial({ color: 0x2f73d8, roughness: .7 })); cr.position.set(3.4, 1.8, 0); boat.add(cr);
  boat.userData.man.scale.setScalar(.5); boat.userData.man.position.set(-.6, 1.4, 0); }
// kırmızı şamandıralar (havadan görünümde pinter hatları)
const buoys = new THREE.Group(); LAKE.add(buoys);
{ const g = new THREE.SphereGeometry(.7, 10, 8), m = new THREE.MeshStandardMaterial({ color: 0xe3141b, roughness: .5 }); for (let i = 0; i < 9; i++) { const b = new THREE.Mesh(g, m); b.position.set(34 + i * 9, .25, -34 - i * 5 + Math.sin(i * 2.1) * 3); buoys.add(b); } }
// ---- pinter (temsili): halkalı silindir ağ, iki huni, torba ucu, ip + şamandıra ----
const pinter = new THREE.Group(); LAKE.add(pinter);
const PL = 9, PR = 1.5;
{ const nc = document.createElement("canvas"); nc.width = nc.height = 128; const nx = nc.getContext("2d"); nx.strokeStyle = "rgba(245,250,250,1)"; nx.lineWidth = 7; nx.beginPath(); nx.moveTo(0, 0); nx.lineTo(128, 128); nx.moveTo(128, 0); nx.lineTo(0, 128); nx.moveTo(-64, 64); nx.lineTo(64, 192); nx.moveTo(64, -64); nx.lineTo(192, 64); nx.moveTo(64, 192); nx.lineTo(192, 64); nx.moveTo(-64, 64); nx.lineTo(64, -64); nx.stroke();
  const mkNet = (rx, ry, op, col) => { const t = new THREE.CanvasTexture(nc); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(rx, ry); t.colorSpace = THREE.SRGBColorSpace; return new THREE.MeshBasicMaterial({ map: t, color: col, transparent: true, opacity: op, side: THREE.DoubleSide, depthWrite: false }); };
  const ringM = new THREE.MeshStandardMaterial({ color: 0x232a36, roughness: .6 }), lineM = new THREE.MeshStandardMaterial({ color: 0xe9efef, roughness: .9 });
  const body = new THREE.Mesh(new THREE.CylinderGeometry(PR, PR, PL, 32, 1, true).rotateZ(Math.PI / 2), mkNet(26, 12, .8, 0xdfeaea)); body.renderOrder = 6; pinter.add(body);
  for (let i = 0; i <= 4; i++) { const r = new THREE.Mesh(new THREE.TorusGeometry(PR, .075, 8, 40).rotateY(Math.PI / 2), ringM); r.position.x = -PL / 2 + i * PL / 4; pinter.add(r); }
  const tail = new THREE.Mesh(new THREE.CylinderGeometry(PR, .12, 2.4, 24, 1, true).rotateZ(-Math.PI / 2), mkNet(20, 4, .8, 0xdfeaea)); tail.position.x = -PL / 2 - 1.2; tail.renderOrder = 6; pinter.add(tail);
  for (const [x, len, r1] of [[PL / 2 - 1.5, 3.0, .42], [PL / 2 - 5.0, 2.6, .40]]) { const f = new THREE.Mesh(new THREE.CylinderGeometry(r1, PR, len, 24, 1, true).rotateZ(-Math.PI / 2), mkNet(20, 5, .9, 0xffe2a6)); f.position.x = x; f.renderOrder = 6; pinter.add(f);
    const tr = new THREE.Mesh(new THREE.TorusGeometry(r1, .04, 6, 20).rotateY(Math.PI / 2), lineM); tr.position.x = x - len / 2; pinter.add(tr); }
  const rope = new THREE.Mesh(new THREE.CylinderGeometry(.045, .045, 1, 5).translate(0, .5, 0), lineM); rope.position.set(-PL / 2 - 2.4, .1, 0); pinter.add(rope);
  const buoy = new THREE.Mesh(new THREE.SphereGeometry(.55, 14, 10), new THREE.MeshStandardMaterial({ color: 0xe3141b, roughness: .5 })); pinter.add(buoy);
  for (const z of [-1, 1]) { const st = new THREE.Mesh(new THREE.CylinderGeometry(.07, .07, 3.4, 6), new THREE.MeshStandardMaterial({ color: 0x6b4a2e, roughness: 1 })); st.position.set(PL / 2, -.1, z * (PR + .05)); pinter.add(st); }
  pinter.userData = { rope, buoy }; }
const pinterPts = (c, s = 1) => { const o = []; for (const x of [-PL / 2 - 2.4, PL / 2]) for (const y of [-PR, PR]) for (const z of [-PR, PR]) o.push(V(c.x + x * s, c.y + y * s, c.z + z * s)); return o; };
//@@OLD 149-166
SEA.userData.grass.visible = false;
{ const o = new THREE.Object3D(), col = new THREE.Color(), peb = new THREE.InstancedMesh(new THREE.IcosahedronGeometry(1, 0), new THREE.MeshStandardMaterial({ roughness: 1, flatShading: true }), 90);
  for (let i = 0; i < 90; i++) { const a = rnd() * 6.283, r = 9 + rnd() * 26, s = .15 + rnd() * .5; o.position.set(Math.cos(a) * r, -6 + s * .2, Math.sin(a) * r); o.scale.set(s, s * .55, s * .8); o.rotation.set(rnd(), rnd() * 6, rnd()); o.updateMatrix(); peb.setMatrixAt(i, o.matrix); col.setHSL(.09 + rnd() * .05, .15, .45 + rnd() * .2); peb.setColorAt(i, col); }
  SEA.add(peb); SEA.userData.peb = peb; }
//@@OLD 199-209
//@@OLD 222-226

// ================= SU ALTI: kubbe, ışık demetleri, parçacıklar =================
U.uFogD = { value: .03 };
const DOME = { uUp: { value: new THREE.Color() }, uMid: { value: new THREE.Color() }, uDn: { value: new THREE.Color() } };
const dome = new THREE.Mesh(new THREE.SphereGeometry(900, 24, 16), new THREE.ShaderMaterial({ uniforms: DOME, side: THREE.BackSide, depthWrite: false, depthTest: false, fog: false,
  vertexShader: `varying vec3 vD; void main(){ vD = normalize(position); gl_Position = projectionMatrix*modelViewMatrix*vec4(position,1.); }`,
  fragmentShader: `uniform vec3 uUp,uMid,uDn; varying vec3 vD; void main(){ float y = normalize(vD).y; vec3 c = y>0. ? mix(uMid,uUp,pow(y,.6)) : mix(uMid,uDn,pow(-y,.5)); gl_FragColor = vec4(c,1.); }` })); dome.renderOrder = -2; dome.frustumCulled = false; scene.add(dome);
const shafts = new THREE.Group(); scene.add(shafts); const SHU = { uA: { value: .12 } };
{ const m = new THREE.ShaderMaterial({ uniforms: SHU, transparent: true, depthWrite: false, side: THREE.DoubleSide, blending: THREE.AdditiveBlending, fog: false,
    vertexShader: `varying vec2 vUv; void main(){ vUv = uv; gl_Position = projectionMatrix*modelViewMatrix*vec4(position,1.); }`,
    fragmentShader: `uniform float uA; varying vec2 vUv; void main(){ float e = smoothstep(0.,.5,vUv.x)*smoothstep(1.,.5,vUv.x); float v = smoothstep(0.,.3,vUv.y)*pow(vUv.y,.6); gl_FragColor = vec4(vec3(.72,.95,1.)*e*v*uA,1.); }` });
  for (let i = 0; i < 16; i++) { const r = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), m); r.userData = [(rnd() - .5) * 46, (rnd() - .5) * 36 - 6, .8 + rnd() * 2.2, rnd() * 6, (rnd() - .5) * .3]; r.renderOrder = 7; shafts.add(r); } }
const PN = 520, pGeo = new THREE.BufferGeometry(), pPos = new Float32Array(PN * 3), pSeed = []; for (let i = 0; i < PN; i++) pSeed.push([rnd(), rnd(), rnd(), rnd()]);
pGeo.setAttribute("position", new THREE.BufferAttribute(pPos, 3));
const motes = new THREE.Points(pGeo, new THREE.PointsMaterial({ color: 0xe6f6ff, size: .085, transparent: true, opacity: .6, depthWrite: false, sizeAttenuation: true })); motes.frustumCulled = false; motes.renderOrder = 8; scene.add(motes);
const EGGS = []; { const g = new THREE.SphereGeometry(.11, 10, 8), m = new THREE.MeshBasicMaterial({ color: 0xfff0c2, transparent: true, opacity: .9, depthWrite: false }), g2 = new THREE.SphereGeometry(.045, 6, 5), m2 = new THREE.MeshBasicMaterial({ color: 0xc98a3a });
  for (let i = 0; i < 70; i++) { const e = new THREE.Mesh(g, m); e.add(new THREE.Mesh(g2, m2)); const a = rnd() * 6.283, b = Math.acos(2 * rnd() - 1), r = Math.cbrt(rnd()); e.userData = [Math.sin(b) * Math.cos(a) * r, Math.cos(b) * r, Math.sin(b) * Math.sin(a) * r, rnd() * 6]; e.renderOrder = 5; scene.add(e); EGGS.push(e); } }
const STREAM = []; { const m = new THREE.MeshBasicMaterial({ color: 0xe6f6ff, transparent: true, opacity: .4, depthWrite: false });
  for (let i = 0; i < 90; i++) { const s = new THREE.Mesh(new THREE.BoxGeometry(1.6 + rnd() * 3, .035, .035), m); s.userData = [rnd() * 40, -14.5 + rnd() * 7, -8 + rnd() * 12, .7 + rnd() * .6]; SEA.add(s); STREAM.push(s); } }

// ================= YILAN BALIĞI (ince gövde, kıvrılan omurga, yüzgeç şeridi) =================
const eelVS = `uniform float uT,uPh,uAmp,uLen,uCurl,uK,uSp; attribute float aFin; varying vec3 vN; varying vec3 vP; varying float vY,vU,vF;
  void main(){ vec3 p = position; float u = clamp(-p.x/uLen,0.,1.); vU = u; vY = p.y; vF = aFin;
    float env = uAmp*(.03+.97*pow(u,1.25)); float ph = u*uK - uT*uSp + uPh; float w = env*sin(ph); float sl = env*cos(ph)*uK/uLen;
    float th = uCurl*u; float cx = -u*uLen, cz = 0.; if(abs(uCurl) > .001){ cx = -sin(th)/uCurl*uLen; cz = (1.-cos(th))/uCurl*uLen; }
    vec3 t = vec3(-cos(th),0.,sin(th)), l = vec3(sin(th),0.,cos(th));
    vec3 q = vec3(cx,0.,cz) + l*(p.z+w) + vec3(0., p.y + env*.05*sin(ph*1.7+1.), 0.);
    vec3 n = normalize(l*normal.z + vec3(0.,normal.y,0.) - t*sl*normal.z);
    vN = normalize(mat3(modelMatrix)*n); vec4 wp = modelMatrix*vec4(q,1.); vP = wp.xyz; gl_Position = projectionMatrix*viewMatrix*wp; }`;
const eelFS = `uniform vec3 uBack,uBelly,uBack2,uBelly2,uTint; uniform float uAlpha,uSpec,uR,uWipe,uGlass,uXray,uFogD,uUn,uT; varying vec3 vN; varying vec3 vP; varying float vY,vU,vF;
  void main(){ vec3 n = normalize(vN); if(!gl_FrontFacing) n = -n; vec3 Vv = normalize(cameraPosition - vP);
    float w = 1.-smoothstep(uWipe*1.25-.25, uWipe*1.25, vU); vec3 back = mix(uBack,uBack2,w), belly = mix(uBelly,uBelly2,w);
    float k = smoothstep(-.55,.25, vY/uR); vec3 c = mix(belly, back, k);
    c = mix(c, back*.6, vF*.8);
    c *= 1.-.16*smoothstep(.07,.0,abs(vY/uR+.02))*(1.-vF);
    vec3 L = normalize(vec3(-.35,.9,.3)); float d = .52 + .5*max(0., dot(n,L));
    float ca = sin(vP.x*1.6+uT*1.1+sin(vP.z*1.2+uT*.7)*1.5)*sin(vP.z*1.8-uT*.9+sin(vP.x*1.1-uT*.6)*1.4);
    d += uUn*.22*smoothstep(.3,1.,ca)*max(0.,n.y);
    float sp = pow(max(0., dot(reflect(-L,n),Vv)), 40.)*uSpec, fr = pow(1.-max(0.,dot(n,Vv)), 3.);
    vec3 col = c*d + sp + fr*.12; float a = uAlpha;
    if(uGlass > 0.){ float spine = smoothstep(.14,.0,abs(vY/uR-.12))*step(.07,vU); float gut = smoothstep(.12,.0,abs(vY/uR+.45))*step(.1,vU)*(1.-step(.55,vU));
      vec3 g = mix(vec3(.90,.97,1.), vec3(.10,.30,.48), fr*.75); g = mix(g, vec3(.32,.42,.58), spine*.6); g = mix(g, vec3(.96,.68,.42), gut*.75);
      col = mix(col, g*(.82+.2*d)+sp, uGlass); a = mix(a, clamp(.52+fr*.45+spine*.35+gut*.35,0.,.95), uGlass); }
    if(uXray > 0.){ col = mix(col, vec3(.88,.96,1.)*(.85+.3*d), uXray); a = mix(a, .40+fr*.55, uXray); }
    float f = (1.-exp(-uFogD*length(cameraPosition-vP)))*uUn; col = mix(col, uTint, f);
    gl_FragColor = vec4(col, a); }`;
function eelGeo(L, r0) {
  const seg = 96, rad = 14, pos = [], nor = [], fin = [], idx = [];
  const rOf = (u) => { const nose = u < .025 ? Math.sqrt(1 - (1 - u / .025) ** 2) : 1, head = u < .13 ? .62 + .38 * sm(u / .13) : 1, tail = 1 - .9 * Math.pow(Math.max(0, (u - .13) / .87), 1.7); return r0 * nose * head * tail; };
  for (let i = 0; i <= seg; i++) { const u = i / seg, x = -u * L, r = rOf(u), kz = 1 - .55 * sm((u - .45) / .55), ky = 1 + .15 * sm((u - .45) / .55) - (u < .13 ? .12 * (1 - u / .13) : 0);
    for (let j = 0; j <= rad; j++) { const a = j / rad * 6.2832, cy = Math.cos(a), sz = Math.sin(a); pos.push(x, cy * r * ky, sz * r * kz); nor.push(0, cy, sz); fin.push(0); } }
  for (let i = 0; i < seg; i++) for (let j = 0; j < rad; j++) { const a = i * (rad + 1) + j, b = a + rad + 1; idx.push(a, b, a + 1, b, b + 1, a + 1); }
  const base = pos.length / 3;
  for (let i = 0; i <= seg; i++) { const u = i / seg, x = -u * L, r = rOf(u) * (1 + .15 * sm((u - .45) / .55)), tip = 1 - sm((u - .93) / .07) * .75, fh = r0 * 1.0 * sm((u - .26) / .18) * tip, fb = r0 * .85 * sm((u - .42) / .16) * tip;
    pos.push(x, r * .9, 0, x, r + fh, 0, x, -r * .9, 0, x, -r - fb, 0); nor.push(0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1); fin.push(1, 1, 1, 1); }
  for (let i = 0; i < seg; i++) { const a = base + i * 4, b = a + 4; idx.push(a, b, a + 1, b, b + 1, a + 1, a + 2, a + 3, b + 2, b + 2, a + 3, b + 3); }
  for (const s of [1, -1]) { const b = pos.length / 3, x0 = -.145 * L, r = rOf(.145); pos.push(x0, -r * .15, s * r * .95, x0 - .045 * L, -r * .1, s * (r + r0 * 1.5), x0 - .07 * L, -r * .55, s * (r + r0 * .9), x0 - .035 * L, -r * .5, s * r * .9); nor.push(0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0); fin.push(1, 1, 1, 1); idx.push(b, b + 1, b + 2, b, b + 2, b + 3); }
  const g = new THREE.BufferGeometry(); g.setAttribute("position", new THREE.Float32BufferAttribute(pos, 3)); g.setAttribute("normal", new THREE.Float32BufferAttribute(nor, 3)); g.setAttribute("aFin", new THREE.Float32BufferAttribute(fin, 1)); g.setIndex(idx); return g;
}
const R0 = .3, G_EEL = eelGeo(10, R0);
const EYE = new THREE.SphereGeometry(1, 12, 10), pupM = new THREE.MeshBasicMaterial({ color: 0x05070a });
const shG = new THREE.CircleGeometry(1, 16).rotateX(-Math.PI / 2), shM = new THREE.MeshBasicMaterial({ color: 0x2a2410, transparent: true, opacity: .2, depthWrite: false });
const C_YEL = [0x7c8a30, 0xf2de78], C_SIL = [0x6a7889, 0xf2f6f9], C_GLASS = [0xcfe6ee, 0xf2fafc];
function makeEel(parent, cols = C_YEL, larva = false) {
  const mat = new THREE.ShaderMaterial({ vertexShader: eelVS, fragmentShader: larva ? larvaFS : eelFS, side: THREE.DoubleSide, transparent: true, depthWrite: !larva,
    uniforms: { uT: U.uT, uTint: U.uTint, uFogD: U.uFogD, uUn: U.uUn, uPh: { value: rnd() * 6 }, uAmp: { value: 1 }, uLen: { value: 10 }, uCurl: { value: 0 }, uK: { value: larva ? 5.5 : 11 }, uSp: { value: larva ? 3.2 : 6.5 },
      uBack: { value: new THREE.Color(cols[0]) }, uBelly: { value: new THREE.Color(cols[1]) }, uBack2: { value: new THREE.Color(cols[0]) }, uBelly2: { value: new THREE.Color(cols[1]) },
      uAlpha: { value: larva ? .3 : 1 }, uSpec: { value: .45 }, uR: { value: R0 }, uWipe: { value: 0 }, uGlass: { value: 0 }, uXray: { value: 0 } } });
  const g = new THREE.Group(), m = new THREE.Mesh(larva ? G_LEAF : G_EEL, mat); m.renderOrder = 4; m.frustumCulled = false; g.add(m);
  const irM = new THREE.MeshBasicMaterial({ color: 0xd9c46a }); g.userData.eyes = [];
  for (const s of [1, -1]) { const e = new THREE.Group(); if (larva) { const p = new THREE.Mesh(EYE, pupM); p.scale.setScalar(.07); e.add(p); e.position.set(-.45, .02, s * .06); }
    else { const ir = new THREE.Mesh(EYE, irM); ir.scale.setScalar(.062); e.add(ir); const p = new THREE.Mesh(EYE, pupM); p.scale.setScalar(.04); p.position.z = s * .034; e.add(p); e.position.set(-.42, .075, s * .175); }
    g.add(e); g.userData.eyes.push(e); }
  const sh = new THREE.Mesh(shG, shM); sh.visible = false; scene.add(sh);
  Object.assign(g.userData, { mat, sh, irM, larva }); g.visible = false; parent.add(g); return g;
}
const eul = (dir) => new THREE.Euler(0, Math.atan2(-dir.z, dir.x), Math.asin(clamp(dir.y / Math.hypot(dir.x, dir.y, dir.z), -1, 1)), "YZX");
const setEel = (g, p, dir, sc, amp = 1, curl = 0) => { g.visible = true; g.position.copy(p); g.scale.setScalar(sc); g.rotation.copy(eul(dir)); const u = g.userData.mat.uniforms; u.uAmp.value = amp; u.uCurl.value = curl; };
const Cc = (h) => new THREE.Color(h);
// renk: a -> b, baştan kuyruğa silinerek (wipe 0..1); glass 0..1 saydam cam görünümü
const colEel = (g, a, b = a, wipe = 0, glass = 0, spec = .45) => { const u = g.userData.mat.uniforms; u.uBack.value.setHex(a[0]); u.uBelly.value.setHex(a[1]); u.uBack2.value.setHex(b[0]); u.uBelly2.value.setHex(b[1]); u.uWipe.value = wipe; u.uGlass.value = glass; u.uSpec.value = spec; u.uXray.value = 0; u.uAlpha.value = 1; g.userData.mat.depthWrite = glass < .5; g.userData.irM.color.setHex(0xd9c46a).lerp(Cc(0xdfe6ec), a === C_SIL ? 1 : b === C_SIL ? wipe : 0); };
const eyeScale = (g, k) => g.userData.eyes.forEach(e => e.scale.setScalar(k));
function eelPts(p, dir, sc, curl = 0, amp = 1, L = 10) { const m = new THREE.Matrix4().makeRotationFromEuler(eul(dir)), out = [];
  for (let i = 0; i <= 8; i++) { const u = i / 8, th = curl * u, cx = Math.abs(curl) < .001 ? -u * L : -Math.sin(th) / curl * L, cz = Math.abs(curl) < .001 ? 0 : (1 - Math.cos(th)) / curl * L, env = amp * (.03 + .97 * Math.pow(u, 1.25)) + .35;
    for (const s of [-1, 1]) out.push(V(cx + Math.sin(th) * s * env, 0, cz + Math.cos(th) * s * env).applyMatrix4(m).multiplyScalar(sc).add(p)); }
  out.push(V(.25, .55, 0).applyMatrix4(m).multiplyScalar(sc).add(p), V(.25, -.55, 0).applyMatrix4(m).multiplyScalar(sc).add(p)); return out; }
const hero = makeEel(scene), hero2 = makeEel(scene);
const stomach = new THREE.Mesh(new THREE.SphereGeometry(1, 16, 12), new THREE.MeshBasicMaterial({ color: 0xff8a3c, transparent: true, opacity: .95 })); stomach.renderOrder = 3; stomach.visible = false; hero.add(stomach);
const LEELS = []; for (let k = 0; k < 9; k++) { const g = makeEel(LAKE); const a = k * 2.39996 + .6, r = 17 + (k * 5.3) % 14; LEELS.push({ g, cx: Math.cos(a) * r, cz: Math.sin(a) * r, rr: 4.5 + rnd() * 3.5, y: DEPTH + 1.0 + rnd() * 2.2, w: (k % 2 ? 1 : -1) * (.2 + rnd() * .12), ph: rnd() * 6, sc: .42 + rnd() * .16 }); }
const LARVAE = []; for (let k = 0; k < 40; k++) { const g = makeEel(SEA, C_GLASS, true); LARVAE.push({ g, x: rnd() * 22, y: -14 + rnd() * 6.5, z: -6 + rnd() * 8, ph: rnd() * 6, sc: .09 + rnd() * .07 }); }
const GLASS = []; for (let k = 0; k < 18; k++) { const g = makeEel(scene, C_GLASS); GLASS.push({ g, dx: (rnd() - .5) * 5, dy: (rnd() - .5) * 1.4, dz: (rnd() - .5) * 3, ph: rnd() * 6, sc: .16 + rnd() * .07 }); }
const ALL = [hero, hero2, ...LEELS.map(e => e.g), ...LARVAE.map(e => e.g), ...GLASS.map(e => e.g)];

// ================= KÜRE (dünya) =================
const GLOBE = new THREE.Group(); scene.add(GLOBE); const GR = 100;
const ll = (lo, la, r = GR) => V(r * Math.cos(la * D2R) * Math.sin(lo * D2R), r * Math.sin(la * D2R), r * Math.cos(la * D2R) * Math.cos(lo * D2R));
function sphGeo(lo0, lo1, la0, la1, nx, ny, r) { const pos = [], uv = [], nor = [], idx = [];
  for (let j = 0; j <= ny; j++) for (let i = 0; i <= nx; i++) { const p = ll(lerp(lo0, lo1, i / nx), lerp(la0, la1, j / ny), r); pos.push(p.x, p.y, p.z); p.normalize(); nor.push(p.x, p.y, p.z); uv.push(i / nx, j / ny); }
  for (let j = 0; j < ny; j++) for (let i = 0; i < nx; i++) { const a = j * (nx + 1) + i; idx.push(a, a + 1, a + nx + 1, a + 1, a + nx + 2, a + nx + 1); }
  const g = new THREE.BufferGeometry(); g.setAttribute("position", new THREE.Float32BufferAttribute(pos, 3)); g.setAttribute("normal", new THREE.Float32BufferAttribute(nor, 3)); g.setAttribute("uv", new THREE.Float32BufferAttribute(uv, 2)); g.setIndex(idx); return g; }
function mapTex(lo0, lo1, la0, la1, tw, th) { const c = document.createElement("canvas"); c.width = tw; c.height = th; const x = c.getContext("2d"), px = (lo, la) => [(lo - lo0) / (lo1 - lo0) * tw, (la1 - la) / (la1 - la0) * th], ky = th / (la1 - la0);
  const grad = (st) => { const g = x.createLinearGradient(0, px(0, 90)[1], 0, px(0, -90)[1]); st.forEach(([la, col]) => g.addColorStop((90 - la) / 180, col)); return g; };
  x.fillStyle = grad([[90, "#0a2f66"], [50, "#0c4a94"], [20, "#1263b4"], [0, "#1468ba"], [-20, "#1263b4"], [-50, "#0c4a94"], [-90, "#0a2f66"]]); x.fillRect(0, 0, tw, th);
  const land = grad([[90, "#f4f7f8"], [72, "#dfe6df"], [62, "#86aa72"], [50, "#72a45c"], [40, "#86ad5e"], [33, "#c2b377"], [20, "#cdb574"], [12, "#8fae5a"], [3, "#5a9a4a"], [-8, "#5f9d4c"], [-22, "#b9ad6c"], [-32, "#9fae62"], [-45, "#76a55c"], [-62, "#dfe6df"], [-90, "#ffffff"]]);
  const path = (r) => { x.beginPath(); r.forEach(([lo, la], i) => { const q = px(lo, la); i ? x.lineTo(q[0], q[1]) : x.moveTo(q[0], q[1]); }); x.closePath(); };
  const rings = [...WORLD, ...MAP.filter(m => !m.tr).map(m => m.r)]; x.lineJoin = "round";
  const hk = ky > 100 ? .22 : 1; for (const r of rings) { path(r); x.strokeStyle = "rgba(96,196,232,.30)"; x.lineWidth = ky * .9 * hk; x.stroke(); }
  for (const r of rings) { path(r); x.strokeStyle = "rgba(130,214,240,.38)"; x.lineWidth = ky * .35 * hk; x.stroke(); }
  for (const r of rings) { path(r); x.fillStyle = land; x.fill(); x.strokeStyle = "rgba(255,255,255,.55)"; x.lineWidth = Math.max(1.2, ky * .035); x.stroke(); }
  for (const m of MAP) if (m.tr) { path(m.r); x.fillStyle = "#f3dfa0"; x.fill(); x.strokeStyle = "#ffffff"; x.lineWidth = Math.max(2, ky * .07); x.stroke(); }
  if (ky > 100) { x.strokeStyle = "#2f8fd0"; x.lineCap = "round"; x.lineWidth = ky * .035; x.beginPath(); [[27.2, 37.54], [27.38, 37.6], [27.6, 37.72], [27.95, 37.8], [28.4, 37.86], [28.9, 37.9], [29.4, 37.98]].forEach(([lo, la], i) => { const q = px(lo, la); i ? x.lineTo(q[0], q[1]) : x.moveTo(q[0], q[1]); }); x.stroke();
    x.beginPath(); x.moveTo(...px(27.38, 37.6)); x.lineTo(...px(27.42, 37.53)); x.stroke(); const q = px(27.47, 37.5); x.fillStyle = "#2f8fd0"; x.beginPath(); x.ellipse(q[0], q[1], ky * .11, ky * .055, .35, 0, 7); x.fill(); x.strokeStyle = "#fff"; x.lineWidth = ky * .012; x.stroke(); }
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t; }
const GU = { uSun: { value: V(.4, .5, .77).normalize() } };
const globeMat = (tex) => new THREE.ShaderMaterial({ uniforms: { uMap: { value: tex }, uSun: GU.uSun }, fog: false,
  vertexShader: `varying vec2 vUv; varying vec3 vN,vP; void main(){ vUv = uv; vN = normalize(mat3(modelMatrix)*normal); vec4 w = modelMatrix*vec4(position,1.); vP = w.xyz; gl_Position = projectionMatrix*viewMatrix*w; }`,
  fragmentShader: `uniform sampler2D uMap; uniform vec3 uSun; varying vec2 vUv; varying vec3 vN,vP; void main(){ vec3 n = normalize(vN); float d = dot(n,uSun), day = smoothstep(-.18,.22,d);
    vec3 b = texture2D(uMap,vUv).rgb; vec3 lit = b*(.62+.55*max(d,0.)), dark = b*vec3(.20,.27,.46)+vec3(.0,.012,.035); vec3 c = mix(dark,lit,day);
    vec3 Vv = normalize(cameraPosition-vP); c += pow(1.-max(dot(n,Vv),0.),3.)*vec3(.25,.5,.95)*.55; gl_FragColor = vec4(c,1.); }` });
GLOBE.add(new THREE.Mesh(sphGeo(-180, 180, -90, 90, 160, 80, GR), globeMat(mapTex(-180, 180, -90, 90, 4096, 2048))));
GLOBE.add(new THREE.Mesh(sphGeo(22, 34, 34, 42, 40, 28, GR + .03), globeMat(mapTex(22, 34, 34, 42, 4096, 2731))));
GLOBE.add(new THREE.Mesh(new THREE.SphereGeometry(GR * 1.08, 64, 40), new THREE.ShaderMaterial({ side: THREE.BackSide, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, fog: false,
  vertexShader: `varying vec3 vN; void main(){ vN = normalize(normalMatrix*normal); gl_Position = projectionMatrix*modelViewMatrix*vec4(position,1.); }`,
  fragmentShader: `varying vec3 vN; void main(){ float i = pow(clamp(-normalize(vN).z/.378,0.,1.),2.2); gl_FragColor = vec4(vec3(.35,.62,1.)*i*.95,1.); }` })));
{ const n = 1400, p = new Float32Array(n * 3); for (let i = 0; i < n; i++) { const a = rnd() * 6.283, b = Math.acos(2 * rnd() - 1); p.set([Math.sin(b) * Math.cos(a) * 2600, Math.cos(b) * 2600, Math.sin(b) * Math.sin(a) * 2600], i * 3); }
  const g = new THREE.BufferGeometry(); g.setAttribute("position", new THREE.BufferAttribute(p, 3)); const s = new THREE.Points(g, new THREE.PointsMaterial({ color: 0xffffff, size: 3.2, sizeAttenuation: false, transparent: true, opacity: .8, fog: false })); s.frustumCulled = false; GLOBE.add(s); }
const globeCam = (lo, la, D, fov = 30, sh = .05) => { camera.fov = fov; camera.updateProjectionMatrix(); camera.position.copy(ll(lo, la, D)); camera.up.set(0, 1, 0); camera.lookAt(0, 0, 0); camera.rotateX(-sh); camera.updateMatrixWorld(); camera.matrixWorldInverse.copy(camera.matrixWorld).invert(); };

// ---- kamera ----
const camSet = (p, t, fov = 40) => { camera.position.copy(p); camera.up.set(0, 1, 0); camera.lookAt(t); camera.fov = fov; camera.updateProjectionMatrix(); camera.updateMatrixWorld(); camera.matrixWorldInverse.copy(camera.matrixWorld).invert(); };
const mix3 = (a, b, u) => a.clone().lerp(b, u);
const _v = new THREE.Vector3();
// noktaların hepsi kadraja sığacak en yakın mesafe (altyazının üstünde kalır)
function fitCam(pts, az, el, fov = 40, o = {}) { const { minD = 3, maxD = 90, mx = .80, y0 = -.26, y1 = .80, cy = .24, yMax = 1e9, yMin = -1e9 } = o; const c = V(0, 0, 0); pts.forEach(p => c.add(p)); c.multiplyScalar(1 / pts.length);
  const a = az * D2R, e = el * D2R, dir = V(Math.cos(e) * Math.sin(a), Math.sin(e), Math.cos(e) * Math.cos(a));
  camera.fov = fov; camera.updateProjectionMatrix(); camera.up.set(0, 1, 0); const sh = Math.atan(cy * Math.tan(fov * D2R / 2));
  const put = (D) => { camera.position.copy(c).addScaledVector(dir, D); camera.position.y = clamp(camera.position.y, yMin, yMax); camera.lookAt(c); camera.rotateX(-sh); camera.updateMatrixWorld(); camera.matrixWorldInverse.copy(camera.matrixWorld).invert(); };
  const ok = (D) => { put(D); for (const p of pts) { _v.copy(p).project(camera); if (Math.abs(_v.x) > mx || _v.y < y0 || _v.y > y1 || _v.z > 1) return false; } return true; };
  let lo = minD, hi = maxD; if (ok(lo)) return lo; for (let i = 0; i < 22; i++) { const m = (lo + hi) / 2; if (ok(m)) hi = m; else lo = m; } put(hi); return hi; }
const UW = { yMax: -.45, yMin: DEPTH + .5 };

// ---- sahneler ----
const BAFA = [27.47, 37.5], SARG = [-60, 28];
const HOOKA = 1.62;                                    // kanca: göl altı → küre kesmesi
const hookLake = (ht, st) => { const dir = V(1, .03, .28), p = V(-5 + ht * 1.9, DEPTH + 2.2, -1 + ht * .5); st.set = "lake"; st.un = 1; st.wat = "lake"; st.hero = { p, dir, sc: .55, amp: .95, curl: .75 + .12 * Math.sin(ht * .8), col: [C_YEL] }; st.school = ht; fitCam(eelPts(p, dir, .55, .75, .95), 38 + ht * 2.5, 9, 40, { ...UW, y0: -.2, y1: .7 }); };
const S = (name, w, fn) => [name, w === 0 ? 0 : AT(w), fn];
const SC = [
  S("hook", 0, (lt, d, T, st) => { if (T < HOOKA) return hookLake(T, st); const u = sm((lt - HOOKA) / 2.3); globeCam(lerp(27.5, -17, u), lerp(37.5, 34, u), lerp(128, 600, u)); st.set = "globe"; st.g = { pin: 1, routeB: [0, clamp((lt - HOOKA - .25) / 2.2)], km: clamp((lt - HOOKA - .15) / .3), sarg: sm((lt - 4.0) / .4), flow: lt > 4.1 ? 1 : 0 }; }),
  S("secret", "Ama", (lt, d, T, st) => { globeCam(lerp(-17, -15, lt / d), 34, lerp(600, 585, lt / d)); st.set = "globe"; st.g = { pin: 1, route: [0, 1], dim: sm(lt / .5), back: [0, clamp((lt - .5) / 1.6)], q: (lt - 1.9) }; }),
  S("rewind", "Baştan", (lt, d, T, st) => { const u = clamp((lt - .45) / (d - .45)), k = sm(u); globeCam(lerp(-15, -52, k), lerp(34, 30, k), lerp(585, 430, k)); st.set = "globe"; st.rw = 1; st.ru = u; st.g = { pin: 1, route: [0, 1 - k], back: [0, 1 - sm(u * 2)] }; }),
  S("cta", "Videolarımızı", (lt, d, T, st) => { globeCam(-52 - lt * .5, 30, 430 - lt * 2); st.set = "globe"; st.g = {}; }),
  S("sargasso", "Burası", (lt, d, T, st) => { const u = sm(lt / 1.1); globeCam(lerp(-54, -60, u), lerp(30, 28, u), lerp(422, 300, u)); st.set = "globe"; st.g = { sarg: sm((lt - .35) / .4), sargLab: pop(lt, .55) }; }),
  S("atlantik", "Atlantik'in", (lt, d, T, st) => { camSet(V(-46 + lt * 4, 13 - lt * 1.2, 76 - lt * 7), V(8, 0, -24), 46); st.set = "sea"; st.sarg = 1; }),
  S("yumurta", "Yılan", (lt, d, T, st) => { camSet(V(.6, -10.9, 13.5 - lt * .9), V(0, -11.8, 0), 40); st.set = "sea"; st.un = 1; st.wat = "sea"; st.eggs = { c: V(0, -12, 0), r: [1.9, 2.6, 1.9], s: clamp(lt / .5), hatch: sm((lt - .9) / 1.0) }; }),
  S("benzemiyor", "Ama", (lt, d, T, st) => { const p = V(1.2 + lt * .25, -12, 0), dir = V(1, .04, .1); st.set = "sea"; st.un = 1; st.wat = "sea"; st.leaf = { p, dir, sc: .3 }; fitCam(eelPts(p, dir, .3, 0, 2.0), 8 + lt * 5, 4, 40, { minD: 5 }); }),
  S("yaprak", "Yaprak", (lt, d, T, st) => { const p = V(1.9, -12, 0), dir = V(1, .04, .1); st.set = "sea"; st.un = 1; st.wat = "sea"; st.leaf = { p, dir, sc: .3 }; const az = 14 + 70 * (sm((lt - .1) / .8) - sm((lt - 1.5) / .9)) + lt * 3; fitCam(eelPts(p, dir, .3, 0, 2.0), az, -16, 40, { minD: 6.2, cy: .2 }); }),
  S("soru1", "Peki", (lt, d, T, st) => { const u = sm(lt / 1.5); globeCam(lerp(-60, -17, u), lerp(28, 35, u), lerp(300, 600, u)); st.set = "globe"; st.g = { pin: sm((lt - 1.2) / .3), dot: SARG, q2: lt - 1.5 }; }),
  S("akinti", "Kendi", (lt, d, T, st) => { camSet(V(-1.5 + lt * .9, -10.2, 15), V(.5 + lt * .9, -11, 0), 40); st.set = "sea"; st.un = 1; st.wat = "sea"; st.larvae = T; st.stream = T; }),
  S("gulf", "Gulf", (lt, d, T, st) => { globeCam(-37 + lt * 1.2, 40, 480); st.set = "globe"; st.g = { route: [0, clamp(lt / 1.7) * .62], rhead: 1, flow: 1, gs: sm((lt - .7) / .3) }; }),
  S("yil", "Yolculuk", (lt, d, T, st) => { globeCam(-34.3 + lt * 1.2, 40, 480); st.set = "globe"; st.g = { route: [0, .62], rhead: 1, flow: 1 }; st.sunSpin = lt / d; }),
  S("kiyi", "Kıyıya", (lt, d, T, st) => { const p = V(lt * .5, -3.6, 0), dir = V(1, 0, .15), m = sm((lt - .35) / 1.1); st.set = "sea"; st.un = 1; st.wat = "coast"; st.coast = 1; st.leaf = { p: p.clone().add(V(.9, 0, 0)), dir, sc: .3 * (1 - m * .75), a: 1 - m }; st.glassHero = { p: p.clone().add(V(1.3, 0, 0)), dir, sc: .24, a: m }; fitCam(eelPts(p.clone().add(V(1.3, 0, 0)), dir, .3, 0, 1.6), 18 + lt * 4, 7, 40, { minD: 5.5, yMax: -.4 }); }),
  S("cam", "Artık", (lt, d, T, st) => { const c = V(2.5 + lt * 1.1, -3.6, .4 + lt * .15); st.set = "sea"; st.un = 1; st.wat = "coast"; st.coast = 1; st.glass = { c, t: T }; fitCam([c.clone().add(V(3, 1, 1.5)), c.clone().add(V(-3.4, -1, -1.5)), c.clone().add(V(3, -1, -1.5)), c.clone().add(V(-3.4, 1, 1.5))], 24 + lt * 4, 8, 40, { yMax: -.4 }); }),
  S("cebelitarik", "Cebelitarık'tan", (lt, d, T, st) => { const u = sm(lt / 1.3); globeCam(lerp(-31, -4, u), lerp(40, 36.5, u), lerp(480, 152, u)); st.set = "globe"; st.g = { route: [0, lerp(.62, .82, clamp(lt / d))], rhead: 1, labs: [["CEBELİTARIK", -5.6, 36, 0, -120, sm((lt - .9) / .3), "rgba(8,48,96,.92)", 50]] }; }),
  S("menderes", "Büyük", (lt, d, T, st) => { const M = 1.55; if (lt < M) { const u = sm(lt / 1.25); globeCam(lerp(-4, 27.1, u), lerp(36.5, 37.9, u), lerp(152, 113, u), 30, .03); st.set = "globe"; st.g = { route: [0, lerp(.82, 1, clamp(lt / 1.2))], rhead: 1, pin: pop(lt, 1.0) }; return; }
    const k = lt - M; camSet(V(-LR - 96 + k * 16, 30 - k * 3, 46 - k * 5), V(-LR - 6 + k * 14, 0, 0), 44); st.set = "lake"; st.river = k; st.labs = [["BÜYÜK MENDERES", [-LR - 60, 0, 0], 0, -130, sm(k / .25), "rgba(8,48,96,.92)", 50], ["BAFA GÖLÜ", [-LR + 60, 0, 0], 0, -110, sm((k - .5) / .3), "#e3141b", 58]]; }),
  S("sari", "Gölde", (lt, d, T, st) => { const g = sm(lt / 2.6), sc = lerp(.22, .55, g), p = V(-1 + lt * .9, DEPTH + 1.9, 0), dir = V(1, 0, .2); st.set = "lake"; st.un = 1; st.wat = "lake"; st.hero = { p, dir, sc, amp: .95, curl: .7, col: [C_GLASS, C_YEL, sm((lt - .3) / 1.9)], glass: 1 - sm((lt - .2) / 1.4) }; st.school = T; fitCam(eelPts(p, dir, .55, .7, .95), 40 + lt * 6, 20, 40, UW); }),
  S("zeki", "Asıl", (lt, d, T, st) => { camSet(V(-22 - lt * 2.5, 17, 46 - lt * 2), V(14, 0, -14), 46); st.set = "lake"; st.boat = [2 + lt * 5, 0, -12]; st.buoys = 1; }),
  S("begen", "Buraya", (lt, d, T, st) => { camSet(V(-2 + lt * 2.6, 3.4, 9), V(13 + lt * 2.6, 1.2, -12), 46); st.set = "lake"; st.boat = [12.4 + lt * 2.6, 0, -12]; st.buoys = 1; }),
  S("balikci", "Bafalı", (lt, d, T, st) => { const bx = 19; st.set = "lake"; st.boat = [bx, 0, -12]; const py = lerp(2.1, DEPTH + 1.3, sm((lt - .35) / 1.7)), pp = V(bx + 1, py, -7.2); st.pinter = [pp, .5, .5 - py]; fitCam([V(bx - 5.6, 0, -12), V(bx + 6.6, 0, -12), V(bx - .6, 5.2, -12), V(bx - 3, -3.5, -7.2), V(bx + 3.5, -3.5, -7.2), V(bx + 3.5, 2.6, -7.2)], 52 - lt * 5, 16, 44); st.labs = [["PİNTER", [bx + 1, Math.max(py, .4) + 1.3, -7.2], 0, -70, sm((lt - .9) / .3), "#e3141b", 60]]; st.splash = lt - .95; }),
  S("pinter", "Pinter,", (lt, d, T, st) => { const c = V(0, DEPTH + 1.6, 0); st.set = "lake"; st.un = 1; st.wat = "lake"; st.fogD = .015; st.pinter = [c, 1, -DEPTH]; fitCam(pinterPts(c), 58 - lt * 5, 20, 40, { ...UW, y1: .72 }); st.labs = [["PİNTER", "top", 0, 0, 1, "#e3141b", 60, pop(lt, .2)]]; }),
  S("huni", "Balık", (lt, d, T, st) => { const c = V(0, DEPTH + 1.6, 0), u = sm(lt / (d - .5)), x = lerp(PL / 2 + 2.6, 1.1, u), ins = sm((x - PL / 2 + 3.2) / -1.2); st.set = "lake"; st.un = 1; st.wat = "lake"; st.fogD = .013; st.pinter = [c, 1, -DEPTH]; st.hero = { p: V(x, c.y - .05, 0), dir: V(-1, 0, 0), sc: .42, amp: lerp(.8, .35, ins), curl: -ins * .9, col: [C_YEL] }; fitCam([V(-.5, c.y - PR, -PR), V(-.5, c.y + PR, PR), V(-.5, c.y + PR, -PR), V(-.5, c.y - PR, PR), V(PL / 2 + 6.6, c.y - .6, 0), V(PL / 2 + 6.6, c.y + .6, 0)], 60 - lt * 3, 16, 40, { ...UW, y1: .72 }); st.arr = [[[PL / 2 + 4.6, c.y + 1.8, 0], [PL / 2 + 2.4, c.y + 1.8, 0], [PL / 2 - .2, c.y + .9, 0]], (lt - .25) / .8, io(lt, .25, 1.9, .3)]; }),
  S("kota", "Av", (lt, d, T, st) => { const u = sm(lt / 1.9); globeCam(lerp(27.1, 78, u), lerp(37.9, 40, u), lerp(113, 680, u)); st.set = "globe"; st.g = { pin: 1, kore: clamp((lt - .9) / 1.9) }; }),
  S("soru2", "Peki", (lt, d, T, st) => { const c = V(0, DEPTH + 1.6, 0); st.set = "lake"; st.un = 1; st.wat = "lake"; st.fogD = .014; st.pinter = [c, 1, -DEPTH]; st.pass = lt; fitCam([...pinterPts(c), V(2, c.y + 3.4, 3)], 122 + lt * 4, 20, 40, { ...UW, y1: .7 }); }),
  S("sir", "İşte", (lt, d, T, st) => { const p = V(-lt * 1.2, DEPTH + 2.3, 0), dir = V(-1, .02, .25); st.set = "lake"; st.un = 1; st.wat = "dusk"; st.hero = { p, dir, sc: .55, amp: .95, curl: -.7, col: [C_YEL] }; fitCam(eelPts(p, dir, .55, -.7, .95), -40 - lt * 4, 10, 40, UW); }),
  S("gumus", "Sonbaharda", (lt, d, T, st) => { const p = V(-1.7 - lt * 1.2, DEPTH + 2.3, .2), dir = V(-1, .02, .25); st.set = "lake"; st.un = 1; st.wat = "dusk"; st.hero = { p, dir, sc: .55, amp: .95, curl: -.7, col: [C_YEL, C_SIL, sm((lt - .45) / 1.35)], spec: lerp(.45, 1.1, sm((lt - .45) / 1.35)) }; fitCam(eelPts(p, dir, .55, -.7, .95), -62 + lt * 6, 14, 40, UW); }),
  S("goz", "Gözleri", (lt, d, T, st) => { const p = V(-4.6 - lt * .4, DEPTH + 2.3, .4), dir = V(-1, .02, .25); st.set = "lake"; st.un = 1; st.wat = "dusk"; st.hero = { p, dir, sc: .55, amp: .5, curl: -.5, col: [C_SIL], spec: 1.1 }; st.eye = 1 + .85 * sm((lt - .15) / .75); fitCam(eelPts(p, dir, .55, -.5, .3, 3.4), -38 + lt * 4, 8, 40, { ...UW, minD: 2.5 }); }),
  S("mide", "Midesi", (lt, d, T, st) => { const p = V(2.6 - lt * .5, DEPTH + 2.6, 0), dir = V(-1, 0, 0); st.set = "lake"; st.un = 1; st.wat = "dusk"; st.fogD = .014; st.hero = { p, dir, sc: .55, amp: .4, curl: 0, col: [C_SIL], spec: .8, xray: sm(lt / .35) }; st.eye = 1.85; st.stom = 1 - .82 * sm((lt - .5) / 1.2); st.food = 1; fitCam(eelPts(p, dir, .55, 0, .6), 180 - 14 + lt * 4, 6, 40, { ...UW, cy: .22 }); }),
  S("gece", "Karanlık", (lt, d, T, st) => { const N = 3.05; if (lt < N) { camSet(V(-LR + 24 - lt * 12, 10, 3), V(-LR - 22 - lt * 12, 0, 0), 46); st.set = "lake"; st.night = 1; st.leave = lt; return; }
    const k = lt - N, u = sm(k / 2.6); globeCam(lerp(22, -17, u), lerp(37, 34, u), lerp(230, 600, u)); st.set = "globe"; st.gnight = 1; st.g = { pin: 1, back: [0, clamp((k - .1) / 2.5)], bflow: 1 }; }),
  S("aylarca", "Hiç", (lt, d, T, st) => { const p = V(1 - lt * 1.4, -40, 0), dir = V(-1, -.03, .2); st.set = "sea"; st.un = 1; st.wat = "deep"; st.hero = { p, dir, sc: .55, amp: .95, curl: -.6, col: [C_SIL], spec: 1.0 }; st.eye = 1.85; fitCam(eelPts(p, dir, .55, -.6, .95), -58 - lt * 5, -9, 40, {}); }),
  S("olum", "Doğduğu", (lt, d, T, st) => { const s = Math.min(lt, 1.4), p = V(-1 - s * 1.0, -40 - sm((lt - 1.5) / 1.5) * 1.6, .3), dir = V(-1, -.03 - sm((lt - 1.5) / 1.5) * .45, .2); st.set = "sea"; st.un = 1; st.wat = "deep"; st.hero = { p, dir, sc: .55, amp: lerp(.9, .15, sm((lt - .9) / 1.2)), curl: -.6, col: [C_SIL], spec: 1.0, alpha: 1 - sm((lt - 1.7) / 1.2) }; st.eye = 1.85; st.eggs = { c: V(2.4, -40.5, -.4), r: [2.0, 1.1, 1.3], s: sm((lt - .75) / .9), hatch: 0, glow: 1 }; fitCam([...eelPts(V(-2.4, -40, .3), V(-1, -.03, .2), .55, -.6, .95), V(4.4, -41.5, -.4), V(4.4, -39.5, -.4)], -30 - lt * 3, -6, 40, {}); }),
  S("uydu", "Bu", (lt, d, T, st) => { globeCam(-45 + lt * .6, 33, 345); st.set = "globe"; st.gnight = 1; st.g = { sat: clamp((lt - .5) / 2.2), satLab: pop(lt, .45) }; }),
  S("kimse", "Ama", (lt, d, T, st) => { camSet(V(Math.sin(lt * .25) * 2, -40, 12 - lt * .3), V(0, -39.2, 0), 40); st.set = "sea"; st.un = 1; st.wat = "deep"; st.eggs = { c: V(0, -38.2, 0), r: [2.2, 2.0, 2.0], s: 1, hatch: 0, glow: 1 }; }),
  S("yorum", "Sen", (lt, d, T, st) => hookLake(T - END, st)),
  S("logo", "Merak", (lt, d, T, st) => hookLake(T - END, st)),
];
window.SC = SC.map(s => [s[0], s[1]]);

// ---- 2B katman ----
//@@OLD 296-324
//@@OLD 327-329
function line2(ps, a, col, lw, dash) { if (a <= 0 || ps.length < 2) return; ox.save(); ox.globalAlpha = a; ox.lineCap = "round"; ox.lineJoin = "round"; if (dash) ox.setLineDash(dash);
  for (const [k, cc] of [[lw * 1.65, "rgba(10,25,40,.55)"], [lw, col]]) { ox.strokeStyle = cc; ox.lineWidth = k; ox.beginPath(); ps.forEach((p, i) => i ? ox.lineTo(...p) : ox.moveTo(...p)); ox.stroke(); } ox.restore(); }
const gp = (lo, la, h = .4) => { const p = ll(lo, la, GR + h); if (p.dot(camera.position) < GR * GR) return null; _v.copy(p).project(camera); return [(_v.x + 1) / 2 * W, (1 - _v.y) / 2 * H]; };
const cpt = (curve, u, h = .4) => { const p = curve.getPoint(clamp(u)); return gp(p.x, p.y, h); };
const cseg = (curve, u0, u1, rev, hf) => { const ps = [], n = Math.max(2, Math.ceil(110 * Math.abs(u1 - u0))); for (let i = 0; i <= n; i++) { const u = lerp(u0, u1, i / n), q = cpt(curve, rev ? 1 - u : u, hf ? hf(u) : .4); if (q) ps.push(q); } return ps; };
function drawPin(q, s) { if (!q || s <= 0) return; ox.save(); ox.translate(q[0], q[1]); ox.scale(s, s); ox.fillStyle = "#e3141b"; ox.strokeStyle = "#fff"; ox.lineWidth = 7; ox.beginPath(); ox.moveTo(0, 0); ox.bezierCurveTo(-52, -62, -46, -134, 0, -134); ox.bezierCurveTo(46, -134, 52, -62, 0, 0); ox.fill(); ox.stroke(); ox.fillStyle = "#fff"; ox.beginPath(); ox.arc(0, -88, 18, 0, 7); ox.fill(); ox.restore(); }
function drawGlobe2D(g, T, lt) {
  if (g.sarg) { const ps = []; for (let i = 0; i <= 64; i++) { const a = i / 64 * 6.2832, q = gp(SARG[0] + Math.cos(a) * 12, SARG[1] + Math.sin(a) * 6); if (q) ps.push(q); } line2(ps, g.sarg, "#ffd54a", 8, [22, 20]); }
  if (g.route && g.route[1] > g.route[0]) { const ps = cseg(RCURVE, g.route[0], g.route[1]); const a = 1 - .55 * (g.dim || 0); if (g.rhead) arrow2(ps, a, "#ffd54a", 15); else line2(ps, a, "#ffd54a", 15); }
  if (g.routeB && g.routeB[1] > 0) line2(cseg(RCURVE, g.routeB[0], g.routeB[1], true), 1, "#ffd54a", 15);
  if (g.flow) { const u1 = g.route ? g.route[1] : 1; for (let k = 0; k < 12; k++) { const u = ((k / 12 + T * .13) % 1) * u1, q = cpt(RCURVE, u); if (q) { ox.fillStyle = "#fff"; ox.beginPath(); ox.arc(q[0], q[1], 6.5, 0, 7); ox.fill(); } } }
  if (g.back && g.back[1] > 0) { const ps = cseg(RCURVE, g.back[0], g.back[1], true, () => 1.6); if (ps.length > 2) arrow2(ps, 1, "#dfe9f5", 15); if (g.bflow) for (let k = 0; k < 9; k++) { const u = ((k / 9 + T * .13) % 1) * g.back[1], q = cpt(RCURVE, 1 - u, 1.6); if (q) { ox.fillStyle = "#6fb6ff"; ox.beginPath(); ox.arc(q[0], q[1], 6, 0, 7); ox.fill(); } } }
  if (g.kore) { const ps = cseg(KCURVE, 0, g.kore, false, (u) => .4 + 9 * Math.sin(Math.PI * clamp(u))); if (ps.length > 2) arrow2(ps, 1, "#e3141b", 14); const q = gp(129, 35.6); if (q) pill("GÜNEY KORE", q[0] - 150, q[1] - 110, sm((g.kore - .85) / .1), "#e3141b", 54, pop(g.kore, .85)); }
  if (g.dot) { const q = gp(...g.dot); if (q) { const r = 16 + 5 * Math.sin(T * 6); ox.fillStyle = "rgba(255,213,74,.35)"; ox.beginPath(); ox.arc(q[0], q[1], r * 2.2, 0, 7); ox.fill(); ox.fillStyle = "#ffd54a"; ox.strokeStyle = "#0c1a26"; ox.lineWidth = 5; ox.beginPath(); ox.arc(q[0], q[1], r, 0, 7); ox.fill(); ox.stroke(); } }
  if (g.pin) drawPin(gp(...BAFA), Math.min(1.25, g.pin));
  if (g.km) { const q = cpt(RCURVE, .45); pill("7.000 KM", W / 2, 420, g.km, "#e3141b", 84, pop(g.km * .35, 0)); }
  if (g.sargLab) { const q = gp(SARG[0], SARG[1] - 7.5); if (q) pill("SARGASSO DENİZİ", clamp(q[0], 330, W - 330), Math.min(q[1] + 70, 1240), 1, "#e3141b", 58, g.sargLab); }
  if (g.gs) { const q = gp(-52, 44); if (q) pill("GULF STREAM", clamp(q[0], 260, W - 260), q[1] - 90, g.gs, "rgba(8,48,96,.92)", 54); }
  if (g.q !== undefined) { const q = gp(SARG[0] + 4, SARG[1] + 3); if (q) big("?", q[0], q[1] - 130, pop(g.q, 0), 230, "#ffd54a"); }
  if (g.q2 !== undefined) big("?", W / 2, 470, pop(g.q2, 0), 260);
  for (const [txt, lo, la, dx, dy, a, bg, fs] of g.labs || []) { const q = gp(lo, la); if (q) pill(txt, clamp(q[0] + dx, 280, W - 280), q[1] + dy, a, bg, fs); }
  if (g.sat !== undefined) { const n = Math.floor(g.sat * 30); ox.fillStyle = "#ffd54a"; let last = null; for (let i = 0; i <= n; i++) { const u = i / 30, q = gp(lerp(-28, -60, u) + Math.sin(u * 9) * 2, lerp(38, 28, u) + Math.cos(u * 7) * 1.2); if (q) { ox.beginPath(); ox.arc(q[0], q[1], 8.5, 0, 7); ox.fill(); last = q; } }
    const q0 = gp(-28, 38); if (q0) pill("AZORLAR", Math.min(q0[0] + 30, W - 190), q0[1] - 80, sm(g.sat / .15), "rgba(8,48,96,.92)", 46); pill("UYDU TAKİBİ · 2022", W / 2, 330, 1, "#e3141b", 58, g.satLab);
    const sx = 760 - g.sat * 240, sy = 560 + Math.sin(g.sat * 3) * 18; if (last) { ox.save(); ox.strokeStyle = "rgba(160,215,255,.55)"; ox.lineWidth = 4; ox.setLineDash([10, 14]); ox.beginPath(); ox.moveTo(sx, sy + 30); ox.lineTo(last[0], last[1]); ox.stroke(); ox.restore(); const r = ((T * 1.4) % 1) * 46; ox.strokeStyle = `rgba(255,213,74,${1 - r / 46})`; ox.lineWidth = 5; ox.beginPath(); ox.arc(last[0], last[1], 12 + r, 0, 7); ox.stroke(); }
    ox.save(); ox.translate(sx, sy); ox.rotate(-.42); ox.lineJoin = "round"; ox.strokeStyle = "#0c1a26"; ox.lineWidth = 6; for (const dx of [-150, 44]) { ox.fillStyle = "#2f73d8"; ox.beginPath(); ox.rect(dx, -24, 106, 48); ox.fill(); ox.stroke(); ox.strokeStyle = "rgba(255,255,255,.55)"; ox.lineWidth = 2; for (let k = 1; k < 4; k++) { ox.beginPath(); ox.moveTo(dx + k * 26.5, -24); ox.lineTo(dx + k * 26.5, 24); ox.stroke(); } ox.strokeStyle = "#0c1a26"; ox.lineWidth = 6; }
    ox.fillStyle = "#eef2f5"; ox.beginPath(); ox.roundRect(-44, -36, 88, 72, 12); ox.fill(); ox.stroke(); ox.fillStyle = "#c9d2da"; ox.beginPath(); ox.arc(0, 52, 22, Math.PI, 0); ox.fill(); ox.stroke(); ox.restore(); }
}
function overlay(id, lt, d, T, st) {
  ox.clearRect(0, 0, W, H); cv.style.filter = st.rw ? "saturate(.6) contrast(1.15)" : "none";
  if (st.g) drawGlobe2D(st.g, T, lt);
  if (st.night && st.set === "lake") { ox.fillStyle = "rgba(255,255,255,.85)"; for (let i = 0; i < 46; i++) { const tw = .5 + .5 * Math.sin(T * 3 + i * 1.7); ox.globalAlpha = .45 + .5 * tw; ox.fillRect((i * 263.1) % W, (i * 157.7) % 360, 3 + (i % 3), 3 + (i % 3)); } ox.globalAlpha = 1; }
  if ((id === "hook" && T < HOOKA) || id === "yorum") pill("BAFA GÖLÜ", W / 2, 330, id === "hook" ? 1 - sm((T - HOOKA + .3) / .25) : 0, "#e3141b", 64, pop(T, .2));
//@@OLD 354-363
  if (id === "cta") ctaCard(lt);
  if (st.arr) arrow(st.arr[0], st.arr[1], st.arr[2], "#ffffff");
  if (id === "akinti") arrow([[-5 + lt * .9, -9.2, 3], [-1 + lt * .9, -9.5, 3], [3 + lt * .9, -9.3, 3], [6.2 + lt * .9, -9.0, 3]], (lt - .35) / .9, io(lt, .35, d, .3), "#ffffff");
//@@OLD 367-368
  for (const [txt, pos, dx, dy, a, bg, fs, sc] of st.labs || []) { const q = pos === "top" ? [W / 2, 330] : proj(...pos); pill(txt, clamp(q[0] + dx, 300, W - 300), clamp(q[1] + dy, 300, 1260), a, bg, fs, sc === undefined ? 1 : sc); }
  if (id === "soru2") big("?", W / 2, 470, pop(lt, .45), 260);
  if (id === "kimse") big("?", W / 2, 760, pop(lt, .6) * (1 - sm((lt - d + .4) / .3)), 300, "#ffd54a");
//@@OLD 376-378
  for (const nm of ["yumurta", "akinti", "kiyi", "sari", "pinter", "soru2", "aylarca", "kimse", "yorum"]) { const sc = SC.find(s => s[0] === nm); if (sc) bubbles(T, sc[1]); }
  for (const [nm, off] of [["hook", HOOKA], ["atlantik", 0], ["soru1", 0], ["gulf", 0], ["cebelitarik", 0], ["menderes", 1.55], ["zeki", 0], ["kota", 0], ["gece", 0], ["gece", 3.05], ["uydu", 0]]) { const sc = SC.find(s => s[0] === nm); if (sc) { const a = 1 - Math.abs(T - sc[1] - off) / .17; if (a > 0) { ox.fillStyle = nm === "gece" || nm === "uydu" ? `rgba(4,10,26,${sm(a)})` : `rgba(255,255,255,${sm(a)})`; ox.fillRect(0, 0, W, H); } } }
  if (!window.NOCAP) caption(T);
}

// ---- set uygulama ----
const SKYS = { day: [0x1f6fc8, 0xbfe3f5], night: [0x030817, 0x13254a], sea: [0x1b5fb8, 0xcde6f7] };
const WAT = { lake: { tint: 0x2aa9a0, up: 0xa8efe4, dn: 0x1c6f6c, fogD: .026, sh: .16 }, dusk: { tint: 0x2a8f8c, up: 0xffd9a0, dn: 0x174f52, fogD: .026, sh: .2 }, coast: { tint: 0x1b86ac, up: 0x8fe0ee, dn: 0x125a78, fogD: .026, sh: .16 }, sea: { tint: 0x1467b8, up: 0x7cc6ff, dn: 0x072a66, fogD: .02, sh: .15 }, deep: { tint: 0x0d3c7c, up: 0x3f8fd8, dn: 0x041230, fogD: .012, sh: .1 } };
const gGeceT = SC.find(s => s[0] === "gece")[1];
window.seek = (T) => {
  T = clamp(T, 0, END); let i = SC.length - 1; while (i > 0 && T < SC[i][1]) i--; const [id, s, fn] = SC[i], d = (SC[i + 1] ? SC[i + 1][1] : END) - s, lt = T - s;
  const st = {};
  if (id === "rewind" && lt < .45) { const Tv = lerp(s - .02, 0, lt / .45); let j = 0; while (SC[j + 1][1] <= Tv) j++; SC[j][2](Tv - SC[j][1], SC[j + 1][1] - SC[j][1], Tv, st); st.rw = 1; st.vt = Tv; }
  else fn(lt, d, T, st);
  U.uT.value = st.rw ? 20 - lt * 6 : T >= SC[SC.length - 2][1] ? T - END + 100 : T + 100; U.uUn.value = st.un ? 1 : 0;
  const G = st.set === "globe";
  LAKE.visible = st.set === "lake"; SEA.visible = st.set === "sea"; GLOBE.visible = G; sky.visible = !st.un && !G; dome.visible = !!st.un; shafts.visible = !!st.un; motes.visible = !!st.un;
  ALL.forEach(g => { g.visible = false; g.userData.sh.visible = false; }); EGGS.forEach(e => e.visible = false); STREAM.forEach(e => e.visible = false); FOOD.forEach(f => f.visible = false);
  boat.visible = false; pinter.visible = false; buoys.visible = !!st.buoys; sarg.visible = !!st.sarg; seaBed.visible = SEA.userData.peb.visible = !!st.coast; stomach.visible = false;
  const night = st.night || 0;
  if (G) { scene.fog = null; scene.background.setHex(0x030814); const cd = camera.position.clone().normalize(), rt = V(1, 0, 0).applyQuaternion(camera.quaternion), up = V(0, 1, 0).applyQuaternion(camera.quaternion);
    if (st.sunSpin !== undefined) { const a = st.sunSpin * 6.2832 * 2; GU.uSun.value.copy(cd).multiplyScalar(Math.cos(a)).addScaledVector(rt, -Math.sin(a)).addScaledVector(up, .3).normalize(); }
    else if (st.gnight) GU.uSun.value.copy(cd).multiplyScalar(-.22).addScaledVector(rt, .92).addScaledVector(up, .28).normalize();
    else GU.uSun.value.copy(cd).multiplyScalar(.74).addScaledVector(up, .46).addScaledVector(rt, -.5).normalize(); }
  if (st.un) { const w = WAT[st.wat || "lake"], fd = st.fogD || w.fogD; scene.fog = FOG; FOG.density = fd; FOG.color.setHex(w.tint); scene.background.copy(FOG.color); U.uTint.value.copy(FOG.color); U.uFogD.value = fd; DOME.uUp.value.setHex(w.up); DOME.uMid.value.setHex(w.tint); DOME.uDn.value.setHex(w.dn); dome.position.copy(camera.position); SHU.uA.value = w.sh;
    const top = st.set === "lake" || st.coast ? -.05 : camera.position.y + 22, bot = st.set === "lake" || st.coast ? DEPTH : camera.position.y - 26, tx = camera.position.x, tz = camera.position.z, fw = V(0, 0, -1).applyQuaternion(camera.quaternion);
    shafts.children.forEach(r => { const u = r.userData, x = tx + fw.x * 14 + u[0], z = tz + fw.z * 14 + u[1] + 6; r.position.set(x, (top + bot) / 2, z); r.scale.set(u[2] * (1 + .25 * Math.sin(U.uT.value * .6 + u[3])), top - bot, 1); r.rotation.set(0, Math.atan2(camera.position.x - x, camera.position.z - z), u[4]); });
    const B = [34, st.set === "lake" || st.coast ? -DEPTH - .3 : 22, 34], cx = camera.position.x + fw.x * 9, cz = camera.position.z + fw.z * 9, cyy = st.set === "lake" || st.coast ? DEPTH / 2 : camera.position.y, wrap = (v, b) => ((v % b) + b) % b - b / 2;
    for (let k = 0; k < PN; k++) { const q = pSeed[k]; pPos[k * 3] = cx + wrap(q[0] * B[0] - cx + Math.sin(U.uT.value * .3 + q[3] * 6) * .4, B[0]); pPos[k * 3 + 1] = cyy + wrap(q[1] * B[1] - U.uT.value * .12 * (.5 + q[3]), B[1]); pPos[k * 3 + 2] = cz + wrap(q[2] * B[2] - cz, B[2]); } pGeo.attributes.position.needsUpdate = true; }
  if (st.set === "lake") { U.uSand.value.setRGB(.88, .84, .64); water.visible = !st.un; ceil.visible = !!st.un;
    if (!st.un) { SKY.uTop.value.setHex(night ? SKYS.night[0] : SKYS.day[0]); SKY.uHor.value.setHex(night ? SKYS.night[1] : SKYS.day[1]); scene.fog = FOGAIR; FOGAIR.color.copy(SKY.uHor.value); U.uSkyHor.value.copy(SKY.uHor.value); }
    hemi.intensity = lerp(1.9, .75, night); sun.intensity = lerp(2.0, .9, night); sun.color.setHex(night ? 0x8fa8ff : 0xfff2d8); sun.position.set(-30, 60, 25).setLength(300); U.uSunDir.value.copy(sun.position).normalize(); U.uSunCol.value.copy(sun.color).multiplyScalar(night ? .5 : 1);
  } else if (st.set === "sea") { U.uSand.value.setRGB(.93, .86, .68); const deep = st.wat === "deep"; hemi.intensity = deep ? .8 : 1.7; sun.intensity = deep ? .7 : 1.8; sun.color.setHex(0xe8f4ff); sun.position.set(-30, 60, 25);
    seaCeil.visible = !!st.un && !deep; seaTop.visible = !st.un; if (!st.un) { scene.fog = null; SKY.uTop.value.setHex(SKYS.sea[0]); SKY.uHor.value.setHex(SKYS.sea[1]); } }
  if (st.boat) { boat.visible = true; boat.position.set(st.boat[0], .15 + Math.sin(T * 1.1) * .06, st.boat[2]); boat.rotation.set(Math.sin(T * .9) * .015, 0, Math.sin(T * 1.3) * .02); }
  if (st.pinter) { const [c, sc, ropeL] = st.pinter; pinter.visible = true; pinter.position.copy(c); pinter.scale.setScalar(sc); const L = Math.max(.3, (ropeL - 1.6 * 0) / sc - .1), top = (0 - c.y) / sc; pinter.userData.rope.scale.y = Math.max(.3, top - .1); pinter.userData.buoy.position.set(-PL / 2 - 2.4, Math.max(.6, top + .15), 0); }
  const shadow = (g, L = 10) => { if (st.set !== "lake" || !st.un) return; const sh = g.userData.sh, h = g.position.y - DEPTH; sh.visible = true; sh.material.opacity = .2; const k = g.scale.x, yaw = g.rotation.y; sh.position.set(g.position.x - L * .42 * k * Math.cos(yaw) + h * .25, DEPTH + .05, g.position.z + L * .42 * k * Math.sin(yaw) - h * .1); sh.rotation.y = yaw; sh.scale.set(L * .5 * k, 1, 1.5 * k); };
  if (st.school !== undefined) for (const e of LEELS) { const a = st.school * e.w + e.ph, p = V(e.cx + Math.cos(a) * e.rr, e.y + .25 * Math.sin(a * 2.3), e.cz + Math.sin(a) * e.rr), dir = V(-Math.sin(a) * Math.sign(e.w), 0, Math.cos(a) * Math.sign(e.w)); setEel(e.g, p, dir, e.sc, .9, -Math.sign(e.w) * 10 * e.sc / e.rr * .9); colEel(e.g, C_YEL); eyeScale(e.g, 1); shadow(e.g); }
  if (st.pass !== undefined) LEELS.slice(0, 4).forEach((e, k) => { const p = V(9 - st.pass * 3.2 - k * 3.4, DEPTH + 3.6 + (k % 2) * .9, 2.6 - k * 1.1), dir = V(-1, 0, -.05 + k * .04); setEel(e.g, p, dir, .42, .9, (k % 2 ? 1 : -1) * .5); colEel(e.g, C_YEL); eyeScale(e.g, 1); shadow(e.g); });
  if (st.leave !== undefined) LEELS.forEach((e, k) => { const p = V(-LR + 20 - k * 9 - st.leave * 14.5, -.28, (k % 3 - 1) * 3.6 + Math.sin(k * 1.9) * 1.0), dir = V(-1, 0, 0); setEel(e.g, p, dir, 1.5, 1.0, 0); colEel(e.g, C_SIL, C_SIL, 0, 0, 1.6); e.g.userData.mat.uniforms.uBack.value.setHex(0xaab8cc); eyeScale(e.g, 1.8); });
  if (st.river !== undefined) GLASS.forEach((g, k) => { const p = V(-LR - 120 + ((k * 13.7 + st.river * 22) % 150), -.3, g.dz * 3.6), dir = V(1, 0, 0); setEel(g.g, p, dir, 1.05, 1.0, 0); colEel(g.g, C_GLASS, C_GLASS, 0, 0, 1.2); });
  if (st.hero) { const h = st.hero; setEel(hero, h.p, h.dir, h.sc, h.amp, h.curl); colEel(hero, h.col[0], h.col[1] || h.col[0], h.col[2] || 0, h.glass || 0, h.spec || .45); eyeScale(hero, st.eye || 1); const u = hero.userData.mat.uniforms; if (h.alpha !== undefined) { u.uAlpha.value = h.alpha; hero.userData.mat.depthWrite = h.alpha > .9; hero.userData.eyes.forEach(e => e.visible = h.alpha > .5); } else hero.userData.eyes.forEach(e => e.visible = true);
    if (h.xray) { u.uXray.value = h.xray; hero.userData.mat.depthWrite = false; } shadow(hero); }
  if (st.stom !== undefined) { stomach.visible = true; stomach.position.set(-2.55, -.03, 0); stomach.scale.set(.95 * lerp(.45, 1, st.stom), .2 * st.stom, .2 * st.stom); }
  if (st.leaf) { const l = st.leaf, g = LARVAE[0].g; setEel(g, l.p, l.dir, l.sc, .45, 0); g.userData.mat.uniforms.uAlpha.value = .3 * (l.a === undefined ? 1 : l.a); g.userData.eyes.forEach(e => e.visible = (l.a === undefined ? 1 : l.a) > .3); }
  if (st.glassHero) { const h = st.glassHero; setEel(hero2, h.p, h.dir, h.sc, .9, .3); colEel(hero2, C_GLASS, C_GLASS, 0, 1); hero2.userData.mat.uniforms.uAlpha.value = h.a; hero2.visible = h.a > .02; hero2.userData.mat.uniforms.uGlass.value = 1; hero2.userData.eyes.forEach(e => e.visible = h.a > .5); if (h.a < 1) { const u = hero2.userData.mat.uniforms; u.uGlass.value = 1; } hero2.scale.setScalar(h.sc * (.6 + .4 * h.a)); }
  if (st.glass) GLASS.forEach((g, k) => { const a = st.glass.t * .5 + g.ph, p = st.glass.c.clone().add(V(g.dx * .8 + 1.2 + Math.sin(a) * .25, g.dy * .75 + Math.sin(a * 1.3) * .12, g.dz * .55)); setEel(g.g, p, V(1, 0, .15 + Math.sin(a) * .08), g.sc * 1.35, .9, Math.sin(a * .7) * .5); colEel(g.g, C_GLASS, C_GLASS, 0, 1); });
  if (st.larvae !== undefined) LARVAE.forEach((l, k) => { const x = camera.position.x + (((l.x + st.larvae * 1.5 * (.8 + l.sc * 2)) % 22) + 22) % 22 - 11; setEel(l.g, V(x, l.y + Math.sin(st.larvae * .7 + l.ph) * .3, l.z), V(1, Math.sin(st.larvae * .5 + l.ph) * .12, .05), l.sc * 1.5, .35, 0); l.g.userData.mat.uniforms.uAlpha.value = .3; l.g.userData.eyes.forEach(e => e.visible = true); });
  if (st.stream !== undefined) STREAM.forEach(s => { s.visible = true; const u = s.userData; s.position.set(camera.position.x + ((u[0] + st.stream * 6.5 * u[3]) % 40) - 20, u[1], u[2]); });
  if (st.eggs) { const E = st.eggs; EGGS.forEach((e, k) => { const u = e.userData; e.visible = true; e.scale.setScalar(E.s * (1 - E.hatch) * (E.glow ? .8 : 1) * clamp(E.s * 2.2 - (k / EGGS.length) * 1.2)); e.position.set(E.c.x + u[0] * E.r[0] * (E.glow ? .35 + .65 * E.s : 1) + Math.sin(T * .5 + u[3]) * .18, E.c.y + u[1] * E.r[1] * (E.glow ? .35 + .65 * E.s : 1) + Math.sin(T * .6 + u[3]) * .12, E.c.z + u[2] * E.r[2]); });
    if (E.hatch) LARVAE.forEach((l, k) => { if (k >= 26) return; const u = EGGS[k].userData, o = 1 + E.hatch * .5; setEel(l.g, V(E.c.x + u[0] * E.r[0] * o, E.c.y + u[1] * E.r[1] * o, E.c.z + u[2] * E.r[2] * o), V(Math.cos(u[3]), Math.sin(u[3] * 2) * .3, Math.sin(u[3])), .03 + E.hatch * .075, .5, 0); l.g.userData.mat.uniforms.uAlpha.value = .32 * E.hatch; l.g.userData.eyes.forEach(e => e.visible = E.hatch > .5); }); }
  if (st.food) FOOD.forEach((f, k) => { if (k > 22) return; f.visible = true; const u = f.userData; f.position.set(hero.position.x - 1.5 + (u[0] * .5) + Math.sin(T * .5 + u[3]) * .3 + (T * .35 + u[3]) % 3 - 1.5, hero.position.y + .5 + (u[3] % 2) * .9 - ((T * .25 + u[3]) % 1.6) * .5, u[2] * .12 + .9); });
  boat.userData.man.rotation.z = Math.sin(T * 1.3) * .02;
  renderer.render(scene, camera);
  overlay(id, lt, d, T, st);
  if (st.splash !== undefined && st.splash > 0 && st.splash < .7) { const q = proj(st.pinter[0].x, 0, st.pinter[0].z), r = st.splash / .7; ox.strokeStyle = `rgba(255,255,255,${.9 * (1 - r)})`; ox.lineWidth = 8; for (const k of [1, 1.6]) { ox.beginPath(); ox.ellipse(q[0], q[1], 40 + r * 190 * k, 10 + r * 44 * k, 0, 0, 7); ox.stroke(); } if (!window.NOCAP) caption(T); }
  return id;
};
await document.fonts.load("76px PS", "ığüşöçİ"); window.seek(0); window.ready = true;
