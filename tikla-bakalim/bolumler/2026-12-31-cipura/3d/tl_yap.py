# captions.json (sentalign) -> tl.json: ≤3 kelimelik parçalar, noktalamada böl; END = ses süresi
import json, subprocess, sys
cap = json.load(open(sys.argv[1])); dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", sys.argv[2]]))
ch, cur = [], []
for w in cap:
    if cur and len(" ".join(x["w"] for x in cur) + " " + w["w"]) > 19: ch.append(cur); cur = []
    cur.append({"w": w["w"], "s": round(w["s"], 3), "e": round(w["e"], 3), "c": "white"})
    if len(cur) >= 3 or w["w"][-1] in ".?!,": ch.append(cur); cur = []
if cur: ch.append(cur)
json.dump({"END": round(dur, 2), "ch": ch}, open("tl.json", "w"), ensure_ascii=False); print("END", round(dur, 2), "parça", len(ch))
