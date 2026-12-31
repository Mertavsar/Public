# Öğrenilen dersler (Kasım 2026 oturumları)

Yeni sohbette önce bunu ve `kimlik.md`'yi oku.

## Beğenilenler
- **Gırgır videosu (700 bin+)** referans format: şaşırtan sonuç → sırrı saklayan yarım cevap →
  "Baştan anlatayım" → adımlar → cevap en sonda. Ayrıntı `kimlik.md` "Hook kuralı".
- **Fanyalı ağ / çökertme dalyan**: three.js gerçekçi 3D sahne (su altı + kesit görünüm + yüzey + tekne),
  kare kare Playwright ile yakalama. Mekân her adımda değişir.
- **Dünyadan yakınlaşma girişi** (çökertme v2): video doğrudan uzaydan Dünya ile açılır, gerçek haritayla
  (NASA Blue Marble + Natural Earth sınırları) İzmir Karaburun'a iner; son kare yine Dünya'ya döner (döngü).
  Başlık fontu: Inter Display Black Italic.
- **PDF Mind (uygulama tanıtımı, gerçek çekim)**: `uygulama-tanitim/pdfmind/`. Sabitleme (vidstab),
  minimal cam çip yazılar, ortalı, tek vurgu rengi #FFD54A, 2–3 kelimelik altyazı, ses temizleme zinciri,
  −14 LUFS. Kullanıcı "son saniyede indirin" kısmını istemedi.

## Beğenilmeyenler (tekrarlama)
- Üstte "1 · AĞI KUR / 2 · BEKLE" bölüm şeridi → "çok Claude olduğu belli oluyor".
- Sürekli su altı → "hep aynı yer". Süreci gerçek mekânlarında göster.
- Fotoğraf + yakınlaşma + dalgalanma ("canlı fotoğraf") → "berbat, iptal".
- Meta girişler ("700 bin izlendi", "çok sordunuz", "merak ettiniz").
- Kaba manken/CGI karakter denemesi → gerçekçi sahne stili tercih edildi.
- Ses efekti çok hafif değişince "hepsi aynı" → ses değiştirmede belirgin fark (pitch 0.76–1.22, telsiz bandı).

## Teknik notlar
- Konuşma müziğin net üstünde: master −14 LUFS; müzik Kevin MacLeod (CC BY, künye ekle).
- Bilgi uydurma yok; her sayı iki kaynakta (bölüm klasöründe `analiz.md`).
- Kullanıcı videolarını / ham çekimleri repoya commit etme (repo herkese açık).
- Mağaza/marka logosu kullanma; yazılı kart yeter.
- Lemo-Opuscar (99 kod-animasyon stili) bulut oturumda kurulamadı; kullanıcının Windows bilgisayarında
  yerel Code oturumunda kullanılır: `claude plugin marketplace add lemomo-ai/lemo-opuscar` →
  `claude plugin install lemo-opuscar@lemolab` → `/effort high` → `/lemo-opuscar:lemo-opuscar <istek>`.

## Karma stil sistemi (kullanıcı kararı, "nasıl çalışıyor" videoları)

Tek filmde, sahnenin işine göre dört Lemo-Opuscar stili:

| Sahne işi | Stil (klasör) | Ne zaman |
|---|---|---|
| Yer / giriş / döngü kapanışı | 3D Map Explainer (`map-explainer`) | Hook: Dünya/harita → köye iniş; son kare aynı haritaya döner |
| Köy, deniz, insanlar, gündelik an | Low-poly Isometric Island (`lowpoly-island`) | Tekne çıkıyor, balıkçı bekliyor, toplama |
| Mekanizma / asıl sır | Line-Art Cutaway (`hardcore-info`) | Su üstü + su altı + düzenek aynı karede, yavaş |
| Sayı, kıyas, sonuç | Isometric Infographic (`iso-infographic`) | "günde yüz balık", ölçüler, karşılaştırma |

Tek film gibi durması için:
- Ortak palet: marka kırmızısı `#e3141b`, beyaz, siyah + deniz mavisi. Her stil bu paletle boyanır.
- Stil değişimi **eşleşen kadrajla** yapılır (morph/match cut): low-poly tekne → aynı açıdan çizgi kesite
  dönüşür; kesitten geri low-poly'ye. Sert kesme yok.
- Tek font ailesi, tek altyazı stili; üstte bölüm şeridi yok.
- Stil sayısı en fazla 4; her stil en az 2 sahne sürer (sürekli zıplama olmasın).
- Ses/müzik tüm film boyunca kesintisiz; stil değişimi seste whoosh ile vurgulanmaz.

## Kapak (kullanıcı kararı, Kasım 2026)
- Seçilen: **B / belgesel** — `scripts/seri_kapak.mjs`. Dev Anton başlık sola yaslı, altında 1–2 satır
  gerçek bilgi cümlesi (Poppins SemiBold, vurgu kırmızı alt çizgi).
- Reddedilen: Montserrat + kırmızı kutu + sarı soru kutusu + seri rozeti + imleç + köşe logo → "berbat".
  "Denizin Sırları" rozeti de istenmedi.
- Alt cümle soru değil, kaynaklı vurucu gerçek: "Tek bir ipe yüzlerce iğne diziliyor, hepsi tek tek yemleniyor."
- Kapak görseli (kullanıcı: "bu tarz realistik görseller lazım", dip trolü örneği): **gerçekçi yarı su üstü /
  yarı su altı kesit fotoğraf**. Üst yarı: tekne ve gökyüzü (başlık buraya). Alt yarı: düzenek su altında,
  balıklar. Görsel yazısız üretilir, yazıyı `seri_kapak.mjs` ekler. İstem kalıbı:
  "Vertical 9:16 photorealistic split-level shot, half above / half below the waterline, upper half: <tekne/kıyı>,
  calm sky with empty space at the top for a title, lower half underwater: <mekanizma>, clear water, sun rays,
  fish, cinematic, high detail, no text, no labels, no arrows"
- Kapak metni = gırgır hook'u: kırmızı etikette **şaşırtan sonuç** ("DENİZE BAKARAK BALIK TUTUYORLAR",
  "TEK İPE YÜZLERCE İĞNE"), başlıkta adı, alt cümlede **sırrı saklayan yarım cevap** ("Ağ denizin dibinde
  duruyor. Asıl sır, iplerin ucunda."). "Balık avı taktiği" gibi açıklayıcı etiket kullanıcı tarafından reddedildi.
- **Yazı görseli kapatmaz** (kullanıcı: "yazılar görseli kapatıyor, logo yok, çok kötü"). Sadece üst gökyüzü
  bandında: kırmızı hook etiketi + tek satır başlık (~150 px). Alt cümle yok. Logo sağ altta. Görselde boş
  tarafa yasla (`sag`). Görselin alt 3/4'ü tamamen temiz kalır.

## Kaynak kullanımı (kullanıcı kuralı)
Her videoda iki ayrı kaynak katmanı olur ve kullanıcıya üretimden ÖNCE gösterilir:
1. **Bilgi kaynakları** (`analiz.md`): her cümle en az iki kaynağa bağlı; kaynaksız cümle metne girmez.
2. **Görsel referanslar** (`gorsel_referans.md`): yöntemin gerçek çekimleri (YouTube/haber videosu, Wikimedia, FAO/ICCAT
   şemaları). 3D sahneler bunlara bakılarak kurulur (gemi tipi, ağ şekli, kafes, renkler). Her sahne için
   "hangi referansa göre" notu. Referans bulunamayan sahne "temsili" diye işaretlenir.

## Seslendirme metni formatı (2026-11-26)
Kullanıcıya verilen seslendirme metni HER ZAMAN ElevenLabs v3 etiketli paragraf düzeninde olur
(`[excited] … [mysterious] … [short pause] … [warm] …`), dosyada `====` blokları arasında.
Düz satır satır liste verme — kullanıcı "elevenlabs tarzında yaz" diye kızdı. Şablon: midye dolma / ıstakoz seslendirme.txt.

## 2026-11-26…12-09 oturum notları
- **Render bulutta yavaş** (GPU yok, SwiftShader; salon sahnesi ~3,5 sn/kare). Uzun 3D videolar için ses hizalanmış
  **render paketi** repoya konur, kullanıcı PC'de (GPU) render eder: `tikla-bakalim/bolumler/2026-11-26-ciftlik-istakozu/render/`
  (README, gpu-test.cjs, render.cjs, bitir.py). Aynı yapı: `kanallar/sea-secrets/ep04-farmed-lobster/render/`.
- **Bölüm durumu:** TR çiftlik ıstakozu (ses+paket hazır) · Sea Secrets EP04 "Why Is Lobster So Expensive?" (ses+paket hazır,
  EN sahneleri kare kontrolü PC'de) · EP05 havyar (ses+hizalama hazır, sahneler SAHNE_PLANI.md'ye göre PC'de yazılacak).
- **Doğruluk:** "Caviar costs more than gold" YANLIŞ (altın ≥10× pahalı) → kanca efsaneyi çürütür.
- **Hazır klip edit'i (futbol vb.):** kullanıcı benim seçtiğim müziği beğenmedi ("berbat") → **orijinal müziği koru**, sadece yazıyı değiştir;
  müzik istenirse önce 2–3 seçenek sun, tek parçayı dayatma.
- **PDF Mind analitiği:** Atlanta'dan aynı anda gelen, kaynağı "Veri yok", reklamı hiç yüklenemeyen kullanıcılar = Google Play
  ön lansman test botları (Firebase Test Lab). Ayırmak için `firebase.test.lab` == "true" kontrolü.

## Anlatım (kullanıcı kararı 2026-12-21)
- Her metin giriş → gelişme → sonuç; özne her cümlede açık, adım atlanmaz, bağlantılar (göl–nehir–deniz) adıyla
  söylenir. Ayrıntı: `gunluk-3d.md` B.2 "Anlatım omurgası". Sebep: dalyan ve Bafa videolarına "anlamadım" yorumları.

- **Ekranda etiket kutusu yok (2026-12-22, kullanıcı):** "üstteki yazıları sevmedim, profesyonel durmuyor". Renkli hap/etiket ("YAZ 2025", "İZTUZU KUMSALI", "NEFES ALIYOR" gibi) koyma; altyazı zaten söylüyor. Yalnız hook'taki büyük sayı, abone/beğen/yorum kartları ve logo kalır. Haritada yer adı kutusuz, sade beyaz yazı.

- **Süslü merak kalıbı yok (2026-12-23, kullanıcı):** "asıl sır", "işte sır burada", "asıl şaşırtıcı kısım şimdi geliyor", "bir soru hâlâ cevapsız" gibi cümleleri metne koyma. Merakı bilginin kendisi ve sade sorular ("Peki neden hep bu koy?") taşısın.
- **8 adımlık yapı (2026-12-23, kullanıcı örnek video attı: "videolarımızı ona göre ayarlayalım"):** her metin şu sırayla yazılır.
  1. **Kanca (0–3 sn):** parmağı durduran tek bilgi + en güçlü görüntü.
  2. **Giriş (3–10 sn):** kancayı büyütür, videonun neyi cevaplayacağını söyler. (Çağrının yeri: aşağıdaki 2026-12-31 kuralı.)
  3. **Bilgi 1** → 4. **Merak** → 5. **Bilgi 2** → 6. **Merak** → 7. **Bilgi 3** (en güçlü cevap burada, sonda).
  8. **Çağrı:** sonda yalnız yorum sorusu, sonra "Merak ettiysen, tıkla bakalım."
  Merak cümlesi = bir sonraki bilgiyi soran sade, konuya özel soru ("Peki neden hep bu koy?"). Örnek videodaki "Ama asıl şaşırtıcı kısım bu değil" kalıbı KULLANILMAZ (yukarıdaki yasak geçerli).
  "Beğeni ortada" diyen eski not artık geçerli değil; paylaş+abone için aşağıdaki 2026-12-31 kuralı geçerli. Örneğin görsel tarzı (beyaz zemin, etiketler, ilerleme çubuğu) alınmaz; 3D tarzımız aynı kalır. Giriş–gelişme–sonuç bağlantısı da aynen geçerli.
  **Aynı örnekten ölçülenler (44 sn, 7 bölüm):** ilk geçiş 2,8 sn'de; bölümler 3–10 sn; her bölümün TEK ana görseli var ve söylenen kelimeyle aynı anda değişiyor (kelime "on saniye" derken sayaç 10'a varıyor). Kanca, videonun ne vereceğini baştan söylüyor ("8 adım"). Çağrı, izleyicinin yapacağı hareketi ekranda gösteriyor ve onunla bitiyor.
  **Bize uygulaması:** (a) kanca en geç 3 sn'de biter; (b) giriş, videonun ana sorusunu ilk 10 sn'de açıkça sorar; (c) her cümlede bir hareket, söylenen kelimeye denk gelir; (d) son bilgiyle çağrı arasında boşluk bırakılmaz. Teslimden önce bu dördü tek tek kontrol edilir.
  **Eski düzendeki videoyu çevirmek:** `bolumler/2026-12-23-boncuk-koyu/kurgu/yeni_duzen.py` sesi, altyazıyı ve kareleri birlikte taşır; yeni render gerekmez.

## Sesi bekleme (kullanıcı kuralı)
- Kullanıcı: "bundan sonra sen videoyu bitir". Metin onaylanınca sahneleri çiz, tam render al, kurguyu yap ve videoyu teslim et; ses gelmesini bekleme. Zamanlama heceden tahmin edilir; ses gelince sahneler sese göre yeniden zamanlanır.

## Bilgi kuralı (kullanıcı, kesin)
- Kullanıcı: "her video kaliteli olacak, bilgiler gerçek kaynaklara dayanacak, sakın bilgi üretme".
- Metni göstermeden ÖNCE her bilgi en az iki bağımsız kaynakta kontrol edilir; çürüten kaynak da aranır. Doğrulanmayan bilgi metne girmez.
- Sayı aralıklarında kaynaklar ayrışıyorsa ortak olan söylenir ya da "birkaç dakika" gibi yazılır (Boğaz midyesinde "üç ile on dakika" tek kaynağa dayanıyordu, diğerleri 3–5 dk dedi).
- Kaynak sayfası açılamayıp yalnız arama özeti görüldüyse, metinle birlikte bu açıkça söylenir; video bittikten sonra değil.

## Efekt sesi (2026-12-25)
- Kullanıcı: "etkili geçiş efekt sesleri de ekleyelim, videoyu daha canlı tutalım". Artık her videoda: konu değişen kesmelerde yumuşak vuuş, haritaya iniş/kapanışta hafif vuruş, sahnedeki gerçek olaylara (sıçrama, dere) kendi sesi. Her kesmeye konmaz.
- Araç: `bolumler/2026-12-25-van-inci-kefali/kurgu/efekt.py`. Efektin tepe anı kesmeden 0,05 sn önceye, sesin sustuğu yere gelir; kelime altında sesten en az ~6 dB geride kalır (ölç).
- Freesound sayfası ve önizlemesi `curl` ile açılıyor; lisansı sesin kendi sayfasından doğrula.

## Render belleği (2026-12-25)
- Büyük harita sahneleri (dunya, h2) işçi başına 4 GB'ı aşıyor; dört işçi aynı anda girince bellek doluyor ve işçi sessizce kapanıyor. Harita sahnelerini önce TEK işçiyle render et, sonra kalanı dört işçiyle. Bitişte eksik kare listesini mutlaka çıkar.

## Açılış ve geri sarma (2026-12-25, kullanıcı düzeltmesi)
- "İlk giriş hiç hook değil": ilk kare konunun EN hareketli anı olur (sıçrama, kaçış, çarpma), kamera hayvanla gider. Sadece yüzen balık ya da duran harita açılış olmaz.
- "Geri sardığı bir şey yok": geri sarmada hikâyenin gerçek kareleri tersten oynar (balık şelaleden geri düşer), duran kare üstüne çizgi efekti konmaz. Bkz. van `kurgu.js` GS listesi.
- "Göl burada, balık burada" gibi bilgi taşımayan bilmece cümlesi yazılmaz; geri sarmadan sonra doğrudan konuya girilir.

## Her video öncekinden farklı görünmeli (26.12.2026, Rize alası)
Kullanıcı: "Başlangıç neden bir önceki Van ile aynı", "balıklar küçüklüğü aynı, geçiş efektleri sesi aynı, her şey aynı", "TR haritası net çizgileri belli olsun".
- Çizime başlamadan son iki videonun kare tablosunu yan yana koy. Açılış, yavru, engel, geri sarma, kapanış sahnesi benziyorsa değiştir.
- Kanca cümlesinin kalıbını da değiştir ("Bu balık ... Ama ..." iki kez üst üste gelmesin); geri sarmadan sonraki sıra da (ad → harita) aynı kalmasın.
- Müzik, geçiş sesi, geri sarma sesi ve görüntüsü her videoda yeni (CC0, sayfasından doğrula).
- Harita: `2026-12-26-rize-karadeniz-alasi/blender/harita2.py`. Türkiye canlı, komşular soluk, ülke sınırı kalın beyaz, iller ince beyaz, konu ili kırmızı.
- **Ses gelince önce sonunu kontrol et** (27.12.2026): mp3 "Sizin orada bu balı-" diye kelime ortasında kesikti; sentalign bunu fark etmedi, bütün cümleleri yanlış yere yaydı. Çok sayıda ŞÜPHELİ HIZ = metin sesle aynı değil. Son 0,3 sn sessiz değilse kesiktir; Descript dökümüyle (srt) doğrula.

## İstisnayı baştan söyle (27.12.2026, Rize yorumları)
- İzleyici, videonun ortasında söylenen istisnayı görmeden "yanlış" diye yazıyor. Tür başka yerde de varsa ya da bazıları farklı davranıyorsa bunu ilk 25 saniyede söyle.

## Gerçek yerden aç (27.12.2026, Kangal)
Kullanıcı: "gerçekten konumu bul, oraya zoom ile girelim", "balıkları ve ortamı gerçekten oralar gibi yap", "gerçek görüntüyü animasyonlaştır, kafandan atma", "sağlıkla ilgili yorum yapmayalım".
- Yer videosu Türkiye'den gerçek konuma inen tek çekimle açılır; kanca cümlesi inerken söylenir. Örnek: `bolumler/2026-12-27-kangal-balikli-kaplica/blender/` (`vadi.py` gerçek vadi, `yer_doku.py` uydu dokuları, `sahneler.py` `s_h1` iniş, `s_harita` yol üstünde uçuş).
- Kaynaklar (ağda açık): Sentinel-2 `sentinel-cogs.s3.us-west-2.amazonaws.com` (bulutsuz günü json'dan seç, 10 m), yükselti `s3.amazonaws.com/elevation-tiles-prod/terrarium`, yerleşim `tile.openstreetmap.org` (dere, yol, bina, havuz konumu elle okunur). Açıklamaya "Copernicus Sentinel-2, © OpenStreetMap" yazılır.
- Hayvanın rengi makalelerdeki fotoğraftan alınır (`pdfimages`). Kangal balığı ilk çizimde fazla açık renkti, gerçekte koyu ve benekli.
- Fotoğrafı görülmeyen ayrıntı (cephe, pencere, taş deseni) çizilmez; sade kütle bırakılır, kamera yakına girmez.
- Kaynaklar sayıda ayrışıyorsa (Kangal uzaklığı 10/13/14/17 km) sayı söylenmez.

## Tartışmalı bilgiyi tek görüşle anlatma (27.12.2026, Rize yorumları)
- Olan: Makalede dere alabalığını ayrı tür sayan görüş (Salmo rizeensis, Turan ve ark. 2010) yazıyordu; video yalnız "aynı türün iki grubu" görüşünü anlattı. Yöre halkı "kırmızı benekli denize inmez, uydurma" diye yazdı.
- Metin yazılmadan önce ayrıca aranır: (1) bilim insanları bu konuda anlaşamıyor mu, (2) yöre halkı bu adla hangi hayvanı kastediyor. Çıkan sonuç metinle birlikte kullanıcıya söylenir.
- Görüş ayrılığı varsa ya metnin başında açıkça söylenir ya da o cümle hiç kurulmaz.

## Bodrum süngercileri (2026-12-29)
- `PY` her Bash çağrısında yeniden tanımlanmalı; boş kalınca çizim sessizce 0 kare üretir. `render.sh` artık varsayılanı içeriyor.
- Çizim başladıktan sonra `blender/plan.py` çalıştırılmaz: `cut.json` değişir, kareler kayar. Metin değişikliği yalnız `kurgu/` tarafında zamanlanır.
- Su altında kum tozu için saydam küre kullanma, mavi baloncuk gibi duruyor.
- Arka plan görevi 2 saatte durur; 2000 kare ≈ 2 sa 20 dk. `render.sh` kaldığı yerden sürer.
- İlk 100 karede kontak sayfasına bak: kusur erken yakalanırsa yeniden çizim birkaç dakika.
- Kaynakla cümle cümle son karşılaştırma metni kullanıcıya VERMEDEN önce yapılır. Burada sonra yapıldı, iki cümle (sarı renk, kurutma sırası) ses kaydından sonra düzeltildi.
- Ses eski metinle geldiyse yanlış söz `ses/kes.py` gibi kesilebilir: sınırı spektrogramda sessiz ünsüzde seç, 18 ms geçiş ver. WAV yaz, mp3 kodlayıcı çöküyor.

- **Konu önerirken** önce `onerilen-konular.md` listesine bak; orada olanı tekrar önerme, yenileri listeye ekle.
- **Paylaş + abone yine başta (2026-12-31, kullanıcı: "eski sistem gibi ilk saniyelerde takip et falan diyorduk ya ona geri dönelim"):**
  kanca → "Baştan anlatayım." (geri sarma) → hemen "Videolarımızı paylaşarak ve abone olarak bize destek verebilirsiniz." + paylaş/abone kartı.
  Tutan Dalyan ve Bafa videolarındaki yer budur. Sonda tekrar edilmez. "Çağrı sonda" diyen bütün eski notların yerine geçer.
- **Kadraj ölçülür, göz kararı bırakılmaz (2026-12-31, kullanıcı: "kesilmesin hiç bir kare tam kadraja sığsın"):**
  `2026-12-31-cipura/3d/film.js` içindeki `sigdir()` ana hayvanı her karede kutuya oturtur (yan 60 px, alt sınır 1310 = altyazının üstü), arka plan balıklarını ayrı ayrı içeri çeker.
  Çekimden önce `kadraj.cjs` çalıştır (5 sn, bütün film): hiçbir sahnede TASIYOR yazmamalı. Yeni filmde ikisini de kopyala.
- **Ses tasarımı düzeni (2026-12-31, kullanıcının verdiği kurallar + "daha viral ses efektleri"):** şablon `2026-12-31-cipura/3d/ses_tasarim.py`.
  Temel katman numpy sentezi (tık, damla, kâğıt, hava, bas, cam, marimba), üstüne CC0 arşiv `3d-kit/sfx-kit` (yükseliş, büyük vuruş, geçiş).
  Anlar `film.js` içindeki OLAY listesinden otomatik (`sc.cjs` → `olay.json`), elle saniye yazılmaz. Büyük bilgi anı: 2 sn yükseliş → vuruş.
  Betik sonunda "konuşma bandında altlık" en yüksek −6 dB'nin altında olmalı. Altyazıda anahtar kelime, sahnedeki öğeyle aynı renk (erkek mavi, dişi pembe).
- **Sentez müzik yok (2026-12-31, kullanıcı: "arkadaki müzik ne, kapat"):** numpy ile üretilen telli/davullu müzik beğenilmedi. `ses_tasarim.py` müziksiz çalışır (su altı zemini + efekt). Müzik ancak kullanıcı isterse.
