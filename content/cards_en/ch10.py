TITLE = "Options engineering with applications"

DIAG_TEXT = {
    "Uzun K-call + kısa K-put = K'dan uzun forward": "Long K-call + short K-put = long forward at K",
    "Vade payoff'u (primsiz)": "Expiry payoff (no premium)",
    "Vade payoff'u": "Expiry payoff",
    "uzun call": "long call",
    "kısa put": "short put",
    "toplam = F_T − K": "total = F_T − K",
    "Risk reversal: kısa K1-put + uzun K2-call": "Risk reversal: short K1-put + long K2-call",
    "Call overwriting: uzun hisse + kısa Smax-call": "Call overwriting: long stock + short Smax-call",
    "Değer (primle)": "Value (with premium)",
    "sadece hisse": "stock only",
    "hisse + kısa call + prim": "stock + short call + premium",
    "Kısa strangle (primle) ve uzun straddle (primle)": "Short strangle (with premium) and long straddle (with premium)",
    "kısa strangle (Kp=92, Kc=108)": "short strangle (Kp=92, Kc=108)",
    "uzun straddle (K=100)": "long straddle (K=100)",
    "Uzun butterfly = uzun ATM straddle + kısa OTM strangle": "Long butterfly = long ATM straddle + short OTM strangle",
    "uzun straddle": "long straddle",
    "kısa strangle": "short strangle",
    "toplam": "total",
    "Range: uzun Hmin binary call + kısa Hmax binary call": "Range: long Hmin binary call + short Hmax binary call",
}

EN = {
    "c10-001": dict(
        q="What is the 'important theorem' underlying Chapter 10? Its practical limit?",
        a="If options exist at all strikes, a carefully chosen (static) portfolio of options can replicate <b>any desired gain-loss profile</b>; every asset can be built synthetically from options. "
          "A theoretical result; in reality not all strikes exist, but it may hold approximately (footnote 1)."),
    "c10-002": dict(
        q="What are the three general principles of financial exposures with payoff function \\(f(x_T)\\)?",
        a="(1) A fairly priced exposure with zero initial value must be <b>negative</b> for some values of x (otherwise arbitrage) → swaps; if the payoff is ≥ 0 everywhere, the initial value is positive and an upfront payment is needed → options (the market maker buys with borrowed money, the position value is still zero). "
          "(2) The exposure can be convex, concave or linear; with convexity, volatility must be priced. (3) The payoff should preferably depend only on x and not be affected by outside risks (a volatility position with options may not ensure this; Chapter 14)."),
    "c10-003": dict(
        q="Give examples of usual and 'complex' risks that can be the underlying \\(x_t\\) of options.",
        a="Usual: rates (Libor, swap, CP, fed funds, EONIA), major currencies, equity indices, commodity futures, bond indices (EMBI+). "
          "Complex: <b>total variance</b> \\(x_T=\\int_t^T\\sigma_u^2S_u^2du\\) (volatility = its square root), the <b>correlation</b> between two risks, <b>default probability</b>, the probability of an extraordinary event ('Cat' instruments), non-storables (electricity, weather, bandwidth)."),
    "c10-004": dict(
        q="Draw: long call + short put with the same K and T. What happens at expiry?",
        a="\\(C(T)-P(T)=F_T-K\\): only one can be ITM. The sum is the payoff of a <b>long forward</b> entered at K. If the options are ATM it is an exact synthetic."),
    "c10-005": dict(
        q="Derive put-call parity from the synthetic forward argument (forward and spot versions).",
        a="\\(C(T)-P(T)+(K-F_t)=F_T-F_t\\). The portfolio \\(\\{\\)long call, short put, cash \\(e^{-r(T-t)}(K-F_t)\\}\\) must have zero value at t:"
          "\\[C(t)-P(t)=e^{-r(T-t)}(F_t-K)\\]"
          "Without storage/convenience yield \\(F_t=e^{r(T-t)}S_t\\) → \\(C(t)-P(t)=S_t-e^{-r(T-t)}K\\). European, no interim payments."),
    "c10-006": dict(
        q="Conversion arbitrage: S = 100, 90-day ATM, funding 5%, C − P = 2.10. Cost items and profit? What is the opposite?",
        a="Buy the stock with borrowed money, sell the ATM call, buy the ATM put → perfect hedge. Cost: funding \\(100(.05)(90/360)=1.25\\) + stock .05 + put .20 + call .20 + operations .25 = <b>1.95</b>. Profit \\(2.10-1.95=0.15\\). "
          "If the C − P difference is negative, the reverse position: <b>reversal</b> (not to be confused with risk reversal)."),
    "c10-007": dict(
        q="Why are conversion/reversal opportunities not true arbitrage for outsiders? (four reasons)",
        a="(1) Transaction costs for off-floor investors are very high. (2) They cannot trade the underlying and the options <b>simultaneously</b>; prices slip before the order reaches the floor. "
          "(3) The gain is too small for occasional trading; only worth it for a specialist market maker. (4) A serious risk: <b>pin risk</b>."),
    "c10-008": dict(
        q="What is pin risk? What causes it?",
        a="If at expiry (Friday) the stock closes exactly at the strike in a conversion: if you don't exercise the put and the call isn't assigned you are <b>long the stock</b> over the weekend; if you exercise the put and the call is assigned you are left <b>short the stock</b>; the price moves until Monday. "
          "Cause: the <b>kink</b> in the payoff at \\(S_T=K\\); the hedge ratio jumps from 0 to 1 with a small move. Any instrument whose delta jumps discontinuously has similar risk (exotics)."),
    "c10-009": dict(
        q="What is a risk reversal? How is it built at zero cost, and its payoff?",
        a="Synthetic long/short with different strikes: <b>short K<sub>1</sub>-put + long K<sub>2</sub>-call</b>, \\(K_1\\lt S_t\\lt K_2\\), both OTM. If the strikes are chosen so the premiums are equal, <b>zero cost</b>. "
          "At expiry 0 between K<sub>1</sub>–K<sub>2</sub>, a loss below, a gain above → a long position neutral to small moves. Taken naked, a bullish view. In FX it trades like a commodity."),
    "c10-010": dict(
        q="What does '1-month 25-delta risk reversal rose from 0.3 to 0.91 in favor of EUR calls' mean?",
        a="A risk reversal made of a call and a put, both OTM with a 'current' delta of 0.25; <b>the 25-delta EUR call is more expensive than the 25-delta EUR put</b> (by 0.91 volatility points). "
          "Expecting euro strength, EUR call market makers were buying risk reversals; implied volatility also rose overall (11.78% → 13.1%)."),
    "c10-011": dict(
        q="Why did the Paris travel company use a zero-cost risk reversal buying USD calls and selling USD puts? Its advantage over futures?",
        a="It has EUR revenue and will pay USD to suppliers in the US/China/Indonesia/South America → a hedge against a USD/EUR rise (30% of the exposure). <b>Cheaper</b> than buying USD calls outright (the premium from the sold put finances the bought call). "
          "Neutral in small moves, hedges like futures in large moves. Advantage: since it consists of options, generally <b>no daily MtM</b>."),
    "c10-012": dict(
        q="What is call overwriting? The value at expiry, and what exactly does 'yield enhancement' enhance?",
        a="Long stock + a short call with strike \\(K=S_{max}\\) (the price at which the investor is willing to sell). With zero rates, at expiry: if not exercised \\(C_{max}+S_{t+\\Delta}\\); if exercised \\(C_{max}+S_{max}\\). "
          "If the price stays below \\(S_{max}\\), extra premium; if it goes above, the gain is capped at the level one was willing to sell anyway. What increases is not the objective risk-return but the investor's <b>subjective</b> expected return."),
    "c10-013": dict(
        q="Why do fund managers use call overwriting before the Russell index rebalancing?",
        a="The market is directionless (small caps moved little during the year); competition with hedge funds increases the search for absolute returns. Although it suppresses volatility, the worst outcome is <b>outperforming the stock in a decline</b> → yield enhancement. "
          "Index-tracking funds have to rebalance at periodic revisions anyway."),
    "c10-014": dict(
        q="Italian bank example: ABC 1874.6, 4% OTM put and call sold (6 weeks, vol 22%). Break-even points and the move implied by the market? The client's view?",
        a="Strikes ≈ 1799 / 1949; with the premium received, break-evens (excluding interest) <b>1762 and 1987</b> (the book uses ±37.5). Implied move over the period: \\(0.22\\sqrt{6/52}\\times1874.6=140.09\\) → about <b>±7.5%</b>. "
          "Since the break-evens are set around ±4%, the client expects realized volatility far below 7.5%, slightly below 4% too (a short volatility view).",
        ex="The book gives the premium as 2.5% of spot (≈ 46.9) but computes the break-even with ±37.5; note the inconsistency."),
    "c10-015": dict(
        q="Define strangle and straddle and draw a short strangle and a long straddle. Which is more expensive/more convex?",
        a="<b>Strangle:</b> a put (K<sub>p</sub>) and a call (K<sub>c</sub>) with different strikes, \\(K_p\\lt S_{t_0}\\lt K_c\\); the seller collects \\(C(t)+P(t)\\) and gains if the price stays moderate. "
          "<b>Straddle:</b> \\(K_p=K_c\\). A long straddle is more expensive than a long strangle; an ATM straddle is initially more convex, <b>maximum gamma</b>."),
    "c10-016": dict(
        q="What is the logic of the proposal to sell a 1-month 10-delta EUR/USD strangle over the holiday period?",
        a="Put 1.3510, call 1.3610, spot 1.3562, premium 0.3875% of notional. Over the holidays implied volatility is above future <b>realized</b> volatility; the rate stays in a narrow band, the options expire unexercised. "
          "In FX, 10-delta and 25-delta options are more liquid than 'percent OTM'. Seasonality is debatable, an empirical proposition."),
    "c10-017": dict(
        q="Are straddles/strangles static or dynamic? If S oscillates constantly with small moves and never leaves [S₁, S₂], how do the two approaches differ?",
        a="As described here, <b>static</b> (no delta hedge). Dynamic version: the ATM straddle is delta-neutral at the start and the hedge is adjusted as the price moves. "
          "If S oscillates often and slightly and doesn't leave the band, <b>the static straddle loses</b> (the premium is lost), <b>the dynamic delta-hedged straddle can gain</b> (depending on the size and frequency of oscillations)."),
    "c10-018": dict(
        q="What are the contractual equations of the butterfly? Why is a short butterfly used? The AUD example?",
        a="Long butterfly = long ATM straddle + short k% OTM strangle (selling the strangle lowers the straddle's cost). "
          "Short butterfly = short ATM straddle + long OTM strangle: the short straddle brings premium but its loss is unlimited; for the risk manager the loss is capped by buying the strangle (the net premium falls). "
          "AUD: sell ATM call/put, buy the 0.682 call and 0.6375 put; 0.3% of notional. It can also be built vega-neutral."),
    "c10-019": dict(
        q="What is the general principle of exotic options versus combinations of vanillas?",
        a="Instead of combining vanillas to build the desired payoff, design a new contract that does the desired thing <b>directly</b>; these are usually hedged with vanilla options but sold as exotics. "
          "The term 'exotic' can be misleading; many now trade like vanillas."),
    "c10-020": dict(
        q="Define a binary (digital) call and replicate it with vanilla calls. Why does the minimum tick make the equality exact?",
        a="\\(C^{bin}(T)=R\\) if \\(K\\le S_T\\), otherwise 0 (it may pay cash or the asset). With R = 1 and minimum tick h: "
          "\\[\\text{Binary call}(K)\\cong\\tfrac1h\\text{ long }K\\text{-call}+\\tfrac1h\\text{ short }(K+h)\\text{-call}\\]"
          "The exchange's minimum tick makes \\(|S_t-S_{t+\\Delta}|\\lt h\\) impossible → the approximation becomes an exact equality."),
    "c10-021": dict(
        q="The binary price is which derivative of the vanilla call price? Its closed form under BS and its resemblance to delta?",
        a="If σ doesn't depend on K, \\(C^{bin}(t)=\\lim_{h\\to0}\\frac{C_K-C_{K+h}}{h}\\) — the derivative of the vanilla call with respect to K (with a minus sign; the book writes ∂C/∂K). BS: "
          "\\[C^{bin}(t)=e^{-r(T-t)}N(d_2)\\]"
          "The same form as the vanilla delta \\(N(d_1)\\); S-shaped like a probability distribution."),
    "c10-022": dict(
        q="How do the binary call's time value and volatility position change with moneyness? What does its gamma resemble?",
        a="Deep OTM ≈ 0, ATM ≈ ½, ITM it approaches 1 but never exceeds 1 (R) → the time value of an ITM binary is <b>negative</b>. "
          "Binary buyer: <b>long</b> volatility OTM, <b>short</b> volatility ITM (the curvature of the K+h call dominates, the price is concave), neutral ATM. "
          "Binary price ≈ vanilla delta → binary delta ≈ vanilla gamma → binary gamma ≈ the third derivative of the vanilla with respect to S (turns negative as S rises)."),
    "c10-023": dict(
        q="Build a range option with binaries. The Japanese exporter example?",
        a="Range = long \\(H_{min}\\)-binary call + short \\(H_{max}\\)-binary call. Path-dependent version: pays R if S stays inside \\((H_{min},H_{max})\\) over the entire life, otherwise 0. "
          "Exporters bought 1–3 month binaries betting that the yen would stay in the 114–119 band; if the barrier is touched the premium is lost. The loss is limited; resembles <b>selling</b> a dollar strangle (from the yen's side, buying a yen strangle)."),
    "c10-024": dict(
        q="Define knock-out and knock-in options; give down-and-out and up-and-out examples.",
        a="Thresholds are added to a vanilla option; if the underlying crosses the threshold the payoff changes discontinuously. <b>Knock-out:</b> the option dies when the threshold is crossed (down-and-out call: \\(S_u\\lt H_{min}\\); up-and-out put: \\(H_{max}\\lt S_u\\)). "
          "<b>Knock-in:</b> the option comes alive when the threshold is crossed. Those considered here are OTM at the moment of knock-in/out (there are also ones with positive intrinsic value)."),
    "c10-025": dict(
        q="Derive the contractual equation for barrier options with its logic.",
        a="\\(S_t\\lt H\\): the knock-out is already worthless, the knock-in already 'in' → knock-in + knock-out = vanilla. \\(H\\lt S_t\\): over the life S either stays above H or goes below it, one of the two happens for sure → buying both guarantees the vanilla payoff."
          "\\[\\text{Vanilla call}(K)=\\text{Knock-in call}(K,H)+\\text{Knock-out call}(K,H)\\]"),
    "c10-026": dict(
        q="Write the down-and-out and down-and-in call prices. Why does the knock-in get cheaper as S moves to the right of K?",
        a="\\(C^O(t)=C(t)-J(t)\\) (\\(H\\le S_t\\)), \\(C^O+C^I=C\\) → \\(C^I(t)=J(t)\\). At \\(S_t=H\\), \\(J=C\\) → \\(C^O=0\\). "
          "The knock-out is cheaper than the vanilla; the discount grows as S approaches the barrier; its delta is high everywhere and discontinuous at H. "
          "Knock-in: as long as \\(H\\lt S_t\\) the holder cannot access the vanilla payoff; as S moves right the probability of owning the vanilla falls.",
        ex="The formulas are under BS assumptions (no smile); a smile changes the price (footnote 12)."),
    "c10-027": dict(
        q="Dollar/yen knock-in example: why did sellers of dollar puts with a JPY119 strike that knock in at JPY109.30 panic-buy puts when the yen rose?",
        a="As the dollar approached the barrier (109.30), the probability that the options they sold would <b>come into existence</b> and cause losses jumped; to close the position they bought OTM dollar puts (stop-loss demand), the risk reversal rose to 4 points in favor of dollar puts. "
          "Lesson: the MtM values of barrier options can change <b>discontinuously</b> over small intervals."),
    "c10-028": dict(
        q="Airline example: how does it hedge rate and fuel risk cheaply with a single barrier option?",
        a="A normal cap pays when the rate exceeds a threshold. In the barrier structure the cap is triggered only if <b>both the rate and the fuel price are high</b> (it doesn't pay if rates are high while fuel is cheap). The barrier is tied to a risk different from the option's underlying. "
          "Cheaper than two separate options."),
    "c10-029": dict(
        q="What are the three new risks that complicate risk management of exotic option books?",
        a="(1) <b>Jumps/discontinuities</b> in the Greeks due to thresholds; some Greeks are undefined at the threshold; when spot is near the threshold, delta/gamma/vega change discontinuously with small moves. "
          "(2) <b>Path dependence</b> → Monte Carlo is more delicate and expensive, more paths are needed near the threshold. (3) Hedging with vanillas and digitals is strongly affected by the <b>smile</b>."),
    "c10-030": dict(
        q="Risk reversal quote: what does '0.3/0.6 USD call bid' mean? The difference from 'flat/0.3'?",
        a="The numbers are not dollars but <b>volatility differences</b>. Right side: the volatility difference the market maker wants to receive for selling the 25-delta USD call and buying the 25-delta USD put (dollar strength for the client). "
          "Left side: the difference it is willing to pay for buying the 25-delta USD call and selling the put (dollar weakness). "
          "'flat/0.3': on the bid side the call and put at the same volatility (zero cost); on the offer side the call's volatility is 0.3 points above the put's. '0.3/0.6': demand for dollar strength is so high that the market maker <b>pays</b> 0.3 points even on the bid side. "
          "For option costs a <b>base volatility</b> is first agreed, and the differences are added to it."),
    "c10-031": dict(
        q="How does the binary price formula change if there is a volatility smile?",
        a="Implied volatility is a function of the strike \\(\\sigma(K)\\):"
          "\\[C^{bin}(t)=\\lim_{h\\to0}\\frac{C_K-C_{K+h}}{h}=\\frac{\\partial C_K}{\\partial K}+\\frac{\\partial C_K}{\\partial\\sigma(K)}\\frac{\\partial\\sigma(K)}{\\partial K}\\]"
          "(with the book's sign convention). The vanilla delta analogy changes; hedging and synthetic construction of barriers also require serious adjustment."),
    "c10-032": dict(
        q="How do position limits affect static option strategies?",
        a="Before expiry the value also depends on r and σ (\\(C(x_t,t|\\sigma,r)\\)); at expiry only \\(\\max(x_T-K,0)\\). If r and σ are stochastic, positions carry <b>vega</b> and <b>rho</b> risk. "
          "A player with limits on these risks may be forced to <b>close</b> the position before expiry; especially vega-risky positions."),
    "c10-033": dict(
        q="Compress Chapter 10 into one sentence.",
        a="<b>Every payoff is a sum of vanilla calls/puts (and binaries if needed): call − put = forward, straddle/strangle = volatility, call spread/h = binary, knock-in + knock-out = vanilla; an exotic packages this sum into a single contract, but kink points (pin, barrier) create new risks.</b>"),
    "c10-034": dict(
        q="Variation: what does long put + short call (same K) give? What if you reverse short K₁-put + long K₂-call?",
        a="Long put + short call = <b>short forward</b> (at K). Long K₁-put + short K₂-call = reverse risk reversal (the option part of a collar): a <b>short</b> position neutral to small moves; added to a long stock, protection + a cap on gains."),
    "c10-035": dict(
        q="Exercise: zero-cost risk reversal before the Danish EMU referendum: buy EUR call 7.52, sell EUR put 7.44, spot 7.45. How is it zero cost when spot is not midway between the strikes? What does it say about implied volatilities?",
        a="Although the call is far from spot (7.52) and the put close (7.44), the premiums are equal → the call's <b>implied volatility must be higher</b> (risk reversal 0.25/0.45 in favor of EUR calls). The market puts a premium on a sharp krone weakening after a 'no' vote (skewed smile). "
          "'6 and 12 month vol 1.55%/1.95%' are ATM implied volatilities for two different maturities; if ATM vol exists, so does OTM vol (smile)."),
    "c10-036": dict(
        q="Exercise: how do double no-touch (range binary) and range accrual options resemble strangles/straddles? Why do small teams prefer range accruals?",
        a="Both are a <b>short volatility</b> view: payment if the price stays in the band (in a range accrual, per day spent in the band). Difference: no dynamic hedge required, the loss is limited to the premium paid. "
          "Suitable for small teams where dynamic delta hedging requires resources and skills (the Ontario Teachers example). Risk for the double no-touch seller: a large payout while the probability of not touching the barrier falls; the short vol can be hedged with a butterfly."),
    "c10-037": dict(
        q="Weekly application: take ATM call and put premiums of the same expiry on VİOP; compute the synthetic futures price with put-call parity and compare it with the actual VİOP futures price. Does a conversion/reversal opportunity remain after transaction costs?",
        a="\\(F^{synthetic}=K+e^{rT}(C-P)\\). If the difference ≥ (commission + spread + funding + margin cost), conversion (synthetic short + long futures) or reversal. Check pin risk and whether the options are European/American.",
        ex="Open-ended; verify VİOP contract specifications from the exchange's current specification."),
}
