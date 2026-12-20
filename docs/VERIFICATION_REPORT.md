# Delta Deck 1.4.0 — Verification report

Date: 2026-12-20. Baseline: v1.3.0 (`aadcdf1`). Every result below was produced by a command in this repository and can be re-run.

## 1. Automated checks

| Check | Command | Result |
|---|---|---|
| Unit tests in three time zones (Istanbul, New York, UTC) | `TZ=… node --test tests/*.test.js` | 38 / 38 in each |
| Independent quantitative fixtures (BSM, GBSM, GK, Black-76, swaption, rule of 16, duration, credit, binomial, Poisson, correlation) | `tests/fx_quant.test.js` | pass; normal CDF matches a Simpson reference to 1e-12 |
| Scheduler monotonicity over 10,332 review states | `node tools/audit.js` | 0 violations, 0 identical button labels (v1.3.0: 217) |
| Formula catalog: rebuild is identical, KaTeX, links | `node tools/build_fx.js && node tools/check_fx.js` | 171 formulas, 2,860 math segments, 160 calculators |
| Calculator domain property test | `check_fx.js` | 60,438 in-domain vectors; every output finite or with a stated reason |
| Calculator boundary probes (0, −1, 1e9 per input) | `audit.js` | 0 unexplained non-finite outputs (v1.3.0: 99 calculators) |
| List-item cards | `node tools/check_kids.js` | 272 cards, 308 math segments, 0 problems |
| Language dictionaries | `node tools/check_i18n.js` | 5 dictionaries, no duplicates, no missing keys, no Turkish text in English |
| Deck manifest | `node tools/validate_manifest.js --strict` | 8 books, 145 sets, 2,211 cards, 228 diagrams, 32,042 math segments, 0 errors, 1 known glyph warning (€) |
| Workbench maths | `tests/lab.test.js` | parity, Greeks by finite difference, payoffs, hedging error ∝ 1/√n, vol-gap P&L |
| v1.3.0 backup migration | `tests/split.test.js` | studied list parent imported byte-identical; no child progress invented |
| Interface acceptance (Chromium; desktop, phone 390 × 844, open Fold 884 × 1076) | `python3 tests/e2e/acceptance.py` | 91 / 91 |
| Quiz integrity, 4,000 questions | `python3 tools/ui_audit.py --only quiz` | 0 bad index, 0 duplicate options, 0 guessable numeric questions; answer positions 173 / 189 / 198 / 176 |
| CI on every push | `.github/workflows/ci.yml` | green for phases 1–4 |

## 2. Audit issues

All 19 issues are tracked in `docs/AUDIT.md`:
- **Fixed, each with the test that proves it:** A-01 to A-14, A-18 and A-19.
- **Refuted by measurement:** A-15 and A-16.
- **Partly fixed:** A-17. The 78 clean numbered-list cards are split; about 415 multi-question cards are deferred because splitting them means rewriting against the book pages.

## 3. Measured interface changes

| Measure | v1.3.0 | 1.4.0 |
|---|---|---|
| Calculator depth, phone 390 px | 2.03 screens | 0.70 |
| Calculator depth, open Fold 884 px | 1.07 screens | 0.48 |
| Touch targets on touch screens | 42 × 30 px toggles | ≥ 44 px (`pointer: coarse`) |
| Phone book title | clipped at one line | two lines, not clipped (e2e) |

## 4. Performance

Chromium, 1440 × 900, median of 5 cold loads (`tools/perf.py`), same machine for both versions:

| Step | v1.3.0 | 1.4.0 |
|---|---|---|
| Load to ready | 279 ms | 286 ms |
| Today | 5 ms | 7 ms |
| Study | 7 ms | 11 ms |
| Formula catalog (171 KaTeX formulas) | 516 ms | 497 ms |
| Formula page | 112 ms | 116 ms |
| JS heap | 32.4 MB | 32.7 MB |
| Hedging simulation, 1,000 paths × 63 steps | — | 21 ms |

## 5. Data safety

Progress safety:
- No card ID changed.
- List-item cards use new IDs `<id>~k`. A card with a schedule keeps it, and its children stay out.
- Only a scheduled review changes a schedule. The Workbench, quiz and palette never write card state.
- Imports keep a restore point.

Security:
- The API key is never stored in plain text without consent.
- No key appears in backups or AI payloads (e2e).
- AI requests need one-time consent.

Book source files are not in the repository.

## 6. Not verified here

- **Android build.** There is no Android SDK in this environment, so the APK is built by `.github/workflows/release.yml`. Release signing needs the signing key in the repository's Actions secrets; without it the workflow marks the release APK as an unsigned candidate and also produces a debug test APK.
- **Windows build.** The installer and zip are built with electron-builder here. They were not run on Windows; the same web core is what the Chromium tests exercise.
