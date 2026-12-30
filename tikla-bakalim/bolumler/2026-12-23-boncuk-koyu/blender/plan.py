# sahne -> cümle eşlemesi; ses yokken süre heceden tahmin edilir (6,2 hece/sn), çekime %18 pay eklenir
import json
P = [('h1', "Burası Marmaris'te köpekbalıklarının buluştuğu koy."), ('h2', "Ve gelenlerin çoğu dişi."), ('cta', "Baştan anlatayım. Videolarımızı paylaşarak ve abone olarak bize destek verebilirsiniz."),
 ('koy2', "Gökova Körfezi'nde küçük bir koy, adı Boncuk Koyu."), ('gelis', "Buraya kum köpekbalıkları geliyor."), ('boy', "Boyları iki metreyi buluyor."), ('yuzgec', "Onları sırtlarındaki kocaman yüzgeçten tanıyorsun."), ('gece', "Dipte balık, vatoz ve kalamar arıyorlar, en çok da gece."), ('soru', "Peki neden hep bu koy?"),
 ('kamera', "Araştırmacılar koyu iki yıl boyunca su altından izledi."), ('kis', "Kışın tek tük görünüyorlar."), ('isin', "Su on sekiz dereceyi geçince gruplar oluşuyor."), ('kalabalik', "En kalabalık zaman mayıs ve haziran."), ('disi', "Gelenlerin çoğu da yetişkin dişi."), ('begen', "Buraya kadar işine yaradıysa bir beğen bırak."),
 ('foto', "Bilim insanları köpekbalıklarını tek tek fotoğrafladı."), ('kimlik', "Bulgulara göre aynı dişiler,"), ('donus', "yıllar sonra yine aynı koya dönüyor."), ('ureme', "Peki burada ne yapıyorlar? Boncuk Koyu onların üreme alanı."), ('dogur', "Bu köpekbalığı yumurtlamıyor, doğuruyor."), ('hamile', "Hamileliği dokuz ay ile bir yıl arasında sürüyor."), ('yavru', "Yavrusu doğduğunda yarım metreden uzun."),
 ('ayril', "Temmuz ve ağustosta dişiler koydan ayrılıyor olabilir."), ('nerede', "Nerede doğurdukları henüz kesin bilinmiyor. Belki koyun derinlerinde,"), ('baska', "belki başka bir yerde."), ('izle', "Bugün koyu su altı kameraları gece gündüz izliyor."), ('final', "Sence nereye gidiyorlar? Yorumlara yaz."), ('logo', "Merak ettiysen, tıkla bakalım.")]
if __name__ == '__main__':
    t = 0; C = []; met = open('../ses/metin.txt', encoding='utf-8').read(); assert ' '.join(x for _, x in P).split() == met.split(), 'metin uyuşmuyor'
    for n, x in P:
        d = sum(c in 'aeıioöuüAEIİOÖUÜ' for c in x) / 6.2 + .22 * sum(c in '.,?' for c in x); d = max(1.6, round(d * 1.18 * 12) / 12) + (.6 if n == 'logo' else 0); C.append([n, round(t, 4), round(t + d, 4)]); t += d
    json.dump(C, open('cut.json', 'w')); print(round(t, 1), 'sn', round(t * 24), 'kare'); print({c[0]: round(c[2] - c[1], 1) for c in C})
