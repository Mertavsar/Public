# ses gelmeden önce hece sayısından tahmini kesim; ses gelince kurgu/zaman.py yerine geçer
import json, re
P = [('h1', "Bu balık denizden gelip Fırtına Deresi'ne tırmanıyor.", .2), ('h2', "Ama küçükken bambaşka görünüyordu.", .5), ('rewind', "Baştan anlatayım.", .1),
('ad', "Adı Karadeniz alası. Onu görmek kolay değil.", .3), ('rize', "Burası Rize, Fırtına Deresi.", .3), ('vadi', "Balık bu serin derede doğuyor.", .3), ('dogum', "Çakılların arasında, yumurtadan çıkıyor.", .3), ('benek', "Küçükken üstü kırmızı ve siyah benekli.", .3), ('yavru', "Bir ile üç yıl arası derede büyüyor.", .3), ('acaba', "Peki bu küçük balık, tuzlu denizde nasıl yaşayacak?", .4),
('hazir', "Önce vücudu değişiyor.", .3), ('gumus', "Benekleri soluyor, rengi gümüşe dönüyor.", .4), ('iner', "Hazır olunca, akıntıyla Karadeniz'e iniyor.", .3), ('deniz', "Denizde başka balıklarla besleniyor", .1), ('buyu', "ve hızla büyüyor.", .4), ('neden', "Peki denizde büyüyen balık, neden dereye geri dönüyor?", .4),
('cunku', "Çünkü yumurtalarını denize değil, dereye bırakıyor.", .3), ('agiz', "Dere ağzında yeniden tatlı suya alışıyor.", .3), ('tirman', "Sonra akıntıya karşı yukarı çıkıyor.", .2), ('engel', "Önüne çıkan engelleri aşıyor.", .4), ('kazi', "Dişi, kuyruğuyla çakılları kazıyor.", .2), ('ort', "Yumurtalarını bırakıp üstünü örtüyor.", .3), ('don', "Sonra da denize geri dönüyor.", .4),
('hepsi', "Peki bu yolculuğa hepsi çıkıyor mu? Hayır.", .3), ('kalan', "Bazıları denize hiç inmiyor.", .3), ('omur', "Ömür boyu derede kalıyor, beneklerini hiç kaybetmiyor.", .4), ('ikisi', "Yani küçük benekli balıkla kocaman gümüş balık,", .2), ('ayni', "hayata aynı derede başlamış olabiliyor.", .5),
('soru', "Sizin orada bu balığa ne derler? Yorumlara yaz.", .3), ('cta', "Videolarımızı paylaşarak ve abone olarak bize destek verebilirsiniz.", .3), ('logo', "Merak ettiysen, tıkla bakalım.", 1.)]
t = 0; C = []; h = lambda s: len(re.findall('[aeıioöuüAEIİOÖUÜ]', s))
for n, s, b in P: d = round((h(s) / 6.3 + b) * 24) / 24; C.append([n, round(t, 5), round(t + d, 5)]); t += d
if __name__ == '__main__':
    # rewind sahnesi render edilmez (kurguda gerçek kareler tersten oynar); her sahneye ses oynarsa diye %6 pay
    q = 0; K = []
    for n, a, b in C:
        if n != 'rewind': d = round((b - a) * 1.06 * 24) / 24; K.append([n, round(q, 5), round(q + d, 5)]); q += d
    json.dump(K, open('cut.json', 'w')); json.dump(C, open('tahmin.json', 'w')); open('../ses/metin.txt', 'w').write(' '.join(s for _, s, _ in P)); print(len(C), round(t, 1), 'sn', sum(h(s) for _, s, _ in P), 'hece', round(q * 24), 'kare')
