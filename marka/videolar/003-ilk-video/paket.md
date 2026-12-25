# İlk video · Bu videoda kamera yok

25 Aralık 2026. `ig-reel` skilliyle yazıldı (formül 20 "İzin" + 11 "Numaralı, biri öne çıkan").
Süre: `beats.py` ölçümüyle yaklaşık 36 sn, 17 vuruş.

**Fikir:** Kanalın verdiği sözü tek videoda gösterir: yapay zekayla tek başına video yapılır.
Kanıtı videonun kendisidir. Sonraki 7 günün serisi bu videodaki üç adımı tek tek açar.

## Giriş seçenekleri
| Formül | Söylenen | Ekran yazısı |
|---|---|---|
| ★ İzin (20) | Bu videoda kamera yok, mikrofon yok. Üç adımda yapay zekaya yaptırdım. | KAMERA YOK · 3 ADIM |
| Numaralı (11) | Yapay zekayla video yapmanın 3 adımı var. Üçüncüyü atlayan yapay duruyor. | 3. ADIMI ATLAMA |
| Yanlış yol, doğru yol (7) | Video çekemiyorsan sorun sende değil. Kameraya ihtiyacın yok. | KAMERAYA GEREK YOK |

`hookscore.py` üçüne de 38-40 (ZAYIF) verdi. Araç İngilizce kelimelere göre puanlıyor,
Türkçe cümlede "risk" kelimelerini tanımıyor; bu puan karar için kullanılmadı.

## Metin
| Saniye | Söylenen | Ekranda | Ekran yazısı |
|---|---|---|---|
| 0,0 | Bu videoda kamera yok, mikrofon yok. | Bitmiş, gerçekçi bir sahne; üstü çizilen kamera | KAMERA YOK |
| 2,2 | Üç adımda yapay zekaya yaptırdım. | Sahne tel kafese döner | 3 ADIM |
| 4,5 | Üçüncüyü atlayanın videosu yapay duruyor. | Maskot düşünür | 3. ADIM KRİTİK |
| 8,0 | Bir: metin. | İlerleme çubuğu 1 | 1 · METİN |
| 8,7 | Yapay zekaya konunu söyle. Otuz saniyelik, konuşur gibi bir metin iste. | Sohbet penceresi, metin satır satır yazılır | KONUŞUR GİBİ |
| 13,4 | İki: ses. | İlerleme çubuğu 2 | 2 · SES |
| 14,2 | Metni Piper'a ver. Ücretsiz, açık kaynak, Türkçe konuşuyor. | Metin ses dalgasına dönüşür | PIPER |
| 17,4 | Şu an duyduğun ses öyle yapıldı. | Ses dalgası konuşmayla oynar | BU SES YAPAY |
| 20,4 | Üç, en önemlisi: görüntü. | İlerleme çubuğu 3 | 3 · GÖRÜNTÜ |
| 22,2 | "Güzel bir video yap" deme. | Yazının üstü çizilir | "GÜZEL YAP" ✕ |
| 24,4 | Her cümlede ekranda ne olacağını tek tek yaz. | Bu tablo ekranda belirir | CÜMLE CÜMLE |
| 28,0 | Ekran iki saniyede bir değişsin. | Hızlı dört kesme | 2 SANİYE |
| 30,6 | Metin, ses, görüntü. Hepsi bu. | Özet kartı | KAYDET · UYGULA |
| 33,1 | Kaydet, ilk videonu yaparken aç. | Kaydet simgesi | |
| 34,9 | Kamera yok, bahane de yok. | Maskot izleyeni gösterir | SIRA SENDE |

## Açık kalanlar
- `{{denenmiş ücretsiz ses aracı}}`: adını ancak denedikten sonra yazarız. Taslak seste kullandığım
  Piper açık kaynak ama telefonda kolay değil; izleyene uygun bir araç denenmeli.
- "Yapay zekaya yaptırdım" cümlesi doğru kalmalı: metin, ses ve görüntü gerçekten böyle üretilecek.
- Maskot henüz yok.
- Kullanıcının ses profili (`voice.md`) yok; kanalın eski videosu olmadığı için örnek videoların sade, kısa cümleli dili esas alındı.

## Taslak video (25 Aralık 2026)
`ilk-video.mp4` · 32,6 sn · 1080x1920 · ses: Piper "fahrettin" · görüntü: `sahne.html` (kod) + 001'deki çay sahnesi.
Ses aracı olarak Piper yazıldı çünkü bu videonun sesi gerçekten onunla üretildi. Piper bilgisayarda komutla çalışır; telefonda kolay değildir.
Yeniden üretmek için: `python3 ses.py <model klasörü> fahrettin <çıktı>`, sonra `node render.js video cikti.mp4 1080 30`.
Maskot yok. Yıldız sayısı (11.354) 25 Aralık'ta GitHub'dan okundu; yayın günü yeniden bakılmalı.
