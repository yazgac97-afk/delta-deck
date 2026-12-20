# Delta Deck — implementation plan (v1.3.0 → v1.4.0)

The issue IDs refer to [AUDIT.md](AUDIT.md). Each phase ends with:
- the full test run (unit in three time zones, formula checks, e2e);
- a Windows build;
- a commit.

## Rules for the whole job

- Keep the stack as it is: vanilla JS web core, Electron, Capacitor. No framework migration.
- User data is never reset or regenerated:
  - per-book state, the review-event log, favourites and notes, and UI state keep their keys;
  - every schema change is additive and goes through `normalizeBookState`.
- Card IDs never change. Content corrections go into the source files, so they stay reviewable in Git.
- Only scheduled review changes the schedule. Read, self-test, quiz and practice results live in their own namespaces.

## Phase 1 — integrity (P0/P1)

1. **Scheduler (A-01, A-02).** Strictly increasing intervals after fuzz, and Hard on a single-step stage. Add a property test over the state grid, plus a fixed-clock reproduction of the Method-screen numbers.
2. **Rho shortcut (A-03).** Change to T·(Δ − c), with an independent finite-difference fixture.
3. **Calculator domains (A-06).** Every calculator input gets a domain:
   - min/max/open bounds, integer, and a short unit label;
   - out-of-domain inputs get a reason instead of a number, and non-finite output is "not defined";
   - property test: random in-domain inputs must give finite outputs for all 160 calculators.
4. **Localized number entry (A-07).** Accept both `1,5` and `1.5`, reject junk, and never turn a blank into zero.
5. **Quiz (A-04, A-05).** Seeded rounds and mistake-based distractors that are distinct after rounding. A guessability measure goes into the UI audit.
6. **Independent quantitative fixtures.** Black-Scholes, Garman–Kohlhagen, Black-76, swaption, put-call parity, ATM shortcuts, rule of 16, duration, CDS, forwards, FRAs and bonds. Each is checked against separately written reference code or closed forms, not against the app's own expressions.
7. **Smaller fixes:** statistics denominators (A-11), pre-import restore point (A-12), explicit plaintext-key consent (A-13), model list (A-14).

## Phase 2 — design and navigation

1. **Design tokens** for spacing, type scale, semantic colours and focus. Re-theme components through the tokens.
2. **Navigation.** Today · Study · Library (Read) · Formulas · Practice · Search · Progress. Statistics and Method go under Progress; Settings stays reachable from the rail and from the More sheet.
3. **Layouts.**
   - Desktop rail.
   - Compact (< 600 px): bottom navigation with Formulas as a first-class tab, compact top bar, 2 × 2 grade grid, 48 px targets.
   - Expanded (≥ 840 px): optional second pane on formula pages and in Read.
4. **Command palette** on Ctrl+K: cards, formulas, guides, chapters and actions.
5. **Today:**
   - one primary action (resume or start);
   - time estimate from the user's own median answer time;
   - quick 5/10/15/25-minute sessions, shown as subsets;
   - all-books scope.
6. **Formula page order:**
   - what it is and when to use it, then the formula with units and assumptions;
   - calculator, example, interpretation, when it breaks, chart and sources;
   - a jump bar for the sections.
7. **Diagrams:** framed paper look in the dark theme, fullscreen and zoom.

## Phase 3 — content depth and practice

1. **Overloaded atomic cards (A-17).** Detect them, then generate child cards with stable `parentId-a/b/...` IDs. Children start as new; parents stay as synthesis cards.
2. **Glossary and concept graph.** Built over terms already in the cards and formulas, with TR/EN aliases and links to sources.
3. **Practice engine** with these modes:
   - rapid recall;
   - mental-math drill with an error tolerance;
   - typed numeric calculation with units, tolerance and comma/point parsing;
   - weakness review.
   It reuses the calculator registry and stores its outcomes separately from the schedule.
4. **Chart data tables** and keyboard-reachable values.

## Phase 4 — AI tutor and workbench

1. **Tutor.**
   - A side panel on desktop and a full sheet on phone.
   - A context preview with explicit consent for chapter-sized context.
   - Provenance labels, threads, and cancel/retry.
   - Model list checked against the official docs.
2. **Options strategy lab** (multi-leg payoff, Greeks, break-evens) on the shared Black-Scholes code.
3. **Delta-hedging simulator** (seeded path, discrete hedging, costs). It is built only if the core is stable.

## Phase 5 — release

1. Full test matrix, migration test from a v1.3.0 backup fixture, timings.
2. Windows zip, release notes, user guide and shortcut map.
3. Real screenshots on desktop, phone and Fold.
4. VERIFICATION_REPORT.md.
5. Android APK built by the release workflow (the SDK is not available locally).
