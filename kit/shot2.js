const {chromium}=require('playwright');(async()=>{const [,,page,out,W,H,ms,only]=process.argv;
const b=await chromium.launch();const p=await b.newPage({viewport:{width:+W,height:+H}});
await p.goto('file://'+require('path').resolve(page));await p.waitForTimeout(800);
await p.addStyleTag({content:'button,#play,.play,#start{display:none!important}'});
const n=await p.evaluate(()=>document.querySelectorAll('.scene').length);
for(let k=0;k<n;k++){if(only&&!only.split(',').includes(String(k+1)))continue;await p.evaluate(k=>__player.go(k),k);await p.waitForTimeout(+(ms||3500));await p.screenshot({path:`${out}${String(k+1).padStart(2,'0')}.png`});}
await b.close();})();
