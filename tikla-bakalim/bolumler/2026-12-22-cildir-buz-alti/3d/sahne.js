// ================= SAHNELER =================
const MZ = -.8, NX0 = H0 + .45, NY0 = -ICE_T - .14;
const OPEN = [HR, HR, HR, HR];
// ağa takılı balık yuvaları: [balık no, xf, yf, yön]
const SLOTS = [[0, .16, .35, 1], [1, .30, .62, -1], [2, .44, .30, 1], [3, .57, .66, -1], [4, .70, .38, 1], [5, .83, .6, -1], [6, .93, .3, 1]];
const caught = (st, n = 7, pull = 0) => { st.caught = SLOTS.slice(0, n); st.pull = pull; };
const deployed = (st) => { st.net = { x: NX0, y: NY0 }; st.pole = { p: V(NX0, -ICE_T - .07, -.12), phi: 0 }; st.rope = 1; };
const hookAir = (u, st) => { st.set = "ice"; st.holes = OPEN; st.snow = 1; deployed(st);
  st.men = [{ x: H0 - 1.2, z: MZ, ry: 0 }, { x: H0 + 1.3, z: MZ - .3, ry: Math.PI }, { x: 9 - 1.2, z: -.9, ry: .3 }]; st.sled = { x: H0 - 6, z: -5, ry: .5, ph: 0 };
  camSet(V(H0 + 22 - u * 6, 8.5 - u * 1.4, 20 - u * 5), V(H0 + 1.5, .9, -2), 38); };
const kesitHero = (st, az, el, T) => { st.set = "ice"; st.cut = 1; st.holes = OPEN; deployed(st); caught(st); st.school = T * .6;
  st.men = [{ x: H0 - 1.25, z: MZ, ry: 0, aL: .5, aR: .5 }, { x: H0 + 1.3, z: MZ - .2, ry: Math.PI, aL: .3, aR: .3 }];
  fitCam([...box(H0 - 2, H0 + 10.8, 2.0, -3.0)], az + 8, el, 34, { maxD: 120, mx: .92 }); };
const S = [];   // [id, kelime, fn]
S.push(["hook0", 0, (lt, d, T, st) => { hookAir(lt, st); st.labs = [["ÇILDIR GÖLÜ", "top", 0, 330, 1, "#e3141b", 66, pop(lt, .15)]]; }]);
S.push(["hook1", "Üstü", (lt, d, T, st) => { const u = sm(lt / 2.6); kesitHero(st, lerp(58, 46, u), lerp(26, 8, u), T);
  st.labs = [["BUZ", [H0 + 5, -ICE_T / 2, 0], 0, -70, io(lt, .3, d, .25), "#1f8fd6", 54], ["AĞ", [H0 + 6.5, NY0 - NH, -.12], 0, 80, io(lt, 1.3, d, .25), "#e3141b", 54]]; }]);
S.push(["rewind", "Baştan", (lt, d, T, st) => { kesitHero(st, 46, 8, T); }]);
S.push(["cta", "Videolarımızı", (lt, d, T, st) => { st.set = "ice"; st.holes = [0, 0, 0, 0]; st.snow = 1; const a = .5 + lt * .05; camSet(V(Math.sin(a) * 60, 16, Math.cos(a) * 60), V(0, 0, -30), 40); }]);
const CIL = [43.25, 41.03];
S.push(["konum", "Çıldır", (lt, d, T, st) => { st.set = "globe"; const u = sm(lt / 1.5); globeCam(lerp(36, CIL[0] - .12, u), lerp(39, CIL[1] - .12, u), lerp(128, 108.6, u), 30, .02); st.g = { pin: pop(lt, 1.2), lt }; }]);
S.push(["rakim", "yaklaşık", (lt, d, T, st) => { st.set = "ice"; st.holes = [0, 0, 0, 0]; const u = sm(lt / d); camSet(V(-40, lerp(20, 60, u), 210), V(0, lerp(18, 30, u), -200), 46); st.rakim = lt; }]);
S.push(["soguk", "Kışın", (lt, d, T, st) => { st.set = "ice"; st.holes = [0, 0, 0, 0]; st.snow = 1; const tD = TW("gölün", S_T("soguk")) - S_T("soguk"); st.melt = 1 - sm((lt - tD) / 1.6); st.dusk = .6; camSet(V(-6 + lt * .8, 5.5, 34), V(0, 0, -30), 42); st.termo = lt; }]);
const dipShot = (st, T, k) => { st.set = "ice"; st.cut = 1; st.holes = [0, 0, 0, 0]; st.school = T * .6; st.big = 1.7; st.sc = V(0, 0, -4.5); fitCam(box(-3.4, 3.4, 1.4, DEPTH - .2), 20 - k * 4, 7, 34, { maxD: 120, y0: -.42 }); };
S.push(["dip", "Ama", (lt, d, T, st) => { dipShot(st, T, lt / d * .3); st.labs = [["BUZ", [0, -ICE_T / 2, 0], -250, 0, io(lt, .25, d, .25), "#1f8fd6", 54], ["SU", [0, -3.2, 0], -250, 0, io(lt, .8, d, .25), "#0e5f8f", 54]]; st.brace = io(lt, .8, d, .25); }]);
S.push(["hafif", "Çünkü", (lt, d, T, st) => { dipShot(st, T, .3 + lt / d * .3); const tU = TW("üstte", S_T("hafif")) - S_T("hafif"); const r = clamp((lt - .5) / (tU - .3)), e = 1 - (1 - r) ** 2.2, top = -ICE_T - .58; let y = lerp(-4.6, top, e); if (lt > tU) y = top - .12 * Math.abs(Math.sin((lt - tU) * 5)) * Math.exp(-(lt - tU) * 2.2);
  st.chunk = V(.4, y, -.9); st.chunkR = lt * .5; st.labs = [["BUZ", [.4, y, -.9], 250, 0, 1, "#1f8fd6", 50], ["HAFİF", [.4, y, -.9], 250, 84, io(lt, .9, d, .25), "#e3141b", 50]]; if (lt > .5 && lt < tU + .2) st.arr = [[[1.9, -4.4, -.9], [2.0, -3, -.9], [1.95, -1.9, -.9], [1.9, -1.35, -.9]], (lt - .5) / .9, io(lt, .5, tU + .2, .2)]; }]);
S.push(["korur", "alttaki", (lt, d, T, st) => { dipShot(st, T, .6 + lt / d * .3); st.chunk = V(.4, -ICE_T - .58, -.9); st.chunkR = (lt + 3) * .5; st.cold = lt; st.snow = 1; }]);
S.push(["yasam", "Balıklar", (lt, d, T, st) => { st.set = "ice"; st.un = 1; st.holes = [0, 0, 0, 0]; st.school = T * .6; st.sc = V(0, 0, -4.5); st.big = 1.15; const u = lt / d; camSet(V(-7 + u * 4, -3.4, 5.5), V(-1 + u * 3, -2.2, -4.5), 46); }]);
S.push(["soru", "Peki", (lt, d, T, st) => { st.set = "ice"; st.cut = 1; st.holes = [0, 0, 0, 0]; st.school = T * .6; st.sc = V(0, 0, -3.5); st.men = [{ x: -.3, z: MZ, ry: -.4, lean: .25 }]; fitCam(box(-3, 3, 2.1, -4.4), 24, 8 + lt * .6, 34, { maxD: 120 }); st.q = lt; }]);
S.push(["kontrol", "Balıkçılar", (lt, d, T, st) => { st.set = "ice"; st.cut = 1; const tap = (lt * 1.6) % 1, sw = tap < .5 ? lerp(1.5, .55, sm(tap / .5)) : lerp(.55, 1.5, sm((tap - .5) / .5));
  st.holes = [.17 * sm(lt / 1.2), 0, 0, 0]; st.men = [{ x: H0 - .95, z: -.35, ry: 0, lean: .55, aL: sw, aR: sw, tool: "kazma" }];
  if (tap > .5 && tap < .8) st.chips = [H0, -.05, (tap - .5) / .3]; fitCam(box(H0 - 1.9, H0 + 2.6, 2.0, -1.5), 30, 9, 34); st.kalin = lt; }]);
S.push(["tasir", "Buz", (lt, d, T, st) => { st.set = "ice"; st.cut = 1; st.holes = [.17, 0, 0, 0]; st.school = T * .6; st.sc = V(H0 + 3, 0, -4); const x = H0 - 3 + lt * 1.25;
  st.men = [0, 1, 2].map(k => ({ x: x - k * 1.5, z: MZ - (k % 2) * .5, ry: 0, walk: lt * 6.5 + k * 2 })); fitCam(box(H0 - 4, H0 + 3.5, 2.0, -2.6), 26, 8, 34, { maxD: 120 }); st.tick = lt; }]);
S.push(["yol", "yürüyerek", (lt, d, T, st) => { st.set = "ice"; st.holes = [0, 0, 0, 0]; st.snow = 1; const cx = -30 + lt * 2.4; st.men = [{ x: cx + 2.2, z: 2.4, ry: 0, walk: lt * 6.5 }, { x: cx + .6, z: 3.3, ry: 0, walk: lt * 6.5 + 2 }]; st.sled = { x: cx - 2.5, z: -1.2, ry: 0, ph: lt * 9 };
  const tA = TW("atlı", S_T("yol")) - S_T("yol"); camSet(V(cx + 9.5, 3.6, 12.5), V(cx - .6, 1.0, 0), 40); st.labs = [["ATLI KIZAK", [cx - .5, 2.6, -1.2], 0, -40, io(lt, tA, d, .25), "#e3141b", 54, pop(lt, tA)]]; }]);
S.push(["kazma", "Sonra", (lt, d, T, st) => { st.set = "ice"; const hit = lt * 1.5, k = Math.floor(hit), f = hit - k, sw = f < .6 ? lerp(2.5, .5, (f / .6) ** 2) : lerp(.5, 2.5, sm((f - .6) / .4));
  const f2 = (hit + .5) % 1, sw2 = f2 < .6 ? lerp(2.3, .6, (f2 / .6) ** 2) : lerp(.6, 2.3, sm((f2 - .6) / .4));
  st.holes = [HR * clamp((k + (f > .6 ? 1 : 0)) / 4), 0, 0, 0]; st.men = [{ x: H0 - 1.1, z: -.15, ry: 0, lean: .5, aL: sw, aR: sw, tool: "kazma" }, { x: H0 + 1.15, z: -.45, ry: Math.PI, lean: .5, aL: sw2, aR: sw2, tool: "balta" }];
  if (f > .6 && f < .95) st.chips = [H0 - .15, 0, (f - .6) / .35]; else if (f2 > .6 && f2 < .95) st.chips = [H0 + .2, -.2, (f2 - .6) / .35]; st.sled = { x: H0 - 4.5, z: -6, ry: .4, ph: 0 };
  fitCam([...box(H0 - 1.8, H0 + 1.8, 0, 2.0, -.3), V(H0, 0, 1.2)], 28 + lt * 3, 20, 36); }]);
S.push(["aralik", "Delikler", (lt, d, T, st) => { st.set = "ice"; st.holes = OPEN; st.men = [{ x: H0 - 1.1, z: -.3, ry: 0 }, { x: 9 + 1.1, z: -.4, ry: Math.PI }, { x: 27 - 1.1, z: -.3, ry: 0 }]; camSet(V(H0 - 20 + lt * .5, 9, 2.2), V(H0 + 12, 0, 0), 40); st.dim = [V(H0, .05, 1.1), V(9, .05, 1.1), "15–20 m", io(lt, .5, d, .25)]; }]);
S.push(["asil", "Asıl", (lt, d, T, st) => { st.set = "ice"; st.holes = OPEN; const u = sm(lt / d), y = lerp(6.5, -3.0, u * u); st.un = y < -.2; st.school = T * .6; st.sc = V(H0 + 2, 0, -3); camSet(V(H0 + lerp(1.2, .05, u), y, lerp(1.2, .05, u)), V(H0 + lerp(0, 3, u * u), y - 5 + u * 4.2, -u * 2.5), 46); st.men = [{ x: H0 - 1.4, z: -.9, ry: .5 }]; st.diveT = S_T("asil") + d * .77; }]);
S.push(["begen", "Buraya", (lt, d, T, st) => { st.set = "ice"; st.un = 1; st.holes = OPEN; st.school = T * .6; st.sc = V(H0 + 2, 0, -3); st.big = 1.15; camSet(V(H0 + 3.2 - lt * .3, -3.0, 2.6), V(H0 + 3, -1.6, -2.5), 46); }]);
S.push(["sirik", "Balıkçılar", (lt, d, T, st) => { st.set = "ice"; st.holes = OPEN; const u = sm(lt / d), x0 = H0 - 9.6 + u * 1.2; st.pole = { p: V(x0, 1.02, -.5), phi: 0 }; st.men = [{ x: x0 + 1.2, z: -.82, ry: 0, aL: .25, aR: .25, walk: lt * 5 }, { x: x0 + 7.4, z: -.82, ry: 0, aL: .25, aR: .25, walk: lt * 5 + 2 }];
  st.pile = [V(H0 + 1.2, .2, -.9), 1]; const tO = TW("on", S_T("sirik")) - S_T("sirik"); st.dim = [V(x0, 1.75, -.5), V(x0 + 10, 1.75, -.5), "10 m", io(lt, tO, d, .25)]; fitCam([V(x0, 0, -.5), V(x0 + 10, 0, -.5), V(x0, 2.0, -.5), V(x0 + 10, 2.0, -.5), V(H0 + 1.2, 0, .5)], 62, 16, 36, { maxD: 120 });
  st.labs = [["TAHTA SIRIK", [x0 + 5, 1.02, -.5], 0, 90, io(lt, tO + .6, d, .25), "#8a5a1e", 50]]; }]);
// sırığın delikten beslenmesi: s = suya giren boy
const feed = (st, r) => { const s = lerp(1.0, 9.2, sm(r)), fl = sm((r - 1) / .2), phi = lerp(lerp(.42, .2, sm(r)), 0, fl), s2 = s + fl * 1.25, hc = V(H0 + .2, lerp(-.18, -ICE_T - .07, fl), -.12), dir = V(Math.cos(phi), -Math.sin(phi), 0);
  st.pole = { p: hc.clone().addScaledVector(dir, s2 - 10), phi }; st.net = { x: lerp(H0 + .2, NX0, fl), y: lerp(-.3, NY0, fl), slope: Math.tan(phi) * (1 - fl), reveal: clamp((s2 - .2) / NL) }; st.rope = fl; return { s: s2, phi, fl }; };
S.push(["uzat", "bir", (lt, d, T, st) => { st.set = "ice"; st.cut = 1; st.holes = OPEN; st.school = T * .6; st.sc = V(H0 + 6, 0, -5); const f = feed(st, lt / (d + .6)); const bx = H0 + .2 - (10 - f.s) * Math.cos(f.phi) * .55;
  st.men = [{ x: Math.min(H0 - 1.0, bx), z: -.75, ry: 0, lean: .3, aL: .9 + .2 * Math.sin(lt * 5), aR: .9 - .2 * Math.sin(lt * 5), walk: lt * 4 }, { x: H0 + 1.25, z: -.8, ry: Math.PI, lean: .4, aL: .7, aR: .9 }]; st.pile = [V(H0 + 1.3, .2, -1.5), 1 - .8 * sm(lt / d)];
  fitCam(box(H0 - 4, H0 + 10.8, 2.2, -3.0), 60 - lt * 1.5, 11, 34, { maxD: 120, mx: .92 }); }]);
S.push(["bekle", "Sonra", (lt, d, T, st) => { st.set = "ice"; st.cut = 1; st.holes = OPEN; st.school = T * .6; st.sc = V(H0 + 6, 0, -5); const t0 = S_T("bekle") - S_T("uzat"), dd = t0 + .6; feed(st, (t0 + lt) / dd);
  st.men = [{ x: H0 - 1.2 - Math.max(0, lt - .5) * 1.1, z: -.9, ry: lt > .5 ? Math.PI : 0, walk: lt > .5 ? lt * 6 : undefined }, { x: H0 + 1.25 - Math.max(0, lt - .9) * 1.1, z: -1.4, ry: Math.PI, walk: lt > .9 ? lt * 6 : undefined }];
  fitCam(box(H0 - 4, H0 + 10.8, 2.2, -3.0), 60 - (t0 + lt) * 1.5, 11, 34, { maxD: 120, mx: .92 }); }]);
S.push(["gunler", "Ağ", (lt, d, T, st) => { st.set = "ice"; st.cut = 1; st.holes = OPEN; deployed(st); st.school = T * .6 + lt * 1.2; st.sc = V(H0 + 6, 0, -5); const cyc = lt / d * 2; st.night = .5 - .5 * Math.cos(cyc * 6.2832); st.cyc = cyc; st.snow = 1;
  fitCam(box(H0 - 1.5, H0 + 10.8, 2.2, -3.0), 54 - lt, 10, 34, { maxD: 120, mx: .92 }); st.labs = [["GÜNLERCE", "top", 0, 330, 1, "#e3141b", 62, pop(lt, .2)]]; }]);
S.push(["takil", "Balıklar", (lt, d, T, st) => { st.set = "ice"; st.un = 1; st.holes = OPEN; deployed(st); st.arrive = lt; st.school = T * .6; st.sc = V(H0 + 6, 0, -6.5); camSet(V(H0 + 1.4 + lt * .25, -2.0, 3.4), V(H0 + 5.2, NY0 - .8, -.3), 46); }]);
S.push(["geri", "Günler", (lt, d, T, st) => { st.set = "ice"; st.holes = OPEN; st.rope = 1; const u = sm(lt / d), x = lerp(-13, 0, u); st.men = [{ x: H0 - 1.3 + x, z: -.9, ry: 0, walk: lt * 6.5 }, { x: H0 - 3 + x, z: -1.8, ry: 0, walk: lt * 6.5 + 2 }]; st.sled = { x: H0 - 7 + x, z: -5, ry: .25, ph: lt * 9 * (1 - u) };
  camSet(V(H0 + 9 - u * 2, 5.2, 10), V(H0 - 2 + x * .35, .8, -1.5), 40); }]);
const pullShot = (st, lt, pull, T) => { st.set = "ice"; st.cut = 1; st.holes = OPEN; st.net = { x: NX0 - pull, y: NY0, min: pull }; caught(st, 7, pull); st.school = T * .6; st.sc = V(H0 + 6, 0, -5.5);
  const s = Math.sin(lt * 5); st.men = [{ x: H0 - 1.2, z: -.55, ry: 0, lean: .35 + .12 * s, aL: 1.0 + .25 * s, aR: 1.0 - .25 * s }, { x: H0 + 1.25, z: -.6, ry: Math.PI, lean: .35 - .12 * s, aL: 1.0 - .25 * s, aR: 1.0 + .25 * s }];
  st.strand = 1; st.pile = [V(H0 - 2.6, .2, -1.3), .3 + .7 * pull / NL]; };
S.push(["cek", "ağı", (lt, d, T, st) => { pullShot(st, lt, sm(lt / (d + 2.2)) * NL, T); fitCam(box(H0 - 3.2, H0 + 7, 2.2, -3.0), 54, 11, 34, { maxD: 120, mx: .92 }); }]);
S.push(["turler", "Ağdan", (lt, d, T, st) => { const t0 = S_T("turler") - S_T("cek"); pullShot(st, lt + t0, sm((lt + t0) / (t0 + 2.2)) * NL, T); st.cut = 0; st.hero = lt;
  const tT = TW("tatlı", S_T("turler")) - S_T("turler"); st.caught = []; camSet(V(H0 + 3.1, 4.3 - lt * .08, 1.7), V(H0 + 3.1, 0, -.5), 40);
  st.labs = [["SAZAN", [H0 + 3.1, .2, -.1], 0, 150, io(lt, .35, d, .25), "#b8860b", 56, pop(lt, .35)], ["TATLI SU KEFALİ", [H0 + 3.1, .2, -1.2], 0, 130, io(lt, tT, d, .25), "#5a6d78", 56, pop(lt, tT)]]; }]);
S.push(["mart", "Bu", (lt, d, T, st) => { st.set = "ice"; st.holes = OPEN; const tY = TW("yani", S_T("mart")) - S_T("mart"); st.melt = .78 * sm((lt - tY * .5) / (d - tY * .5)); st.spring = st.melt * .8; const a = .3 + lt * .04; camSet(V(H0 + Math.sin(a) * 70, 34, Math.cos(a) * 70), V(H0, 0, -20), 42);
  st.men = st.melt < .1 ? [{ x: H0 - 1.2, z: -.6, ry: 0 }, { x: 9 + 1.2, z: -.6, ry: Math.PI }] : []; const tM = TW("mart", S_T("mart")) - S_T("mart"); st.labs = [["MART", "top", 0, 360, 1, "#2e9e4a", 84, pop(lt, tM)]]; }]);
S.push(["bahar", "Bahar", (lt, d, T, st) => { st.set = "ice"; st.holes = [0, 0, 0, 0]; st.melt = 1; st.spring = 1; const bx = -6 + lt * 2.2; st.boat = [bx, 0, 0]; camSet(V(bx + 9, 4.2, 12), V(bx + .5, 1.1, 0), 40); }]);
S.push(["sonuc", "Yani", (lt, d, T, st) => { kesitHero(st, 48 - lt * .8, 10, T); const a = S_T("sonuc"), t1 = TW("Birkaç", a) - a, t2 = TW("bir", a + t1 + .3) - a, t3 = TW("sabır", a) - a;
  st.labs = [["DELİK", [H0, .1, 0], 0, -120, io(lt, t1, d, .25), "#1f8fd6", 54, pop(lt, t1)], ["SIRIK", [H0 + 7, -ICE_T - .07, -.12], 0, -90, io(lt, t2, d, .25), "#8a5a1e", 54, pop(lt, t2)], ["SABIR", [H0 + 5, NY0 - NH, -.12], 0, 100, io(lt, t3, d, .25), "#e3141b", 54, pop(lt, t3)]]; }]);
S.push(["yorum", "Sen", (lt, d, T, st) => { st.set = "ice"; st.holes = [0, 0, 0, 0]; st.snow = 1; const x = -4 + lt * 1.3; st.men = [{ x, z: 0, ry: 0, walk: lt * 6.5 }]; camSet(V(x + 7.5, 3.0, 9.5), V(x + .3, 1.0, 0), 40); }]);
S.push(["logo", "Merak", (lt, d, T, st) => { hookAir(lt - d, st); }]);
// başlangıç zamanları (kelimeler sırayla aranır)
const SC = []; { let t = 0; for (const [id, w, fn] of S) { t = w === 0 ? 0 : TW(w, t + .3); SC.push([id, t, fn]); } }
function S_T(id) { return SC.find(s => s[0] === id)[1]; }
window.SC = SC.map(s => [s[0], s[1]]);

// ================= 2B KATMAN =================
//@@OLD 388-416
const o3 = (p) => { _v.copy(p).project(camera); return [(_v.x + 1) / 2 * W, (1 - _v.y) / 2 * H]; };
function dim(a, b, txt, al) { if (al <= 0) return; const p = o3(a), q = o3(b); ox.save(); ox.globalAlpha = al; ox.lineCap = "round"; for (const [lw, c] of [[16, "rgba(10,25,40,.6)"], [8, "#fff"]]) { ox.strokeStyle = c; ox.lineWidth = lw; ox.beginPath(); ox.moveTo(...p); ox.lineTo(...q); for (const e of [p, q]) { ox.moveTo(e[0], e[1] - 26); ox.lineTo(e[0], e[1] + 26); } ox.stroke(); } ox.restore(); pill(txt, (p[0] + q[0]) / 2, (p[1] + q[1]) / 2 - 70, al, "#e3141b", 60); }
function termo(lt, d) { const a = io(lt, .15, d, .25); if (a <= 0) return; const tE = TW("dereceye", S_T("soguk")) - S_T("soguk") + .5, v = lerp(5, -25, sm(lt / tE)), x = 250, y0 = 420, hh = 520; ox.save(); ox.globalAlpha = a;
  ox.fillStyle = "rgba(10,25,40,.55)"; ox.beginPath(); ox.roundRect(x - 48, y0 - 40, 96, hh + 150, 48); ox.fill(); ox.fillStyle = "#fff"; ox.beginPath(); ox.roundRect(x - 26, y0 - 20, 52, hh + 20, 26); ox.fill(); ox.beginPath(); ox.arc(x, y0 + hh + 40, 52, 0, 7); ox.fill();
  const lv = clamp((v + 30) / 45), col = v > 0 ? "#e3141b" : "#1f8fd6"; ox.fillStyle = col; ox.beginPath(); ox.arc(x, y0 + hh + 40, 38, 0, 7); ox.fill(); ox.beginPath(); ox.roundRect(x - 13, y0 + hh * (1 - lv), 26, hh * lv + 30, 13); ox.fill();
  ox.strokeStyle = "rgba(10,25,40,.5)"; ox.lineWidth = 4; for (let i = 0; i <= 9; i++) { ox.beginPath(); ox.moveTo(x + 26, y0 + i * hh / 9); ox.lineTo(x + 26 - (i % 3 ? 14 : 24), y0 + i * hh / 9); ox.stroke(); } ox.restore();
  big((v < 0 ? "−" : "") + Math.abs(Math.round(v)) + "°C", 640, 640, a * (1 + .05 * Math.sin(lt * 6)), 190, v > 0 ? "#fff" : "#bfe6ff"); }
function sunMoon(cyc) { const ph = (cyc % 1), day = ph < .25 || ph > .75, u = day ? ((ph + .25) % 1) / .5 : (ph - .25) / .5, x = lerp(140, 940, u), y = 520 - Math.sin(u * Math.PI) * 240; ox.save(); if (day) { ox.fillStyle = "#ffd54a"; ox.shadowColor = "#ffd54a"; ox.shadowBlur = 60; ox.beginPath(); ox.arc(x, y, 56, 0, 7); ox.fill(); } else { ox.fillStyle = "#eef3ff"; ox.shadowColor = "#cfdcff"; ox.shadowBlur = 40; ox.beginPath(); ox.arc(x, y, 48, 0, 7); ox.fill(); ox.shadowBlur = 0; ox.fillStyle = "#16264a"; ox.beginPath(); ox.arc(x + 22, y - 12, 42, 0, 7); ox.fill(); } ox.restore(); }
function overlay(id, lt, d, T, st) {
  ox.clearRect(0, 0, W, H); cv.style.filter = st.rw ? "saturate(.6) contrast(1.15)" : "none";
  if (st.night > .5 && !st.un) { ox.fillStyle = `rgba(255,255,255,${(st.night - .5) * 1.6})`; for (let i = 0; i < 50; i++) ox.fillRect((i * 197.3) % W, (i * 131.7) % 520, 3 + (i % 3), 3 + (i % 3)); }
  if (st.cyc !== undefined) sunMoon(st.cyc);
  if (st.g) { const q = (lo, la) => { const p = ll(lo, la, GR + .05); return o3(p); }, c = q(...CIL), s = st.g.pin; if (s > 0) { ox.save(); ox.translate(c[0], c[1]); ox.scale(s, s); ox.fillStyle = "#e3141b"; ox.strokeStyle = "#fff"; ox.lineWidth = 7; ox.beginPath(); ox.moveTo(0, 0); ox.bezierCurveTo(-58, -70, -52, -150, 0, -150); ox.bezierCurveTo(52, -150, 58, -70, 0, 0); ox.fill(); ox.stroke(); ox.fillStyle = "#fff"; ox.beginPath(); ox.arc(0, -98, 20, 0, 7); ox.fill(); ox.restore(); pill("ÇILDIR GÖLÜ", c[0], c[1] - 215, s, "#e3141b", 60, s); }
    const tA = TW("Ardahan", S_T("konum")) - S_T("konum"), tK = TW("Kars", S_T("konum")) - S_T("konum"); for (const [nm, lo, la, t0, dy] of [["ARDAHAN", 42.70, 41.11, tA, -80], ["KARS", 43.10, 40.60, tK, 85]]) { const p = q(lo, la), a = pop(st.g.lt, t0); if (a > 0) { ox.fillStyle = "#fff"; ox.strokeStyle = "#0c1a26"; ox.lineWidth = 6; ox.beginPath(); ox.arc(p[0], p[1], 15 * a, 0, 7); ox.fill(); ox.stroke(); pill(nm, clamp(p[0], 200, W - 200), p[1] + dy, a, "#0c1a26", 52, a); } } }
  if (st.rakim !== undefined) { const lt2 = st.rakim, a = io(lt2, .1, d, .25); pill("RAKIM", W / 2, 520, a, "#0c1a26", 58, pop(lt2, .1)); big("≈ 2.000 m", W / 2 + 30, 700, pop(lt2, .3) * a, 138, "#ffd54a");
    if (a > 0) arrow2([[150, 1180], [150, 900], [150, 640], [150, 520]].slice(0, 2 + Math.floor(clamp(lt2 / .8) * 2.01)), a, "#ffffff", 16); }
  if (st.termo !== undefined) termo(st.termo, d);
  if (st.brace) { const p = o3(V(2.6, -ICE_T, 0)), q = o3(V(2.6, DEPTH, 0)); arrow2([p, [p[0], (p[1] + q[1]) / 2], q], st.brace, "#ffffff", 12); }
  if (st.cold !== undefined) { const lt2 = st.cold; for (let i = 0; i < 4; i++) { const p0 = o3(V(-2.4 + i * 1.6, 2.6, -.5)), p1 = o3(V(-2.4 + i * 1.6, .25, -.5)), u = clamp(((lt2 * .9 + i * .23) % 1.2) / .8), a = io(lt2, .1, d, .2) * (1 - sm((u - .85) / .15)); arrow2([p0, [p0[0], lerp(p0[1], p1[1], u * .5)], [p0[0], lerp(p0[1], p1[1], u)]], a, "#bfe6ff", 13); }
    const s0 = o3(V(-3.2, 0, 0)), s1 = o3(V(3.2, 0, 0)); ox.save(); ox.globalAlpha = io(lt2, .3, d, .2) * (.6 + .4 * Math.sin(lt2 * 7)); ox.strokeStyle = "#ffd54a"; ox.lineWidth = 12; ox.lineCap = "round"; ox.shadowColor = "#ffd54a"; ox.shadowBlur = 30; ox.beginPath(); ox.moveTo(...s0); ox.lineTo(...s1); ox.stroke(); ox.restore();
    pill("−25°C", W / 2 + 240, 380, io(lt2, .1, d, .2), "#1f8fd6", 62, pop(lt2, .1)); const w = o3(V(0, -3, 0)); pill("SU DONMUYOR", w[0], w[1], io(lt2, .7, d, .2), "#0e5f8f", 52, pop(lt2, .7)); }
  if (st.q !== undefined) big("?", W / 2, 760, pop(st.q, .5) * (1 - sm((st.q - d + .3) / .25)), 300, "#ffd54a");
  if (st.kalin !== undefined) { const p = o3(V(H0 + 1.0, 0, 0)), q = o3(V(H0 + 1.0, -ICE_T, 0)), a = io(st.kalin, .5, d, .25); ox.save(); ox.globalAlpha = a; ox.strokeStyle = "#fff"; ox.lineWidth = 9; ox.lineCap = "round"; ox.beginPath(); ox.moveTo(p[0] - 22, p[1]); ox.lineTo(p[0] + 22, p[1]); ox.moveTo(p[0], p[1]); ox.lineTo(q[0], q[1]); ox.moveTo(q[0] - 22, q[1]); ox.lineTo(q[0] + 22, q[1]); ox.stroke(); ox.restore(); pill("KALINLIK", p[0] + 190, (p[1] + q[1]) / 2, a, "#1f8fd6", 50, pop(st.kalin, .5)); }
  if (st.tick !== undefined) { const s = pop(st.tick, .7) * (1 - sm((st.tick - d + .25) / .2)); if (s > 0) { ox.save(); ox.translate(W / 2, 520); ox.scale(s, s); ox.fillStyle = "#2e9e4a"; ox.strokeStyle = "#fff"; ox.lineWidth = 8; ox.beginPath(); ox.arc(0, 0, 105, 0, 7); ox.fill(); ox.stroke(); ox.lineWidth = 26; ox.lineCap = "round"; ox.lineJoin = "round"; ox.beginPath(); ox.moveTo(-48, 4); ox.lineTo(-12, 40); ox.lineTo(52, -34); ox.stroke(); ox.restore(); } }
  if (st.dim) dim(...st.dim);
  //@@OLD 452-461
  if (id === "cta") ctaCard(lt);
  if (st.arr) arrow(st.arr[0], st.arr[1], st.arr[2], "#ffffff");
  //@@OLD 465-466
  for (const [txt, pos, dx, dy, a, bg, fs, sc] of st.labs || []) { const q = pos === "top" ? [W / 2, 0] : o3(V(...pos)); pill(txt, clamp(q[0] + dx, 190, W - 190), clamp(q[1] + dy, 300, 1290), a, bg, fs, sc === undefined ? 1 : sc); }
  //@@OLD 470-472
  if (st.diveT) bubbles(T, st.diveT);
  for (const nm of ["hook1", "cta", "konum", "rakim", "dip", "yasam", "soru", "kontrol", "yol", "kazma", "sirik", "uzat", "takil", "geri", "cek", "mart", "bahar", "sonuc", "yorum"]) { const a = 1 - Math.abs(T - S_T(nm)) / .13; if (a > 0) { ox.fillStyle = `rgba(255,255,255,${sm(a) * .9})`; ox.fillRect(0, 0, W, H); } }
  if (!window.NOCAP) caption(T);
}

// ================= SET UYGULAMA =================
const SKYC = { day: [0x3f86d6, 0xdfeef8], night: [0x040a1c, 0x1a2c52], dusk: [0x53699e, 0xf2c9a8], spring: [0x2f7fd6, 0xcfe8f7] };
const cA = new THREE.Color(), cB = new THREE.Color();
window.seek = (T) => {
  T = clamp(T, 0, END); let i = SC.length - 1; while (i > 0 && T < SC[i][1]) i--; const [id, s, fn] = SC[i], d = (SC[i + 1] ? SC[i + 1][1] : END) - s, lt = T - s;
  const st = {};
  if (id === "rewind" && lt < .45) { const Tv = lerp(s - .02, 0, lt / .45); let j = 0; while (SC[j + 1][1] <= Tv) j++; SC[j][2](Tv - SC[j][1], SC[j + 1][1] - SC[j][1], Tv, st); st.rw = 1; st.vt = Tv; }
  else fn(lt, d, T, st);
  U.uT.value = st.rw ? 20 - lt * 6 : T >= SC[SC.length - 1][1] ? T - END + 100 : T + 100; const uT = U.uT.value;
  const G = st.set === "globe", un = !!st.un, cut = !!st.cut && !un;
  ICE.visible = !G; HILLS.visible = !un; GLOBE.visible = G; sky.visible = !un && !G; dome.visible = un; shafts.visible = un; motes.visible = un;
  if (G) { scene.fog = null; scene.background.setHex(0x030814); const cd = camera.position.clone().normalize(), rt = V(1, 0, 0).applyQuaternion(camera.quaternion), up = V(0, 1, 0).applyQuaternion(camera.quaternion); GU.uSun.value.copy(cd).multiplyScalar(.74).addScaledVector(up, .46).addScaledVector(rt, -.5).normalize(); renderer.render(scene, camera); overlay(id, lt, d, T, st); return id; }
  const night = st.night || 0, spring = st.spring || 0, dusk = st.dusk || 0, hol = st.holes || [0, 0, 0, 0];
  IU.uCut.value = cut ? 1 : 0; IU.uMelt.value = st.melt || 0; IU.uSpring.value = spring; IU.uLight.value = lerp(1, .42, night) * lerp(1, .9, dusk); IU.uF.value = un ? .034 : cut ? .026 : 0;
  hol.forEach((r, k) => { IU.uH.value[k].z = r; walls[k].visible = r > .02; walls[k].scale.set(r, 1, r); });
  slabFront.visible = soilFront.visible = waterFront.visible = cut; iceUnder.visible = un || cut; bottom.visible = un || cut; water.visible = !un; iceTop.visible = (st.melt || 0) < 1;
  // gök + ışık
  const sk = (k) => { cA.setHex(SKYC.day[k]); cA.lerp(cB.setHex(SKYC.dusk[k]), dusk); cA.lerp(cB.setHex(SKYC.spring[k]), spring); cA.lerp(cB.setHex(SKYC.night[k]), night); return cA; };
  SKY.uTop.value.copy(sk(0)); SKY.uHor.value.copy(sk(1)); U.uSkyHor.value.copy(SKY.uHor.value);
  hillM.color.setHex(0xeaf2f9).lerp(cB.setHex(0x7fa85a), spring); hillM2.color.setHex(0xc9d9e8).lerp(cB.setHex(0x8f9f7a), spring * .8);
  hemi.intensity = lerp(1.9, .7, night); sun.intensity = lerp(1.9, .5, night); sun.color.setHex(night > .5 ? 0x8fa8ff : dusk ? 0xffd9b0 : 0xfff6e8); sun.position.set(-30, 60, 25).setLength(300);
  const TINT = 0x1b7896; U.uTint.value.setHex(TINT);
  if (un) { scene.fog = FOG; FOG.density = .034; FOG.color.setHex(TINT); scene.background.setHex(TINT); DOME.uUp.value.setHex(0xa8ecf5); DOME.uMid.value.setHex(TINT); DOME.uDn.value.setHex(0x0a3048); dome.position.copy(camera.position); SHU.uA.value = .2;
    const fw = V(0, 0, -1).applyQuaternion(camera.quaternion);
    shafts.children.forEach((r, k) => { const u = r.userData; let x, z, w; if (k < 4 && hol[k] > .3) { x = HOLES[k][0]; z = HOLES[k][1] - .02; w = hol[k] * 2.6; } else if (k < 4) { r.visible = false; return; } else { x = camera.position.x + fw.x * 14 + u[0]; z = camera.position.z + fw.z * 14 + u[1]; w = u[2] * .5; } r.visible = k < 4 || hol[0] < .1 ? true : k % 3 === 0;
      r.position.set(x, (DEPTH - ICE_T) / 2, z); r.scale.set(w * (1 + .2 * Math.sin(uT * .6 + u[3])), -DEPTH - ICE_T, 1); r.rotation.set(0, Math.atan2(camera.position.x - x, camera.position.z - z), k < 4 ? 0 : u[4]); });
    const B = [34, -DEPTH - ICE_T - .2, 34], cx = camera.position.x + fw.x * 9, cz = camera.position.z + fw.z * 9, cyy = (DEPTH - ICE_T) / 2, wrap = (v, b) => ((v % b) + b) % b - b / 2;
    for (let k = 0; k < PN; k++) { const q = pSeed[k]; pPos[k * 3] = cx + wrap(q[0] * B[0] - cx + Math.sin(uT * .3 + q[3] * 6) * .4, B[0]); pPos[k * 3 + 1] = cyy + wrap(q[1] * B[1] + uT * .05 * (.5 + q[3]), B[1]); pPos[k * 3 + 2] = cz + wrap(q[2] * B[2] - cz, B[2]); } pGeo.attributes.position.needsUpdate = true;
  } else if (cut) { shafts.visible = true; SHU.uA.value = .16; shafts.children.forEach((r, k) => { r.visible = k < 4 && hol[k] > .3; if (!r.visible) return; r.position.set(HOLES[k][0], (DEPTH - ICE_T) / 2, -.03); r.scale.set(hol[k] * 3, -DEPTH - ICE_T, 1); r.rotation.set(0, 0, 0); }); scene.fog = FOG; FOG.density = .012; FOG.color.setHex(TINT); scene.background.setHex(TINT); } else { scene.fog = FOGAIR; FOGAIR.color.copy(SKY.uHor.value); scene.background.copy(SKY.uHor.value); }
  // kar
  snow.visible = !!st.snow && !un; if (snow.visible) { const fw = V(0, 0, -1).applyQuaternion(camera.quaternion), cx = camera.position.x + fw.x * 14, cz = camera.position.z + fw.z * 14, wrap = (v, b) => ((v % b) + b) % b - b / 2;
    for (let k = 0; k < SNN; k++) { const q = snSeed[k]; snPos[k * 3] = cx + wrap(q[0] * 40 - cx + uT * .6, 40); snPos[k * 3 + 1] = .2 + (((q[1] * 16 - uT * (1.0 + q[3] * .8)) % 16) + 16) % 16; snPos[k * 3 + 2] = Math.min(cut ? -.2 : 1e9, cz + wrap(q[2] * 40 - cz, 40)); } snGeo.attributes.position.needsUpdate = true; }
  // insanlar, kızak
  MEN.forEach(m => m.g.visible = false); (st.men || []).forEach((o, k) => setMan(k, o));
  SLED.visible = !!st.sled; if (st.sled) { const o = st.sled; SLED.position.set(o.x, 0, o.z); SLED.rotation.y = o.ry; HLEGS.forEach((p, k) => p.rotation.z = Math.sin(o.ph + (k === 0 || k === 3 ? 0 : Math.PI)) * (o.ph ? .5 : 0)); SLED.userData.horse.position.y = o.ph ? Math.abs(Math.sin(o.ph)) * .05 : 0; }
  // sırık, ağ, ip
  pole.visible = !!st.pole; if (st.pole) { pole.position.copy(st.pole.p); pole.rotation.z = -st.pole.phi; }
  NET.visible = false; if (st.net) setNet(st.net);
  stake.visible = rope.visible = false; if (st.rope) { stake.visible = true; stake.position.set(H0 - .95, .3, -.55); seg(rope, V(H0 - .95, .55, -.55), V(H0 + .15, -ICE_T - .1 - (1 - st.rope) * .2, -.14)); }
  chunk.visible = !!st.chunk; if (st.chunk) { chunk.position.copy(st.chunk); chunk.rotation.set(st.chunkR * .7, st.chunkR, .3); }
  CHIPS.forEach(c => c.visible = false); if (st.chips) { const [cx, cz, r] = st.chips; CHIPS.forEach(c => { const u = c.userData, a = u[0] * 6.28; c.visible = true; c.position.set(cx + Math.cos(a) * r * (.4 + u[1] * .9), .05 + (2.6 + u[2] * 2) * r - 4.2 * r * r, Math.min(cut ? -.05 : 9, cz + Math.sin(a) * r * (.4 + u[1] * .9))); c.rotation.set(r * 9 * u[1], r * 7, 0); }); }
  strand.visible = !!st.strand; if (st.strand) { strand.position.set(H0, -ICE_T, -.15); strand.scale.set(1, 1.75, 1); strand.rotation.y = .4; strand.material.map.offset.y = -(st.pull || 0) * .6; }
  pile.visible = !!st.pile; if (st.pile) { pile.position.copy(st.pile[0]); const k = st.pile[1]; pile.scale.set(1.3 * k, .45 * k, 1.0 * k); }
  boat.visible = !!st.boat; if (st.boat) { boat.position.set(st.boat[0], -.25 + Math.sin(T * 1.1) * .04, st.boat[2]); boat.rotation.set(Math.sin(T * .9) * .015, 0, Math.sin(T * 1.3) * .02); }
  // balıklar
  FISH.forEach(f => f.g.visible = false); const used = new Set();
  if (st.caught) for (const [k, xf, yf, sgn] of st.caught) { used.add(k); const f = FISH[k], xl = xf * NL; if (xl > (st.pull || 0) + .1) { const p = V(NX0 + xl - (st.pull || 0), NY0 - yf * NH, -.12 + sgn * .12); setFish(f, p, V(.25 * sgn, .1 * Math.sin(T * 2 + k), -sgn), f.sc, 1.9, 13); }
      else { const out = clamp(((st.pull || 0) - xl) / .8), a = k * 2.4, p = V(H0 + 2.2 + Math.cos(a) * .9 + k * .28, .12 + Math.sin(out * Math.PI) * .9, -1.0 - (k % 3) * .55); if (st.hero === undefined || k > 1) { setFish(f, p, V(Math.cos(a), 0, Math.sin(a)), f.sc, 1.2, 9); f.g.rotateX(Math.PI / 2 * sm(out * 2)); } } }
  if (st.arrive !== undefined) SLOTS.forEach(([k, xf, yf, sgn], n) => { used.add(k); const f = FISH[k], t0 = .15 + n * .28, r = clamp((st.arrive - t0 + 1.6) / 1.6), tgt = V(NX0 + xf * NL, NY0 - yf * NH, -.12 + sgn * .12), p = tgt.clone().add(V(-1.5 * sgn * (1 - r), .4 * (1 - r), sgn * 6.5 * (1 - sm(r)))); setFish(f, p, V(.25 * sgn, 0, -sgn), f.sc, r >= 1 ? 1.9 : 1, r >= 1 ? 13 : 7); });
  if (st.hero !== undefined) { const fl = (k) => Math.sin(st.hero * 9 + k * 2) * Math.exp(-((st.hero * 1.3 + k * .4) % 1.5) * 2); [[0, -.1, 1.15], [1, -1.2, 1.2]].forEach(([k, z, sc]) => { used.add(k); const f = FISH[k]; setFish(f, V(H0 + 2.93, .16, z), V(-1, 0, .08 * (k ? -1 : 1)), sc, .5 + Math.abs(fl(k)) * 2.2, 11); f.g.rotateX(-Math.PI / 2 + .12); }); }
  if (st.school !== undefined) { const c = st.sc || V(H0 + 5, 0, -5); FISH.forEach((f, k) => { if (used.has(k)) return; const a = st.school * f.w * 1.6 + f.ph, p = V(c.x + f.cx + Math.cos(a) * f.rx, f.y + .25 * Math.sin(a * 2.3), c.z - 1.5 + Math.sin(a) * f.rz), dir = V(-Math.sin(a) * Math.sign(f.w) * f.rx, .1 * Math.cos(a * 2.3), Math.cos(a) * Math.sign(f.w) * f.rz).normalize(); if (cut && p.z > -.6) p.z = -.6; setFish(f, p, dir, f.sc * (st.big || 1), 1, 6); }); }
  renderer.render(scene, camera);
  overlay(id, lt, d, T, st);
  return id;
};
await document.fonts.load("76px PS", "ığüşöçİ"); window.seek(0); window.ready = true;
