// GECE-AVI.html'i yeniden üretir: game.js + three + fontlar tek dosyada.
// Kullanım (bu klasörde): node paketle.mjs   (esbuild'i npx ile indirir)
import { execFileSync } from "node:child_process";
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const DIR = path.dirname(fileURLToPath(import.meta.url));
const tmp = path.join(DIR, ".paket.js");
const npx = process.platform === "win32" ? "npx.cmd" : "npx";
execFileSync(npx, ["--yes", "esbuild", "game.js", "--bundle", "--format=iife", "--minify", "--alias:three=./lib/three.module.js", "--outfile=" + tmp],
  { cwd: DIR, stdio: "inherit", shell: process.platform === "win32" });

let html = fs.readFileSync(path.join(DIR, "index.html"), "utf8");
const font = f => "data:font/ttf;base64," + fs.readFileSync(path.join(DIR, "fonts", f)).toString("base64");
html = html.replace("url(fonts/Anton-Regular.ttf)", `url(${font("Anton-Regular.ttf")})`)
  .replace("url(fonts/Poppins-SemiBold.ttf)", `url(${font("Poppins-SemiBold.ttf")})`)
  .replace(/<script type="importmap">.*?<\/script>\r?\n?/, "");
const js = fs.readFileSync(tmp, "utf8").replace(/<\/script/gi, "<\\/script");
html = html.replace('<script type="module" src="game.js"></script>', () => `<script>${js}</script>`);
if (html.includes('src="game.js"') || html.includes("fonts/")) throw new Error("paketleme eksik kaldı");
fs.writeFileSync(path.join(DIR, "GECE-AVI.html"), html);
fs.unlinkSync(tmp);
console.log("GECE-AVI.html yazıldı:", (html.length / 1024).toFixed(0), "KB");
