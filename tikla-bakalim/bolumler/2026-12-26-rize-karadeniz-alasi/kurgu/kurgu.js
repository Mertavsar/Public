// Rize Karadeniz alası kurgusu: kartlar, geri sarma, altyazı. Zamanlar kurgu/cut.json'dan
const TL = await (await fetch("tl.json")).json(), CH = TL.ch, FPS = 24, CUTS = await (await fetch("cut.json")).json();
await document.fonts.load("60px PS", "Tıkla ğşİ"); await document.fonts.ready;
TL.END = CUTS[CUTS.length - 1][2]; const CUT = [...CUTS.map(c => [c[0], c[1], 0]), ["son", 99]];
const SRC = Object.fromEntries((await (await fetch("kaynak.json")).json()).map(c => [c[0], [Math.ceil(c[1] * FPS - 1e-6), Math.ceil(c[2] * FPS - 1e-6)]])); // render edilen kareler; ses gelince yalnız cut.json değişir
const GS = [["ort", .18], ["engel", .30], ["deniz", .18], ["gumus", .18], ["yavru", .16]];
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
  if (id === "rewind") { const f = Math.floor(T * 30), R = k => { const x = Math.sin(f * 12.9898 + k * 78.233) * 43758.5453; return x - Math.floor(x); }, en = 1 - sm((lt - d + .18) / .18), cv = ox.canvas; ox.globalAlpha = .3 * en; ox.drawImage(cv, 16, 0); ox.drawImage(cv, -16, 0); ox.globalAlpha = 1; for (let k = 0; k < 5; k++) { const y = Math.floor(R(k) * H), h = 10 + Math.floor(R(k + 20) * 50), dx = (R(k + 40) - .5) * 120 * en; ox.drawImage(cv, 0, y, W, h, dx, y, W, h); }
    ox.fillStyle = `rgba(0,0,0,${.13 * en})`; for (let y = 0; y < H; y += 6) ox.fillRect(0, y, W, 2); ox.font = "64px PS"; ox.textBaseline = "middle"; ox.lineJoin = "round"; ox.lineWidth = 12; ox.strokeStyle = "#0c1a26"; ox.globalAlpha = en; if (f % 6 < 4) { ox.textAlign = "left"; ox.strokeText("◀◀ GERİ SAR", 70, 300); ox.fillStyle = "#fff"; ox.fillText("◀◀ GERİ SAR", 70, 300); } ox.globalAlpha = 1; }
  if (id === "cta") ctaCard(lt);
  if (id === "soru") { const s = pop(lt, 2.6) * (1 - sm((lt - d + .15) / .15)); if (s > 0) { ox.save(); ox.translate(W / 2, 480); ox.scale(s, s); ox.fillStyle = "#fff"; ox.shadowColor = "rgba(0,0,0,.35)"; ox.shadowBlur = 40; ox.beginPath(); ox.roundRect(-210, -140, 420, 250, 70); ox.fill(); ox.shadowColor = "transparent"; ox.shadowBlur = 0; ox.beginPath(); ox.moveTo(-110, 100); ox.lineTo(-150, 190); ox.lineTo(-20, 105); ox.fill(); for (let k = 0; k < 3; k++) { ox.fillStyle = Math.floor(lt * 3.5) % 3 === k ? "#e3141b" : "#9aa3ab"; ox.beginPath(); ox.arc(-95 + k * 95, -15, 28, 0, 7); ox.fill(); } ox.restore(); } }
  if (id === "logo") { const s = pop(lt, .1) * (1 - sm((lt - d + .3) / .25)); if (s > 0) { ox.save(); ox.translate(W / 2, 470); ox.scale(s, s); ox.fillStyle = "#fff"; ox.beginPath(); ox.arc(0, 0, 212, 0, 7); ox.fill(); circImg(0, 0, 196); ox.restore(); } }
  if (!window.NOCAP) caption(T);
};
window.ready = true;
