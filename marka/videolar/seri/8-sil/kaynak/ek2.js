const {chromium}=require('playwright');(async()=>{const b=await chromium.launch({args:['--no-proxy-server']});const p=await b.newPage({viewport:{width:720,height:1280},deviceScaleFactor:1.5});await p.goto('http://localhost:8080');await p.waitForTimeout(1500);let n=0;const s=()=>p.screenshot({path:`../kay/ek/${String(++n).padStart(4,'0')}.jpg`,type:'jpeg',quality:90});
await s();const i=await p.$$('input[type=file]');await i[0].setInputFiles('f/kiz.jpg');await p.waitForTimeout(2000);
const sl=await p.$('[role=slider]');await sl.focus();for(let k=0;k<4;k++)await p.keyboard.press('ArrowRight');
const r=await p.evaluate(()=>{const c=document.querySelector('canvas').getBoundingClientRect();return[c.x,c.y,c.width/1080]});console.log(r);const T=(x,y)=>[r[0]+x*r[2],r[1]+y*r[2]];
const yol=async P=>{await p.mouse.move(...T(...P[0]));await p.mouse.down();for(let j=1;j<P.length;j++)for(let k=1;k<=3;k++){await p.mouse.move(...T(P[j-1][0]+(P[j][0]-P[j-1][0])*k/3,P[j-1][1]+(P[j][1]-P[j-1][1])*k/3));await s()}console.log('boya',n);await p.mouse.up();await p.mouse.move(...T(700,1420));for(let k=0;k<3;k++){await p.waitForTimeout(200);await s()}await p.waitForTimeout(15500);await s();console.log('sonuc',n)};
await p.mouse.move(...T(600,1400));await s();for(let k=1;k<=6;k++){await p.mouse.move(...T(600+180*k/6,1400-265*k/6));await s()}
await yol([[768,1130],[785,1160],[830,1080],[850,1075],[850,1130],[830,1150],[832,1215],[865,1160],[868,1220]]);
await yol([[910,1055],[940,1060],[905,1100],[925,1140],[915,1215],[935,1170],[960,1222]]);
console.log('son',n);await b.close()})()
