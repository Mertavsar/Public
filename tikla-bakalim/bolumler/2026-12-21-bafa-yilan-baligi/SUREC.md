# Bafa'nın yılan balığı — süreç kaydı (21 Aralık 2026)

Bu dosya, bölümün bu sohbette nasıl üretildiğini baştan sona anlatır; ana oturum videoyu yeniden yaparken buradan okur.

## 1. Sabah önerilen 5 konu ve seçim
Zamanlanmış görev (gunluk-3d.md A bölümü) şu beş konuyu önerdi:
1. ★ **Boğaz iki yöne akıyor + orkoz** — "İstanbul Boğazı'nda deniz aynı anda iki yöne akıyor. Ama lodos esince her şey tersine dönüyor." Sektör: Boğaz turu/tekne elektroniği, olta, turizm. Kaynak: TOS Oceanography (Marsigli 1681), Korfmann & Neumann 1985, orkoz haberleri.
2. **Kalkanın gözü kafasının üstünden geçiyor** — kış kalkan sezonu, başkalaşım. Sektör: restoran, kalkan yetiştiricisi, ağ-olta. Kaynak: Communications Biology 2024, TÜBİTAK Bilim Çocuk.
3. **Bafa'nın yılan balığı okyanustan geliyor** — "Yedi bin kilometre öteden geliyor. Ama yumurtladığını kimse görmedi." Sektör: ihracatçı, Bafa/Köyceğiz turizm. Kaynak: Scientific Reports 2022, Bafa kota haberleri.
4. **Kimsenin yemediği salyangoz, milyon dolar** — Karadeniz deniz salyangozu, Güney Kore'ye ihracat. Sektör: işleme-ihracat, kooperatif, dalış. Kaynak: AA/Foreks 22.10.2026, SUMAE.
5. **Ahtapot çömleğe kendi giriyor** — Ege'de yemsiz çömlekle ahtapot avı. Sektör: meze restoranı, dalış, tuzak malzemesi. Kaynak: Ankara Üniv. Açık Ders, Ege Üniv. SAUM.

Kullanıcı **"3"** yazdı → Bafa'nın yılan balığı.

## 2. Kullanıcının bu sohbetteki bütün istek ve eleştirileri (kelimesi kelimesine, sırayla)
1. "3"
2. "çizimler çok kötü kaliteli değil dalyan videosu gibi kaliteli çizim olsun renkler desenler 3d olsun renklern birbirine karışmasın her kare tam kadraja sığsın"
3. (ElevenLabs ses dosyasıyla) "ses te geldi"
4. (gece sahnesi karesiyle) "BURA NE"
5. (derin okyanus karesiyle) "BURA NİYEBÖYLE UZAY BOŞLUĞU GİBİ"
6. "çizimi daha prof hale getirebilir misin girişi mesela"
7. (YUMURTA etiketli kareyle) "şu tarz gereksiz şeyeler yazma ya buraya"
8. "gerçekten neden tüm video bu dalyan videosu kalitesinde olmadı"
9. "dalyanında aynısı olmasın. birbirini tekrarlamasın sahneler"
10. "balığın o yaprak halini gerçeğe yakın yap"
11. "bunun için etkili bizim formatta prompt yaz"
12. "Bu bölümde yaptığın her şeyi claude/viral-video-editing-n4kvkh dalına commit ve push et. Ana oturum videoyu yeniden yapacak ve bütün süreci oradan görmesi gerekiyor. (…) Push bitince bölüm klasörünün adını ve son commit'i yaz."

### Her eleştiriye ne yapıldı
- (2) Dünya sıfırdan yeniden kuruldu: dalyan su şaderi, kumlu taban + kostik, deniz çayırı, taban gölgeleri, düzgün normalli balık şaderi (sırt-karın geçişi, desen, yan çizgi), kadrajlar genişletildi.
- (3) `ses/vo.mp3` → `sentalign.py` → `ses/captions.json` → `3d/tl_yap.py` → `3d/tl.json`. Sahne başlangıçları tl.json'daki kelimelere bağlı (`AT("Burası")`), ses değişince kayar.
- (4) Gece sahnesi: yüksek açı, göl + kanal tam kadrajda, ay/yıldız, yüzeye yakın görünür gümüş balıklar.
- (5) Derin okyanus: gradyan kubbe (üstten ışık), ışık demetleri, plankton (deniz karı), lacivert sis.
- (6) Giriş: yükseklik haritalı arazi (çayır → kuru ot → kaya), kıyı kumu, sazlık, ağaçlar, kayalar; suya gökyüzü yansıması ve güneş parıltısı; hava pusu; gerçek gölgeler; kuşlar.
- (7) Anlatımı tekrar eden etiketler (YUMURTA, LARVA, KIYI, SARI EVRE, GÖZLER BÜYÜR, GECE, AYLARCA…) kaldırıldı; yalnız yer adları, harita etiketleri ve PİNTER kaldı. dersler.md'ye ders yazıldı.
- (8) Dürüst cevap: ilk taslak dalyan dünyası kopyalanmadan hızlı kuruldu, sonra yama yapıldı; tüm sahneler yeni dünyaya taşındı.
- (9) Sır/gümüş/göz/mide dört ayrı açı; "bir iki yıl" haritadan çıkıp açık denizde gün dönüşü; beğen sahnesi tekne yanı alçak takip; "kimse görmedi" derinden yüzeye bakış; Sargasso su altına sarkan yosun ve plankton.
- (10) Larva şaderi: saydam söğüt yaprağı, W biçimli kas şeritleri, bağırsak ve omurga çizgisi, küçük baş, siyah göz, kenar parlaması.
- (11) Kapak promptu yazıldı (aşağıda §7).

## 3. Sahne listesi (son render; süreler tl.json'dan)
| # | Başlangıç (sn) | Sahne | Cümle | Ekranda ne var |
|---|---|---|---|---|
| 1 | 0.00 | hook | Bafa Gölü'ndeki yılan balığı yedi bin kilometre öteden, okyanusun ortasından geliyor. | Akşam ışığında Bafa Gölü; su altında dolaşan sarı yılan balıkları, tekne, sazlık, Beşparmak tepeleri, kuşlar; BAFA GÖLÜ etiketi |
| 2 | 5.15 | secret | Ama asıl sır, geri dönüş yolunda. | Göl altı: gümüş balık batıya (nehre) yönelir, sarı ok; önde deniz çayırı |
| 3 | 8.21 | rewind | Baştan anlatayım. | Geri sarma efekti (VHS yırtılma, ◀◀ GERİ SAR), kamera göğe yükselir, harita belirir (BAFA GÖLÜ → AKDENİZ → ATLANTİK) |
| 4 | 9.47 | cta | Videolarımızı paylaşarak ve abone olarak bize destek verebilirsiniz. | Harita Bafa'dan Atlantik'e açılır; paylaş/abone kartı, imleç tıkları |
| 5 | 13.58 | sargasso | Burası Sargasso Denizi. | Harita Sargasso'ya yaklaşır; kesikli sarı elips, SARGASSO DENİZİ etiketi |
| 6 | 15.28 | atlantik | Atlantik'in tam ortası. | 3D açık deniz yüzeyi, yüzen sargassum yosun adacıkları, geniş açı |
| 7 | 17.07 | yumurta | Yılan balığı burada yumurtadan çıkıyor. | Su altı, yüzeyden sarkan yosunlar; yumurtalar belirir, larvalar çıkar |
| 8 | 19.36 | benzemiyor | Ama doğduğunda yılana hiç benzemiyor. | Tek larva (leptocephalus) orta planda, yandan |
| 9 | 21.96 | yaprak | Yaprak gibi yassı, cam gibi saydam bir larva. | Alttan yukarı: larva yüzey ve yosun siluetine karşı döner |
| 10 | 25.14 | soru1 | Peki bu küçücük yaprak Türkiye'ye nasıl geliyor? | Harita Atlantik+Avrupa, büyük ? |
| 11 | 28.20 | akinti | Kendi yüzmüyor, akıntıya biniyor. | Su altı: larva sürüsü akıntı çizgileriyle sürüklenir, beyaz ok |
| 12 | 30.48 | gulf | Gulf Stream onu Avrupa kıyılarına taşıyor. | Harita: Sargasso'dan Avrupa'ya sarı rota oku çizilir, GULF STREAM |
| 13 | 33.15 | yil | Yolculuk bir iki yıl sürüyor. | Açık deniz yüzeyi, gün doğumu→batımı (gök ve güneş döner) |
| 14 | 34.98 | kiyi | Kıyıya varınca şekli değişiyor. | Kıyı su altı (kum + çayır): larva küçülür, cam yılan balığı belirir |
| 15 | 36.97 | cam | Artık parmak boyunda, saydam bir yılan balığı. | Cam yılan balığı sürüsü yandan |
| 16 | 39.91 | cebelitarik | Cebelitarık'tan Akdeniz'e geçiyor. | Harita: rota Cebelitarık'tan Akdeniz'e uzar |
| 17 | 42.11 | menderes | Büyük Menderes'ten yukarı yüzüp Bafa Gölü'ne ulaşıyor. | Harita Ege'ye zoom: Türkiye bej, Bafa gölü, BÜYÜK MENDERES ve BAFA GÖLÜ etiketi, kırmızı iğne |
| 18 | 45.28 | sari | Gölde rengi sarıya dönüyor ve yıllarca burada büyüyor. | Göl altı alçak ön açı: kahraman balık camdan sarıya döner ve büyür; sürü arkada |
| 19 | 48.67 | zeki | Asıl ilginç kısım şimdi geliyor. | Göl havadan: tekne açılır, balıklar su altında, tepeler |
| 20 | 50.74 | begen | Buraya kadar işine yaradıysa bir beğen bırak. | Tekne yanı alçak takip; kalp kartı ve kalp patlaması |
| 21 | 53.26 | balikci | Bafalı balıkçılar onu pinterle tutuyor. | Tekneden pinter suya iner (halkalar, kırmızı şamandıra), PİNTER etiketi |
| 22 | 55.86 | pinter | Pinter, dibe bırakılan silindir bir ağ kafes. | Göl altı: pinter yakın, halkalar, çapraz ağ ipleri, huniler; PİNTER |
| 23 | 58.81 | huni | Balık huniden içeri giriyor, geri çıkamıyor. | Balık huniye girer (yavaş), beyaz ok |
| 24 | 61.53 | kota | Av kotayla yapılıyor, balık canlı olarak Güney Kore'ye gidiyor. | Harita Bafa'dan Asya'ya açılır, kırmızı ok Güney Kore'ye, GÜNEY KORE |
| 25 | 65.37 | soru2 | Peki tutulmayanlar ne oluyor? | Yüzey altından aşağı bakış: sürü; büyük ? |
| 26 | 67.62 | sir | İşte sır burada. | Dipten yukarı: sarı balık parlak yüzeye karşı, akşam ışığı |
| 27 | 69.00 | gumus | Sonbaharda balık gümüş rengine dönüyor. | Yan profil, temiz kum: renk sarıdan gümüşe döner |
| 28 | 71.35 | goz | Gözleri büyüyor. | Ön yakın plan: baş ve göz büyür |
| 29 | 72.53 | mide | Midesi küçülüyor, artık yemiyor. | Yüzey altından aşağı: gümüş balık yem tanelerinin arasından geçer, yemez |
| 30 | 74.85 | gece | Karanlık bir gece nehre iniyor ve yedi bin kilometreyi geri yüzüyor. | Gece havadan: ay, yıldızlar, gümüş balıklar gölden kanala çıkar; sonda gece haritası ve geri rota |
| 31 | 81.10 | aylarca | Hiç yemeden, aylarca. | Derin okyanus: gümüş balık, ışık demetleri, plankton, yukarıdan gelen aydınlık |
| 32 | 82.46 | olum | Doğduğu yere varıyor, yumurtluyor ve orada ölüyor. | Derin: yumurtalar belirir, balık solar |
| 33 | 85.47 | uydu | Bu yolculuk uydu takibiyle ancak iki bin yirmi ikide görüldü. | Gece haritası: Azorlar'dan Sargasso'ya nokta izi, uydu, UYDU TAKİBİ · 2022 |
| 34 | 90.06 | kimse | Ama yumurtladığı anı bugüne kadar kimse görmedi. | Derinden yüzeye bakış, sarı ? |
| 35 | 93.45 | yorum | Sen yılan balığı yedin mi? Yorumlara yaz. | Hook karesine dönüş, yorum balonu |
| 36 | 96.33 | logo | Merak ettiysen, tıkla bakalım. | Hook karesi, logo kartı |
| 37 | 97.50 | son | (Çünkü bugün hâlâ, — seste yok) | Hook karesi; son kare = ilk kare (döngü) |

Video süresi 97,80 sn; 1080×1920, 30 fps. Her sahnenin bir karesi: `kontak.jpg`.

## 4. Sesler ve kaynakları
- Seslendirme: kullanıcıdan (ElevenLabs v3, Tarık Ali, "Clear, Balanced and Warm", s50 sim75 v4) → `ses/vo.mp3` (97,8 sn).
- Müzik: "Memories of a sweet summer (loop)" — Freesound CC0, cdn.freesound.org/previews/826/826622_13504080-hq.mp3 (0,16; geri sarmada 0,05; sidechain).
- Göl kıyısı: "Water lapping on lake Pukaki" — Freesound CC0 previews/528/528067_3713344 (yüzey sahnelerinde 0,22; gece 0,10).
- Su altı: "Underwater Ambience" — Freesound CC0 previews/504/504641_9395330 (su altı sahnelerinde 0,35).
- Geri sarma: "Fast Rewind" — Freesound CC0 previews/878/878724_15176424 (−11 dB, 1,05 sn, 8,21 sn'de).
- Sıçrama: "Fish Splashing Release 1" — Freesound CC0 previews/507/507094_8682843 (pinter suya, 54,36 sn).
- Tık: "UI Pack — Generative Sound by Glorb" — Freesound CC0 previews/855/855481_15636277 (paylaş 10,72; abone 11,57; beğen 51,64).
- Miks: `3d/mix.sh -11dB` → mix.wav (commit edilmez), loudnorm I=−14; ölçülen **−14,6 LUFS**.
- Dosyalar `tikla-bakalim/3d-kit/sfx/` altında (kur.sh bağlar).

## 5. Doğrulanamayan bilgiler ve varsayımlar
- "Yedi bin kilometre": haber rakamı (GZT/Posta/AA); bilimsel aralık 5.000–10.000 km (Wright vd. 2022).
- Larva yolculuğu "bir iki yıl": bilimsel kaynak ~1 yıl, Türk haberleri 3 yıl; tahmini.
- 2022 uydu takibi makalesi "muhtemel üreme alanı" der; yumurtlama hâlâ görülmedi (metin bununla uyumlu).
- Pinterin huni/odacık düzeni görselle doğrulanmadı → sahnede temsili.
- Yumurtalar ve larva çıkışı yüzeye yakın sargassum altında gösterildi; gerçekte yumurtlama derinde (görsel tercih).
- Göç süresi "aylarca": tek kaynak 6 ay (UTMSI).
- Gece göçü: kaynaklar "gece, ayın karanlık evresi" der; sahnede ay var (görsel tercih, bilgi iddiası değil).
- Tür koruma / kota tartışması / "nesli tükeniyor" tarafsızlık kuralı gereği metinde yok.
- Metnin son cümlesi "Çünkü bugün hâlâ," ses kaydında yok; video hook karesine dönerek kapanıyor ama sesli döngü yok.

## 6. Benim gördüğüm zayıf noktalar
- Videoyu izleyemiyorum; yalnız kare ve ses seviyesi ölçtüm. Harita ↔ 3D geçişlerinde ara kareler kontrol edilmedi.
- Göz yakın planı (71,35 sn) hâlâ gövdenin bir kısmını kadraj dışında bırakıyor.
- Hook'ta su altı çayırı yüzeyden görünüyor; sığ göl hissi veriyor ama dağınık durabilir.
- "Bir iki yıl" sahnesi (33,15 sn) boş deniz yüzeyi; gün dönüşü dışında olay yok.
- Gece sahnesinde balıklar küçük ve koyu; kanal şeridi ince.
- Kota sahnesi (61,53) Bafa'dan Asya'ya zoom sırasında ~1,5 sn düz yeşil kara geçiyor.
- Harita kara rengi (yeşil) ile Türkiye vurgusu (bej) farklı; bilinçli ama tutarlılık tartışılabilir.
- Tekne ve balıkçı basit (kutu gövde + silindir adam); dalyan bölümüyle aynı seviyede.
- Dünya haritası Natural Earth 110m, Ege kıyısı kaba; Bafa gölü elle çizilmiş elips.
- Push bu oturumdan yapılamadı (git proxy 403, repo oturum kaynaklarında değil); commitler patch olarak kullanıcıya gönderildi.

## 7. Teslim metinleri
- Başlık: "Bafa'nın yılan balığı okyanustan geliyor"
- Kapak promptu (yarı su üstü / yarı su altı, yazısız): Vertical 9:16 photorealistic split-level shot, half above / half below the waterline. Upper half: Lake Bafa in Turkey at golden dusk, calm water, reed beds along the shore, rocky Latmos (Beşparmak) hills in the distance, a small blue wooden fishing boat with a single fisherman hauling a rope, soft warm haze, large empty sky at the top for a title. Lower half underwater: one large European eel (Anguilla anguilla), olive-yellow back and pale belly, swimming toward a long cylindrical fyke net trap with hoops and a funnel entrance, sandy lake bottom, sparse seagrass, sun rays, slight sediment particles, clear water. Eel fully visible, mid-frame, sharp focus. Cinematic, high detail, natural colors, no text, no labels, no arrows, no watermark.
- Kapak yazısı (seri_kapak.mjs, sağ yasla, alt cümle yok, logo sağ altta): etiket "OKYANUSUN ORTASINDAN GELİYOR", başlık "Bafa'nın yılan balığı".
- Anket: "Yılan balığı yedin mi? A) Evet, severim B) Denedim, sevmedim C) Hiç yemedim D) Bafa'da yedim"

## 8. Yeniden üretim
```
bash tikla-bakalim/3d-kit/kur.sh tikla-bakalim/bolumler/2026-12-21-bafa-yilan-baligi/3d
cd tikla-bakalim/bolumler/2026-12-21-bafa-yilan-baligi/3d
python3 tl_yap.py ../ses/captions.json ../ses/vo.mp3      # tl.json
node sc.cjs                                               # sahne başlangıçları
node cap.cjs at 2.8,6.8,… k/                              # kontrol kareleri
node cap.cjs frames 0 2934 fr/                            # 4 parça paralel ~5 dk
bash mix.sh -11dB                                         # mix.wav (−14 LUFS)
ffmpeg -framerate 30 -i fr/f_%05d.jpg -i mix.wav -c:v libx264 -crf 18 -pix_fmt yuv420p -c:a aac -shortest ../cikti/bafa-yilan-baligi.mp4
```
