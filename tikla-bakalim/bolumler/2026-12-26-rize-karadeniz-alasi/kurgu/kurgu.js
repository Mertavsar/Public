// Rize Karadeniz alası kurgusu: kartlar, geri sarma, altyazı. Zamanlar kurgu/cut.json'dan
const TL = await (await fetch("tl.json")).json(), CH = TL.ch, FPS = 24, CUTS = await (await fetch("cut.json")).json();
await document.fonts.load("60px PS", "Tıkla ğşİ"); await document.fonts.ready;
TL.END = CUTS[CUTS.length - 1][2]; const CUT = [...CUTS.map(c => [c[0], c[1], 0]), ["son", 99]];
const SRC = Object.fromEntries((await (await fetch("kaynak.json")).json()).map(c => [c[0], [Math.ceil(c[1] * FPS - 1e-6), Math.ceil(c[2] * FPS - 1e-6)]])); // render edilen kareler; ses gelince yalnız cut.json değişir
const GEC = { h2: 1, dogum: 1, iner: -1, deniz: 1, cunku: -1, agiz: 1, don: -1, hepsi: 1, logo: -1 }; // 1: su alttan yükselir, -1: yukarıdan iner
const GS = [["ort", .18], ["tirman", .30], ["deniz", .18], ["gumus", .18], ["yavru", .16]];
const IM = {};
async function img(src) { if (IM[src] !== undefined) return IM[src]; const i = new Image(); i.src = src; try { await i.decode(); IM[src] = i; } catch (e) { IM[src] = null; } const k = Object.keys(IM).filter(s => s.startsWith("bg/")); if (k.length > 6) delete IM[k[0]]; return IM[src]; }
async function bgFrame(n) { for (const k of [n, n - 1, n + 1, n - 2, n + 2]) { const i = await img("bg/g_" + String(k).padStart(5, "0") + ".jpg"); if (i) return i; } return null; }
const GR = Array.from({ length: 6 }, (_, s) => { const c = document.createElement("canvas"); c.width = c.height = 256; const x = c.getContext("2d"), d = x.createImageData(256, 256); let r = s * 7919 + 13; for (let i = 0; i < d.data.length; i += 4) { r = (r * 1103515245 + 12345) & 0x7fffffff; const v = (r >> 16) & 255; d.data[i] = d.data[i + 1] = d.data[i + 2] = v; d.data[i + 3] = 6; } x.putImageData(d, 0, 0); return c; });
function look(T) { const g = ox.createRadialGradient(W / 2, H * .45, 620, W / 2, H * .5, 1250); g.addColorStop(0, "rgba(0,8,18,0)"); g.addColorStop(1, "rgba(0,8,18,.42)"); ox.fillStyle = g; ox.fillRect(0, 0, W, H); ox.fillStyle = ox.createPattern(GR[Math.floor(T * 24) % 6], "repeat"); ox.save(); ox.globalCompositeOperation = "overlay"; ox.fillRect(0, 0, W, H); ox.restore(); }
window.seek = async T => {
  const c = Math.max(0, CUT.findIndex((x, i) => T < CUT[i + 1][1])), [id, a] = CUT[c], b = Math.min(CUT[c + 1][1], TL.END), lt = T - a, d = b - a, u = lt / d; const S = SRC[id]; let n = S ? Math.min(S[1] - 1, S[0] + Math.floor(u * (S[1] - S[0]) + 1e-4)) : 0; ox.setTransform(1, 0, 0, 1, 0, 0); ox.globalAlpha = 1; ox.imageSmoothingQuality = "high";
  if (id === "rewind") { // gerçekten geri saran hikâye: her parça kendi karelerini tersten, hızlı oynatır
    let k = 0, s = 0; while (k < GS.length - 1 && u >= s + GS[k][1]) s += GS[k++][1]; const r = SRC[GS[k][0]], v = clamp((u - s) / GS[k][1]); n = Math.round(lerp(r[1] - 1, r[0], v)); }
  { const im = await bgFrame(n); if (im) { const k = 1.012 + .03 * (1 - sm(lt / .3)) * (id === "h1" ? 0 : 1); ox.drawImage(im, W / 2 - W * k / 2, H / 2 - H * k / 2, W * k, H * k); } else { ox.fillStyle = "#223"; ox.fillRect(0, 0, W, H); } }
  look(T);
  if (id === "rewind") { // ters akan su: görüntü dalgalanır, ortada geriye dönen ok
    const en = 1 - sm((lt - d + .18) / .18), cv = ox.canvas, A = 30 * en * sm(lt / .12), t0 = document.createElement("canvas"); t0.width = W; t0.height = H; t0.getContext("2d").drawImage(cv, 0, 0); for (let y = 0; y < H; y += 8) ox.drawImage(t0, 0, y, W, 8, A * Math.sin(y * .011 - T * 26) + A * .4 * Math.sin(y * .031 + T * 40), y, W, 8);
    ox.fillStyle = `rgba(10,70,90,${.20 * en})`; ox.fillRect(0, 0, W, H); ox.save(); ox.globalAlpha = en * sm(lt / .1); ox.translate(W / 2, 520); ox.rotate(-T * 9); ox.lineCap = "round"; for (const [w, c] of [[40, "rgba(6,24,36,.75)"], [22, "#fff"]]) { ox.strokeStyle = ox.fillStyle = c; ox.lineWidth = w; ox.beginPath(); ox.arc(0, 0, 105, .55, 5.6); ox.stroke(); ox.beginPath(); const p = w > 30 ? 9 : 0; ox.moveTo(105 * Math.cos(.55) - 46 - p, 55 + p); ox.lineTo(105 * Math.cos(.55) + 46 + p, 55 + p * .5); ox.lineTo(105 * Math.cos(.40) - 4, -22 - p); ox.fill(); } ox.restore(); }
  if (GEC[id] && lt < .42 && c > 0) { // su dalgası geçişi: eski sahnenin üstünden dalga geçer
    const pr = SRC[CUT[c - 1][0]]; if (pr) { const im = await bgFrame(pr[1] - 1), e = sm(lt / .42), g = GEC[id], yy = x => (g > 0 ? lerp(H + 90, -90, e) : lerp(-90, H + 90, e)) + 42 * Math.sin(x * .0062 + T * 8) + 17 * Math.sin(x * .019 - T * 15); const yol = () => { ox.beginPath(); ox.moveTo(0, yy(0)); for (let x = 0; x <= W; x += 20) ox.lineTo(x, yy(x)); };
      if (im) { ox.save(); yol(); ox.lineTo(W, g > 0 ? -200 : H + 200); ox.lineTo(0, g > 0 ? -200 : H + 200); ox.closePath(); ox.clip(); const k = 1.012; ox.drawImage(im, W / 2 - W * k / 2, H / 2 - H * k / 2, W * k, H * k); look(T); ox.restore(); ox.lineJoin = "round"; for (const [w, a] of [[90, .10], [46, .22], [16, .85]]) { ox.strokeStyle = `rgba(235,250,252,${a})`; ox.lineWidth = w; yol(); ox.stroke(); } } } }
  if (id === "cta") ctaCard(lt);
  if (id === "soru") { const s = pop(lt, 2.6) * (1 - sm((lt - d + .15) / .15)); if (s > 0) { ox.save(); ox.translate(W / 2, 480); ox.scale(s, s); ox.fillStyle = "#fff"; ox.shadowColor = "rgba(0,0,0,.35)"; ox.shadowBlur = 40; ox.beginPath(); ox.roundRect(-210, -140, 420, 250, 70); ox.fill(); ox.shadowColor = "transparent"; ox.shadowBlur = 0; ox.beginPath(); ox.moveTo(-110, 100); ox.lineTo(-150, 190); ox.lineTo(-20, 105); ox.fill(); for (let k = 0; k < 3; k++) { ox.fillStyle = Math.floor(lt * 3.5) % 3 === k ? "#e3141b" : "#9aa3ab"; ox.beginPath(); ox.arc(-95 + k * 95, -15, 28, 0, 7); ox.fill(); } ox.restore(); } }
  if (id === "logo") { const s = pop(lt, .1) * (1 - sm((lt - d + .3) / .25)); if (s > 0) { ox.save(); ox.translate(W / 2, 470); ox.scale(s, s); ox.fillStyle = "#fff"; ox.beginPath(); ox.arc(0, 0, 212, 0, 7); ox.fill(); circImg(0, 0, 196); ox.restore(); } }
  if (!window.NOCAP) caption(T);
};
window.ready = true;
