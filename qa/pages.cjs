const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch({ executablePath: process.env.CHROME || undefined }); const ctx = await b.newContext({ viewport:{width:1440,height:810} });
  const errs=[]; const r={};
  for (const u of ['index.html','coded-alshaya-day-1.html','coded-alshaya-day-2.html','coded-alshaya-day-3.html','coded-alshaya-day-1-deck.html','coded-alshaya-day-2-deck.html','coded-alshaya-day-3-deck.html','coded-alshaya-day-1-lab.html','coded-alshaya-day-2-lab.html','coded-alshaya-day-3-lab.html'].flatMap(f=>[f,f.replace('.html','-ar.html')])) {
    const p = await ctx.newPage(); p.on('pageerror', e => errs.push(u+' '+e.message)); p.on('console', m => { if (m.type()==='error') errs.push(u+' console '+m.text()); });
    await p.goto((process.env.BASE||'http://localhost:8777')+'/'+u, {waitUntil:'load'}); await p.waitForTimeout(300);
    if (/deck(-ar)?\.html$/.test(u)) { await p.goto((process.env.BASE||'http://localhost:8777')+'/'+u+'#s8'); await p.reload(); await p.waitForTimeout(200); await p.keyboard.press('t'); await p.keyboard.press('n'); await p.waitForTimeout(150);
      r[u]=await p.evaluate(()=>document.getElementById('ex-time').textContent+' | notes '+document.getElementById('notesOv').classList.contains('on')); }
    await p.close();
  }
  console.log(JSON.stringify(r)); console.log('ERRORS', errs); await b.close();
})();
