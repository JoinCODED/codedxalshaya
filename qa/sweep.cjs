const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch({ executablePath: process.env.CHROME || undefined });
  const p = await (await b.newContext({ viewport: { width: 1280, height: 1000 } })).newPage();
  const errs=[]; p.on('pageerror', e => errs.push(e.message)); const issues=[];
  for (const L of ['','-ar']) for (const d of [1,2,3]) {
    const U=`${process.env.BASE||'http://localhost:8777'}/coded-alshaya-day-${d}-lab${L}.html`;
    await p.goto(U); await p.evaluate(()=>localStorage.clear());
    const n = await p.evaluate(()=>document.querySelectorAll('.nav-item').length);
    for (let t=1;t<=n;t++){
      // try every option of the FIRST choose in the task (covers per-option content), then fill other chooses with defaults
      await p.goto(U+'#t'+t); await p.reload(); await p.waitForTimeout(150);
      const firstOpts = await p.evaluate(()=>{const c=document.querySelector('.chip');if(!c)return [];const k=c.dataset.ck;return [...document.querySelectorAll('.chip[data-ck="'+k+'"]')].map(x=>[k,x.dataset.opt,+x.dataset.multi]);});
      const runs = firstOpts.length ? firstOpts : [[null,null,0]];
      for (const [k,opt,multi] of runs){
        if (k && !multi) { await p.click(`.chip[data-ck="${k}"][data-opt="${opt}"]`); await p.waitForTimeout(80); }
        for (let guard=0; guard<12; guard++){
          const next = await p.evaluate(()=>{const st=[...document.querySelectorAll('.st:not(.locked)')];
            for(const s of st){const chips=[...s.querySelectorAll('.chip')];if(!chips.length)continue;const m=+chips[0].dataset.multi;
              const on=chips.filter(c=>c.classList.contains('on')).length; if((m&&on<m)||(!m&&on===0)){const c=chips.find(c=>!c.classList.contains('on'));return c?[c.dataset.ck,c.dataset.opt]:null;}}
            return null;});
          if(!next)break; await p.click(`.chip[data-ck="${next[0]}"][data-opt="${next[1]}"]`); await p.waitForTimeout(60);
        }
        const res = await p.evaluate(()=>{const v=document.getElementById('view');const txt=v.innerText;
          return {locked:document.querySelectorAll('.st.locked').length,
                  empty:[...document.querySelectorAll('.st-copy,.st-show')].filter(x=>!x.textContent.trim()).length,
                  bad:/\bnull\b|\bundefined\b|\{\{\w+\}\}/.test(txt), title:document.querySelector('.task-h').textContent,
                  emptyStep:[...document.querySelectorAll('.st .st-t')].filter(x=>!x.textContent.trim()).length};});
        if(res.locked||res.empty||res.bad||res.emptyStep) issues.push(`day${d}${L} t${t} [${opt}] ${res.title}: ${JSON.stringify(res)}`);
      }
    }
  }
  // plan fill check
  for (const L of ['','-ar']) {
    await p.goto((process.env.BASE||'http://localhost:8777')+'/coded-alshaya-day-3-lab'+L+'.html#t8'); await p.evaluate(()=>localStorage.clear()); await p.reload(); await p.waitForTimeout(150);
    for (const o of ['FIN-1','ADM-1','BD-2']) { await p.click(`.chip[data-ck="plan"][data-opt="${o}"]`); await p.waitForTimeout(60); }
    const plan = await p.evaluate(()=>[...document.querySelectorAll('.st-copy')].map(x=>x.textContent).join('|'));
    console.log('PLAN'+L+':', plan.slice(0,330));
  }
  console.log('ISSUES:', issues.length ? '\n'+issues.join('\n') : 'none'); console.log('ERRORS:', errs);
  await b.close();
})();
