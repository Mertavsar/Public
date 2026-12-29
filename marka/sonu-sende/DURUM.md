# Sonu Sende: kanalın durumu (27 Aralık 2026)

Seçmeli mini diziler. İzleyici yorumla karar verir, sonraki bölüm ona göre çekilir. Tek türe bağlı değil.

## Hazır olanlar
- Logo: `profil.png`, `yazili-logo.png` (`logo.js`). Anlamı: bölünmüş oynat tuşu; beyaz bizim hikâye, sarı izleyicinin seçtiği son.
- Ad ve biyografi: `profil.txt`
- YouTube üst kapağı: `youtube/ust-kapak.jpg` (`cephe.py` çizer, `ust-kapak.js` yazıyı koyar). Kanal geneli içindir, diziye özel öge konmaz.
- Kapak kalıbı: `node kapak.js <bölüm>/kapak.json`. Bütün kapaklar logo renklerinde (siyah, kırık beyaz, sarı).
- Son Sipariş 1. bölüm: `../videolar/hikaye/1-son-siparis`. Yayınlandı. Oylama: GİR / KAÇ.

## Yeni dizi: Bebek Telsizi
- 1. bölüm "Baban Uyudu", seçim DÖN / KOŞ. Dosyalar: `../videolar/hikaye/2-bebek-telsizi/` (3D sahneler `kaynak/oda3d.py`).
- Seslendirmeli hâli hazır (81 sn). Yeniden kurmak için: `MUZIK=... BAS=20 ./yap.sh ses.mp3`. Yorumlardaki DÖN ve KOŞ sayısı bekleniyor.
- Hepsini Callum (Eleven v4) okudu; kadının üç fısıltısı `ses_isle.py` ile telsiz sesine çevrildi.

## Sıradaki iş
1. Yorumlardaki GİR ve KAÇ sayısını kullanıcıdan al.
2. Kazanan yolun 2. bölüm metnini ver, kullanıcı ElevenLabs'te (Callum sesi) seslendirip göndersin.
3. Videoyu, kapağı ve açıklamayı teslim et.

Dizinin tam planı (sonu içerir) herkese açık olan bu repoya konmaz: `../videolar/hikaye/gizli/` git dışında tutulur.

## Video nasıl yapılıyor
- `metin.txt` (satır satır), `cumlecik.json` (ses parçalarının başı, sonu, sözü), `bosluk.json` (ek duraklar)
- `hazirla.sh <klasör>`: 3D kareleri açar, ara kareleri üretir, müziği indirir; sonra yazdığı `yap.sh` komutunu çalıştır
- Yeni 3D kareler: `kaynak/sahne3d.py` (Blender 5.3.1, `pip install bpy==5.3.1`, Python 3.13, CPU; kare başına 45 sn civarı). Ayakkabı: `AYK=kaynak/shoe.glb`
- Kurgu: `sahne.html`, `sahne.js`; ses tasarımı `ses.py`; motor `../videolar/seri/ortak`
- Kontrol: kareleri tam boyda gör, sesi `ortak/dinle.py` ile yazıya dök, yükseklik -14 LUFS

## 1. bölümden notlar
- ElevenLabs kaydında 100 Hz uğultu vardı, `ses_isle.py` siliyor.
- Ekranda sayfa numarası, ilerleme çubuğu ve etiket yok. Altyazı üstte, y=236.
- Seçim ekranı büyük iki kelime: GİR beyaz, KAÇ kırmızı.
- Açıklamada müzik ve model isimleri kalır (CC BY 4.0).
