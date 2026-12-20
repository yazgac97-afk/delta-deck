/* Delta Deck scheduler (SM-2 family: learning steps, ease factor, growing intervals).
   Card state: {type:'new'|'learn'|'review'|'relearn', step, due (ms), ivl (days), ease, reps, lapses, last}
   Pure and deterministic: every function takes `now` from the caller (injected clock) and the
   interval fuzz is derived from the card id and its review count, so the interval shown on a
   grade button is exactly the interval that grading saves.
   Transitions are unchanged from 1.0.0; only the fuzz source changed (1.0.0 used Math.random,
   which could make the preview differ from the saved date by a day on intervals ≥ 3 days).
   1.4.0: review intervals are fuzzed together so Hard < Good < Easy always holds, and Hard on a
   single learning/relearning step waits 1.5× the step instead of repeating Again (audit A-01, A-02). */
(function (root, factory) {
  const api = factory();
  if (typeof module === "object" && module.exports) module.exports = api;
  else root.SRS = api;
})(typeof self !== "undefined" ? self : this, function () {
  "use strict";
  const MIN = 60 * 1000;
  const DAY = 24 * 60 * MIN;
  const ROLLOVER_HOUR = 4; // the study day starts at 04:00 local time

  const DEFAULTS = {
    learnSteps: [1, 10],      // minutes
    relearnSteps: [10],       // minutes
    graduatingIvl: 1,         // days
    easyIvl: 4,               // days
    startEase: 2.5,
    minEase: 1.3,
    easyBonus: 1.3,
    hardFactor: 1.2,
    lapseFactor: 0.5,
    maxIvl: 3650,
  };

  function newState() {
    return { type: "new", step: 0, due: 0, ivl: 0, ease: DEFAULTS.startEase, reps: 0, lapses: 0, last: 0 };
  }

  // FNV-1a hash → [0, 1)
  function unit(seed) {
    let h = 2166136261;
    const s = String(seed);
    for (let i = 0; i < s.length; i++) { h ^= s.charCodeAt(i); h = Math.imul(h, 16777619); }
    return (h >>> 0) / 4294967296;
  }
  function fuzz(days, seed) {
    if (days < 3) return days;
    const f = Math.max(1, Math.round(days * 0.05));
    return days + Math.round((unit(seed) * 2 - 1) * f);
  }

  // Start of the study day containing ts (local time, 04:00 boundary). DST-safe: built from
  // calendar fields rather than by subtracting 24 h.
  function startOfDay(ts) {
    const t = new Date(ts);
    const d = new Date(t.getFullYear(), t.getMonth(), t.getDate(), ROLLOVER_HOUR, 0, 0, 0);
    if (t.getHours() < ROLLOVER_HOUR) d.setDate(d.getDate() - 1);
    return d.getTime();
  }
  // Start of the study day `days` study days after the one containing `now`.
  function dueAfterDays(now, days) {
    const d = new Date(startOfDay(now));
    d.setDate(d.getDate() + days);
    d.setHours(ROLLOVER_HOUR, 0, 0, 0);
    return d.getTime();
  }
  function endOfDay(now) { return dueAfterDays(now, 1); }
  function dayKey(ts) {
    const d = new Date(startOfDay(ts));
    return d.getFullYear() + "-" + String(d.getMonth() + 1).padStart(2, "0") + "-" + String(d.getDate()).padStart(2, "0");
  }

  // grade: 1 Again, 2 Hard, 3 Good, 4 Easy. Returns a new state (does not mutate).
  // seed: stable card id (used only for the deterministic fuzz).
  function answer(state, grade, now, cfg, seed) {
    if (![1, 2, 3, 4].includes(grade)) throw new Error("grade must be 1–4");
    if (typeof now !== "number" || !isFinite(now)) throw new Error("now must be a timestamp");
    const c = Object.assign({}, DEFAULTS, cfg || {});
    const prev = state || newState();
    const s = Object.assign({}, prev);
    s.reps = (s.reps || 0) + 1;
    s.last = now;
    const learning = s.type === "new" || s.type === "learn";
    const relearning = s.type === "relearn";

    if (learning || relearning) {
      const steps = relearning ? c.relearnSteps : c.learnSteps;
      if (s.type === "new") { s.type = "learn"; s.step = 0; }
      if (grade === 1) {
        s.step = 0;
        s.due = now + steps[0] * MIN;
      } else if (grade === 2) {
        const cur = steps[Math.min(s.step, steps.length - 1)];
        const nxt = steps[Math.min(s.step + 1, steps.length - 1)];
        // on the last (or only) step the average equals the step itself, which made Hard = Again
        // for relearning cards; there Hard waits 1.5× the step (still shorter than Good)
        const mins = nxt > cur ? Math.round((cur + nxt) / 2) : Math.round(cur * 1.5);
        s.due = now + mins * MIN;
      } else if (grade === 3) {
        if (s.step + 1 < steps.length) {
          s.step += 1;
          s.due = now + steps[s.step] * MIN;
        } else {
          s.ivl = relearning ? Math.max(1, s.ivl) : c.graduatingIvl;
          s.type = "review";
          s.step = 0;
          s.due = dueAfterDays(now, s.ivl);
        }
      } else {
        s.ivl = relearning ? Math.max(1, Math.round(s.ivl * 1.5)) : c.easyIvl;
        s.type = "review";
        s.step = 0;
        s.due = dueAfterDays(now, s.ivl);
      }
      return s;
    }

    // review card
    const elapsed = Math.max(0, (now - (prev.last || now)) / DAY);
    if (grade === 1) {
      s.lapses = (s.lapses || 0) + 1;
      s.ease = Math.max(c.minEase, s.ease - 0.2);
      s.ivl = Math.max(1, Math.round(s.ivl * c.lapseFactor));
      s.type = "relearn";
      s.step = 0;
      s.due = now + c.relearnSteps[0] * MIN;
      return s;
    }
    const iv = reviewIntervals(prev, now, c, seed, s.reps);
    if (grade === 2) s.ease = Math.max(c.minEase, s.ease - 0.15);
    else if (grade === 4) s.ease = s.ease + 0.15;
    s.ivl = iv[grade];
    s.due = dueAfterDays(now, s.ivl);
    return s;
  }
  // Hard, Good and Easy intervals (days) for a review card, computed together so that, after the
  // deterministic fuzz, Hard ≥ ivl+1 and Hard < Good < Easy always hold (1.3.0 fuzzed each grade on
  // its own, so Good could equal Hard or Easy). Unchanged otherwise: same bases, factors and seeds.
  function reviewIntervals(prev, now, c, seed, reps) {
    const elapsed = Math.max(0, (now - (prev.last || now)) / DAY);
    const ivl0 = prev.ivl || 0;
    const base = Math.max(ivl0, Math.min(elapsed, ivl0 * 2));
    const raw = {
      2: Math.max(ivl0 + 1, Math.round(base * c.hardFactor)),
      3: Math.max(ivl0 + 1, Math.round(base * prev.ease)),
      4: Math.max(ivl0 + 2, Math.round(base * prev.ease * c.easyBonus)),
    };
    const f = {};
    [2, 3, 4].forEach((g) => (f[g] = fuzz(raw[g], (seed || "") + "|" + reps + "|" + g)));
    f[2] = Math.max(ivl0 + 1, f[2]);
    f[3] = Math.max(f[2] + 1, f[3]);
    f[4] = Math.max(f[3] + 1, f[4]);
    [2, 3, 4].forEach((g) => (f[g] = Math.min(c.maxIvl, f[g])));
    return f;
  }

  // Next due time for each grade — computed with the same function the grade action uses.
  function preview(state, now, cfg, seed) {
    const out = {};
    for (const g of [1, 2, 3, 4]) out[g] = answer(state, g, now, cfg, seed).due - now;
    return out;
  }

  function fmt(ms, lang) {
    const tr = lang === "tr";
    const m = Math.round(ms / MIN);
    if (m < 60) return Math.max(1, m) + (tr ? " dk" : " min");
    const h = Math.round(m / 60);
    if (h < 20) return h + (tr ? " sa" : " h");
    const d = Math.round(ms / DAY);
    if (d < 31) return Math.max(1, d) + (tr ? " gün" : (d === 1 ? " day" : " days"));
    const mo = d / 30;
    if (mo < 12) return mo.toFixed(1) + (tr ? " ay" : " mo");
    return (d / 365).toFixed(1) + (tr ? " yıl" : " y");
  }

  // Formats the four grade previews; if rounding would show two different intervals with the same
  // text (e.g. 33 and 35 days both "1.1 mo"), those buttons show whole days instead.
  function fmtAll(pv, lang) {
    const out = {}; [1, 2, 3, 4].forEach((g) => (out[g] = fmt(pv[g], lang)));
    const tr = lang === "tr";
    [1, 2, 3, 4].forEach((g) => {
      const same = [1, 2, 3, 4].filter((h) => h !== g && out[h] === out[g] && pv[h] !== pv[g]);
      if (same.length) [g].concat(same).forEach((h) => { const d = Math.round(pv[h] / DAY); if (d >= 1) out[h] = d + (tr ? " gün" : d === 1 ? " day" : " days"); });
    });
    return out;
  }

  // Classifier shared by Today, the chapter table, statistics and the session queue.
  // Returns 'new' | 'learning' | 'review' and whether the card is due by `cutoff`.
  function classify(state) {
    if (!state || state.type === "new") return "new";
    if (state.type === "learn" || state.type === "relearn") return "learning";
    return "review";
  }

  return { newState, answer, preview, fmt, fmtAll, startOfDay, dueAfterDays, endOfDay, dayKey, classify, unit, DAY, MIN, DEFAULTS, ROLLOVER_HOUR };
});
