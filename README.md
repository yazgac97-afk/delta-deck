# Delta Deck

Windows desktop spaced-repetition app for studying Salih N. Neftci, *Principles of Financial Engineering* (2nd ed., 2008). English / Turkish.

- 840 cards: chapters 1–22 plus a whole-book set, every formula in LaTeX (KaTeX, offline)
- Card types: concept, formula, diagram (blind cash-flow diagram), contract equation, calculation, who-uses-it, Turkey application, variation
- **Deep dive** on every card: intuition, simplified version, real world, what it's for, symbols, step by step, memory hook
- SM-2-style scheduling with learning steps (1 and 10 min), day rollover at 04:00, chapter and card-type filters, read mode, search, stats, export/import
- **✦ Ask AI** under every answer: AI buttons (explain, intuition, break down the formula, worked example, real world & Turkey, compare, quiz me…), Short/Medium/Long, Combine, ask about a selection, follow-up questions. Uses your own Anthropic API key, stored encrypted on the device and only used by the main process

## Download

Get `Delta_Deck_Windows.zip` from **Releases**, extract it and run `Delta Deck.exe`. No install. If SmartScreen warns: *More info → Run anyway*.

## Repository layout

```
app/       Electron app (main.js, preload.js, app.js, ai.js, srs.js, style.css, index.html)
  data/    cards.js — generated from content/
  assets/  icon and card diagrams
  vendor/  KaTeX
content/   card sources
  cards/       Turkish cards per chapter (chNN.py)
  cards_en/    English versions
  deep/        deep-dive layer (TR + EN)
  export_app.py  builds app/data/cards.js
```

## Build

```bash
python3 content/export_app.py        # regenerate app/data/cards.js
cd app && npm install
npm start                            # run locally
npm run pack:win                     # Windows build into app/dist/
```

Private study project. The book's text is not included; cards paraphrase and cite page numbers.
