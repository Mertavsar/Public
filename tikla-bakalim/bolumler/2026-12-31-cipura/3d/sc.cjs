// sahne başlangıçlarını yazdırır (tl.json'a göre)
const { chromium } = require("playwright"); const fs = require("fs"); const path = require("path");
const W = process.cwd(), MIME = { html: "text/html", js: "text/javascript", json: "application/json", woff2: "font/woff2", jpg: "image/jpeg" };
(async () => { const br = await chromium.launch({ args: ["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"] });
  const pg = await br.newPage({ viewport: { width: 1080, height: 1920 } });
  pg.on("pageerror", e => console.error("PAGEERR", e.message)); pg.on("console", m => { if (m.type() === "error") console.error("CONSOLE", m.text()); });
  await pg.route("http://d.local/**", r => { const p = path.join(W, decodeURIComponent(new URL(r.request().url()).pathname)); if (!fs.existsSync(p)) return r.fulfill({ status: 404, body: "" }); r.fulfill({ status: 200, body: fs.readFileSync(p), contentType: MIME[p.split(".").pop()] || "application/octet-stream" }); });
  await pg.goto("http://d.local/film.html"); await pg.waitForFunction(() => window.ready === true, null, { timeout: 120000 });
  const sc = await pg.evaluate(() => window.SC); console.log(JSON.stringify(sc)); fs.writeFileSync("olay.json", JSON.stringify(await pg.evaluate(() => ({ olay: window.OLAY.sort((a, b) => a.t - b.t), gec: window.GEC })), null, 0)); await br.close(); })();
