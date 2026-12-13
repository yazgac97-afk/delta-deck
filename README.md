# Delta Deck

Bilingual (Turkish / English) spaced-repetition study workstation for derivatives and financial-engineering books. Windows desktop (Electron) and Android (Capacitor) share one web core, one scheduler and one storage schema.

**Bundled deck:** 8 books · 145 chapter or book-wide sets · 2,211 cards · 228 diagrams — counts are validated on every build (`docs/validation-report.md`). Every card is in Turkish and English, every formula is typeset with KaTeX offline, every card cites its book page.

| Book | Cards | Sets |
|---|---:|---:|
| Neftci — Principles of Financial Engineering (2nd ed.) | 840 | 23 |
| Sinclair — Option Trading | 353 | 16 |
| Bennett — Trading Volatility | 172 | 10 |
| Sinclair — Positional Option Trading | 83 | 13 |
| Bouzoubaa & Osseiran — Exotic Options and Hybrids | 248 | 22 |
| Bouzoubaa — Equity Derivatives Explained | 53 | 7 |
| Taleb — Dynamic Hedging | 268 | 31 |
| Neftci — Mathematics of Financial Derivatives (2nd ed.) | 194 | 23 |

## Study loop

Choose a book → **Start Study** from Today → recall before revealing (Space) → compare → rate 1 Again · 2 Hard · 3 Good · 4 Easy → the card returns when due. The rating dock stays fixed under long answers and shows the exact next interval that rating will save. Read, Search, AI and Statistics support the loop without changing the schedule.

- Scheduler: SM-2 family, learning steps 1 and 10 min, Good graduates to 1 day, Easy to 4 days, relearning 10 min, study day rolls over at 04:00 local time. Deterministic (`app/srs.js`) and unit-tested with an injected clock.
- Storage: IndexedDB with atomic writes (one transaction per rating); 1.0.0 data in localStorage is migrated automatically on first launch and left in place.
- Backup v2: export/import with a preview (added, updated, unchanged, kept-local, unavailable, invalid, duplicate events); merging never deletes, re-imports never duplicate, 1.0.0 exports are accepted. API keys are never included.
- AI (optional, your own Anthropic key): twelve actions, This Card / Selected Text / Entire Chapter, an exact preview of what is sent, Short/Medium/Long, Combine, follow-ups. Keys live in OS-backed storage (Windows DPAPI via Electron `safeStorage`; Android Keystore) and are used only by the native side. Without a key or offline, a labeled local explanation is shown.

## Dirty Formulas (1.3)

A separate module next to the cards: **171 formulas** from the eight books (32 marked **≈ dirty approximation**, the rest **= calculation formula**), grouped by asset class (equity, volatility & options, rates, FX, credit, commodities, multi-asset/exotics, quant toolkit) and by purpose (pricing, Greeks, hedging, P/L, vol estimation, forwards & carry, conversions, no-arbitrage, relative value, risk & sizing, models).

- Each entry: the formula (and, for a dirty one, the exact form it approximates), symbols, what it shows, what it is for, a paragraph of intuition, how to use it (steps), a worked example (marked *book's own numbers* or *illustrative*), a real-life example, when it breaks, the source (book, chapter, pages) with buttons that open the source cards, and the same formula in other books.
- 160 entries have a live calculator with a sensitivity chart; 13 dirty formulas also chart the shortcut against the exact formula and its % error.
- 55 deep-dive guides (300+ words, EN + TR) — one per asset class and one per asset × purpose group: logic, the order the formulas connect, typical mistakes, how the books differ, and a self-check.
- **Quiz** tab (what is it for / which formula / when does it break / dirty or exact / compute it), weighted toward misses; its statistics never touch card progress.
- **★ Favourites and notes** (Markdown + LaTeX) per formula, a printable / Markdown-exportable cheat sheet of favourites; both travel in backups.
- *Book index* lists every formula that appears in a book's cards, chapter by chapter.
- The AI panel works on a formula (this formula / its purpose group / selected text), with two formula-only actions (*Where it comes from*, *How good is the shortcut?*). Every finished AI answer — on formulas and on cards — can be edited; the AI original is kept and can be restored.
- Sources: `tools/fx_src/*.fx` (one entry per formula, EN + TR), paragraph-level overlays in `tools/fx_src/deep/*.fx` (`@@ id` blocks replace fields), and guides in `tools/fx_src/_guides_*.fx`. `node tools/build_fx.js` generates `app/data/fx.js`; `node tools/check_fx.js` renders every formula with KaTeX, checks every card and formula link, runs every calculator and validates every dirty-vs-exact chart over its range (`--calc` also prints the results). CI runs both.

## Repository layout

```
app/        shared web core + Electron shell (main.js, preload.js)
  srs.js      scheduler        core.js   queue, counts, backup merge
  storage.js  IndexedDB store  app.js    workspaces   ai.js  AI layer
  fx.js       Dirty Formulas   fxcalc.js safe expression engine   fxquiz.js formula quiz
  data/       generated deck (cards.js, <book>.js), formula catalog (fx.js), meta.js, manifest.json
mobile/     Capacitor Android project (native AI plugin in android/app/src/main/java)
content/    card sources and exporters
tests/      node unit tests + Playwright acceptance flows (tests/e2e)
tools/      validate_manifest.js, build_fx.js + check_fx.js (formula catalog, sources in fx_src/), make_icons.py
docs/       validation report, baseline screenshots, release notes
```

## Build and test

```bash
for tz in Europe/Istanbul America/New_York UTC; do TZ=$tz node --test tests/*.test.js; done
node tools/validate_manifest.js --strict
node tools/build_fx.js && node tools/check_fx.js
python3 tests/e2e/acceptance.py            # Playwright, Chromium

cd app && npm ci && npm start              # desktop dev run
npx electron-builder --win nsis portable --x64   # Windows setup + portable
"Delta Deck.exe" --smoke-test=out.json     # packaged-app smoke test

cd mobile && npm ci && node scripts/build-web.js && npx cap sync android
cd android && ./gradlew assembleRelease    # signing via DELTA_KEYSTORE_* env vars only
```

Releases are built by `.github/workflows/release.yml` from each `v*` tag: tests, Windows build + packaged smoke tests (unpacked, installed, portable), Android release + emulator runs (phone and Fold: clean offline install, study, in-place upgrade), then a GitHub Release with `SHA256SUMS.txt`.

Private study project. Book texts, scans and signing material are not in this repository; cards paraphrase and cite page numbers.
