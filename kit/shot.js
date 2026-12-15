// pratinjau adegan: node kit/shot.js page.html outprefix W H [wait_ms]
const {chromium}=require('playwright');(async()=>{const [,,page,out,W,H,ms]=process.argv;
const b=await chromium.launch();const p=await b.newPage({viewport:{width:+W,height:+H}});
await p.goto('file://'+require('path').resolve(page));await p.waitForTimeout(800);
const n=await p.evaluate(()=>document.querySelectorAll('.scene').length);
for(let k=0;k<n;k++){await p.evaluate(k=>__player.go(k),k);await p.waitForTimeout(+(ms||3500));await p.screenshot({path:`${out}${String(k+1).padStart(2,'0')}.png`});}
await b.close();})();
