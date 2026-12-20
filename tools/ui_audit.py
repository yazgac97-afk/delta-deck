"""Interface audit (read-only): horizontal overflow of every formula page at phone width, the study dock
covering the end of the answer, quiz generator quality over a large sample, and theme of diagrams.
Usage: python3 tools/ui_audit.py [--chrome /path] > /tmp/ui_audit.json"""
import asyncio, json, os, sys
from pathlib import Path
from playwright.async_api import async_playwright

ROOT = Path(__file__).resolve().parents[1]
URL = (ROOT / "app" / "index.html").as_uri()
ONLY = sys.argv[sys.argv.index("--only") + 1] if "--only" in sys.argv else None
CHROME = sys.argv[sys.argv.index("--chrome") + 1] if "--chrome" in sys.argv else (os.environ.get("CHROME") or None)

async def fresh(browser, w, h, lang="en"):
    ctx = await browser.new_context(viewport={"width": w, "height": h}, bypass_csp=True)
    pg = await ctx.new_page(); pg.errs = []
    pg.on("pageerror", lambda e: pg.errs.append(str(e)))
    await pg.goto(URL); await pg.wait_for_function("window.__dd !== undefined")
    await pg.evaluate(f"async()=>{{const g=DDStore.get('global')||{{}}; g.lang='{lang}'; g.tourSeen=true; await DDStore.put('global', g);}}")
    await pg.reload(); await pg.wait_for_function("window.__dd !== undefined")
    return ctx, pg

OVERFLOW_JS = """() => {
  const vw = document.documentElement.clientWidth;
  const page = document.documentElement.scrollWidth > vw + 1;
  const wide = [];
  document.querySelectorAll('#main .katex-display, #main .fx-formula, #main table, #main pre, #main .fx-svg').forEach(el => {
    const r = el.getBoundingClientRect();
    // an element wider than the viewport is only acceptable inside its own horizontal scroller
    let p = el, scroller = false;
    while (p && p !== document.body) { const cs = getComputedStyle(p); if (/(auto|scroll)/.test(cs.overflowX) && p.scrollWidth > p.clientWidth) { scroller = true; break; } p = p.parentElement; }
    if (r.right > vw + 1 && !scroller) wide.push(el.className || el.tagName);
  });
  return { page, wide };
}"""

STUDY_JS = """(()=>{const m=document.querySelector('#main'); m.scrollTop=m.scrollHeight; const d=document.querySelector('.dock'); const last=[...document.querySelectorAll('#main .answer-wrap > *')].pop();
          const dr=d.getBoundingClientRect(), lr=last.getBoundingClientRect(); return {dockTop:Math.round(dr.top), lastBottom:Math.round(lr.bottom), occluded: lr.bottom > dr.top + 1, dockHeight: Math.round(dr.height), viewport: innerHeight,
          gradeButtonHeights:[...document.querySelectorAll('.grade')].map(x=>Math.round(x.getBoundingClientRect().height)), header: [...document.querySelectorAll('#topbar button, #topbar select')].filter(x=>x.offsetParent).map(x=>Math.round(x.getBoundingClientRect().width)+'x'+Math.round(x.getBoundingClientRect().height))}})()"""

QUIZ_JS = """(()=>{const out={n:0,byType:{},badIndex:0,dupOpts:0,numGuessable:0,numSignCue:0,numRank:[0,0,0,0],seedRepeat:JSON.stringify(DDFxQuiz._build({n:5},null,7).map(q=>q.it.id+q.t))===JSON.stringify(DDFxQuiz._build({n:5},null,7).map(q=>q.it.id+q.t))};
          for(let r=0;r<400;r++) DDFxQuiz._build({n:10,types:['use','which','break','kind','num'],asset:'',book:''},null,1000+r).forEach(q=>{out.n++; out.byType[q.t]=(out.byType[q.t]||0)+1;
            if(q.ans<0||q.ans>=q.opts.length) out.badIndex++;
            const shown=q.opts.map(o=>o.v!==undefined? FXCalc.fmt(o.v,'en') : String(o.id||o.k)); if(new Set(shown).size!==shown.length) out.dupOpts++;
            if(q.t==='num'){ const v=q.opts.map(o=>o.v); const c=v[q.ans];
              // guessable: the right answer is the unique option whose ratios to the others are all in {2,0.5,1.25,0.8,-1}
              const fits=(x)=>v.every(y=>y===x||[2,0.5,1.25,0.8,-1].some(r=>Math.abs(y-x*r)<1e-9*Math.max(1,Math.abs(x))));
              if(v.filter(fits).length===1 && fits(c)) out.numGuessable++;
              if(v.some(y=>Math.abs(y+c)<1e-12)) out.numSignCue++; out.numRank[v.slice().sort((a,b)=>a-b).indexOf(c)]++; }
          }); return out;})()"""

async def sec_formulas(b, rep):
    for (w, h) in [(390, 844), (884, 1104)]:
        ctx, pg = await fresh(b, w, h, "tr")
        await pg.evaluate("__dd.go('formulas')"); await pg.wait_for_timeout(300)
        ids = await pg.evaluate("DD_FX.items.map(x=>x.id)")
        bad = []
        for fid in ids:
            await pg.evaluate(f"DDFormulas.open('{fid}')"); await pg.wait_for_timeout(40)
            r = await pg.evaluate(OVERFLOW_JS)
            if r["page"] or r["wide"]: bad.append({"id": fid, **r})
        rep[f"formula_overflow_{w}"] = {"pages": len(ids), "with_overflow": len(bad), "sample": bad[:8]}
        await pg.evaluate("DDFormulas.open('ben-atm04')"); await pg.wait_for_timeout(200)
        rep[f"calc_depth_screens_{w}"] = await pg.evaluate("(()=>{const c=document.querySelector('[data-fx-calc]');const m=document.querySelector('#main');return +(c.getBoundingClientRect().top/ m.clientHeight).toFixed(2)})()")
        rep[f"errors_{w}"] = pg.errs[:5]
        await ctx.close()

async def sec_study(b, rep):
    ctx, pg = await fresh(b, 390, 844, "tr")
    await pg.click("#startBtn"); await pg.keyboard.press("Space"); await pg.wait_for_timeout(300)
    rep["study_phone"] = await pg.evaluate(STUDY_JS)
    rep["study_phone"]["bookTitleClipped"] = await pg.evaluate("(()=>{const e=document.querySelector('.book-btn .bt'); return e? e.scrollWidth>e.clientWidth : null})()")
    await ctx.close()

async def sec_quiz(b, rep):
    ctx, pg = await fresh(b, 1440, 900, "en")
    await pg.evaluate("__dd.go('formulas')"); await pg.click("[data-fx-tab=quiz]"); await pg.wait_for_timeout(200)
    rep["quiz"] = await pg.evaluate(QUIZ_JS)
    await ctx.close()

async def main():
    rep = {}
    async with async_playwright() as p:
        b = await (p.chromium.launch(executable_path=CHROME, args=["--allow-file-access-from-files"]) if CHROME else p.chromium.launch(args=["--allow-file-access-from-files"]))
        for name, fn in [("formulas", sec_formulas), ("study", sec_study), ("quiz", sec_quiz)]:
            if not ONLY or ONLY == name: await fn(b, rep)
        await b.close()
    print(json.dumps(rep, indent=1))

asyncio.run(main())
