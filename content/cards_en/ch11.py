TITLE = "Pricing tools: state prices and martingales"

DIAG_TEXT = {
    "S&P 500: 5 strike sınırı → 6 durum (ω1…ω6)": "S&P 500: 5 strike boundaries → 6 states (ω1…ω6)",
    "Vade payoff'u": "Expiry payoff",
}

EN = {
    "c11-001": dict(
        q="What are the two 'annoying' problems of pricing, and how does modern finance solve them together?",
        a="(1) Investors dislike risk → non-diversifiable risk carries a <b>risk premium</b>, but preferences are subjective; modeling with utility functions is not attractive for a trader. "
          "(2) <b>Real-world probabilities</b> are needed for the volatility of future cash flows; these are hard to obtain. "
          "Solution: <b>transform</b> the problem with a risk premium into one without a risk premium; the probability is not the real one but a <b>market-determined</b> probability computable at any time from liquid instruments → the <b>martingale approach</b> (risk-neutral setting)."),
    "c11-002": dict(
        q="What is the common assumption of all models in the chapter?",
        a="<b>Complete markets</b>: there are enough liquid instruments to obtain the working probability distribution."),
    "c11-003": dict(
        q="What is the three-step summary of pricing? The relation of pricing to hedging and creating new products?",
        a="(1) Build a synthetic with liquid contracts. (2) Arbitrage: cost of the replicating portfolio = cost of the instrument. (3) Add an appropriate margin → fair price. "
          "Hedging is finding the replicating portfolio and taking the opposite position → pricing and hedging are two sides of the same coin (if the hedge is imperfect the market maker adds extra margin). "
          "New product = a sequence of contingent cash flows; build the portfolio giving the same flows and sell it under a new name (e.g., FRA strip → swap)."),
    "c11-004": dict(
        q="How are states of the world constructed? Give the S = 100 example.",
        a="Since prices are quoted with limited decimals there is a countable number of possible values. Choose a grid parameter \\(\\Delta S\\) (e.g., 2) and a range \\([S_{min},S_{max}]\\) outside which things are negligible (e.g., [96, 104]): "
          "\\(\\omega_1=\\{S_T\\lt96\\}\\), \\(\\omega_2=[96,98]\\), \\(\\omega_3=[98,100]\\)… \\(\\omega_n=\\{S_{max}\\lt S_T\\}\\). The number of states depends on the grid and the bounds, which depend on that day's volatility perception; the bounds should be calibrated to liquid, arbitrage-free prices."),
    "c11-005": dict(
        q="Write the payoff matrix and the fundamental theorem of asset pricing.",
        a="\\(D\\): rows are assets, columns are states, \\(z^i_k\\) = value at T of asset k in \\(\\omega_i\\). "
          "\\[\\begin{pmatrix}S_{1t_0}\\\\ \\vdots\\\\ S_{nt_0}\\end{pmatrix}=D\\begin{pmatrix}Q_1\\\\ \\vdots\\\\ Q_n\\end{pmatrix}\\]"
          "<b>Theorem:</b> the prices \\(\\{S_{kt_0}\\}\\) are arbitrage-free if and only if \\(\\{Q_i\\}\\) <b>exist and are positive</b> (both directions)."),
    "c11-006": dict(
        q="What are the two formal definitions of an arbitrage opportunity? How do they differ from the market's 'arb'?",
        a="(1) \\(\\sum\\theta_iS_{it}=0\\) and \\(0\\le\\sum\\theta_iS_{iT}\\) (with a nonzero gain): a future gain without putting up cash today. "
          "(2) \\(\\sum\\theta_iS_{it}\\le0\\) and \\(\\sum\\theta_iS_{iT}=0\\): receive cash today, no future obligation. The size is arbitrary. "
          "The practitioner's 'arb' is a position with a small probability of loss; it violates both. It is the formal definition that yields the pricing tools."),
    "c11-007": dict(
        q="What are the elementary insurance contracts \\(C_i\\)? The first two properties of \\(Q_i\\)?",
        a="\\(C_i\\): pays \\$1 at T if \\(\\omega_i\\) occurs, otherwise 0. Putting the savings account + the \\(C_i\\) into the matrix equation: (1) \\(C_i=Q_i\\) → <b>state prices</b>. "
          "(2) Buying one of each gives a certain \\$1 at T; with positive rates its present value is below 1: \\(\\sum Q_i=\\frac{1}{1+r_{t_0}}\\lt1\\)."),
    "c11-008": dict(
        q="If one of the \\(Q_i\\) is negative, how is arbitrage set up? (n = 4, \\(C_1=-1\\))",
        a="\\(\\{(Q_2+Q_3+Q_4)\\text{ units of }C_1,\\ 1\\ C_2,\\ 1\\ C_3,\\ 1\\ C_4\\}\\): costs zero, but at T pays \\$1 in states 2–4 and \\((Q_2+Q_3+Q_4)\\) in state 1 → a guaranteed positive return. "
          "'Buy' the negatively priced one and use the incoming cash to buy the others. For no arbitrage all \\(0\\lt Q_i\\)."),
    "c11-009": dict(
        q="Do elementary contracts really trade? Is a finite small number of states realistic?",
        a="'A qualified yes'. Options are the way to trade baskets of \\(C_i\\): an option pays in more than one state, but if options exist at all strikes, all \\(C_i\\) are obtained from option prices. "
          "In practice only a few strikes of a series are liquid → the finite-state assumption is not that unrealistic."),
    "c11-010": dict(
        q="In the S&P 500 example (1187, December 2001 options), how were the states defined? The problem of the endpoints?",
        a="The three most liquid OTM puts (900, 1050, 1200) and three OTM calls (1200, 1275, 1350): \\(\\omega_1=S\\lt900\\), \\(\\omega_2=[900,1050)\\), \\(\\omega_3=[1050,1200)\\), \\(\\omega_4=[1200,1275)\\), \\(\\omega_5=[1275,1350)\\), \\(\\omega_6=S\\ge1350\\). Liquid options are always OTM. "
          "States are represented by midpoints; the open ends were chosen arbitrarily (\\(\\bar S_1=750\\), \\(\\bar S_6=1400\\)) → like setting volatility arbitrarily; the endpoints should be <b>calibrated</b> so the \\(Q_i\\) are positive and another liquid asset is priced correctly."),
    "c11-011": dict(
        q="How do you extract elementary contract prices from option prices?",
        a="900-put ≈ \\((K_1-\\bar S_1)\\) units of \\(C_1\\); 1350-call ≈ \\((\\bar S_6-K_6)\\) units of \\(C_6\\); 1050-put = \\((K_2-\\bar S_1)C_1+(K_2-\\bar S_2)C_2\\), etc. "
          "Vector of option prices = (6×6 payoff matrix) × \\(C\\). The matrix consists of two <b>triangular</b> subsystems: with puts start from the first put, with calls start from the last call, and solve recursively. If positive, the \\(Q_i\\) price illiquid assets tied to the same risk."),
    "c11-012": dict(
        q="Replicate any asset paying \\(z^i_T\\) in the states at T with elementary contracts. Example: payoffs 10, 1, 14, 16; prices .3, .2, .4, .07.",
        a="Synthetic: \\(\\{z^1_T\\ C_1,\\dots,z^n_T\\ C_n\\}\\); cost \\(\\sum C_iz^i_T\\) (+ margin = fair price). Example: \\(.3(10)+.2(1)+.4(14)+.07(16)=\\)<b>9.92</b>. "
          "If options trade over a wide range of strikes, <b>static</b> replicating portfolios can be built for assets with arbitrary payoffs."),
    "c11-013": dict(
        q="Derive risk-neutral probabilities from state prices. Why do they behave like probabilities but cannot be used for forecasting?",
        a="Savings account row: \\(\\sum(1+r_{t_0})Q_i=1\\). \\(\\tilde p_i=(1+r_{t_0})Q_i\\) → positive and sum to 1. "
          "'Risk-adjusted' because the market determines them; a linear combination of n current prices. Not real-world probabilities → cannot be used in econometric forecasting, but they give <b>correct arbitrage-free prices</b>."),
    "c11-014": dict(
        q="How is a probability obtained by normalizing with another asset? What is the T-forward measure?",
        a="For any asset k whose price and all T values are positive: \\(1=\\sum_i\\frac{z^i_k}{S_{kt_0}}Q_i\\) → \\(\\tilde p^k_i=\\frac{z^i_k}{S_{kt_0}}Q_i\\). "
          "Special case \\(S_{kt_0}=B(t_0,T)\\) (z = 1 in every state): \\[\\tilde p^T_i=\\frac{Q_i}{B(t_0,T)}\\]"
          "The <b>T-forward measure</b>; the natural measure for payoffs dated T (Chapter 13)."),
    "c11-015": dict(
        q="Example: r = 5%, four asset prices 2.45238, 1.72238, 6.69429, 3.065. State prices and risk-neutral probabilities?",
        a="Solve with the first four rows (savings + 3 assets): \\(Q=(0.1,\\ 0.3,\\ 0.07,\\ 0.482)\\); \\(\\tilde p=1.05\\,Q=(0.105,\\ 0.315,\\ 0.0735,\\ 0.5065)\\). "
          "Check: the fourth asset \\(\\sum Q_iz^i_4=3.065\\) → also arbitrage-free.",
        ex="In the matrix in (50) the last value of the third asset is written as 1, in (51) as 6; the result works with 6. At short maturities and 3–5% rates Q and p̃ differ very little (1-month bill ≈ 0.9958)."),
    "c11-016": dict(
        q="Can a derivative (e.g., a swap) be used as a normalizer? What is the swap measure?",
        a="No: normalization requires the factors \\(\\frac{z^i_k}{S_{kt}}\\frac{S_{kt}}{z^i_k}=1\\); both the \\(z^i_k\\) and \\(S_{kt}\\) must be nonzero (a swap's initial value is zero, its value is zero/negative in some states). "
          "<b>Swap (annuity) measure</b>: the normalizer is not the swap but the <b>annuity</b>, a linear combination of many assets (Chapter 21)."),
    "c11-017": dict(
        q="Define a martingale and show that prices normalized by the savings account are martingales under the risk-neutral measure.",
        a="\\(X_t=E^{\\tilde P^k}_t[X_T]\\): no predictable trend. Row k: \\(S_{kt_0}=\\sum z^i_kQ_i\\), \\(Q_i=\\tilde p_i/(1+r)\\) →"
          "\\[S_{kt_0}=\\frac{1}{1+r_{t_0}}E^{\\tilde P}_{t_0}[S_{kT}]\\]"
          "For \\(X_t=S_{kt}/(\\text{savings account})\\), \\(X_t=E^{\\tilde P}_t[X_T]\\)."),
    "c11-018": dict(
        q="When normalizing by any nonzero \\(S_{jt}\\), which ratio becomes a martingale?",
        a="With \\(\\tilde p^j_i=Q_iz^i_j/S_{jt_0}\\), \\(S_{kt_0}=S_{jt_0}\\sum\\frac{z^i_k}{z^i_j}\\tilde p^j_i\\) → \\(X_t=\\frac{S_{kt}}{S_{jt}}\\) is a martingale under \\(\\tilde P^j\\). "
          "Choosing the normalizer (numéraire) is choosing the probability to work with."),
    "c11-019": dict(
        q="Under the risk-neutral measure what is the expected return of all liquid assets? Why is this useful?",
        a="\\[1+r_t\\delta=E^{\\tilde P}_t\\left[\\frac{S_{t+\\delta}}{S_t}\\right]\\]"
          "The expected net return of all liquid assets is \\(r_t\\). Different measures give different expected returns; by choosing the measure the practitioner sets the expected return to the number it wants → no need to estimate the risk premium (Chapter 13: under the T-forward measure the expected change in the forward rate is zero)."),
    "c11-020": dict(
        q="How do martingales 'internalize' the risk premium? Compare the real-world and risk-neutral equations.",
        a="Real: \\(1+\\hat R_t\\Delta=E^P_t[X_{t+\\Delta}/X_t]\\), \\(\\hat R=r+\\mu\\) → \\(X_t=\\frac{1}{1+r\\Delta+\\mu\\Delta}E^P_t[X_{t+\\Delta}]\\): <b>two unknowns</b> (μ and P). "
          "Setting μ = 0 gives \\(X_t\\lt\\frac{1}{1+r\\Delta}E^P[X_{t+\\Delta}]\\); switching from P to \\(\\tilde P\\) restores the equality: \\(X_t=\\frac{1}{1+r\\Delta}E^{\\tilde P}_t[X_{t+\\Delta}]\\). Two unknowns turn into one known, objective \\(\\tilde P\\)."),
    "c11-021": dict(
        q="Derive the arbitrage-free SDE under the risk-neutral measure. Its biggest advantage?",
        a="Realized change = expected + unexpected. \\(E^{\\tilde P}_t[S_{t+\\Delta}-S_t]=r_tS_t\\Delta\\); the unexpected part \\(\\epsilon_t=\\sigma(S_t)S_t\\Delta W_t\\):"
          "\\[dS_t=r_tS_tdt+\\sigma(S_t)S_tdW_t\\]"
          "Advantage: <b>the drift is known</b> (r). Arbitrage-free paths are simulated or binomial/trinomial trees are built; PDE methods use this too."),
    "c11-022": dict(
        q="Derive the parameters of the CRR binomial tree. Which conditions does it satisfy?",
        a="Solution of the geometric SDE: \\(S_{t+\\Delta}=S_te^{r\\Delta-\\frac12\\sigma^2\\Delta+\\sigma(W_{t+\\Delta}-W_t)}\\). Martingale: \\(S_i=e^{-r\\Delta}[pS_iu+(1-p)S_id]\\); mean \\(e^{r\\Delta}=pu+(1-p)d\\), variance \\(e^{2r\\Delta+\\sigma^2\\Delta}=pu^2+(1-p)d^2\\); third equation \\(u=1/d\\) (the tree recombines):"
          "\\[p=\\frac{e^{r\\Delta}-d}{u-d},\\quad u=e^{\\sigma\\sqrt\\Delta},\\quad d=e^{-\\sigma\\sqrt\\Delta}\\]"
          "Higher-order terms in Δ are ignored; as Δ → 0, p → ½ and the distribution converges to the normal."),
    "c11-023": dict(
        q="Alternative tree (Case 2): with p = 0.5, how are u and d chosen?",
        a="Approximate the Wiener increment by \\(\\pm\\sqrt\\Delta\\) (probability ½):"
          "\\[u=e^{r\\Delta-\\frac12\\sigma^2\\Delta+\\sigma\\sqrt\\Delta},\\quad d=e^{r\\Delta-\\frac12\\sigma^2\\Delta-\\sigma\\sqrt\\Delta},\\quad p=0.5\\]"
          "It satisfies the martingale, mean and variance equalities in the same approximate sense. There is no single way to build a tree."),
    "c11-024": dict(
        q="What are the four criteria for choosing a pricing method?",
        a="(1) <b>Accuracy</b> and numerical stability. (2) <b>Speed</b>. (3) <b>Ease of implementation and understanding</b>. (4) <b>Parsimony</b>: few parameters → less calibration, fewer errors; a trader can compensate a parsimonious model with experience. Ultimately it depends on circumstances and experience."),
    "c11-025": dict(
        q="What is the three-step logic of Chapter 11's conclusion that 'every asset can be built from options'?",
        a="(1) The prices of elementary insurance contracts are obtained from option prices. (2) Every asset can be built synthetically as a portfolio of elementary contracts. "
          "(3) Hence every asset can be built as a portfolio of liquid options. Practical implementation depends on the existence of liquid options, and which options are liquid changes from day to day."),
    "c11-026": dict(
        q="Microeconomic justification: how does \\(Q_i\\) emerge from two-period utility maximization? Why is it the same for everyone?",
        a="\\(\\max U(X_t)+\\beta(p_1U(X^1_T)+p_2U(X^2_T))\\) subject to budget constraints; the first-order condition with respect to \\(h_t\\) → \\(S_t=S^1_TQ_1+S^2_TQ_2\\), "
          "\\(Q_i=\\beta p_i\\frac{U'(\\text{consumption in state }i\\text{ at }T)}{U'(\\text{consumption today})}\\frac{q_t}{q^i_T}\\gt0\\) (utility increasing, concave). "
          "In general equilibrium marginal rates of substitution are equalized → even if utilities and subjective probabilities differ, \\(Q_i\\) is <b>the same for everyone</b>."),
    "c11-027": dict(
        q="Compress Chapter 11 into one equation and one sentence.",
        a="Equation: \\(S_{t_0}=DQ\\), \\(Q\\gt0\\Leftrightarrow\\) no arbitrage; \\(\\tilde p_i=(1+r)Q_i\\) → \\(S_t=\\frac{1}{1+r}E^{\\tilde P}[S_T]\\). "
          "Sentence: <b>Extract state prices from liquid prices; turn them into probabilities with a numéraire; under that measure every normalized price is a martingale, the drift is known, the risk premium disappears.</b>"),
    "c11-028": dict(
        q="Variation: if rates are zero, what is \\(\\sum Q_i\\), and what difference remains between risk-neutral and T-forward probabilities?",
        a="\\(\\sum Q_i=1/(1+0)=1\\); \\(B(t_0,T)=1\\) → \\(\\tilde p_i=Q_i=\\tilde p^T_i\\). The difference arises from interest (and rates being stochastic); at short maturities and low rates the measures are nearly the same."),
    "c11-029": dict(
        q="Exercise: 4 states; Libor (6,6,4,4)%, B(1,3) = 1, B(1,4) = (.9,.92,.95,.96), B(1,5) = (.8,.84,.85,.88); current prices 1, .91, .86, .77; current Libor 5%. Find the state prices; are they positive? Value of a 1×2 FRA and an ATM caplet?",
        a="Solve the matrix equation (savings/Libor deposit row + three bond rows) → q₁..q₄; if all positive, no arbitrage. FRA: the fixed rate that makes the payoff against Libor worth zero. Caplet: sum the payoff \\(\\max(L-5\\%,0)\\) across states with the q's (payment at t = 3).",
        ex="Do the numerical solution with Python/numpy and note the result on the back of the card."),
    "c11-030": dict(
        q="Weekly application: in VİOP BIST30 index options (or USD/TRY options), pick the 3 most liquid OTM puts and 3 OTM calls. Define states with the strikes, find the elementary contract prices by solving the triangular system; are they all positive? Plot the risk-neutral probabilities.",
        a="Open-ended. If a negative Q appears: recalibrate the endpoints or check whether there is arbitrage/mispricing in the quotes (bid-ask spread, stale price). The left skew of the probability distribution (excess weight on bear scenarios) is related to the smile (Chapter 15)."),
}
