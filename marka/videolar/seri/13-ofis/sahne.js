// Goruntuler gercek Studyo Ofisi sayfasindan cekildi (kaynak/cek.js). Burada yalnizca siralama, yazi ve ses var.
window.ALTTOP=t=>1340;
kur(async()=>{const G='/gecici/ofis/k/',L=await(await fetch('/gecici/ofis/liste.json')).json();
 L.forEach(([ad,a,b],i)=>{const im=document.createElement('img');$('#film').append(im);goster(im,a,b);klip(im,G+ad+'/',Math.ceil((b-a)*30-1e-6)+1,a,30);if(i&&ad!='a3'&&ad!='a4'&&!/^a2|^c[123]|e[12]/.test(ad))ses(a-.06,'vu',.55);else if(i)ses(a,'tik',1.2)});
 const at=k=>L.find(x=>x[0]==k);
 // Giris: ilk kare yuz + hareket + yazi, ilk saniyede kesim, sonra hizli geri cekilme
 goster('#ust',0,S(3));goster('#bas',0,S(1));goster('#bas3',S(2)+.35,S(3));tl.fromTo('#bas',{scale:1.09},{scale:1,duration:.35,ease:'power3.out'},0);pat('#bas3',S(2)+.35,{dr:0,s:.85,y:30,ses:'pop',ease:'back.out(1.6)'});
 ses(0,'gum',.9);for(const q of[.18,.42,.6,.95,1.2,1.42,1.7])if(q<S(1)-.1)ses(q,'kap',.8);ses(S(1)-.05,'vu',1.1);ses(S(1)+.9,'gum',.6);
 const d=at('d1'),n=d[2]-d[1];for(let i=0;i<14;i++)ses(d[1]+i*n*.72/14,'tik',.9);ses(d[1]+n*.86,'kap',1);
 ses(at('f')[1]+.05,'pir',.6);
 const h=at('h1');ses(h[1]+(h[2]-h[1])*.45,'pop',.5);
 goster('#son',S(15),Z.dur);pat('#son',S(15),{dr:0,s:.8,y:50,ses:'damga',ease:'back.out(1.5)'});
});
