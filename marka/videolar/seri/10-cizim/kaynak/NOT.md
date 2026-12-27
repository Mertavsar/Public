# Çizim videosu: araç notu

- Araç: github.com/facebookresearch/AnimatedDrawings (kod ve modeller MIT lisanslı). `bul.py` karakteri bulur, `hi.py` net dokuyu, `kare.py` saydam kareleri (`hepsi.sh`), `kagit.py` boş kağıdı üretir; yollar geçici klasöre göre, yeni kurulumda düzeltilir.
- Kurulum: Python 3.8, torch 1.13.1, mmcv-full 1.7.0, mmdet 2.27.0, mmpose 0.29.0 (--no-deps), setuptools<60; modeller v0.0.1 sürümündeki iki .mar dosyası. Görüntü için xvfb-run ve LIBGL_ALWAYS_SOFTWARE=1.
- sketch.metademolab.com sitesinin çıktısı videoda KULLANILMAZ: şartları yalnızca kişisel, ticari olmayan kullanıma izin veriyor. Yükleyen 18 yaşında olmalı ve çizim kendisinin olmalı; "çocuğunun çizimini yükle" denmez.
- Denendi: sarımsak örneği tek fotoğraftan bulundu ve oynadı. Domuzda (tam resim) kuyruğu kol sandı.
- Açıklamada yazılacak: videodaki görüntü aracın bilgisayara kurulan açık sürümüyle yapıldı; site kişisel kullanım içindir.

## Hikaye (dikey 1080x1920)
Çizim kendi ağzından anlatır. Kağıtta donuk durur, yapay zeka uzuvlarını bulur, eli oynar, zıplar, dans eder; domuz başaramaz; sonunda karakter kağıttan yürüyüp çıkar, kağıt boş kalır.

Kahraman: aracın örnek çizimi garlic.png, domuz: char6/image.png. GECICI klasöründe `v/` (kagit, bos, domuz, ek.json, domuz.json) ve `k_*` kareleri olmalı. Müzik: Funkorama. Sesli hâl için: `ortak/yap.sh 10-cizim ses.wav`.
