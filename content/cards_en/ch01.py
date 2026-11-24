TITLE = "Introduction: the zero instrument, synthetics, volatility"

DIAG_TEXT = {
    "Forward Libor kredisi (finansın 'sıfır'ı)": "Forward Libor loan (the 'zero' of finance)",
    "kesikli = t0'da bilinmiyor": "dashed = unknown at t0",
    "Risksiz par tahvili forward almak": "Buying a default-free par bond forward",
    "Tahvil (forward, par)": "Bond (forward, par)",
    "Forward Libor kredisi ('sıfır')": "Forward Libor loan ('zero')",
    "Faiz swapı: sabit al, değişken öde": "Interest rate swap: receive fixed, pay floating",
    "Hisseyi forward almak": "Buying the stock forward",
    "Forward Libor kredisi": "Forward Libor loan",
    "Hisse (equity) swapı": "Equity swap",
    "kazanç $\\Delta S>0$ ise al": "receive gain if $\\Delta S>0$",
    "(+ zarar varsa öde)": "(+ pay any loss)",
    "Temerrüt riskli par tahvil (geri kazanım = 0)": "Defaultable par bond (recovery = 0)",
    "temerrüt yoksa": "if no default",
    "temerrütte t2'de 0": "0 at t2 on default",
    "+ Forward Libor kredisi  + faiz swapı (sabit s öde, L al)": "+ Forward Libor loan + IRS (pay fixed s, receive L)",
    "L ayakları birbirini götürür": "the L legs cancel",
    "CDS satıcısı (koruma satan)": "CDS seller (protection seller)",
    "prim": "premium",
    "−100 sadece temerrütte": "−100 only on default",
    "(a) Yurtiçinde yen borçlan": "(a) Borrow yen domestically",
    "(b) Yen'i spot sat, dolar al": "(b) Sell yen spot, buy dollars",
    "(c) Forward: yen al, dolar öde": "(c) Forward: buy yen, pay dollars",
    "+yen (borcu kapatır)": "+yen (repays the loan)",
    "(d) Toplam = sentetik USD kredisi": "(d) Sum = synthetic USD loan",
}

EN = {
    "c01-001": dict(
        q="According to Neftci, which instrument plays the role in finance that the number <b>zero</b> plays in algebra?",
        a="<b>The forward Libor loan:</b> agreed at t<sub>0</sub>; 100 is borrowed at t<sub>1</sub> at the rate \\(L_{t_1}\\) fixed on that day; "
          "principal plus interest are repaid at t<sub>2</sub>. Assumed to carry no default risk."),
    "c01-002": dict(
        q="Draw on blank paper: the cash flows of a forward Libor loan contracted at t<sub>0</sub>, starting at t<sub>1</sub> and maturing at t<sub>2</sub>."),
    "c01-003": dict(
        q="Write the t<sub>1</sub> value of the forward Libor loan and show why you do not need to know \\(L_{t_1}\\).",
        a="\\[PV_{t_1}=\\frac{L_{t_1}\\delta 100}{1+L_{t_1}\\delta}+\\frac{100}{1+L_{t_1}\\delta}=\\frac{(1+L_{t_1}\\delta)100}{1+L_{t_1}\\delta}=100\\]"
          "The unknown term cancels in numerator and denominator. The 100 received at t<sub>1</sub> equals the value of the flows to be paid (100) → net value 0.",
        ex="The correct discount rate is \\(L_{t_1}\\) itself; no need to plug in a forward rate."),
    "c01-004": dict(
        q="Why is the value of the forward Libor loan <b>always zero</b> over \\(t\\in[t_0,t_1]\\), whatever the interest rate expectations? What does this mean for risk?",
        a="Because its t<sub>1</sub> value equals 100 in every state and is exactly offset by the 100 received at t<sub>1</sub>. "
          "Its price volatility is identically zero → adding it to or removing it from any position does not change that position's market risk."),
    "c01-005": dict(
        q="What does \\(\\delta\\) measure? What is its value for a 3-month loan under 30/360?",
        a="The fraction of a year covered by the interest period. 360-day year, 30-day months → 3 months: \\(\\delta=90/360=1/4\\)."),
    "c01-006": dict(
        q="Write the pricing equation for a par bond with coupon \\(r_{t_0}\\) maturing at t<sub>2</sub>.",
        a="\\[100=\\frac{r_{t_0}\\delta 100}{1+r_{t_0}\\delta}+\\frac{100}{1+r_{t_0}\\delta}\\]"
          "The buyer pays 100 at t<sub>0</sub> for these flows; the equality holds because the bond is at par."),
    "c01-007": dict(
        q="According to Neftci, what are the <b>four</b> drawbacks of buying a bond outright (cash)?",
        a="<ol><li><b>Funding / cash management:</b> cash is needed; on a short sale the proceeds must be managed.</li>"
          "<li><b>Registered security:</b> the buyer may want to remain anonymous.</li>"
          "<li><b>Balance sheet:</b> assets and liabilities grow → regulatory effects (e.g., extra capital).</li>"
          "<li><b>Credit risk:</b> funding is a loan, and the counterparty demands a default premium.</li></ol>",
        ex="If a Treasury security is posted as collateral, the credit-risk component largely disappears (footnote 4)."),
    "c01-008": dict(
        q="Contractual equation: forward par bond + forward Libor loan = ?",
        a="<b>Interest rate swap (IRS):</b> receive fixed \\(r_{t_0}\\), pay floating \\(L_{t_1}\\). "
          "The ±100s at t<sub>1</sub> and the principals at t<sub>2</sub> cancel; only the interest differential remains."),
    "c01-009": dict(
        q="Which drawbacks disappear when you use a (receive-fixed) interest rate swap instead of the bond, and what stays the same?",
        a="No upfront cash, no registered security is bought, no balance-sheet effect. "
          "But the market risk is <b>exactly the same</b>, because what was added is the 'zero'."),
    "c01-010": dict(
        q="Contractual equation: buying the stock forward + forward Libor loan = ?",
        a="<b>Equity swap:</b> receive the stock's gain; pay Libor + any loss on the stock. Market risk is the same as the stock's. "
          "If \\(S_t\\) is a commodity price, the same logic gives a <b>commodity swap</b>."),
    "c01-011": dict(
        q="Besides the drawbacks already seen for bonds, what two obstacles arise when buying a stock outright?",
        a="(1) The buyer may not be allowed to own that stock (e.g., Chinese A-shares traded in Shanghai can only be bought by specific foreign institutions). "
          "(2) Regulations restrict highly leveraged stock purchases. "
          "Registered trading and tax effects come on top."),
    "c01-012": dict(
        q="What must hold for the commodity for the commodity-swap derivation to be identical to the equity swap?",
        a="It must have no other return, no storage cost and no <b>convenience yield</b> (equivalent to a non-dividend-paying stock). "
          "Otherwise the swap structure changes somewhat (Chapter 3)."),
    "c01-013": dict(
        q="Contractual equation: defaultable par bond + forward Libor loan + (pay fixed / receive Libor) interest rate swap = ?",
        a="<b>Credit default swap (CDS), protection seller:</b> receives a known periodic premium \\(c_{t_0}-s_{t_0}\\); "
          "pays 100 on default. The swap replaces the unknown \\(L_{t_i}\\)'s with the known \\(s_{t_0}\\)."),
    "c01-014": dict(
        q="In the simplified framework, what is the CDS spread equal to, and why is it positive?",
        a="\\[cds_{t_0}=c_{t_0}-s_{t_0}\\]"
          "The defaultable bond's coupon \\(c_{t_0}\\) contains a default risk premium (\\(r_{t_0}<c_{t_0}\\)); the default-free side has no such premium.",
        ex="In reality the relationship between the CDS and \\(c-s\\) is more complex (footnote 9)."),
    "c01-015": dict(
        q="Besides the drawbacks of a default-free bond, what two drawbacks arise when buying a defaultable bond outright?",
        a="(1) <b>Liquidity:</b> many corporate bonds never trade in the secondary market. "
          "(2) <b>Capital charge:</b> carried on the balance sheet, it requires extra regulatory capital."),
    "c01-016": dict(
        q="First conclusion of Section 1.4: what are the advantages of using swaps instead of cash trades? How is the reverse engineering done?",
        a="Swaps are more efficient, cheaper and more liquid; they have better regulatory and tax effects; they can be bought and sold. "
          "<b>In reverse:</b> swap + Libor deposit → you recover the bond / stock / commodity."),
    "c01-017": dict(
        q="The Japanese bank problem: why can't the bank obtain a 3-month USD loan in the Euromarket?",
        a="Counterparties do not open enough <b>credit lines</b>; they are unwilling to lend USD."),
    "c01-018": dict(
        q="With which three trades does the Japanese bank build the USD loan <b>synthetically</b>? Why does the sum give a USD loan?",
        a="(a) Borrow yen domestically → (b) sell the yen spot and buy USD 100 → (c) buy forward the yen needed for the yen loan plus interest (pay USD). "
          "Summed vertically, the yen at t<sub>0</sub> are equal and opposite; the yen at maturity also cancel because the forward amount is chosen that way. "
          "What remains is +USD 100 and −USD 100(1+Lδ)."),
    "c01-019": dict(
        q="How does the Euromarket bank's credit risk differ in the synthetic USD loan versus the actual loan?",
        a="The actual loan carries USD 100 principal risk (capital must be set aside). In the synthetic, the risk is only the "
          "<b>counterparty risk</b> on the forward; there is no principal and it is limited. If the Japanese bank fails, the burden falls on the domestic banking system."),
    "c01-020": dict(
        q="Besides credit risk, what other four differences/consequences separate the actual USD loan from the synthetic?",
        a="<ol><li><b>Onshore/offshore:</b> the Eurodollar loan is offshore; the yen loan is under domestic supervision and may get central bank support in distress.</li>"
          "<li><b>Pricing:</b> identical cash flows must have identical values (credit risk aside); if not, sell the expensive and buy the cheap → synthetics are used in pricing.</li>"
          "<li><b>Hedging:</b> each can hedge the other.</li>"
          "<li><b>Law:</b> different markets and contracts → legal/regulatory differences can be large.</li></ol>"),
    "c01-021": dict(
        q="What is a wash sale? Why doesn't it work to sell the losing asset Z and buy it back the next day?",
        a="The tax authority calls a sell-and-buy-back done only to 'wash' the year's gains a <b>wash sale</b> and disallows the loss deduction. "
          "These and the <b>straddle</b> rules block strategies that defer taxes to the next year."),
    "c01-022": dict(
        q="Contractual equation (with options): short ATM call + long ATM put (same strike, same expiry) = ?",
        a="<b>A synthetic short stock (Z) position.</b> Combined with the second Z bought, the market risk is zero."),
    "c01-023": dict(
        q="Tax example: Z was bought at 100 and is now at 50. How is the \\$50 loss realized without selling Z the ordinary way? Why does timing matter?",
        a="On November 26 buy a second Z at 50; sell a call and buy a put, both struck at 50 and expiring December 30. If Z rises the call is exercised → the first Z (cost 100) is delivered at 50. "
          "If it falls the put is exercised → the first Z is sold at 50. Either way the 50 loss is realized and the second Z stays in the portfolio. "
          "In the US, wash-sale rules apply if the same/similar asset is bought and sold within 31 days; here more than 31 days separate the two trades.",
        ex="OTC options fit this timing more easily because the expiry date is flexible (footnote 13). This is engineering, not tax advice."),
    "c01-024": dict(
        q="What are the three conclusions of the tax strategy?",
        a="(1) Riskless and costless apart from commissions; no market risk, but there may be counterparty/operational risk. "
          "(2) The solution again was to build a <b>synthetic</b>. (3) The legal and regulatory framework determines the strategy."),
    "c01-025": dict(
        q="What are Neftci's four 'rules of the game' to remember throughout the book?",
        a="<ol><li>The point of view is the <b>manufacturer's</b> (trader/broker/dealer); investors, funds, insurers and governments are always the <b>client</b>, on the other side.</li>"
          "<li>Every instrument has <b>two prices</b> (bid/ask); the law of one price does not apply to the market maker.</li>"
          "<li>The market participant <b>has no money</b>: every purchase must be funded and every sale's cash placed → instruments with zero initial value are preferred (they are also more liquid).</li>"
          "<li><b>Regulators, professional bodies and the law</b> matter far more than for investors; many strategies exist only because of them.</li></ol>"),
    "c01-026": dict(
        q="Why does a market professional prefer instruments with zero initial value?",
        a="Because they have no money; a zero-value instrument <b>needs no funding</b>, is more practical and is usually more <b>liquid</b> "
          "(apart from bid-ask spreads and commissions)."),
    "c01-027": dict(
        q="Which two instruments, written on the same risk, are needed at the same time to trade volatility?",
        a="One <b>linear</b> (e.g., a forward, payoff with constant slope), the other <b>convex</b> \\(C(F_t)\\): differentiable, smooth, and turning into "
          "a piecewise-linear line as expiry approaches (like an option price curve)."),
    "c01-028": dict(
        q="Explain step by step the algorithm that converts volatility into cash.",
        a="1) At t<sub>0</sub> buy 1 unit of \\(C(F)\\) (needs cash, \\(C>0\\)). "
          "2) Sell forwards equal to the tangent slope \\(D_0\\) (no cash needed). "
          "3) As F moves, recompute the slope: if the slope rose, sell \\(D_i-D_{i-1}\\) more; if it fell, buy that much back. "
          "4) Keep rebalancing as F oscillates."),
    "c01-029": dict(
        q="When F oscillates \\(F^0\\to F^1\\to F^0\\) (\\(F^0<F^1\\)), what is the gain from one oscillation and why is it positive?",
        a="\\[\\text{gain}=(D_1-D_0)(F^1-F^0)\\]"
          "At \\(F^1\\) an extra \\(D_1-D_0\\) units are sold and bought back at \\(F^0\\). By convexity \\(D_0<D_1\\) and \\(F^0<F^1\\) → the product is positive."),
    "c01-030": dict(
        q="What does the gain of a delta-hedged convex position depend on? Does the direction of the price matter?",
        a="The larger the oscillations and slope changes, the larger the gain; the gain is <b>proportional to realized volatility</b>. "
          "It is earned whether the price goes up or down. These gains can be packaged and sold → options and volatility swaps."),
    "c01-031": dict(
        q="Which <b>three</b> core financial engineering methods does Chapter 1 introduce?",
        a="(1) <b>Swap engineering:</b> add the 'zero' (forward Libor loan) to a position to turn it into a swap. "
          "(2) <b>Synthetics / replication:</b> build the same cash flows with different instruments (synthetic USD loan, synthetic short). "
          "(3) <b>Volatility trading:</b> trade a linear instrument against a convex one and convert oscillations into cash."),
    "c01-032": dict(
        q="Compress Section 1.1 into one sentence: how do you turn a bond, a stock, a commodity or a defaultable bond into a swap?",
        a="Add the forward Libor loan, whose value is always zero, to the position; the market risk stays the same, the principals cancel, and what remains is "
          "'receive the asset's return, pay Libor' (if needed, convert Libor to fixed with an interest rate swap → CDS)."),
    "c01-033": dict(
        q="Variation: if you <b>short the bond forward</b> and add a forward Libor <b>deposit</b>, what do you get?",
        a="A pay-fixed, receive-Libor interest rate swap (payer swap). The book also notes that swaps can be sold and that swap + Libor deposit "
          "recovers the underlying asset."),
    "c01-034": dict(
        q="Variation: a Turkish bank cannot obtain USD but can easily borrow in TL. Build the Japanese bank's solution in TL.",
        a="Borrow TL → sell the TL spot and buy USD → buy forward the TL needed for the TL loan plus interest at maturity (pay USD). "
          "Sum = synthetic USD loan. The counterparty's only risk is the counterparty risk on the forward.",
        ex="This is the book's logic adapted to TL; market details (tenor, quoting, liquidity) must be checked separately."),
    "c01-035": dict(
        q="Weekly application: the 1998 Japanese banks case. Why were Western banks willing to hold the yen left over from spot-forward trades at a loss (at negative rates)?",
        a="Holding yen in a nostro account required regulatory capital, and credit lines to Japanese banks were full; so they got rid of the yen at any cost. "
          "Demand was so strong that they earned 7–10 basis points on the spot-forward trade, which more than covered the loss of holding negative-yield paper.",
        ex="Exercise: show this balance with a formula (case question 5). Hint: forward points = interest differential."),
    "c01-036": dict(
        q="Weekly application: simulate Neftci's volatility algorithm on paper with 3 oscillations, using an option (convex) and a future (linear) traded on VİOP. Check the gain with \\((D_1-D_0)(F^1-F^0)\\).",
        a="Open-ended. Check: at each oscillation sell the slope difference at the high price and buy it back at the low price; the gain should be positive and grow with the size of the oscillation. "
          "The time decay (theta) in the option premium is the price paid for this gain (Chapter 8)."),
}
