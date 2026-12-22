# Işık ağı: dalgalı yüzeyden kırılan ışınların tabana düşüşü (foton saçma), döşenebilir ve döngüsel 48 kare
import numpy as np, sys, os
from scipy.ndimage import gaussian_filter
import bpy
os.makedirs('tex/c', exist_ok=True); R = np.random.default_rng(3); n = 1536; o = 512; NF = 48
g = (np.arange(n) + .5) / n; X, Y = np.meshgrid(g, g, indexing='ij'); W = []
for _ in range(26):
    kx, ky = R.integers(-6, 7, 2); k = np.hypot(kx, ky)
    if k < 1.5: continue
    W.append((kx, ky, R.uniform(.5, 1) / k ** 1.75, R.uniform(0, 6.28), R.choice([-2, -1, 1, 2]) if k < 5 else R.choice([-3, -2, 2, 3])))
for f in range(NF):
    gx = gy = 0
    for kx, ky, a, p, w in W:
        c = np.cos(2 * np.pi * (kx * X + ky * Y + w * f / NF) + p) * a; gx = gx + kx * c; gy = gy + ky * c
    D = .030; x = ((X + gx * D) % 1 * o).astype(int).ravel() % o; y = ((Y + gy * D) % 1 * o).astype(int).ravel() % o
    h = np.bincount(x * o + y, minlength=o * o).reshape(o, o) / (n / o) ** 2; h = gaussian_filter(h, .9, mode='wrap'); h = np.clip(h - .55, 0, 6) / 6
    im = bpy.data.images.new('c', o, o, float_buffer=False); im.colorspace_settings.name = 'Non-Color'; px = np.ones((o, o, 4), np.float32); px[..., :3] = h[..., None]; im.pixels.foreach_set(px.ravel()); im.filepath_raw = f'tex/c/c_{f:02d}.png'; im.file_format = 'PNG'; im.save(); bpy.data.images.remove(im)
print('caustic ok', h.max(), h.mean())
