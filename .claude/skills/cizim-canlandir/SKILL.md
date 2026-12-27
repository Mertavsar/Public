---
name: cizim-canlandir
description: Kağıda çizilmiş bir karakteri (çocuk çizimi, çöp adam, canavar, robot) fotoğrafından alıp hareket eden videoya çevirir. Kullanıcı bir çizim fotoğrafı yükleyip "bunu canlandır", "hareket ettir", "zıplat", "dans ettir", "el sallasın", "yürüsün", "çocuğumun çizimi oynasın" dediğinde kullan. Turns a photo of a child's drawing into a short animation.
---

# Çizimi canlandır

Çizimi yeniden çizmezsin. Fotoğraftaki kalem izleri neyse o hareket eder.

## Adımlar

1. **Fotoğrafa bak.** Resmin piksel boyutunu öğren (`PIL.ImageOps.exif_transpose` uygulanmış hâli). Karakterin eklem yerlerini gözünle bul.
2. **`eklem.json` yaz.** Birim, o boyuttaki piksel. `sol` ve `sag` resme bakanın solu ve sağıdır.

```json
{
  "kutu": [x0, y0, x1, y1],
  "eklemler": {
    "kafa": [x, y], "boyun": [x, y], "kalca": [x, y],
    "sol_omuz": [x, y], "sol_dirsek": [x, y], "sol_el": [x, y],
    "sag_omuz": [x, y], "sag_dirsek": [x, y], "sag_el": [x, y],
    "sol_kalca": [x, y], "sol_diz": [x, y], "sol_ayak": [x, y],
    "sag_kalca": [x, y], "sag_diz": [x, y], "sag_ayak": [x, y]
  }
}
```

   - `kutu` karakterin çevresidir. Kağıdın dışını, masayı, parmağı ve başka çizimleri dışarıda bırak, karakterin çevresinde biraz boş kağıt kalsın. Çizim fotoğrafın kenarına değiyorsa daha geniş bir fotoğraf iste, yoksa eldekiyle devam et.
   - `kafa` başın ortası, `boyun` kolların hizasının ortası, `kalca` bacakların birleştiği yerin ortasıdır.
   - Omuz kolun gövdeye değdiği, `sol_kalca` ve `sag_kalca` bacağın gövdeden çıktığı noktadır.
   - `el` bilek ile parmakların birleştiği yer, `ayak` bilektir. Düz çizilmiş kolda dirsek, düz bacakta diz tam ortadadır. Yüz gövdenin üstündeyse `kafa` tepeye, `boyun` kol hizasına gelir.
   - Etek ya da elbise varsa `kalca` belin ortası, `sol_kalca` ve `sag_kalca` bacağın etekten çıktığı yerdir.
   - Olmayan uzvu (üç noktasını birden) yazma.
3. **Kontrol et.** Betik bu skill'in klasöründedir, tam yolunu kullan. Gerekenler: `numpy`, `Pillow`, `ffmpeg`.

```bash
python3 canlandir.py foto.jpg eklem.json --kontrol kontrol.png
```

   `kontrol.png` dosyasını aç. Karakter aydınlık, kağıt karanlık görünmeli; kırmızı çizgiler kolların ve bacakların içinden geçmeli. Eklem kaymışsa JSON'u düzelt. Karakterin parçası karanlıkta kaldıysa `--esik 14`, kağıt lekesi aydınlandıysa `--esik 32` dene. Düzelene kadar tekrarla. **Seçtiğin `--esik` değerini video komutuna da yaz**, yoksa varsayılan değere döner.
4. **Videoyu yap.** `--hareket`: `salla` (el sallar), `zipla`, `dans`, `yuru`. Kullanıcı söylemediyse `dans`.

```bash
python3 canlandir.py foto.jpg eklem.json --hareket zipla --cikti zipla.mp4
```

   `--sure 6` saniyeyi belirler, altı saniyelik video bir dakika kadar sürer. `yuru` ekrana soldan girer, sağdan çıkar. `salla` sağ kolu oynatır; el saça ya da başka bir çizgiye çarpıyorsa `--kol sol` ver. ffmpeg yoksa GIF yazar.
5. **Bak, sonra ver.** Kareleri tek resimde topla: `ffmpeg -i zipla.mp4 -vf "fps=2,scale=300:-1,tile=4x3" -frames:v 1 bak.png`. Kol kopmuş, gövde yırtılmış ya da yüz bozulmuşsa eklemleri düzelt. Sonra videoyu ver.

## Kullanıcıya söyle

- Bu skill düz hareket verir. Üç boyutlu yapmaz, ses eklemez.
- En iyi sonuç: beyaz kağıt, tek karakter, önden duruş, gövdeye değmeyen kollar, gölgesiz fotoğraf.
- Kolu gövdeye yapışık ya da dört ayaklı çizimlerde sonuç bozulabilir. Bozulduysa bunu açıkça söyle.
- Fotoğrafta çocuğun adı, yüzü ya da okulu görünüyorsa paylaşmadan önce uyar.
