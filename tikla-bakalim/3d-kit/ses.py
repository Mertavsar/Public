#!/usr/bin/env python3
"""ElevenLabs'tan seslendirme + kelime zamanları.
kullanım: python3 ses.py metin.txt cikti_klasoru [ses adı veya voice_id]
Çıktı: vo.mp3, words.json ([{w,s,e}]). Anahtar ortamın ağ sırrından gelir
(api.elevenlabs.io); ELEVEN_API_KEY değişkeni varsa o kullanılır."""
import sys, os, json, base64, re, urllib.request
API = "https://api.elevenlabs.io/v1"
H = {"xi-api-key": os.environ.get("ELEVEN_API_KEY", "proxy"), "Content-Type": "application/json"}
def call(path, body=None):
    r = urllib.request.Request(API + path, data=json.dumps(body).encode() if body else None, headers=H)
    return json.load(urllib.request.urlopen(r, timeout=300))
text = open(sys.argv[1], encoding="utf-8").read().strip(); out = sys.argv[2]
voice = sys.argv[3] if len(sys.argv) > 3 else "Tarık Ali"
if not re.fullmatch(r"[A-Za-z0-9]{20}", voice):
    vs = call("/voices")["voices"]
    m = [v for v in vs if voice.lower() in v["name"].lower()]
    if not m: sys.exit("ses bulunamadı: %s — mevcut: %s" % (voice, ", ".join(v["name"] for v in vs)))
    voice = m[0]["voice_id"]
# Model: kullanıcı v4 istedi. Kimliği ezbere yazma; hesabın model listesinden bul.
want = os.environ.get("ELEVEN_MODEL", "v4")
ms = [m for m in call("/models") if m.get("can_do_text_to_speech", True)]
pick = [m["model_id"] for m in ms if want.lower() in (m["model_id"] + " " + m.get("name", "")).lower()]
if not pick:
    sys.exit("'%s' modeli hesapta yok — mevcut: %s. Kullanıcıya sor; ELEVEN_MODEL=... ile seçilir."
             % (want, ", ".join(m["model_id"] for m in ms)))
print("model:", pick[0])
d = call("/text-to-speech/%s/with-timestamps" % voice, {"text": text, "model_id": pick[0]})
os.makedirs(out, exist_ok=True)
open(os.path.join(out, "vo.mp3"), "wb").write(base64.b64decode(d["audio_base64"]))
al = d.get("normalized_alignment") or d["alignment"]
ch, st, en = al["characters"], al["character_start_times_seconds"], al["character_end_times_seconds"]
words, cur, tag = [], None, 0
for c, s, e in zip(ch, st, en):
    if c == "[": tag += 1; continue
    if c == "]": tag = max(0, tag - 1); continue
    if tag: continue
    if c.isspace():
        if cur: words.append(cur); cur = None
    elif cur: cur["w"] += c; cur["e"] = round(e, 3)
    else: cur = {"w": c, "s": round(s, 3), "e": round(e, 3)}
if cur: words.append(cur)
json.dump(words, open(os.path.join(out, "words.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("ses: %.2f sn, %d kelime" % (words[-1]["e"], len(words)))
