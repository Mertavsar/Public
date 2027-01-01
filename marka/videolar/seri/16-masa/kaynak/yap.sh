#!/bin/bash
# Karar Masası dosyasını kurar: three.js ve bütün metinler tek dosyanın içine girer, dışarıdan hiçbir şey çekmez.
set -e; cd "$(dirname "$0")"
ES=${ESBUILD:-/tmp/claude-0/s/864549638012/scratchpad/dort/td/node_modules/@esbuild/linux-x64/bin/esbuild}
NODE_PATH=/home/user/Public/.claude/kit/node_modules "$ES" masa.js --bundle --format=esm --minify --outfile=/tmp/masa.bundle.js --log-level=warning
python3 - <<'P'
import json
t=open('masa.html').read();js=open('/tmp/masa.bundle.js').read().replace('</script','<\\/script')
mt={'masa':open('beyin.txt').read()}
for k in ['hesapci','supheci','musteri','rakip','cesur','hakem']: mt[k]=open(f'uzman/{k}.txt').read()
bl={k:open(f'bilgi/{k}.txt').read().strip() for k in ['hesapci','supheci','musteri','rakip','cesur','hakem']}
g=lambda o: json.dumps(o,ensure_ascii=False).replace('</','<\\/')
t=t.replace('/*UZ*/',g(json.load(open('uzmanlar.json')))).replace('/*MT*/',g(mt)).replace('/*BL*/',g(bl)).replace('/*JS*/',js)
open('../karar-masasi.html','w').write(t);print(len(t.encode()))
P
