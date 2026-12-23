// Arabic pages: leftover English, broken links, answer checks, the language button.
const { chromium } = require('playwright');
const BASE = process.env.BASE || 'http://localhost:8777';
const P = ['index','coded-alshaya-day-1','coded-alshaya-day-2','coded-alshaya-day-3','coded-alshaya-day-1-deck','coded-alshaya-day-2-deck','coded-alshaya-day-3-deck','coded-alshaya-day-1-lab','coded-alshaya-day-2-lab','coded-alshaya-day-3-lab'];
// Claude's own button names, product names and codes stay in English
const OK = /^(claude|coded|alshaya|copilot|microsoft|artifacts?|word|excel|powerpoint|pdf|xlsx|docx|pptx|png|zip|csv|skill|md|name|description|map|kwd|usd|eur|utc|gmail|google|calendar|outlook|teams|sharepoint|onedrive|office|windows|mac|win|fn|esc|space|settings|profile|memory|your|new|chat|projects?|customize|skills|scheduled|task|create|with|run|now|add|content|upload|text|instructions|knowledge|pro|max|team|enterprise|hr|bd|fin|eng|adm|rics|iosh|nebosh|crm|download|capabilities|code|execution|and|file|creation|connectors|support|com|ar|kw|get|started|writing|prompts|in|laser|pg|up|dn|page|down|usb|ali|english|phase|mba|pmp|faq)$/i;
(async () => {
  const b = await chromium.launch({ executablePath: process.env.CHROME || undefined }); const p = await (await b.newContext({ viewport:{width:1440,height:810} })).newPage();
  let bad = 0; const links = new Set(); const say = (...a) => { bad++; console.log(...a); };
  for (const n of P) {
    await p.goto(`${BASE}/${n}-ar.html`); await p.waitForTimeout(200);
    const r = await p.evaluate(() => ({ dir: document.documentElement.dir, html: document.documentElement.lang,
      txt: [...document.querySelectorAll('body *:not(script):not(style)')].flatMap(e => [...e.childNodes].filter(c => c.nodeType === 3).map(c => c.textContent.trim())).filter(Boolean),
      js: typeof TASKS !== 'undefined' && Array.isArray(TASKS) && TASKS[0] && TASKS[0].flow ? JSON.stringify(TASKS, (k,v) => ['opts_','key','by','href','h','norm','when'].includes(k) ? undefined : v) : '',
      hrefs: [...document.querySelectorAll('a[href]')].map(a => a.getAttribute('href')), sw: document.querySelector('.lang-sw')?.getAttribute('href') }));
    if (r.dir !== 'rtl' || r.html !== 'ar') say(n, 'not rtl/ar');
    if (r.sw !== n + '.html') say(n, 'language button goes to', r.sw);
    const words = {}; const src = r.txt.join('\n') + '\n' + r.js.replace(/\\n/g, ' ').replace(/"(?!\w+":)[A-Z][\w &-]*":/g, '');
    for (const w of src.replace(/https?:\S+|[\w-]+\.(xlsx|pdf|png|zip|pptx|docx|html|com|kw)\b|<[^>]+>|"\w+":|[a-z]+(-[a-z]+)+/g, ' ').match(/[A-Za-z]{3,}/g) || []) if (!OK.test(w)) words[w] = (words[w] || 0) + 1;
    if (Object.keys(words).length) console.log(n, 'English words to look at:', JSON.stringify(words));
    r.hrefs.concat([...r.js.matchAll(/(?:[\w-]+)\.(?:xlsx|pdf|png|zip|pptx|docx)/g)].map(m => m[0])).forEach(h => links.add(h));
    await p.goto(`${BASE}/${n}.html`); const e = await p.evaluate(() => document.querySelector('.lang-sw')?.getAttribute('href')); if (e !== n + '-ar.html') say(n, 'English button goes to', e);
  }
  for (const l of links) { if (/^(#|https?:|mailto:)/.test(l)) continue; const c = await p.request.get(`${BASE}/${l.split('#')[0]}`); if (!c.ok()) say('broken link', l); if (!/-ar\.|^coded|^index/.test(l)) say('English file', l); }
  console.log('external:', [...links].filter(l => /^http/.test(l)).join(' '));
  // answer checks, typed the way an Arabic reader types them
  await p.goto(`${BASE}/coded-alshaya-day-1-lab-ar.html`);
  const ck = await p.evaluate(() => { const out = []; const T = (t, i) => TASKS[t].flow.filter(s => s.answer)[i].answer;
    const has = (a, v, o) => { const nk = typeof a.norm === 'object' ? a.norm[o] : a.norm; const h = Array.isArray(a.h) ? a.h : a.h[o]; return h.includes(fnv(norm(v, nk))); };
    for (const v of ['4,550,000','٤٬٥٥٠٬٠٠٠','4,550,000 د.ك','د.ك 4550000']) out.push([v, has(T(2,0), v)]);
    for (const v of ['14 يوليو','١٤ يوليو 2026','14/7','14 July']) out.push([v, has(T(2,1), v)]);
    for (const [o,v] of [['HR','فرص النمو'],['HR','Growth Opportunities'],['Finance','٦٬٢٥٠'],['BD','17,964 د.ك'],['Engineering','٧'],['Admin','40']]) out.push([v, has(T(3,0), v, o)]);
    for (const v of ['4','٤']) out.push([v, has(T(4,0), v)]); out.push(['11,264.000', has(T(4,1), '١١٬٢٦٤٫٠٠٠ د.ك')]);
    out.push(['wrong answer refused', !has(T(2,0), '4720000') && !has(T(3,0), 'الرضا العام', 'HR')]); return out; });
  ck.filter(x => !x[1]).forEach(x => say('answer check fails:', x[0]));
  console.log(bad ? bad + ' problems' : 'Arabic pages OK'); await b.close();
})();
