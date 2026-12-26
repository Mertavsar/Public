# Seri nasıl üretiliyor

`metin.txt` -> `ortak/zaman.py` (kelime zamanları) -> `sahne.html` (her video kendi sahnesi) -> `ortak/yap.sh` (kare, ses efekti, müzik, mp4).

Ses gelince: `GECICI=<görüntü klasörü> MUZIK_KLASOR=<müzik klasörü> ortak/yap.sh 1-batirt ses.wav`.
Betik metindeki noktalama ile sesteki durakları eşler; ses metinden saparsa önce `metin.txt` düzeltilir.
Gerekli: repo kökündeki `.claude/kit` (three, playwright, gsap), ffmpeg, numpy.

Görüntüler repoda durmaz: martı oyunu ve pastane siteleri `kaynak/` altındaki HTML'lerden kaydedilir,
fotoğraflar Pexels 617278 (kedi) ve 2042109 (Galata Kulesi), 180 px'e küçültülüp Real-ESRGAN x4plus ile büyütüldü.
7. videonun klipleri `../005-bes-animasyon/klip`. Müzikler: Kevin MacLeod, incompetech.com, CC BY 4.0.
Ses dosyası ve bitmiş video repoya konmaz.
