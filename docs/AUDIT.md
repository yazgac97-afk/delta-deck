# Delta Deck — audit register (from v1.3.0)

Living document. Started 2026-12-20 against commit `aadcdf1` (v1.3.0). Evidence comes from:
- the repository itself;
- `node tools/audit.js` (data, scheduler and calculator sweeps; numbers in [`audit-measurements.md`](audit-measurements.md));
- `python3 tools/ui_audit.py` (real interface in Chromium);
- the existing unit and e2e suites;
- OCR of the book PDFs where a formula had to be checked against the source.

## Stack, as found

| Layer | What it actually is |
|---|---|
| UI | Vanilla JS single page (`app/index.html`, `app.js`, `fx.js`, `fxquiz.js`, `ai.js`), CSP `script-src 'self'`, KaTeX |
| Desktop | Electron 45 (`app/main.js`), sandboxed renderer, `contextIsolation`, IPC only for the AI key/calls and file save |
| Android | Capacitor shell around the same web core (`mobile/`), Java plugin `DeltaAIPlugin` for the key (Android Keystore AES-GCM) and the HTTPS call |
| Storage | IndexedDB key/value (`storage.js`), atomic multi-key writes, localStorage fallback; keys `meta`, `global`, `ui`, `book:<code>`, `ai`, `fxuser` |
| Domain | `srs.js` (scheduler, injected clock, deterministic fuzz), `core.js` (queue, counts, grading, undo, backup parse/merge) — pure and unit-tested |
| Formulas | `tools/fx_src/*.fx` → `tools/build_fx.js` → `app/data/fx.js`; calculators are spec strings evaluated by `fxcalc.js` (own parser, no eval) |
| Builds | Windows zip built locally with electron-builder; NSIS + portable and the Android APK are built by `.github/workflows/release.yml` (Android SDK is not available in this workspace) |

## Inventory reconciliation

Every advertised v1.3.0 count was reproduced from the data: 8 books, 145 sets, 2,211 cards, 228 diagrams, 171 formulas (32 dirty, 139 exact), 160 calculators, 55 guides, 13 comparisons. There are no duplicate IDs and no missing images, and no EN/TR field is empty. KaTeX renders all 32,042 card math segments and 2,854 formula math segments; there is 1 glyph warning (€ in a card).

## Issue register

Status values: **open**, **fixed** (with the test that proves it), **deferred** (with the reason).

| ID | Class | Sev | Area | Evidence | Root cause | Fix / test | Status |
|---|---|---|---|---|---|---|---|
| A-01 | confirmed bug | P1 | Scheduler | 217 of 10,332 review states give Hard = Good or Good = Easy (`audit.js`). Example: interval 1, ease 1.3 → Hard 2 d, Good 2 d, Easy 4 d. 222 states show identical button text. Matches the "Zor 2 gün · İyi 4 gün · Kolay 4 gün" seen in the tanıtım screenshot. | Each grade is fuzzed on its own (±5 %), and the minimum floors are `ivl+1` for both Hard and Good. Fuzz can lift Good to Easy, or leave Good on Hard's floor. | After fuzz, enforce Hard ≥ ivl+1, Good ≥ Hard+1 and Easy ≥ Good+1. Preview and save still use the same function. Property test over the grid. | **fixed** — `srs.js` reviewIntervals; `tests/scheduler.test.js` grid property; `audit.js` 0 / 10,332 |
| A-02 | confirmed bug | P2 | Scheduler | Relearning card: Again 10 min = Hard 10 min (single relearn step). | Hard on the last step uses the average of the current and next step, which are equal. | Hard on a single-step stage = 1.5 × step (15 min), always shorter than Good. Covered by a test. | **fixed** — relearn Hard 15 min; `tests/scheduler.test.js` |
| A-03 | content correction | P0 | Formula `bou-atmmental` | Rho shortcut is coded as Δ − c·T. Exact Black-Scholes (r → 0) gives ρ/S per 1 % = T·(Δ − c). The book (Bouzoubaa & Osseiran, §5.9, p. 85, OCR checked) derives it for a one-year option, where the two forms agree. At T = 0.25, σ = 32 % the app shows 0.516 % per 1 % of rates; a finite-difference Black-Scholes rho gives 0.117 % (= T·(Δ − c) to 9 digits). | The book's T = 1 example was generalised the wrong way. | Formula and calculator become T·(Δ − c), with a note that the book's example uses T = 1. Independent fixture vs. a finite-difference BS rho. | **fixed** — T(Δ − price) + exact T·N(−d₁) output; `tests/fx_quant.test.js` incl. Table 5.1 (43.64 bp) |
| A-04 | confirmed bug | P1 | Formula quiz | "Compute it" questions: 727 of 727 sampled are solvable without computing. The distractors are always ×1.25, ×0.8, ×2, ×0.5, ×(−1) of the answer, so the answer is the one option every other option is a fixed multiple of. 60 % also include −answer (sign cue). | Fixed-ratio distractor recipe. | Distractors from plausible mistakes: wrong input perturbation, %/decimal slip, missing √T, other outputs of the same calculator, uneven random spread. Rejected when they coincide after display rounding. Measured with the same sampler (target: guessable share near chance). | **fixed** — mistake-based distractors, uniform rank; `ui_audit.py --only quiz`: 0 / 4,000 guessable |
| A-05 | confirmed bug | P2 | Formula quiz | Generation uses `Math.random`: a round cannot be reproduced, and a numeric question can be built from values that do not respect a model domain (e.g. inputs scaled by 0.75–1.25 without domain checks). | No seed, no input domains. | Seeded PRNG per round; domain-checked inputs (A-06). | **fixed** — seeded mulberry32; same seed → same round (`ui_audit.py`) |
| A-06 | confirmed bug | P1 | Calculators | 99 of 160 calculators return a non-finite result when one input is 0, −1 or 1e9. Many accept impossible inputs silently and give finite nonsense, e.g. correlation 2 or negative vol. The UI shows "—" with no reason. | Spec format has no units, domains or ranges. | Add per-input domain metadata to the spec (min/max/integer/strict) for every calculator. Validate before evaluating. Show "Not defined under these inputs — reason". Test: every calculator rejects out-of-domain inputs and never shows NaN/∞ as a result. | **fixed** — 616 input domains + cross-input rules; `check_fx.js` 60,438-vector property test; `audit.js` 0 unexplained; e2e |
| A-07 | enhancement | P2 | Calculators | Comma decimal input (`1,5`) in an `<input type=number>` is dropped by Chromium in several locales; the code's `,`→`.` replace never sees it. | `type=number`. | `type=text inputmode=decimal` with an explicit TR/EN parser that rejects junk instead of treating it as 0 or default. | **fixed** — `parseNum` (TR/EN); `tests/fx_quant.test.js`; e2e "40,0" |
| A-08 | observed usability | P2 | Formula page | Calculator is 2.0 screens down on a 390 × 844 phone and 1.07 screens down on an open Fold. | Calculator is placed after the long text sections. | Compact summary, then a jump bar (Formula · Calculator · Example · Breaks · Chart · Sources), then the calculator directly after the formula and symbols. | **fixed** — calculator directly under the formula, sticky jump bar: 0.70 screens on phone (was 2.03), 0.48 on Fold (was 1.07) — `ui_audit.py`; e2e |
| A-09 | observed usability | P2 | Phone header | Book title clipped; language toggle 42 × 30 px (< 48 dp). | Desktop top bar reused on phone. | Phone layout: compact top bar and bottom navigation; 48 px targets. | **fixed** — two-line title on phone, 44 px targets on every touch screen (`pointer: coarse`); e2e "book title not cut off" |
| A-10 | observed usability | P2 | Study (phone) | Grade dock takes 173 of 844 px (20 %). It does not cover the answer (bottom padding works), but it leaves little reading room. | Four tall buttons in a column on narrow screens. | 2 × 2 grade grid on compact widths. | **fixed** — 48 px 2 × 2 grades, note line off the dock on phone (undo kept); e2e |
| A-11 | observed usability | P2 | Statistics | "Recall (30 days)" shows a bare percentage, with no count and no minimum sample. Bar charts are `aria-hidden` and have no table. | — | Show "x / n reviews", "not enough reviews yet" below 20, and an accessible data table. | **fixed** — count shown, recall hidden under 20 reviews; chart tables in Phase 3 |
| A-12 | enhancement | P2 | Backup | Import merges card state (newer review wins) and the review-event history (dedup by `time|card|grade`). There is no automatic pre-import restore point, and the undo stack is lost on relaunch. | — | Write a restorable snapshot before every import, and a "Restore pre-import state" action. | **fixed** — `preimport` restore point in the same transaction; e2e "import can be undone" |
| A-13 | confirmed gap | P2 | Security | Windows: if the OS cannot encrypt (no DPAPI/keyring), the API key is stored with a `PLAIN:` prefix without telling the user. In practice DPAPI is always present on Windows, so the risk is on Linux. | Silent fallback. | Refuse to store, and explain, unless the user explicitly accepts the unencrypted fallback. | **fixed** — plain storage only after explicit consent, with a visible warning |
| A-14 | content correction | P3 | AI | Model list lacks `claude-fable-5-2`. The four current IDs on the official Models overview are claude-fable-5-2, claude-opus-5-5, claude-sonnet-5-5 and claude-haiku-5-5. The app's "load models from my account" already uses the live list. | List predates Fable 5.2. | Add it; keep the live list as the authority. | **fixed** — claude-fable-5-2 added (docs checked 2026-12-20) |
| A-15 | hypothesis → refuted | — | Formula pages | Lead: long equations overflow on phone. Measured: 0 of 171 pages overflow at 390 px or at 884 px (`ui_audit.py`). | — | Regression check added to the UI audit. | closed |
| A-16 | hypothesis → refuted | — | Study (phone) | Lead: fixed footer hides the end of the answer. Measured: the last answer element ends 33 px above the dock when scrolled to the bottom. | — | Keep as an e2e check. | closed |
| A-17 | content | P2 | Cards | 493 "atomic" cards ask 3+ questions, or 2+ questions with a 90+ word answer. Median atomic answer is 104 words, P90 340. | Cards were written to cover whole passages. | Phase 3: overload detector + split into child cards with stable IDs, originals kept as parents. Children are not marked as known. | **partly fixed** — the 78 cards that are clean numbered lists of 3+ items (same list in EN and TR) are now asked one item at a time: 272 list-item cards with stable ids `<id>~k`; studied cards keep their schedule; switchable (`tests/split.test.js`, e2e). **Deferred:** the other ~415 multi-question cards need rewriting against the book pages; `audit.js` lists them for that content pass. |
| A-18 | observed usability | P2 | Diagrams | Diagram PNGs are dark-on-white bitmaps shown in a white frame in every theme. They are legible, but a bright block in the dark theme. | Bitmap assets. | Framed "paper" treatment with dimmed surround in the dark theme, fit/zoom/fullscreen; recolouring bitmaps is not attempted. | **fixed** — dark theme shows diagrams inverted with hue kept (red/green/blue unchanged), switchable in Settings → Display; e2e |
| A-19 | regression caught in review | P2 | i18n | While adding A-12, five Turkish strings were written into the English dictionary; English users would have seen Turkish text in Settings → Data. Never shipped. | Strings pasted into the wrong object literal. | Moved; new `tools/check_i18n.js` (duplicate keys, missing keys, Turkish text in `en`) runs in CI; e2e asserts the English label. | **fixed** |

Leads from the master prompt that were checked and found already handled in v1.3.0:
- **Grading.** Grading is a single atomic IndexedDB write, guarded against double input by `committing`.
- **Undo.** Undo reverts card, day counter, event and cursor together.
- **Session cursor.** It persists across relaunch.
- **Quiz isolation.** Quiz statistics live in `ui.fx.quiz` and never touch the scheduler (e2e-checked).
- **Re-import.** The same backup imported twice adds nothing (e2e-checked).
- **API key.** The key never enters backups (e2e-checked).
- **CSP.** It forbids `eval`.
- **Markdown.** AI Markdown is escaped before formatting, and links are limited to `https?://`.
