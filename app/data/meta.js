// Display metadata layered over the card data (no card text is changed here).
window.DD_META = {
  version: "1.5.0",
  // English/Turkish labels for the eight card types, as named in the 1.1 product spec.
  types: {
    atom: { en: "Atomic", tr: "Atomik" },
    diyagram: { en: "Blind Diagram", tr: "Kör diyagram" },
    denklem: { en: "Contract Equation", tr: "Kontrat denklemi" },
    formul: { en: "Derive the Formula", tr: "Formülü türet" },
    kullanim: { en: "Who Uses It and Why", tr: "Kim / neden kullanır" },
    uygulama: { en: "Application", tr: "Uygulama" },
    zorlayici: { en: "Challenge", tr: "Zorlayıcı soru" },
    varyasyon: { en: "Variation", tr: "Varyasyon" },
  },
  // Which AI actions to surface first for each card type (the other actions sit under "More").
  aiTop: {
    atom: ["explain", "intuition", "real", "hook"],
    diyagram: ["explain", "example", "mistakes", "quiz"],
    denklem: ["explain", "formula", "compare", "mistakes"],
    formul: ["formula", "example", "intuition", "quiz"],
    kullanim: ["real", "purpose", "compare", "explain"],
    uygulama: ["example", "real", "mistakes", "explain"],
    zorlayici: ["mainpoints", "explain", "quiz", "hook"],
    varyasyon: ["formula", "example", "compare", "quiz"],
  },
  books: {
    pfe: { author: "Salih N. Neftci", title: "Principles of Financial Engineering", edition: { en: "2nd ed., Academic Press, 2008", tr: "2. baskı, Academic Press, 2008" } },
    sot: { author: "Euan Sinclair", title: "Option Trading", edition: { en: "Wiley, 2010", tr: "Wiley, 2010" } },
    ben: { author: "Colin Bennett", title: "Trading Volatility", edition: { en: "2014", tr: "2014" } },
    spot: { author: "Euan Sinclair", title: "Positional Option Trading", edition: { en: "Wiley, 2020", tr: "Wiley, 2020" } },
    bou: { author: "Mohamed Bouzoubaa & Adel Osseiran", title: "Exotic Options and Hybrids", edition: { en: "Wiley, 2010", tr: "Wiley, 2010" } },
    edx: { author: "Mohamed Bouzoubaa", title: "Equity Derivatives Explained", edition: { en: "Palgrave Macmillan, 2014", tr: "Palgrave Macmillan, 2014" } },
    tal: { author: "Nassim Nicholas Taleb", title: "Dynamic Hedging", edition: { en: "Wiley, 1997", tr: "Wiley, 1997" } },
    nefm: { author: "Salih N. Neftci", title: "An Introduction to the Mathematics of Financial Derivatives", edition: { en: "2nd ed., Academic Press, 2000", tr: "2. baskı, Academic Press, 2000" } },
  },
  // Captions, alt text and value tables for figures (keyed by image file name).
  figures: {
    "neftci_c05_irs.png": {
      cap: { en: "Perspective: the fixed-rate payer (swap buyer). Fixed leg: four payments of ½ × 7% × 1,000,000 = 35,000, shown as downward arrows (−35,000). Floating leg: ½ · L(tᵢ) · N received in arrears, upward arrows.",
        tr: "Bakış açısı: sabit ödeyen taraf (swap alıcısı). Sabit bacak: ½ × %7 × 1.000.000 = 35.000'lik dört ödeme, aşağı oklar (−35.000). Değişken bacak: ½ · L(tᵢ) · N vadesi sonunda alınır, yukarı oklar." },
      alt: { en: "Cash flow diagram of a 2-year USD 1 million pay-fixed 7% semiannual swap against 6-month Libor.", tr: "2 yıllık 1 milyon USD, %7 sabit öde / 6 aylık Libor al swap'ının nakit akışı diyagramı." },
    },
    "neftci_c03_fxswap.png": {
      cap: { en: "Perspective: the party that pays USD and receives EUR at t₀ and reverses at t₁ — a USD deposit plus a EUR loan written on one ticket. Up = receipt (+), down = payment (−).",
        tr: "Bakış açısı: t₀'da USD verip EUR alan ve t₁'de bunu tersine çeviren taraf — tek fişte USD mevduat + EUR kredi. Yukarı = giriş (+), aşağı = çıkış (−)." },
      alt: { en: "FX swap as a USD deposit plus a EUR loan: spot exchange today, reverse exchange at the forward rate at t₁.", tr: "FX swap: USD mevduat + EUR kredi; bugün spot, t₁'de forward kurdan ters değişim." },
    },
    "nefm_stopenv.png": {
      cap: { en: "Payoffs F(a) are the vertical stems; the dashed line is the value V, the smallest concave envelope. Stop where the stem touches the envelope: a1, a5, a7, a9, a10.",
        tr: "Ödemeler F(a) dikey çubuklar; kesikli çizgi V değeri, en küçük içbükey zarf. Çubuğun zarfa değdiği yerde dur: a1, a5, a7, a9, a10." },
      alt: { en: "Optimal stopping example: discrete payoffs and their concave envelope over eleven states.", tr: "Optimal durma örneği: on bir durumda ayrık ödemeler ve içbükey zarfı." },
      table: { head: { en: ["State", "Payoff F", "Value V", "Decision"], tr: ["Durum", "Ödeme F", "Değer V", "Karar"] },
        rows: [["a1", "0", "0", "stop"], ["a2", "1", "2", "continue"], ["a3", "3", "4", "continue"], ["a4", "2", "6", "continue"], ["a5", "8", "8", "stop"], ["a (S₀)", "4", "8.667", "continue"], ["a6", "5", "9.333", "continue"], ["a7", "10", "10", "stop"], ["a8", "3", "7", "continue"], ["a9", "4", "4", "stop"], ["a10", "0", "0", "stop"]],
        trWords: { stop: "dur", continue: "devam" } },
    },
    "nefm_vasyield.png": {
      cap: { en: "Model: Vasicek, α = 0.25, κ = 0.05, b = 0.015 (absolute, per year), λ = −0.10; yields are continuously compounded, annualized, −log B(0,T)/T, maturities 0.25–30 years, using R = κ − bλ/α − b²/(2α²).",
        tr: "Model: Vasicek, α = 0,25, κ = 0,05, b = 0,015 (mutlak, yıllık), λ = −0,10; getiriler sürekli bileşik, yıllık, −log B(0,T)/T, vadeler 0,25–30 yıl, R = κ − bλ/α − b²/(2α²)." },
      alt: { en: "Vasicek yield curves starting from short rates of 15%, 5% and 0.5%: downward, almost flat and upward sloping, all approaching the long yield.", tr: "Kısa faiz %15, %5 ve %0,5'ten başlayan Vasicek getiri eğrileri: aşağı eğimli, neredeyse düz ve yukarı eğimli; hepsi uzun vadeli getiriye yaklaşıyor." },
      table: { head: { en: ["Short rate r", "1y", "5y", "10y", "30y"], tr: ["Kısa faiz r", "1y", "5y", "10y", "30y"] },
        rows: [["15%", "13.91%", "10.93%", "8.97%", "6.71%"], ["5%", "5.07%", "5.22%", "5.30%", "5.38%"], ["0.5%", "1.08%", "2.65%", "3.64%", "4.78%"]] },
    },
  },
};
