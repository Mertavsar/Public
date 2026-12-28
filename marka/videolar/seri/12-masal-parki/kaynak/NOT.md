# Masal Parkı çevresi (Kırşehir, Aşıkpaşa): 3D sahne
- Harita: Overture Maps 2026-12-16.0 (`yer.py` indirir). Binaların yeri ve şekli, yollar, parktaki ağaçlar gerçek. Paylaşımda "© OpenStreetMap katkıcıları, Overture Maps" yazılmalı.
- Tahmin olanlar: kat sayısı, bina renkleri, dükkân adları, park içi yollar, Anka Kuşu'nun parktaki yeri. Kuş, parkın Google Haritalar'daki fotoğrafına bakılarak kodla modellendi.
- Kare: kaynak klasöründe `python sahne.py /tam/yol/x.png 1080 1920 40 sokak 11,54,1.8,60,46,12,26` (kamera x,y,z, hedef x,y,z, mercek), `... kus 0`, `... hava`. bpy 5.3.1, pyarrow, shapely gerekir. `hava` belleği doldurur, tek başına çalıştır.
