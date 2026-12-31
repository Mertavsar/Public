s=open('asil.html').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a);s=s.replace(a,b)
r('https://cdn.jsdelivr.net/npm/three@0.169.0/','/package/',2)
i=s.index('<link rel="stylesheet" href="https://fonts');s=s[:i]+'''<style>@font-face{font-family:Fredoka;src:url(/fr/package/files/fredoka-latin-ext-wght-normal.woff2);font-weight:300 700;unicode-range:U+0100-02BA,U+1E00-1E9F}@font-face{font-family:Fredoka;src:url(/fr/package/files/fredoka-latin-wght-normal.woff2);font-weight:300 700}</style>'''+s[s.index('>',i)+1:]
# etiket boyu kayit icin ayarlanabilir; sahnenin kendisi degismez
r('const h = .03; sp.scale.set(h * c.width / c.height, h, 1);','const h = .03; sp.userData.b=[h*c.width/c.height,h]; sp.scale.set(h * c.width / c.height, h, 1);')
r('function resize() {','function resize() { if (window.__kayit) return;')
r('const d = new Date(), h = d.getHours()','const d = new Date(Date.now() - (window.__sabah || 0)), h = d.getHours()')
i=s.rindex('</script>');s=s[:i]+'''
window.O={THREE,scene,camera,controls,renderer,people,az,azS,safa,bossP,state,STAFF,X,Z,AN,renderCards,renderOrders,setFeed:f=>{feed=f;renderFeed()},drawSky,ready,view,planAziz,setSize(w,h){view.style.height=h+'px';renderer.setPixelRatio(1);renderer.setSize(w,h);camera.aspect=w/h;camera.updateProjectionMatrix()}};
'''+s[i:]
open('ofis.html','w').write(s)
