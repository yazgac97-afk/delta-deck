TITLE = "Convexity positions"

DIAG_TEXT = {
    "30 yıllık sıfır kupon dışbükey, 1 yıllık neredeyse doğrusal": "30-year zero coupon is convex, 1-year almost linear",
    "Getiri y": "Yield y",
    "Fiyat (1 nominal)": "Price (1 nominal)",
    "Sabit ödeyici swap değeri: forward orana göre içbükey (s=7%, T=30)": "Payer swap value: concave in the forward rate (s=7%, T=30)",
    "Düz forward oran ": "Flat forward rate ",
    "Swap değeri": "Swap value",
    "Standart currency swap (USD Libor vs EUR Libor)": "Standard currency swap (USD Libor vs EUR Libor)",
    "+USD anapara + L": "+USD principal + L",
    "−EUR anapara + L": "−EUR principal + L",
    "Quanto (differential) swap: hepsi USD, anapara değişimi yok": "Quanto (differential) swap: all USD, no principal exchange",
}

EN = {
    "c09-001": dict(
        q="Why is volatility a strange thing to 'trade'? The book gives two statistical definitions as examples; what does it say?",
        a="Volatility is not an <b>asset</b> and its definition is ambiguous: conditional standard deviation \\(\\sqrt{E_t[S_t-E_t[S_t]]^2}\\) or mean absolute deviation \\(E_t|S_t-E_t[S_t]|\\)? They give different numbers. "
          "Yet markets quote volatility directly (cap/floor and swaption volatilities, equity implied volatility) → there must be a way to isolate and price it: a delta-neutral portfolio of assets with different convexity."),
    "c09-002": dict(
        q="Yield curve puzzle: 10-year zero coupon at 5.2%, 30-year at 4.94%. What are the institutional explanations and Neftci's additional explanation?",
        a="Institutional: inflation expectations beyond 20 years may be low; <b>preferred habitat</b> (insurers want long bonds to hedge long-term pension liabilities); Treasury debt buybacks reduce the 30-year supply. "
          "Additional explanation: yield to maturity does not show the whole gain from holding the long bond; if there is another instrument to trade against it and volatility, a <b>convexity gain</b> is added → the total return can exceed the 10-year."),
    "c09-003": dict(
        q="Draw: the 30-year and 1-year zero-coupon bond prices against yield. How is a delta-neutral 'bond gamma' position built?",
        a="\\(B(0,30)=1/(1+y)^{30}\\) is clearly convex; \\(B(0,1)\\approx1-y\\) almost linear. Buy the long bond with borrowed money (net position: a downward-sloping convex curve in yield, resembling a debt-financed <b>ATM put on the yield</b>), "
          "hedge the first-order yield exposure by shorting the short bond. Assumption: the two yields are perfectly correlated (single factor)."),
    "c09-004": dict(
        q="Write the bond delta hedge ratio with a single factor \\(r_t\\) and show the response to a small \\(\\Delta r\\).",
        a="\\(B(t,T_s)=S(r_t,t,T_s)\\) (almost linear), \\(B(t,T)=B(r_t,t,T)\\). \\(h_t=B_r/S_r\\). "
          "\\(\\Delta[B-h_tS]=B_r\\Delta r-\\frac{B_r}{S_r}S_r\\Delta r+R=R\\): the remainder depends essentially on \\(B_{rr}\\) and the volatility of \\(r_t\\). \\(S_r\\) is constant, while \\(h_t\\) changes as \\(B_r\\) changes."),
    "c09-005": dict(
        q="What is the result of a delta-hedged long bond position? Its effect on the yield curve?",
        a="As r oscillates, hedge adjustments force 'sell high, buy low' → the long bond holder makes a <b>gamma profit</b>; the gain increases with volatility. "
          "→ All else equal, the long bond is more valuable as volatility rises; more people set up this trade, its price rises, <b>the yield of the convex instrument falls</b>. Volatility changes the shape of the curve."),
    "c09-006": dict(
        q="Example: curve flat at 5%. 30-year zero coupon and 1-year (≈ 1 − r) bond. Delta, hedge, value change when r rises to 6%, and rebalancing profit?",
        a="\\(B(0,30)=1/1.05^{30}=0.23\\); delta \\(=-30/1.05^{31}=-6.61\\). Borrow 0.23, buy the bond, short 6.61 units of the short bond. "
          "r at 6%: \\([1/1.06^{30}-1/1.05^{30}]-6.61[(1-.06)-(1-.05)]\\approx0.009\\). New delta −4.9 → cover 1.7 units at 0.94: \\(1.7(0.95-0.94)=\\$0.017\\). When r returns to 5% the cycle repeats."),
    "c09-007": dict(
        q="What are the costs (and other gains) of the long bond volatility position?",
        a="(1) <b>Funding:</b> interest expense \\(r_t\\) on B(t,T). (2) As time passes the price function becomes less convex → less gain from the same volatility. "
          "(3) Even if rates don't fall, the bond's value rises by itself over time (accrued yield, 'roll-down' on the curve)."),
    "c09-008": dict(
        q="Derive the bond PDE from gamma gains and costs. Which term differs from the option PDE, and why?",
        a="Gamma: \\(\\tfrac12B_{rr}\\sigma^2r^2\\Delta\\); interest: \\(-rB\\Delta\\); time: \\(B_t\\Delta\\); and \\(\\mu(r_t,t)B_r\\Delta\\) (Vasicek 1977):"
          "\\[\\tfrac12B_{rr}\\sigma^2r_t^2+\\mu(r_t,t)B_r-r_tB+B_t=0,\\qquad B(T,T)=1\\]"
          "Difference: the risk \\(r_t\\) is <b>not an asset</b>; the hedge is not r itself but an asset indirectly affected by r. \\(\\mu\\) is the risk-neutral expected change (Chapter 11)."),
    "c09-009": dict(
        q="The solution of the bond PDE is which conditional expectation? The counterpart for a call? How does this reconcile the two views of options?",
        a="\\[B(t,T)=E^{\\tilde P}_t\\left[e^{-\\int_t^Tr_udu}\\right],\\qquad C(S_t,t)=E^{\\tilde P}_t\\left[e^{-r(T-t)}C(S_T,T)\\right]\\]"
          "\\(\\tilde P\\) is an appropriate probability (r must be Markov). Directional view: (35) is the expected gain at expiry under an appropriate probability. Volatility view: this expectation solves the PDE derived from the arbitrage relation gamma gain = cost → <b>the two interpretations are equivalent</b>. In BS r is constant, for bonds stochastic."),
    "c09-010": dict(
        q="What are the three important differences between the BS PDE and the bond PDE?",
        a="(1) In an option the only risk is an <b>asset price</b> \\(S_t\\); for bonds the risk is \\(r_t\\), not an asset. (2) Hence the bond PDE has the non-transparent term \\(\\mu(r_t,t)\\) (the expected change in the spot rate after removing the effect of interest rate risk). "
          "(3) \\(\\mu\\) may depend on other parameters → a closed-form bond price depends on <b>all</b> the process parameters; BS depends only on volatility."),
    "c09-011": dict(
        q="Case 1: \\(r_t\\) constant. What does the bond PDE reduce to, and what is the solution?",
        a="\\(\\sigma=\\mu=0\\) → the ordinary differential equation \\(-rB+B_t=0\\), \\(B(T,T)=1\\) → \\(B(t,T)=e^{-r(T-t)}\\)."),
    "c09-012": dict(
        q="Write the risk-adjusted dynamics of the Vasicek model and the closed-form bond price.",
        a="\\(dr_t=\\alpha(\\kappa-r_t)dt+\\sigma dW_t\\) (mean reversion, <b>constant absolute</b> volatility). PDE: \\(B_r\\alpha(\\kappa-r)+B_t+\\tfrac12B_{rr}\\sigma^2-rB=0\\)."
          "\\[B(t,T)=A(t,T)e^{-C(t,T)r_t},\\quad C=\\frac{1-e^{-\\alpha(T-t)}}{\\alpha}\\]"
          "\\(A=\\exp\\left[\\frac{(C-(T-t))(\\alpha^2\\kappa-\\frac12\\sigma^2)}{\\alpha^2}-\\frac{\\sigma^2C^2}{4\\alpha}\\right]\\). The dynamics are under the risk-neutral probability; they may differ greatly from the real-world ones."),
    "c09-013": dict(
        q="Write the CIR model dynamics and bond price form. How does it differ from Vasicek?",
        a="\\(dr_t=\\alpha(\\kappa-r_t)dt+\\sigma\\sqrt{r_t}dW_t\\) (<b>square-root</b> volatility). \\(B=A(t,T)e^{-C(t,T)r_t}\\), \\(\\gamma=\\sqrt{\\alpha^2+2\\sigma^2}\\),"
          "\\(C=\\frac{2(e^{\\gamma(T-t)}-1)}{(\\alpha+\\gamma)(e^{\\gamma(T-t)}-1)+2\\gamma}\\), \\(A=\\left(\\frac{2\\gamma e^{(\\alpha+\\gamma)(T-t)/2}}{(\\alpha+\\gamma)(e^{\\gamma(T-t)}-1)+2\\gamma}\\right)^{2\\alpha\\kappa/\\sigma^2}\\). The volatility σ determines the risk premia in bond yields."),
    "c09-014": dict(
        q="Generalization: when is convexity trading possible? What are long gamma/short gamma? In which case is the gain not guaranteed?",
        a="If two instruments depend on the same risk factor with different convexity, a delta-hedge strategy can be set up; whether it is worth doing depends on the size of volatility relative to transaction costs and spreads. "
          "Buy the convex one, short the linear one in the right ratio → <b>long volatility / long gamma</b>; the opposite is short. If the curve slope changes through a second factor, the convexity gain is not guaranteed."),
    "c09-015": dict(
        q="How is mark-to-market a source of convexity? With which correlation is a futures cheaper than a forward?",
        a="Daily futures gains/losses are invested/borrowed at the overnight rate. If \\(\\Delta f_t\\) and \\(\\Delta r_t\\) are uncorrelated, no difference. If the underlying depends on rates, correlated: with positive correlation gains are invested at high rates → the futures is <b>expensive</b>; "
          "if the underlying is <b>negatively</b> correlated with r, the futures is <b>cheaper</b> than the forward; if zero, equal. A forward has no daily MtM."),
    "c09-016": dict(
        q="Why is a Eurodollar futures slightly cheaper than a forward, and why is the futures rate slightly above the forward rate?",
        a="\\(V_t=100(1-f_t)\\); the overnight rate \\(r_t\\) is normally positively correlated with the futures rate \\(f_t\\) → the price \\(V_t\\) is <b>negatively</b> correlated with r → the futures is slightly cheap → the futures rate is slightly <b>higher</b>. MtM is one reason futures and forward rates differ."),
    "c09-017": dict(
        q="What are examples of 'convexity by design'? Which is more convex: strips or a coupon bond?",
        a="Options; long-dated bonds: \\(B=100/(1+y)^T\\), coupon \\(P=\\sum\\frac{100c}{(1+y)^i}+\\frac{100}{(1+y)^T}\\). For the same maturity, a default-free zero-coupon bond (strips) is <b>more convex</b> than a coupon bond."),
    "c09-018": dict(
        q="Assuming a flat curve and parallel shifts, write the value of a payer swap in terms of the forward rate. Convex or concave, and why?",
        a="\\[V_{t_0}=(F_{t_0}-s)\\frac{(1+F_{t_0})^T-1}{F_{t_0}(1+F_{t_0})^T}\\]"
          "The second derivative is negative for \\(F\\gt0\\) → <b>concave</b>. A payer swap resembles <b>issuing</b> a 30-year bond; a receiver swap is convex, resembling a long coupon bond.",
        ex="Substituting forwards for Libor in the general formula is a delicate operation; it depends on conditions such as Libor being set at i and paid at i+1 (footnote 12)."),
    "c09-019": dict(
        q="Why was CBOT's 5- and 10-year swap futures designed 'convex' on the second attempt? The general lesson?",
        a="The first (1990s) contract was linear and at 3–5 year maturities (the business was at 5–10 years). Swap positions are MtM'd on a convex basis; if the hedge instrument's convexity differs from that of the hedged risk, the hedge breaks down as volatility changes. "
          "When volatility rises the more convex instrument provides more gamma gains and its price is affected. Also exchange-traded: low administrative cost, no counterparty risk."),
    "c09-020": dict(
        q="Write the three FRA types: natural in-arrears payment, the market-traded one and the Libor-in-arrears FRA. Which rates differ, and why?",
        a="(1) Set at \\(t_i\\), paid at \\(t_i+\\delta\\): \\([L-F]N\\delta\\). (2) Market FRA at \\(t_i\\): \\(\\frac{[L-F]\\delta}{1+L\\delta}N\\) (Figure 9-6: not linear in Libor). "
          "(3) <b>Libor-in-arrears:</b> Libor set at \\(t_i\\) is paid at \\(t_i\\): \\([L-f]\\delta N\\). \\(f\\neq F\\) because the contracts' convexities differ → the market approximates with a <b>convexity adjustment</b>."),
    "c09-021": dict(
        q="Why does the prepayment option in mortgages create negative convexity?",
        a="The borrower can pay off the remaining balance at small cost whenever it wishes → an <b>American put</b> written on the mortgage rate \\(R_t\\): if \\(R_t\\) falls below a threshold it refinances at the new rate. "
          "The lender (and MBS holder) has sold this option → <b>negative convexity</b>. Since it is an exchange of one fixed flow for another, interest rate swaps are critical in hedging (Chapter 21)."),
    "c09-022": dict(
        q="How do you go from a standard currency swap to a <b>quanto (differential) swap</b>?",
        a="The two floating Libors (USD and EUR) stay the same but <b>all payments are made in one currency</b> (USD): EUR Libor is applied to a USD principal. Since the principals are in the same currency there is no need to exchange them, only net interest flows."),
    "c09-023": dict(
        q="Quanto swap example: notional \\$30mn, 6-month USD Libor 1.64%, JPY Libor 0.185%. After 6 months what does the receiver of USD Libor/payer of JPY Libor receive?",
        a="\\(30m(0.0164)\\tfrac12-30m(0.00185)\\tfrac12-30m\\tfrac12c\\); c is a fixed spread set by pricing. The JPY rate is applied to a USD-denominated principal."),
    "c09-024": dict(
        q="Why is there interest in quanto swaps? What are their risks? The UK companies example?",
        a="When the two currencies' short rates are very different, even with a spread 'JPY Libor + c' (paid in USD) can be far below USD Libor → lower funding cost. Exposure to a foreign yield curve without FX risk. "
          "UK companies: pay Swiss Libor + spread, in sterling. Risk: interest differential risk (even slight convergence of the curves makes the trade uneconomic) and possible FX risk; a quanto is not risk-free."),
    "c09-025": dict(
        q="Equity quanto forward: how does a USD investor who doesn't want FX risk gain exposure to a European stock? The settlement formula?",
        a="A forward fixed at today's EUR/USD rate \\(e_t\\): \\(V_T=e_tS^*_T-F_t\\) (USD). Positive if the stock rises. \\(F_t\\) is found with an appropriate pricing strategy. "
          "Same idea: a contract paying the gains/losses of a Japanese index in the investor's own currency."),
    "c09-026": dict(
        q="How is the quanto forward price found in a three-state single-period model?",
        a="Four instruments: foreign stock, domestic deposit, foreign deposit, FX forward (\\(f_t=e_t\\frac{1+r\\Delta}{1+r^*\\Delta}\\)). With the first three, a portfolio paying \\(e_tS^*_{t+\\Delta}\\) in every state:"
          "\\(\\lambda_1S^{*i}e^i+\\lambda_2(1+r\\Delta)+\\lambda_3e^i(1+r^*\\Delta)=S^{*i}e_t\\) (i = 1,2,3). Cost \\(\\lambda_1S^*_te_t+\\lambda_2+\\lambda_3e_t\\), carried to maturity: \\(F_t=[\\cdot](1+r\\Delta)\\)."),
    "c09-027": dict(
        q="Numerical example: S* = 100 → 115/100/90; e = 0.98 → 1.05/0.98/0.90; r = 5%, r* = 3%, Δ = 1. Weights and quanto forward?",
        a="\\(\\lambda_1\\approx0.78\\), \\(\\lambda_2\\approx60.67\\), \\(\\lambda_3\\approx-41.53\\): borrow 42 units of foreign currency, lend 61 units of domestic currency, buy 0.78 shares. "
          "Cost ≈ 96.41, \\(F_t=1.05\\times96.41=101.23\\) (book). FX and the stock are <b>positively correlated</b> → the quanto is worth less than a standard forward.",
        ex="The book rounds λ₁ to 0.78; with the exact value 0.7778 the cost is ≈ 96.19 and F ≈ 101.00."),
    "c09-028": dict(
        q="What does the quanto's value depend on, and where does convexity come from?",
        a="On the <b>correlation</b> between the FX rate and the foreign asset: if zero, quanto = standard forward; if positive, worth less; if negative, more. As the number of states grows and time becomes continuous the portfolio must be rebalanced; "
          "depending on the sign of the correlation, positive/negative trading gains arise → the price depends on variances and <b>covariances</b> (second-order sensitivities)."),
    "c09-029": dict(
        q="What are the practical drawbacks of buying a quanto?",
        a="(1) There may be an upfront payment; risk premia, bid-ask spreads and transaction costs can be high → an approximate hedge with FX forwards may be cheaper. "
          "(2) It has a maturity: early termination costs extra; if the asset is held beyond maturity the quanto feature ends. (3) <b>Correlation can be unstable</b> → exposure to correlation changes, which seriously affects MtM."),
    "c09-030": dict(
        q="What is the general conclusion of Chapter 9? The lesson of multifactor models?",
        a="If price functions are nonlinear, replication with periodically adjusted linear assets produces positive/negative cash flows during hedging; if volatility and correlations matter, these gains exceed transaction costs and nonlinearity can be traded. "
          "Examples: bond convexity and quantos. With more than one factor, <b>covariances</b> matter along with volatilities."),
    "c09-031": dict(
        q="Case: how did JP Morgan/Goldman extract 8–10 bp of extra value in Libor-in-arrears swaps? Under which conditions does it work?",
        a="By <b>receiving</b> Libor-in-arrears and <b>paying</b> Libor set at the start of the period, against counterparties pricing with naive (convexity-ignoring) models; independent of the shape of the curve. "
          "The value is meaningful in long-dated (5–10 year) swaps based on <b>12-month Libor</b>. The value is captured by <b>selling caps</b> against the Libor-in-arrears received + delta hedging the swap → depends on cap volatility (doesn't work at low volatility like the yen). "
          "Once everyone corrected their prices the opportunity closed."),
    "c09-032": dict(
        q="Compress Chapter 9 into one sentence.",
        a="<b>Every pair of instruments with different convexity tied to the same risk (long/short bond, receiver swap/ED futures, quanto/FX) is like an 'option': delta hedging turns oscillations into cash, so volatility (and correlation) enters the price — even yield to maturity hides it.</b>"),
    "c09-033": dict(
        q="Variation: if you become delta-neutral by <b>shorting</b> the long bond and buying the short bond, what happens when volatility rises? Whose natural position does this resemble?",
        a="Short gamma: as r oscillates you are forced to 'sell low, buy high' → you lose as volatility rises; in return a carry/roll-down advantage. "
          "The fixed payer (payer) in a fixed-rate swap and the MBS holder (who has sold the prepayment option) have similar negative convexity."),
    "c09-034": dict(
        q="Exercise: 30-year 6% coupon par bond (yield y) and 1-year Libor futures \\(V=100(1-f)\\); flat curve → y = f. Build a zero-cost delta-neutral portfolio at y₀ = 7%; if the yield oscillates 9, 7, 9, 7, 9, 7, compute the convexity gain.",
        a="Write the bond price as a function of y, take its derivative (DV01); the futures DV01 is constant (100 × 1 year per 0.0001). Number of contracts = bond DV01 / futures DV01. Recompute each round and sum the 'sell high/buy low' gains. "
          "Other costs: funding, time (roll-down), transaction costs, the effect of MtM on interest."),
    "c09-035": dict(
        q="Weekly application: on the TL yield curve pick a long-dated DİBS and a short-dated bill (or a TLREF futures). Roughly compute the long bond's convexity contribution with the logic \\(\\tfrac12\\cdot\\text{convexity}\\cdot(\\sigma_y\\Delta y)^2\\). How might the yield at the long end be affected by this?",
        a="Open-ended. Compute the long bond's convexity, estimate yield volatility (bp/day) from historical data; annual 'convexity return' ≈ ½ · C · σ_y². If volatility is high, the long end's yield can be lower by this amount (Neftci's puzzle).",
        ex="The formula is an intuitive yield-based adaptation of the book's gamma gain expression (½B_rr σ²r²)."),
}
