// Book registry. Neftci PFE keeps its original data file and storage key so existing progress is kept.
// Other books add themselves with data/<code>.js, loaded after this file.
window.DD_BOOKS = window.DD_BOOKS || [];
window.DD_BOOKS.unshift({
  code: "pfe",
  store: "neftci_pfe_v1",
  short: "Neftci · Principles of Financial Engineering",
  cite: "Neftci (2008)",
  year: 2008,
  prompt: "Salih N. Neftci, \"Principles of Financial Engineering\" (2nd ed., 2008)",
  sub: { en: "Principles of Financial Engineering · 2nd ed.", tr: "Principles of Financial Engineering · 2. baskı" },
  mtitle: { en: "Neftci's <i>Principles of Financial Engineering</i> (2nd ed.)", tr: "Neftci'nin <i>Principles of Financial Engineering</i> (2. baskı)" },
  data: window.NEFTCI_DATA,
});
