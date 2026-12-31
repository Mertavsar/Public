// sahne başlangıçlarını yazdırır (tl.json'a göre)
const { chromium } = require("playwright"); const fs = require("fs"); const path = require("path");
const W = process.cwd(), MIME = { html: "text/html", js: "text/javascript", json: "application/json", woff2: "font/woff2", jpg: "image/jpeg" };
(async () => { const br = await chromium.launch({ args: ["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"] });
  const pg = await br.newPage({ viewport: { width: 1080, height: 1920 } });
  pg.on("pageerror", e => console.error("PAGEERR", e.message)); pg.on("console", m => { if (m.type() === "error") console.error("CONSOLE", m.text()); });
  await pg.route("http://d.local/**", r => { const p = path.join(W, decodeURIComponent(new URL(r.request().url()).pathname)); if (!fs.existsSync(p)) return r.fulfill({ status: 404, body: "" }); r.fulfill({ status: 200, body: fs.readFileSync(p), contentType: MIME[p.split(".").pop()] || "application/octet-stream" }); });
  await pg.goto("http://d.local/film.html"); await pg.waitForFunction(() => window.ready === true, null, { timeout: 120000 });
  const r = await pg.evaluate(() => { window.KURU = 1; const o = {}; for (let T = 0; T < 65.2; T += 1/15) { window.seek(T); const [n, duz] = window.SON; if (duz) continue; const k = window.kutu(); const q = o[n] = o[n] || [1e9, -1e9, 1e9, -1e9, 0]; q[0] = Math.min(q[0], k[0]); q[1] = Math.max(q[1], k[1]); q[2] = Math.min(q[2], k[2]); q[3] = Math.max(q[3], k[3]); q[4]++; } return o; }); for (const n in r) { const q = r[n].map(Math.round); console.log(q[0] < 40 || q[1] > 1040 || q[2] < 240 || q[3] > 1330 ? "TASIYOR" : "ok     ", n, "sol", q[0], "sag", q[1], "ust", q[2], "alt", q[3], "olcum", q[4]); } await br.close(); })();
