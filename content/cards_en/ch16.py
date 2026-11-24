TITLE = "Credit markets: CDS engineering"

DIAG_TEXT = {
    "CDS (koruma satıcısı): c al; temerrütte N öde, tahvili teslim al": "CDS (protection seller): receive c; on default pay N, take delivery of the bond",
    "temerrüt: ": "default: ",
    "(+teslim alınan tahvil)": "(+bond delivered)",
    "Riskli par tahvil (R = 0; t3'te temerrüt olursa son akış 0)": "Defaultable par bond (R = 0; if default at t3 the last flow is 0)",
    "+100(1+Co) ya da 0": "+100(1+Co) or 0",
    "Alıcı faiz swapı: s al, Libor öde": "Receiver IRS: receive s, pay Libor",
    "Temerrütsüz mevduat (FRN)": "Default-free deposit (FRN)",
    "CDS sat: c = Co − s al; temerrütte (1+Co)100 öde": "Sell CDS: receive c = Co − s; on default pay (1+Co)100",
    "TRS (koruma satıcısı = varlığı fonlayarak almış gibi)": "TRS (protection seller = as if it bought the asset with funding)",
}

EN = {
    "c16-001": dict(
        q="In which two respects did credit derivatives revolutionize financial engineering?",
        a="(1) Liquid credit derivatives made it possible to separate, price and trade credit risk, the <b>last major component</b> of financial instruments → synthetics can be built for almost every instrument; default correlation can also be priced and traded. "
          "(2) Credit markets were built after knowledge of options, swaps, CMS and swaptions had settled → most new innovations are in credit and structured credit. The traditional approach instead estimates credit curves ad hoc and tries to model spread dynamics.",
        ex="The book: without credit derivatives, synthetics for non-AAA instruments are possible but flawed (spread modeling). Principle: pricing, hedging and risk management should rely as much as possible on liquid, traded prices."),
    "c16-002": dict(
        q="Credit terminology: reference name, reference asset, credit event (hard/soft), protection buyer/seller, recovery value, credit index, tranche.",
        a="<b>Reference name</b>: the issuer of the debt on which default insurance is bought/sold. <b>Reference asset</b>: the instrument through which credit risk is traded (basis risk is broadly defined: a credit trader can hedge with a bond of the same name). "
          "<b>Credit event</b>: discrete events such as default/downgrade; <b>hard</b> (bankruptcy) vs <b>soft</b> (restructuring). <b>Protection buyer</b> buys the CDS, pays periodically; the <b>seller</b> sells. <b>Recovery</b>: what is recovered on default (rarely zero; Moody's/S&P tables). "
          "<b>Credit index</b>: the arithmetic average of CDS rates of a pool of names (iTraxx: Europe/Asia, CDX: US; the most liquid part). <b>Tranche</b>: e.g., in 100 names the first 0–3% of default risk (first 3 defaults) is sold to another investor, 3–6%, etc."),
    "c16-003": dict(
        q="What are the three categories of credit derivatives and the two types of credit risk? The three features of new default products?",
        a="Categories: (1) products tied to credit events (CDS), (2) credit <b>index</b> products (e.g., an iTraxx option), (3) structured credit and index tranches. "
          "Risk types: <b>credit deterioration</b> (spread widening) and <b>default risk</b> (correlated but separate). Letters of credit, banker's acceptances and guarantees transfer only default risk. "
          "New features: (1) the payment depends on an <b>event</b>, not a price (like insurance), (2) the <b>recovery</b> value problem (in the chapter a fixed, known R), (3) <b>settlement</b> is complex: with physical delivery the seller becomes the owner of the bond and can take legal action; with cash settlement no one can pursue the borrower → the industry prefers physical delivery.",
        ex="Index forwards don't trade; Eurex's attempt was not used by the large European banks."),
    "c16-004": dict(
        q="Draw the CDS cash flows from the protection seller's view. The deliverable basket and CTD?",
        a="The seller receives \\(c^j_{t_0}\\delta N\\) (the CDS rate, set at t0) at each \\(t_i\\); if there is no default until T, no other payment. If name j defaults in \\([t_0,T]\\), the seller pays N and the buyer delivers eligible debt instruments with par value N. "
          "The deliverables come from a <b>deliverable basket</b> specified in the contract at t0; on default one of them usually becomes the <b>cheapest-to-deliver</b> and everyone wants to deliver it."),
    "c16-005": dict(
        q="What are the assumptions of decomposing the defaultable bond and the 'add-and-subtract' trick?",
        a="A 3-year defaultable bond sold at par, option-free, with an annual \\(Co_{t_0}\\) coupon. Assumptions: recovery is a known constant R; default only on settlement dates (R = 0 in the chart). "
          "Trick: in the default state <b>add and subtract</b> \\((1+Co)N\\) at the \\(t_i\\) (the flows are unchanged). The positive pieces separate out default-free coupons and a default-free 100; the negative \\((1+Co)100\\) default flow remains.",
        ex="The par assumption is for convenience; discount/premium bonds require important (mostly technical) adjustments."),
    "c16-006": dict(
        q="How do you turn the default-free coupons into a liquid swap? Relative to what is the credit spread defined?",
        a="Add Libor payments to the coupons → resembles a receiver swap. But the swap rate is smaller than the par bond coupon (the bond can default, the swap carries only counterparty risk):"
          "\\[s_{t_0}\\le Co_{t_0},\\quad c_{t_0}=Co_{t_0}-s_{t_0}\\]"
          "Subtract \\(c_{t_0}\\) from the coupons → \\(Co-c=s\\): a true interest rate swap. \\(c_{t_0}\\): the credit spread <b>over the swap rate</b> (not over Treasuries; it emerges naturally from the cash flow decomposition).",
        ex="AAA credits have sub-Libor funding costs."),
    "c16-007": dict(
        q="Decompose the defaultable bond into three liquid instruments and write the contractual equation.",
        a="The counterpart of the Libor flows + the initial/final 100 → a <b>default-free money-market deposit</b> (FRN, tenor δ, rolled at Libor). The \\(c_{t_0}\\)'s deducted from the coupons are added to the remaining default flow → a <b>CDS sale</b>: receive \\(c\\) until default, pay \\((1+Co)100\\) on default."
          "\\[\\text{Defaultable bond}=\\text{Receiver swap}+\\text{Default-free deposit}+\\text{CDS (sold)}\\]"
          "The vertical sum gives the original bond flows; the CDS falls out of the decomposition <b>naturally</b> (one reason for its popularity).",
        ex="Net payment on default \\((1+Co)100-c\\cdot100\\)."),
    "c16-008": dict(
        q="How does a market maker who sold a CDS hedge its position? Derive the synthetic from (4).",
        a="From (4): \\[\\text{Sell CDS}=\\text{Defaultable bond (long)}-\\text{Receiver swap}-\\text{Deposit}=\\text{Buy bond}+\\text{Payer swap}+\\text{borrow 100}\\]"
          "To offset the sold CDS, the <b>opposite</b> of the right-hand side: <b>short</b> the defaultable bond, <b>deposit</b> the 100 received in a default-free deposit, enter a <b>receiver swap</b>. This package and the sold CDS cancel; the market maker earns the bid-ask.",
        ex="The book's (6) writes the right side as 'short the bond + payer swap + lend'; the signs don't match (5). The hedge in the book's text (short, deposit, receiver swap) is the same as the correct derivation above."),
    "c16-009": dict(
        q="What is a negative basis trade? Why is the basis normally positive, and when does it turn negative?",
        a="Buy a par-yield bond + buy CDS protection on the same bond → no default risk; it makes sense if \\(s_{t_0}+c_{t_0}\\lt Co_{t_0}\\) (c: CDS premium) → <b>negative basis</b> (perfect arbitrage). "
          "Normally the CDS premium is slightly above the bond spread (positive basis): going short via CDS is easier than via the bond; the CTD option. "
          "Turning negative: in January 2006 \\$60 billion+ of IG issuance widened bond spreads, while synthetic CDOs (dealers selling protection) tightened CDS spreads. LBOs: the target's bonds fall and yields jump but the CDS moves less (an LBO doesn't necessarily raise default probability)."),
    "c16-010": dict(
        q="When is 'par yield − swap rate' enough to extract the CDS equivalent from a bond yield? If not, two methods?",
        a="Only when all simplifying assumptions hold and the bond trades at <b>par</b> (easy to set up an asset swap and separate the spread; day-count adjustments aside). If not at par: (1) <b>asset swap spread</b>, (2) <b>Z-spread</b>. This question is critical in arbitrage between cash and synthetic (is the cash bond rich relative to CDS?)."),
    "c16-011": dict(
        q="Compute the asset swap spread step by step and interpret the upfront.",
        a="A position equivalent to selling protection: buy the defaultable bond + a payer IRS (par swap; the bond may be at a discount/premium). "
          "Zero-coupon swap curve: \\((1+s^i\\delta)^i=\\prod(1+f_j\\delta)\\), \\(B(t_0,t_i)=1/(1+s^i\\delta)^i\\), annuity \\(A=\\sum B(t_0,t_i)\\delta\\). Risk-free price \\(\\tilde P=\\sum\\frac{Co}{(1+s^i\\delta)^i}\\) (including principal)."
          "\\[\\tilde P_{t_0}-P_{t_0}=\\tilde a_{t_0}\\sum B(t_0,t_i)\\delta\\]"
          "With the par swap \\(100=\\sum Bs\\delta+B_n100\\): \\(\\tilde P-(P-100)=(s+\\tilde a)\\sum B\\delta+B_n100\\); \\(upf=P-100\\) (negative at a discount). The par swap rate must be raised by \\(\\tilde a\\) for default risk. Risk-free discount factors.",
        ex="In an asset swap the IRS and the bond are on separate tickets; on default the swap must be closed separately → it may be in profit/loss, an additional exposure."),
    "c16-012": dict(
        q="What is the Z-spread? Its difference from the asset swap spread, and why does the market prefer the asset swap?",
        a="\\[P_{t_0}=\\sum_i\\frac{cf_i}{(1+(s^i_{t_0}+z_{t_0})\\delta)^i}\\]"
          "The z that shifts the zero-coupon swap curve <b>in parallel</b> so that the PV equals the market price → <b>risky</b> discount factors (the whole risky curve). The asset swap discounts with risk-free zero-coupon swap rates and measures relative to a single-maturity swap rate. "
          "The Z-spread is more appropriate for risky discounting, but the market quotes credit spreads relative to the <b>par swap</b> rate (par swaps are much more liquid than zero-coupon swaps) → the asset swap."),
    "c16-013": dict(
        q="Why does the CDS contractual equation remain 'theoretical' in practice? Five reasons.",
        a="(1) There may be no bond issued at that maturity (e.g., 3 years). (2) Bonds of similar maturity may be illiquid, especially in volatile periods. (3) Corporate bonds and CDS have different <b>tax</b> treatment. "
          "(4) Deliverable basket → the CDS has a <b>delivery option</b> not in the equation. (5) The money-market account in the synthetic is not risk-free: the deposit-taking institution has default risk (in principle removable by buying CDS on that institution)."),
    "c16-014": dict(
        q="Restructuring clauses: No R, Mod R, Mod Mod R. Why is their effect on the CDS spread large?",
        a="Credit events are normally <b>failure to pay</b> and <b>bankruptcy</b>; most single-name CDS also count restructuring. <b>No R</b>: restructuring is not an event (HY CDS, US CDX indices). <b>Mod R</b>: in a restructuring the delivered bond may mature at most 30 months after the event (with exceptions). <b>Mod Mod R</b>: 30–60 month maturities may be delivered. "
          "The CDS spread with restructuring is higher: in bankruptcy the price differences among deliverable bonds are small, in a restructuring they can differ greatly by maturity → the buyer's CTD option is very valuable."),
    "c16-015": dict(
        q="Why is \\(Co-s\\lt c\\) observed in practice? Why does a client buy CDS instead of shorting the bond + receiver swap?",
        a="(1) Buying CDS protection is <b>easy</b>; shorting the bond requires repo, is MTM'd and costly. (2) Short selling carries <b>short squeeze</b> risk. (3) Finding the bond is hard when protection is needed suddenly. (4) The CDS rate contains a <b>delivery option</b> premium. "
          "As default probability grows, dealers widen prices/stop trading; the market switches from trading default to trading <b>recovery</b>: an implied <b>upfront</b> (UPF) is quoted instead of a spread."),
    "c16-016": dict(
        q="Model default time with an exponential distribution. The relation between intensity λ and the annual default probability?",
        a="\\(f(\\tau)=\\lambda e^{-\\lambda\\tau}\\) (waiting time distribution); the larger λ, the earlier the default. \\(f(\\tau_{t_0})\\Delta\\cong\\lambda\\Delta\\). "
          "\\[P(\\tau\\lt T)=1-e^{-\\lambda T}\\approx\\lambda T,\\quad P(\\tau\\le1)\\cong\\lambda\\]"
          "Time-dependent: \\(\\text{Prob}(d_t=1)\\cong p_t\\Delta\\), \\(\\text{Prob}(\\tau\\lt t)=1-e^{-\\int_0^tp_sds}\\). The market trades <b>annual</b> default probabilities assumed constant across maturities; in the contract \\(p_{t_0}\\cong\\lambda_{t_0}\\).",
        ex="The book's (23) writes \\(1-e^{\\lambda\\tau}\\); the sign should be negative: \\(1-e^{-\\lambda\\tau}\\cong\\lambda\\tau\\)."),
    "c16-017": dict(
        q="Initial value of a 3-year CDS: PV of premiums with no default, PV of accrued premium and PV of the default payment. The balance equation?",
        a="\\(PV_{ND}=\\sum B(t_0,t_i)(1-p)^i\\delta_ic\\,N\\). Accrued premium on default (default on average mid-period → ½): \\(PV_{AP}=\\frac12\\sum B(t_0,t_{i-1}+\\tfrac12\\delta_i)(1-p)^{i-1}p\\,\\delta_ic\\,N\\). "
          "Default payment: \\(PV_D=\\sum B(t_0,t_{i-1}+\\tfrac12\\delta_i)(1-p)^{i-1}p(1-R)N\\). With risk-adjusted probabilities, expected payments = expected receipts:"
          "\\[PV_{ND}+PV_{AP}=PV_D\\]",
        ex="The book's (31) writes B(t0,t2) in the third term (should be t3), (34) is missing p in the last term; the AP sign in (35) is inconsistent. (36) is the correct general form."),
    "c16-018": dict(
        q="What are the risky annuity \\(\\tilde A\\) and the risky DV01? Why are they not exactly equal?",
        a="\\[\\tilde A=\\sum B(t_0,t_i)(1-p)^i\\delta_i+\\tfrac12\\sum B(t_0,t_{i-1}+\\tfrac12\\delta_i)(1-p)^{i-1}p\\,\\delta_i\\]"
          "(\\$1 at each \\(t_i\\), stops at default, with a pro-rated premium for that period). <b>Risky DV01</b>: the change in CDS value when c rises 1 bp. Traders often treat \\(\\tilde A\\) as the DV01, but because \\((1-R)p=c\\), p changes when c changes (\\(dp=dc/(1-R)\\)) → \\(\\tilde A\\) changes through two channels, DV01 is a nonlinear function of c → <b>convexity</b>; they diverge in a volatile spread environment.",
        ex="The DV01 quote treats dc = 1 as if 1 bp; in reality .0001, traders multiply by 10,000 to avoid decimals."),
    "c16-019": dict(
        q="Three ways to unwind a CDS position and the practical 'haircut' problem?",
        a="(1) An offsetting CDS or an opposite position in the underlying (most common). (2) Terminate the contract, pay/receive the PV of the remaining flows — on default the flows end early, the PV must account for this (risky annuity/DV01). (3) <b>Assign</b> the contract to another dealer. "
          "In practice: if the CDS is very profitable (ITM), it's hard to find a counterparty to pay a large upfront when the same position can be set up without one → one must accept less than the theoretical PV (haircut)."),
    "c16-020": dict(
        q="Example: 3-year ABC protection bought at 122 bp (\\$100M); 3 days later the spread is 140 bp. Annual profit flow, p (R = 40%) and PV with risky discount factors .92/.86/.79?",
        a="With no default, annually \\((140-122)/10{,}000\\times100M=\\$180{,}000\\). Paths {180,180,180}, {180,180}, {180} (default only at year-end; payments on default roughly cancel with the same CTD). "
          "\\(p=\\frac{142}{10{,}000(1-.4)}\\approx.023\\). Survival-weighted: \\(\\sum\\tilde B_i(1-p)^i\\times180k=(.899+.821+.737)\\times180k\\approx\\$442\\)k. Risky discounting and probabilities are needed because default changes the timing of flows.",
        ex="The book uses 142 instead of 140 in (42), and the formula in (46) sums path probabilities (1−p)³, (1−p)², (1−p) (their sum exceeds 1), giving 89.9. With consistent path probabilities (1−p)³, (1−p)²p, (1−p)p the expected PV ≈ \\$442k (same as the survival-weighted computation)."),
    "c16-021": dict(
        q="Credit curve strategies: the Hutchison Whampoa flattener and the iTraxx butterfly examples.",
        a="<b>Flattener</b> (bond-basis): buy the cheap long-end Hutch 2027 bond (asset swap spread 131 bp), buy 5-year CDS protection (49 bp) → spread 82 bp; target 65 bp, exit at 90. Protection at the short end hedges against bad news; since there's no repo liquidity, CDS instead of selling the short bond; the asset swap avoids fixed-rate risk at the short end. "
          "<b>Butterfly</b>: if synthetic CDOs focus on 7 years, 5s-7s is steep and 7s-10s flat. Buy 5y protection (EUR28.43, 36 bp) + buy 10y (EUR21.57, 58.5 bp), sell 7y (46.75 bp) → duration and default neutral, positive carry and slide.",
        ex="Check: 28.43 + 21.57 = 50 (the 7y sale notional); carry ≈ −28.43×36 − 21.57×58.5 + 50×46.75 ≈ +52 (EUR×bp, positive)."),
    "c16-022": dict(
        q="What is a digital CDS, and its advantages?",
        a="A CDS with a <b>fixed recovery</b>. Low cost, sharper focus on credit risk, transparency; unaffected by the difficulties of the post-default auction process; eliminates random recovery. CDS/synthetic CDO recoveries can be more volatile than corporate bond defaults → a digital CDS is immune to this basis risk."),
    "c16-023": dict(
        q="What are the three problems of credit index options? Why does maturity bring correlation to the fore in credit options?",
        a="(1) The credit sector is heavily affected by monetary policy, a long credit cycle → <b>long-dated</b> options are needed. (2) Most corporate bonds are illiquid. (3) The main problem is the index <b>roll</b>: indices change every 6 months → a long option on an unstable benchmark can't be priced; traders stay at the shortest maturities and maturities tied to roll dates (whereas arbitraging structured credit needs 5-year options). "
          "A long-dated credit option increasingly becomes a <b>correlation</b> product (how much do names move together?), a short-dated one a volatility product.",
        ex="A proxy for long-dated options: a range accrual accruing a coupon by the number of days the index stays within [Lmin, Lmax]; the range is reset at each roll."),
    "c16-024": dict(
        q="How is a forward start CDO built? When does it become popular?",
        a="A leveraged position on distant future credit spreads (e.g., 2010–2015): <b>sell</b> 10-year CDS + <b>buy</b> 5-year CDS = selling 5-year protection starting in 5 years. Bespoke on iTraxx/CDX; the most common reference is the mezzanine (3–6%) tranche. Positive carry → popular when the iTraxx curve is steep."),
    "c16-025": dict(
        q="What is a CMDS (constant maturity default swap)? Its uses and biggest practical obstacle?",
        a="Constant maturity (e.g., 5 years); the future spreads \\(c_{t+i}\\) of 5-year CDS starting at t, t+1, …, t+5; the CMDS pays these <b>floating</b> spreads → the default-risky version of CMS. Selling protection today while benefiting from future spread widening; reducing MTM volatility caused by IAS 39 (CM-CDOs); curve positions (if steepening is expected, buy protection on a CMDS referencing 10y CDS, sell on one referencing 3y). "
          "Obstacle: <b>fixings</b> — far more information than for rates (many names, the whole curve?); ~18 dealers are standardizing index fixings with Creditex and Markit; coupon frequency and T+1/T+2 documentation issues."),
    "c16-026": dict(
        q="What is a leveraged super senior (LSS) note? The \\$1 billion portfolio, 12–30% tranche, leverage 10, 8 bp example.",
        a="Super senior spreads are very tight (7–9 bp) → little demand; banks sold the mezzanine and kept senior and equity on balance sheet. LSS: N is raised from the investor, λN (λ > 1) is invested in super senior → λ times the return; a <b>trigger</b> tied to the tranche's <b>market value</b>: if hit, the issuer unwinds the position and returns the MTM value (limits the risk of loss > investment). "
          "Example: thickness \\$180M; leverage 10 → \\$18M issued, 180M notional; trigger e.g., 70% of 18M — if MTM falls to 12, 12 is returned instead of 18. The risk is more in spread- and correlation-driven MTM than in default (most trades use an average spread trigger instead of correlation). For the dealer, a way to <b>buy</b> senior protection.",
        ex="The book writes that the note pays Libor + 100; 8 bp × 10 leverage = 80 bp, the difference may be structure-specific."),
    "c16-027": dict(
        q="What is an equity default swap (EDS)? Compare it with a CDS and a deep OTM put.",
        a="An 'equity event' occurs when the stock price falls below a barrier H typically 30–40% below. Even if distant, a stock hitting a barrier is <b>more likely</b> than a credit event (a stock can collapse without bankruptcy). EDS CDOs struggle to be rated above A (crash scenario stress tests). "
          "Very similar to a deep OTM put (strike = barrier, cash payment); the main difference is that the EDS maturity can be much longer."),
    "c16-028": dict(
        q="How does a total return swap (TRS) differ from a CDS? Write the funded position equivalence.",
        a="A CDS trades only <b>default</b>. A TRS trades default, credit deterioration and market risk <b>together</b>: the protection seller pays every loss of value in the asset (including default) + pays Libor + spread; the protection buyer pays the value increase and the coupon. "
          "Equivalent: an A− rated participant buys \\(S_t\\) with a Libor loan (spread \\(d_{t_0}\\)); net at \\(t_{i+1}\\)"
          "\\[(\\Delta S_{t_{i+1}}+c)-(L_{t_i}+d_{t_0})S_{t_0}\\Delta\\]"
          "With a TRS it enters the same position without doing this trade → the <b>protection seller</b> (as if it bought the asset with funding). Banks may prefer this to a loan; a TRS is a funding tool.",
        ex="In the diagram the directions follow the book's definition: protection seller = the side long the asset (receives the return, pays funding)."),
    "c16-029": dict(
        q="Argentina 2001 example: how was CDS priced hours before default?",
        a="The 1-year mid rose to 4,000 bp (highest trade 2,350 bp); very wide bid/offer. Traders started from the Argentine FRBs' close at 63.5 (Libor + 3,060 bp asset swap equivalent) and added a 30–40% basis for the theoretical risk of writing a default swap (over the year the basis in Latin American sovereigns was ~10% of the total spread). \\$1 billion+ of protection reportedly traded; payout terms disputed depending on the form of the restructuring. 'An art, not a science.'"),
    "c16-030": dict(
        q="Compress Chapter 16 into one contractual equation and two pricing relations.",
        a="Defaultable bond = receiver swap + default-free deposit + CDS sale; \\(c\\approx Co-s\\) (at par) and \\(c\\approx(1-R)p\\). "
          "Sentence: <b>A CDS is the pure default leg left after removing interest and funding from a defaultable bond; in practice the basis (tax, CTD, repo, liquidity, restructuring) and risky annuity convexity break the theoretical equality.</b>"),
    "c16-031": dict(
        q="Variation: CDS 200 bp, recovery 40% → annual risk-neutral default probability? If recovery were 20%? Default probability over 5 years (constant intensity)?",
        a="\\(p=c/(1-R)=.02/.6\\approx\\)<b>3.33%</b>; R = 20% → \\(.02/.8=\\)<b>2.5%</b>. 5 years: \\(1-e^{-5p}\\approx1-e^{-.167}\\approx\\)<b>15.4%</b> (R = 40%). Same spread, lower recovery → lower probability."),
    "c16-032": dict(
        q="Weekly application: take Turkey's 5-year CDS and the yield of a Turkey USD Eurobond of similar maturity. Compare bond yield − USD swap rate with the CDS: is the basis positive or negative? If the bond is far from par, compute the asset swap spread.",
        a="Open-ended. Negative basis: buy the bond + buy CDS (default-risk-hedged carry), but check repo, counterparty, CTD and restructuring terms (sovereign CDS generally include restructuring). Note the data with source and date."),
}
