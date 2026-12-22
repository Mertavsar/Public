//@@OLD 14-26
const FLAT = CH.flat();
const TW = (w, after = 0) => { const f = FLAT.find(x => x.s >= after - .02 && x.w.startsWith(w)); if (!f) { console.error("ANCHOR YOK", w); return END - .3; } return f.s - .06; };
//@@OLD 31-47
renderer.shadowMap.enabled = false;
const D2R = Math.PI / 180;
function CILDIRMAP(x, px, ky) { const q = px(43.25, 41.03); x.fillStyle = "#eaf7ff"; x.beginPath(); x.ellipse(q[0], q[1], ky * .12, ky * .065, -.5, 0, 7); x.fill(); x.strokeStyle = "#4aa8e0"; x.lineWidth = ky * .014; x.stroke(); }
const NOISE = `float h21(vec2 p){ p=fract(p*vec2(123.34,456.21)); p+=dot(p,p+45.32); return fract(p.x*p.y); }
float vn(vec2 p){ vec2 i=floor(p), f=fract(p); f=f*f*(3.-2.*f); return mix(mix(h21(i),h21(i+vec2(1,0)),f.x), mix(h21(i+vec2(0,1)),h21(i+vec2(1,1)),f.x), f.y); }
float fbm(vec2 p){ float a=.5,s=0.; for(int i=0;i<4;i++){ s+=a*vn(p); p*=2.03; a*=.5; } return s; }
`;
// ================= BUZ SETİ (Çıldır) =================
const ICE = new THREE.Group(); scene.add(ICE); const LAKE = ICE;
const ICE_T = .5, DEPTH = -12, HOLES = [[-9, 0], [9, 0], [27, 0], [-27, 0]], H0 = -9, HR = .6;
const IU = { uT: U.uT, uH: { value: HOLES.map(h => V(h[0], h[1], 0)) }, uCut: { value: 0 }, uMelt: { value: 0 }, uLight: { value: 1 }, uSkyHor: U.uSkyHor, uTint: U.uTint, uF: { value: 0 }, uSpring: { value: 0 } };
const HEAD = `uniform vec3 uH[4]; uniform float uCut,uMelt,uLight,uT,uF,uSpring; uniform vec3 uSkyHor,uTint; varying vec3 vW;
` + NOISE;
const SM = (fs, o = {}) => new THREE.ShaderMaterial({ uniforms: IU, vertexShader: vsW, fragmentShader: HEAD + fs, ...o });
const iceTop = new THREE.Mesh(new THREE.PlaneGeometry(4000, 4000).rotateX(-Math.PI / 2), SM(`void main(){
  if(uCut>.5 && vW.z>0.) discard;
  for(int i=0;i<4;i++){ if(distance(vW.xz,uH[i].xy)<uH[i].z) discard; }
  float m=fbm(vW.xz*.03+3.); if(m<uMelt*1.15-.1) discard;
  float n=fbm(vW.xz*.07), n2=fbm(vW.xz*.55+7.);
  vec3 snow=vec3(.95,.975,1.), ice=vec3(.60,.80,.94);
  float s=smoothstep(.40,.58,n+n2*.22); vec3 c=mix(ice,snow,s);
  float cr=abs(fbm(vW.xz*.2+20.)-.5); c=mix(c,vec3(.90,.97,1.),(1.-s)*smoothstep(.012,0.,cr)*.9);
  float cr2=abs(fbm(vW.xz*.45+40.)-.5); c=mix(c,vec3(.42,.66,.88),(1.-s)*smoothstep(.007,0.,cr2)*.55);
  c*=.93+.07*n2;
  for(int i=0;i<4;i++){ float r=uH[i].z; if(r>.02){ float d=distance(vW.xz,uH[i].xy); c=mix(c,vec3(1.),smoothstep(r+.55,r+.08,d)*.85); c*=1.-.3*smoothstep(r+.10,r,d); } }
  c=mix(c,vec3(.55,.78,.92),smoothstep(uMelt*1.15+.02,uMelt*1.15-.1,m)*step(.01,uMelt)*.8);
  c*=uLight; float dist=length(cameraPosition-vW); c=mix(c,uSkyHor,smoothstep(150.,1300.,dist)*.85);
  gl_FragColor=vec4(c,1.); }`)); ICE.add(iceTop);
const iceUnder = new THREE.Mesh(new THREE.PlaneGeometry(4000, 4000).rotateX(Math.PI / 2), SM(`void main(){
  if(uCut>.5 && vW.z>0.) discard;
  for(int i=0;i<4;i++){ if(distance(vW.xz,uH[i].xy)<uH[i].z) discard; }
  float n=fbm(vW.xz*.45); vec3 c=mix(vec3(.42,.78,.90),vec3(.84,.97,1.),n);
  c+=.28*smoothstep(.02,0.,abs(fbm(vW.xz*.22+20.)-.5));
  for(int i=0;i<4;i++){ float r=uH[i].z; if(r>.02){ float d=distance(vW.xz,uH[i].xy); c+=vec3(.55)*smoothstep(r+2.2,r,d); } }
  float dist=length(cameraPosition-vW); c=mix(c,uTint,(1.-exp(-uF*.7*dist))*.92);
  gl_FragColor=vec4(c,1.); }`, { side: THREE.DoubleSide })); iceUnder.position.y = -ICE_T; ICE.add(iceUnder);
const water = new THREE.Mesh(new THREE.PlaneGeometry(4000, 4000).rotateX(-Math.PI / 2), SM(`void main(){
  if(uCut>.5 && vW.z>0.) discard;
  vec3 c=mix(vec3(.04,.19,.29),vec3(.10,.42,.72),uSpring); float w=fbm(vW.xz*.35+vec2(uT*.25,uT*.18)); c+=(.06+.10*uSpring)*smoothstep(.5,.75,w);
  c+=uSpring*.25*smoothstep(.72,.8,fbm(vW.xz*1.4+vec2(-uT*.5,uT*.3)));
  c*=mix(1.,uLight,.6); float dist=length(cameraPosition-vW); c=mix(c,uSkyHor,smoothstep(150.,1300.,dist)*.8);
  gl_FragColor=vec4(c,1.); }`)); water.position.y = -.16; ICE.add(water);
const bottom = new THREE.Mesh(new THREE.PlaneGeometry(4000, 4000).rotateX(-Math.PI / 2), SM(`void main(){
  if(uCut>.5 && vW.z>0.) discard;
  vec3 c=vec3(.40,.42,.30)*(.75+.5*fbm(vW.xz*.3)); c+=.05*smoothstep(.6,.9,sin(vW.x*1.1+sin(vW.z*.8)*1.6)*sin(vW.z*1.3));
  float dist=length(cameraPosition-vW); c=mix(c,uTint,1.-exp(-uF*dist)); gl_FragColor=vec4(c,1.); }`)); bottom.position.y = DEPTH; ICE.add(bottom);
// kesit yüzleri (z=0)
const slabFront = new THREE.Mesh(new THREE.PlaneGeometry(400, ICE_T), SM(`void main(){
  for(int i=0;i<4;i++){ if(abs(vW.x-uH[i].x)<uH[i].z) discard; }
  float y=-vW.y/${ICE_T.toFixed(2)}; float n=fbm(vec2(vW.x*2.5,vW.y*14.)); vec3 c=mix(vec3(.50,.80,.96),vec3(.82,.95,1.),n);
  c+=.22*smoothstep(.03,0.,abs(fbm(vec2(vW.x*.9,vW.y*3.)+9.)-.5)); c=mix(c,vec3(1.),smoothstep(.16,.04,y)); c*=1.-.18*smoothstep(.75,1.,y);
  gl_FragColor=vec4(c*uLight,1.); }`)); slabFront.position.y = -ICE_T / 2; ICE.add(slabFront);
const soilFront = new THREE.Mesh(new THREE.PlaneGeometry(400, 40), SM(`void main(){ float y=(${DEPTH.toFixed(1)}-vW.y); vec3 c=mix(vec3(.36,.30,.22),vec3(.16,.13,.10),smoothstep(0.,9.,y))*(.85+.3*fbm(vW.xy*1.2)); c=mix(c,vec3(.44,.44,.32),smoothstep(.25,0.,y)); gl_FragColor=vec4(c,1.); }`)); soilFront.position.y = DEPTH - 20; ICE.add(soilFront);
const waterFront = new THREE.Mesh(new THREE.PlaneGeometry(400, -DEPTH - .16), new THREE.ShaderMaterial({ transparent: true, depthWrite: false, vertexShader: vsW, fragmentShader: `varying vec3 vW; void main(){ float k=clamp(-vW.y/12.,0.,1.); gl_FragColor=vec4(mix(vec3(.50,.90,.98),vec3(.01,.10,.24),k), mix(.10,.42,k)); }` })); waterFront.position.set(0, (DEPTH - .16) / 2, -.004); waterFront.renderOrder = 9; ICE.add(waterFront);
const walls = HOLES.map(h => { const m = new THREE.Mesh(new THREE.CylinderGeometry(1, 1, ICE_T, 24, 1, true), SM(`void main(){ if(uCut>.5 && vW.z>0.) discard; float y=-vW.y/${ICE_T.toFixed(2)}; vec3 c=mix(vec3(.93,.98,1.),vec3(.45,.74,.92),y); gl_FragColor=vec4(c*uLight,1.); }`, { side: THREE.BackSide })); m.position.set(h[0], -ICE_T / 2, h[1]); ICE.add(m); return m; });
// tepeler
const HILLS = new THREE.Group(); ICE.add(HILLS);
const hillM = new THREE.MeshStandardMaterial({ color: 0xeaf2f9, roughness: 1, flatShading: true, fog: false });
const hillM2 = new THREE.MeshStandardMaterial({ color: 0xc9d9e8, roughness: 1, flatShading: true, fog: false });
{ for (let i = 0; i < 64; i++) { const a = i / 64 * 6.2832 + rnd() * .2, far = i % 2, r = (far ? 900 : 620) + rnd() * 160, h = (far ? 120 : 55) + rnd() * 70, b = 150 + rnd() * 130; const m = new THREE.Mesh(new THREE.ConeGeometry(b, h, 7, 1), far ? hillM2 : hillM); m.position.set(Math.cos(a) * r, h / 2 - 4, Math.sin(a) * r); m.rotation.y = rnd() * 6; m.scale.z = 1.6; HILLS.add(m); } }
// kar taneleri
const SNN = 420, snGeo = new THREE.BufferGeometry(), snPos = new Float32Array(SNN * 3), snSeed = []; for (let i = 0; i < SNN; i++) snSeed.push([rnd(), rnd(), rnd(), rnd()]);
snGeo.setAttribute("position", new THREE.BufferAttribute(snPos, 3));
const snow = new THREE.Points(snGeo, new THREE.PointsMaterial({ color: 0xffffff, size: .11, transparent: true, opacity: .9, depthWrite: false, fog: false })); snow.frustumCulled = false; ICE.add(snow);
// ---- insanlar ----
const blobG = new THREE.CircleGeometry(1, 18).rotateX(-Math.PI / 2), blobM = new THREE.MeshBasicMaterial({ color: 0x24405c, transparent: true, opacity: .28, depthWrite: false, fog: false });
const MS = (c, o = {}) => new THREE.MeshStandardMaterial({ color: c, roughness: .85, fog: false, ...o });
const add = (par, geo, c, x, y, z) => { const m = new THREE.Mesh(geo, c.isMaterial ? c : MS(c)); m.position.set(x, y, z); par.add(m); return m; };
function makeMan(col, hat) { const g = new THREE.Group(); ICE.add(g); const up = new THREE.Group(); up.position.y = .88; g.add(up);
  const legs = [-1, 1].map(s => { const p = new THREE.Group(); p.position.set(0, .9, s * .13); g.add(p); add(p, new THREE.CylinderGeometry(.12, .1, .82, 8), 0x26364f, 0, -.43, 0); add(p, new THREE.BoxGeometry(.32, .15, .21), 0x151515, .05, -.83, 0); return p; });
  add(up, new THREE.CylinderGeometry(.25, .29, .74, 10), col, 0, .35, 0); add(up, new THREE.SphereGeometry(.16, 14, 10), 0xe0b090, .02, .9, 0);
  add(up, new THREE.SphereGeometry(.18, 14, 10, 0, 6.3, 0, 1.75), hat, 0, .93, 0); add(up, new THREE.BoxGeometry(.1, .2, .4), hat, -.02, .86, 0);
  add(up, new THREE.TorusGeometry(.19, .065, 8, 14).rotateX(Math.PI / 2), 0xd9d2c0, 0, .74, 0);
  const arms = [-1, 1].map(s => { const p = new THREE.Group(); p.position.set(0, .62, s * .33); up.add(p); add(p, new THREE.CylinderGeometry(.09, .078, .6, 8), col, 0, -.3, 0); add(p, new THREE.SphereGeometry(.095, 8, 6), 0x2b2b2b, 0, -.63, 0); return p; });
  const sh = new THREE.Mesh(blobG, blobM); sh.scale.set(.55, 1, .4); sh.position.y = .015; g.add(sh);
  return { g, up, legs, arms, tools: {} }; }
const wood = MS(0xb98a4e, { fog: true }), steel = MS(0x4a5560, { metalness: .4, roughness: .5 });
function addTool(man, kind) { const t = new THREE.Group(); t.position.set(0, -.6, -.33); man.arms[1].add(t); add(t, new THREE.CylinderGeometry(.03, .03, 1.0, 6), wood, 0, -.45, 0);
  if (kind === "kazma") { const h = add(t, new THREE.BoxGeometry(.56, .07, .07), steel, 0, -.93, 0); add(t, new THREE.ConeGeometry(.045, .2, 6).rotateZ(-Math.PI / 2), steel, .36, -.93, 0); add(t, new THREE.ConeGeometry(.045, .2, 6).rotateZ(Math.PI / 2), steel, -.36, -.93, 0); }
  else add(t, new THREE.BoxGeometry(.26, .3, .045), steel, .13, -.82, 0);
  man.tools[kind] = t; t.visible = false; }
const MEN = [makeMan(0xd2452c, 0x4a3524), makeMan(0x2f6fb5, 0x2a2a2a), makeMan(0xe0a020, 0x5a4030), makeMan(0x3d7d4a, 0x30261c)];
addTool(MEN[0], "kazma"); addTool(MEN[1], "balta");
function setMan(i, o) { const m = MEN[i]; m.g.visible = true; const ph = o.walk; let y = o.y || 0; m.g.scale.setScalar(o.sc || 1);
  m.up.rotation.z = -(o.lean || 0); m.g.rotation.y = o.ry || 0;
  if (ph !== undefined) { m.legs[0].rotation.z = Math.sin(ph) * .55; m.legs[1].rotation.z = -Math.sin(ph) * .55; y += Math.abs(Math.cos(ph)) * .04; } else { m.legs[0].rotation.z = o.kneel ? .5 : 0; m.legs[1].rotation.z = o.kneel ? -.3 : 0; }
  m.arms[0].rotation.z = o.aL !== undefined ? o.aL : ph !== undefined ? -Math.sin(ph) * .5 : .08; m.arms[1].rotation.z = o.aR !== undefined ? o.aR : ph !== undefined ? Math.sin(ph) * .5 : .08;
  for (const k in m.tools) m.tools[k].visible = o.tool === k; m.g.position.set(o.x, y, o.z); }
// ---- at + kızak ----
const SLED = new THREE.Group(); ICE.add(SLED); const HLEGS = [];
{ const hc = 0x6b4426, dk = 0x2a1a10, hs = new THREE.Group(); hs.position.x = 2.9; SLED.add(hs);
  add(hs, new THREE.CapsuleGeometry(.34, 1.0, 6, 12).rotateZ(Math.PI / 2), hc, 0, 1.2, 0);
  const nk = add(hs, new THREE.CylinderGeometry(.15, .23, .8, 8), hc, .74, 1.6, 0); nk.rotation.z = -.65;
  const hd = add(hs, new THREE.BoxGeometry(.52, .25, .22), hc, 1.12, 1.86, 0); hd.rotation.z = -.55; add(hs, new THREE.BoxGeometry(.16, .14, .2), dk, 1.3, 1.7, 0).rotation.z = -.55;
  for (const s of [-1, 1]) add(hs, new THREE.ConeGeometry(.045, .14, 5), hc, .98, 2.08, s * .08);
  const mn = add(hs, new THREE.BoxGeometry(.1, .7, .06), dk, .66, 1.72, 0); mn.rotation.z = -.65; const tl = add(hs, new THREE.CylinderGeometry(.05, .02, .75, 6), dk, -.92, 1.02, 0); tl.rotation.z = -.35;
  for (const [x, z] of [[.5, .17], [.5, -.17], [-.5, .17], [-.5, -.17]]) { const p = new THREE.Group(); p.position.set(x, 1.0, z); hs.add(p); add(p, new THREE.CylinderGeometry(.075, .055, .95, 6), hc, 0, -.47, 0); add(p, new THREE.CylinderGeometry(.065, .07, .1, 6), dk, 0, -.95, 0); HLEGS.push(p); }
  const s1 = new THREE.Mesh(blobG, blobM); s1.scale.set(1.2, 1, .5); s1.position.y = .015; hs.add(s1); SLED.userData.horse = hs;
  const wd = MS(0xa9773c), wd2 = MS(0x7a5428);
  add(SLED, new THREE.BoxGeometry(2.5, .1, 1.15), wd, 0, .42, 0); for (const z of [-.5, .5]) { add(SLED, new THREE.BoxGeometry(2.9, .07, .09), wd2, .1, .05, z); const f = add(SLED, new THREE.BoxGeometry(.5, .07, .09), wd2, 1.72, .2, z); f.rotation.z = .7; for (const x of [-.9, .9]) add(SLED, new THREE.BoxGeometry(.08, .36, .08), wd2, x, .22, z); const sf = add(SLED, new THREE.CylinderGeometry(.03, .03, 2.0, 6).rotateZ(Math.PI / 2), wd2, 2.2, .75, z * .8); sf.rotation.z = .2; }
  add(SLED, new THREE.BoxGeometry(2.5, .22, .06), wd2, 0, .58, .56); add(SLED, new THREE.BoxGeometry(2.5, .22, .06), wd2, 0, .58, -.56);
  const bn = add(SLED, new THREE.SphereGeometry(.5, 12, 8), MS(0xcfe6d8), -.55, .72, 0); bn.scale.set(1.2, .55, .9);
  const s2 = new THREE.Mesh(blobG, blobM); s2.scale.set(1.6, 1, .7); s2.position.y = .015; SLED.add(s2); }
const sledMan = makeMan(0x7a4fa0, 0x3a2a1a); SLED.add(sledMan.g); sledMan.g.position.set(.35, .47, 0); sledMan.arms[0].rotation.z = .9; sledMan.arms[1].rotation.z = .9; sledMan.g.children[sledMan.g.children.length - 1].visible = false;
// ---- sırık, ip, kazık, yığın ----
const pole = new THREE.Mesh(new THREE.CylinderGeometry(.045, .045, 10, 8).rotateZ(-Math.PI / 2).translate(5, 0, 0), wood); ICE.add(pole);
const stake = add(ICE, new THREE.CylinderGeometry(.04, .04, .7, 6), wood, 0, .3, 0);
const ropeM = new THREE.MeshStandardMaterial({ color: 0xe9dcc0, roughness: 1 }); const rope = new THREE.Mesh(new THREE.CylinderGeometry(.018, .018, 1, 5).translate(0, .5, 0), ropeM); ICE.add(rope);
const seg = (m, a, b) => { m.visible = true; m.position.copy(a); const d = b.clone().sub(a); m.scale.set(1, d.length(), 1); m.quaternion.setFromUnitVectors(V(0, 1, 0), d.normalize()); };
const chunk = new THREE.Mesh(new THREE.IcosahedronGeometry(.62, 0), new THREE.MeshStandardMaterial({ color: 0xd6f1ff, roughness: .25, flatShading: true, transparent: true, opacity: .92, emissive: 0x2a6a8a, emissiveIntensity: .35 })); ICE.add(chunk);
const CHIPS = []; for (let i = 0; i < 14; i++) { const c = add(ICE, new THREE.BoxGeometry(.07, .07, .07), MS(0xffffff), 0, 0, 0); c.userData = [rnd(), rnd(), rnd()]; CHIPS.push(c); }
// ---- ağ ----
const NL = 10, NH = 1.7; const netTex = (() => { const c = document.createElement("canvas"); c.width = c.height = 128; const x = c.getContext("2d"); x.strokeStyle = "rgba(235,255,244,1)"; x.lineWidth = 9; x.beginPath(); x.moveTo(64, -8); x.lineTo(136, 64); x.lineTo(64, 136); x.lineTo(-8, 64); x.closePath(); x.stroke(); const t = new THREE.CanvasTexture(c); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.anisotropy = 8; return t; })();
const NU = { uMap: { value: netTex }, uT: U.uT, uReveal: { value: 1 }, uMin: { value: 0 }, uSlope: { value: 0 }, uTint: U.uTint, uF: IU.uF };
const NET = new THREE.Group(); ICE.add(NET);
const netMesh = new THREE.Mesh(new THREE.PlaneGeometry(NL, NH, 80, 10).translate(NL / 2, -NH / 2, 0), new THREE.ShaderMaterial({ uniforms: NU, transparent: true, depthWrite: false, side: THREE.DoubleSide,
  vertexShader: `uniform float uT,uSlope; varying vec2 vUv; varying vec3 vW; varying float vX; void main(){ vec3 p=position; vX=p.x; float d=-p.y/${NH.toFixed(1)}; p.z+=sin(p.x*1.1+uT*.9)*.13*d+sin(p.x*.5-uT*.6)*.09*d; p.y-=uSlope*p.x; vUv=uv; vec4 w=modelMatrix*vec4(p,1.); vW=w.xyz; gl_Position=projectionMatrix*viewMatrix*w; }`,
  fragmentShader: `uniform sampler2D uMap; uniform float uReveal,uMin,uF; uniform vec3 uTint; varying vec2 vUv; varying vec3 vW; varying float vX; void main(){ if(vX>uReveal*${NL.toFixed(1)}||vX<uMin) discard; float a=texture2D(uMap,vUv*vec2(46.,8.)).a; vec3 c=vec3(.92,1.,.93); float dist=length(cameraPosition-vW); c=mix(c,uTint,(1.-exp(-uF*dist))*.6); gl_FragColor=vec4(c,a*.95+.05); }` })); netMesh.renderOrder = 5; NET.add(netMesh);
const FLT = []; for (let i = 0; i < 14; i++) FLT.push(add(NET, new THREE.SphereGeometry(.075, 8, 6).scale(1.7, 1, 1), new THREE.MeshStandardMaterial({ color: 0xff8a2a, roughness: .6 }), 0, 0, 0));
const topRope = new THREE.Mesh(new THREE.CylinderGeometry(.02, .02, 1, 5).rotateZ(-Math.PI / 2).translate(.5, 0, 0), ropeM); NET.add(topRope);
const strand = new THREE.Mesh(new THREE.PlaneGeometry(.55, 1).translate(0, .5, 0), new THREE.MeshBasicMaterial({ map: netTex.clone(), transparent: true, side: THREE.DoubleSide, color: 0xe6fff0, fog: false })); strand.material.map.repeat.set(3, 6); strand.material.map.needsUpdate = true; ICE.add(strand);
const pile = add(ICE, new THREE.SphereGeometry(.6, 14, 10), new THREE.MeshStandardMaterial({ color: 0xbfe0cc, roughness: 1, fog: false, flatShading: true }), 0, 0, 0);
function setNet(o) { NET.visible = true; NET.position.set(o.x, o.y, o.z === undefined ? -.12 : o.z); NU.uSlope.value = o.slope || 0; NU.uReveal.value = o.reveal === undefined ? 1 : o.reveal; NU.uMin.value = o.min || 0;
  const x0 = NU.uMin.value, x1 = NU.uReveal.value * NL, sl = NU.uSlope.value; FLT.forEach((f, i) => { const x = .35 + i * .72; f.visible = x > x0 && x < x1; f.position.set(x, -sl * x + .03, 0); });
  topRope.visible = x1 > x0 + .05; topRope.position.set(x0, -sl * x0, 0); topRope.scale.set((x1 - x0) * Math.hypot(1, sl), 1, 1); topRope.rotation.z = -Math.atan(sl); }
const netPt = (xf, yf) => V(NET.position.x + xf * NL, NET.position.y - NU.uSlope.value * xf * NL - yf * NH, NET.position.z);
// ---- balıklar ----
function fishGeo(Hh) { const n = 22, m = 12, pos = [], fin = [], idx = []; const prof = u => .10 + .90 * Math.pow(Math.sin(Math.PI * Math.pow(u, .78)), .85);
  for (let i = 0; i <= n; i++) { const u = i / n, x = u - .5, ry = Hh * prof(u), rz = ry * .46; for (let j = 0; j < m; j++) { const a = j / m * 6.2832; pos.push(x, Math.cos(a) * ry, Math.sin(a) * rz); fin.push(0); } }
  for (let i = 0; i < n; i++) for (let j = 0; j < m; j++) { const a = i * m + j, b = i * m + (j + 1) % m, c = a + m, d = b + m; idx.push(a, c, b, b, c, d); }
  const hi = pos.length / 3; pos.push(.53, 0, 0); fin.push(0); for (let j = 0; j < m; j++) idx.push(n * m + j, hi, n * m + (j + 1) % m);
  const tri = (a, b, c) => { const k = pos.length / 3; pos.push(...a, 0, ...b, 0, ...c, 0); fin.push(1, 1, 1); idx.push(k, k + 1, k + 2); };
  tri([-.47, 0], [-.82, Hh * 1.15], [-.70, 0]); tri([-.47, 0], [-.70, 0], [-.82, -Hh * 1.15]);
  tri([.18, Hh * .92], [-.2, Hh * .72], [.02, Hh * 1.5]); tri([-.2, Hh * .72], [-.22, Hh * 1.2], [.02, Hh * 1.5]);
  tri([.0, -Hh * .9], [-.17, -Hh * .78], [-.13, -Hh * 1.3]); tri([.24, -Hh * .8], [.12, -Hh * .86], [.13, -Hh * 1.25]);
  const g = new THREE.BufferGeometry(); g.setAttribute("position", new THREE.Float32BufferAttribute(pos, 3)); g.setAttribute("aFin", new THREE.Float32BufferAttribute(fin, 1)); g.setIndex(idx); g.computeVertexNormals(); return g; }
const fishVS = `uniform float uT,uPh,uAmp,uSp; attribute float aFin; varying vec3 vN,vW; varying float vY,vX,vFin;
  void main(){ vec3 p=position; float k=clamp(.55-p.x,0.,1.5); p.z+=sin(p.x*6.-uT*uSp+uPh)*uAmp*.11*k*k; vX=p.x; vY=p.y; vFin=aFin; vN=normalize(mat3(modelMatrix)*normal); vec4 q=modelMatrix*vec4(p,1.); vW=q.xyz; gl_Position=projectionMatrix*viewMatrix*q; }`;
const fishFS = `uniform vec3 uBack,uBelly,uFinC,uTint; uniform float uHh,uF,uLight; varying vec3 vN,vW; varying float vY,vX,vFin;
  void main(){ float t=smoothstep(-uHh*.75,uHh*.75,vY); vec3 c=mix(uBelly,uBack,t); c*=.9+.1*sin(vX*110.)*sin(vY*110.);
    vec3 n=normalize(vN); if(!gl_FrontFacing) n=-n; c*=.68+.42*max(dot(n,normalize(vec3(-.3,.9,.45))),0.); c+=.18*pow(max(dot(n,normalize(vec3(-.2,.6,.75))),0.),18.);
    c=mix(c,uFinC,vFin*.9); c*=uLight; float dist=length(cameraPosition-vW); c=mix(c,uTint,(1.-exp(-uF*dist))*.85); gl_FragColor=vec4(c,1.); }`;
const KINDS = [{ H: .165, L: 1.0, back: 0x6a5a1c, belly: 0xf4d87a, fin: 0xb06a2a }, { H: .115, L: .82, back: 0x55676f, belly: 0xeef3f5, fin: 0x9a5a4a }];
KINDS.forEach(k => k.geo = fishGeo(k.H));
const eyeG = new THREE.SphereGeometry(1, 10, 8), eyeW = new THREE.MeshBasicMaterial({ color: 0xf4f4ee, fog: false }), eyeB = new THREE.MeshBasicMaterial({ color: 0x05070a, fog: false });
const FISH = []; for (let i = 0; i < 24; i++) { const K = KINDS[i % 2], g = new THREE.Group(); ICE.add(g);
  const mat = new THREE.ShaderMaterial({ side: THREE.DoubleSide, vertexShader: fishVS, fragmentShader: fishFS, uniforms: { uT: U.uT, uPh: { value: rnd() * 6 }, uAmp: { value: 1 }, uSp: { value: 6 }, uBack: { value: new THREE.Color(K.back) }, uBelly: { value: new THREE.Color(K.belly) }, uFinC: { value: new THREE.Color(K.fin) }, uTint: U.uTint, uHh: { value: K.H }, uF: IU.uF, uLight: IU.uLight } });
  g.add(new THREE.Mesh(K.geo, mat)); const rz = K.H * .46 * .78; for (const s of [-1, 1]) { const e = new THREE.Mesh(eyeG, eyeW); e.scale.setScalar(.03); e.position.set(.37, K.H * .22, s * rz); g.add(e); const p = new THREE.Mesh(eyeG, eyeB); p.scale.setScalar(.019); p.position.set(.375, K.H * .22, s * (rz + .017)); g.add(p); }
  FISH.push({ g, mat, K, ph: rnd() * 6.28, w: (.10 + rnd() * .08) * (i % 3 ? 1 : -1), rx: 5 + rnd() * 5, rz: 1.6 + rnd() * 2.2, y: -1.5 - rnd() * 4.6, cx: (rnd() - .5) * 8, sc: .85 + rnd() * .4 }); }
//@@OLD 275-275
const setFish = (f, p, dir, sc = 1, amp = 1, sp = 6) => { f.g.visible = true; f.g.position.copy(p); f.g.scale.setScalar(sc * f.K.L); f.g.rotation.copy(eul(dir)); f.mat.uniforms.uAmp.value = amp; f.mat.uniforms.uSp.value = sp; };
//@@OLD 123-141
boat.scale.setScalar(.6);
//@@OLD 200-213
//@@OLD 293-318
GLOBE.add(new THREE.Mesh(sphGeo(39, 47, 38, 44, 40, 28, GR + .03), globeMat(mapTex(39, 47, 38, 44, 4096, 3072))));
//@@OLD 320-326
//@@OLD 328-337
const UWC = { yMax: -ICE_T - .5, yMin: DEPTH + .5 };
const box = (x0, x1, y0, y1, z0 = 0, z1 = z0) => [V(x0, y0, z0), V(x1, y0, z0), V(x0, y1, z1), V(x1, y1, z1)];
//@@INCLUDE sahne.js
