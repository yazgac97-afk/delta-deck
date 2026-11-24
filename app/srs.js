/* Spaced-repetition scheduler (SM-2 family: learning steps, ease factor, growing intervals).
   Card state: {type:'new'|'learn'|'review'|'relearn', step, due (ms), ivl (days), ease, reps, lapses, last} */
(function () {
  const MIN = 60 * 1000;
  const DAY = 24 * 60 * MIN;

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

  function fuzz(days) {
    if (days < 3) return days;
    const f = Math.max(1, Math.round(days * 0.05));
    return days + Math.round((Math.random() * 2 - 1) * f);
  }

  function startOfDay(ts) {
    const d = new Date(ts);
    d.setHours(4, 0, 0, 0); // day rolls over at 04:00 local
    if (new Date(ts).getHours() < 4) d.setDate(d.getDate() - 1);
    return d.getTime();
  }

  function dueAfterDays(now, days) {
    return startOfDay(now) + days * DAY;
  }

  // grade: 1 Again, 2 Hard, 3 Good, 4 Easy. Returns new state (does not mutate).
  function answer(state, grade, now, cfg) {
    const c = Object.assign({}, DEFAULTS, cfg || {});
    const s = Object.assign({}, state || newState());
    s.reps += 1;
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
        s.due = now + Math.round((cur + nxt) / 2) * MIN;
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
    const elapsed = Math.max(0, (now - (state.last || now)) / DAY);
    if (grade === 1) {
      s.lapses += 1;
      s.ease = Math.max(c.minEase, s.ease - 0.2);
      s.ivl = Math.max(1, Math.round(s.ivl * c.lapseFactor));
      s.type = "relearn";
      s.step = 0;
      s.due = now + c.relearnSteps[0] * MIN;
      return s;
    }
    const base = Math.max(s.ivl, Math.min(elapsed, s.ivl * 2));
    let ivl;
    if (grade === 2) {
      ivl = Math.max(s.ivl + 1, Math.round(base * c.hardFactor));
      s.ease = Math.max(c.minEase, s.ease - 0.15);
    } else if (grade === 3) {
      ivl = Math.max(s.ivl + 1, Math.round(base * s.ease));
    } else {
      ivl = Math.max(s.ivl + 2, Math.round(base * s.ease * c.easyBonus));
      s.ease = s.ease + 0.15;
    }
    s.ivl = Math.min(c.maxIvl, fuzz(ivl));
    s.due = dueAfterDays(now, s.ivl);
    return s;
  }

  // Human-readable preview of the next interval for each grade.
  function preview(state, now, cfg) {
    const out = {};
    for (const g of [1, 2, 3, 4]) {
      const s = answer(state, g, now, cfg);
      const ms = s.due - now;
      out[g] = ms;
    }
    return out;
  }

  function fmt(ms, lang) {
    const m = Math.round(ms / MIN);
    if (m < 60) return Math.max(1, m) + (lang === "tr" ? " dk" : "m");
    const h = Math.round(m / 60);
    if (h < 20) return h + (lang === "tr" ? " sa" : "h");
    const d = Math.round(ms / DAY);
    if (d < 31) return Math.max(1, d) + (lang === "tr" ? " g" : "d");
    const mo = d / 30;
    if (mo < 12) return mo.toFixed(1) + (lang === "tr" ? " ay" : "mo");
    return (d / 365).toFixed(1) + (lang === "tr" ? " yıl" : "y");
  }

  window.SRS = { newState, answer, preview, fmt, startOfDay, DAY, MIN, DEFAULTS };
})();
