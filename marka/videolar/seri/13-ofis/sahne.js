// Goruntuler gercek Studyo Ofisi sayfasindan cekildi (kaynak/cek.js). Burada yalnizca siralama, yazi ve ses var.
window.ALTTOP=t=>1340;
kur(async()=>{const G='/gecici/ofis/k/',L=await(await fetch('/gecici/ofis/liste.json')).json();
 L.forEach(([ad,a,b],i)=>{const im=document.createElement('img');$('#film').append(im);goster(im,a,b);klip(im,G+ad+'/',Math.ceil((b-a)*30-1e-6)+1,a,30);if(i>7&&!/^c[123]|e[12]/.test(ad))ses(a-.06,'vu',.55);else if(i)ses(a,'tik',1.2)});
 const at=k=>L.find(x=>x[0]==k);
 // Giris: ilk kare yuz + hareket + yazi, ilk saniyede kesim, sonra hizli geri cekilme
 goster('#ust,#bas',0,S(1));tl.fromTo('#bas',{scale:1.09},{scale:1,duration:.35,ease:'power3.out'},0);
 ses(0,'gum',.9);ses(W(0,3)-.05,'vu',.8);for(let q=S(1)+.1;q<S(2)-.15;q+=.27)ses(q,'kap',.7);ses(S(2),'pop',.8);ses(S(3),'gum',.8);ses(S(4),'vu',.7);ses(W(4,2),'vu',.7);ses(S(5)-.05,'vu',1.1);ses(S(5)+.85,'gum',.6);
 const d=at('d1'),n=d[2]-d[1];for(let i=0;i<14;i++)ses(d[1]+i*n*.72/14,'tik',.9);ses(d[1]+n*.86,'kap',1);
 ses(at('f')[1]+.05,'pir',.6);
 const h=at('h1');ses(h[1]+(h[2]-h[1])*.45,'pop',.5);
 goster('#son',S(17),Z.dur);pat('#son',S(17),{dr:0,s:.8,y:50,ses:'damga',ease:'back.out(1.5)'});
});
