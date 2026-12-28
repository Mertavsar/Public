# ses gelmeden önce hece sayısından tahmini kesim; ses gelince kurgu/zaman.py yerine geçer
import json, re
P = [('h1', "Bodrum'da bu süngerciler, bir hayvan için onlarca metre derine iniyordu.", .3), ('h2', "Başlarında bakır başlık, ayaklarında ağır ayakkabılar vardı.", .4), ('rewind', "Baştan anlatayım.", .1),
('hayvan', "O hayvan, banyoda kullanılan doğal deniz süngeri.", .4), ('bitki', "Bitkiye benziyor ama hayvan. Siniri yok, kası yok.", .4), ('suz', "Deniz suyunu içinden geçirip, sudaki minik besinleri süzüyor.", .4),
('soru1', "Peki süngerciler bu hayvanı nasıl topluyordu?", .4), ('tas', "Eskiden dalgıç nefesini tutuyor, eline ağır bir taş alıp dibe iniyordu.", .3), ('ip', "Nefesi azalınca ipi çekiyor, teknedekiler onu yukarı alıyordu.", .4),
('skaf', "Sonra skafander geldi, yani başlıklı dalgıç elbisesi.", .3), ('pompa', "Teknedeki pompa, hortumla başlığın içine hava basıyordu.", .3), ('yuru', "Dalgıç, ağır ayakkabılarla dipte yürüyor,", .1), ('topla', "daha uzun süre kalıp, daha çok sünger topluyordu.", .4),
('siyah', "Denizden çıkan sünger koyu renkliydi, neredeyse siyah.", .3), ('yika', "Yıkanıp temizlenince, geriye bu sarı, yumuşak iskeleti kalıyordu.", .3), ('iskele', "Sonra Bodrum'da iskeleye serilip kurutuluyordu.", .4),
('batik', "Bodrumlu süngerciler, Antalya'da Gelidonya Burnu açıklarında, batık bir geminin yükünü de buldu.", .3), ('kulce', "Yükünün çoğu bakır külçeydi.", .3), ('gemi', "Gemi ise yaklaşık üç bin iki yüz yıllıktı.", .4),
('muze', "O yükten çıkan parçalar bugün,", .1), ('kale', "Bodrum Kalesi'ndeki müzede duruyor.", .5),
('soru', "Senin evinde hiç gerçek deniz süngeri oldu mu? Yorumlara yaz.", .3), ('cta', "Videolarımızı paylaşarak ve abone olarak bize destek verebilirsiniz.", .3), ('logo', "Merak ettiysen, tıkla bakalım.", 1.)]
t = 0; C = []; h = lambda s: len(re.findall('[aeıioöuüAEIİOÖUÜ]', s))
for n, s, b in P: d = round((h(s) / 6.3 + b) * 24) / 24; C.append([n, round(t, 5), round(t + d, 5)]); t += d
if __name__ == '__main__':
    q = 0; K = []
    for n, a, b in C:
        if n != 'rewind': d = round((b - a) * 1.06 * 24) / 24; K.append([n, round(q, 5), round(q + d, 5)]); q += d
    json.dump(C, open('tahmin.json', 'w')); json.dump(K, open('cut.json', 'w')); open('../ses/metin.txt', 'w').write(' '.join(s for _, s, _ in P)); print(len(C), round(t, 1), 'sn', sum(h(s) for _, s, _ in P), 'hece', round(q * 24), 'kare')
