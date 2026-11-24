TITLE = "Dynamic replication and synthetics"

DIAG_TEXT = {
    r"$(1+f_{t_0}\delta)$ adet 3 dönemlik tahvil al": r"Buy $(1+f_{t_0}\delta)$ units of the 3-period bond",
    "2×3 forward kredi: t2'de 100 borçlan": "2×3 forward loan: borrow 100 at t2",
    "Sentetik 2 dönemlik tahvil": "Synthetic 2-period bond",
    "Spot faiz ağacı (birikim hesabı B_t)": "Spot rate tree (savings account B_t)",
    "Replike edilen 2 dönemlik tahvil B(j,2)": "Replicated 2-period bond B(j,2)",
    "3 dönemlik tahvil B(j,3)": "3-period bond B(j,3)",
    "j=2 (j=3'te 100)": "j=2 (100 at j=3)",
    "Hisse ve call (K=100) ağacı: S / C": "Stock and call (K=100) tree: S / C",
}

EN = {
    "c07-001": dict(
        q="Why is static replication not always possible? (four reasons)",
        a="(1) The instruments on the right-hand side of the contractual equation may <b>not have a market</b>. (2) Even if they do, they may be <b>illiquid</b> → the original price cannot be obtained by summing component prices; periodic adjustment with similar but not identical liquid assets is needed. "
          "(3) The target asset may be highly <b>nonlinear</b> (options are convex → dynamic hedging). (4) The <b>parameters</b> driving the valuation may change."),
    "c07-002": dict(
        q="How is dynamic replication related to static replication? When does it work 'exactly'?",
        a="The same general principles + periodic rebalancing; a generalization of static (static is a special case). It works exactly only in continuous time with infinitesimal rebalancing; it is spoiled by transaction costs and price jumps. "
          "In discrete time it is an approximation, but the basis of pricing and hedging for many important instruments."),
    "c07-003": dict(
        q="The San Francisco asset manager example: why does it replicate the option dynamically instead of buying it from a dealer?",
        a="With synthetic bond options it offers investors a guaranteed minimum return (principal protection) + unlimited upside participation. The model gives a hedge ratio (delta) every day. "
          "A 'dealer approach': instead of buying the option in the market it produces it itself <b>more cheaply</b>."),
    "c07-004": dict(
        q="What are two important properties of static synthetics?",
        a="(1) Once the positions are taken at t, <b>quantities are never changed</b> until maturity even if market risks change → no additional cash inflow/outflow. "
          "(2) The goal is to match the cash flows at maturity; since there are no interim cash movements, the values at time t match too."),
    "c07-005": dict(
        q="What is the chapter's simple setting? Which two liquid instruments exist?",
        a="(1) Single-period lending/borrowing, the savings account: \\(B_{t_n}=(1+L_{t_0}\\delta)\\cdots(1+L_{t_{n-1}}\\delta)\\). "
          "(2) The default-free discount bond \\(B(t,T)\\). No FX, interest rate forwards or long-term deposit market. Not realistic (except perhaps some emerging markets with an overnight market and a single on-the-run bond), but ideal to show the method."),
    "c07-006": dict(
        q="What are the two problems with replicating the two-period bond by just rolling the savings account?",
        a="(1) \\(L_{t_1}\\) is unknown at t<sub>0</sub> → the amount to invest for 100 at t<sub>2</sub>, \\(\\frac{100}{(1+L_{t_0}\\delta)(1+L_{t_1}\\delta)}\\), is unknown. "
          "(2) If you invest on a guess and add/remove \\(\\Delta B\\) at t<sub>1</sub>, <b>cash inflows/outflows</b> are needed → the portfolio is not self-financing, useless for hedging, and the true cost is unknown at t<sub>0</sub> (pricing is flawed)."),
    "c07-007": dict(
        q="If a forward market existed, how would the 2-period bond be replicated <b>statically</b> with the 3-period bond? Why isn't the long bond alone enough?",
        a="The long bond has an 'extra' flow of 100 at T<sub>3</sub>. Solution: buy \\((1+f_{t_0}\\delta)\\) units of B(t<sub>0</sub>,T<sub>3</sub>) + a 2×3 forward loan of 100 at t<sub>2</sub> → the T<sub>3</sub> flows cancel. "
          "But this assumes the existence and liquidity of a forward/FRA market; otherwise the only route is dynamic replication."),
    "c07-008": dict(
        q="'Ad hoc' synthetic: target \\(S^1=f(x)\\), instruments \\(S^2=g(x)\\), \\(S^3=h(x)\\). How are the weights chosen, and what is missing?",
        a="\\[S^1=\\theta_2S^2+\\theta_3S^3,\\qquad \\frac{\\partial S^1}{\\partial x}=\\theta_2\\frac{\\partial S^2}{\\partial x}+\\theta_3\\frac{\\partial S^3}{\\partial x}\\]"
          "Value and first-order sensitivity are matched. Missing: over time <b>cash inflows/outflows</b> are generally needed → violates the synthetic condition; still it can work in practice."),
    "c07-009": dict(
        q="Immunization example: curve flat at 8%, parallel shifts. Fund the 2-year bond (85.73) with the 3-year (79.38) and the 6-month (96.23). Equations and result?",
        a="Derivatives: \\(\\partial B_{.5}/\\partial y=-44.55\\), \\(\\partial B_2/\\partial y=-158.77\\), \\(\\partial B_3/\\partial y=-220.51\\). "
          "\\(\\theta_1 79.38+\\theta_2 96.23=85.73\\); \\(\\theta_1 220.51+\\theta_2 44.55=158.77\\) → \\(\\theta_1\\approx0.65\\) (3-year), \\(\\theta_2\\approx0.36\\) (6-month). "
          "By <b>short selling</b> these amounts the 2-year bond is funded and the position is insensitive ('immunized') to small changes in y.",
        ex="The book's text attributes 0.65 to the 6-month and 0.36 to the 3-year bond; per the equations θ₁ = 0.65 is the 3-year bond's weight. Solve it yourself."),
    "c07-010": dict(
        q="Why is immunization only an approximate synthetic?",
        a="(1) Second- and higher-order sensitivities are not matched → as y changes the weights must be recomputed. (2) These adjustments normally require <b>cash inflows/outflows</b>, not self-financing. "
          "(3) Curve shifts are rarely parallel; when the three bonds' yields change differently, even the first-order equality breaks."),
    "c07-011": dict(
        q="What is the idea of replicating the two-period bond dynamically with \\(B_t\\) and \\(B(t,T_3)\\)? Why does it work?",
        a="At t<sub>1</sub> the cash needed to adjust one instrument should come from adjusting the other; <b>no net cash inflow/outflow</b>, value 100 at T<sub>2</sub>. "
          "It works because \\(B_{t_1}\\) and \\(B(t_0,T_3)\\) depend on the same unknown \\(L_{t_1}\\) and their pricing formulas are known → the correlations are used against each other. Initial cost = arbitrage-free value."),
    "c07-012": dict(
        q="What are the three principles of dynamic replication?",
        a="(1) No dividends/interim payments during the security's life; the replicating portfolio must exactly match the <b>final cash flows</b>. "
          "(2) <b>No net cash inflow/outflow</b> during the process; the cash invested at the start is the true cost of the strategy. (3) The synthetic and the target must have the same <b>credit risk</b>."),
    "c07-013": dict(
        q="Define a European call; why does its value before expiry differ from the payoff? Why can it be replicated with the stock?",
        a="The right to buy the underlying at price K at T; payoff \\(\\max(S_T-K,0)\\). Before expiry there is additional <b>time value</b> (the curve lies above the payoff). "
          "When the stock rises the call rises → high <b>correlation</b>; a portfolio of \\(B_t\\) and \\(S_t\\) can be built so that the gain in adjusting one asset offsets the loss in the other."),
    "c07-014": dict(
        q="What are the three ways to model joint dynamics for dynamic replication in discrete time?",
        a="(1) Binomial/trinomial trees. (2) Partial differential equation (PDE) methods (similar to trinomial trees but more general). (3) Model risk factors directly with stochastic differential equations and use <b>Monte Carlo</b>."),
    "c07-015": dict(
        q="What are a binomial tree, a trinomial tree and a non-recombining tree? How many states at j = n?",
        a="Two states at each node (up/down) → binomial; three → trinomial. 'Up/down' doesn't mean the price really rises; shorthand for the trader's 'bull/bear' moves. "
          "In a non-recombining tree the path matters (up after down ≠ down after up); \\(2^n\\) states at j = n."),
    "c07-016": dict(
        q="What are the spot rate paths and savings account values in the tree? What does the 'up' state mean here?",
        a="Up = rates <b>fell</b>, bond prices rose. Paths: {10, 8, 6}, {10, 8, 9}, {10, 15, 12}, {10, 15, 18} → B<sub>t</sub>: {1, 1.10, 1.188, 1.26}, {…, 1.29}, {1, 1.10, 1.265, 1.42}, {…, 1.49}. "
          "The 10% at j = 0 gives 1.10 in every state (risk-free investment)."),
    "c07-017": dict(
        q="How does the 3-period bond behave one period before maturity? The 'good' and 'bad' returns at node B?",
        a="100 in every state at maturity → one period before, it is like a single-period risk-free investment (pay 91.7 at point A, receive 100 in every state). Closer to the root it is risky: "
          "at point B \\(R^{up}=94.3/85.0\\), \\(R^{down}=91.7/85.0\\)."),
    "c07-018": dict(
        q="Write the self-financing condition and explain it in words.",
        a="\\[\\theta^{lend}_jB^{up}_{j+1}+\\theta^{bond}_jB(j+1,3)^{up}=\\theta^{lend}_{j+1}B^{up}_{j+1}+\\theta^{bond}_{j+1}B(j+1,3)^{up}\\]"
          "(and the same for down). Left: the value at new prices of the old weights chosen at j; right: the cost of the new portfolio set up at j+1. Whatever state arrives, the old portfolio is <b>exactly enough</b> to set up the new one. "
          "Equivalent: \\((\\theta^{lend}_j-\\theta^{lend}_{j+1})B_{j+1}=-(\\theta^{bond}_j-\\theta^{bond}_{j+1})B(j+1,3)\\). Trees assume the two assets are <b>perfectly correlated</b>."),
    "c07-019": dict(
        q="Compute the j = 0 value of the two-period bond backward through the tree.",
        a="j=1 up: \\(1.188\\theta_l+94.3\\theta_b=100\\), \\(1.188\\theta_l+91.7\\theta_b=100\\) → \\(\\theta_b=0,\\ \\theta_l=84.18\\); cost \\(84.18\\times1.1=92.6\\). "
          "j=1 down: with 1.265, \\(\\theta_l=79.05\\) → 86.9. j=0: \\(1.1\\theta_l+85\\theta_b=92.6\\), \\(1.1\\theta_l+75\\theta_b=86.9\\) → \\(\\theta_b=0.57,\\ \\theta_l=40.1\\). "
          "\\(B(0,2)=40.1+0.57\\times72=\\)<b>81.14</b>. One period before maturity the long bond's weight is zero (footnote 6: with one period left the bond is like a risk-free investment; otherwise the equations are inconsistent)."),
    "c07-020": dict(
        q="Replicate a call (K = 100, expiry j = 2) on the tree: S = 100 → 140/80 → 160/142, 100/84.",
        a="Expiry: C = 60, 42, 0, 0. j=1 up: \\(1.188\\theta_l+160\\theta_s=60\\), \\(1.188\\theta_l+142\\theta_s=42\\) → \\(\\theta_s=1,\\ \\theta_l=-84.18\\); \\(C^{up}_1=-84.18(1.1)+140=47.40\\). j=1 down: all 0 → \\(C^{down}_1=0\\). "
          "j=0: \\(1.1\\theta_l+140\\theta_s=47.40\\), \\(1.1\\theta_l+80\\theta_s=0\\) → \\(\\theta_s=0.79\\), \\(\\theta_l\\approx-57.5\\) → <b>borrow 57.5, buy 0.79 shares</b>. \\(C_0=-57.5+0.79(100)\\).",
        ex="The book writes C₀ = 21.3; −57.45 + 79 ≈ 21.5. Do the computation yourself and note the difference."),
    "c07-021": dict(
        q="What are the three important features of the dynamic strategy in option replication?",
        a="(1) To find today's value you start at <b>expiry</b>, using the boundary condition. (2) The weights are adjusted continuously so that the replicating portfolio matches the option's final cash flows at the end. "
          "(3) No cash inflow/outflow → the amount invested at the start is the cost of the synthetic."),
    "c07-022": dict(
        q="What condition must the trees satisfy for dynamic replication to give correct results? What must hold one period before the bond's maturity?",
        a="The initial dynamics must be <b>arbitrage-free</b>; otherwise wrong results such as negative bond/option prices appear. At every node \\(R^{down}_j\\lt L_j\\lt R^{up}_j\\): the risk-free rate lies between the risky asset's two returns. "
          "One period before maturity the bond has \\(R^{down}=L=R^{up}\\); otherwise unlimited arbitrage. General condition: martingale dynamics (Chapter 11)."),
    "c07-023": dict(
        q="What is the strong assumption behind the binomial structure? What happens if it is relaxed?",
        a="<b>Single factor:</b> when the short rate falls the long rate falls too; the long bond's return and the short rate (and S and C) are <b>perfectly correlated</b>. This is what allows future values to be matched. "
          "If other factors exist the same equations cannot be set up; trinomial etc. trees and additional basic assets are needed. The logic is unchanged, the numerical complexity increases."),
    "c07-024": dict(
        q="What are the four real-life complications of dynamic replication?",
        a="(1) <b>Bid-ask spread and liquidity:</b> since the position is constantly adjusted, future spread/liquidity changes are an unknown extra risk. "
          "(2) <b>Model and jumps:</b> discrete-time approximation → model risk. (3) <b>Maintenance and operating costs:</b> position/risk software and human skill. "
          "(4) <b>Volatility changes:</b> nonlinear instruments expose you to volatility; harder to manage than rate/FX risk."),
    "c07-025": dict(
        q="What is Chapter 7's final observation: what really is a dynamic synthetic?",
        a="Static replication is done with cash flow diagrams and contractual equations with <b>fixed</b> weights. In a dynamic synthetic the weights change over time (algebra, computers). "
          "A dynamic synthetic is a <b>sequence of weights</b> \\(\\{\\theta^i_1,\\dots,\\theta^i_n\\}\\) determined by the financial engineer at t<sub>0</sub>."),
    "c07-026": dict(
        q="Compress Chapter 7 into one sentence.",
        a="<b>If no static equation exists, build backward from expiry a portfolio of two liquid assets driven by the same uncertainty, in which at each step one leg's adjustment cost is covered by the other (self-financing) and which delivers the target's cash flow at maturity; the initial cost is the arbitrage-free price.</b>"),
    "c07-027": dict(
        q="Variation: replicate a European <b>put</b> with K = 100 on the same tree. Check with put-call parity.",
        a="Expiry: P = 0, 0, 0, 16 (S = 160, 142, 100, 84). j=1 up: 0. j=1 down: \\(1.265\\theta_l+100\\theta_s=0\\), \\(1.265\\theta_l+84\\theta_s=16\\) → \\(\\theta_s=-1,\\ \\theta_l=79.05\\); \\(P^{down}_1=79.05(1.1)-80=6.96\\). "
          "j=0: \\(1.1\\theta_l+140\\theta_s=0\\), \\(1.1\\theta_l+80\\theta_s=6.96\\) → \\(\\theta_s=-0.116\\), \\(\\theta_l=14.76\\) → \\(P_0\\approx14.76-11.6=3.16\\). "
          "Parity check: C − P ≈ 21.5 − 3.2 = 18.4; S − K·B(0,2) = 100 − 81.14 = 18.9. The difference shows that the externally given stock, rate and bond trees are not fully consistent with each other (jointly arbitrage-free); the book also says it takes the trees without questioning their absence of arbitrage."),
    "c07-028": dict(
        q="Exercise: r = 6%, σ = 12%, S = 100, no dividends, K = 100, expiry 200 days. Build a 5-step binomial tree and find the call price.",
        a="Δ = 200/365/5 ≈ 0.1096 years. CRR: \\(u=e^{\\sigma\\sqrt\\Delta}\\), \\(d=1/u\\), up probability \\(p=\\frac{e^{r\\Delta}-d}{u-d}\\). Build the stock tree, \\(\\max(S-100,0)\\) at expiry, discount backward. "
          "Compare the result with Black-Scholes (should be ≈ the same, converges as the number of steps increases).",
        ex="The CRR parameters are not in this chapter of the book; this is the standard choice for the exercise."),
    "c07-029": dict(
        q="Weekly application: pick a single-stock option traded on VİOP (or a BIST30 index option). Price it with a 3-step binomial tree and write the delta (number of shares) and borrowing amount at each node. Compare with the market premium; if there is a difference, which assumption (volatility, dividends, rates) explains it?",
        a="Open-ended. Checks: at every node \\(R^{down}\\lt\\) risk-free return \\(\\lt R^{up}\\) (no arbitrage); self-financing backward from expiry; delta stays between 0 and 1 (call)."),
}
