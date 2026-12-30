# Ses gelmeden önce tahmini zaman çizelgesi: seslendirme.txt -> tl.json (ses gelince sentalign.py ile değişir)
import json, re, sys
txt = open(sys.argv[1]).read().split("====")[1]
T = 0.15; ch = []; cur = []
def flush():
    global cur
    if cur: ch.append(cur); cur = []
for para in [p for p in txt.strip().split("\n\n") if p.strip()]:
    words = re.sub(r"\[[^\]]*\]", lambda m: " [pause] " if "pause" in m.group(0) else " ", para).split()
    for w in words:
        if w.startswith("["):
            if "pause" in w: T += .4
            continue
        n = max(1, round(len(re.sub(r"[^a-zA-ZçğıöşüÇĞİÖŞÜâ]", "", w)) / 2.7))   # hece ~ harf/2.7
        d = .07 + n * .118
        cur.append({"w": w, "s": round(T, 3), "e": round(T + d, 3), "c": "white"}); T += d
        if len(cur) >= 3 or w[-1] in ".?!,": flush()
        if w[-1] in ".?!": T += .30
        elif w[-1] in ",": T += .15
    flush(); T += .25
json.dump({"END": round(T + .3, 2), "ch": ch}, open("tl.json", "w"), ensure_ascii=False)
print("END", round(T + .3, 2), "parça", len(ch))
