# Meta Purchase çift sayma — takip

Hesap: valenstrendonline 1251147858925019 · Piksel/veri seti: 1305259216806142 · Shopify: 9txzze-0r.myshopify.com

## Başlangıç noktası (bundan SONRA gelen siparişler kontrol edilecek)
- Son sipariş (düzeltme öncesi): **#1514** — 2026-12-16 12:26:37 UTC (15:26 TR) — 2.650 TL
- Düzeltme tamamlandı: ~2026-12-16 13:10 UTC (16:10 TR)
- Kontrol: #1515 ve sonrası. Saat saat Shopify sipariş sayısı vs Meta Purchase (WEB_ONLY / SERVER_ONLY, dataset stats; saatler PST döner, +11 = TR).
- Beklenen: her sipariş = 1 tarayıcı + 1 sunucu olayı (birbiriyle tekilleşir), siparişsiz saatte Purchase = 0.
- Olay Yöneticisi > Purchase > Olay kaynağı: "Meta ile Dönüşümler API'si" (kırmızı) 0'a inmeli, sadece "Shopify aracılığıyla" kalmalı.

## Sebep (bulunan)
- 11 Ara'dan itibaren sipariş başına 2-5 Purchase; tutar doğru, adet şişik.
- Purchase olay kaynağı (18 Kas–15 Ara): tarayıcı 289, Shopify CAPI 226, **Meta ile Dönüşümler API'si 282** → ikinci sunucu kaynağı.
- Tarayıcı Purchase'ların yalnızca %42'sinde order_id vardı.

## Yapılanlar (16 Ara 2026)
1. Eski WooCommerce dönemi Olay Kurulum Aracı kuralları: Purchase, InitiateCheckout, ViewContent INACTIVE; AddToCart, AddPaymentInfo silindi.
2. Otomatik olaylar kapatıldı; WordPress/WooCommerce ortak entegrasyonları kesildi.
3. Dönüşümler API'si Geçidi (Conversions API Gateway) piksel 1305259216806142 bağlantısı kesildi → ÇevrimDışı.
4. WooCommerce entegrasyonu → ÇevrimDışı.
5. "Meta ile Dönüşümler API'si" → Bağlantı beklemede. **"Şimdi bağla"ya basılmayacak.**
6. Kontrol edildi, temiz: Shopify F&IG veri paylaşımı = 1305259216806142; Müşteri etkinliklerinde yalnız F&IG; satış kanallarında başka Meta uygulaması yok; temada piksel kodu yok; erişim jetonu listesi yok.

7. **ASIL SEBEP (16 Ara 20:50):** Meta "Otomatik olaylar" (yapay zeka) 11 Ara 13:18'de 20 buton olayı eklemiş. İkisi Purchase: "Şimdi öde 825,00 TL" ve "Siparişi tamamla 1.460,00 TL" (ödeme sayfası butonları). Her tıklama, ödeme geçmese bile, `cs_est:true` değersiz Purchase üretiyordu. Anahtarı kapatmak eklenenleri silmedi. İki Purchase olayı silindi (Ayarlar > Otomatik olaylar > Etkinlikleri yönet). Kalan 18 olay (InitiateCheckout, Search, Contact vb.) henüz değerlendirilmedi.

## Not
Panelde satın alma sayısı düşecek — gerçek sayı. Bu düşüşe göre reklam/bütçe kararı verilmeyecek.

## Kontrol kayıtları
| Tarih | Siparişler | Meta tarayıcı | Meta sunucu | Sonuç |
|---|---|---|---|---|
| 16 Ara 16:00 TR | 0 | 1 | 1 | Siparişsiz saat; düzeltme anına (16:10) denk, geçiş |
| 16 Ara 17:00 TR | 1 (#1515) | 4 | 1 | Sunucu düzeldi; tarayıcı fazla |
| 16 Ara 18:00 TR | 0 | 1 | 0 | Tarayıcıda 1 hayalet |
| 16 Ara 19:00 TR | 3 (#1516-1518) | 6 | 3 | Sunucu tam 1/sipariş; tarayıcı 2x |
| 16 Ara 20:00 TR | 1 (#1519) | — | — | Meta verisi henüz düşmedi (20:42'de bakıldı) |

16 Ara hesap geneli (bugün, düzeltme öncesi dahil): Meta 24 satın alma / 13.325 TL; Shopify 11 sipariş / 14.605 TL. Temiz test = 17 Ara tam gün.

## Sonuç — 17 Ara 2026 15:39 TR kontrolü: DÜZELDİ
Otomatik Purchase butonları silindikten (16 Ara 20:50) sonra:

| Sipariş | Saat (TR) | Tutar | Meta reklam paneli | Veri seti tarayıcı / sunucu |
|---|---|---|---|---|
| #1520 | 17 Ara 07:05 | 1.370 TL | 1 / 1.370 TL | 1 / 1 |
| #1521 | 17 Ara 14:54 | 1.280 TL | 1 / 1.280 TL | 1 / 1 |
| #1522 | 17 Ara 15:00 | 1.630 TL (ödeme bekliyor) | 1 / 1.630 TL | henüz düşmedi |

- Siparişsiz saatlerde Purchase = 0 (16 Ara 21:00 → 17 Ara 15:39). Hayalet satın alma yok.
- Panel 17 Ara: 3 satın alma / 4.280 TL = Shopify 3 sipariş / 4.280 TL. Birebir.
- #1522 "ödeme bekliyor" ama Meta satın alma saydı (Shopify teşekkür sayfasında tetikleniyor); ödeme gelmezse panelde 1 fazla kalır.
