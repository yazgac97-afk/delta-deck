TITLE = "Applications of the fundamental theorem: Monte Carlo, calibration, quantos"

DIAG_TEXT = {
    "EUR/USD: 3 Monte Carlo yolu (dijital, K=1.091, H=1.08)": "EUR/USD: 3 Monte Carlo paths (digital, K=1.091, H=1.08)",
    "Gün": "Day",
    "Yol 1 → ITM, bariyere değmez": "Path 1 → ITM, never touches barrier",
    "Yol 2 → ITM": "Path 2 → ITM",
    "Yol 3 → OTM": "Path 3 → OTM",
    "BDT Libor ağacı (kitap sonucu, p = ½)": "BDT Libor tree (book result, p = ½)",
    "Caplet ve floorlet payoff'u (ATM strike = forward oran)": "Caplet and floorlet payoff (ATM strike = forward rate)",
}

EN = {
    "c12-001": dict(
        q="What is Chapter 12's starting equation, and why is the T-maturity bond a good candidate for the normalizer \\(Z_t\\)?",
        a="\\[\\frac{C(S_t,t)}{Z_t}=E^{\\tilde P}_t\\left[\\frac{C(S_T,T)}{Z_T}\\right]\\]"
          "With positive state prices <b>many</b> \\(\\tilde P\\) exist, each tied to a normalization; the choice is a matter of convenience and data. "
          "We want \\(Z_T\\) to be <b>constant</b>: the T-maturity default-free bond has \\(Z_T=1\\)."),
    "c12-002": dict(
        q="Which three applications of the fundamental theorem are in Chapter 12? What warning does the book give?",
        a="(1) <b>Monte Carlo</b>: computing the expectation in (1) by the law of large numbers (directly for European style). "
          "(2) <b>Calibration</b>: choosing model parameters from liquid arbitrage-free prices (BDT). (3) <b>Quantos</b>: switching between domestic and foreign risk-neutral measures (conceptual). "
          "Warning: this is an overview; Monte Carlo and calibration are complex numerical procedures, and naive implementation may not give satisfactory results."),
    "c12-003": dict(
        q="Why does the analytical route to \\(C(S_t,t)\\) require a two-variable integral, and how does it simplify?",
        a="\\[C(S_t,t)=Z_t\\int\\int\\frac{C(S_T,T)}{Z_T}\\tilde f(S_T,Z_T)\\,dS_TdZ_T\\]"
          "\\(Z_T\\) is random and may be correlated with \\(S_T\\) → a <b>joint</b> density. If \\(Z_t\\) is chosen as the T-maturity bond, \\(Z_T=1\\) and \\(\\tilde f\\) becomes univariate. Still, often there is no closed form → numerical (Monte Carlo or PDE)."),
    "c12-004": dict(
        q="The basic idea of Monte Carlo: how is \\(E^P[g(X)]\\) computed for \\(X\\sim N(\\mu,\\sigma)\\)?",
        a="Analytical: \\(\\int g(x)\\frac{1}{\\sqrt{2\\pi\\sigma^2}}e^{-\\frac{(x-\\mu)^2}{2\\sigma^2}}dx\\) (if a closed form exists). "
          "Easy route: draw \\(N\\) independent replicas from the correct distribution, <b>law of large numbers</b>: \\[\\frac1N\\sum_{i=1}^Ng(x_i)\\to E^P[g(X)]\\] Sufficient condition \\(E^P[g(X)]\\lt\\infty\\)."),
    "c12-005": dict(
        q="Which normalizer is used in Monte Carlo pricing? What changes if \\(r\\) is random?",
        a="The savings account \\(B_t=e^{\\int_0^tr_udu\\,}\\): \\(\\frac{S_t}{B_t}=E^{\\tilde P}_t[\\frac{S_T}{B_T}]\\). "
          "If \\(r_t\\) is random, a model defining the <b>joint</b> dynamics of \\(S_T,B_T\\) must be built and replicas of both drawn together; in the simple case r is constant."),
    "c12-006": dict(
        q="Write the four steps of pricing a European call with Monte Carlo at a constant rate.",
        a="\\(C(t)=e^{-r(T-t)}E^{\\tilde P}_t[\\max(S_T-K,0)]\\). Discretized risk-neutral dynamics: \\(S_{t+\\Delta}=(1+r\\Delta)S_t+\\sigma S_t\\Delta W_t\\), \\(\\Delta W\\sim N(0,\\Delta)\\). "
          "(1) Choose Δ, generate normal random numbers. (2) Use the dynamics to find N terminal values \\(S^j_T\\). (3) \\(C(T)^j=\\max(S^j_T-K,0)\\). (4) \\[C(t)=e^{-r(T-t)}\\frac1N\\sum_jC(T)^j\\]"
          "r is in the drift because \\(\\tilde P\\) is used."),
    "c12-007": dict(
        q="Example: EUR/USD call, K = 1.095, S0 = 1.09, σ = 10%, r = 2%, r_f = 3%, T = 5 days, Δ = 1 day, N = 3 paths. Only path 1 is ITM (payoff .011). Premium?",
        a="\\[C=e^{-.02\\cdot5/365}\\cdot\\tfrac13(.011+0+0)=.0037\\]"
          "Note: the drift is \\((r-r_f)S\\Delta\\), not \\(rS\\Delta\\) as for a stock; the currency earns foreign interest. So few paths are never used in real life.",
        ex="Running the book's random numbers (19)–(21) through (22), the paths don't match the table (e.g., path 1 day 5 gives 1.1129, the table says 1.1060). The result is consistent with the tabulated paths; the computed .00367 ≈ .0037."),
    "c12-008": dict(
        q="Why is the risk-neutral drift of an FX rate \\(r-r_f\\)? Derive it with state prices.",
        a="Foreign currency is an interbank deposit and earns foreign interest (like a stock dividend). \\(S_t=\\sum(1+r_f\\Delta)S^i_TQ_i\\); with \\(\\tilde p_i=(1+r\\Delta)Q_i\\)"
          "\\[\\frac{1+r\\Delta}{1+r_f\\Delta}=E^{\\tilde P}_t\\left[\\frac{S_T}{S_t}\\right]\\approx1+(r-r_f)\\Delta\\]"
          "→ \\(dS_t=(r-r_f)S_tdt+\\sigma S_tdW_t\\). If r, r_f are stochastic, the rate dynamics must also be modeled."),
    "c12-009": dict(
        q="How is a digital (binary) FX call (pays R in domestic currency if S_T > K) priced with Monte Carlo?",
        a="\\[C(t)=Re^{-r(T-t)}E^{\\tilde P}_t[I_{\\{S_T\\gt K\\}}]=Re^{-r(T-t)}\\text{Prob}(S_T\\gt K)\\approx e^{-r(T-t)}R\\frac mN\\]"
          "m = number of paths ending above K. Here Monte Carlo computes a risk-neutral <b>probability</b>. The drift is the rate differential, but <b>discounting is with the domestic rate only</b>."),
    "c12-010": dict(
        q="Example: same parameters, digital call K = 1.091 paying \\$100; then a knock-out barrier H = 1.08 is added. The two prices?",
        a="Vanilla digital: 2 of 3 paths above 1.091 → \\(e^{-.02\\cdot5/365}\\cdot\\frac23\\cdot100\\)=<b>\\$66.6</b>. "
          "Knock-out: in addition the path must never fall below 1.08 → only 1 path → <b>\\$33.3</b>. The barrier one is cheaper; the vanilla needs only the terminal value, the barrier needs the <b>whole path</b>."),
    "c12-011": dict(
        q="How does path dependency change Monte Carlo?",
        a="For a vanilla only the T value of the path is used. If there are interim payments or constraints such as a barrier (e.g., down-and-out call: did \\(S_u\\lt H\\) happen?), the <b>whole path</b> must be checked; these assets are path-dependent."),
    "c12-012": dict(
        q="What is discretization bias? How is it avoided for a geometric process?",
        a="\\(S_{t+\\Delta}=(1+r\\Delta)S_t+\\sigma S_t\\Delta W_t\\) is only an approximation of the continuous-time dynamics. The geometric SDE has a closed-form solution:"
          "\\[S_T=S_{t_0}e^{r(T-t_0)-\\frac12\\sigma^2(T-t_0)+\\sigma(W_T-W_{t_0})}\\]"
          "Drawing \\(W_T-W_{t_0}\\sim N(0,T-t_0)\\) gives <b>exact</b> replicas. A mean-reverting model also has a closed form; in general discretization may introduce bias."),
    "c12-013": dict(
        q="What are the three areas of improvement for Monte Carlo in real life?",
        a="(1) How to choose random numbers with a computer. (2) 'Tricking' the system for the highest accuracy in the shortest time. (3) <b>Reducing the variance</b> of the computed prices for a given number of draws."),
    "c12-014": dict(
        q="What is calibration? Which three steps does the BDT model follow?",
        a="Choosing model parameters so that observed arbitrage-free benchmark prices are <b>reproduced</b> by the model. "
          "BDT (calibrates paths of the spot rate \\(r_t\\)): (1) Take benchmark zero-coupon bond prices and volatilities (from caps/floors or swaptions). (2) Extract the arbitrage-free dynamics of the relevant variable from them. (3) Price <b>other</b> interest-sensitive securities with these dynamics."),
    "c12-015": dict(
        q="Derive the bond pricing functions for BDT from the fundamental theorem.",
        a="The \\(t_3\\) return of a 1-year Libor deposit is \\([(1+L_{t_0})(1+L_{t_1})(1+L_{t_2})]_i\\); the second row \\(B(t_0,t_3)=\\sum Q_i\\). With \\(\\tilde p_i=[\\cdots]_iQ_i\\)"
          "\\[B(t_0,t_3)=E^{\\tilde P}_{t_0}\\left[\\frac{1}{(1+L_{t_0})(1+L_{t_1})(1+L_{t_2})}\\right]\\]"
          "similarly \\(B(t_0,t_1)=\\frac{1}{1+L_{t_0}}\\) (already known), \\(B(t_0,t_2)=E^{\\tilde P}[\\frac{1}{(1+L_{t_0})(1+L_{t_1})}]\\)."),
    "c12-016": dict(
        q="How many equations and unknowns are there in a 3-period BDT tree? How is the gap closed?",
        a="Equations: 3 bond prices + 2 volatilities (\\(\\sigma_0=0\\), \\(L_{t_0}\\) already observed) = <b>5</b>. Unknowns: \\(L_0,L^u_1,L^d_1,L^{uu}_2,L^{ud}_2,L^{du}_2,L^{dd}_2\\) = <b>7</b>. "
          "Two extra constraints: volatility depends only on time → \\(L^{uu}_2L^{dd}_2=L^{ud}_2L^{du}_2\\); the tree recombines → \\(L^{uu}_2L^{dd}_2=(L^{ud}_2)^2\\)."),
    "c12-017": dict(
        q="In a p = ½ binomial tree, derive Libor's percentage volatility from the node values.",
        a="\\(\\text{Var}(L_i|u)=E[(\\ln L_i-\\overline{\\ln L_i})^2]\\), \\(\\overline{\\ln L}=\\frac12[\\ln L^{uu}+\\ln L^{ud}]\\) →"
          "\\[\\sigma^u_i=\\frac12\\ln\\frac{L^{uu}_i}{L^{ud}_i},\\quad\\sigma^d_i=\\frac12\\ln\\frac{L^{du}_i}{L^{dd}_i}\\]"
          "Percentage volatility, because the cap/floor market quotes volatility this way. p = ½ may look strong at first but is not a constraint."),
    "c12-018": dict(
        q="BDT example: B(t0,t1) = .95, B(t0,t2) = .90, B(t0,t3) = .83, σ1 = 15%, σ2 = 20%. How do you solve the tree, and the result?",
        a="The system is recursive but nonlinear → forward, nonlinear (hill-climbing) solution: first \\(L_0=1/.95-1\\), then \\(L^u_1,L^d_1\\) with \\(B_2\\) and \\(\\frac12\\ln(L^u_1/L^d_1)=.15\\), then the last three unknowns. "
          "Result: \\(L_0\\)=5.26%, \\(L^u_1\\)=6.39%, \\(L^d_1\\)=4.73%, \\(L^{uu}_2\\)=11.8%, \\(L^{ud}_2=L^{du}_2\\)=7.9%, \\(L^{dd}_2\\)=5.3%. All four paths are equally likely (¼).",
        ex="The text (53)–(55) writes .95/.87/.79 but the result matches .95/.90/.83 in Figure 12-1 (with .87/.79, L1u ≈ 10.6%). The exact solution with B3 = .83 gives ≈ 12.2/8.2/5.5% at t2; the book's tree corresponds to B3 ≈ .832."),
    "c12-019": dict(
        q="What are three uses of an arbitrage-free BDT tree?",
        a="(1) Baskets of options on Libor: <b>caps and floors</b> (very liquid). (2) <b>Swaps</b> and related derivatives. (3) <b>Forward</b> caps, floors and swaps."),
    "c12-020": dict(
        q="Draw the caplet and floorlet payoffs. What is a cap? What is the ATM strike?",
        a="Caplet: an option on a specific \\(L_{t_i}\\); if Libor rises above the cap rate \\(L_K\\) the buyer is compensated, slope \\(N\\delta\\). Expiry \\(t_i\\), payment \\(t_{i+1}\\); it 'caps' the buyer's interest cost. "
          "Consecutive caplets on \\(L_{t_i},\\dots,L_{t_{i+\\tau}}\\) → a τ-period <b>cap</b>. The ATM caplet/floorlet strike = that period's forward rate."),
    "c12-021": dict(
        q="Price a caplet with the BDT tree: N = \\$1M, L_K = 6.5%, L_{t2} observed, payment at t3. Why can't the discount factors be taken outside the expectation?",
        a="\\[C(t_0)=E^{\\tilde P}_{t_0}\\left[\\frac{N\\max(L_{t_2}-L_K,0)}{(1+L_{t_0})(1+L_{t_1})(1+L_{t_2})}\\right]\\]"
          "3 of 4 paths are ITM: \\(.25[\\frac{53000}{1.0526\\cdot1.0639\\cdot1.118}+\\frac{14000}{1.0526\\cdot1.0473\\cdot1.079}+\\frac{14000}{1.0526\\cdot1.0639\\cdot1.079}]\\) ≈ <b>\\$16.4–16.6 thousand</b>. "
          "The discount factors are <b>random</b>; although the recombining middle node gives the same \\(L_2\\), the two middle paths have different average rates → different discounting.",
        ex="The book uses 14,400 for the middle paths and finds \\$16,587; 7.9% − 6.5% = 1.4% → it should be 14,000, giving ≈ \\$16,422."),
    "c12-022": dict(
        q="The assumptions of the BDT model and why it was preferred despite being simple?",
        a="Assumptions: <b>single factor</b> (the short rate is the only driver → bond prices perfectly correlated); lognormal rates in the limit; no taxes or transaction costs; arbitrage-free data. "
          "It was preferred until the Forward Libor Model: (1) few parameters → fewer errors; (2) traders learn to adjust for its weaknesses; (3) a tried, simple model with known weaknesses can beat a complex model without a track record (so can Black-Scholes)."),
    "c12-023": dict(
        q="Which three additions are needed to the BDT example in the real world?",
        a="(1) <b>Day-count</b> conventions must be corrected. (2) If <b>settlement</b> is at t = 2, extra discounting from t = 3 to t = 2. (3) The market prices not single caplets but <b>caps</b> made of several caplets."),
    "c12-024": dict(
        q="What is the problem of the quanto forward? Set up the three-asset state price system.",
        a="\\(V(t_0)=e^{-r(T-t_0)}E^{\\tilde P}_{t_0}x_{t_0}[S^*_T-F_{t_0}]=0\\) → \\(F_{t_0}=E^{\\tilde P}_{t_0}[S^*_T]\\): the expectation of the foreign-currency \\(S^*\\) under the <b>domestic</b> measure (the Q's are in domestic currency). "
          "Rows: domestic savings (1 → \\(1+r(T-t_0)\\)), foreign savings (\\(x_{t_0}\\) → \\(x^i_T[1+r^*(T-t_0)]\\)), foreign stock (\\(x_{t_0}S^*_{t_0}\\) → \\(x^i_TS^{*i}_T\\)). "
          "Hence \\(x_{t_0}S^*_{t_0}=\\frac{E^{\\tilde P}[x_TS^*_T]}{1+r(T-t_0)}\\) and \\(x_{t_0}=\\frac{1+r^*(T-t_0)}{1+r(T-t_0)}E^{\\tilde P}[x_T]\\)."),
    "c12-025": dict(
        q="Derive the quanto forward price with the covariance identity. How does the value of the quanto feature depend on correlation?",
        a="\\(E[S^*_T]=\\frac{E[S^*_Tx_T]-\\text{Cov}(S^*_T,x_T)}{E[x_T]}\\), \\(\\text{Cov}=\\rho\\sigma_x\\sigma_s x_{t_0}S^*_{t_0}(T-t_0)\\) →"
          "\\[F_{t_0}\\cong[1+(r^*-\\rho\\sigma_x\\sigma_s)(T-t_0)]S^*_{t_0},\\quad V_{t_0}=e^{-r(T-t_0)}e^{(r^*-\\rho\\sigma_x\\sigma_s)(T-t_0)}x_{t_0}S^*_{t_0}\\]"
          "ρ > 0: the quanto feature has <b>negative</b> value (when the stock rises the currency also rises; the quanto removes this opportunity → the quanto asset is cheap). ρ < 0: positive. ρ = 0: zero."),
    "c12-026": dict(
        q="Under the \\(B_t\\) normalization, derive the risk-neutral drift of the FX rate from the martingale condition.",
        a="The foreign savings account is a traded asset; its domestic value is \\(x_tB^*_t\\). \\(\\frac{x_tB^*_t}{B_t}\\) is a martingale → zero drift:"
          "\\(\\frac{x_tB^*_t}{B_t}[\\mu_x+r^*-r]dt=0\\) → \\(\\mu_x=r-r^*\\):"
          "\\[dx_t=(r-r^*)x_tdt+\\sigma_xx_tdW^1_t\\]"
          "(Since x enters linearly, Itô's second-order terms are zero; \\(B_t\\) is deterministic.)"),
    "c12-027": dict(
        q="Derive the drift of the foreign stock under the domestic risk-neutral measure.",
        a="\\(\\frac{x_tS^*_t}{B_t}\\) is a martingale; with Itô the cross term \\(dx_tdS^*_t=\\rho\\sigma_x\\sigma_sx_tS^*_tdt\\):"
          "\\(\\frac{x_tS^*_t}{B_t}[(r-r^*)+\\mu_s-r+\\rho\\sigma_x\\sigma_s]=0\\) → \\(\\mu_s=r^*-\\rho\\sigma_x\\sigma_s\\):"
          "\\[dS^*_t=(r^*-\\rho\\sigma_x\\sigma_s)S^*_tdt+\\sigma_sS^*_tdW^2_t,\\quad E^{\\tilde P}_t[S^*_T]=e^{(r^*-\\rho\\sigma_x\\sigma_s)(T-t)}S^*_t\\]"
          "Here rates are continuously compounded; in the previous section they were periodic."),
    "c12-028": dict(
        q="Write the quanto PDE and solve it for the quanto forward \\(V=q(t)S^*_t\\).",
        a="\\(V(t)=x_tV(S^*_t,t)\\) (\\(x_t\\) is the rate fixed in the contract), \\(V/B_t\\) is a martingale:"
          "\\[V_t+(r^*-\\rho\\sigma_x\\sigma_s)S^*V_s+\\tfrac12V_{ss}\\sigma_s^2S^{*2}-rV=0,\\quad V(T)=x_tV(S^*_T,T)\\]"
          "\\(V_t=\\dot qS^*\\), \\(V_s=q\\), \\(V_{ss}=0\\) → ODE \\(\\dot q+(r^*-\\rho\\sigma_x\\sigma_s-r)q=0\\), \\(V(T)=x_tS^*_T\\) → \\(q(t)=x_te^{(r^*-\\rho\\sigma_x\\sigma_s)(T-t)}\\).",
        ex="Solving the ODE gives \\(q(t)=x_te^{(r^*-\\rho\\sigma_x\\sigma_s-r)(T-t)}\\); the book's (140) omits −r. The version with −r matches the present value in (115); the version without −r is the forward price (113)."),
    "c12-029": dict(
        q="Write the quanto call formula. With which 'trick' is it obtained from Black-Scholes?",
        a="\\(V_T=x_t\\max[S^*_T-K^*,0]\\):"
          "\\[C(t)=x_t[S^*_te^{(r^*-r-\\rho\\sigma_x\\sigma_s)(T-t)}N(b_1)-K^*e^{-r(T-t)}N(b_2)]\\]"
          "\\(b_1=\\frac{\\ln(S^*/K^*)+(r^*-\\rho\\sigma_x\\sigma_s+.5\\sigma_s^2)(T-t)}{\\sigma_s\\sqrt{T-t}}\\), \\(b_2=b_1-\\sigma_s\\sqrt{T-t}\\). "
          "Trick: write the PDE like the BS PDE with constant dividend yield \\(V_t+(r-Q)SV_s+\\dots-rV=0\\), treating \\(Q=r-r^*+\\rho\\sigma_x\\sigma_s\\) as the dividend yield. The value is in domestic currency."),
    "c12-030": dict(
        q="How is a quanto hedged? The model's three weak assumptions in real life?",
        a="Dynamic hedge: the underlying foreign asset + foreign currency (better, an FX forward) + domestic borrowing/lending; the weights are adjusted to replicate the quanto's value changes; the P&L of hedge adjustments is the basis of the quanto premium/discount. "
          "Assumptions: (1) lognormal (geometric) processes, (2) constant correlation and volatility, (3) constant rates while FX is stochastic. FX-risk factor correlations are especially <b>unstable</b> → the model is conceptual, not an actual quanto pricing algorithm."),
    "c12-031": dict(
        q="Compress Chapter 12 into one sentence: when are these methods needed?",
        a="<b>When static replication is not possible</b> (mark-to-market or a new product), the arbitrage-free price must be computed in-house: compute the expectation \\(C/Z=E^{\\tilde P}[C_T/Z_T]\\) with Monte Carlo, calibrate \\(\\tilde P\\) to liquid prices (BDT), find drifts by change of measure (quanto: \\(r^*-\\rho\\sigma_x\\sigma_s\\))."),
    "c12-032": dict(
        q="Variation: in the digital example, if you raise the barrier to H = 1.085, what is the knock-out digital price? (Paths: path 1 min 1.09, path 2 min 1.078, path 3 OTM.)",
        a="Path 1 never falls below 1.085 and ends above 1.091; path 2 already went below 1.08 → knocked out. Still 1/3 → \\$33.3. If the barrier rises above path 1's minimum (1.09) (e.g., H = 1.0905), the price is zero."),
    "c12-033": dict(
        q="Weekly application: write a 10,000-path Monte Carlo for USD/TRY (Python). Drift \\(r_{TRY}-r_{USD}\\), discounting at the TRY rate. Price an ATM vanilla call and a digital call; compare with the closed-form BS (Garman-Kohlhagen).",
        a="Open-ended. Check: digital ≈ \\(e^{-r(T-t)}N(d_2)\\). If the TRY rate is much higher than USD, the risk-neutral drift is strongly positive → the forward rate is clearly above spot. Take rates and volatility from current CBRT/market data."),
    "c12-034": dict(
        q="Weekly application: calibrate a mini BDT tree from a TL zero-coupon curve (DİBS yields) with 3 bond prices and hypothetical cap volatilities; price a caplet indexed to TLREF.",
        a="Open-ended. Steps: B(0,1), B(0,2), B(0,3) → L0, then (L1u, L1d), then the t2 nodes (scipy fsolve). Real-world adjustments: day count, settlement lag. If there is no cap volatility quote, state the assumption explicitly."),
}
