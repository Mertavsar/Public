# Karar Masası

- `karar-masasi.html`: yorum yazana gidecek tek dosya. Çift tıklayınca açılır, içinde her şey var, dışarıdan bir şey çekmez.
- `beyin.txt` hızlı masa, `uzman/*.txt` derin analiz metinleri, `uzmanlar.json` karakterlerin görünüşü ve sözleri.
- `insan.js` karakter modeli, `masa.js` oda ve animasyon, `masa.html` sayfa. `./yap.sh` hepsini tek dosyada birleştirir.
- `node sinav.js pc|tel|duz|engel`: bütün düğmelere basan sınav (duz = 3 boyut açılmayan cihaz, engel = açılır pencere kapalı).
- Kullanıcının isteği: masa asla "kesin/garanti" demez, yanılabileceğini söyler; kullanıcı masada oturur, kendi gözünden bakar; soru sorulunca hepsi birden çalışır.
- Denenmedi: gerçek claude.ai sohbeti, gerçek telefon.

## Masanın içinden cevap
- Claude içindeki sayfa: https://claude.ai/artifact/HiaeBA1arv7SC6KEuBWUHa (özel; herkese açmayı kullanıcı Paylaş menüsünden yapar). `sample` yeteneği açık, soran kişinin kendi Claude hakkını kullanır.
- Aynı `karar-masasi.html` iki yerde de çalışır: Claude içinde cevap masada çıkar, indirilen dosyada Claude yeni sekmede açılır.
- `node icerde.js pc|tel|duz deneme/masada-cevap.md`: sahte Claude ile iç sınav.
- Güncellerken: `./yap.sh`, sınavlar, sonra aynı sayfaya index.html olarak yeniden yayınla.
