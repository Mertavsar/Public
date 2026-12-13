# 🎣 GECE AVI — Tıkla Bakalım TikTok canlı yayın oyunu

4 bölge takımı yarışır, hediyeler balık olur. İzleyici sohbete şehrini yazar (RİZE, SAMSUN, İSTANBUL, İZMİR…),
oyun onu bölgesine ekler; hediye attıkça sürüyü bölgesine çeker. Tur bitince en çok kasa getiren bölge kazanır.

## En kolay yol: GECE-AVI.html
Python gerekmez. **GECE-AVI.html**'e çift tıkla → oyun tarayıcıda açılır (deneme: adrese `?demo=1&test=1` ekle).
LIVE Studio / OBS'de kaynak olarak bu dosyayı seç (Tarayıcı kaynağı → yerel dosya, 1080×1920).
game.js değişirse tek dosyayı yeniden üretmek gerekir (esbuild ile paketlenir; Claude yapar).

## LIVE Studio erişimi yoksa: telefondan "Mobil oyun" yayını
1. Bilgisayarda TikFinity açık ve hesabına bağlı olsun.
2. Bu klasörde **kopru.bat**'a çift tıkla (Node.js gerekir). Pencerede telefonda açılacak adres yazar,
   ör. `http://192.168.1.10:8091/GECE-AVI.html?ws=ws://192.168.1.10:8091/`. Pencereyi yayın bitene kadar kapatma.
   Windows güvenlik duvarı sorarsa "Özel ağ"a izin ver. Telefon ve bilgisayar aynı ev internetinde olmalı.
3. Telefonda Chrome'da bu adresi aç, ekrana bir kez dokun → oyun tam ekran olur.
4. TikTok → + → LIVE → **Mobil oyun** (oyun: Fishing Master) → Canlı yayına başla → Chrome'a geri dön.
Not: Aynı kişi aynı şehri tekrar yazarsa "zaten … ekibinde" yazısı çıkar (20 sn'de bir).

## Paketleme
game.js değişince bu klasörde `node paketle.mjs` → GECE-AVI.html yeniden üretilir (esbuild, `three` → lib/three.module.js).

## Kurulum (Python'lu eski yol, ~15 dk)
1. **Python** kur (python.org) — sadece sayfayı bilgisayarında açmak için.
2. **TikFinity** kur (tikfinity.zerody.one), TikTok kullanıcı adınla bağlan.
   TikFinity'nin ayarlarında **WebSocket / API** kısmını aç ve port'u kontrol et. Oyun varsayılan olarak
   `ws://localhost:21213/` adresini dinler; farklıysa adrese `?ws=ws://localhost:PORT/` ekle.
3. Bu klasörde **baslat.bat**'a çift tıkla → tarayıcıda oyun ve test paneli açılır (`http://localhost:8080/?test=1`).
   Test panelinde "Gül", "Orkinos", "Poyraz" gibi butonlarla dene. Sağ üstteki panelde "TikFinity bağlı ✓" yazmalı.
4. **TikTok LIVE Studio** (veya OBS): yeni kaynak → **Tarayıcı / Link** → `http://localhost:8080/`
   Boyut **1080 × 1920**. (Yayında test panelini kapalı tut: adreste `?test=1` olmasın; panel T tuşuyla da açılır.)

## Adres ayarları
| Parametre | Ne yapar | Varsayılan |
|---|---|---|
| `?tur=300` | Tur süresi (sn) | 300 |
| `?hedef=5000` | Beğeni (gırgır ağı) hedefi | 5000 |
| `?demo=1` | Sahte izleyicilerle kendi kendine oynar (deneme/tanıtım) | kapalı |
| `?ses=0` | Oyun seslerini kapatır | açık |
| `?ws=…` | TikFinity WebSocket adresi | ws://localhost:21213/ |
Birden fazlası: `http://localhost:8080/?tur=240&hedef=3000`

## Kurallar (ekranda alt bantta döner)
- Sohbete **şehrini** yaz → şehrin bölge takımına katılırsın. Ekranda hep 4 tekne var:
  - DOĞU KARADENİZ: Rize, Trabzon, Artvin, Giresun, Ordu…
  - BATI KARADENİZ: Samsun, Sinop, Kastamonu, Zonguldak, Bartın…
  - MARMARA: İstanbul, Tekirdağ, Kocaeli, Bursa, Balıkesir, Çanakkale…
  - EGE-AKDENİZ: İzmir, Muğla/Bodrum, Aydın, Antalya, Mersin…
  (tam liste `game.js` → `CITIES`; bölge adını yazan da katılır)
- Bölgenin içinde şehirler de yarışır: "D. KARADENİZ: Rize öne geçti, Trabzon geride!" 
- **Hediye = av** (elmas değerine göre): hamsi 1 · istavrit 3 · palamut 10 · torik 20 · lüfer 30 · kalkan 50 · **orkinos 100** kasa. Seri hediyeler (x5 gül) çarpılır.
- **Poyraz**: 30 sn av 2 kat · **Lodos**: sürü 20 sn kaçar · **Yunus**, **Soru** (ilk bilen +5 kasa): sessiz anlarda kendiliğinden gelir.
- **Gecenin Reisi**: gece boyu en çok kasa çıkaran; biri geçerse "dümeni kaptı". Rütbeler: Miço → Tayfa → Ağcı → Reis → Kaptan → Amiral.
- **Beğeniler** gırgır ağını doldurur; dolunca herkes birlikte kutlar, hedef büyür.
- Tur sonu: ağ kapanır, kazanan bölge ve o bölgenin en çok kasa getiren şehri ilan edilir, 10 sn sonra yeni tur.

## Kurallara uygunluk (hesap güvenliği)
Hediye karşılığında para, çekiliş ya da gerçek ödül **vaat etme**. Oyundaki ödül yalnızca ekrandaki unvan ve skordur.
Hediye atmayanlar da beğeni ve sohbetle oynar. Kimseyi hediyeye zorlayan cümle kurma; bölgeler arası şaka güzel, hakaret engellenir.
