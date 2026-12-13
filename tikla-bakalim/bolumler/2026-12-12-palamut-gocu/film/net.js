// Palamut Hattı: Karadeniz – Boğaz – Marmara – Çanakkale – Ege göç yolu, sekiz yönlü şematik (G = 100 dünya birimi).
// x doğuya, y güneye büyür. Coğrafya şematiktir, ölçekli değildir.
(function () {
const G = 100;
const D = .07; // çapraz kesimlerde paralel hat ofseti
const ST = {
  KDZ: [2, -8.6, 'KARADENİZ', '', 1],
  RMF: [2, -5.6, 'Rumelifeneri', '', 2],
  BOG: [2, -2.8, 'İstanbul Boğazı', '', 1],
  MRM: [-1, 2, 'MARMARA', '', 1],
  CNK: [-3.4, 4.4, 'Çanakkale', '', 2],
  EGE: [-3.4, 8.4, 'EGE', '', 1],
  YUM: [5.2, -8.6, 'Yumurtlama', '', 3],
  BES: [5.2, -11.6, 'Bol yem', '', 3],
};
const LINES = [
  // ilkbahar: Ege'den Karadeniz'e (kuzey yönü)
  { id: 'I', name: 'İlkbahar', bullet: '↑', color: '#0094D8', route: [['EGE', -.1, 0], ['CNK', -.1, -.04], ['MRM', -.07, -.07], [1.9, -1.04], ['BOG', -.1, 0], ['RMF', -.1, 0], ['KDZ', -.1, 0]] },
  // sonbahar: Karadeniz'den Ege'ye (güney yönü) — hikâyenin vurgu rengi
  { id: 'S', name: 'Sonbahar', bullet: '↓', color: '#E3002B', route: [['KDZ', .1, 0], ['RMF', .1, 0], ['BOG', .1, 0], [2.1, -.96], ['MRM', .07, .07], ['CNK', .1, .04], ['EGE', .1, 0]] },
  // yavrular: Karadeniz'de büyüme halkası
  { id: 'Y', name: 'Yavrular', bullet: 'Y', ink: true, color: '#7CC242', route: ['KDZ', 'YUM', 'BES'] },
];
const WATER = [
  { id: 'karadeniz', area: [[-9, -17], [12, -17], [12, -7.4], [3, -7.4], [2.4, -6.8], [1.6, -6.8], [1, -7.4], [-9, -7.4]] },
  { id: 'bogaz', line: [[2, -7.2], [2, .2]], outer: .62, inner: .56 },
  { id: 'marmara', area: [[-3.2, -.2], [1.4, -.2], [1.6, -.4], [2.4, -.4], [2.4, 2.2], [1.6, 3.0], [-2.2, 3.0], [-3.2, 2.0]] },
  { id: 'canakkale', line: [[-1.8, 2.8], [-3.4, 4.4], [-3.4, 6.4]], outer: .5, inner: .44 },
  { id: 'ege', area: [[-11, 6], [-1.6, 6], [-.6, 7], [-.6, 18], [-11, 18]] },
];
function pt(it) {
  if (typeof it === 'string') { const s = ST[it]; if (!s) throw new Error('no station ' + it); return [s[0], s[1]]; }
  if (typeof it[0] === 'string') { const s = ST[it[0]]; if (!s) throw new Error('no station ' + it[0]); return [s[0] + it[1], s[1] + it[2]]; }
  return [it[0], it[1]];
}
const sid = it => typeof it === 'string' ? it : (typeof it[0] === 'string' ? it[0] : null);
function expand(route) {
  const out = [], ids = []; let diagFirst = false;
  for (const it of route) {
    if (it === '/') { diagFirst = true; continue; }
    const p = pt(it);
    if (out.length) {
      const a = out[out.length - 1], dx = p[0] - a[0], dy = p[1] - a[1], ax = Math.abs(dx), ay = Math.abs(dy);
      if (ax > 1e-6 && ay > 1e-6 && Math.abs(ax - ay) > 1e-6) {
        const d = Math.min(ax, ay), sx = Math.sign(dx), sy = Math.sign(dy);
        const bend = diagFirst ? [a[0] + sx * d, a[1] + sy * d] : [p[0] - sx * d, p[1] - sy * d];
        out.push(bend); ids.push(null);
      }
    }
    out.push(p); ids.push(sid(it)); diagFirst = false;
  }
  return { pts: out, ids };
}
window.NET = { G, ST, LINES, WATER, LINKS: [], pt, sid, expand };
})();
