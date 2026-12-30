# ses gelmeden önce hece sayısından tahmini kesim; ses gelince kurgu/zaman.py yerine geçer
import json, re
P = [('h1', "Sivas Kangal'da bu balıklar insan derisi yiyor, biliyor muydun?", .5), ('h2', "Elini suya soktuğunda, etrafını böyle sarıyorlar.", .4), ('rewind', "Baştan anlatayım.", .1),
('harita', "Burası, Kangal ilçe merkezinin kuzeydoğusundaki Balıklı Kaplıca.", .3), ('kaplica', "Bir dere vadisinin içinde, sıcak suyunda balık yaşayan bir yer.", .4), ('otuzbes', "Su, yaz kış yaklaşık otuz beş derece.", .3), ('dayan', "Pek çok balık bu sıcaklığa dayanamıyor.", .3),
('iki', "Ama burada iki tür yaşıyor: Kangal balığı ve beni balığı.", .3), ('baska', "İkisi de yalnız buraya özgü değil, başka akarsularımızda da var.", .3), ('neden', "Peki bu balıklar neden insana yaklaşıyor?", .4),
('yosun', "Kangal balığı doğada en çok, taşların üstündeki minik yosunlarla besleniyor.", .3), ('az', "Sıcak havuzlarda ise doğal besin çok az.", .3), ('deri', "İnsan suya girince, derisi onlar için kolay bir besin oluyor.", .4), ('nasil', "Peki bunu nasıl yapıyorlar?", .3),
('beni', "Beni balığı, deriyi sert ağız hareketleriyle didikliyor.", .3), ('kangal', "Kangal balığı ise, yumuşamış deriyi yiyor.", .3), ('agiz', "Kangal balığının ağzı, başının altında.", .3), ('disk', "Ağzının hemen altındaki yapışkan diskle taşlara tutunuyor.", .4),
('fark', "Peki deredeki akrabalarından farkları ne?", .3), ('dere', "Kangal balığı, kaplıcanın yakınındaki serin derede de yaşıyor.", .3), ('boy', "Ama kaplıcadakiler, deredekilerden daha kısa kalıyor.", .4),
('park', "Bugün burası bir tabiat parkı.", .3), ('kapan', "Yani dışarıda kar yağarken bile, bu küçük balıklar sıcak suda yüzüyor.", .4),
('soru', "Sen elini bu suya sokar mıydın? Yorumlara yaz.", .3), ('cta', "Videolarımızı paylaşarak ve abone olarak bize destek verebilirsiniz.", .3), ('logo', "Merak ettiysen, tıkla bakalım.", 1.)]
t = 0; C = []; h = lambda s: len(re.findall('[aeıioöuüAEIİOÖUÜ]', s))
for n, s, b in P: d = round((h(s) / 6.3 + b) * 24) / 24; C.append([n, round(t, 5), round(t + d, 5)]); t += d
if __name__ == '__main__':
    q = 0; K = []
    for n, a, b in C:
        if n != 'rewind': d = round((b - a) * 1.06 * 24) / 24; K.append([n, round(q, 5), round(q + d, 5)]); q += d
    json.dump(C, open('tahmin.json', 'w')); json.dump(K, open('cut.json', 'w')); open('../ses/metin.txt', 'w').write(' '.join(s for _, s, _ in P)); print(len(C), round(t, 1), 'sn', sum(h(s) for _, s, _ in P), 'hece', round(q * 24), 'kare')
