TITLE = "Mechanics of options"

DIAG_TEXT = {
    "Call ve put: vade payoff'u ve t anındaki değer": "Call and put: expiry payoff and value at time t",
    "call değeri C(S,t)": "call value C(S,t)",
    "put değeri P(S,t)": "put value P(S,t)",
    "Borçla fonlanmış call ≈ uzun hisse; tam hisse açığı ≈ uzun put": "Debt-funded call ≈ long stock; full short stock ≈ long put",
    "Net değer": "Net value",
    "call − C(t) borç": "call − C(t) loan",
    "− 1 birim S (aşırı hedge)": "− 1 unit S (over-hedge)",
    "− delta birim S (delta-nötr)": "− delta units S (delta-neutral)",
    "Delta = N(d1): S-şekilli (CDF gibi)": "Delta = N(d1): S-shaped (like a CDF)",
    "Gamma ve vega: ATM'de en yüksek (yoğunluk şekli)": "Gamma and vega: highest ATM (density shape)",
    "ölçekli": "scaled",
    "ATM call'un zaman değeri: vadeye yaklaştıkça hızlanan erime": "Time value of an ATM call: decay accelerating toward expiry",
    "Kalan süre (yıl) → 0": "Time remaining (years) → 0",
    "ATM call primi": "ATM call premium",
    "Prim": "Premium",
    "Salınımda hedge ayarı: yüksekten sat, düşükten al": "Hedge adjustment in oscillations: sell high, buy low",
    "call değeri": "call value",
    "teğet ": "tangent ",
    "Değer": "Value",
}

EN = {
    "c08-001": dict(
        q="In what respect does Chapter 8 look at options differently from classic textbooks?",
        a="Options are treated not as <b>directional</b> (bull/bear) instruments but as <b>volatility</b> instruments, from the option market maker's viewpoint. Net long options = expecting volatility to rise; net short = expecting it to fall. "
          "This is precisely an 'impure' volatility position; sometimes they are also taken as a funding tool."),
    "c08-002": dict(
        q="Why is there no difference for a market maker between buying a call and buying a put?",
        a="Both ultimately give the same return: the more often and more sharply the underlying oscillates, the more a (delta-hedged) long option earns, whether call or put. "
          "For the trader the question is not 'which option' but '<b>buy or sell</b>'."),
    "c08-003": dict(
        q="What are the three lessons of the 'long single-stock vol' before earnings season example?",
        a="(1) Calls and puts are similar instruments; the question is to buy or not. (2) Volatility, not direction: <b>realized</b> daily volatility (~3% over the last month) is compared with the volatility <b>implied</b> by options (43% → daily ~2.75%) → the option is 'cheap'. "
          "(3) Two kinds of gains: <b>gamma</b> gains from large moves in the underlying, <b>vega</b> gains from changes in implied volatility.",
        ex="Realized and implied volatility differing does not by itself mean arbitrage (footnote 1)."),
    "c08-004": dict(
        q="What daily percentage does 43% annual implied volatility correspond to? Why divide by the square root of 246 and not by 246?",
        a="\\(0.43/\\sqrt{246}\\approx2.75\\%\\) (246 trading days a year). <b>Square-root rule:</b> the <b>variance</b> of Wiener process increments is proportional to elapsed time → the standard deviation (volatility) is proportional to the square root of time."),
    "c08-005": dict(
        q="What is the difference between European, American and Bermudan options? What does a call or put buyer purchase?",
        a="The buyer purchases a <b>right</b>, not the underlying. European: exercisable only at expiry. American: any time until expiry (early exercise premium → may be more expensive). Bermudan: in between, on several specified dates. "
          "Call: right to <b>buy</b> at the strike; put: right to <b>sell</b>. At expiry the option ceases to exist."),
    "c08-006": dict(
        q="What signs/bounds are known for the partial derivatives of the call price function?",
        a="\\(C(t)=C(S_t,t\\,|\\,r,K,\\sigma,T)\\). \\(0\\lt C_s\\lt1\\) (the call rises with S but doesn't change by more than S). \\(C_t\\lt0\\) (time value falls as the life shortens). "
          "\\(C_{ss}\\gt0\\) (the payoff is convex, so is the price). Classic Black-Scholes uses only \\(\\{C_s,C_{ss},C_t\\}\\); as assumptions are relaxed, higher derivatives enter.",
        ex="Notation: price C(t), time derivative Cₜ (footnote 3)."),
    "c08-007": dict(
        q="Draw: the expiry payoff and the value before expiry of a long call and a long put. Where are intrinsic value and time value?",
        a="The payoff is a kinked line; the value at time t is a smooth convex curve above it (Black-Scholes). Between the payoff line and the horizontal axis is <b>intrinsic value</b>, between the curve and the payoff is <b>time value</b>."),
    "c08-008": dict(
        q="MSFT 61.15; November 55 put 0.90/1.05. How many dollars to buy and to sell 100 puts? The value of the spread?",
        a="CBOE prices are multiplied by \\$100: buying \\(1.05\\times100\\times100=\\$10{,}500\\), selling \\(0.90\\times100\\times100=\\$9{,}000\\) → bid-ask on one 'lot' is <b>\\$1,500</b>. "
          "CBOE equity options are American; expiry the third Friday of the month."),
    "c08-009": dict(
        q="What is the retail client's 'direction/insurance' view of a call? What does ATM mean, and why do some exercise ATM?",
        a="A company wanting to cap its input price at K at T buys a call; if \\(S_T\\lt K\\) it doesn't exercise. A put protects against a fall. In this view calls and puts look fundamentally different. "
          "\\(S_T=K\\): <b>ATM</b>; since delivery cost is usually below buying in the open market, some holders exercise ATM too. At fixed t, time value appears highest ATM."),
    "c08-010": dict(
        q="At deep OTM (A), deep ITM (B) and ATM (C) points, what are the slope, curvature and time value? What does this suggest?",
        a="A: slope ≈ 0, curvature ≈ 0, time value ≈ 0. B: slope ≈ 1, curvature ≈ 0, time value ≈ 0. C: slope ≈ 0.5, curvature <b>highest</b>, all of the value is time value; a small change in S changes the slope a lot. "
          "→ The larger the curvature, the larger the time value; curvature may be convertible into cash as S oscillates (shown in Section 8.4)."),
    "c08-011": dict(
        q="What two mechanical steps does a market maker take after buying a call from a client?",
        a="(1) <b>Fund it:</b> it has no money; either it short sells a suitable asset or (the route chosen) borrows C(t) from the money-market desk at rate r. "
          "(2) <b>Hedge it:</b> a funded call resembles a long stock; it loses if S falls."),
    "c08-012": dict(
        q="Draw: a debt-funded call, its 'hedge' with a short of 1 unit of S, and its hedge with a short of delta units. Why is shorting 1 unit wrong?",
        a="Funded call ≈ long S. Short 1 unit of S: \\(\\Delta V\\approx(C_s-1)\\Delta S\\lt0\\) → the risks reverse, this is like a debt-funded <b>long put</b>. "
          "Correct: short \\(h_t=C_s\\) units, the slope of the tangent → <b>delta-neutral</b>, value rises with small moves (convexity)."),
    "c08-013": dict(
        q="Show with a Taylor expansion the response of the delta-hedged portfolio \\(\\{+C,\\ -C\\text{ loan},\\ -C_s S\\}\\) to a small change in S.",
        a="\\(\\Delta V\\approx[C(S+\\Delta S)-C(S)]-C_s\\Delta S\\). First-order Taylor: \\(C(S+\\Delta S)=C(S)+C_s\\Delta S+R\\) → \\(\\Delta V\\approx R\\). "
          "The largest term of the remainder is \\(\\frac12C_{ss}(\\Delta S)^2\\gt0\\) → small moves in either direction affect the portfolio <b>positively</b>. This is related to Itô's lemma."),
    "c08-014": dict(
        q="Why must the delta hedge be updated continuously?",
        a="It represents a nonlinear instrument by a linear one through a first-order Taylor approximation; Taylor approximations are <b>local</b>. As S changes (from A to B) the old tangent deteriorates and a new tangent (new \\(h_t\\)) is needed at the new point. Time changes too."),
    "c08-015": dict(
        q="As S oscillates \\(S_0\\to S^+\\to S_0\\), how does a delta-hedged long call earn cash? The gain of one round?",
        a="At \\(S^+\\) the slope is \\(C^+_s\\gt C^0_s\\) → <b>short</b> an extra \\(C^+_s-C^0_s\\) units (high). When back at \\(S_0\\), <b>buy them back</b> (low). "
          "The market maker automatically sells high and buys low: \\[(C^+_s-C^0_s)[(S_0+\\Delta S)-S_0]=(C^+_s-C^0_s)\\Delta S\\]"
          "\\(\\Delta S=\\sigma S_0\\sqrt\\Delta\\) was taken; the oscillation was modeled like a three-state Markov chain."),
    "c08-016": dict(
        q="Derive the limiting form of the hedge gain per round as \\(\\Delta S\\to0\\).",
        a="\\((C^+_s-C^0_s)\\Delta S=\\frac{C^+_s-C^0_s}{\\Delta S}(\\Delta S)^2\\approx\\frac{\\partial^2C}{\\partial S^2}(\\Delta S)^2\\). Since a round takes two periods, <b>per unit time</b>: \\[\\tfrac12\\frac{\\partial^2C}{\\partial S^2}(\\Delta S)^2\\]"),
    "c08-017": dict(
        q="If a delta-hedged long call produces free cash, why is it not arbitrage? What are the three costs/flows?",
        a="(1) <b>Interest expense</b> on the borrowed C: \\(rC\\Delta\\). (2) Loss of time value: the option decays by \\(C_t\\Delta\\) each Δ. "
          "(3) <b>Interest income</b> on the cash from the short sale: \\(rS_tC_s\\Delta\\) (this item may drop if the underlying is a futures). The position is also not risk-free."),
    "c08-018": dict(
        q="Derive the Black-Scholes PDE with the trader's argument (hedge gain = time value loss).",
        a="In a geometric process \\(\\tfrac12C_{ss}(\\Delta S)^2=\\tfrac12C_{ss}\\sigma^2S^2\\Delta\\). Net cash: \\(\\tfrac12C_{ss}\\sigma^2S^2\\Delta+rC_sS\\Delta-rC\\Delta\\). For no arbitrage this must equal the time value loss: \\(=-C_t\\Delta\\)."
          "\\[\\tfrac12C_{ss}\\sigma^2S_t^2+rC_sS_t-rC+C_t=0,\\qquad C(S_T,T)=\\max(S_T-K,0)\\]"),
    "c08-019": dict(
        q="What happens to the cash flows of a delta-hedged long call at expiry? How is the initial loan repaid?",
        a="Very close to expiry the hedge ratio ≈ 1 (\\(S\\gt K\\)) or ≈ 0 (\\(S\\lt K\\)) → the option gain equals the loss on the short S position. The only way to repay the loan: the <b>net hedge-adjustment gains</b> accumulated over the period. "
          "If the PDE holds at every instant, this suffices. Option price = the discounted sum of all gains/losses of the delta-hedged position, based on <b>expected</b> volatility."),
    "c08-020": dict(
        q="Example: S = 100, σ = 45%, r = 4%, 5-day ATM call, 100 units × 2.13 = \\$213. Path 100, 105, 100, 105, 100. Net profit and why?",
        a="Deltas 51 → 89 → 51 → 98. Day 2: short 38 more at 105; day 3: cover the 38 at 100 → \\$190; day 4: short 47 more at 105; day 5: cover the 98 short at 100 → 47 × 5 = \\$235. "
          "Interest income ~\\$3.24, expense ~\\$0.08; the \\$213 loan is repaid. Net ≈ <b>\\$215.16</b> (excluding interest on interest). "
          "Why: realized daily volatility <b>5%</b>, implied daily \\(0.45\\sqrt{1/365}=2.36\\%\\) → S oscillated more than implied, long convexity won."),
    "c08-021": dict(
        q="What are the four assumptions (caveats) in this simplified volatility analysis?",
        a="(1) Oscillations are around a <b>fixed</b> \\(S_0\\) (in reality the center drifts too; \\(C_s\\), \\(C_{ss}\\) change in more complex ways). (2) \\(C_s\\), \\(C_{ss}\\) are also functions of time. "
          "(3) Oscillation size is a constant ΔS; in reality volatility is variable and random → <b>vega risk</b>. (4) The underlying makes no interim payments (dividends/coupons)."),
    "c08-022": dict(
        q="What are the three toolsets derived from the Black-Scholes PDE?",
        a="(1) The <b>Black-Scholes formula</b>, giving the arbitrage-free price under certain assumptions. (2) Sensitivities to parameters/variables: the <b>Greeks</b> (hedging, risk, pricing, strategy). "
          "(3) Practitioners' <b>ad hoc adjustments</b> fitting the theoretical tools to the real world."),
    "c08-023": dict(
        q="What are the four assumptions of the Black-Scholes formula? Why does the drift not need to be specified?",
        a="(1) The risk-free rate r is constant. (2) \\(dS_t=\\mu(S_t)S_tdt+\\sigma S_tdW_t\\): <b>constant percentage variance</b> over short intervals. (3) No dividends, splits or other corporate actions. (4) No transaction costs, no bid-ask spread. "
          "The drift \\(\\mu(S_t)\\) can stay general; the arbitrage argument eliminates it and replaces it with r.",
        ex="Wiener: \\(E_t[dW_t]=0\\), \\(E_t[dW_t^2]=dt\\) (footnote 16)."),
    "c08-024": dict(
        q="Write the Black-Scholes call formula. Which are parameters and which are variables?",
        a="\\[C(t)=S_tN(d_1)-Ke^{-r(T-t)}N(d_2)\\]\\[d_{1,2}=\\frac{\\log(S_t/K)+(r\\pm\\tfrac12\\sigma^2)(T-t)}{\\sigma\\sqrt{T-t}}\\]"
          "N is the standard normal cumulative distribution. r, σ, T, K are <b>parameters</b> (to be held constant); S and t are <b>variables</b>. The Greeks are partial derivatives with respect to all of them.",
        ex="If volatility is not constant over the option's life the formula is not valid, but the logic of the derivation remains (footnote 17)."),
    "c08-025": dict(
        q="How does the PDE change when the underlying is a forward/futures? Write the Black formula and where it is used.",
        a="Buying/selling a forward requires no funding (only a commitment) → the \\(rC_sS\\) term drops: \\(-rC+\\tfrac12C_{ss}\\sigma^2F_t^2=-C_t\\)."
          "\\[C^{Black}=e^{-r(T-t)}[F_tN(d_1)-KN(d_2)],\\quad d_1=\\frac{\\log\\frac{F_t}{K}+\\tfrac12\\sigma^2(T-t)}{\\sigma\\sqrt{T-t}},\\ d_2=d_1-\\sigma\\sqrt{T-t}\\]"
          "Used for options written on future Libor (forward rates) such as caps/floors; in this version the spot rate is constant (relaxed in Chapter 15)."),
    "c08-026": dict(
        q="What is a chooser option? How do you decompose its payoff with put-call parity?",
        a="At T<sub>0</sub>&lt;T, the right to choose between a call and a put with the same K and T: \\(Ch(T_0)=\\max[C,P]\\). Parity: \\(P=-(S_{T_0}-Ke^{-r(T-T_0)})+C\\) →"
          "\\[Ch(T_0)=C(S_{T_0},T_0)+\\max[Ke^{-r(T-T_0)}-S_{T_0},0]\\]"
          "= a call with strike K and expiry T + a <b>put</b> with expiry T<sub>0</sub> and strike \\(Ke^{-r(T-T_0)}\\). The price is the sum of their BS prices."),
    "c08-027": dict(
        q="Define a down-and-out call and write its price as 'vanilla − discount'. What happens when S touches the barrier?",
        a="\\(H\\lt S_t\\lt K\\); if S falls below H during the life, the option <b>dies</b>. \\(C^b(t)=C(t)-J(t)\\) (\\(H\\le S_t\\)), otherwise 0. "
          "\\(J(t)=S_t(H/S_t)^{2(r-\\sigma^2/2)/\\sigma^2+2}N(c_1)-Ke^{-r(T-t)}(H/S_t)^{2(r-\\sigma^2/2)/\\sigma^2}N(c_2)\\), \\(c_{1,2}=\\frac{\\log\\frac{H^2}{S_tK}+(r\\pm\\frac12\\sigma^2)(T-t)}{\\sigma\\sqrt{T-t}}\\). "
          "When \\(S_t=H\\), \\(J(t)=C(t)\\) → \\(C^b=0\\). The 'standard option ± discount' structure helps set up contractual equations for other barriers (Chapters 9–10)."),
    "c08-028": dict(
        q="Why does the market still use Black-Scholes when its assumptions are clearly wrong (e.g., volatility is not constant)?",
        a="When the assumptions are relaxed, a PDE with a closed-form solution usually doesn't emerge. Practitioners prefer to use BS with ad hoc, practical adjustments (e.g., <b>adjusting the volatility parameter by moneyness</b>). "
          "Even when the assumptions fail, behaving 'as if' they hold gives surprisingly robust results (El-Karoui et al.). For rate and FX underlyings some assumptions fail anyway (a currency pays foreign interest = like a dividend)."),
    "c08-029": dict(
        q="Why are the Greeks needed? What does the volatility example show?",
        a="BS assumptions are unrealistic; the trader/risk manager must constantly monitor the book's sensitivity to S, r, t, σ. In a delta-hedged option \\(C_s\\) and \\(C_{ss}\\) depend on σ → even if you correctly forecast how much S will oscillate you may <b>lose money</b> on a long option. "
          "Sensitivities are not uniform across K and T either → <b>smile</b> and <b>term structure</b> effects."),
    "c08-030": dict(
        q="What is delta? Its closed form and shape for a European call? Which variables increase delta?",
        a="\\(\\text{delta}=\\partial C/\\partial S_t=N(d_1)\\); between 0 and 1 for a long call (negative for a put), ≈ 0.5 ATM. <b>S-shaped</b> like a cumulative distribution. "
          "Anything that increases \\(d_1\\) increases delta: a rise in r ↑; a fall in moneyness \\(S_t/K\\) ↓; the effect of σ depends on moneyness (ambiguous).",
        ex="Some traders use delta like the probability of finishing ITM; this can be misleading (footnote 20)."),
    "c08-031": dict(
        q="What is the market delta convention? What does '25-delta put' mean?",
        a="Instead of decimals, think per 100 options → delta is an integer 0–100. ATM ≈ 50; 25-delta is OTM, 75-delta ITM. Especially in FX, options are named and traded by their deltas. "
          "<b>Long delta:</b> a position that gains when the underlying rises; short delta the opposite."),
    "c08-032": dict(
        q="MSFT December deltas example (σ = 30.7% ATM implied): what observations and which questionable assumptions are there?",
        a="Call: 55→.82, 60→.59, 65→.34, 70→.16; put: −.17, −.40, −.65, −.84. Observation: ATM call and put prices are the same but their deltas differ; deltas of calls/puts equidistant from ATM differ slightly in absolute value (25-delta call ≠ 25-delta put). "
          "Questionable: the <b>same σ</b> for all strikes (there may be a smile); <b>zero dividends</b> (the annual dividend yield could be subtracted from r); a futures price might be more appropriate than spot; the options are American."),
    "c08-033": dict(
        q="What is gamma, and why does its shape resemble a density function? Where is it highest?",
        a="\\(\\text{gamma}=\\partial^2C/\\partial S^2\\); shows how much the delta hedge must be adjusted when S changes. "
          "\\(\\text{gamma}=\\frac{1}{S\\sigma\\sqrt{T-t}}\\cdot\\frac{1}{\\sqrt{2\\pi}}e^{-d_1^2/2}\\). Since delta is a CDF, its derivative is bell-shaped (a PDF). Highest ATM, approaches zero deep ITM/OTM. "
          "Positive for long options, negative for short options. As time passes, ATM gamma becomes more peaked."),
    "c08-034": dict(
        q="Why is gamma risk hard to hedge? The GBP/EUR example?",
        a="Delta is hedged with the underlying, but gamma is hard to hedge; especially for <b>very short-dated deep OTM</b> options, gamma can suddenly jump from zero to very high. "
          "Example: spot jumped from 0.6742 to 0.6973, 1-month volatility rose from 9.6% to 13.3%; market makers who sold 25-delta sterling puts and hedged the delta were <b>short gamma</b>, hedge adjustments created more cash outflow than expected → they had to cover the gamma."),
    "c08-035": dict(
        q="What is vega, and where is it highest? If the MSFT December 60 put's vega is 9.4, what happens to the price when implied volatility rises 2 points?",
        a="\\(\\text{vega}=\\partial C/\\partial\\sigma\\); shape similar to gamma, <b>highest ATM</b>. If you use ATM options as a tool for S oscillations, your exposure to implied volatility is also maximal. "
          "\\(9.4\\times0.02\\approx\\)<b>0.19</b> increase. Observation: as implied volatility rises the ATM vega changes little, ITM/OTM vegas change in the same direction."),
    "c08-036": dict(
        q="How is vega used in the market? How is vega hedged?",
        a="BS was derived with constant volatility but is used in a changing-σ environment; market makers often quote σ directly rather than price → vega tracks the book's σ exposure. "
          "Example: in USD/JPY, those who bought options when volatility was high (long vol) faced vega risk, sold volatility and accelerated the decline. "
          "<b>A vega hedge requires buying and selling options</b>, because only options are convex and have vega."),
    "c08-037": dict(
        q="What is theta, its sign and its behavior near expiry? What is omega?",
        a="\\(\\text{theta}=\\partial C/\\partial t\\lt0\\): as time passes the time to gain from future oscillations shrinks, time value decays; all else constant, <b>faster</b> as expiry approaches. "
          "<b>Omega:</b> an approximate measure of expected life developed by practitioners, only for American options."),
    "c08-038": dict(
        q="What are speed, volga and vanna (the derivative of vega with respect to S)? Who needs them?",
        a="\\(\\partial\\text{gamma}/\\partial S\\) = <b>speed</b>, \\(\\partial\\text{gamma}/\\partial\\sigma\\) (also referred to as volga in the book), \\(\\partial\\text{vega}/\\partial\\sigma\\) = <b>volga</b> (volatility gamma), \\(\\partial\\text{vega}/\\partial S\\) (vanna). "
          "For a gamma trader, the dependence of gamma gains on S and σ; for a vega trader, the change in vega. In exotics delta/gamma can be discontinuous, so higher derivatives are very important."),
    "c08-039": dict(
        q="Rewrite the Black-Scholes PDE with Greeks. What does a long option earn and what does it pay? Why are higher-order Greeks absent from the PDE?",
        a="\\[\\tfrac12\\,\\text{gamma}\\,\\sigma^2S_t^2+r\\,\\text{delta}\\,S_t-rC+\\text{theta}=0\\]"
          "A long option <b>earns gamma, pays theta</b>. Second-order Greeks such as speed/volga correspond to small products like \\((\\Delta S\\Delta\\sigma)\\), negligible as Δ→0; they can matter when volatility jumps."),
    "c08-040": dict(
        q="How does a gamma trader decide between long and short gamma?",
        a="Using the subjective probability \\(P^*\\), compute the expected oscillation gain \\(E^{P^*}_{t_0}[\\tfrac12\\,\\text{gamma}\\,(\\Delta S_t)^2]\\) and compare it with interest expense + time value loss. "
          "If the gain exceeds the cost, go <b>long gamma</b>; if smaller, <b>short gamma</b>. Since gamma depends on S, it stays inside the expectation."),
    "c08-041": dict(
        q="Why can a gamma trader lose even when forecasting oscillations correctly?",
        a="Gamma depends on implied σ, and implied σ need not equal the oscillation the trader expects: \\(\\sigma^2S^2\\Delta E[\\text{gamma}]=E^{P^*}[\\text{gamma}(\\Delta S)^2]\\) is not guaranteed. "
          "If realized oscillations increase while implied volatility simultaneously falls, the position loses value (if \\(\\partial C_{ss}/\\partial\\sigma\\lt0\\)) → vega is a factor too."),
    "c08-042": dict(
        q="What did VOLX volatility futures (DAX, FT-SE, OMX) promise for gamma and vega hedging?",
        a="An arbitrageable volatility term structure. Net short option managers hedge against rising volatility by buying VOLX. "
          "<b>Pure vega:</b> constant at every spot level before the fixing period, then declines linearly. Its gamma is evenly distributed regardless of time and spot → hedging complex books with different strikes, especially the OTM wings."),
    "c08-043": dict(
        q="With which probability is the gamma trader's expectation formed, and with which the market price?",
        a="The trader's behavior depends on a <b>subjective</b> probability \\(P^*\\); but the arbitrage-free price set by the market must be <b>objective</b> and arbitrage-free → pricing formulas rely on <b>risk-adjusted</b> probabilities."),
    "c08-044": dict(
        q="What are the two big departures from the BS world and the three additional difficulties of managing an option book?",
        a="Departures: (1) volatility is not constant, there is a <b>smile</b> and a <b>term structure</b>; (2) rates are stochastic and the underlying is a rate instrument. "
          "Book difficulties: (1) different underlyings that may be correlated; (2) different implied volatilities by strike and expiry → applying delta/gamma/vega directly to the portfolio may become impossible; (3) the shape and time evolution of the Greeks in a portfolio are more complex. Exotics make it harder."),
    "c08-045": dict(
        q="Why is writing options on futures/forwards instead of the cash underlying a smart design? What is its risk?",
        a="For hedging the futures is more liquid and requires no upfront cash; dynamic hedging with the cash underlying would mean constantly buying/selling/storing thousands of barrels of oil; with futures there is no delivery until expiry; low transaction cost and counterparty risk. "
          "Note: futures have daily MtM, forwards may not. Risk: <b>delivery mismatch</b> — the option delivers the futures at T but the futures converts to the cash commodity at T+Δ."),
    "c08-046": dict(
        q="SDE, geometric process, mean-reverting process and Itô's lemma (in the book's forms).",
        a="SDE: \\(dS_t=a(S_t,t)dt+b(S_t,t)dW_t\\) (drift + diffusion; adding jumps gives jump-diffusion). Geometric: \\(dS=\\mu Sdt+\\sigma SdW\\). "
          "Mean-reverting: \\(dS=\\lambda(\\mu-S)dt+\\sigma SdW\\). <b>Itô:</b> \\(E[\\Delta S^2]\\approx b^2\\Delta\\) is not negligible →"
          "\\[df(S_t)=f_sdS_t+\\tfrac12f_{ss}b(S_t,t)^2dt\\]"
          "<b>Girsanov:</b> a new Wiener process by multiplying the probability distribution by a special function: \\(d\\tilde W_t=dW_t-X_tdt\\); to switch to a measure where the expectation is easy to compute."),
    "c08-047": dict(
        q="Compress Chapter 8 into one sentence and one equation.",
        a="Sentence: <b>A delta-hedged option is a machine that automatically sells high and buys low in oscillations; its gain is \\(\\tfrac12\\Gamma(\\Delta S)^2\\), its price is theta + funding; their equality is Black-Scholes.</b> "
          "Equation: \\(\\tfrac12\\Gamma\\sigma^2S^2+r\\Delta S-rC+\\Theta=0\\)."),
    "c08-048": dict(
        q="Variation: if the market maker <b>sells</b> the call and delta-hedges, what happens in oscillations? What does it get from whom?",
        a="Short gamma: when S rises its delta increases, it must <b>buy</b> more for the hedge (high), and sell when it falls (low) → it loses every round. In return it earns theta (time value) and interest on the premium. "
          "It profits if realized volatility is below implied."),
    "c08-049": dict(
        q="Variation: if realized daily volatility exactly equals implied, what is the expected P&L of a delta-hedged long ATM call?",
        a="Approximately zero (excluding transaction costs): gamma gains \\(\\tfrac12\\Gamma\\sigma^2S^2\\) exactly cover theta and the funding cost. This is the meaning of the PDE."),
    "c08-050": dict(
        q="Exercise: traders sell 1-year ITM EUR puts with strike ~1.10 and buy ATM EUR puts. Draw the expiry payoffs. If they both buy and sell options, why do we call it a 'volatility' position?",
        a="The position is a put spread (long ATM, short the higher-strike ITM). If EUR is above 1.10 at expiry both are worthless, the net gain is the premium difference. "
          "Because the strikes differ, the gamma/vega profiles don't fully cancel; with the view that implied volatility is 'too high', it is a position close to net short vega/gamma. Draw the profiles and find the sign of net vega."),
    "c08-051": dict(
        q="Exercise: put (K = 20, σ = 30%, r = 2.5%, 100 days) prices: S = 10→10, 15→5, 20→1.3, 25→0.25, 30→0.14. Approximate delta with three different finite differences.",
        a="Backward difference: (1.3 − 5)/(20 − 15) = −0.74; forward difference: (0.25 − 1.3)/(25 − 20) = −0.21; central difference: (0.25 − 5)/(25 − 15) = −0.475 (at S = 20). "
          "The central difference is closest to the ATM put delta ≈ −0.5. Then compute the gain of the debt-funded, hedged position along the given paths."),
    "c08-052": dict(
        q="Weekly application: compute the realized volatility of a BIST30 stock over the last 20 days (standard deviation of daily returns × √252) and compare it with the implied volatility of the ATM single-stock option on VİOP. Is the option 'cheap' or 'expensive'? Which position gains from gamma?",
        a="If realized > implied, a long ATM option + delta hedge theoretically earns gamma gains (but there is vega and transaction cost risk); otherwise short. Implied daily move ≈ σ/√252. "
          "The book's warning: different volatility measures may differ; this alone is not arbitrage.",
        ex="Open-ended; write the day count you used for annualizing (the book uses 246 and 365)."),
}
