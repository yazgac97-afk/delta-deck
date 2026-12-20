# Cold-load and view timings for docs/VERIFICATION_REPORT.md. Usage: python3 tools/perf.py
import asyncio, json, statistics
from pathlib import Path
from playwright.async_api import async_playwright
URL=(Path(__file__).resolve().parent.parent / "app" / "index.html").as_uri()
async def one(b):
    ctx=await b.new_context(bypass_csp=True,viewport={"width":1440,"height":900}); pg=await ctx.new_page()
    t0=await pg.evaluate("Date.now()") if False else None
    await pg.goto(URL); await pg.wait_for_function("window.__dd !== undefined")
    r={}
    r["load_ms"]=await pg.evaluate("performance.now()")
    r["formulas_ms"]=await pg.evaluate("(()=>{const t=performance.now(); __dd.go('formulas'); return performance.now()-t})()")
    r["detail_ms"]=await pg.evaluate("(()=>{const t=performance.now(); DDFormulas.open('ben-bsm'); return performance.now()-t})()")
    r["today_ms"]=await pg.evaluate("(()=>{const t=performance.now(); __dd.go('today'); return performance.now()-t})()")
    r["study_ms"]=await pg.evaluate("(()=>{const t=performance.now(); __dd.go('study'); return performance.now()-t})()")
    await pg.evaluate("__dd.go('search')"); 
    r["search_first_ms"]=await pg.evaluate("(()=>{const i=document.querySelector('#sq'); const t=performance.now(); i.value='vega'; i.dispatchEvent(new Event('input',{bubbles:true})); return performance.now()-t})()")
    r["sim_1000x63_ms"]=await pg.evaluate("(()=>{const t=performance.now(); DDLab.simulate({S0:100,K:100,T:0.25,r:0.03,vi:0.2,vr:0.2,mu:0.05,steps:63,paths:1000,side:-1,seed:1}); return performance.now()-t})()")
    r["heap_mb"]=await pg.evaluate("performance.memory ? performance.memory.usedJSHeapSize/1048576 : null")
    await ctx.close(); return r
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--allow-file-access-from-files","--enable-precise-memory-info"])
        runs=[await one(b) for _ in range(5)]
        await b.close()
    out={k: round(statistics.median([r[k] for r in runs]),1) for k in runs[0] if runs[0][k] is not None}
    print(json.dumps(out))
asyncio.run(main())
