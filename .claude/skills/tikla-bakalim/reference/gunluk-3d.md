# Günlük 3D video sistemi (balıkçılık / deniz) — konu → seçim → ses → video

Kullanıcının istediği akış (2026-12-20): **her sabah konu başlıkları gelir, kullanıcı
"şunu yap" der, gerisi otomatik.** Her sahne konuya özel çizilir (kalıp sahne yok).
Örnek bölüm: `tikla-bakalim/bolumler/2026-12-20-dalyan/` (film.html = tam film).

## A. Sabah (zamanlanmış görev) — sadece konu listesi
1. `git fetch origin claude/viral-video-editing-n4kvkh && git checkout` o dal.
2. `reference/dersler.md` ve `reference/kimlik.md` oku. `tikla-bakalim/bolumler/` altında
   işlenmiş konuları listele; tekrar önerme.
3. 5 konu bul: balıkçılık, deniz, av yöntemi, balık davranışı, mevsim. WebSearch +
   (kredi varsa) vidIQ outlier. Kullanıcının ölçütleri (2026-12-20):
   - **Türkiye'de ilgi çekecek:** Türkiye'den yer, balık, gelenek veya herkesin sofrasına
     dokunan bir şey. "Bunu bilmiyordum" dedirten ilginç bilgi; sıradan ansiklopedi konusu değil.
   - **Dalyan videosu tarzı:** "nasıl çalışıyor / neden böyle" sorusu, 3D'de gösterilecek
     bir mekanizma, geri sarmalı kanca düzenine oturan konu.
   - **Sponsorluk/ortaklık potansiyeli:** konunun doğal bir sektörü olsun (olta-av
     malzemesi, tekne/motor/elektronik, balık restoranı ve balıkçı, su ürünleri markası,
     kooperatif, belediye/turizm, dalış, outdoor giyim). Marka adı verme, reklam gibi
     yazma; sadece hangi sektörün ilgisini çekeceğini not et.
   - Kimseyi kötülemeden anlatılabilmesi (kimlik.md, en öncelikli) ve mevsime uygunluk.
4. Listede **en az bir konu şaşırtıcı** olmalı: kullanıcı "hayretler içinde kalacağım"
   dedi. Sıradan beş konu gönderme; bulamadıysan aramaya devam et.
5. Tek mesaj: her konu için **hook başlığı (en etkili hali) + neden tutar (tek satır) +
   sponsor olabilecek sektör + ana kaynak**. En güçlüsünü işaretle. Video üretme,
   kullanıcının seçimini bekle.

## B. Kullanıcı konu seçince
1. **Araştırma:** kaynak tablosu (K1…) → `analiz.md`. Kaynaksız bilgi yok; görselle
   doğrulanamayan şekil "varsayım" diye not edilir ve teslimde söylenir.
2. **Metin:** ElevenLabs v3 etiketli paragraflar, sayılar yazıyla, `seslendirme.txt`.
   Kanca düzeni: iki kısa cümle → "Baştan anlatayım." (geri sarma) → merak soruları →
   cevap sonda → döngü. Paylaş+abone "Baştan anlatayım"dan hemen sonra, yorum sorusu sonda (dersler.md 2026-12-31).
   Kapanış: "Merak ettiysen, tıkla bakalım." Yasak kalıplar: kimlik.md.
   Metni kullanıcıya göster; sesi beklerken sahnelere başla,
   ama balıkçıyı/yöntemi kötüleyen tek cümle varsa dur ve sor.
   **Anlatım omurgası (kullanıcı kararı 2026-12-21, KESİN):** metin profesyonel bir anlatıcı gibi
   giriş → gelişme → sonuç sırasıyla ilerler. Giriş: kim/ne, nerede, başlangıç durumu tek cümlede
   ("Balık denizde yaşıyor."). Gelişme: olaylar zaman sırasıyla, her cümlede **özne açık** (kim
   yapıyor: balık mı, balıkçı mı), her adım bir öncekine "sonra / bu yüzden" ile bağlı; atlanan
   adım yok. Sonuç: baştaki soru tek net cümleyle cevaplanır. Yazdıktan sonra kontrol: konuyu hiç
   bilmeyen biri "kim, nereden, nereye, neden" sorularını metinden cevaplayabiliyor mu? Bir coğrafi
   ya da fiziksel bağlantı (göl–nehir–deniz, kanal, kapak) varsa adıyla söylenir.
   Kullanıcının sözü: "her videonun hikayesi giriş, gelişme ve sonuç. Bağlantılı olsun. Hiçbir içerik
   havada kalmasın." Açılan her soru ve verilen her bilgi videonun içinde bir yere bağlanır; cevapsız
   soru, açıklanmayan terim, yarım kalan olay olmaz.
   Sebep: dalyan videosunda "balığı kim denize bırakıyor?" ve Bafa videosunda "göl kapalı, nasıl
   denize gidiyor?" yorumları geldi; ikisi de metinde atlanan bir adımdı.
3. **Ses — kullanıcıdan gelir (karar 2026-12-20):** "Sesi ben sana atarım." Metni
   ElevenLabs'e yapıştırmaya hazır ver (Tarık Ali, v4, etiketli: `[excited]`, `[curious]`,
   `[warm]`; kancada ve sürprizlerde `[excited]`) ve **ses dosyasını bekle; kendin ses
   üretme.** Ses gelince `ses/vo.mp3` → `viral-edit/scripts/sentalign.py` ile kelime
   zamanları → altyazı. Beklerken dünya ve sahneleri tahmini zamanla çizmeye başla.
   ElevenLabs API bağlantısı kullanıcı isteğiyle iptal edildi (2026-12-20); kurma, önerme.
4. **Kalıp:** `bash tikla-bakalim/3d-kit/kur.sh <bölüm>/3d` (three.js, font, harita, logo,
   sesler bağlanır). `film.html`i dalyan bölümünden kopyalayıp **dünyayı ve sahneleri
   yeniden yaz**; ortak kısımlar (altyazı, abone kartı, beğeni, geri sarma, harita,
   yorum balonu, logo, geçişler) kalır. `tl.json` = `{END, ch:[altyazı parçaları]}`.
5. **Sahne kuralları:** her cümlenin kendi sahnesi; aynı açı üst üste gelmez; her şey
   kadrajda; altyazı y=1420, üstüne etiket binmez; renkler karışmaz (balık sudan sonra
   çizilir); son kare = ilk kare.
6. **Kontrol:** `node cap.cjs at t1,t2,… k/` ile sahne başına 1 kare → tek kontak
   sayfası → bak, düzelt. Sonra `node cap.cjs frames A B fr/` (4 parça paralel), ffmpeg 30 fps.
7. **Ses miksi:** dalyan `mix.sh` örnek. Müzik kısık + ortam sesi + olay sesleri,
   geri sarma sesi `sfx/gerisar.mp3` **−11 dB, ≤1,05 sn**. Hedef −14 LUFS; ölç ve yaz.
   Yeni ses gerekiyorsa Freesound CC0, kaynağı `SESLER.md`'ye.
8. **Teslim (tek mesaj):** video + başlık + kapak promptu (bizim format: başlık, kırmızı
   eğik bant iki satır, %65 genişlik, %58–82 yükseklik) + anket metni + doğrulanamayan
   noktalar. Video dosyası commit edilmez. **Ses gelir gelmez** `ses/vo.mp3` + kelime zamanları, metin,
   analiz ve `3d/` kodu commit + push edilir (2026-12-21: push edilmeyen bölüm başka
   oturumdan alınamadı). Teslimden önce son hali tekrar push et.

## Sınırlar
- Video izlenemiyor, ses dinlenemiyor: sadece kare ve seviye ölçümü. Bunu teslimde söyle.
- Yeni dünya çizimi + render tek oturumda ~1–2 saat sürer.
