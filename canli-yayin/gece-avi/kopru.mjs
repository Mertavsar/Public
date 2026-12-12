// Gece Avı — telefon köprüsü (LIVE Studio olmadan, telefondan "Mobil oyun" yayını için)
// Bilgisayardaki TikFinity olaylarını (ws://localhost:21213) aynı Wi-Fi'daki telefona aktarır
// ve oyun dosyalarını telefona sunar. Ek paket gerekmez: node kopru.mjs
import http from "node:http";
import crypto from "node:crypto";
import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import { fileURLToPath } from "node:url";

const PORT = Number(process.env.PORT || 8091);
const SRC = process.env.TIKFINITY || "ws://localhost:21213/";
const DIR = path.dirname(fileURLToPath(import.meta.url));
const LOG = process.env.LOG || ""; // doluysa ham mesajlar bu dosyaya yazılır
const TYPES = { ".html": "text/html; charset=utf-8", ".js": "text/javascript", ".css": "text/css", ".woff2": "font/woff2", ".ttf": "font/ttf", ".png": "image/png", ".json": "application/json" };

const clients = new Set();
function frame(text) { const p = Buffer.from(text); const n = p.length;
  const h = n < 126 ? Buffer.from([0x81, n]) : n < 65536 ? Buffer.from([0x81, 126, n >> 8, n & 255]) : Buffer.concat([Buffer.from([0x81, 127, 0, 0, 0, 0]), (() => { const b = Buffer.alloc(4); b.writeUInt32BE(n); return b; })()]);
  return Buffer.concat([h, p]); }
function broadcast(text) { const f = frame(text); for (const s of clients) { try { s.write(f); } catch { clients.delete(s); } } }

const server = http.createServer((req, res) => {
  let p = decodeURIComponent(new URL(req.url, "http://x").pathname); if (p === "/") p = "/GECE-AVI.html";
  const f = path.join(DIR, path.normalize(p)); if (!f.startsWith(DIR)) { res.writeHead(403); return res.end(); }
  fs.readFile(f, (e, d) => { if (e) { res.writeHead(404); return res.end("yok"); } res.writeHead(200, { "Content-Type": TYPES[path.extname(f)] || "application/octet-stream", "Cache-Control": "no-store" }); res.end(d); });
});
server.on("upgrade", (req, sock) => {
  const key = req.headers["sec-websocket-key"]; if (!key) return sock.destroy();
  const acc = crypto.createHash("sha1").update(key + "258EAFA5-E914-47DA-95CA-C5AB0DC85B11").digest("base64");
  sock.write(`HTTP/1.1 101 Switching Protocols\r\nUpgrade: websocket\r\nConnection: Upgrade\r\nSec-WebSocket-Accept: ${acc}\r\n\r\n`);
  clients.add(sock); console.log(`telefon bağlandı (${clients.size})`);
  sock.on("data", b => { if ((b[0] & 0x0f) === 8) sock.end(); }); // kapanış çerçevesi
  sock.on("close", () => clients.delete(sock)); sock.on("error", () => clients.delete(sock));
});

let up = false;
function source() { const ws = new WebSocket(SRC);
  ws.onopen = () => { up = true; console.log("TikFinity bağlı ✓"); };
  ws.onclose = () => { if (up) console.log("TikFinity bağlantısı koptu, 3 sn sonra tekrar"); up = false; setTimeout(source, 3000); };
  ws.onerror = () => {};
  ws.onmessage = e => { const s = String(e.data); if (LOG) fs.appendFileSync(LOG, s + "\n"); broadcast(s); }; }
source();

server.listen(PORT, "0.0.0.0", () => {
  const ips = Object.values(os.networkInterfaces()).flat().filter(i => i && i.family === "IPv4" && !i.internal && /^(192\.168|10\.|172\.)/.test(i.address)).map(i => i.address);
  console.log("Gece Avı köprüsü çalışıyor. Telefonda şu adresi aç:");
  for (const ip of ips) console.log(`  http://${ip}:${PORT}/GECE-AVI.html?ws=ws://${ip}:${PORT}/`);
  console.log("(Bu pencereyi yayın bitene kadar kapatma.)");
});
