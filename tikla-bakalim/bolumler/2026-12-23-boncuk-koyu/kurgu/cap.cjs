const { chromium } = require("playwright"); const fs = require("fs"); const path = require("path");
const W = process.env.W || process.cwd(); const MIME = { html: "text/html", js: "text/javascript", json: "application/json", woff2: "font/woff2", jpg: "image/jpeg", png: "image/png" };
(async () => { const [mode, a, b, out] = process.argv.slice(2);
  const br = await chromium.launch({ args: ["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"] });
  const pg = await br.newPage({ viewport: { width: 1080, height: 1920 } });
  pg.on("pageerror", e => console.error("PAGEERR", e.message)); pg.on("console", m => { if (m.type() === "error") console.error("CONSOLE", m.text()); });
  await pg.route("http://d.local/**", r => { const p = path.join(W, decodeURIComponent(new URL(r.request().url()).pathname));
    if (!fs.existsSync(p)) return r.fulfill({ status: 404, body: "" }); r.fulfill({ status: 200, body: fs.readFileSync(p), contentType: MIME[p.split(".").pop()] || "application/octet-stream" }); });
  await pg.goto("http://d.local/" + (process.env.F || "film.html") + ""); await pg.waitForFunction(() => window.ready === true, null, { timeout: 120000 });
  const dir = mode === "at" ? b : out; fs.mkdirSync(dir, { recursive: true });
  const times = mode === "at" ? a.split(",").map(Number) : Array.from({ length: +b - +a }, (_, i) => (+a + i) / (+process.env.FPS || 30)); let n = mode === "at" ? 0 : +a;
  for (const t of times) { await pg.evaluate(t => window.seek(t), t);
    await pg.screenshot({ path: path.join(dir, mode === "at" ? `k_${String(n).padStart(2, "0")}.jpg` : `f_${String(n).padStart(5, "0")}.jpg`), type: "jpeg", quality: 92 }); n++; }
  await br.close(); })();
