"""End-to-end acceptance flows through the real interface (Chromium + Playwright).
Usage: python3 tests/e2e/acceptance.py [--chrome /path/to/chrome]
Each check prints PASS/FAIL; exit code 1 on any failure."""
import asyncio, json, os, sys, tempfile
from pathlib import Path
from playwright.async_api import async_playwright

ROOT = Path(__file__).resolve().parents[2]
URL = (ROOT / "app" / "index.html").as_uri()
CHROME = sys.argv[sys.argv.index("--chrome") + 1] if "--chrome" in sys.argv else (os.environ.get("CHROME") or None)
results = []

def check(name, ok, detail=""):
    results.append((name, bool(ok), detail))
    print(("PASS " if ok else "FAIL ") + name + (f" — {detail}" if detail else ""))

async def fresh(browser, w=1440, h=900, init=None, lang="en"):
    ctx = await browser.new_context(viewport={"width": w, "height": h}, accept_downloads=True, bypass_csp=True)
    if init:
        await ctx.add_init_script(init)
    pg = await ctx.new_page()
    pg.errs = []
    pg.on("pageerror", lambda e: pg.errs.append(str(e)))
    await pg.goto(URL); await pg.wait_for_function("window.__dd !== undefined")
    await pg.evaluate(f"async()=>{{const g=DDStore.get('global')||{{}}; g.lang='{lang}'; g.tourSeen=true; await DDStore.put('global', g);}}")
    await pg.reload(); await pg.wait_for_function("window.__dd !== undefined")
    return ctx, pg

async def state(pg):
    return await pg.evaluate("JSON.parse(JSON.stringify(__dd.state()))")

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(executable_path=CHROME, args=["--allow-file-access-from-files"]) if CHROME else await p.chromium.launch(args=["--allow-file-access-from-files"])

        # 1. Books, manifest totals, separate progress, stable ids
        ctx, pg = await fresh(browser)
        manifest = json.loads((ROOT / "app" / "data" / "manifest.json").read_text())
        app_counts = await pg.evaluate("(window.DD_BOOKS).map(b=>[b.code,b.data.chapters.reduce((a,c)=>a+c.cards.length,0),b.data.chapters.length])")
        man = {b["code"]: [b["cards"], b["sets"]] for b in manifest["books"]}
        check("8 books present", len(app_counts) == 8)
        check("app counts match manifest", all(man[c] == [n, s] for c, n, s in app_counts), str(app_counts))
        await pg.click("#startBtn"); await pg.keyboard.press("Space"); await pg.keyboard.press("3"); await pg.wait_for_timeout(300)
        pfe_id = list((await state(pg))["cards"].keys())[0]
        await pg.evaluate("__dd.go('today')")
        for code, n, s in app_counts[1:]:
            await pg.evaluate(f"__dd.switchBook('{code}')"); await pg.wait_for_timeout(150)
            st = await state(pg)
            if st["cards"]:
                check(f"separate progress {code}", False, "unexpected cards"); break
            title = await pg.inner_text(".book-btn .bt")
            if not title:
                check(f"book title {code}", False)
        await pg.evaluate("__dd.switchBook('pfe')"); await pg.wait_for_timeout(150)
        check("progress kept per book", pfe_id in (await state(pg))["cards"])
        await ctx.close()

        # 2. Sessions, limits, empty states, 04:00 rollover with a controlled clock
        clock = "window.__T = new Date(2026, 11, 12, 10, 0).getTime(); window.__ddNow = () => window.__T;"
        ctx, pg = await fresh(browser, init=clock)
        await pg.evaluate("async()=>{__dd.state().settings.newPerDay=2; await __dd.persist();}")
        await pg.evaluate("__dd.go('today')")
        txt = await pg.inner_text("#startBtn")
        check("queued count respects new limit", "2 cards" in txt, txt)
        for _ in range(2):
            await pg.click("#revealBtn") if await pg.query_selector("#revealBtn") else await pg.click("#startBtn")
            if await pg.query_selector("#revealBtn"):
                await pg.click("#revealBtn")
            await pg.keyboard.press("4"); await pg.wait_for_timeout(200)
        body = await pg.inner_text("#main")
        check("empty state explains new-card limit", "new-card limit" in body, body[:120])
        await pg.evaluate("window.__T = new Date(2026, 11, 13, 3, 59).getTime(); __dd.go('today')")
        sm = await pg.inner_text(".counts")
        check("03:59 still the same study day", "2\nStudied today" in sm or "2\nStudied" in sm, sm.replace("\n", " | "))
        await pg.evaluate("window.__T = new Date(2026, 11, 13, 4, 0).getTime(); __dd.go('read'); __dd.go('today')")
        sm = await pg.inner_text(".counts")
        check("04:00 starts a new study day", "0\nStudied today" in sm, sm.replace("\n", " | "))
        # scoped session from Read
        await pg.evaluate("__dd.go('read')")
        await pg.select_option("#chSel", "7")
        await pg.click("#studyCh"); await pg.click("[data-ok]"); await pg.wait_for_timeout(300)
        st = await state(pg)
        cur = st["session"]["cur"]
        check("scoped session stays in chapter 7", cur is not None and cur.startswith("c07"), str(cur))
        check("saved scope unchanged by scoped session", len(st["settings"]["scope"]) == 23)
        await ctx.close()

        # 3. Reveal / rate / undo / duplicate input / write failure / restart / resume
        ctx, pg = await fresh(browser)
        await pg.click("#startBtn")
        hidden_html = await pg.inner_html("#main")
        st = await state(pg); cid = st["session"]["cur"]
        ans = await pg.evaluate(f"(()=>{{for(const b of DD_BOOKS) for(const ch of b.data.chapters) for(const c of ch.cards) if(c.id==='{cid}') return c.a.en.replace(/<[^>]+>/g,'').slice(0,40); }})()")
        check("answer absent from DOM before reveal", ans not in hidden_html and "answer-wrap" not in hidden_html and 'class="ai"' not in hidden_html)
        await pg.keyboard.press("Space"); await pg.wait_for_timeout(200)
        label = await pg.get_attribute(".grade[data-grade='3']", "aria-label")
        await pg.keyboard.press("3"); await pg.keyboard.press("3"); await pg.keyboard.press("3")
        await pg.wait_for_timeout(400)
        st = await state(pg)
        check("rapid duplicate input commits once", len(st["log"]) == 1, f"events={len(st['log'])}")
        saved_ms = st["cards"][cid]["due"] - st["log"][0]["t"]
        check("grade button interval matches saved due", ("10 min" in label and saved_ms == 600000), f"{label} / {saved_ms}")
        await pg.keyboard.press("Control+z"); await pg.wait_for_timeout(300)
        st = await state(pg)
        check("undo restores state, counters and card", cid not in st["cards"] and len(st["log"]) == 0 and st["session"]["cur"] == cid)
        await pg.keyboard.press("Space"); await pg.evaluate("window.__ddFailWrites = true")
        await pg.keyboard.press("3"); await pg.wait_for_timeout(400)
        st = await state(pg); toast = await pg.inner_text("#toast")
        check("write failure leaves state unchanged and says so", cid not in st["cards"] and ("nothing was changed" in toast or "failed" in toast), toast)
        await pg.evaluate("window.__ddFailWrites = false")
        await pg.keyboard.press("2"); await pg.wait_for_timeout(300)
        await pg.reload(); await pg.wait_for_function("window.__dd !== undefined")
        st = await state(pg)
        check("closing right after a grade keeps exactly one event", len(st["log"]) == 1 and cid in st["cards"])
        await pg.click("#startBtn"); await pg.keyboard.press("Space"); await pg.wait_for_timeout(200)
        cur = (await state(pg))["session"]["cur"]
        await pg.wait_for_timeout(400)
        await pg.reload(); await pg.wait_for_function("window.__dd !== undefined")
        btn = await pg.inner_text("#startBtn")
        await pg.click("#startBtn"); await pg.wait_for_timeout(200)
        check("resume mid-card returns to the same card", "Resume" in btn and (await state(pg))["session"]["cur"] == cur, btn)
        await ctx.close()

        # 4. Read / self-test / search do not change the schedule; search restores state
        ctx, pg = await fresh(browser)
        before = json.dumps((await state(pg))["cards"])
        await pg.evaluate("__dd.go('read')"); await pg.click("#stToggle")
        body = await pg.inner_html("#main")
        check("self-test hides answer and diagrams", "answer-wrap" not in body)
        await pg.click("#revealNg"); await pg.keyboard.press("ArrowRight"); await pg.keyboard.press("ArrowRight")
        await pg.keyboard.press("/"); await pg.fill("#sq", "vasicek"); await pg.wait_for_timeout(400)
        n1 = await pg.inner_text("#sCount")
        await pg.click("[data-sc='all']"); await pg.wait_for_timeout(400)
        n_all = await pg.inner_text("#sCount")
        check("all-books search finds Vasicek in the Neftci math book", n_all.split()[0] != "0", n_all)
        await pg.fill("#sq", "oynaklık"); await pg.wait_for_timeout(400)
        n_tr = await pg.inner_text("#sCount")
        await pg.fill("#sq", "σ"); await pg.wait_for_timeout(400)
        n_sig = await pg.inner_text("#sCount")
        check("Turkish and symbol-alias search work", n_tr.split()[0] != "0" and n_sig.split()[0] != "0", f"{n_tr} / {n_sig}")
        await pg.fill("#sq", "put-call parity"); await pg.wait_for_timeout(400)
        await pg.click(".result >> nth=0"); await pg.wait_for_timeout(300)
        await pg.click("text=Back to search"); await pg.wait_for_timeout(300)
        check("back to search restores the query", await pg.input_value("#sq") == "put-call parity")
        check("read, self-test and search left the schedule unchanged", json.dumps((await state(pg))["cards"]) == before)
        await ctx.close()

        # 5/6. Theme and language mid-card keep the revealed card and session
        ctx, pg = await fresh(browser)
        await pg.click("#startBtn"); await pg.keyboard.press("Space")
        cur = (await state(pg))["session"]["cur"]
        await pg.select_option("#themeSel", "contrast"); await pg.click("#topbar [data-lang='tr']")
        st = await state(pg)
        check("theme/language change keeps the card revealed", st["session"]["cur"] == cur and st["session"]["shown"] and await pg.query_selector(".grade") is not None)
        check("contrast theme applied", await pg.evaluate("document.documentElement.dataset.theme") == "contrast")
        await ctx.close()

        # 7. AI: offline/unavailable fallback, failure does not affect study
        stub = """window.neftciAI={keyStatus:()=>Promise.resolve({has:true,tail:'abcd'}),setKey:()=>Promise.resolve({has:true}),
          start:(id,body,cb)=>{window.__lastBody=body; setTimeout(()=>cb('error',{status:404,message:'model not found'}),50)},abort:()=>{},models:()=>Promise.resolve([{id:'m1'}])};"""
        ctx, pg = await fresh(browser, init=stub)
        await pg.click("#startBtn"); await pg.keyboard.press("Space"); await pg.wait_for_timeout(200)
        await pg.click(".ai > summary")
        await pg.click(".ai-ctx > summary"); await pg.wait_for_timeout(100)
        prev = await pg.inner_text(".ai-ctx-body")
        check("AI preview shows exact outgoing context", "Question:" in prev and "Answer:" in prev)
        await pg.click(".ai-tools .ai-tool >> nth=0"); await pg.wait_for_timeout(200)
        asked = await pg.query_selector(".dialog [data-ok]") is not None
        await pg.click(".dialog [data-close]"); await pg.wait_for_timeout(150)
        none_sent = await pg.evaluate("window.__lastBody === undefined")
        await pg.click(".ai-tools .ai-tool >> nth=0"); await pg.wait_for_timeout(200)
        await pg.click(".dialog [data-ok]"); await pg.wait_for_timeout(300)
        check("AI asks once before the first request; nothing sent on no", asked and none_sent)
        err = await pg.inner_text(".ai-thread")
        check("AI model error is reported clearly", "isn't available" in err, err[:120])
        body = await pg.evaluate("JSON.stringify(window.__lastBody)")
        check("AI payload carries no key", "sk-ant" not in body and "apiKey" not in body)
        await pg.keyboard.press("Escape"); await pg.click("#main")
        await pg.keyboard.press("3"); await pg.wait_for_timeout(300)
        check("grading still works after an AI failure", len((await state(pg))["log"]) == 1)
        await ctx.close()
        ctx, pg = await fresh(browser)
        await pg.click("#startBtn"); await pg.keyboard.press("Space"); await pg.click(".ai > summary")
        await pg.click("[data-ai='local']"); await pg.wait_for_timeout(200)
        check("local explanation available without AI", "no AI involved" in await pg.inner_text(".ai-thread"))
        await ctx.close()

        # 8. Backup transfer, duplicate import, malformed file, legacy 1.0.0 migration, scoped reset
        ctx, pg = await fresh(browser)
        await pg.click("#startBtn")
        for g in ("3", "4", "3"):
            if await pg.query_selector("#revealBtn"):
                await pg.keyboard.press("Space")
            await pg.keyboard.press(g); await pg.wait_for_timeout(200)
        src = await state(pg)
        await pg.evaluate("__dd.go('settings')"); await pg.click("#tab-data")
        async with pg.expect_download() as dl:
            await pg.click("#expAll")
        path = str(Path(tempfile.mkdtemp()) / "backup.json")
        await (await dl.value).save_as(path)
        backup = json.loads(Path(path).read_text())
        check("backup v2 written without credentials", backup.get("format") == "delta-deck-backup" and backup.get("version") == 2 and "key" not in json.dumps(backup.get("ai", {})).lower().replace("keystat", ""))
        await ctx.close()
        ctx, pg = await fresh(browser)
        await pg.evaluate("__dd.go('settings')"); await pg.click("#tab-data")
        async with pg.expect_file_chooser() as fc:
            await pg.click("#impBtn")
        await (await fc.value).set_files(path); await pg.wait_for_timeout(300)
        table = await pg.inner_text(".dialog")
        await pg.click("[data-go-imp]"); await pg.wait_for_timeout(300)
        dst = await state(pg)
        check("import preview then merge preserves due/stage", all(dst["cards"][k] == v for k, v in src["cards"].items()), table.split("\n")[0])
        async with pg.expect_file_chooser() as fc:
            await pg.click("#impBtn")
        await (await fc.value).set_files(path); await pg.wait_for_timeout(300)
        await pg.click("[data-go-imp]"); await pg.wait_for_timeout(300)
        check("re-import adds no duplicate events", len((await state(pg))["log"]) == len(src["log"]))
        bad = Path(tempfile.mkdtemp()) / "bad.json"; bad.write_text("{not json")
        async with pg.expect_file_chooser() as fc:
            await pg.click("#impBtn")
        await (await fc.value).set_files(str(bad)); await pg.wait_for_timeout(300)
        check("malformed file rejected without changes", "Import failed" in await pg.inner_text("#toast") and len((await state(pg))["log"]) == len(src["log"]))
        # pre-import restore point (A-12): the import above recorded the previous state; restoring it brings it back
        await pg.evaluate("__dd.go('settings')"); await pg.click("#tab-data"); await pg.wait_for_timeout(200)
        has_undo = await pg.query_selector("#undoImp") is not None and "Undo the last import" in await pg.inner_text("#main")
        await pg.click("#undoImp"); await pg.wait_for_timeout(200)
        async with pg.expect_navigation():
            await pg.click(".dialog [data-ok]")
        await pg.wait_for_function("window.__dd !== undefined"); await pg.wait_for_timeout(300)
        rs = await state(pg)
        check("import can be undone to the state before it", has_undo and rs["log"] == dst["log"] and await pg.evaluate("DDStore.get('preimport')") is None)
        await pg.evaluate("__dd.go('settings')"); await pg.click("#tab-data"); await pg.wait_for_timeout(200)
        await pg.click("#resetBtn"); await pg.fill("#rsWord", "RESET"); await pg.click("#rsGo"); await pg.wait_for_timeout(300)
        check("scoped reset clears this book only", (await state(pg))["cards"] == {})
        await ctx.close()
        legacy = """if(!localStorage.getItem('neftci_pfe_v1')){localStorage.setItem('dd_global',JSON.stringify({lang:'en',theme:'light',book:'pfe'}));
          localStorage.setItem('neftci_pfe_v1',JSON.stringify({settings:{lang:'en',theme:'light',newPerDay:17,maxReviews:200,interleave:true,scope:[1,2,3],types:['atom','formul']},cards:{'c01-001':{type:'review',step:0,due:1893456000000,ivl:12,ease:2.5,reps:4,lapses:0,last:1765000000000}},log:[{t:1765000000000,id:'c01-001',g:3,k:'review',ivl:12}],days:{},learnPos:{ch:2,i:3}}));
          localStorage.setItem('neftci_ai_v1',JSON.stringify({cfg:{model:'x',len:'short'},threads:{'c01-001':{ts:1,items:[{k:'act',act:'brief',md:'hi'}]}}}));}"""
        ctx = await browser.new_context(viewport={"width": 1280, "height": 800}, bypass_csp=True)
        await ctx.add_init_script(legacy)
        pg = await ctx.new_page(); await pg.goto(URL); await pg.wait_for_function("window.__dd !== undefined")
        st = await state(pg)
        check("1.0.0 data migrated with due dates, settings and theme", st["cards"]["c01-001"]["due"] == 1893456000000 and st["settings"]["newPerDay"] == 17 and await pg.evaluate("document.documentElement.dataset.theme") == "light")
        await ctx.close()

        # 10. Dirty Formulas (1.2): catalog, filters, guide, calculator, source card, AI on a formula, editable AI answers
        stub_ok = """window.neftciAI={keyStatus:()=>Promise.resolve({has:true,tail:'abcd'}),setKey:()=>Promise.resolve({has:true}),
          start:(id,body,cb)=>{window.__lastBody=body; setTimeout(()=>{cb('text','AI says \\\\(x^2\\\\) here.'); cb('done')},40)},abort:()=>{},models:()=>Promise.resolve([{id:'m1'}])};"""
        ctx, pg = await fresh(browser, init=stub_ok)
        before = await state(pg)
        await pg.click("#nav [data-go='formulas']"); await pg.wait_for_timeout(600)
        n_cards = await pg.evaluate("document.querySelectorAll('.fx-card').length")
        check("formulas: catalog lists every entry", n_cards == await pg.evaluate("DD_FX.items.length") and n_cards >= 150, str(n_cards))
        await pg.click("[data-fx-asset='vol']"); await pg.click("[data-fx-kind='dirty']"); await pg.wait_for_timeout(300)
        ok = await pg.evaluate("[...document.querySelectorAll('.fx-card')].every(b=>{const it=DD_FX.items.find(x=>x.id===b.dataset.fxOpen);return it.a==='vol'&&it.k==='dirty'})")
        check("formulas: asset + kind filters", ok and await pg.evaluate("document.querySelectorAll('.fx-card').length") > 0)
        await pg.fill("#fxQ", "rule of 16"); await pg.wait_for_timeout(600)
        check("formulas: search finds the rule of 16", await pg.query_selector("[data-fx-open='ben-rule16']") is not None)
        await pg.click("#fxClear"); await pg.wait_for_timeout(300)
        await pg.click("details.fx-guide >> nth=1"); await pg.wait_for_timeout(200)
        check("formulas: purpose guide opens with links", await pg.evaluate("document.querySelector('details.fx-guide[open] .fx-link')!==null"))
        await pg.evaluate("DDFormulas.open('ben-atm04')"); await pg.wait_for_timeout(400)
        sect = await pg.evaluate("[...document.querySelectorAll('.fx-d-sec > h3')].map(h=>h.textContent)")
        check("formulas: detail shows shows/for/intuition/how/example/real/limits", all(k in " ".join(sect) for k in ["What it shows", "What it is for", "Intuition", "How to use", "Worked example", "Real-life", "limits"]), str(sect))
        check("formulas: formula renders with KaTeX", await pg.evaluate("!!document.querySelector('.fx-formula .katex')"))
        await pg.fill("[data-fx-calc] [data-in='v']", "40"); await pg.wait_for_timeout(200)
        out = await pg.inner_text(".fx-calc-out")
        check("formulas: calculator updates live", "16" in out.split("\n")[1] if "\n" in out else "16" in out, out[:80])
        # calculator domains (A-06/A-07): comma decimals accepted, out-of-domain input explained, no bare dash
        await pg.fill("[data-fx-calc] [data-in='v']", "40,0"); await pg.wait_for_timeout(200)
        ok_comma = "16" in await pg.inner_text(".fx-calc-out")
        await pg.fill("[data-fx-calc] [data-in='v']", "-5"); await pg.wait_for_timeout(200)
        msg = await pg.inner_text(".fx-calc-msg") if await pg.query_selector(".fx-calc-msg:not([hidden])") else ""
        inval = await pg.evaluate("document.querySelector(\"[data-fx-calc] [data-in='v']\").getAttribute('aria-invalid')")
        check("calculator: comma decimal accepted, invalid input explained", ok_comma and "Not defined" in msg and inval == "true", msg[:80])
        await pg.fill("[data-fx-calc] [data-in='v']", "40"); await pg.wait_for_timeout(200)
        # AI on a formula: context is the catalog entry, then edit / persist / revert
        await pg.click(".fx-ai .ai > summary"); await pg.wait_for_timeout(100)
        await pg.click(".fx-ai .ai-tools .ai-tool >> nth=0"); await pg.wait_for_timeout(200)
        if await pg.query_selector(".dialog [data-ok]"): await pg.click(".dialog [data-ok]"); await pg.wait_for_timeout(300)
        body = await pg.evaluate("JSON.stringify(window.__lastBody)")
        check("formulas: AI gets the formula entry as context", "<formula" in body and "Dirty Formulas" in body and "0.4" in body)
        await pg.click(".fx-ai [data-ai='edit']"); await pg.wait_for_timeout(100)
        await pg.fill("textarea.ai-edit", "My own note \\(y\\)."); await pg.keyboard.press("Control+Enter"); await pg.wait_for_timeout(200)
        txt = await pg.inner_text(".fx-ai .ai-thread")
        check("AI answer can be edited", "My own note" in txt and "AI says" not in txt and await pg.query_selector(".fx-ai .ai-edited") is not None)
        snap = await pg.evaluate("JSON.stringify(NeftciAI.exportState())")
        check("AI answers keep the model and time they came from", '"model":' in snap and '"at":' in snap)
        await pg.wait_for_timeout(400)
        await pg.reload(); await pg.wait_for_function("window.__dd !== undefined"); await pg.wait_for_timeout(400)
        await pg.evaluate("__dd.go('formulas')"); await pg.wait_for_timeout(400)
        check("edited AI answer persists after restart", "My own note" in await pg.inner_text(".fx-ai .ai-thread"))
        await pg.click(".fx-ai [data-ai='revert']"); await pg.wait_for_timeout(200)
        check("edit can be reverted to the AI original", "AI says" in await pg.inner_text(".fx-ai .ai-thread"))
        await pg.click(".fx-src [data-fx-card] >> nth=0"); await pg.wait_for_timeout(400)
        check("formulas: source button opens the card in Read", await pg.evaluate("__dd.route()") == "read" and await pg.evaluate("__dd.book()") == "ben")
        await pg.keyboard.press("Escape")
        after = await state(pg)
        check("formulas: no study progress changed", after["cards"] == before["cards"] and after["log"] == before["log"])
        check("formulas: no page errors", not pg.errs, "; ".join(pg.errs[:3]))
        await ctx.close()
        # 10b. Dirty Formulas (1.3): deep guides, charts, favourites + notes + cheat sheet, quiz, fxuser backup
        ctx, pg = await fresh(browser)
        before = await state(pg)
        await pg.evaluate("__dd.go('formulas')"); await pg.wait_for_timeout(500)
        gl = await pg.evaluate("""(()=>{const G=DD_FX.guides,need=new Set();DD_FX.items.forEach(i=>{need.add(i.a+'.'+i.p);need.add(i.a+'._')});const miss=[...need].filter(k=>!G[k]);const short=Object.keys(G).filter(k=>G[k].en.split(/\\s+/).length<300);return JSON.stringify({n:Object.keys(G).length,miss,short});})()""")
        gl = json.loads(gl)
        check("guides: every asset/purpose group has a 300+ word guide", not gl["miss"] and not gl["short"] and gl["n"] >= 55, json.dumps(gl)[:160])
        await pg.evaluate("DDFormulas.open('ben-rule16')"); await pg.wait_for_timeout(400)
        n_svg = await pg.evaluate("document.querySelectorAll('.fx-chart svg').length")
        check("charts: dirty vs exact plus error chart on a dirty formula", n_svg >= 2, str(n_svg))
        p1 = await pg.evaluate("document.querySelector('.fx-chart').innerHTML")
        await pg.fill("[data-fx-calc] [data-in='d']", "2"); await pg.wait_for_timeout(300)
        p2 = await pg.evaluate("document.querySelector('.fx-chart').innerHTML")
        check("charts: redraw when calculator inputs change", p1 and p2 and p1 != p2)
        await pg.evaluate("DDFormulas.open('bou-gk')"); await pg.wait_for_timeout(400)
        check("charts: sensitivity chart on an exact formula", await pg.evaluate("document.querySelectorAll('.fx-chart svg').length") >= 1)
        await pg.click("[data-fx-fav]"); await pg.wait_for_timeout(150)
        await pg.click("[data-fx-note] [data-n=edit]"); await pg.fill("#fxNote", "Desk note: foreign rate acts like a dividend.")
        await pg.click("[data-fx-note] [data-n=save]"); await pg.wait_for_timeout(300)
        await pg.reload(); await pg.wait_for_function("window.__dd !== undefined"); await pg.wait_for_timeout(300)
        await pg.evaluate("__dd.go('formulas')"); await pg.wait_for_timeout(300)
        await pg.evaluate("DDFormulas.open('bou-gk')"); await pg.wait_for_timeout(300)
        check("favourite and note persist after restart", "Desk note" in await pg.inner_text(".fx-note") and await pg.evaluate("!!document.querySelector('[data-fx-fav].on, [data-fx-fav][aria-pressed=true]')"))
        await pg.click("[data-fx-back]"); await pg.click("[data-fx-tab=fav]"); await pg.wait_for_timeout(400)
        cs = await pg.inner_text("#main")
        check("cheat sheet lists the favourite with its note", "Garman" in cs and "Desk note" in cs)
        await pg.click("[data-fx-tab=quiz]"); await pg.wait_for_timeout(300)
        bad = await pg.evaluate("(()=>{let b=0;for(let r=0;r<50;r++)DDFxQuiz._build({n:10}).forEach(q=>{if(q.ans<0||q.ans>=q.opts.length||new Set(q.opts).size!==q.opts.length)b++});return b})()")
        check("quiz: generated questions are well-formed", bad == 0, str(bad))
        await pg.click("#qzStart"); await pg.wait_for_timeout(300)
        for i in range(10):
            await pg.keyboard.press("1"); await pg.wait_for_timeout(120); await pg.keyboard.press("Enter"); await pg.wait_for_timeout(120)
        check("quiz: 10 questions answered by keyboard reach the result screen", await pg.query_selector("#qzAgain") is not None)
        after = await state(pg)
        check("quiz/favourites/notes leave card progress untouched", after["cards"] == before["cards"] and after["log"] == before["log"])
        await pg.evaluate("__dd.go('settings')"); await pg.click("#tab-data")
        async with pg.expect_download() as dl:
            await pg.click("#expAll")
        bpath = str(Path(tempfile.mkdtemp()) / "backup13.json")
        await (await dl.value).save_as(bpath)
        b13 = json.loads(Path(bpath).read_text())
        check("backup carries favourites and notes", "bou-gk" in json.dumps(b13.get("fx", {})) and "Desk note" in json.dumps(b13.get("fx", {})))
        check("formulas 1.3: no page errors", not pg.errs, "; ".join(pg.errs[:3]))
        await ctx.close()
        ctx, pg = await fresh(browser)
        await pg.evaluate("__dd.go('settings')"); await pg.click("#tab-data")
        async with pg.expect_file_chooser() as fc:
            await pg.click("#impBtn")
        await (await fc.value).set_files(bpath); await pg.wait_for_timeout(300)
        await pg.click("[data-go-imp]"); await pg.wait_for_timeout(400)
        u = await pg.evaluate("JSON.stringify(DDStore.get('fxuser')||{})")
        check("backup import restores favourites and notes", "bou-gk" in u and "Desk note" in u)
        await ctx.close()
        # card AI answers are editable too
        ctx, pg = await fresh(browser, init=stub_ok)
        await pg.click("#startBtn"); await pg.keyboard.press("Space"); await pg.wait_for_timeout(200)
        await pg.click(".ai > summary"); await pg.click(".ai-tools .ai-tool >> nth=0"); await pg.wait_for_timeout(200)
        if await pg.query_selector(".dialog [data-ok]"): await pg.click(".dialog [data-ok]"); await pg.wait_for_timeout(300)
        await pg.click("[data-ai='edit']"); await pg.fill("textarea.ai-edit", "Card note edited"); await pg.click("[data-ai='edit-save']"); await pg.wait_for_timeout(200)
        snap = await pg.evaluate("JSON.stringify(NeftciAI.exportState())")
        check("card AI answer edit saved with original kept", "Card note edited" in snap and '"edited":true' in snap and "AI says" in snap)
        await ctx.close()

        # 11. 1.4.0 navigation: command palette, Today estimate + short session + all books, formula jump bar, dark diagrams
        ctx, pg = await fresh(browser)
        check("today: time estimate shown", "min" in await pg.inner_text("#todayEst"))
        n_ab = await pg.evaluate("document.querySelectorAll('.all-books [data-ab]').length")
        check("today: all-books panel lists every book", n_ab == await pg.evaluate("DD_BOOKS.length"), str(n_ab))
        await pg.keyboard.press("Control+k"); await pg.wait_for_timeout(200)
        await pg.keyboard.type("rule of 16"); await pg.wait_for_timeout(150); await pg.keyboard.press("Enter"); await pg.wait_for_timeout(500)
        check("palette: Ctrl+K finds and opens a formula", await pg.evaluate("!!document.querySelector('[data-fx-calc=\"ben-rule16\"]')"))
        await pg.keyboard.press("Control+k"); await pg.wait_for_timeout(200)
        await pg.keyboard.type("gamma scalping"); await pg.wait_for_timeout(150)
        last = await pg.evaluate("[...document.querySelectorAll('.pal-i')].pop().textContent")
        await pg.keyboard.press("Escape"); await pg.wait_for_timeout(150)
        check("palette: text falls back to card search", "gamma scalping" in last, last)
        order = await pg.evaluate("(()=>{const m=document.querySelector('.fx-detail'); const j=m.querySelector('.fx-jump'); const c=m.querySelector('#fx-sec-calc'); const w=m.querySelector('#fx-sec-mean'); return !!j && j.compareDocumentPosition(c)&4 && c.compareDocumentPosition(w)&4})()")
        check("formula page: jump bar, then calculator, before the explanations", order)
        await pg.click("[data-fx-jump='mean']"); await pg.wait_for_timeout(700)
        top = await pg.evaluate("document.querySelector('#fx-sec-mean').getBoundingClientRect().top")
        check("formula page: jump bar scrolls to the section", 0 <= top < 200, str(round(top)))
        await pg.evaluate("__dd.go('today')"); await pg.wait_for_timeout(200)
        await pg.click("[data-quick='5']"); await pg.wait_for_timeout(300)
        goal = await pg.evaluate("__dd.state().session.goal")
        for _ in range(goal["n"]):
            if await pg.query_selector("#revealBtn"): await pg.keyboard.press("Space"); await pg.wait_for_timeout(80)
            await pg.keyboard.press("3"); await pg.wait_for_timeout(160)
        check("short session stops at its card count", await pg.query_selector("#goalDone") is not None, str(goal))
        await pg.keyboard.press("Control+z"); await pg.wait_for_timeout(300)
        g2 = await pg.evaluate("__dd.state().session.goal")
        check("undo inside a short session restores its count", g2["done"] == goal["n"] - 1, str(g2))
        await pg.evaluate("async()=>{const g=DDStore.get('global'); g.theme='dark'; await DDStore.put('global', g);}"); await pg.reload(); await pg.wait_for_function("window.__dd !== undefined")
        await pg.evaluate("__dd.go('read')"); await pg.wait_for_timeout(300)
        filt = await pg.evaluate("(()=>{const d=document.createElement('div'); d.className='fig-img'; const i=document.createElement('img'); d.appendChild(i); document.querySelector('#main').appendChild(d); const f=getComputedStyle(i).filter; d.remove(); return f})()")
        check("dark theme: diagrams follow the theme", "invert" in filt, filt)
        await pg.evaluate("__dd.go('settings')"); await pg.click("#tab-display"); await pg.click("#diagChk"); await pg.wait_for_timeout(200)
        off = await pg.evaluate("document.documentElement.dataset.diag")
        check("dark diagrams can be turned off", off == "light", off)
        check("1.4.0 flows: no page errors", not pg.errs, "; ".join(pg.errs[:3]))
        await ctx.close()
        # 12. Phase 3: list-item cards, symbol glossary, typed practice, chart data tables
        ctx, pg = await fresh(browser)
        kid = await pg.evaluate("(()=>{const d=__dd.deck(); const k=d.kids[0]; const S=__dd.state(); S.settings.scope=[k.ch]; S.settings.types=['atom']; S.settings.interleave=false; S.session=null; return k})()")
        await pg.evaluate("__dd.persist()"); await pg.reload(); await pg.wait_for_function("window.__dd !== undefined")
        seen = []
        await pg.click("#startBtn")
        for _ in range(40):
            seen.append(await pg.evaluate("__dd.state().session.cur"))
            if seen[-1] and "~" in seen[-1]: break
            await pg.keyboard.press("Space"); await pg.wait_for_timeout(60); await pg.keyboard.press("4"); await pg.wait_for_timeout(120)
        gap = await pg.query_selector(".question .cloze-gap") is not None
        parent_shown = kid["parent"] in seen
        check("list card asked one item at a time; unstudied parent not shown", gap and not parent_shown and any("~" in (x or "") for x in seen), seen[-1])
        await pg.evaluate("__dd.go('formulas')"); await pg.click("[data-fx-tab='sym']"); await pg.wait_for_timeout(300)
        await pg.fill("#fxSymQ", "lambda"); await pg.wait_for_timeout(300)
        txt = await pg.inner_text("#fxSym")
        check("symbol glossary: λ lists its different meanings", "meanings" in txt and "decay" in txt.lower(), txt[:80])
        await pg.click("[data-fx-tab='quiz']"); await pg.wait_for_timeout(200)
        await pg.click("#qzTyped")
        if await pg.get_attribute("[data-qt='num']", "aria-pressed") != "true": await pg.click("[data-qt='num']")
        for t_ in ["use", "which", "break", "kind"]:
            if await pg.get_attribute(f"[data-qt='{t_}']", "aria-pressed") == "true": await pg.click(f"[data-qt='{t_}']")
        await pg.click("#qzStart"); await pg.wait_for_timeout(300)
        has_in = await pg.query_selector("#qzIn") is not None
        await pg.fill("#qzIn", "123456789"); await pg.keyboard.press("Enter"); await pg.wait_for_timeout(200)
        fb = await pg.inner_text(".qz-fb")
        check("typed practice: numeric answer typed and judged against the exact value", has_in and ("exact" in fb or "away" in fb), fb[:100])
        await pg.evaluate("DDFormulas.open('ben-rule16')"); await pg.wait_for_timeout(400)
        await pg.click(".fx-sens .fx-dt summary, [data-fx-chart] .fx-dt summary"); await pg.wait_for_timeout(100)
        rows = await pg.evaluate("document.querySelectorAll('[data-fx-chart] .fx-dt tbody tr').length")
        check("charts carry a data table", rows >= 10, str(rows))
        await pg.evaluate("DDFormulas.back()"); await pg.click("[data-fx-tab='lab']"); await pg.wait_for_timeout(300)
        await pg.select_option("[data-lab='preset']", "straddle"); await pg.wait_for_timeout(200)
        out = await pg.inner_text(".lab-out")
        check("workbench: straddle shows two break-evens and its Greeks", out.count("·") >= 1 and "Delta" in out, out[:120])
        await pg.click("[data-lab-tab='hedge']"); await pg.wait_for_timeout(600)
        hout = await pg.inner_text(".lab-out")
        check("workbench: delta-hedging simulation runs", "Mean P&L" in hout, hout[:80])
        check("phase 3 flows: no page errors", not pg.errs, "; ".join(pg.errs[:3]))
        await ctx.close()
        # open Fold: formula list beside the open formula
        ctx, pg = await fresh(browser, 884, 1076)
        await pg.evaluate("DDFormulas.open('ben-bsm')"); await pg.wait_for_timeout(400)
        has_side = await pg.query_selector(".fx-side .fx-side-i.on[data-fx-open='ben-bsm']") is not None
        await pg.click(".fx-side [data-fx-open='ben-rule16']"); await pg.wait_for_timeout(400)
        check("fold: two-pane formulas, list stays while switching", has_side and await pg.query_selector(".fx-side .fx-side-i.on[data-fx-open='ben-rule16']") is not None and await pg.query_selector("[data-fx-calc='ben-rule16']") is not None)
        ov = await pg.evaluate("(()=>{const a=[...document.querySelectorAll('.fx-side-i')].slice(0,40).map(b=>b.getBoundingClientRect()); for(let i=1;i<a.length;i++) if(a[i].top < a[i-1].bottom - 1) return true; return false})()")
        check("fold: list items do not overlap", not ov)
        await ctx.close()
        # phone: calculator within reach, header keeps the book title
        ctx, pg = await fresh(browser, 390, 844)
        await pg.evaluate("DDFormulas.open('ben-bsm')"); await pg.wait_for_timeout(400)
        depth = await pg.evaluate("document.querySelector('#fx-sec-calc').getBoundingClientRect().top / innerHeight")
        check("phone: calculator starts within the first 1.2 screens", depth < 1.2, f"{depth:.2f} screens")
        clip = await pg.evaluate("(()=>{const b=document.querySelector('.book-btn .bt'); return b.scrollHeight <= b.clientHeight + 1})()")
        check("phone: book title not cut off", clip)
        await ctx.close()

        # 9. Keyboard focus, no page errors at phone width
        ctx, pg = await fresh(browser, 390, 844)
        await pg.click("#startBtn"); await pg.keyboard.press("Space"); await pg.wait_for_timeout(200)
        ok = await pg.evaluate("[...document.querySelectorAll('.grade')].every(b=>b.getBoundingClientRect().height>=44 && b.getBoundingClientRect().width>=44)")
        check("phone: rating targets ≥ 44 px and 2×2 dock", ok and await pg.evaluate("getComputedStyle(document.querySelector('.dock-inner')).display") == "grid")
        check("phone: no horizontal page scroll", await pg.evaluate("document.documentElement.scrollWidth <= innerWidth"))
        check("no page errors", not pg.errs, "; ".join(pg.errs[:3]))
        await ctx.close()
        await browser.close()
    failed = [r for r in results if not r[1]]
    print(f"\n{len(results) - len(failed)}/{len(results)} passed")
    sys.exit(1 if failed else 0)

asyncio.run(main())
