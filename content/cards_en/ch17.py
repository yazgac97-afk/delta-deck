TITLE = "Essentials of structured product engineering"

DIAG_TEXT = {
    "Anapara korumalı not: sıfır kupon + call (vade getirisi)": "Principal-protected note: zero coupon + call (maturity payoff)",
    "Vade ödemesi": "Maturity payment",
    "100 + λ·(S−K)⁺ (koruma + katılım)": "100 + λ·(S−K)⁺ (protection + participation)",
    "Sıfır kuponun vade değeri = 100": "Zero coupon value at maturity = 100",
    "Tavanlı not: sıfır kupon + K_L call al − K_U call sat": "Capped note: zero coupon + buy K_L call − sell K_U call",
    "kazanç K_U'da tavanlanır, katılım artar": "gain capped at K_U, participation rises",
    "tavansız (düşük katılım)": "uncapped (low participation)",
    "5 yıllık cliquet: yıllık ATM call'lar, strike her yıl sıfırlanır": "5-year cliquet: annual ATM calls, strike reset every year",
    "−prim (t0'da bilinir)": "−premium (known at t0)",
    "Alıcı CMS swap: her yıl o günün 10y swap oranını al, Libor öde": "Receiver CMS swap: each year receive that day's 10y swap rate, pay Libor",
    "Libor mevduatı (anapara 100)": "Libor deposit (principal 100)",
    "= CMS'e bağlı not (callable ise + kısa Bermudan swaption)": "= CMS-linked note (if callable + short Bermudan swaption)",
}

EN = {
    "c17-001": dict(
        q="What is a structured product? Its four possible purposes/features?",
        a="Packaging basic assets such as stocks, bonds and currencies with derivatives. Depending on the product: (1) <b>enhanced yield</b> or <b>improved credit quality</b>, (2) <b>lower asset-liability management costs</b> for companies, (3) it embeds the client's <b>views</b>, (4) it is often <b>principal-protected</b>. "
          "Analogy: households don't build their own cars/fridges; the 'structurer' manufactures the product and sells it to funds, pension funds, insurers and individuals; as views and risk appetite change, the product is renewed."),
    "c17-002": dict(
        q="What is the second interpretation of structured products from the 'manufacturer's' (bank's) view? An example?",
        a="Banks hold inventory, source/transfer exposure and manage books; some positions become expensive/risky or better alternatives appear → selling these exposures 'to others'. A structured product is a tool to <b>indirectly sell</b> existing risks to clients or <b>indirectly buy</b> desired risks from clients (balance sheet/inventory management). "
          "Example: a bank wants to <b>buy volatility</b> at a reasonable price but there aren't enough sellers in the interbank market → design a product that buys volatility from retail investors. Banks' balance sheets are full of rate and credit risk → much of the product range relates to these."),
    "c17-003": dict(
        q="List the four specific purposes of structured products with examples.",
        a="(1) <b>Yield enhancement</b>: in exchange for extra risk or forgone gains (e.g., enhanced return for a stock rise up to 12%, capped above; the value of the cap finances the yield). "
          "(2) <b>Credit enhancement</b>: a portfolio of 100 bonds averaging BBB + insurance on the first default → ~BBB+. "
          "(3) A payoff according to the client's <b>view</b> (e.g., the curve will steepen). (4) <b>Asset/liability management</b> (e.g., a cheaper modified payer swap for a treasurer who thinks funding costs will rise)."),
    "c17-004": dict(
        q="Build the principal-protected 'zero coupon + call' structure (N = 100, 5 years, rate r).",
        a="Invest \\(\\frac{100}{(1+r_t)^5}\\) in a 5-year discount bond → 100 guaranteed at maturity. Use the remainder \\(100-\\frac{100}{(1+r_t)^5}\\) to buy a suitable call (or put) → participation in the upside. The first principal-protected products, late 1980s."),
    "c17-005": dict(
        q="How was the 'capped' structure built in the early 1990s, and why? The Asian, worst-of and best-of structures that followed?",
        a="Discount bond + buy a \\(K_L\\) call + sell a \\(K_U\\) call (\\(K_L\\lt K_U\\)): the premium of the second call goes to buying more options → the <b>participation rate</b> rises, the gain is capped at \\(K_U\\). "
          "Asian: the index gain as an <b>average</b> over the life. Late-1990s <b>correlation</b> products: <b>worst-of</b> (e.g., 170% at maturity + the worst return of 10 stocks/commodities; can be negative but principal-protected), <b>best-of</b> (the return of the best; with annual observation the best's gain is locked in each year).",
        ex="History of the structures: late-1970s stop-loss strategies (forerunners of CPPI and barrier options)."),
    "c17-006": dict(
        q="What are the four tools of equity structured products?",
        a="(1) <b>Vanilla</b> calls/puts. (2) <b>Touch / digital</b> options: pay cash/asset if certain <b>levels</b> are crossed (most products include levels). (3) <b>Rainbow</b> options: on the maximum/minimum of a basket (most products are tied to several stocks). (4) <b>Cliquets</b>: forward-start options → depend on <b>forward volatility</b> (critical in both equity and fixed-income products)."),
    "c17-007": dict(
        q="Define a European digital call and a one-touch option.",
        a="Digital call (BS, constant r, payoff \\$R): \\[C_t=e^{-r(T-t)}\\tilde P(S_T\\gt K)R\\]"
          "Pays predetermined cash (or asset) if it ends ITM at expiry. <b>One-touch</b> call (book's definition): \\(S_{t_0}\\lt K\\); pays \\$1 if \\(K\\lt S_T\\) at expiry <b>and</b> level K was crossed only <b>once</b>. A portfolio of double-no-touches (DNT) → 'wedding cake' structures in FX.",
        ex="The standard market one-touch pays if the level is touched once at any time during the life; the book's definition is narrower."),
    "c17-008": dict(
        q="What is a rainbow option? Write two example payoffs for n = 2.",
        a="Options whose payoff depends on the paths of several asset prices; the main class is <b>worst-of / best-of</b>."
          "\\[\\min[S^1_T-K_1,\\ S^2_T-K_2],\\qquad\\max[0,\\ S^1_T-K_1,\\ S^2_T-K_2]\\]"
          "n can be larger but calibration and numerical burden make very large n impractical."),
    "c17-009": dict(
        q="What is a cliquet? What distinguishes a 5-year S&P cliquet from buying a new ATM call each year? Why is it more expensive than a vanilla 5-year ATM call?",
        a="A series of options bought in advance whose strikes <b>reset forward</b>: the first strike is known (e.g., 1,419), later ones follow the close at the end of each period (year 1 at 1,450 → year 2 strike 1,450). Payment is usually at the end of each period. "
          "Difference: the cliquet's cost is <b>known</b> at t0; the premiums of calls to be bought in the future are unknown → the structurer can know its cost only with the cliquet. "
          "The probability of the market falling 5 years in a row is lower than the probability of being down after 5 years; even if it ends down, it may have risen in at least one year → the cliquet is more expensive. Priced with the <b>forward volatility surface</b>.",
        ex="Strikes can also be reset k% OTM."),
    "c17-010": dict(
        q="Define a forward-start call. What does its price reduce to?",
        a="Starts at t1, ends at t2, the strike is unknown at t0: \\(K_{t_1}=\\alpha S_{t_1}\\), \\(0\\lt\\alpha\\le1\\) (α = 1: ATM at t1)."
          "\\[C(S_{t_0},K_{t_1},\\sigma(t_0,t_1,t_2))=e^{-r(t_2-t_0)}E^{\\tilde P}_{t_0}[(S_{t_2}-\\alpha S_{t_1})^+]\\]"
          "\\(\\sigma(t_0,t_1,t_2)\\): the <b>forward BS volatility</b> computed at t0 and applied to [t1,t2]. Substituting αS for K, the price depends only on \\(S_{t_0}\\) and the forward volatility → the problem is finding the forward vol from liquid vanillas.",
        ex="The book writes the discount as \\(e^{r(t_2-t_0)}\\); for a present value the exponent must be negative."),
    "c17-011": dict(
        q="With deterministic (time-only) instantaneous volatility, derive the forward BS volatility.",
        a="\\(\\sigma^{T_1}_{BS}=\\sqrt{\\frac{1}{T_1-t_0}\\int_{t_0}^{T_1}\\sigma^2_tdt}\\) (the period's average volatility). Forward variance \\((\\sigma^{T_2}_{BS})^2(T_2-t_0)-(\\sigma^{T_1}_{BS})^2(T_1-t_0)\\) →"
          "\\[\\sigma^f_{BS}(T_1,T_2)=\\sqrt{\\frac{1}{T_2-T_1}\\int_{T_1}^{T_2}\\sigma^2_tdt}\\]"
          "If volatility is deterministic, forward BS volatility = forward volatility; the intuition is right and it's computed directly from the volatility surface."),
    "c17-012": dict(
        q="Why is the forward BS volatility not simple under stochastic volatility? The book's example?",
        a="Example: \\(\\sigma(I_t)\\), independent of S, .30 with probability ½ and .10 with probability ½. A 'forward volatility' can be computed from the periods' average variance, but the <b>forward implied BS volatility</b> will not equal it. "
          "Solution: model stochastic volatility, price vanillas with Monte Carlo, then back out the implied BS forward volatility. Source: Gatheral (2006).",
        ex="The book's (15) is garbled ('(.3)²' and 'forward vol .2'); with a ½–½ mixture the expected instantaneous variance is .5(.09) + .5(.01) = .05 → √.05 ≈ .224. The main message is unchanged: under stochastic vol, forward BS vol ≠ forward vol."),
    "c17-013": dict(
        q="Case I: build with a cliquet a 5-year principal-protected note paying λ times the annual return (floored at zero).",
        a="\\(g_{t_i}=\\frac{s_{t_i}-s_{t_{i-1}}}{s_{t_{i-1}}}\\), \\(P_{t_i}=\\max[\\lambda g_{t_i}N,0]\\); λ = <b>participation rate</b>. This is a cliquet of one vanilla + four forward-start options. "
          "\\(PV=\\frac{100}{(1+r)^5}\\) into Treasuries; with the <b>cushion</b> \\(Cu=100-PV\\gt0\\) buy a 5-year cliquet (not just any option, since unknown annual returns are promised). The forward vol is calibrated and plugged into BS. Even in a falling market over the long run, some years may give positive returns."),
    "c17-014": dict(
        q="What is the Altiplano (mountain) structure? Engineer the book's 5-stock example.",
        a="A 'big' coupon if no stock in the basket falls to level K (e.g., 70% of initial) in a period; the coupon falls as more stocks touch the barrier (zero at 3–4 stocks). "
          "Example (EUR, 100% capital guarantee, 2008–2013; Pepsico, JP Morgan, GM, Time Warner, Seven-Eleven): 15% if none settles below 70%, 7% if one does, 0.5% if more than one. "
          "Engineering: the investor buys a zero-coupon bond + <b>sells 5 digital puts</b>; the coupons come from the digital premiums. Higher component volatility allows a higher coupon."),
    "c17-015": dict(
        q="Is the Altiplano investor long or short correlation? Show with two extreme cases.",
        a="For each stock the probability of not falling below \\(KS_{t_0}\\) during the year is \\(1-p\\). If independent, the probability of the high coupon is \\((1-p)^k\\) (falls as k rises). If correlation is 1, all stocks are the same → \\(1-p\\). "
          "\\[(1-p)^k\\lt(1-p)\\quad(k\\gt1)\\]"
          "As correlation rises the probability of the high coupon rises → the investor is <b>long correlation</b>, the issuer short (similar to pricing a CDO equity tranche)."),
    "c17-016": dict(
        q="What is the Himalaya structure?",
        a="A call on the average performance of the <b>best</b> stocks in a basket. One version: on predetermined observation dates the best performer is removed from the basket in turn and its return recorded; at maturity the sum of all recorded best returns is paid. "
          "Example (EUR, 2007–2012, 20 stocks from the US/Europe): if the basket rose, the maximum on one of the remaining securities' valuation dates; if it fell, the return on the last valuation date. It requires writing rainbow options."),
    "c17-017": dict(
        q="What is a Napoleon and why does it create a 'volatility gamma' cost? Explain with a 10-stock example.",
        a="Capital guaranteed; each year a high fixed coupon (e.g., 10%) <b>plus</b> the worst <b>monthly</b> performance in a basket of k stocks (probably negative if k is large). It can't be hedged statically; what is dynamically hedged is not the underlying but <b>volatility</b>. "
          "When vol is very high (monthly 50%), a 1-point vol change affects the seller little (a stock will be negative anyway) → vol exposure ~0. When vol is low (9%), 1 point matters a lot → the seller is long vol. To stay neutral, <b>sell</b> vol when it falls and <b>buy back</b> when it rises → buy expensive, sell cheap → a hedging cost (the volatility version of vanilla gamma). If the expected cost isn't built into the initial price, the product is mispriced."),
    "c17-018": dict(
        q="Why are fixed-income structured products more complex than equity products? Four reasons.",
        a="(1) The main driver is the <b>yield curve</b>: a k-dimensional stochastic process (an equity index is a scalar; even for baskets arbitrage conditions are simpler). (2) The underlying <b>Libor reference system</b> → a Libor market model or swap models are needed. "
          "(3) Fixed-income markets are larger than equities + commodities combined; the variety of maturities and credits makes some maturities <b>illiquid</b>. (4) Maturities are <b>long</b> (equity/commodity derivatives are relatively short)."),
    "c17-019": dict(
        q="What are the three yield curve movements? How does the structurer use them? The sterling CMS note example.",
        a="(1) Parallel shift (<b>level</b>), (2) <b>slope</b> (monetary policy/inflation expectations; steepens when the CB cuts short rates, flattens when it hikes), (3) movement of the 'belly' (<b>convexity</b>, rate volatility). These moves are partly predictable (CBs announce their policies) → CMS-linked products; callability to enhance yield. "
          "Example: a 20-year note, 8% for the first 5 years, then the 10-year sterling swap rate (capped at 8%); 10y rate ~6.77%. The long end of the inverted sterling curve seems pinned (UK life insurers hedging guaranteed annuities stopped buying long gilts); attractive to investors who believe the curve will normalize one day.",
        ex="Most retail investors may prefer the product being called and receiving the high initial coupon; they accept duration uncertainty for yield."),
    "c17-020": dict(
        q="Tools of fixed-income products: the digital caplet and the Bermudan swaption.",
        a="<b>Digital caplet</b>: if the reference Libor exceeds the cap level, a <b>fixed</b> payment regardless of the size of the excess. "
          "<b>Bermudan swaption</b>: on a swap rate, exercisable only on specified dates \\(t_1,t_2,\\dots\\); on exercise the buyer enters a payer (receiver) swap at a preset rate κ, the seller takes the other side. A swap of different maturity is obtained depending on the exercise date."),
    "c17-021": dict(
        q="Why does a CMS swap require a convexity adjustment?",
        a="The floating leg is not Libor but another vanilla swap rate (2, 3, … 30-year) → views on long rates can be expressed. At each reset, e.g., the 10-year swap rate is fixed; normally valid for 10 years but in a CMS it's used only for the next 6 months → it is <b>not the natural rate</b> of the period:"
          "\\[\\frac{1+s^{10}_{t_i}\\delta}{1+L_{t_i}\\delta}\\ne1\\quad\\text{(in a vanilla }\\tfrac{1+L\\delta}{1+L\\delta}=1)\\]"
          "(If the curve slopes upward the ratio is > 1.) The unknown future swap rate can't be replaced by the forward swap rate; the <b>convexity-adjusted</b> forward swap rate is used."),
    "c17-022": dict(
        q="What is the general contractual equation of yield enhancement in fixed income?",
        a="\\[\\text{Buy standard asset}+\\text{Sell one or more options}=\\text{Yield-enhanced asset}\\]"
          "If the client understands and is willing to bear the risks, the more expensive and numerous the options, the higher the yield. If a company wants a cheaper hedge, selling options lowers the cost. Two standard routes: selling cap volatility, selling swaption volatility."),
    "c17-023": dict(
        q="Method 1 — Range accrual note (RAN): what does the investor sell? How is the yield computed?",
        a="Libor is fixed daily; if it stays in the range (e.g., [0, 7%]) during the day, interest accrues that day; if it exceeds, it doesn't → the investor sells m daily <b>digital caplets</b> (an m-period digital cap); suitable for a client who thinks Libor won't fluctuate much. "
          "Daily payoff (short side): \\(L_{t_i}\\frac{1}{360}N\\) if \\(L_{t_i+j}\\ge L_{max}\\), else 0. Value \\(C_{t_0}=\\sum_jB(t_0,t_i+j)c_{t_i+j}\\); the enhanced yield is \\(L_{t_i}+c\\) or its fixed equivalent"
          "\\[R_{t_0}=s_{t_0}+c\\]"
          "Whether interest accrues and the amount paid depend on <b>different</b> Libors; weekends use the previous observation.",
        ex="Example EURIBOR accrual: coupon (n/m) × 7%, n = number of days 6M Euribor fixed at or below L_max. 6-month Libor is not the natural rate for a 1-day payment → a convexity adjustment is needed, like CMS."),
    "c17-024": dict(
        q="Method 2 — callable bond: what does the investor sell? Why does a Bermudan enhance yield more?",
        a="The investor sells <b>swaption volatility</b>. Difference from a cap: in a cap, a series of options each on a single cash flow (caplet); in a callable, an option on <b>all</b> flows at once (100 back if called) → a basket of flows tied to different Libors. A Bermudan is like selling several interlinked options at once → more expensive → more yield. A note with a single call date (European) yields less than one with many call dates. Whether it is called depends on the assumed forward Libor dynamics versus the realized dynamics and volatilities."),
    "c17-025": dict(
        q="What five components are needed to manufacture fixed-income products? Why are these products 'exotic'?",
        a="(1) The <b>discount curve</b> \\(B(t_0,t_i)\\). (2) The <b>forward curve</b>: \\(1+F(t_0,t_i,t_k)\\delta=B(t_0,t_i)/B(t_0,t_k)\\) — the traded swap curve. (3) The <b>CMS swap</b> market (the CMS rate is quoted as a spread to the vanilla swap rate). (4) If callable (Bermudan), the <b>swaption</b> market. (5) If range accrual, the <b>cap/floor</b> market. "
          "Exotic: one side of the market is missing; it can't be bought and sold in the wholesale market, the structurer must <b>manufacture</b> it and price and hedge it in-house."),
    "c17-026": dict(
        q="Engineer a callable CMS-linked note (7% in year 1, CMS10 + α in years 2–5, callable on each coupon date) and write the contractual equation.",
        a="5-year receiver CMS swap: at each \\(t_i\\) receive \\(cms^{10}_{t_i}\\), pay Libor → pass it to the investor. Principal 100 into a Libor deposit → covers the Libor payments. α: spreads over the years the premium \\(C_{t_0}\\) of a 4-year, annually exercisable CMS Bermudan swaption: \\(C_{t_0}=\\sum B(t_0,t_i)\\alpha_{t_i}\\)."
          "\\[\\text{Callable CMS note}=\\text{Libor deposit}+\\text{Receive 10y CMS}+\\text{Short Bermudan swaption}\\]"
          "The first coupon is fixed (even in floating instruments the first coupon is known). The structurer <b>buys swaption volatility</b> from the client and can sell it at a higher price interbank; if it's a CMS market maker, the risks may already be on its book."),
    "c17-027": dict(
        q="Why buy a CMS spread note (17 × (CMS30 − CMS10), max 22%, min 0%)? How do you engineer the coupon?",
        a="A view that the curve will steepen: with stable inflation short rates fall (easing), or with short rates stable long rates rise with inflation/growth. Unaffected by parallel shifts, affected by <b>slope</b>; tied to more than one CMS → <b>correlation</b> is an open risk; a <b>zero floor</b> so the coupon isn't negative. "
          "\\[c_{t_i}=\\max[\\lambda(cms^m_{t_i}-cms^h_{t_i})+\\alpha_{t_i},0]\\]"
          "Receive λ units of 10y CMS, pay λ units of 2y CMS. The market quotes CMS as a spread to the vanilla swap rate: \\(cms^{10}=s^5_{t_0,t_i}+sp^{10,5}\\), \\(cms^2=s^5_{t_0,t_i}+sp^{2,5}\\) → the floating rates drop out, \\(\\max[\\lambda(sp^{10,5}-sp^{2,5})+\\alpha,0]\\); the only unknown is λ."),
    "c17-028": dict(
        q="How is the participation rate λ determined? Example: \\(sp^{10,5}\\) = 50 bp, \\(sp^{2,5}\\) = 20 bp, 5y swap 4.5%. The contractual equation?",
        a="Principal into a Libor deposit + a 5y receiver swap → a known \\(s^5_{t_0}\\) at each \\(t_i\\). \\[\\lambda(sp^{10,5}-sp^{2,5})=s^5_{t_0}\\Rightarrow\\lambda=\\frac{450}{30}=15\\]"
          "This explains high participation rates: if the curve steepens by just 30 bp the investor can receive a coupon above 10% (α + 450 bp). "
          "\\[\\text{Callable CMS spread note}=\\text{6m Libor deposit}+\\text{Receiver swap}+\\lambda\\cdot\\text{receive 10y CMS}+\\lambda\\cdot\\text{pay 2y CMS}+\\text{Short Bermudan swaption}+\\text{Long CMS spread floor}\\]"
          "The spread is not a risk for the structurer (\\(sp^{10,5}-sp^{2,5}\\) is hedged at a cost). If the view proves right the synthetic gains value → the structurer <b>calls</b> the note and closes the hedge at a profit; the investor gets the high initial coupon."),
    "c17-029": dict(
        q="What are a TARN, an inverse floater and a trigger swap?",
        a="<b>TARN</b> (target redemption note): the note ends early once coupons reach a <b>target</b> total; popular when rates are low/falling. Extra risk: an uncertain end date; the difference from a callable is that the termination condition is <b>explicitly</b> written (easy to price with the Libor market model, whereas it's hard to know when an embedded Bermudan will be exercised) → transparency. Path-dependent. "
          "<b>Inverse floater</b>: the first coupon is fixed, then inversely tied to Libor (coupon rises as Libor falls); redeemed early at par if the cumulative coupon reaches the target. "
          "<b>Trigger swap</b>: an asset-liability tool fixing a company's borrowing cost for T years below market (not marketed to investors)."),
    "c17-030": dict(
        q="Why is model choice critical in structured products? Which models are common?",
        a="The product can't be bought wholesale; it is manufactured in-house → extensive pricing and hedging, results depend on the model. In equity products versions of the <b>stochastic volatility</b> model are effective and common; in fixed income, versions of the <b>forward Libor model</b> that incorporate the smile (with volatilities)."),
    "c17-031": dict(
        q="Compress Chapter 17 into one contractual equation and one sentence.",
        a="Structured note = zero coupon (or Libor deposit + swap) + options the client <b>sells</b> (cap/swaption/digital/correlation) + options the client <b>buys</b> (call/cliquet/floor). "
          "Sentence: <b>The yield comes from the volatility (caps, Bermudan swaptions, digital puts) or correlation the client sells; the structurer buys these cheaply from the client and sells them in the market; the key to the price is forward volatility, correlation and the volatility gamma cost.</b>"),
    "c17-032": dict(
        q="Variation: in the CMS spread example, if the 5y swap falls to 3% and the spread difference narrows from 30 bp to 20 bp, λ? By how much does the coupon rise if the curve steepens 10 bp?",
        a="\\(\\lambda=300/20=\\)<b>15</b> (the same). A 10 bp steepening → the coupon rises \\(15\\times10=150\\) bp. If the spread difference narrows, λ grows for the same swap rate; if rates are low, λ shrinks."),
    "c17-033": dict(
        q="Weekly application: find the prospectus of a Turkish bank's latest 'principal-protected' or 'BIST30-linked' structured deposit/bond. Write the contractual equation: zero coupon + which option (call, call spread, digital, cliquet)? Roughly check the participation rate and cap against TL rates and ATM vol.",
        a="Open-ended. Check: cushion = 100 − 100/(1+r)^T; participation ≈ cushion / option premium (net of margin). High TL rates enlarge the cushion → high participation or uncapped structures are possible. Take the figures from the current prospectus."),
}
