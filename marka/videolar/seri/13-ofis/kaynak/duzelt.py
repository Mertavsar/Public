# Oturus ve esya duzeltmesi: arkaliklar ters, dizler duz, langirt kollari govdenin icindeydi
import sys
p=sys.argv[1];s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a);s=s.replace(a,b)
r('const couch = grp(X(205), Z(722), -Math.PI / 2)','const couch = grp(X(205), Z(722), Math.PI / 2)')
r('({ x: 205, y, ry: -PI / 2, pose: "game"','({ x: 194, y, ry: -PI / 2, pose: "game"')
r('bag1.rotation.y = .4 + Math.PI; bag2.rotation.y = -.4 + Math.PI;','bag1.rotation.y = .4; bag2.rotation.y = -.4;')
r('0, .42, -.2, { s: [1, .8, .7], r: 1 }','0, .42, -.36, { s: [1, .8, .6], r: 1 }',2)
r('{ x: 620, y: 712, ry: .4','{ x: 624, y: 717, ry: .4');r('{ x: 700, y: 782, ry: -.4','{ x: 696, y: 787, ry: -.4');r('via: [[760, 782]]','via: [[760, 787]]')
r('y: 686, ry: 0, pose: "foos"','y: 666, ry: 0, pose: "foos"');r('y: 764, ry: PI, pose: "foos", lane: 345, via: [[345, 764]]','y: 784, ry: PI, pose: "foos", lane: 345, via: [[345, 784]]')
r('aL.rotation.x = aR.rotation.x = -1.35; aL.rotation.z = -.25','aL.rotation.x = aR.rotation.x = -1.0; aL.rotation.z = -.25')
r('const ch = grp(0, -.5, Math.PI, g)','const ch = grp(0, -.9, Math.PI, g)');r('Z(405)','Z(410)',2 if s.count('Z(405)')==2 else 3)
r('setPose(bossP, "boss", t, .51)','setPose(bossP, "boss", t, .54)')
r('sitH: sl.pose === "game" ? .45 : sl.pose === "phone" ? .33 : 0','sitH: sl.pose === "game" ? .54 : sl.pose === "phone" ? .47 : 0')
r('new THREE.CapsuleGeometry(.075, .48, 4, 10), M(s.pant)); leg.position.y = -.32; leg.castShadow = true; p.add(leg); box(p, .14, .08, .24, "#2b2733", 0, -.72, .04, { rad: .035 });',
 'new THREE.CapsuleGeometry(.075, .26, 4, 10), M(s.pant)); leg.position.y = -.21; leg.castShadow = true; p.add(leg); const kn = new THREE.Group(); kn.position.y = -.34; p.add(kn); p.userData.kn = kn; const sh = new THREE.Mesh(new THREE.CapsuleGeometry(.072, .22, 4, 10), M(s.pant)); sh.position.y = -.11; sh.castShadow = true; kn.add(sh); box(kn, .14, .08, .24, "#2b2733", 0, -.38, .04, { rad: .035 });')
r('aL.rotation.z = .25; P.head.rotation.x = .38; P.body.rotation.x = -.25; break; }\n  }\n','aL.rotation.z = .25; P.head.rotation.x = .38; P.body.rotation.x = -.1; break; }\n  }\n  const ks = sitH && kind !== "x"; if (ks) lL.rotation.x = lR.rotation.x = kind === "phone" ? -1.25 : -1.42; P.legs.forEach(l => { l.userData.kn.rotation.x = ks ? -l.rotation.x - P.body.rotation.x : 0; });\n')
open(p,'w').write(s)
