# Seslendirme metni

Videodaki son hali 30 saniye; aşağıdaki süreler ilk taslağa ait. Sakin, arkadaşına anlatır gibi. Soruyu sor, kısa bekle, cevabı ver.

| Saniye | Söylenen |
|---|---|
| 0-3 | Yapay zekayla böyle bir görüntü için altı soru yeter. |
| 3-5 | Sadece "ev" yazarsan ne olur? |
| 5-9 | Gerisini tahmin eder. Sen tarif et. |
| 9-13 | Nasıl bir ev? Eski, ahşap. |
| 13-17 | Nerede? Deniz kenarında. |
| 17-20 | Ne zaman? Gece. |
| 20-23 | Hava nasıl? Yağmurlu. |
| 23-27 | İçeride kim var? Işığı açık, biri yazı yazıyor. |
| 27-31 | Kamera ne yapsın? Yavaşça yaklaşsın. |
| 31-36 | Altı soru bu. Kaydet, görüntü yaptırırken sırayla cevapla. |

## Düz metin
Yapay zekayla böyle bir görüntü için altı soru yeter.
Sadece "ev" yazarsan ne olur?
Gerisini tahmin eder. Sen tarif et.
Nasıl bir ev? Eski, ahşap.
Nerede? Deniz kenarında.
Ne zaman? Gece.
Hava nasıl? Yağmurlu.
İçeride kim var? Işığı açık, biri yazı yazıyor.
Kamera ne yapsın? Yavaşça yaklaşsın.
Altı soru bu. Kaydet, görüntü yaptırırken sırayla cevapla.

Ses gelince süreler `zaman.json` içinden ayarlanır, video yeniden işlenir.
Üretim: `python3 ses.py ortam.wav` · `node render.js video cikti.mp4 1080 30 [parça] [toplam]`
