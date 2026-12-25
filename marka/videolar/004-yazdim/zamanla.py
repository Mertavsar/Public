# Ses kaydindaki parcalari sahneye yerlestirir: zaman.json yazar. (kayitta bas, bit, videoda, metin)
import json
S=[(0,.33,2.08,.12,"Yapay zekayla böyle bir görüntü için"),(0,2.21,3.04,2.00,"altı soru yeter."),
(1,3.48,5.46,3.15,"Sadece “ev” yazarsan ne olur?"),(2,5.61,6.60,5.40,"Gerisini tahmin eder."),(2,7.02,7.73,6.70,"Sen tarif et."),
(3,8.05,8.59,7.92,"Nasıl bir ev?"),(3,9.03,10.12,8.90,"Eski, ahşap."),(4,10.39,10.84,10.95,"Nerede?"),(4,11.12,11.86,11.71,"Deniz kenarında."),
(5,12.37,12.85,13.75,"Ne zaman?"),(5,13.08,13.41,14.53,"Gece."),(6,13.85,14.47,16.40,"Hava nasıl?"),(6,14.74,15.27,17.34,"Yağmurlu."),
(7,15.76,16.60,19.00,"İçeride kim var?"),(7,17.03,17.69,20.15,"Işığı açık,"),(7,17.97,18.74,21.05,"biri yazı yazıyor."),
(8,19.17,19.93,22.40,"Kamera ne yapsın?"),(8,20.11,21.03,23.43,"Yavaşça yaklaşsın."),(9,21.27,21.94,25.00,"Altı soru bu."),(9,22.18,22.61,26.00,"Kaydet,"),(9,22.91,24.71,26.72,"görüntü yaptırırken sırayla cevapla.")]
Z=json.load(open('zaman.json'));Z['dur']=30.0;A=[.1,2.75,5.1,8.9,11.71,14.53,17.34,20.15,23.43,25.3]
for i,l in enumerate(Z['lines']):
    q=[s for s in S if s[0]==i];l['t']=q[0][3];l['a']=A[i];l['d']=round(q[-1][3]+q[-1][2]-q[-1][1]-l['t'],2)
    l['ch']=[dict(s=s[4],a=s[3],b=round(s[3]+s[2]-s[1]+.12,2)) for s in q];l['text']=' '.join(s[4] for s in q)
Z['kesim']=[s[1:4] for s in S];json.dump(Z,open('zaman.json','w'),ensure_ascii=False,indent=1)
