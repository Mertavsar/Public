# yeni.js + eski_film.html parçaları -> film.html   (//@@OLD a-b satırı eski dosyanın a..b satırlarıyla değişir)
import re
old = open("eski_film.html", encoding="utf-8").read().split("\n")
out = old[:13]
for ln in open("yeni.js", encoding="utf-8").read().split("\n"):
    m = re.match(r"\s*//@@OLD (\d+)-(\d+)", ln)
    if m:
        seg = "\n".join(old[int(m.group(1)) - 1:int(m.group(2))])
        seg = seg.replace("const DEPTH = -3.0", "const DEPTH = -6.0")
        out.append(seg)
    else: out.append(ln)
out += ["</script></body></html>", ""]
open("film.html", "w", encoding="utf-8").write("\n".join(out)); print("film.html", len(out), "satır")
