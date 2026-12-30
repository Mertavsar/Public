# kurgu.html = ortak 2B yardımcılar (Çıldır bölümündeki eski_film.html) + kurgu.js
E = open('../../2026-12-22-cildir-buz-alti/3d/eski_film.html', encoding='utf-8').read().split('\n'); g = lambda a, b: '\n'.join(E[a - 1:b])
h = g(1, 10).replace('<script type="importmap">{"imports":{"three":"./node_modules/three/build/three.module.js"}}</script>\n', '') + '\n<canvas id="o" width="1080" height="1920"></canvas>\n<script type="module">\nconst W = 1080, H = 1920;\n'
h += g(19, 20) + '\nconst sm = x => { x = clamp(x); return x * x * (3 - 2 * x); };\n' + g(24, 25) + '\nconst ox = document.getElementById("o").getContext("2d");\n' + g(390, 397) + '\n' + g(399, 401) + '\n' + g(404, 416) + '\n' + open('kurgu.js', encoding='utf-8').read() + '\n</script></body></html>\n'
open('kurgu.html', 'w', encoding='utf-8').write(h); print(len(h))
