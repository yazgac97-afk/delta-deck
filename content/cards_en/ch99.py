TITLE = "Forcing and interleaved questions"

DIAG_TEXT = {}

EN = {
    "c99-001": dict(
        q="What is the book's 'zero', and how does it generate almost every swap? Show with three examples.",
        a="The zero: the forward Libor loan whose value is always zero (\\(\\frac{(1+L\\delta)100}{1+L\\delta}=100\\)). Added to an asset, the risk stays the same while the cash flow/balance sheet/tax features change. "
          "(1) Par bond + Libor loan = <b>interest rate swap</b> (Ch. 1, 5). (2) Equity investment + Libor loan = <b>equity swap</b> (5). (3) Defaultable bond + Libor loan + payer IRS = <b>CDS</b> (5, 16). Common rule: fund the asset at Libor, the principals cancel, what remains is 'receive the asset's return, pay Libor'."),
    "c99-002": dict(
        q="Write seven of the book's most important contractual equations from memory.",
        a="(1) Forward = spot + funding (repo) (Ch. 3, 6). (2) Payer swap = short par bond + long FRN (5). (3) Defaultable bond = receiver swap + default-free deposit + CDS sale (16). "
          "(4) Long call − long put = long forward (10). (5) Vanilla = knock-in + knock-out (10). (6) Forward payer swap = payer swaption − receiver swaption = cap − floor (21). (7) Risky convertible = receiver swap + FRN + CDS sale + n calls (22)."),
    "c99-003": dict(
        q="Compare the book's three kinds of replication: static, dynamic, via state prices. When does each fail?",
        a="<b>Static</b> (Ch. 5–6, 10): constant weights, cash flow diagram + contractual equation; fails if the components have no liquid market or the target is highly nonlinear. "
          "<b>Dynamic</b> (7–8): weights change over time, self-financing; spoiled by transaction costs, jumps, volatility changes and model risk. "
          "<b>State prices / martingales</b> (11–12): Q's from liquid options → any payoff; weakens in incomplete markets (stochastic vol, jumps) and at illiquid strikes. The essence of all: <b>arbitrage-free price = cost of the replicating portfolio</b>."),
    "c99-004": dict(
        q="In what guises does volatility appear in the book? For each, answer 'who is long gamma/vol'.",
        a="(1) Delta-hedged option: the buyer is long gamma, pays theta (8). (2) Long-dated bond/receiver swap: convexity = long vol (9). (3) Variance swap: the buyer is long realized variance (14). (4) Smile: the OTM put seller is short tail vol (15). "
          "(5) Buyer of a range accrual/callable note: a vol seller (17). (6) Napoleon seller: volatility gamma cost (17). (7) Delta-hedged long correlation tranche position: long gamma, short iGamma (19). (8) CPPI: long-option-like, short jumps in a gap (20). (9) Mortgage holder: short swaption = short vol (21)."),
    "c99-005": dict(
        q="Which numéraire/measure for which product? Match four measures with products.",
        a="<b>Risk-neutral (savings account)</b>: equity and FX options, Monte Carlo, quantos (domestic/foreign) (Ch. 11–12). <b>T-forward (B(t,T))</b>: caplets, FRAs, payoffs tied to a single forward; forward Libor is a martingale under its own measure (13, 21). "
          "<b>Terminal forward</b>: products depending nonlinearly on several forwards (CMS, in-arrears) — with drift corrections (13). <b>Swap (annuity) measure</b>: swaptions; the forward swap rate is a martingale, price = annuity × Black (21). Rule: choose the numéraire matching the payment's date and structure so that the relevant rate is driftless."),
    "c99-006": dict(
        q="List the book's convexity adjustments: the difference between which two prices, its sign and cause?",
        a="(1) <b>Futures vs forward</b> (ED): the futures rate is above the forward; daily MTM and correlation with rates (Ch. 4, 9, 13). (2) <b>Libor-in-arrears</b>: the in-arrears rate is above vanilla; the term \\(\\delta F^2e^{\\sigma^2\\tau}\\), depending on caplet vol (9, 13). "
          "(3) <b>CMS</b>: the CMS rate is above the forward swap rate (upward-sloping curve); the swap rate isn't the period's natural rate (13, 17). (4) <b>Quanto</b>: drift \\(r^*-\\rho\\sigma_x\\sigma_s\\); if ρ > 0 the quanto forward is lower (9, 12). Common cause: payment at a date/currency different from the rate's 'natural' numéraire."),
    "c99-007": dict(
        q="Where is correlation priced in the book, and who is long correlation in each case?",
        a="(1) Quanto: correlation between FX and the foreign asset; with ρ > 0 the quanto buyer buys cheap (9, 12). (2) Altiplano: the investor is long correlation (17). (3) CMS spread note: correlation between two CMS rates is an open risk (17). "
          "(4) CDO equity tranche protection seller: long correlation; super senior protection seller: short (18, 19). (5) Long-dated credit index options increasingly become correlation products (16). May 2005: the correlation collapse hit long correlation positions on both legs (19)."),
    "c99-008": dict(
        q="Tell the credit chain from start to finish: CDS → index → tranche → correlation → convertible.",
        a="CDS: the default leg left after removing interest and funding from a defaultable bond, \\(c\\approx(1-R)p\\) (Ch. 5, 16). Index: a DV01-weighted unfunded CDO of the names (18). Tranche: slices of the same loss distribution, \\(\\min(\\max(L-a,0),d-a)\\) (18). "
          "Correlation: implied ρ from tranche prices with the one-factor copula; equity and senior move in opposite directions (19). Convertible: an implicit CDS + equity call inside a risky bond; to isolate the call, buy CDS protection (22)."),
    "c99-009": dict(
        q="Interleaving: build the same 'long USD/TRY' exposure in three different ways and write the differences in cash, credit and convexity.",
        a="(1) <b>FX forward</b>: \\(f=e\\frac{1+r_{TRY}\\delta}{1+r_{USD}\\delta}\\); no upfront cash, counterparty risk, linear (Ch. 3). (2) <b>Buy spot + borrow TL/deposit USD</b> (or an FX swap): the same payoff, uses balance sheet and funding (3, 5). "
          "(3) <b>Synthetic with options</b>: buy a USD call + sell a USD put with the same strike and expiry = forward (put-call parity) (10). The linear payoff is the same; the differences are liquidity, margin, tax and the smile's effect on component prices."),
    "c99-010": dict(
        q="Interleaving: build a single chain linking the mortgage prepayment right, callable bonds, Bermudan swaptions and negative convexity.",
        a="Prepayment right = the home buyer's long (American/Bermudan) receiver swaption → the mortgage holder is short a swaption, <b>negative convexity</b> (Ch. 9, 21). To hedge, the agency buys convexity: buys swaptions or issues <b>callable bonds</b> (buys options from investors) (21). "
          "On the investor side, a callable note = <b>selling</b> a Bermudan swaption for yield enhancement (17). The same option changes hands from one end of the chain to the other; market volatility is shaped by these flows."),
    "c99-011": dict(
        q="Where is Black's formula used in the book, and with what common recipe?",
        a="Recipe: (1) make the underlying rate/price a <b>martingale</b> under the appropriate numéraire, (2) assume lognormal, (3) apply Black, (4) multiply by the numéraire's present value. "
          "Examples: option on futures \\(e^{-rT}[FN(d_1)-KN(d_2)]\\) (Ch. 8); caplet \\(B(t_0,t_{i+1})[FN(h_1)-\\kappa N(h_2)]\\delta N\\) (21); swaption annuity × \\([fN(d_1)-\\kappa N(d_2)]\\) (21); forward-start/cliquet with forward vol (17). The smile and the Bermudan structure are the two main factors breaking this recipe."),
    "c99-012": dict(
        q="Take the book's four 'arbitrage' examples and write the risk that truly remains in each.",
        a="(1) <b>Singapore repo-asset swap</b> (Ch. 6): Sibor − repo spread tightening, swap spread risk, credit mismatch. (2) <b>Conversion/reversal</b> (10): pin risk, inability to trade simultaneously, costs. "
          "(3) <b>Negative basis</b> (16): repo, counterparty, CTD, restructuring, MTM. (4) <b>Danish mortgages + Bermudan swaptions</b> (21): Bermudan model risk, household prepayment behavior, credit. Common lesson: the market's 'arb' is not academic arbitrage."),
    "c99-013": dict(
        q="Which results in the book do price jumps break?",
        a="(1) BS and delta hedging: the continuous rebalancing assumption collapses, model risk (Ch. 7–8). (2) Stop-loss hedging and the smile: jump risk puts a higher vol on OTM puts (15). "
          "(3) Pin and barriers: delta jumps discontinuously, hedging costs explode (10). (4) CPPI: a jump pushes the cushion negative → <b>gap risk</b>, limits λ (20). (5) Credit: 'jump to default' (18). Lesson: the 'guarantees' of continuous-time formulas are not guarantees in a world with jumps."),
    "c99-014": dict(
        q="Why does liquidity keep coming back in the book? Four examples.",
        a="Replication needs liquid components. (1) In dynamic replication, bid-ask and liquidity changes are an unknown extra risk (Ch. 7). (2) Moving between swaps/FRAs/bonds, the liquid maturity zones differ (13). "
          "(3) The CDS contractual equation stays 'theoretical' because of illiquid bonds (16). (4) In CPPI an illiquid underlying both hampers exit and makes hedging gap risk with options impossible (20). The book's principle: pricing and hedging should rest as much as possible on liquid, traded prices."),
    "c99-015": dict(
        q="What is the five-step 'Neftci routine' to apply whenever you meet a new product?",
        a="(1) Draw the <b>cash flow diagram</b> (who, when, known/random). (2) <b>Decompose</b> the flows into known building blocks (zero coupons, FRNs, swaps, FRAs, options, CDS) → a <b>contractual equation</b>. (3) Check whether the right-hand side items are <b>liquid</b>; if not, dynamic replication/a model. "
          "(4) Choose the appropriate <b>numéraire/measure</b> and price; add convexity and correlation adjustments. (5) Write <b>who uses it and why</b> (funding, hedging, tax, regulation, a view) and the remaining risks (smile, jumps, liquidity, credit)."),
    "c99-016": dict(
        q="Turkey application (whole book): pick a Turkish financial product you saw in the last month (structured deposit, Eurobond, VİOP option, repo, TLREF swap, VDMK) and apply the five-step Neftci routine from start to finish.",
        a="Open-ended. Checklist: diagram, contractual equation, liquidity of the components in the TL market (VİOP, TLREF OIS, DİBS, repo), numéraire and price, user and purpose, remaining risks. Note every data point with its source and date; don't rely on guesses."),
    "c99-017": dict(
        q="Compress the whole book into one sentence.",
        a="<b>Every financial instrument is a static or dynamic sum of liquid building blocks (zero coupons, the Libor 'zero', swaps, options, CDS); the arbitrage-free price is the cost of this sum, under the right numéraire rates become martingales, and the real risks that remain are volatility, correlation, jumps, liquidity and credit.</b>"),
    "c99-018": dict(
        q="Interleaving: in which products in the book did 'yield enhancement by selling volatility' appear? In what scenario does each blow up?",
        a="(1) Call overwriting (10): gains capped in a sharp rally. (2) Short strangle (10): unlimited loss in large moves. (3) Range accrual / corridor (17, 21): the coupon disappears when the rate leaves the band. (4) Callable note (17): called when rates fall, reinvestment risk. "
          "(5) Reverse convertible (22): physical shares instead of principal when the stock collapses. (6) Funding with volatility (15): gamma payments when realized vol exceeds implied. Common point: the high coupon = the premium of the option sold."),
}
