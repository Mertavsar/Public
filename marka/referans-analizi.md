# Referans analizi: yapay zekâ içerik markası

Kaynak: kullanıcının gönderdiği iki reel. Videolar Instagram'dan indirildi, saniyede
bir kare (ilk 3 saniye için saniyede 4 kare) çıkarılıp incelendi. Ses seviyesi ölçüldü,
konuşma metni dinlenerek doğrulanmadı.

| | A: "Gerçekçi İstanbul" | B: "5 ücretsiz araç" |
|---|---|---|
| Hesap | @abakagunduz | @ibotoai |
| Link | instagram.com/reel/DhVyqB7ttXJ | instagram.com/reel/DhVgxHCw93X |
| Süre / format | 49,5 sn, 1080x1920, 30 fps | 54,4 sn, 1080x1920, 30 fps |
| Ses yüksekliği | -14,0 LUFS, LRA 1,5 | -14,0 LUFS, LRA 1,1 |
| Beğeni / yorum* | 1238 / 35 | 281 / 538 |

\* 24 Aralık 2026'da, yayından birkaç saat sonra alındı. İzlenme sayısı yok, yalnızca
iki video olduğu için sonuç değil ipucu sayılmalı.

## Ortak formül

1. **Sonuç ilk karede.** Giriş, selamlama, logo yok. A bitmiş manzarayla, B bitmiş balinayla açılıyor.
2. **Yüz yok.** Ekranda konuşan insan yok; dikkati 3D görüntü taşıyor. B'de markayı bir çizgi karakter temsil ediyor.
3. **Araç adı ekranda kalıyor.** İzleyici videoyu not almak için kaydediyor.
4. **Tek fikir, numaralı adımlar.** A: 12 terim. B: 5 araç.
5. **Görüntü, anlatılan şeyin kanıtı.** Anlatılan özellik aynı anda ekranda oluyor.

## A: dönüşüm formatı

- **Hook:** "Claude'dan istediğin / Gerçekçi İstanbul", yaklaşık 2,5. saniyede silme geçişi, "Ama o / Bunu verdi".
- **Gövde:** Tek kesintisiz sahne. Her ~3 saniyede dikey parlak çizgi ekranı süpürüyor ve bir özellik ekleniyor.
- **Yazı:** Sol üstte iki satır. Üstte ince sebep ("Denizin dalgalanması için"), altta kalın terim ("Normal Map"). Beyaz, hafif gölgeli.
- **Tutunma:** Sağda sürekli değişen sayaç (Ayasofya'ya mesafe ve hız).
- **Yerellik:** Boğaz, Kız Kulesi, Türk bayrağı.
- **Final:** Eski ve yeni görüntü yan yana gelir gibi art arda; "12 kelime sonra, bambaşka bir görüntü".
- **Çağrı:** Ekranda yok.

## B: araç listesi formatı

- **Hook:** "gerçek 3D tasarımcı" + parçalardan oluşan balina, 3. saniyede "5 ücretsiz araç".
- **Gövde:** Araç başına yaklaşık 6-8 saniye. Her araca kendi sahnesi ve zemin rengi.
- **Yazı:** Kalın, yuvarlak, kalınlığı olan 3D harfler. Krem beyazı + sarı vurgu, harf harf düşerek geliyor.
- **Renk:** Turuncu ana zemin, krem paneller, sarı vurgu, finalde turkuaz deniz.
- **Tekrar eden öğe:** Claude sohbet penceresi. "Bunu yazdım, bu çıktı" hissini veriyor.
- **Final:** Çizgi karakter balinanın üstünde, "yoruma SAHNE yaz". Karşılığında DM'den hazır ajan.

## Bizim için sonuç

- **B formatı müşteri/liste toplar:** yorum isteyen çağrı, beğeninin iki katı yorum getirmiş.
- **A formatı beğeni ve paylaşım toplar:** çağrısız, tamamen görüntü gücü.
- Öneri: haftada bu iki formatı dönüşümlü kullanmak.
- Kopyalanmayacaklar: turuncu palet, balina, çizgi karakterin görünümü, metinler. Formül alınır, kimlik bize ait olur.

## Netleşmesi gereken kararlar

- [ ] Marka adı ve kullanıcı adı ("Mertile AI" örnek olarak söylendi, kesin değil)
- [ ] Yüz, yalnızca animasyon ya da çizgi karakter
- [ ] Kendi sesi ya da yapay zekâ sesi
- [ ] Hedef: ajansa müşteri, ürün/eğitim satışı ya da önce takipçi
- [ ] Haftalık video sayısı

---

# Asıl hedef format: "3 adımda nasıl yaparsın" rehberi

25 Aralık 2026. Kullanıcının "tam olarak bu tarz bir kanal istiyorum" dediği video. Dosya olarak
yüklendi; saniyede bir kare çıkarıldı, ses yazıya döküldü (whisper-small, yazım hataları olabilir).

59,2 sn · 720x1280 · -14,1 LUFS · yaklaşık 21 kesme · yaklaşık 130 kelime.

## Konu
"Yapay zekâyla tek başına stüdyo kalitesinde oyun nasıl çıkarırsın?" Belirli bir kişiye
(oyun yapmak isteyen) belirli bir söz veriyor ve onu araçlara yönlendiriyor.

## Saniye saniye
| Saniye | Ne oluyor | İşlevi |
|---|---|---|
| 0-3 | Aynı zindan sahnesi: "Önce" düz, silme geçişiyle "Sonra" ışıklı. Yazı: STÜDYO KALİTESİ | Kanıt önce gelir |
| 3-5 | Maskot düşünür. "Üçüncüyü bilmeyen herkesin oyunu amatör kalıyor." | Açık döngü: izleyen 3. adımı bekler |
| 5-11 | Adım 1: Unity MCP kur. Editör ekranı, "BAĞLAN" → "BAĞLI", sahne kendi dizilir | Adım + canlı gösterim |
| 11-28 | Adım 2: Ajana skill ver. Önce sorun ("skillsiz hep aynı oyun", gri kutular), sonra 4 skill, her biri ~3 sn ve kendi önce/sonra gösterimiyle | Araç adları ekranda kalır |
| 28-51 | Adım 3 (en önemlisi): "gerçekçi yap" deme, 7 kelime yaz. Her kelime ~2,5 sn, aynı sahnede canlı uygulanır | Videonun en güçlü kısmı sona saklanmış |
| 51-55 | Özet kartı: KAYDET · UYGULA, üç adımın listesi | Ekran görüntüsü ve kaydetme sebebi |
| 55-59 | SIRA SENDE. Maskot izleyeni gösterir. "Videoyu kaydet, sıradaki oyununda uygula." | Çağrı yorum değil, kaydetme |

## Ekranda hiç değişmeyenler (şablon)
- **Üstte ilerleme çubuğu**, üç bölüm adıyla: "1 Bağla · 2 Skill · 3 Yedi kelime".
- **Sol üstte küçük etiket**: nerede olduğumuzu söyler ("Skill 2/4 · Ses", "5/7 · Unity URP").
- **Büyük sarı başlık**: o anki aracın ya da terimin adı.
- **Altta hap şeklinde altyazı**, iki üç kelimelik parçalarla, sesle birlikte.
- **Maskot**: kasklı çizgi karakter. İşaret eder, düşünür, büyüteçle bakar, kulaklık takar. Yüz göstermeden kanala yüz verir.
- **İki zemin**: anlatım anlarında sıcak, çizim tarzı oda; gösterim anlarında koyu 3D sahne ya da ekran.
- Tek vurgu rengi: sarı.

## Neden çalışıyor
1. Söz net ve kişiye özel: "tek başına", "stüdyo kalitesinde".
2. Önce sonuç gösteriliyor, sonra yol.
3. "Üçüncüyü bilmeyen..." cümlesi izleyeni sona kadar tutuyor.
4. Söylenen her şey aynı anda ekranda oluyor; boş laf yok.
5. Araçların adı veriliyor ve "hepsi ücretsiz" deniyor: izleyen yönlendirilmiş oluyor.
6. Sonda özet kartı var: kaydetmek için sebep.

## Bizim kanala uyarlama
- Seri kalıbı: **"Yapay zekâyla tek başına X nasıl yaparsın?"** Her video 3 adım, 3. adım en güçlüsü.
- Kopyalanmayacaklar: kasklı karakter, zindan sahnesi, metinler. Kendi maskotumuz ve rengimiz olacak.
- Şablon (ilerleme çubuğu, etiket, başlık, altyazı, özet kartı) bir kez kodla kurulur, her videoda kullanılır.
- Videoda adı geçen her araç önce denenir.

---

# 5. örnek: "Paralı aracın bedava alternatifi" (VoiceStudio videosu)

25 Aralık 2026. Kullanıcı "çok izlenme almış, buna benzer nasıl oluyor anla" diyerek yükledi.
52,5 sn · 720x1280 · -14,3 LUFS. Kareler ve ses dökümü incelendi. Videodaki iddialar doğrulanmadı.

## Saniye saniye
| Saniye | Söylenen | Ekranda | İşlevi |
|---|---|---|---|
| 0-4 | "Bu videodaki sesim ElevenLabs değil. Bedava, kendi bilgisayarımda ürettim." | "ElevenLabs" yazısının üstü çizilir | Video kendi kanıtı; bilinen paralı araç yalanlanır |
| 5-10 | "Adı VoiceStudio. GitHub'da 82.000 yıldız almış..." | Logo, yıldız sayacı 82.404'e kadar sayar | Araç adı + sosyal kanıt |
| 11-14 | "ElevenLabs'in yaptığı neredeyse her şeyi bedava yapıyor." | Karşılaştırma tablosu, fiyat satırında $0 | Tek bakışta kıyas |
| 15-30 | Beş özellik: 10 sn ses yeter, 646 dil ("Türkçe de var"), dublaj, sesli kitap, ses tasarla | Her özelliğe ~3-4 sn'lik kendi gösterimi | Her cümlenin görüntüsü var |
| 31-36 | "Her şey kendi bilgisayarında çalışıyor. Sesin hiçbir sunucuya gitmiyor." | Bilgisayar, kilit, üstü çizilen bulut | Gizlilik faydası |
| 37-40 | "Kurulum mu? Claude Code'a tek cümle yapıştırıyorsun." | Terminalde cümle yazılır | "Zor olur" itirazını kapatır |
| 41-45 | "Sadece kendi sesini ya da izin aldığın sesleri klonla." | Sarı uyarı kartı | Sorumluluk, güven |
| 46-52 | "Kurulum cümlesini açıklamaya bırakıyorum. Kaydet." | "Kurulum cümlesi 👇 açıklamada" | Çağrı: açıklama + kaydet |

## Şablon
- **Alt üçte birde küçük çerçevede konuşan avatar** (etikette "Görüntü: HeyGen avatar"), üstte hareketli grafik.
- **Üstte dürüstlük etiketi:** "Ses: VoiceStudio · Görüntü: HeyGen avatar"; 21. saniyede kırmızıya döner: "Bu saniyeden sonraki ses VoiceStudio değildir".
- Altyazı kelime kelime, vurgulu kelime sarı. Koyu mor zemin, pembe vurgu.

## Beş örneğin ortak formülü
1. **Konu bir haberdir:** yeni, ücretsiz ya da açık kaynak bir yapay zekâ aracı veya yöntemi. Kaynak çoğunlukla GitHub.
2. **Giriş "yerine geçen" kalıbıdır:** "paralı/zor X'e gerek yok, bedava/kolay Y var" (ig-reel formül 4 ve 20).
3. **Video kendi kanıtıdır:** anlatılan şeyle yapılmıştır ve bu ilk saniyede söylenir.
4. **Araç adı ve rakam ekrandadır:** yıldız sayısı, fiyat, dil sayısı.
5. **Her cümlenin kendi görüntüsü vardır;** ekran 2-4 saniyede bir değişir.
6. **İtiraz videoda cevaplanır:** "kurulum zor mu", "Türkçe var mı".
7. **Son: kaydet ya da yoruma kelime yaz;** kurulum cümlesi açıklamada ya da DM'de.

## Bizim için sonuç
- Konu motoru: GitHub'da yükselen ücretsiz yapay zekâ araçları ve skiller. Bunu `gh` aramasıyla her gün tarayabiliyoruz.
- Her video: bir araç, bir söz, 3-5 gösterim, kurulum cümlesi.
- Videoda anlatılan araç önce burada kurulup denenir; sayılar (yıldız vb.) yayın günü yeniden okunur.
- Yapay ses ve görüntü etiketle açıkça belirtilir.

---

# 6. örnek: "Claude'a kurman gereken 5 eklenti"

26 Aralık 2026. Kullanıcı "bu tarz içerikler istiyorum" diyerek yükledi. 50,3 sn · 720x1280.
Kareler ve ses dökümü incelendi (dökümün araç başı son cümleleri eksik). Videodaki iddialar doğrulanmadı.

| Saniye | Ne oluyor | İşlevi |
|---|---|---|
| 0-4 | "Claude'a kurman gereken 5 araç var, gel anlatayım." Claude simgesi çevresinde 5 soru işareti, yıldız sayacı, sonra gerçek simgeler | Sayı + araç adı + merak |
| 4-15 | Antialgorithm: önce birbirinin aynısı 6 afiş, sonra birbirinden farklı afişler | Sorun, sonra çözüm |
| 15-26 | Visualize: jet motoru fotoğrafı ortadan kesilir, içi görünür | Videonun en şaşırtan anı |
| 26-31 | Scrolltide: kaydırdıkça oynayan siteler | Kısa gösterim |
| 31-39 | Claude Shorts: hikâye → çizgi film, seslendirme, altyazı | Etiketlerle fayda |
| 39-47 | Sprite Stacking: piksel çizim her açıdan döner | Kullanım yeri söylenir |
| 47-50 | "Böyle Claude tüyoları için takip et" | Tek çağrı |

- **Şablon:** arkada bulanık kod, yırtık kâğıt başlık, altta kelime kelime altyazı, maddeler arasında tik atılan liste.
- **Asıl değer:** her cümlede aracın gerçek çıktısı görünüyor. Süs değil, kanıt.
- **Seri:** "bölüm 3" etiketi. Tutan kalıp tekrarlanıyor.
- **Kopyalanmayacaklar:** kâğıt başlık, bulanık kod zemini, metin, film kareleri (telifli).
