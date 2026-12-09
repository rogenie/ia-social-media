const {chromium}=require('playwright');const fs=require('fs');
const F="/tmp/fonts",D=process.env.KIT_DIR||"/tmp/kitpromo"; // needs flatlay.jpg (from site public/images/safety-kit) in D, writes D/out/s1-5.png
const css=`@font-face{font-family:Inter;src:url(file://${F}/Inter.ttf)}@font-face{font-family:Emo;src:url(file://${F}/NotoColorEmoji.ttf)}@font-face{font-family:Cinzel;src:url(file://${F}/Cinzel.ttf)}
*{box-sizing:border-box}body{margin:0;width:1080px;height:1920px;font-family:Inter,Emo;background:#14110e;color:#f4efe6;overflow:hidden;position:relative}
.ad{position:absolute;top:400px;left:96px;width:804px;text-align:center;font-size:32px;font-weight:600;color:#14110e}.ad span{background:#e2c39a;padding:14px 30px;border-radius:40px}
.wrap{position:absolute;inset:500px 180px 390px 96px;display:flex;flex-direction:column;justify-content:center}
.big{font-size:80px;font-weight:800;line-height:1.08}.mid{font-size:52px;font-weight:700;line-height:1.18}.sm{font-size:38px;line-height:1.3;color:#e2c39a}
.bub{background:#e4dcfb;color:#111;font-size:50px;font-weight:600;line-height:1.2;padding:44px 52px;border-radius:60px;margin:18px 0;align-self:flex-end;max-width:880px}
.call{text-align:center}.call .who{font-size:100px;font-weight:800}.call .lbl{font-size:44px;color:#c4a574;letter-spacing:4px;font-family:Cinzel}
.btns{display:flex;justify-content:space-around;margin-top:70px;font-size:110px}
.src{font-size:34px;color:#c4a574;margin-top:40px}
.step{font-size:60px;font-weight:800;margin:26px 0}.step b{color:#e2c39a}
img{width:100%;border-radius:40px;margin:30px 0}
.gold{color:#e2c39a}.k{font-family:Cinzel;color:#c4a574;font-size:46px;letter-spacing:4px}`;
const AD='<div class="ad"><span>#ad · Intelligentia Antiqua makes this product</span></div>';
const S=[
`<div class="wrap call"><div class="lbl">INCOMING CALL</div><div class="who">“Mom” 📞</div><div class="bub" style="align-self:center;margin-top:90px">“honey I need $800 right now, don’t tell anyone” 😰</div><div class="btns">🔴 🟢</div></div>`,
`<div class="wrap"><div class="big">POV: it sounds <span class="gold">EXACTLY</span> like her 😳</div><div class="mid" style="margin-top:70px">plot twist: in one study, listeners took AI voice clones for the real person <span class="gold">80%</span> of the time 🫠</div><div class="src">Source: International AI Safety Report 2026</div></div>`,
`<div class="wrap"><div class="k">THE FREE FIX 👇</div><div class="step"><b>1.</b> Hang up</div><div class="step"><b>2.</b> Call back a number you already saved</div><div class="step"><b>3.</b> Ask the family code word</div><div class="sm" style="margin-top:40px">costs $0. do it tonight.</div></div>`,
`<div class="wrap"><div class="mid">so we made it fridge-official ✨</div><img src="data:image/jpeg;base64,${fs.readFileSync(D+"/flatlay.jpg").toString("base64")}"><div class="sm">4 write-in code-word cards · call-back magnet · 6 webcam covers</div><div class="src" style="font-size:28px">Product mockup; final kit may vary slightly.</div></div>`,
`<div class="wrap"><div class="k">FAMILY AI SAFETY KIT</div><div class="big" style="margin:30px 0">get yours 🛒</div><div class="mid gold">tap the link in bio 🔗</div><div class="sm" style="margin-top:60px">the plan is free. the cards are a convenience 💅</div></div>`];
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
for(let i=0;i<S.length;i++){await p.setContent(`<html><head><style>${css}</style></head><body>${AD}${S[i]}</body></html>`);await p.waitForFunction(()=>[...document.images].every(i=>i.complete&&i.naturalWidth>0));await p.waitForTimeout(300);await p.screenshot({path:`${D}/out/s${i+1}.png`});}
await b.close();})();
