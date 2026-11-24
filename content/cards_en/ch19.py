TITLE = "Default correlation pricing and trading"

DIAG_TEXT = {
    "n = 3, p = %5: temerrüt sayısı dağılımı, ρ = 0 vs ρ = 1": "n = 3, p = 5%: distribution of the number of defaults, ρ = 0 vs ρ = 1",
    "ρ = 0 (binom)": "ρ = 0 (binomial)",
    "ρ = 1 (ya hiç ya hepsi)": "ρ = 1 (none or all)",
    "Delta-hedge'li uzun korelasyon: index hedge'i I ile değişir": "Delta-hedged long correlation: the index hedge changes with I",
    "Net endeks koruma alımı (×100)": "Net index protection bought (×100)",
}

EN = {
    "c19-001": dict(
        q="What are the three main dimensions of the credit sector? The 'new' component in credit modeling?",
        a="(1) Understanding and engineering credit risk itself: separating the default component and trading it separately (CDS). (2) <b>Modeling</b>: the risk is an <b>event</b> (a 0–1 variable), it can't be approximated by continuous-state processes like rates/equities. (3) <b>Tranching</b> default risks → extracting default correlation; this chapter covers modeling, hedging and trading it.",
        ex="Real indicators aren't continuous either: EUR/USD is quoted to 4 decimals (pip .0001); on a typical day the reasonable number of real states doesn't exceed 200–300."),
    "c19-002": dict(
        q="How did banks' correlation books come about? In which tranches were they left long/short?",
        a="1990s: take loans from the originator, store them at the bank (warehouse) while cash flows settle, hedge in the meantime, sell as ABS; later CDO/CLO. Banks kept the <b>equity</b> (first loss, e.g., first 3%) tranche → subordination; mezzanine (3–6%, e.g., BBB) was sold with investment-grade ratings (institutions that can't hold speculative grade bought indirectly); senior/super senior stayed on balance sheet because their yield was very low (6–40 bp). "
          "Result: banks were <b>long equity</b> + <b>long senior/super senior</b>, <b>short mezzanine</b> → equity gains value with correlation, super senior loses → correlation trading, hedging and pricing had to be learned.",
        ex="Example: selling the first 10% default risk of 100 B-rated bonds to a hedge fund can leave remaining risk of A → credit enhancement. CDX mezzanine 3–7%; iTraxx 6–9% senior mezz, 9–12% senior, 12–22% super senior."),
    "c19-003": dict(
        q="n = 3, p = 5%, independent defaults: the distribution of D and the expected losses of the tranches?",
        a="\\(P(D=k)=\\binom nkp^k(1-p)^{n-k}\\) (no ρ parameter). \\(P(D=0)=.95^3=.857375\\); \\(P(D=1)=3(.05)(.95)^2=.135375\\); \\(P(D=2)=3(.05)^2(.95)=.007125\\); \\(P(D=3)=.000125\\). "
          "Expected loss (1 year, default at year-end): Equity (first default, 0–33%) <b>.142625</b>; Mezz (second, 33–66%) <b>.00725</b>; Senior (third, 66–100%) <b>.000125</b>."),
    "c19-004": dict(
        q="Derive single-period tranche spreads (N = 1). The similarity with a single-name CDS?",
        a="Equity: \\(0=B(t_0,T)[c^eP(D=0)-((1-R)-c^e)P(D\\ge1)]\\) →"
          "\\[c^e=(1-R)P(D\\ge1),\\quad c^m=(1-R)P(D\\ge2),\\quad c^s=(1-R)P(D=3)\\]"
          "The relation between each tranche's spread and its payout probability is the same as \\(c=p(1-R)\\) in a single-name CDS. p = 5%, R = 40%: \\(c^e\\approx.6\\times.1426=\\)<b>8.56%</b>.",
        ex="If n > 3 and there are fewer tranches than n, each tranche has several possible loss levels."),
    "c19-005": dict(
        q="Under perfect correlation (ρ = 1) what happen to the distribution and tranche spreads? Three general conclusions from the two extremes?",
        a="All names are the same: \\(P(D=0)=.95\\), \\(P(D=1),P(D=2)\\to0\\), \\(P(D=3)=.05\\) → the three tranches have the <b>same</b> spread (either no one or everyone defaults; a single risk to tranche). "
          "Conclusions: (1) as ρ → 1 tranche spreads converge. (2) As correlation goes from 0 to 1, equity's expected loss <b>falls</b>, senior's <b>rises</b>, mezzanine is in between (rises but less). (3) The distribution becomes more skewed, <b>both tails</b> fatten."),
    "c19-006": dict(
        q="Write the market-standard one-factor (Gaussian copula) latent variable model. How does it produce correlation?",
        a="\\[S_j=\\rho_jF+\\sqrt{1-\\rho_j^2}\\,\\epsilon_j,\\quad F,\\epsilon_j\\sim N(0,1),\\ E[\\epsilon_jF]=0\\]"
          "F is common, \\(\\epsilon_j\\) idiosyncratic. \\(E[S_j]=0\\), \\(E[S_j^2]=\\rho^2+1-\\rho^2=1\\), \\(\\text{Corr}(S_i,S_j)=\\rho_i\\rho_j\\). All with the same ρ → <b>compound correlation</b> (market convention), correlation \\(\\rho^2\\). "
          "Name j defaults when \\(S_j\\) first falls below the threshold \\(L_\\alpha\\): \\(p_i=P(\\rho F+\\sqrt{1-\\rho^2}\\epsilon_i\\le L_\\alpha)\\). There's no model of dependent 0–1 variables with a closed-form density → Monte Carlo.",
        ex="Other distributions can be used instead of the normal (e.g., Student-t; the sum may have no closed form). Although it resembles Merton's (1976) structural model, S has no structural interpretation; it is a tool for generating correlated binomial variables."),
    "c19-007": dict(
        q="What are the steps for finding implied correlation with Monte Carlo?",
        a="(1) Observe each name's CDS rate \\(c^i_t\\), compute the risk-adjusted \\(p_i\\), find the corresponding threshold \\(L^i_\\alpha\\). (2) Generate random numbers for F and \\(\\epsilon_i\\). (3) Assume a ρ, compute the \\(S_i\\); if \\(S_i\\lt L_\\alpha\\), \\(d_i=1\\). (4) \\(D=\\sum d_i\\). (5) Repeat m times → histogram of D = loss distribution → tranche spreads. "
          "<b>Implied correlation</b>: the ρ that makes the computed tranche spread equal the spread observed in the market."),
    "c19-008": dict(
        q="Example: n = 3, p = 1%, \\(\\rho^2=.36\\); F = −1.12615, ε = (−2.17236, 0.64374, −0.326163). What is D in this Monte Carlo draw?",
        a="ρ = .6, \\(\\sqrt{1-.36}=.8\\): \\(S_1=-2.41358\\), \\(S_2=-0.160698\\), \\(S_3=-0.936621\\). Threshold \\(L_{.01}=-2.32\\) (the 1% tail of the standard normal). Only \\(S_1\\lt-2.32\\) → \\(d=(1,0,0)\\), <b>D = 1</b>.",
        ex="The book writes the coefficients as '.25F + √64 ε'; the given S values match .6F + .8ε (Python check: −2.41358, −0.160698, −0.93662)."),
    "c19-009": dict(
        q="How do tranche values change as correlation changes (curves from a sample with n = 100, m = 1,000)?",
        a="Repeating for each \\(\\rho^2\\in[0,1]\\) gives three curves: <b>equity</b> value <b>rises</b> with correlation (monotonic), <b>mezzanine</b> is <b>U-shaped</b>, <b>senior</b> again monotonic (loses value with correlation).",
        ex="The book's equity spread computation in (53) is garbled in typesetting; the logic: no loss at 0 defaults, 1/3 at 1, 2/3 at 2, all at 3+."),
    "c19-010": dict(
        q="Why does the loss distribution depend so much on correlation? The central limit theorem connection.",
        a="\\(z_j=1\\{S_j\\le L_\\alpha\\}\\), \\(Z_n=\\sum z_j\\). CLT: even if the \\(z_j\\) are individually non-normal and correlated, with finite mean/variance, as n → ∞ \\(\\frac{\\sum z_i-\\sum\\mu_i}{\\sqrt{\\sum\\sigma_i^2}}\\) approaches the normal. "
          "But with finite n and <b>high correlation</b> convergence is slow; slower as ρ rises. At n ≈ 100 the distribution of D depends heavily on ρ and is far from normal; with perfect correlation the sum is a sum of identical \\(z_j\\)."),
    "c19-011": dict(
        q="Why is the equity tranche less risky when correlation rises? The popular correlation trade of 2004–2005 and its risks?",
        a="High correlation makes the 'very few defaults' extreme more likely (p constant) → equity risk falls, its value rises, its premium falls. Senior: high correlation raises the probability of losses that wipe out equity and mezzanine and hit senior too. "
          "Trade: <b>sell protection on the equity tranche</b>, hedge default probability moves by <b>buying mezzanine</b> protection → <b>long correlation</b>, large positive carry (2005–2007 average ~300 bp), positive convexity. "
          "Risks: (1) a single-name credit event → ~5–15% loss (depending on recovery); (2) a fall in correlation → MTM loss (a 100 bp correlation drop changes delta-hedged equity by ~1%); positions sometimes had to be liquidated."),
    "c19-012": dict(
        q="What are the signs of tranche deltas and correlation sensitivities?",
        a="\\(c^i=f^i(p_t,\\rho_t)\\). When p rises <b>all</b> tranche spreads rise: \\(\\Delta_i=\\partial c^i/\\partial I_t\\gt0\\), and because of subordination"
          "\\[\\Delta_e\\gt\\Delta_m\\gt\\Delta_s\\gt\\Delta_{sup}\\]"
          "The sign of correlation sensitivity changes: \\(\\partial c^e/\\partial\\rho\\lt0\\), \\(\\partial c^m/\\partial\\rho\\cong0\\), \\(\\partial c^s/\\partial\\rho\\gt0\\), \\(\\partial c^{sup}/\\partial\\rho\\gt0\\). Deltas are reported relative to the index (positions are hedged with the index)."),
    "c19-013": dict(
        q="How do you build a position neutral to index moves and long correlation? The hedge ratio?",
        a="Sell \\(N^e\\) of equity protection, buy \\(N^m=\\lambda N^e\\) of mezzanine protection:"
          "\\[\\lambda_t=\\frac{\\Delta^e_t}{\\Delta^m_t},\\quad\\frac{\\partial P_t}{\\partial I_t}=\\Delta^e-\\frac{\\Delta^e}{\\Delta^m}\\Delta^m=0\\]"
          "First-order delta-neutral; as the market moves \\(\\lambda_t\\) changes, the hedge is adjusted → gamma gains/losses. Contractual equation: 0–3% + 3–6% = 0–6% equity."),
    "c19-014": dict(
        q="How are tranche deltas computed? The three kinds of gamma in credit and the gamma profile of a long correlation position?",
        a="Delta: can't be differentiated as in Black-Scholes; with Monte Carlo change the index (or default probability) by \\(\\Delta I\\), recompute the tranche spread, divide the difference by \\(\\Delta I\\). "
          "<b>Gamma</b>: convexity to a uniform relative shift in all CDS spreads. <b>iGamma</b>: when a single CDS spread moves independently (others fixed). <b>nGamma</b>: half the names widen, half tighten. "
          "Delta-hedged long correlation: <b>long gamma</b>, <b>short iGamma and nGamma</b>. The gamma effect is most pronounced in equity and senior."),
    "c19-015": dict(
        q="Example: I = 30 → 40 → 30 bp; equity delta 18.5 / 15.1, 0–6 delta 8.9 / 10.1. The dynamic index hedge and gamma gain of a long correlation position with 100 of equity protection sold?",
        a="Day 1 (I = 30): mezzanine protection \\(\\frac{18.5}{8.9}100\\approx208\\). Index hedge: buy 18.5 × 100 of protection for equity, sell 8.9 × 100 for mezzanine → net <b>960</b> units of protection bought. "
          "Day 2 (I = 40): the correct net is (15.1 − 10.1) × 100 = 500 → <b>sell 460</b> units of protection. Day 3 (I = 30): back to 960 → buy 460. "
          "You sold protection while the index widened and bought it back while it tightened → a <b>convexity gain</b> like in an option or long bond.",
        ex="The book says '0–6 tranche' in the table header and mezzanine in the text; the [X] blank is 460."),
    "c19-016": dict(
        q="What is the correlation smile? Why was base correlation invented?",
        a="Extracting five <b>compound</b> implied correlations from the five standard tranche spreads, they are not the same, generally <b>skewed</b>; for mezzanine often <b>not unique</b> or <b>nonexistent</b>. "
          "<b>Base correlation</b>: the implied correlation for successive equity tranches (0–3%, 0–6%, 0–9% …); the arbitrage-free 0–6% spread is computed from 0–3% and 3–6%. Base correlation also gives a skew but <b>always exists and is unique</b>."),
    "c19-017": dict(
        q="How do dispersion and time effects affect tranche spreads?",
        a="<b>Dispersion</b>: how much single-name spreads differ from the index spread. Equity: as dispersion rises the spread rises (risk rises). Mezzanine: the spread rises as dispersion <b>falls</b>; senior/super senior resemble mezzanine. "
          "<b>Time</b>: as time to maturity shortens tranche values fall → tranche spread curves are generally upward sloping."),
    "c19-018": dict(
        q="Why may deltas weighted by tranche size not add up to 1?",
        a="If you sold index protection, the index spread you receive in the future stays the same after a default; but the weighted average of tranche spreads is seriously affected: at the first default the equity protection seller no longer receives premium, and the equity spread is the highest. Tranche spreads are unevenly distributed, the index has a single spread → the first default triggers the high-spread tranche, the average spread of the remaining tranche portfolio falls. If all traded upfront, the effect would disappear."),
    "c19-019": dict(
        q="Two names A, B: \\(p_A\\) = .03, \\(p_B\\) = .05, joint default probability \\(p_{11}\\) = .02. Independent? Default correlation?",
        a="If independent, \\(p_{11}=p_Ap_B=.0015\\); in reality .02 (more than 10 times) → correlated. "
          "\\(E[d_A]=p_A\\), \\(\\text{Var}(d_A)=p_A(1-p_A)\\). \\(\\text{Cov}=p_{11}-p_Ap_B=.02-.0015=.0185\\)"
          "\\[\\rho=\\frac{.0185}{\\sqrt{(.03)(.97)(.05)(.95)}}\\approx\\mathbf{0.50}\\]",
        ex="The book mixes indices in the table (p₁₁ both as 'both default' and as (1−pA)(1−pB) under independence); here p₁₁ = joint default."),
    "c19-020": dict(
        q="The May 2005 event: what happened, and why did the opposite of what the model predicted occur?",
        a="GM and Ford lost investment-grade status; many funds/banks were long correlation (sell equity protection, buy \\(N^M=\\lambda N^E\\) mezzanine protection). Equity spreads jumped, mezzanine spreads <b>fell</b> → both legs lost; implied correlation collapsed. iTraxx Crossover 5y 330 → 475 bp, then back to 380. "
          "Structural explanation: since the mid-1990s banks had sold cash CDO mezzanine tranches (short mezzanine, partly unhedged); GM/Ford were common in cash CDOs → they tried to cover this gap by <b>selling</b> mezzanine protection on the index → mezzanine tightened further; hedge funds <b>bought</b> equity protection to exit equity → equity widened.",
        ex="The Gaussian copula is not a structural model but a calibration tool → the explanation is intuitive. In Asia index tranching hadn't developed, so the effect was limited."),
    "c19-021": dict(
        q="Compress Chapter 19 into one model equation and one sentence.",
        a="\\(S_j=\\rho F+\\sqrt{1-\\rho^2}\\epsilon_j\\), \\(d_j=1\\{S_j\\lt\\Phi^{-1}(p_j)\\}\\), \\(D=\\sum d_j\\) → the generalization tranche spread \\(=(1-R)\\times\\)(probability the tranche is hit). "
          "Sentence: <b>The common factor clusters defaults; implied correlation is the ρ matching tranche prices; equity/mezz delta-neutral long correlation earns positive carry and gamma but is short iGamma (single-name shocks) and correlation collapses (May 2005).</b>"),
    "c19-022": dict(
        q="Variation: n = 3, p = 2%, R = 40%, independent. Equity, mezzanine and senior tranche spreads? At ρ = 1?",
        a="\\(P(D\\ge1)=1-.98^3=.0588\\) → \\(c^e=.6\\times.0588\\approx\\)<b>3.53%</b>. \\(P(D\\ge2)=3(.0004)(.98)+.000008=.001184\\) → \\(c^m\\approx\\)<b>7.1 bp</b>. \\(P(D=3)=.000008\\) → \\(c^s\\approx\\)<b>0.05 bp</b>. ρ = 1: all \\(.6\\times.02=\\)<b>1.2%</b>."),
    "c19-023": dict(
        q="Weekly application: in Python, with a one-factor Gaussian copula, compute the 1-year expected losses of the 0–3%, 3–6%, 6–9%, 9–12% tranches of a homogeneous 125-name portfolio (p = 2%, R = 40%) for ρ = 0.1, 0.3, 0.6. Verify the opposite movement of equity and senior with correlation and the U-shape of mezzanine.",
        a="Open-ended. Hint: conditional default probability \\(p(F)=\\Phi\\left(\\frac{\\Phi^{-1}(p)-\\rho F}{\\sqrt{1-\\rho^2}}\\right)\\), conditional binomial, numerical integral over F; tranche loss \\(\\min(\\max(L-a,0),d-a)/(d-a)\\)."),
}
