"""Browser test for the Call Navigator: every county x every 'What you're hearing' phrase x Medi-Cal answer,
both note types and the MHO message. Fails on page errors, 'undefined'/'null'/'NaN' in output, or missing sections."""
import asyncio, pathlib, os, sys, json
from playwright.async_api import async_playwright
PAGE = (pathlib.Path(__file__).resolve().parent / "dist/call-navigator.html").as_uri()
JS = r"""
async () => {
  const N = window.__nav, $ = s => document.querySelector(s), errs = []; let n = 0;
  const click = (k, v) => document.querySelector(`.chip[data-k="${k}"][data-v="${CSS.escape(v)}"]`).click();
  const counties = [...$('#county').options].map(o => o.value).filter(Boolean);
  const said = [...document.querySelectorAll('.chip[data-k=said]')].map(b => b.dataset.v);
  for (const c of counties) for (const mc of ['Yes','No','Unsure']) for (const s of said) {
    $('#county').value = c; $('#county').dispatchEvent(new Event('input'));
    if (N.sel('mc') !== mc) click('mc', mc);
    click('said', s);
    const cards = document.querySelectorAll('#list .card');
    for (const card of [...cards].slice(0, 2)) for (const a of ['Referral Placed','Info Given','Sent via MHO']) card.querySelector(`[data-act="${a}"]`).click();
    for (const t of ['note','assess']) { const x = N.note(t); n++;
      if (/undefined|null|NaN|\[object/.test(x)) errs.push(`bad text ${c}|${s}|${t}`);
      for (const h of ['Specialized Heart Monitoring and Care','Reason for encounter:','ASSESSMENT','INTERVENTION','PLAN','TEAM COORDINATION','Care Team: 855-320-5200']) if (!x.includes(h)) errs.push(`missing ${h} ${c}|${s}|${t}`);
    }
    const m = N.message(); if (/undefined|null|NaN/.test(m)) errs.push(`bad msg ${c}|${s}`);
    if (!cards.length && !/All Resources/.test($('#list').textContent)) errs.push(`no cards or hint ${c}|${s}`);
    // reset this phrase and actions
    click('said', s); N.S.acts = {}; N.S.many = {}; N.S.off = {}; N.S.one = {mode:'Referrals I Can Place', modal:'Phone'}; N.S.needOver = {};
  }
  return {n, errs: errs.slice(0, 30), total: errs.length};
}
"""
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=os.environ.get("CHROME_PATH") or None)
        pg = await b.new_page(viewport={"width": 1400, "height": 1000})
        pe = []; pg.on("pageerror", lambda e: pe.append(str(e)))
        await pg.goto(PAGE); r = await pg.evaluate(JS)
        print(f"Notes built: {r['n']}  Errors: {r['total']}  Page errors: {len(pe)}")
        for e in r["errs"] + pe[:10]: print(" ", e)
        await b.close()
        sys.exit(1 if r["total"] or pe else 0)
asyncio.run(main())
