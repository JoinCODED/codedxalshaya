const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch({ executablePath: process.env.CHROME || undefined });
  for (const [w,h] of [[1440,810],[1920,1080]]) {
    const p = await b.newPage({ viewport: { width: w, height: h } });
    for (const L of ['','-ar']) for (const d of [1,2,3]) {
      await p.goto(`${process.env.BASE||'http://localhost:8777'}/coded-alshaya-day-${d}-deck${L}.html`); await p.waitForTimeout(300);
      const n = await p.evaluate(() => document.querySelectorAll('.slide').length);
      const bad = [];
      for (let i = 0; i < n; i++) {
        const o = await p.evaluate(() => {
          const s = document.querySelector('.slide.active');
          const navTop = document.querySelector('.deck-nav').getBoundingClientRect().top;
          let bottom = 0, right = 0, left = 0;
          s.querySelectorAll('*').forEach(e => {
            if (e.closest('.snotes,.blob,.bg-grid,.cv2-bg,.cv2-vig,.shapewrap:not(.on)')) return;
            if (e.children.length) return;           // leaf elements only
            const r = e.getBoundingClientRect(); if (!r.height || !r.width) return;
            bottom = Math.max(bottom, r.bottom); right = Math.max(right, r.right); left = Math.min(left, r.left);
          });
          return { id: s.id, over: Math.round(bottom - (navTop - 8)), wide: Math.round(Math.max(right - innerWidth, -left)) };
        });
        if (o.over > 0 || o.wide > 0) bad.push(`${i+1}:${o.id}(+${o.over}${o.wide>0?' wide+'+o.wide:''})`);
        await p.keyboard.press('ArrowRight'); await p.waitForTimeout(30);
      }
      console.log(`${w}x${h} day${d}${L}: ${bad.length ? bad.join(' ') : 'all fit'}`);
    }
  }
  await b.close();
})();
