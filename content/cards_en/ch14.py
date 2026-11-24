TITLE = "Volatility engineering: variance swaps and volatility trades"

DIAG_TEXT = {
    "ATM call'un varyans vega'sı S'ye göre (K=100, σ=20%, T=0.1)": "Variance vega of an ATM call vs S (K=100, σ=20%, T=0.1)",
    "1/K² ağırlıklı 5 call (K=80…120): vega yaklaşık sabit": "5 calls weighted 1/K² (K=80…120): vega roughly constant",
    "Varyans vega": "Variance vega",
    "sadece C(100)/100²": "only C(100)/100²",
    "Varyans swapı (uzun): gerçekleşeni al, sabiti öde": "Variance swap (long): receive realized, pay fixed",
    " başlangıç": " inception",
    "t0'da nakit akışı yok": "no cash flow at t0",
}

EN = {
    "c14-001": dict(
        q="Why are classic volatility strategies (straddles, strangles, delta-hedged options) flawed at isolating volatility risk?",
        a="Whoever takes or hedges a position expects the random moves of the underlying to have a <b>known</b> effect on the position: the underlying is random but the payoff function must be known. "
          "The payoff functions of classic volatility strategies are <b>not invariant</b> to other risks; even if the expectation is realized, the payoff may have changed because of other variables → they are not satisfactory hedges. Solution: <b>variance/volatility swaps</b> whose payoff depends only on volatility."),
    "c14-002": dict(
        q="Why does the chapter work with variance rather than volatility? What does 'vega' mean here?",
        a="Variance (the second central moment) arises more naturally from the formulas; volatility (standard deviation) instruments require a <b>convexity adjustment</b>, variance instruments generally don't. "
          "Vega = <b>variance vega</b>: the price's sensitivity to \\(\\sigma^2\\) (not σ). In the text volatility and variance are used interchangeably in an intuitive sense."),
    "c14-003": dict(
        q="Volatility term structure trade example: what is the dealer doing, and what does it expect?",
        a="It <b>sells</b> short-dated 25-delta euro puts/dollar calls and <b>buys</b> longer-dated straddles: a 3-month straddle financed by selling two 1-month 25-delta puts (yesterday's cost 3.9% premium). "
          "Expectation: short-dated euro volatility falls <b>relative to</b> longer-dated (short vol is sold rich versus the longer maturity). Problem: even if the expectation is realized, the payoff is not invariant to the EUR/USD rate."),
    "c14-004": dict(
        q="Cross-instrument volatility trade example: cap-floor straddle vs swaption straddle. The position and its risk?",
        a="Around the 7-year area: <b>sell</b> a 2-year cap-floor straddle starting in 6 years at ~15% vol (short rate volatility), <b>buy</b> a 5-year swaption straddle at 10% (long). ~5% spread versus ~2% historically → profit from it narrowing. "
          "Risk: the payoff is not invariant to rate paths; even if volatilities behave as expected, the path taken by the rate level can create unexpected volatility.",
        ex="The book: there are structural differences between cap-floor and swaption volatilities, part of the spread may come from that; a smile makes it even more complex. 'Arbitrage' here is in the market sense: not risk-free."),
    "c14-005": dict(
        q="What is the basic difference between a stock/swap/FRA position and a volatility position taken through a straddle?",
        a="Debt-financed stock: gain \\(S_{t_1}-S_{t_0}\\), depends only on \\(S_{t_1}\\) and <b>linearly</b>; a short-term discount bond gains if the yield falls (convexity ignored) — the payoff is known. "
          "Volatility position via a straddle: the payoff diagram <b>shifts</b> with the paths of variables other than volatility: (1) rates, (2) the underlying price, (3) the implied volatility level can give different payoffs for the same realized volatility. In a variance swap the gain/loss depends <b>only</b> on realized volatility."),
    "c14-006": dict(
        q="Delta-hedged 100 ATM calls (S = K = 100, σ = 20%, T − t = 0.1, r = 0). Premium, delta, gamma, variance vega, and the expected gain if vol goes 20% → 30%?",
        a="C = <b>2.52</b> (position \\$252, borrowed). Delta: \\(100\\,\\partial C/\\partial S=51.2\\) → short 51 units of the underlying. Gamma: \\(100\\,\\partial^2C/\\partial S^2=6.3\\). Variance vega: \\(100\\,\\partial C/\\partial\\sigma^2=3{,}152\\). "
          "\\[100\\,\\partial C\\cong3{,}152(.09-.04)=157.6\\]"
          "All else constant, a gain of ~\\$158.",
        ex="This is the linear (vega) approximation. Full repricing at σ = 30% gives 100 × (3.78 − 2.52) ≈ \\$126; the price is also not exactly linear in σ²."),
    "c14-007": dict(
        q="Even if vol really rises from 20% to 30%, why might the trader not earn \\$157.6? What if S = 80?",
        a="Variance vega is a function of \\(S_t,t,r,\\sigma^2\\); when S changes, vega changes. Vega (×100): S = 80 → 0.0558, 90 → 7.47, 100 → 31.52, 110 → 10.62, 120 → 0.54. "
          "If S goes to 80, \\(5.6(.09-.04)=0.28\\): almost zero gain; with a carrying cost the position <b>loses</b>. Once S moves away from the strike, volatility exposure drops sharply."),
    "c14-008": dict(
        q="Why does a volatility hedge 'slip' over time? Three causes other than S?",
        a="A delta-neutral option hedge held against a constant volatility exposure can almost entirely <b>disappear</b> when S moves, leaving the institution with a naked volatility position. "
          "Other causes: (1) <b>smile</b> effects, (2) <b>interest rate</b> effects, (3) in some instruments, shifts in <b>correlation</b> parameters."),
    "c14-009": dict(
        q="Static position: 100 ATM straddles (same parameters). Vega table, gain, and the difference from the dynamic position?",
        a="Straddle vega (×100, put + call): S = 80 → 11, 90 → 1,493, 100 → <b>6,304</b>, 110 → 2,124, 120 → 108. If S stays at 100, \\(6{,}304(.05)=315.2\\) (roughly twice the dynamic position); if S goes to 80, ~0.56. "
          "Big difference: a static straddle without a delta hedge also gains from the <b>realized</b> S move: if S stays at 80 until expiry the put leg pays 20 and the position gains whatever the vega."),
    "c14-010": dict(
        q="What is the key to building a pure volatility position? Why should it be possible with an option portfolio?",
        a="Building a <b>synthetic</b> with liquid instruments that fully isolates volatility, whose value changes <b>only</b> when volatility changes (invariant exposure). "
          "(1) Chapters 11–12: with options over a wide range of strikes and complete markets, any payoff can be built. (2) If a single option's vega falls as you move away from the strike, combining options at different strikes appropriately gives a portfolio whose vega is insensitive to S: a horizontal line from small smooth curve pieces."),
    "c14-011": dict(
        q="How do you build a constant-vega portfolio? Why are the weights \\(1/K^2\\)?",
        a="Summing three calls with equal weights reduces vega's sensitivity to S but is not optimal: the more OTM (higher strike) option should get more weight. "
          "\\[V=\\sum_K\\frac{1}{K^2}C(S_t,t,K),\\quad K=80,90,100,110,120\\]"
          "Vega is roughly constant over \\(80-\\epsilon\\lt S_t\\lt120+\\epsilon\\); the range can be extended by adding more strikes.",
        ex="Python check (σ = 20%, T = 0.1): Σ vega/K² ≈ 0.0050, nearly constant for S = 90–105; it drops at the 80 and 120 ends (0.0045, 0.0038)."),
    "c14-012": dict(
        q="The payoff of the constant-vega portfolio becomes what function of \\(\\sigma^2\\)? This approach extends which general strategy?",
        a="\\[V(\\sigma^2)=a_0+a_1\\sigma^2+\\text{small},\\quad a_1=\\frac{\\partial V}{\\partial\\sigma^2}\\]"
          "for \\(S_{min}=K_0\\lt S_t\\lt K_n=S_{max}\\) → the volatility position is like an ordinary long position with positive slope. "
          "Again a <b>synthetic</b>, but matching not cash flows but a <b>sensitivity factor</b> (constant vega). In practice with calls and puts, the liquid ones."),
    "c14-013": dict(
        q="What are the two practical problems of the static constant-vega portfolio?",
        a="(1) <b>Smile</b>: the portfolio consists of options of different moneyness; if σ depends on K (σ(K) generally rises as K falls), the smile must be correctly specified and modeled in advance. "
          "(2) <b>Liquidity</b>: OTM options are chosen because they are liquid; over time moneyness changes, the ITM ones become illiquid, the ones left out become liquid → a problem if the static portfolio needs to be unwound."),
    "c14-014": dict(
        q="Write the T2 payoff of a variance swap and draw its cash flow.",
        a="\\[V(T_1,T_2)=[\\sigma^2_{T_1,T_2}-F^2_{t_0}](T_2-T_1)N\\]"
          "\\(\\sigma_{T_1,T_2}\\): the volatility rate realized over \\([T_1,T_2]\\) ('floating', observed at T2); \\(F_{t_0}\\): the 'fixed' volatility rate quoted at t0. Value zero at t0, no cash changes hands: \\(V(t_0,T_1,T_2)=0\\). "
          "A volatility rate is defined for a given interval, like an interest rate."),
    "c14-015": dict(
        q="Floating leg: define realized variance (discrete and continuous). How is μ chosen?",
        a="Split \\([T_1,T_2]\\) into intervals δ (e.g., days): \\(\\sigma^2_{t_i}\\delta=\\left[\\frac{S_{t_i}-S_{t_{i-1}}}{S_{t_{i-1}}}-\\mu\\delta\\right]^2\\)."
          "\\[\\sigma^2_{T_1,T_2}(T_2-T_1)=\\sum_{i=1}^n[\\cdot]^2\\xrightarrow{\\delta\\to0}\\int_{T_1}^{T_2}\\left[\\frac{dS_t}{S_t}-\\mu dt\\right]^2=\\int_{T_1}^{T_2}\\sigma^2_tdt\\]"
          "μ: the annual expected change; it can be zero or an estimated mean but must be defined <b>explicitly</b> in the contract (μ = 0 → sum of squared returns).",
        ex="The book's (38) has \\(S_{t_i}\\) in the denominator, (37) has \\(S_{t_{i-1}}\\); as a return definition (37) is correct. There are other definitions of short-period variance too (e.g., the estimated variance of intraday price changes)."),
    "c14-016": dict(
        q="How do you determine the fixed volatility \\(F_{t_0}\\)?",
        a="The swap is designed to be worth zero at t0. Complete markets, constant r, \\(\\tilde P\\) risk-neutral (money-market normalization; settlement at T2):"
          "\\[F^2_{t_0}=E^{\\tilde P}_{t_0}[\\sigma^2_{T_1,T_2}]=\\frac{1}{T_2-T_1}E^{\\tilde P}_{t_0}\\left[\\int_{T_1}^{T_2}\\left[\\frac{dS_t}{S_t}-\\mu dt\\right]^2\\right]\\]"
          "Discrete: the expectation of the sum of squared returns. Once the arbitrage-free dynamics are specified, it is computed with Monte Carlo or a tree."),
    "c14-017": dict(
        q="Derive the replicating expression for a variance swap with Itô.",
        a="\\(dS_t=\\mu S_tdt+\\sigma(S_t,t)S_tdW_t\\) (σ(S,t): <b>local volatility</b>). \\(Z_t=\\log S_t\\): \\(d\\log S_t=[\\mu-\\frac12\\sigma^2]dt+\\sigma dW_t\\). Subtract: \\(\\frac{dS_t}{S_t}-d\\log S_t=\\frac12\\sigma^2dt\\) → volatility isolated. Integrate:"
          "\\[2\\int_{T_1}^{T_2}\\frac{1}{S_t}dS_t-2\\log\\frac{S_{T_2}}{S_{T_1}}=\\int_{T_1}^{T_2}\\sigma(S_t,t)^2dt\\]"
          "S is a traded asset → the left side replicates the total percentage variance."),
    "c14-018": dict(
        q="What is the financial engineering interpretation of the two terms in the replication formula? How does a trader short a variance swap hedge?",
        a="\\(\\int\\frac{1}{S_t}dS_t\\): hold \\(1/S_t\\) units of the underlying each dt (S = 100 → 0.01 units = \\$1), rebalance continuously → <b>trading P&L of a dynamic portfolio</b> (in general \\(\\int f(S_t)dS_t\\) = the gain from holding f(S_t) units). "
          "\\(\\int d\\log S_t=\\log S_{T_2}-\\log S_{T_1}\\): a <b>static</b> position, a <b>log contract</b> written at T1 paying this difference at T2. "
          "Short a variance swap: dynamically <b>long</b> \\(S_t\\) (2/S_t units) + statically <b>short</b> the log contract (2 units). Complete markets are assumed."),
    "c14-019": dict(
        q="What are three caveats/uses for the variance swap's fixed leg \\(F^2_t\\)?",
        a="(1) A <b>benchmark</b> for new products; volatility options should be written on it. But it was obtained with the risk-neutral measure → <b>not an unbiased forecast</b> of future variance; like FRA prices it contains a <b>risk premium</b>. "
          "(2) It need not equal the implied volatility of the same period; the <b>smile</b> drives another wedge between \\(F_t\\) and ATM vol. (3) A good indicator of volatility exposures and option books for risk management."),
    "c14-020": dict(
        q="IFR (1998) reading: why did hedge funds turn to volatility swaps? How does the product work?",
        a="Pure volatility funds were born; directional and convertible arbitrage funds want to manage vega. Volatility swap: a cash-settled forward bet on volatility. If the client sells vol, the dealer pays fixed vol on the notional and the investor pays the annualized realized volatility of the S&P 500; netted at maturity. "
          "Classic trades (like caps/floors) are exposed to price risk; as the price approaches the strike the hedge's gamma effect can lose more than the vol gain. The swap 'makes vega easy to grasp and manage'."),
    "c14-021": dict(
        q="Distinguish the chapter's four volatility concepts.",
        a="<b>Realized/historical</b>: the second moment under the real-world P, estimated from a sample: \\(\\hat\\sigma_t=\\sqrt{\\sum(x_{t-i}-\\bar x)^2/m}\\); the variance swap's floating leg. "
          "<b>Implied</b>: the σ that returns the observed price from a formula (BS) — <b>formula-dependent</b> ('Black volatility' for rates); may differ systematically from realized because of stochastic vol, risk premia and BS violations. "
          "<b>Local</b>: σ(S,t) in the SDE; the function that replicates prices at all K and T → a calibration concept, not a single number but a <b>volatility surface</b>. "
          "<b>Variance swap volatility</b>: the risk-neutral expectation of future average squared deviations → differs from real-world volatility.",
        ex="The book: today most traders quote volatility directly and compute the option price from it."),
    "c14-022": dict(
        q="The chapter's methods are limited to which definition of volatility?",
        a="The case where the volatility parameter is a function of <b>time and the underlying price</b> only (local vol). For more complex volatility specifications (e.g., stochastic vol) the methods must be modified."),
    "c14-023": dict(
        q="Compress Chapter 14 into one equation and one sentence.",
        a="\\(\\int_{T_1}^{T_2}\\sigma^2dt=2\\int\\frac{dS}{S}-2\\log\\frac{S_{T_2}}{S_{T_1}}\\) and its static counterpart \\(\\sum\\frac{1}{K^2}\\)·options. "
          "Sentence: <b>Straddle/delta-hedge vega slips with S; a 1/K²-weighted option strip (≈ log contract) + dynamic delta replicates realized variance purely, and the fair price of a variance swap is its risk-neutral expectation.</b>"),
    "c14-024": dict(
        q="Variation: in the same ATM call position, if vol rises 20% → 25%, what is the gain by the vega approximation? If S has moved to 110?",
        a="\\(\\Delta\\sigma^2=.0625-.04=.0225\\). S = 100: \\(3{,}152\\times.0225\\approx\\$71\\). S = 110: vega 1,062 → \\(\\approx\\$24\\). Volatility rose 5 points in σ but the variance gain depends heavily on where S is."),
    "c14-025": dict(
        q="Weekly application: build a 1/K²-weighted OTM put + call strip from liquid strikes in BIST30 (VİOP) index options and plot its total variance vega against S with Black-Scholes. How wide is the roughly constant vega region? What changes when you account for the smile?",
        a="Open-ended. Check: a single ATM option's vega drops quickly away from the strike; the strip should give a flat region. The number and spacing of liquid strikes determine the width of the region. Verify contract specifications and liquid strikes from current VİOP data."),
    "c14-026": dict(
        q="Weekly application: compute realized variance (μ = 0) for USD/TRY or BIST100 from daily closes over the last 3 months; compare with the ATM implied volatility of the same maturity. What does the difference say?",
        a="Open-ended. Formula: \\(\\sigma^2=\\frac{252}{n}\\sum r_i^2\\). If implied > realized, the market may be paying a volatility risk premium or expecting higher future volatility; the variance swap price is also affected by the smile."),
}
