# yeni.js + eski_film.html parçaları -> film.html   (//@@OLD a-b satırı eski dosyanın a..b satırlarıyla değişir)
import re
old = open("eski_film.html", encoding="utf-8").read().split("\n")
out = old[:13]
src = open("yeni.js", encoding="utf-8").read().replace("//@@INCLUDE sahne.js", open("sahne.js", encoding="utf-8").read())
for ln in src.split("\n"):
    m = re.match(r"\s*//@@OLD (\d+)-(\d+)", ln)
    if m: out.append("\n".join(old[int(m.group(1)) - 1:int(m.group(2))]))
    else: out.append(ln)
out += ["</script></body></html>", ""]
s = "\n".join(out)
a = 'if (ky > 100) { x.strokeStyle = "#2f8fd0"'
assert a in s; s = s.replace(a, 'if (ky > 100) CILDIRMAP(x, px, ky); if (false) { x.strokeStyle = "#2f8fd0"')
open("film.html", "w", encoding="utf-8").write(s); print("film.html", s.count("\n"), "satır")
