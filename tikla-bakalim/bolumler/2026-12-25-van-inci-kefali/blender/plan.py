# ses gelmeden önce hece sayısından tahmini kesim; ses gelince kurgu/zaman.py yerine geçer
import json, re
P = [('h1', "Bu balık Van Gölü'nde yaşıyor.", .2), ('h2', "Ama orada doğmuyor.", .7), ('rewind', "Baştan anlatayım.", .1),
('ad', "Adı inci kefali.", .3), ('dunya', "Dünyada yalnızca Van Gölü havzasında yaşıyor.", .3), ('sodali', "Van Gölü, dünyanın en büyük sodalı gölü.", .3), ('alis', "Yetişkin balık bu suya alışkın.", .2), ('yumurta', "Ama yumurtaları için tatlı su gerekiyor.", .3), ('bahar', "Bu yüzden bahar gelip dereler ısınınca,", .1), ('yola', "binlercesi yola çıkıyor.", .3), ('hemen', "Peki göl balığı dereye hemen girebiliyor mu?", .5),
('agiz', "Giremiyor. Önce derenin ağzında bekliyor.", .3), ('hazir', "Vücudu tatlı suya hazırlanıyor.", .3), ('akinti', "Sonra akıntıya karşı yüzmeye başlıyor.", .3), ('kaya', "Önüne kaya çıkarsa,", .1), ('atla', "sudan fırlayıp üstünden atlıyor.", .4), ('cakil', "Yukarıda, sığ suda,", .1), ('yumurtla', "çakılların arasına binlerce yumurta bırakıyor.", .3), ('don', "İşi bitince de göle geri dönüyor.", .5),
('arka', "Peki yavrular da hemen arkasından mı gidiyor? Hayır.", .3), ('deney', "Bilim insanları derede doğan yavruları doğrudan göl suyuna koydu.", .2), ('yasa', "Yaşayamadılar.", .5), ('minik', "Çünkü minik bedenleri o suya henüz hazır değildi.", .3), ('buyu', "Önce derede büyüyorlar.", .3), ('guclen', "Güçlenince de akıntıyla birlikte göle iniyorlar.", .3), ('anne', "Anneleri o akıntıya karşı çıkmıştı.", .3), ('ayni', "Yavruları aynı akıntı eve götürüyor.", .5),
('soru', "Sen inci kefalinin göçünü hiç gördün mü? Yorumlara yaz.", .3), ('cta', "Videolarımızı paylaşarak ve abone olarak bize destek verebilirsiniz.", .3), ('logo', "Merak ettiysen, tıkla bakalım.", 1.)]
t = 0; C = []
for n, s, b in P: d = len(re.findall('[aeıioöuüAEIİOÖUÜ]', s)) / 6.3 + b; C.append([n, t, t + d]); t += d
json.dump([c for c in C if c[0] != 'rewind'], open('cut.json', 'w')); print(len(C), round(t, 1), 'sn')
