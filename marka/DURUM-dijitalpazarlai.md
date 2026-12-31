# DijitalPazarlAI: kanalın durumu (27 Aralık 2026)

Yapay zekanın tamamını basitçe öğreten kanal. Reklam ajansı içeriği yok. Profil ve konu listesi: `sayfa.md`.

## Videolar
| Video | Durum |
|---|---|
| seri/1 - 7 | Beğenilmedi, yayınlanmaz. Bu görünüme dönme: düz çizgi film, kalın yazı, tek zemin |
| seri/8-sil (Herkesi sildim, IOPaint) | Yayınlandı. Yorumda silinen yerin bozukluğuyla dalga geçildi |
| seri/9-kizkulesi | Sesli hâli bitti: ana fikir "uzun uzun yazma, fotoğrafını göster" |
| seri/10-cizim | Masal hâli beğenilmedi, yerine 11 geçti |
| seri/11-cizim-skill | "Çocuğunun çizimini hareket ettiren Claude skill'i". Sesli son video (26 sn), kapak, açıklama ve skill teslim edildi. Yayından önce skill Claude hesabında denenmeli |
| seri/12-dort-arac | "Claude'a bunları yaptırabilirsin, 4 ücretsiz araç". Kullanıcının attığı liste tarzı örnek üzerine. Sesli son video (40 sn), kapak, açıklama ve dm.txt teslim edildi. Çağrı: yoruma ARAÇ yaz. Altta kullanıcıya benzeyen, yüzü izleyiciye dönük 3B avatar konuşuyor (kaynak/avatar3b, yeni videolarda da kullanılabilir) |
| seri/13-ofis | "Altı çalışanım var, hiçbirine maaş ödemiyorum!" (önce merak, sonra cevap, "ne işine yarayacak" cevabı eklendi, ofisi yollama vaadi). Kullanıcının kendi Stüdyo Ofisi sayfasından çekilmiş gerçek görüntüler. Örnek ofis sayfası (kullanıcı kaydı yok) hazır, kullanıcının paylaşıma açması gerekiyor. Sesli son video (37 sn), kapak "6 ÇALIŞAN 0 MAAŞ" (kullanıcı üretti), açıklama ve dm.txt teslim edildi. Bekleyen: kullanıcı örnek ofisi paylaşıma açacak. Çağrı: yoruma OFİS yaz |

## Beğenilen kalıp
Gerçek araç, gerçek çıktı, gerçek önce ve sonra. Her 2-3 saniyede yeni görüntü. Koyu, sade, ince yazı. Aracın beceremediği de söylenir. Sayfa numarası, ilerleme çubuğu, etiket yok.

## Sıradaki iş
Kız Kulesi videosunun sonunda "Sıradaki neresi olsun?" diye soruldu. Yeni konu yorumlara ya da `fikir-bankasi.md` ve `sayfa.md` listesine göre seçilir. Her konu önce burada denenir, çalışmayan yayınlanmaz.

## Video nasıl yapılıyor
`videolar/seri/KURULUM.md`. Seslendirmeyi kullanıcı HeyGen'de kendi klonlanmış sesiyle yapıp gönderir. `ortak/ses_duzelt.py` sesi temizler (HIZ ile hızlandırır), `ortak/dinle.py` yazıya döker.
Görüntü kaynakları repoda değil; 9. videonun Blender sahnesi `videolar/seri/9-kizkulesi/kaynak` altındadır.
