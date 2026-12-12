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

## Repository layout

```
app/        shared web core + Electron shell (main.js, preload.js)
  srs.js      scheduler        core.js   queue, counts, backup merge
  storage.js  IndexedDB store  app.js    workspaces   ai.js  AI layer
  data/       generated deck (cards.js, <book>.js), meta.js, manifest.json
mobile/     Capacitor Android project (native AI plugin in android/app/src/main/java)
content/    card sources and exporters
tests/      node unit tests + Playwright acceptance flows (tests/e2e)
tools/      validate_manifest.js
docs/       validation report, baseline screenshots, release notes
```

## Build and test

```bash
for tz in Europe/Istanbul America/New_York UTC; do TZ=$tz node --test tests/*.test.js; done
node tools/validate_manifest.js --strict
python3 tests/e2e/acceptance.py            # Playwright, Chromium

cd app && npm ci && npm start              # desktop dev run
npx electron-builder --win nsis portable --x64   # Windows setup + portable
"Delta Deck.exe" --smoke-test=out.json     # packaged-app smoke test

cd mobile && npm ci && node scripts/build-web.js && npx cap sync android
cd android && ./gradlew assembleRelease    # signing via DELTA_KEYSTORE_* env vars only
```

Releases are built by `.github/workflows/release.yml` from each `v*` tag: tests, Windows build + packaged smoke tests (unpacked, installed, portable), Android release + emulator runs (phone and Fold: clean offline install, study, in-place upgrade), then a GitHub Release with `SHA256SUMS.txt`.

Private study project. Book texts, scans and signing material are not in this repository; cards paraphrase and cite page numbers.
