TITLE = "Caps/floors and swaptions with an application to mortgages"

DIAG_TEXT = {
    "Mortgage (aktif): c al; t2'de erken ödenebilir": "Mortgage (asset): receive c; may be prepaid at t2",
    " ya da ": " or ",
    "4 yıllık ajans notu (pasif): c öde": "4-year agency note (liability): pay c",
    "= Net: erken ödeme olursa c öde, Libor al (forward payer swap)": "= Net: if prepaid, pay c, receive Libor (forward payer swap)",
    "Payer swaption − receiver swaption = forward payer swap": "Payer swaption − receiver swaption = forward payer swap",
    "'deki swap oranı ": " swap rate ",
    "Değer (annuity × fark)": "Value (annuity × difference)",
    "uzun payer swaption (K = κ)": "long payer swaption (K = κ)",
    "kısa receiver swaption (K = κ)": "short receiver swaption (K = κ)",
    "toplam = forward payer swap (s − κ)": "total = forward payer swap (s − κ)",
    "Caplet − floorlet = FRA (her dönem); cap − floor = forward swap": "Caplet − floorlet = FRA (each period); cap − floor = forward swap",
    " ödemesi / ": " payment / ",
    "uzun caplet": "long caplet",
    "kısa floorlet": "short floorlet",
    "toplam = L − κ": "total = L − κ",
    
    "Forward swap oranı ": "Forward swap rate ",
}

EN = {
    "c21-001": dict(
        q="Why are swap and swaption markets among the most liquid in the world? Three sources.",
        a="(1) <b>New issues</b>: a borrower issues a fixed-coupon bond in the currency with the lowest all-in cost; swaps fixed to floating in the same currency (vanilla IRS), floating into the desired currency with a currency swap, and from there back to fixed → one issue = <b>two</b> vanilla IRS + one currency swap. "
          "(2) Institutions' management of <b>balance-sheet interest exposure</b> (borrow floating, lend fixed → IRS). (3) <b>Mortgage</b> activity: prepayment clauses introduce convexity into banks' fixed-income portfolios → hedged with swaptions; swaptions in turn are dynamically hedged with forward swaps → more swap trading. The mortgage market can sometimes dominate the swap/swaption markets."),
    "c21-002": dict(
        q="How do the primary and secondary mortgage markets work? In which two ways do agencies buy mortgages?",
        a="Primary: mortgage banks, S&Ls, commercial banks and credit unions <b>originate</b> loans to home buyers. They group similar loans and sell them to Fannie Mae/Freddie Mac-type <b>agencies</b> (secondary market; also pension funds, insurers, dealers). "
          "Agency: (1) buys mortgages for cash and holds them on its balance sheet; (2) issues <b>MBS</b> in exchange for loan pools → <b>securitization</b>. The agency guarantees principal and interest → credit risk is with the agency.",
        ex="Footnote: agencies have direct access to Treasury borrowing; markets perceive an implicit government guarantee."),
    "c21-003": dict(
        q="What is the chapter's simplified mortgage setup? When does the home buyer refinance?",
        a="A <b>balloon</b> mortgage at t0: only interest is paid, principal N in one lump at maturity (t4); rate \\(c_{t_0}\\), annual payments. No amortization → vanilla IRS can be used. "
          "The home buyer can prepay only at <b>t2</b>: if the mortgage rate \\(c_t\\) falls below a threshold, he pays off the loan and takes a new 2-period mortgage at a lower rate. The bank borrows at Libor and lends at fixed \\(c_{t_0}\\), then sells the mortgage to an agency and earns a servicing fee.",
        ex="In reality payments are monthly and prepayment is possible at any time (random time); the assumption simplifies notation."),
    "c21-004": dict(
        q="Draw: the agency's asset (mortgage) + liability (4-year fixed-coupon note) = ? If prepayment occurs, what position is the agency left with?",
        a="With no prepayment all flows cancel → a <b>flat</b> position. If prepayment occurs at t2, the agency places N in the money market at Libor until t4 (or enters a receiver swap at t2) but keeps paying \\(c_{t_0}\\) on the note → <b>long a fixed payer forward swap at rate \\(c_{t_0}\\)</b>."),
    "c21-005": dict(
        q="Assuming \\(c_t=s_t\\), the agency's final position is equivalent to which contract? Who is long, who is short?",
        a="The agency has <b>sold the counterparty the right to enter a fixed receiver swap</b> at the preset rate \\(c_{t_0}\\): notional N, European, exercise at t2, underlying 2-year swap → a <b>swaption</b>. "
          "The agency is short the option (becomes a fixed payer if exercised), <b>short convexity</b>; the home buyer is long convexity. Exercised if \\(s_{t_2}\\le c_{t_0}\\); premium \\(Sw_{t_0}\\), paid at t0 (in the US as 'points').",
        ex="The home buyer isn't a financial institution and may not exercise this American-style option optimally → pricing is even harder (footnote 3). Spreads between mortgage, swap and agency funding rates are ignored."),
    "c21-006": dict(
        q="In which three ways can the agency hedge its short European swaption position? The Fannie Mae Callable Benchmark example?",
        a="(1) <b>Direct dynamic hedging</b>: compute the swaption's delta, buy delta units of a 2-year forward <b>receiver</b> swap starting at t2 → the remaining position is short convexity = short volatility; loses if vol rises. (2) <b>Issue callable bonds</b>: buy convexity directly from investors. (3) <b>Buy</b> a similar swaption in the market. "
          "Fannie Mae Callable Benchmark Notes: at least \\$500m, at least one issue a month; 5y non-call 2, 5y NC3, 10y NC3, 10y NC5. Agencies' natural demand for volatility was traditionally met by banks; with the program they started to source volatility from <b>institutional investors</b> (a regularity expected to depress volatility).",
        ex="The book's footnote 11: by convention buying a swap means paying fixed; buying a receiver swap = selling a swap."),
    "c21-007": dict(
        q="The model's three fundamental assumptions, and what happens when they are relaxed?",
        a="(1) The home buyer refinances <b>only at t2</b> → a <b>European</b> swaption. In reality possible at t1, t2, t3 → <b>Bermudan</b>; no closed form, advanced techniques needed, the rate smile complicates things. "
          "(2) <b>No credit risk</b> was assumed; the 2007–2008 crisis showed mortgages (especially non-vanilla ones) can carry significant credit risk; 'adding' derivatives to this setup produces crisis-era mortgages. "
          "(3) <b>Balloon</b> mortgage; in reality amortizing over 15–30 years → <b>amortizing swaps</b> instead of vanilla swaps. Transaction costs, fees, maturity/settlement details are minor extensions."),
    "c21-008": dict(
        q="What are the two risks associated with prepayment? The Derivatives Week example?",
        a="(1) On prepayment the agency is left long a payer swap: pays \\(c_{t_0}\\) for the remaining life, but since rates have fallen the current receiver swap rate \\(s_\\tau\\lt c_{t_0}\\) → <b>negative carry</b> \\(s_\\tau-c_{t_0}\\lt0\\) (τ the random prepayment date) → a <b>convexity</b> hedging problem. "
          "(2) <b>When</b> prepayment happens is unknown: the agency estimates the expected maturity and sells fixed-maturity notes → the liability's duration is predictable, the asset's isn't → the <b>Americanness</b> of the options. "
          "Example: as rates rallied, call risk shortened asset duration; Freddie/Fannie bought volatility to hedge convexity; a New Jersey mortgage arbitrage fund announced ~\\$400m of losses. In the other direction <b>extension risk</b>: as yields rise and prepayments fall, asset duration lengthens. Fannie Mae's notional derivatives exposure \\$594.5 billion, Freddie's \\$1.1 trillion."),
    "c21-009": dict(
        q="Why are Bermudan swaptions a major asset class? Which instruments other than prepayment create similar exposure?",
        a="Mortgages are the largest asset class households own directly/indirectly; the total stock is about the size of US Treasury debt; most have prepayment clauses → massive <b>short swaption</b> positions. "
          "<b>Callable and puttable bonds</b> also create contingent, open forward swap positions; they can be fully hedged only with the opposite position in the relevant swaption market."),
    "c21-010": dict(
        q="In what sense is a swaption a generalization of a caplet/floorlet?",
        a="A caplet selects the Libor \\(L_{t_i}\\) of a <b>single</b> period and pays compensation proportional to the difference if it exceeds the cap rate κ. A swaption selects an <b>n-period</b> swap rate: if \\(s_{t_1}\\) at t1 exceeds the strike \\(f_{t_0}=\\kappa\\), a payment proportional to the difference. Both the underlying and the strike are <b>forward swap rates</b> covering several periods. "
          "→ <b>Payer swaption ≈ generalized caplet</b>, <b>receiver swaption ≈ generalized floorlet</b>."),
    "c21-011": dict(
        q="ATM payer swaption (2-period swap at t1, δ = 1): if exercised at t1, the t1 value of the flows? Why can it be seen as 'an option on the swap rate' or 'an option on the swap value'?",
        a="If \\(f_{t_0}\\lt s_{t_1}\\) the holder pays \\(f_{t_0}\\) and receives \\(s_{t_1}\\) (a swap at \\(s_{t_1}\\) is worth zero in the market):"
          "\\[\\left[\\frac{s_{t_1}-f_{t_0}}{1+L_{t_1}}+\\frac{s_{t_1}-f_{t_0}}{(1+L_{t_1})(1+F(t_1,t_2))}\\right]N\\]"
          "\\(L_{t_2}\\) is unknown at t1 but is replaced by \\(F(t_1,t_2)=E^{\\tilde P^{t_3}}_{t_1}[L_{t_2}]\\). Zero if \\(s_{t_1}=f_{t_0}\\) (ATM). Hence: an option on the (forward) swap rate \\(f_{t_0}\\) <b>or</b> an option on the value of the forward swap with strike κ = 0. The premium is paid at t0, no cash changes hands at t1; if \\(s_{t_1}\\lt f_{t_0}\\) a cheaper swap is bought in the market and the option is not exercised."),
    "c21-012": dict(
        q="Write and interpret the contractual equation linking swaptions to forward swaps.",
        a="\\[\\text{Forward payer swap (rate }f_{t_0})=\\text{Payer swaption (strike }\\kappa)-\\text{Receiver swaption (strike }\\kappa)\\]"
          "A forward payer swap starting at t1 and ending at \\(t_{n+1}\\) pays/receives \\(\\{(f_{t_0}-L_{t_i})N\\delta\\}\\) at n settlements whether or not \\(f_{t_0}\\lt s_{t_1}\\). A payer swaption delivers these flows <b>only</b> if \\(f_{t_0}\\lt s_{t_1}\\); to cover the \\(f_{t_0}\\gt s_{t_1}\\) case a (short) receiver swaption is needed. (The swap counterpart of put-call parity in caps/floors.)"),
    "c21-013": dict(
        q="Which working measures can be used in swaption pricing? Why does the book choose the swap measure?",
        a="The forward swap rate \\(f(t_0,t_1,T)\\) is a weighted average of forward rates \\(F(t_0,t_i,t_{i+1})\\) (Chapters 5, 13) → the T-forward measure is one option: the martingale dynamics of all forwards can be obtained and swaptions priced. "
          "Alternative: the <b>swap measure</b> — more convenient for some pricing/risk problems; normalization not by a single asset price but by the value of a <b>stream of payments</b>."),
    "c21-014": dict(
        q="What is an annuity? The t2 value of an annuity starting at t2 and paying \\$1·δ at t3 and t4?",
        a="A contract paying δ dollars every δ units of time (\\(t_i-t_{i-1}=\\delta\\)), for N years. At t2 in state i:"
          "\\[PV^i_{t_2}=\\frac{\\delta}{1+L^i_{t_2}\\delta}+\\frac{\\delta}{(1+L^i_{t_2}\\delta)(1+F(t_2,t_3)^i\\delta)}=\\delta B(t_2,t_3)^i+\\delta B(t_2,t_4)^i\\]"
          "Random (state-dependent) seen from t0. Assumed default-free (in reality there can be significant credit risk, as seen in 2007–2008)."),
    "c21-015": dict(
        q="Set up the state-price matrix equation for the annuity, the forward swap and the European swaption.",
        a="\\[\\begin{bmatrix}B(t_0,t_3)\\delta+B(t_0,t_4)\\delta\\\\0\\\\Sw_{t_0}\\end{bmatrix}=\\begin{bmatrix}\\cdots&PV^i_{t_2}&\\cdots\\\\\\cdots&(f_{t_0}-s^i_{t_2})\\,PV^i_{t_2}&\\cdots\\\\\\cdots&Sw^i_{t_2}&\\cdots\\end{bmatrix}\\begin{bmatrix}\\vdots\\\\Q_i\\\\\\vdots\\end{bmatrix}\\]"
          "No arbitrage → \\(Q_i\\gt0\\). The forward swap is worth zero at the start. In the first m states (where not \\(f_{t_0}\\gt s^i_{t_2}\\)) \\(Sw^i_{t_2}=0\\); in the rest \\(Sw^i_{t_2}=(f_{t_0}-s^i_{t_2})PV^i_{t_2}\\) (\\(s^i_{t_2}\\lt f_{t_0}\\)). The annuity's present value = <b>PV01</b> → with streams of fixed-income flows PV01 takes center stage.",
        ex="The existence of the Q's requires n basis assets; only three rows are written in the matrix (footnote 17)."),
    "c21-016": dict(
        q="Derive the swap measure. Why is it a well-defined probability distribution?",
        a="Divide the first row by its left-hand side:"
          "\\[\\tilde p^s_i=\\frac{PV^i_{t_2}}{B(t_0,t_3)\\delta+B(t_0,t_4)\\delta}\\,Q_i\\]"
          "As long as \\(Q_i\\gt0\\), \\(\\tilde p^s_i\\gt0\\) and \\(\\sum\\tilde p^s_i=1\\) → the <b>swap measure</b>. The normalizer is not a single asset but the value of a payment stream (the annuity)."),
    "c21-017": dict(
        q="Show that the forward swap rate is a martingale under the swap measure.",
        a="Second row: \\(0=\\sum(f_{t_0}-s^i_{t_2})PV^i_{t_2}Q_i\\). Multiply and divide by the annuity's present value, substitute \\(\\tilde p^s_i\\): \\(0=\\sum(f_{t_0}-s^i_{t_2})[B(t_0,t_3)\\delta+B(t_0,t_4)\\delta]\\tilde p^s_i\\) → drop the constant:"
          "\\[f_{t_0}=\\sum s^i_{t_2}\\tilde p^s_i=E^{\\tilde P^s}_{t_0}[s_{t_2}]\\]"
          "Dynamics (assuming a diffusion): \\(df_t=\\sigma f_tdW_t\\), \\(t\\in[t_0,T]\\) → given σ, Monte Carlo paths are easy to generate."),
    "c21-018": dict(
        q="Derive the swaption price with the swap measure. Where does the critical simplification occur?",
        a="\\(Sw_{t_0}=\\sum Sw^i_{t_2}Q_i\\); substitute \\(Q_i=\\frac{[B(t_0,t_3)+B(t_0,t_4)]\\delta}{PV^i_{t_2}}\\tilde p^s_i\\). Since \\(Sw^i_{t_2}=(f-s^i)PV^i_{t_2}\\), <b>the state-dependent annuity values cancel for each i</b>:"
          "\\[Sw_{t_0}=[B(t_0,t_3)+B(t_0,t_4)]\\,E^{\\tilde P^s}_{t_0}\\left[\\max[(f_{t_0}-s_{t_2})\\delta,0]\\right]\\]"
          "The random discount factors come out of the expectation; what remains is an option on a martingale swap rate."),
    "c21-019": dict(
        q="Market convention: how is a European swaption priced with Black's formula? Three steps.",
        a="(1) The forward swap rate is lognormal: \\(df_t=\\mu dt+\\sigma f_tdW_t\\); under the swap measure \\(df_t=\\sigma f_td\\tilde W_t\\). (2) Black: \\(f_{t_0}N(d_1)-\\kappa N(d_2)\\), \\(d_{1,2}=\\frac{\\log(f_{t_0}/\\kappa)\\pm\\frac12\\sigma^2(t_2-t_0)}{\\sigma\\sqrt{t_2-t_0}}\\). (3) Discount with the annuity's present value:"
          "\\[Sw_{t_0}=[B(t_0,t_3)\\delta+B(t_0,t_4)\\delta]\\,[f_{t_0}N(d_1)-\\kappa N(d_2)]\\]"
          "By convention swaptions are priced with Black's formula + discounting by the appropriate annuity.",
        ex="(42) is the payer (call on the swap rate) formula. The payoff in the book's (15)/(36) is max(f − s), i.e., receiver type; the correct Black counterpart for a receiver is annuity × [κN(−d₂) − fN(−d₁)]. With contractual equation (7), payer − receiver = annuity × (f − κ)."),
    "c21-020": dict(
        q="What are the two real-world complications in swaption pricing?",
        a="(1) The market quotes σ directly and the formula gives the dollar value; but most real applications are <b>Bermudan</b> (several set exercise dates; not American) → no closed formula. "
          "(2) <b>Volatility smile</b>: if the swap curve isn't flat, different forward swap rates have different moneyness relative to a single strike → Bermudan pricing becomes even more complex."),
    "c21-021": dict(
        q="What is an MBS (mortgage pass-through)? Typical Fannie Mae MBS features?",
        a="A security that 'passes through' the interest and amortization paid by home buyers to the investor; the underlying is a selected mortgage pool, the investor receives a <b>pro-rata</b> share of cash flows. "
          "Fannie Mae: each pool has a pass-through rate (coupon), paid on the 25th of the month following the initial issue month; <b>lower</b> than the underlying mortgage rate (the difference covers Fannie Mae's and the servicer's fees); loan rates in the pool within 250 bp of each other; sold through dealers, book-entry, paying agent the New York Fed; initially at least \\$1,000 of unpaid principal (declines with amortization)."),
    "c21-022": dict(
        q="What are the five important consequences of the activities of Fannie Mae-type institutions?",
        a="(1) MBS and agency securities are large and <b>liquid</b>; their embedded calls/puts create a large class of <b>convex</b> assets → hedging, arbitrage, pricing issues. "
          "(2) These institutions become giants in derivatives markets → they affect the liquidity and functioning of swap, swaption and rate option markets. (3) <b>Prepayment</b> requires special attention. (4) By bearing credit risk they <b>separate mortgages' credit risk from market risk</b>; 2007–2008 showed this credit risk is hard to estimate. (5) Balance sheet structure and the federal government connection can create market gyrations from time to time."),
    "c21-023": dict(
        q="Decompose a 2-period forward payer swap into caplets and floorlets and write the contractual equation.",
        a="Settlements \\((f_{t_0}-L_{t_1})N\\delta\\), \\((f_{t_0}-L_{t_2})N\\delta\\). Each splits into two contingent flows: if \\(L_{t_1}\\gt f_{t_0}\\) the client receives \\((L_{t_1}-f_{t_0})N\\delta\\) at t2 → <b>long caplet</b> \\(Cl_{t_1}\\) (κ = \\(f_{t_0}\\)); if \\(L_{t_1}\\lt f_{t_0}\\) the client pays \\((f_{t_0}-L_{t_1})N\\delta\\) → <b>short floorlet</b> \\(Fl_{t_1}\\). Same for t3 (\\(L_{t_2}\\)). Cap = \\(\\{Cl_{t_1},Cl_{t_2}\\}\\), Floor = \\(\\{Fl_{t_1},Fl_{t_2}\\}\\):"
          "\\[\\text{Forward payer swap }(f_{t_0}=\\kappa)=\\text{Forward cap }(\\kappa)-\\text{Forward floor }(\\kappa)\\]"
          "Caps, floors and swaps are closely related. (For teaching the book uses <b>forward</b> caps/floors rather than spot ones starting immediately.)"),
    "c21-024": dict(
        q="Derive the caplet pricing convention: which measure, which dynamics, which formula?",
        a="Market assumption: \\(dF(t,t_1)=\\sigma F(t,t_1)dW_t\\) (constant percentage vol, martingale). Discounting with the bond maturing on the caplet's <b>settlement</b> date (t2) (not the option expiry t1):"
          "\\[Cl^{t_1}_{t_0}=B(t_0,t_2)E^{\\tilde P^{t_2}}_{t_0}[\\max(L_{t_1}-\\kappa,0)N\\delta]\\]"
          "\\(F(t_0,t_1)=E^{\\tilde P^{t_2}}_{t_0}[L_{t_1}]\\), zero drift → Black: \\(Cl^{t_1}_{t_0}=B(t_0,t_2)[F(t_0,t_1)N(h_1)-\\kappa N(h_2)]\\delta N\\), \\(h_{1,2}=\\frac{\\log(F/\\kappa)\\pm\\frac12\\sigma^2(t_1-t_0)}{\\sigma\\sqrt{t_1-t_0}}\\). κ = \\(f_{t_0}\\) → ATM cap.",
        ex="N(.) is a probability, the trailing N is the notional (footnote 21)."),
    "c21-025": dict(
        q="The second caplet and the cap price. What subtlety is there?",
        a="The second caplet under \\(\\tilde P^{t_3}\\), underlying \\(F(t_0,t_2)\\): \\(Cl^{t_2}_{t_0}=B(t_0,t_3)[F(t_0,t_2)N(g_1)-\\kappa N(g_2)]\\delta N\\), the g's with \\(t_2-t_0\\). Cap = sum of caplets:"
          "\\[Cap_{t_0}=B(t_0,t_2)[F(t_0,t_1)N(h_1)-\\kappa N(h_2)]+B(t_0,t_3)[F(t_0,t_2)N(g_1)-\\kappa N(g_2)]\\]"
          "(N, δ = 1.) Subtlety: the <b>same</b> constant percentage volatility is applied to two caplets with different lives (\\([t_0,t_1]\\) vs \\([t_0,t_2]\\)) and different moneyness despite the same strike.",
        ex="\\(L_{t_2}\\) is not a martingale under \\(\\tilde P^{t_2}\\); its drift won't be zero (footnote 22)."),
    "c21-026": dict(
        q="Summarize the four critical steps of the cap/floor pricing convention.",
        a="(1) For each caplet, normalize with the discount bond maturing on <b>that caplet's settlement date</b> → the forward measure specific to that caplet. (2) Under this measure the forward Libor is a martingale → an SDE with <b>zero drift</b>. (3) The percentage volatility is constant and the same for <b>all</b> caplets. (4) Proper forward measures make it possible to compute the expectations of random discount factors and caplet payoffs <b>separately</b>; Black prices are added using liquid discount bond prices."),
    "c21-027": dict(
        q="Why is the smile critical in cap/floor pricing and MTM?",
        a="A cap is a basket of caplets written on different forward rates \\(F(t_0,t_i)\\); if the curve isn't flat the forwards differ but there is one strike:"
          "\\[\\frac{F(t_0,t_1)}{\\kappa}\\ne\\frac{F(t_0,t_2)}{\\kappa}\\ne\\dots\\ne\\frac{F(t_0,t_n)}{\\kappa}\\]"
          "→ each caplet has a different moneyness. With a smile, if sold separately each would get a different vol; but a cap uses <b>one</b> vol. Implications: (1) the cap vol is some weighted average of caplet vols with different moneyness; (2) even if realized and ATM vols stay the same, a curve move changes the caplets' moneyness and, through the smile, the vol to be used → marking cap/floor books to market becomes delicate."),
    "c21-028": dict(
        q="Exercise (Derivatives Week 2001): what were Lehman and CSFB recommending on swaption volatility, and why? The link to agencies' callable issuance?",
        a="CSFB: <b>buy long-dated swaption straddles</b> (long vol) before the Fed meeting: as rates fall mortgage servicers will hedge refinancing risk with swaptions; the vol supply agencies provide through callable note issuance is shrinking (high vol and lower bank demand). 5y×5y swaption premium ~570 bp (peak 670, ~700 in 1994–95). "
          "Lehman: <b>relative value</b> — sell short-dated vol (option to enter a 10y swap in 1 year), buy long-dated vol (10y swap in 5 years), with ATM straddles, a play on the slope of the vol curve (historically too inverted); short-dated vol falls more once the Fed's plans are clear. "
          "Agency: issues callable bonds → an <b>option buyer</b> (investors are option writers); to hedge, the agency must be a swaption seller. Risk difference: CSFB's position is naked long vol (post-Fed short-vol declines can drag long vol down), Lehman's is a spread on the slope of the vol curve."),
    "c21-029": dict(
        q="Case — Danish mortgage bonds (IFR 1998): what did arbitrageurs do, and is it true arbitrage?",
        a="A DKr900 billion market (7 private issuers). Foreign banks/hedge funds bought long-dated Danish mortgage bonds and bought <b>Bermudan receiver swaptions</b> (DKK or closely correlated DEM) to cancel prepayment risk → pure rate and credit exposure; those going further also <b>paid fixed in a swap</b> to remove rate risk → Libor + spread and a locked-in profit (subject to credit risk). "
          "Not true arbitrage: (1) pricing long-dated Bermudan swaptions is sensitive to the tilt and shape of the curve, not captured by one-factor models; (2) the size of prepayment depends on household behavior (some never refinance, seasonal and regional effects) → statistical modeling of non-rate factors; US desks 'blew up' on wrong assumptions. Denmark was considering restricting 30-year issuance → less liquidity and arbitrage.",
        ex="Reading 2: money market funds enhance yield by selling Libor volatility through <b>corridor</b> structures (coupon contingent on two Libors staying in a band); a tight band ~200 bp extra, a wide one ~50 bp. A <b>balance-protected swap</b> guarantees the coupons but leaves duration risk if prepayment increases."),
    "c21-030": dict(
        q="Compress Chapter 21 into two contractual equations and one pricing formula.",
        a="Forward payer swap = payer swaption − receiver swaption = cap − floor; mortgage + fixed-coupon funding = short receiver swaption. "
          "Formula: \\(Sw_{t_0}=A_{t_0}\\,E^{\\tilde P^s}[\\max(\\cdot,0)]\\), \\(A_{t_0}=\\sum B(t_0,t_i)\\delta\\) → Black × annuity. "
          "Sentence: <b>The prepayment right puts the holder of a fixed-funded mortgage short a swaption; normalizing by the annuity makes the forward swap rate a martingale and swaption = annuity × Black; the smile and the Bermudan structure spoil this clean picture.</b>"),
    "c21-031": dict(
        q="Variation: \\(f_{t_0}\\) = 5%, κ = 5%, σ = 20%, expiry 1 year, annuity = 1.8 (2 periods). ATM payer and receiver swaption prices? Why equal?",
        a="ATM: \\(d_1=\\frac12\\sigma\\sqrt T=0.1\\), \\(d_2=-0.1\\); \\(N(0.1)-N(-0.1)\\approx0.0797\\) → payer \\(=1.8\\times0.05\\times0.0797\\approx\\)<b>0.00717</b> (~72 bp × notional for N = 1). The receiver is the same: by the contractual equation payer − receiver = annuity × (f − κ) = 0. ATM the two are equal."),
    "c21-032": dict(
        q="Weekly application: with a cash flow diagram, set up the position of a Turkish bank financing a fixed-rate mortgage with deposits (or short-term funding). Which option does the customer's prepayment right make the bank sell? How does the current prepayment penalty rule limit this option's value?",
        a="Open-ended. The bank is long fixed (the loan) + short floating (deposits) → rate risk; also prepayment = the customer's long receiver swaption → the bank is short convexity. The prepayment penalty shifts the option's strike (rates must fall further to refinance). Verify the penalty rates and conditions from current regulation (consumer credit/housing finance rules); don't guess."),
    "c21-033": dict(
        q="Weekly application: price a 1-year cap (quarterly caplets) indexed to TLREF or a TL floating rate with Black's formula: take forwards from the TL OIS/swap curve, volatility as an assumption. Write each caplet's moneyness; discuss the effect of using a single vol.",
        a="Open-ended. Steps: forwards \\(F_i\\) and discount \\(B(t_0,t_{i+1})\\) → each caplet \\(B\\,[F N(h_1)-\\kappa N(h_2)]\\delta N\\) → sum. On an inverted/steep curve the caplets' moneyness differs markedly → sensitivity to the smile. If there's no quote, state the vol assumption explicitly."),
}
