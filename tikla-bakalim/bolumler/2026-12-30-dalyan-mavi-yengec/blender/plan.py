# ses gelmeden önce hece sayısından tahmini kesim; ses gelince kurgu/zaman.py yerine geçer
import json, re
P = [('h1', "Dalyan'daki bu mavi yengecin anavatanı, Atlantik'in öbür yakası.", .3), ('h2', "Peki bu tür, binlerce kilometre öteden buraya nasıl geldi?", .4), ('rewind', "Baştan anlatayım.", .1),
('asil', "Mavi yengeç, Amerika'nın Atlantik kıyılarında yaşayan bir tür.", .3), ('belirsiz', "Akdeniz'e nasıl ulaştığı ise kesin bilinmiyor.", .4), ('gemi', "Bir görüşe göre, gemilerin denge suyuyla taşındı.", .3), ('birak', "Başka bir ihtimal de, insanların onu bilerek bırakmış olması.", .4), ('kiyi', "Bugün Ege ve Akdeniz kıyılarımızda görülüyor.", .4),
('soru1', "Peki Dalyan'da nasıl yaşayabiliyor?", .3), ('kanal', "Dalyan kanalları, Köyceğiz Gölü'nü denize bağlıyor.", .3), ('karis', "Gölün tatlı suyu ile denizin tuzlu suyu burada buluşuyor.", .3), ('yasa', "Mavi yengeç de hem tuzlu, hem az tuzlu suda yaşayabiliyor.", .4),
('kurek', "En arkadaki iki bacağı kürek gibi yassı,", .1), ('yuz', "bunları çevirerek yüzüyor.", .4),
('goc', "Çiftleşen dişi, yumurtlamak için daha tuzlu suya gidiyor.", .3), ('yumurta', "Bir dişi, milyonlarca yumurta taşıyabiliyor.", .3), ('yavru', "Yavrular denizde gelişiyor, sonra lagünlere doğru geri dönüyor.", .4),
('ag', "Balıkçı ağına takıldığında, kıskaçlarıyla ağı parçalayabiliyor.", .3), ('sofra', "Ama aynı yengeç, bugün Dalyan'da sofralara da geliyor.", .3), ('tur', "Tekne turlarında, onu yakalamayı deneyenler de oluyor.", .4),
('sonuc', "Nasıl geldiği hâlâ kesin değil. Ama Atlantik'in mavi yengeci, bugün Dalyan'da yaşıyor.", .5),
('soru', "Sen hiç mavi yengeç gördün mü? Yorumlara yaz.", .3), ('cta', "Videolarımızı paylaşarak ve abone olarak bize destek verebilirsiniz.", .3), ('logo', "Merak ettiysen, tıkla bakalım.", 1.)]
t = 0; C = []; h = lambda s: len(re.findall('[aeıioöuüâAEIİOÖUÜ]', s))
for n, s, b in P: d = round((h(s) / 6.3 + b) * 24) / 24; C.append([n, round(t, 5), round(t + d, 5)]); t += d
if __name__ == '__main__':
    q = 0; K = []
    for n, a, b in C:
        if n != 'rewind': d = round((b - a) * 1.06 * 24) / 24; K.append([n, round(q, 5), round(q + d, 5)]); q += d
    json.dump(C, open('tahmin.json', 'w')); json.dump(K, open('cut.json', 'w')); open('../ses/metin.txt', 'w').write(' '.join(s for _, s, _ in P)); print(len(C), round(t, 1), 'sn', sum(h(s) for _, s, _ in P), 'hece', round(q * 24), 'kare')
