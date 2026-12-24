# 001 · Bu çay gerçek değil

Süre 36,6 sn · 1080x1920 · 30 fps · görüntünün tamamı three.js koduyla üretildi.

## Kanca seçenekleri
1. **Bu çay gerçek değil. Tamamı kod.** (videodaki)
2. Bu bardağı kimse çekmedi. Claude yazdı.
3. Sağdaki de soldaki de aynı bardak. Aradaki fark sekiz terim.

## Seslendirme
| Saniye | Söylenecek | Ekranda |
|---|---|---|
| 0,1 | Bu çay gerçek değil. Tamamı kod. | Son hal |
| 2,4 | Başlangıçta böyleydi. Dümdüz şekiller. | Düz hale geçiş |
| 5,1 | Hacim kazansın diye: Directional Light. | Işık ve gölge |
| 8,4 | Masa ahşap olsun diye: Bump Map. | Ahşap damarı |
| 11,7 | Çay saydam olsun diye: Transmission. | Çayın arkası görünür |
| 15,0 | Tavşan kanı olsun diye: Attenuation Color. | Çay kızarır |
| 18,3 | Cama ışık vursun diye: Environment Map. | Pencere yansıması |
| 21,6 | Gölge yumuşasın diye: Area Light. | Gölge kenarı yumuşar |
| 24,9 | Arkası bulanıklaşsın diye: Depth of Field. | Bokeh ve buhar |
| 28,2 | Sinema gibi dursun diye: ACES Tone Mapping. | Renk ve kontrast |
| 31,5 | Aynı bardak, aynı masa. Fark, sekiz terim. | Önce / sonra |
| 34,5 | Liste için yoruma ÇAY yaz. | Çağrı |

## Kapak yazısı
BU ÇAY KOD

## Açıklama
Bu çayı kimse demlemedi. Bardak, masa, buhar, arkadaki şehir: hepsi kod.

Claude'a "gerçekçi yap" demek yerine neyin eksik olduğunu adıyla söyleyince sonuç değişiyor. Işık mı eksik, yansıma mı, gölge mi?

Sekiz terimin listesi ve kopyala yapıştır komut için yoruma ÇAY yaz.

#claude #yapayzeka #threejs

## DM'den gidecek içerik (ÇAY)
Selam, söz verdiğim liste:

1. Directional Light: güneş gibi tek yönden gelen ışık, hacim verir
2. Bump Map: yüzeye doku ve damar verir
3. Transmission: sıvıyı ve camı saydam yapar
4. Attenuation Color: ışık sıvının içinden geçerken renk alır
5. Environment Map: camda ve metalde çevrenin yansıması
6. Area Light: geniş ışık kaynağı, gölge kenarını yumuşatır
7. Depth of Field: arka planı bulanıklaştırır
8. ACES Tone Mapping: renkleri film gibi toplar

Claude'a yapıştır:

> three.js ile tek HTML dosyasında dikey (9:16) bir sahne yap: ahşap masada, tabağında ince belli bardakta çay. Bardağı LatheGeometry ile çiz. Directional Light ile gölge ver, masaya Bump Map ekle. Çayda MeshPhysicalMaterial, Transmission ve kızıl Attenuation Color kullan. Cam yansımaları için Environment Map kur. Gölgeyi Area Light gibi yumuşat, arka planı Depth of Field ile bulanıklaştır, sonda ACES Tone Mapping uygula. Her adımı ayrı ayrı açıp kapatabileyim.

İlk denemede birebir aynısı çıkmaz. Hangi terim eksik görünüyorsa onu söyleyip düzelttir.

## Teknik not
Depth of Field ve Area Light sahnede yaklaşık yöntemle yapıldı: bulanık arka plan görseli ve yedi ışıkla örnekleme. Çayın kehribar parlamasına ayrıca bir ışık dokusu eklendi.

## Yeniden üretme
`node render.js video cikti.mp4 1080 30` görüntüyü, `ses.py` sesi üretir. Önce `.claude/kit` içinde `npm install` gerekir.
