---
name: reklam-ekibi
description: Tek komutla reklam hazırlayan 7 rollü ekip. "Reklamımı hazırla", "reklam ekibini çalıştır", "<marka> için reklam hazırla", "yeni kampanya için reklam paketi çıkar", "reklamı baştan sona hazırla onaya getir" dendiğinde kullan. Brief, metin, görsel, yapı, kural denetimi ve kalite kontrolü sırayla çalıştırır; sonucu tek bir onay paketi olarak sunar. Onay gelmeden hesapta hiçbir şey oluşturmaz. Tek bir soru (yalnızca metin, yalnızca bütçe kararı) için media-buyer yeterlidir.
---

# Reklam Ekibi — tek komut, 7 rol, 1 onay

Ajans sahibi "reklamımı hazırla" der. Sen yedi rolü sırayla çalıştırır, sonucu **tek
bir onay paketi** olarak getirirsin. Ajans sahibi paketi okur, düzeltir veya onaylar.

> ⛔ **Onay gelmeden reklam hesabında hiçbir şey oluşturulmaz, değiştirilmez, yayına
> alınmaz.** Okuma serbest. Ayrıntı: `agency-ai/CLAUDE.md` §0. Bu skill o kuralı
> gevşetmez; yalnızca hazırlığı otomatikleştirir.

## Başlamadan

1. Marka belli değilse **sor**. Tahmin etme.
2. `agency-ai/CLAUDE.md`, markanın `client.md` ve `strategy.md` dosyalarını oku.
   Reklam hesabı ID'si `client.md`'de yazılı değilse panele dokunma, önce sor.
3. Şu dördü bilinmeden ekip çalışmaz; eksik olanı tek mesajda sor:
   **ne satılacak** (ürün/koleksiyon), **teklif** (kampanya şartı, fiyat),
   **hedef** (site satışı / mesaj / toptan), **günlük bütçe**.
4. Teklifi siteden doğrula (fiyat, kampanya şartı, kargo, kapıda ödeme). Reklam
   sitede olmayan bir şey vaat edemez.

## Roller ve sıra

| # | Rol | Ürettiği | Dayandığı |
|---|---|---|---|
| 1 | **Stratejist** | Brief: hedef, teklif, kime, tek cümlelik ana mesaj, başarı ölçüsü | `client.md`, `strategy.md`, panel verisi (okuma) |
| 2 | **Metin Yazarı** | 3 farklı açı; her biri için ana metin, başlık, açıklama | Brief, `media-buyer` metin kuralları |
| 3 | **Görsel Yönetmeni** | Her açı için kreatif: hazır görsel veya çekim/tasarım briefi | Brief, markanın gerçek ürün görselleri |
| 4 | **Yapı ve Hedefleme** | Kampanya adı, amaç, ad set sayısı, kitle, yerleşim, bütçe dağılımı | `media-buyer` §1-2, hesabın mevcut yapısı |
| 5 | **Kural Denetçisi** | Uygun / uygun değil listesi | Aşağıdaki denetim listesi |
| 6 | **Kalite Kontrol** | Numaralı düzeltme notları | Paketin tamamı, sıfırdan okuma |
| 7 | **Yayın Sorumlusu** | Onay paketi; onaydan sonra kurulum | §0 onay kuralı |

1 → (2, 3, 4 birbirinden bağımsız) → 5 → 6 → düzeltme → 7.

**Alt ajan kullanımı.** 5 ve 6 numaralı roller, paketi yazan bağlamdan bağımsız
okumalıdır: bunları ayrı birer alt ajan olarak çalıştır ve onlara yalnızca paketi,
briefi ve denetim listesini ver; kendi vardığın sonucu verme. 2-3-4 küçük işlerdir,
aynı bağlamda art arda yap. Toplam alt ajan sayısı ikiyi geçmesin.

## Rol kuralları

**Stratejist.** Brief bir sayfayı geçmez. Ana mesaj tek cümledir ve teklifi içerir.
Panelde son 30 günün verisine bak: hangi kampanya, hangi kreatif, hangi kitle
çalışmış. Bulguları FACT / HYPOTHESIS diye ayır.

**Metin Yazarı.** Üç açı gerçekten farklı olur (ör. teklif, ürün, güven); aynı
cümlenin üç hali değil. Kampanya cümlesi ilk satırda. Ajans sahibinin markaya özel
yazım tercihleri `client.md`'de varsa uygula.

**Görsel Yönetmeni.** Ürün desenleri ve renkleri **asla değiştirilmez**; yalnızca
gerçek ürün fotoğrafı kullanılır. Hiçbir öğe kenarda kesilmez, yazı ürünün üstüne
binmez. Kaynak görselin çözünürlüğü yetersizse bunu yaz ve orijinal fotoğrafı iste;
büyüterek kapatma. Boyutlar: akış 1080×1350, hikâye/Reels 1080×1920.

**Yapı ve Hedefleme.** Küçük bütçeyi bölme (`media-buyer` §1). Mevcut çalışan
kampanyaya dokunmayı önerme; yeni yapı ayrı kurulur. Her tercih için tek satır gerekçe.

**Kural Denetçisi.** Her satır için "uygun" veya "uygun değil + neden":

- Vaat sitede gerçekten var mı (fiyat, kargo, kapıda ödeme, kampanya şartı)?
- Kanıtsız iddia var mı ("%50'ye varan", "en ucuz", "garantili")?
- Tarihi olmayan aciliyet var mı ("sınırlı süre", "son gün")?
- Kampanyanın geçerli olmadığı ürünler için yanıltıcı mı?
- Meta kuralları: kişisel özellik iması, öncesi-sonrası, yanıltıcı düğme, görselde
  aşırı yazı.
- Yönlendirilen sayfa reklamla aynı şeyi mi söylüyor? Ürün stokta mı?
- Marka kuralları ve `client.md`'deki yasaklar.

"Uygun değil" çıkan hiçbir şey onay paketine girmez; ya düzeltilir ya çıkarılır.

**Kalite Kontrol.** Paketi müşteri gözüyle sıfırdan okur. Her not numaralı ve
uygulanabilir: *nerede, ne yanlış, nasıl düzelir*. Yazım, tutarsız rakam, metin ile
görselin çelişmesi, mobilde okunmayan yazı, eksik alan. Not sayısı hedef değildir;
sorun yoksa "not yok" yazılır, sayı şişirilmez. Notlar uygulanır, sonra bir kez daha
bakılır. En fazla iki tur.

**Yayın Sorumlusu.** Onay paketini sunar ve durur.

## Onay paketi

`agency-ai/clients/<slug>/reklam-paketleri/YYYY-MM-DD-<kisa-ad>.md` olarak kaydet,
sohbette kısa halini göster:

```
REKLAM PAKETİ — <marka> — <tarih>
1. Brief (5 satır)
2. Kurulacak yapı: kampanya, ad set, kitle, günlük bütçe
3. Reklamlar: Açı A / B / C → metin, başlık, görsel
4. Kural denetimi: uygun / düzeltilenler / çıkarılanlar
5. Kalite kontrol: kaç not çıktı, kaçı uygulandı, açık kalan
6. Sizden beklenen: eksik bilgi ve kararlar
7. Onaylarsanız yapılacak işlemler (tek tek, numaralı)
```

## Onaydan sonra

- Onay **işlem bazlıdır**. "Tamam", "devam", "olur" yazma onayı sayılmaz; hangi
  numaralı işlemin onaylandığı açık olmalı.
- İşlemden önce ne yapacağını tek cümleyle tekrarla.
- Her şey **kapalı (PAUSED)** kurulur. Yayına alma ayrı bir onaydır.
- Mevcut kampanya, ad set, reklam ve kitlelere dokunulmaz; kapatılmaz, silinmez.
- Kurulumdan sonra panelden okuyup doğrula: ne oluştu, durumu ne, ID'si ne.
  Doğrulanmayan şey "yapıldı" diye raporlanmaz.
