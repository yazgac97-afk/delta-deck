TITLE = "Repo market strategies"

DIAG_TEXT = {
    "Repo (dealer gözünden): menkul ver, nakit al": "Repo (dealer's view): give security, receive cash",
    "Reverse repo: nakit ver, menkul ödünç al": "Reverse repo: give cash, borrow security",
    "−menkul (teminat)": "−security (collateral)",
    "−nakit − repo faizi": "−cash − repo interest",
    "+menkul geri": "+security back",
    "+nakit + repo faizi": "+cash + repo interest",
    "−menkul iade": "−return security",
    "+menkul": "+security",
    "+nakit": "+cash",
    "−nakit": "−cash",
    "bugün": "today",
    "vade": "maturity",
    "SGD devlet tahvili al (%3.58)": "Buy SGD government bond (3.58%)",
    "Swap: %3.715 öde, Sibor al": "Swap: pay 3.715%, receive Sibor",
    "Tahvili repoya ver (R0 = %2.05, sonra yenile)": "Repo the bond out (R0 = 2.05%, then roll)",
    "Net: Sibor − repo − 13.5 bp (ilk yıl +12.5 bp)": "Net: Sibor − repo − 13.5 bp (first year +12.5 bp)",
    "t'de T+U−t vadeli tahvil al": "Buy a (T+U−t)-maturity bond at t",
    "−fiyat": "−price",
    "tahvil akışları": "bond cash flows",
    "Tahvili T'ye kadar repoya ver": "Repo the bond out until T",
    "−nakit(1+Rδ)": "−cash(1+Rδ)",
    "U yıllık tahvilin T'de forward alımı": "Forward purchase at T of a U-year bond",
}

EN = {
    "c06-001": dict(
        q="In which two basic respects does a repo differ from a swap? When does a swap fail to help but a repo works?",
        a="In a swap cash use is minimal and <b>ownership</b> of the underlying does not change. In a repo both cash and (temporary) <b>ownership</b> change hands. "
          "If you really need cash or possession of a security but don't want to give/take ownership permanently, a swap won't help but a repo will: "
          "'buying without really buying, selling without really selling'."),
    "c06-002": dict(
        q="Define repo and reverse repo.",
        a="<b>Repo:</b> the repo dealer sells a security to a counterparty and <b>simultaneously</b> commits to buy it back at a prearranged price and date; the sale and repurchase are on the same ticket. The dealer first gives the security and receives cash. "
          "<b>Reverse repo:</b> the opposite; the dealer first buys the security and simultaneously sells it back at a future date."),
    "c06-003": dict(
        q="For an investor who wants to buy a bond with short-term funding, why is a repo cheaper than a bank loan? How does the sequence of operations change?",
        a="A bank loan is <b>unsecured</b> → high rate. A repo is backed by collateral → low rate and low transaction cost, everything on one ticket. "
          "Classic: find funds → pay → receive the security. With a repo: <b>buy the bond → repo it out immediately → obtain the funds → pay for the bond</b>."),
    "c06-004": dict(
        q="How is short selling done through the repo market? What is earned in practice?",
        a="Give cash, borrow the bond (and sell it) → at maturity return the bond, receive cash + interest back. While the bond is borrowed you earn the <b>repo rate</b>; equivalent to holding a short-term bill position. The bond was not bought but 'rented'."),
    "c06-005": dict(
        q="In repo terminology, what determines 'lender' and 'borrower'? From whose viewpoint?",
        a="From the <b>repo dealer's</b> viewpoint and with respect to the <b>security</b> changing hands (not the cash). The dealer who gives the security and receives cash is the 'lender' (lent the security, raised cash). "
          "If the same trade is initiated by a client and the dealer borrows the security, it is a reverse repo."),
    "c06-006": dict(
        q="What is the difference between special repo and general collateral (GC)? Which has the lower repo rate, and why?",
        a="<b>Special:</b> a specific security is named (e.g., the CTD bond, in demand in the market). <b>GC:</b> any security of a similar risk class may be delivered (e.g., any Treasury). "
          "The special is expensive → to borrow it you accept lending your cash at a <b>lower repo rate</b>. The GC rate is called 'the repo rate'; specials are markedly lower."),
    "c06-007": dict(
        q="Repo quotes are 4.5–4.6. The 100 worth of bonds you hold goes special the next day, with 1-week repo at 2.5%. How do you earn extra return?",
        a="Repo the bond out for 1 week against 100, paying only 2.5% on the cash; immediately lend this 100 via reverse repo against GC at 4.5% → earn ~2% annualized. "
          "This is the return to owning something that is special.",
        ex="If special and GC data are mixed in research, the data look strange and misleading; ~20% of repo trades are specials."),
    "c06-008": dict(
        q="Why do bonds systematically go special? (two reasons) What is the paradox?",
        a="(1) Being the <b>cheapest-to-deliver (CTD)</b> in the bond futures; shorts want that bond. (2) <b>On-the-run</b> issues are more liquid and in demand for hedging and positioning (e.g., the benchmarks used in 2-5-10 year butterfly trades). "
          "Paradox: the more liquid the bond, the more expensive it is to borrow."),
    "c06-009": dict(
        q="What are the four advantages of repo transactions?",
        a="(1) <b>Double protection</b> when lending cash: the repo dealer's high credit rating + collateral. (2) Special repo is a unique way to enhance yield. "
          "(3) Short selling and efficient funding → market efficiency. (4) Low transaction and funding costs, time efficiency in strategies and structured products."),
    "c06-010": dict(
        q="Draw: classic repo and reverse repo flows (cash + security).",
        a="Repo: today give security/receive cash; at maturity pay cash + interest, take the security back. Reverse: the exact opposite."),
    "c06-011": dict(
        q="Classic repo: EUR 50m, 7 days, 4.05%, collateral 6¾% 4/2003 Bund (nominal 47.407m). End amount and interest? Why is the nominal less than 50m?",
        a="\\(50m+50m\\times0.0405\\times7/360=\\)<b>EUR 50,039,375</b>; interest 39,375. Value date: trade + 2 days. "
          "The nominal is below 50m because the computation uses the <b>dirty price</b> (accrued interest added)."),
    "c06-012": dict(
        q="How does a sell/buy-back differ from a classic repo? Where is the interest hidden?",
        a="The result (interest earned) is the same; the difference is <b>legal</b>, hence credit risk. In the undocumented version there are two separate contracts (spot sale + forward repurchase); in the documented version one contract but two separate trades. "
          "The interest is in the difference between the purchase and sale prices: in the example start 101.971 + 3.05625 accrued = 105.02725; end 101.922459 + 3.1875 = 105.109959 → interest again 39,375. "
          "No MtM (easy to book), low legal cost when undocumented, but no <b>right of offset</b> on default → higher credit risk."),
    "c06-013": dict(
        q="How does securities lending differ from a repo? How is it quoted?",
        a="The lender doesn't need cash but wants a return → lends the security for a <b>fee</b>; the collateral need not be cash, it can be other securities or even a letter of credit. "
          "Euroclear/Cedel can automatically lend to a member who cannot deliver (prevents failure to deliver). A <b>fee</b> is quoted instead of a repo rate: e.g., GBP 10m, 2 weeks, 50 bp → \\(50bp\\times14/360\\times10m\\); collateral ≥ the loan value (10.62m)."),
    "c06-014": dict(
        q="What are the three repo types by how the collateral is held? The advantage of triparty?",
        a="<b>Delivery repo:</b> the security is delivered physically or by book entry to the counterparty. <b>Hold-in-custody:</b> the seller keeps the security on the buyer's behalf (transfer impossible or not worth it). "
          "<b>Triparty:</b> a third party (custodian) holds the collateral for the buyer; if both have accounts at the same custodian, only an inter-account transfer → cheap; the custodian also handles DVP and collateral MtM."),
    "c06-015": dict(
        q="What is a matched-book repo dealer? How does it make money?",
        a="It continuously quotes bid/ask repo rates for GC and specials, always ready to borrow and lend securities → the books 'match'. "
          "Profit: the bid-ask spread + one-directional market positions it takes when it sees fit (the book need not be perfectly matched)."),
    "c06-016": dict(
        q="In a repo, who has ownership and who has the risk? Who gets the coupon? What happens if the collateral value falls?",
        a="The borrower of the security has <b>temporary ownership</b> and can sell it (used for short selling); what is returned need only be 'equivalent', not the same. "
          "But <b>risk and return stay with the original owner</b>: coupons in the period pass to the original owner (<b>manufactured dividend</b>). If the collateral value falls, the cash lender asks for more collateral; if it rises, some is returned."),
    "c06-017": dict(
        q="What is a haircut? How does a dealer earn while a client borrows with a 2% haircut?",
        a="Similar to initial margin in futures: if the security is worth 100, the cash lender pays only 98. "
          "While the client faces a 2% haircut, if the dealer re-repos the same security with a <b>zero haircut</b>, it earns the 2 as a funding advantage."),
    "c06-018": dict(
        q="What does the book say about the standard repo agreement, collateral substitution, ownership on default and settlement types?",
        a="Standard in the US/UK: the <b>PSA/ISMA global repo agreement</b>. The security provider may <b>substitute</b> the collateral with another security if it wishes. "
          "In a classic repo legal title passes to the buyer → on default the security automatically belongs to the buyer, no proof of ownership needed. Settlement is DVP; three types: <b>cash</b> (same day), <b>regular</b> (next business day), <b>skip</b> (2 business days)."),
    "c06-019": dict(
        q="What repo collateral exists besides government bonds? Why did repo add extra credit risk in the 2007 crisis?",
        a="MBS/ABS (hedge funds carry them with repo funding), emerging market repo, equity repo. "
          "Crisis: vehicles set up by banks funded themselves by repoing AAA-rated CDO senior tranches. The repo is <b>senior</b> even to the senior tranche: if additional collateral isn't posted on a margin call, the repo dealer has first claim on the collateral."),
    "c06-020": dict(
        q="What are the four technical difficulties of equity repos?",
        a="(1) Heterogeneous events such as dividends, rights issues, mergers/acquisitions (coupons are easy, these are hard). (2) Finding a single \\$100m bond is easy; with equities a portfolio must be built → designing a liquid contract is hard. "
          "(3) No standard equity repo agreement (in the UK an equity annex to the standard repo agreement). (4) High volatility → more frequent MtM."),
    "c06-021": dict(
        q="Singapore trade: buy the 10-year SGD bond at 3.58%, fund it in repo at 2.05%, in a swap pay 3.715%/receive Sibor (2.31). What are the net flow and the expectation?",
        a="Bond + swap: receive Sibor − 13.5 bp (3.58 − 3.715). Repo funding: −2.05. Net first year: 2.31 − 2.05 − 0.135 = <b>+12.5 bp</b> (Sibor − repo = 26 bp). "
          "Afterwards: a long position in a forward floating-rate note receiving <b>Sibor − repo − 13.5 bp</b> → for profit need \\(S_{t_i}\\gt R_{t_i}+13.5\\) bp. Gains if the repo-Sibor spread widens."),
    "c06-022": dict(
        q="What are the risks of the Singapore 'arb' position? (three risks)",
        a="(1) Loss if the future Sibor − repo spread narrows below 13.5 bp (6-month Sibor is longer-dated so usually positive on an upward-sloping curve, but not guaranteed). "
          "(2) <b>Swap spread risk:</b> if \\(S_t\\) is fixed and the bond yield \\(C_t\\) rises (swap spread narrows), the swap value is unchanged and the bond value falls → loss + the repo dealer asks for more collateral. "
          "(3) <b>Credit risk mismatch:</b> repo is collateralized by government bonds (2.05%), while Sibor is high-quality private credit. Arbitrage in the practical, not the academic, sense."),
    "c06-023": dict(
        q="The Singapore position is equivalent to which single instrument, and how does that allow the 12.5 bp to be evaluated?",
        a="A <b>basis swap</b> between the repo rate and the swap floating rate: on each payment date \\((L_{t_{i-1}}+12.5bp-R_{t_{i-1}})\\delta N\\). "
          "If a liquid basis swap exists, compare its spread to 12.5 bp: if equal, the same position can be taken directly with the basis swap; if different, buy the cheap one and sell the rich one → true arbitrage. "
          "The current name of this structure: a repo-funded <b>asset swap</b>."),
    "c06-024": dict(
        q="What is the implied repo rate? Derive it.",
        a="A forward to buy a T-maturity bond at \\(P_{t_0}\\) in 30 days = buy the (T+30)-maturity bond today + repo it out immediately: "
          "\\[P_{t_0}=B(t_0,T+30)\\left(1+R_{t_0}\\tfrac{30}{360}\\right)\\Rightarrow R_{t_0}=\\left[\\frac{P_{t_0}}{B(t_0,T+30)}-1\\right]\\frac{360}{30}\\]"
          "A pure arbitrage concept; shows the cost of carry of fixed-income dealers."),
    "c06-025": dict(
        q="A dealer pays fixed in a 2-year swap (Treasury + 30 bp = 5.95%). How does it hedge the position with repo? Which risks remain open?",
        a="It buys the 2-year Treasury and funds it by repoing it <b>overnight</b> (repo 5.61%). Within a few days it expects to capture the bid-ask by doing a swap where it <b>receives</b> fixed with another client on the ask side (+33 bp). "
          "Risks in the meantime: (1) change in the <b>swap spread</b>, (2) change in the <b>repo rate</b>."),
    "c06-026": dict(
        q="What is coupon washing? What do the Thailand, Indonesia and Japan examples show?",
        a="If domestic bondholders pay withholding tax but foreigners don't, the bond is repoed to a tax-exempt (foreign) dealer just before the coupon date; the coupon comes back gross as a 'manufactured dividend'. "
          "Indonesia: a new rule withholding tax on accrued interest stopped washing. Thailand: no effective way had been found. Japan: to avoid transfer tax, not the JGB itself but the <b>name registration forms (NRF)</b> are traded; there is a 'no-fail' rule. "
          "If the manufactured dividend is paid at maturity, the coupon can be shifted to the next tax year (footnote 4)."),
    "c06-027": dict(
        q="Contractual equation: forward purchase of a U-year bond to be delivered at T = ?",
        a="\\[\\text{Forward purchase (U-year, at }T)=\\text{buy a }(T+U-t)\\text{-year bond at }t+\\text{repo the bond out for }T-t\\]"
          "Forward positions can be perfectly hedged by the trades on the right-hand side (cash and carry)."),
    "c06-028": dict(
        q="Derive a synthetic repo from (10).",
        a="\\[\\text{Repo (maturity }T-t)=\\text{forward purchase}-\\text{bond purchase at }t\\]"
          "That is, <b>sell the bond spot</b> + <b>buy the same bond forward</b> = synthetic repo (the minus sign reverses the trade)."),
    "c06-029": dict(
        q="Derive a synthetic spot (outright) bond purchase from (10).",
        a="\\[\\text{Spot purchase}=-\\text{repo}+\\text{forward purchase}\\]"
          "That is, <b>reverse repo</b> (give cash, borrow the bond) + forward purchase = spot purchase of the bond."),
    "c06-030": dict(
        q="What link exists (according to some traders) between strips, repo and the swap spread?",
        a="If strips are held to maturity, the number of whole coupon bonds falls → the chance of going special rises → the average repo rate falls. Cheap funding makes <b>paying fixed</b> (versus receiving) attractive → the average swap spread may rise. "
          "Counterview: mostly off-the-run bonds are stripped, and they usually don't go special."),
    "c06-031": dict(
        q="Compress Chapter 6 into one sentence and one equation.",
        a="Sentence: <b>A repo is a collateralized 'buy-and-sell-back' that temporarily exchanges ownership and cash; risk and return stay with the original owner, so it is the basic tool of funding, short selling and tax/regulatory engineering.</b> "
          "Equation: <b>Forward bond = spot bond + repo</b> (hence synthetic repo and synthetic spot)."),
    "c06-032": dict(
        q="Variation: when a bond goes special (its repo rate falls), what happens to its futures price and the implied repo rate?",
        a="\\(P=B(1+R\\delta)\\): the bond's cost of carry falls → its forward price should be lower than the one computed with the GC repo. If the market futures are priced off GC, the implied repo rate stays above the special rate → cash-and-carry (buy the bond, repo it out at special, sell futures) becomes attractive."),
    "c06-033": dict(
        q="Exercise: to borrow EUR 30m with a 4.3% Bund (coupon 12 June), clean price 100.50, start 10 September, 7 days, 2.7%, haircut 0. Collateral and interest?",
        a="Dirty price = clean + accrued. In 30E/360, 12 Jun → 10 Sep = 88 days → accrued \\(4.3\\times88/360\\approx1.0511\\) → dirty ≈ 101.551. Nominal required ≈ \\(30m/1.01551\\approx\\)<b>29.54m</b>. "
          "Interest: \\(30m\\times0.027\\times7/360=\\)<b>EUR 15,750</b>. If the Bund rises to 101, the collateral value rises so the excess is returned to the cash borrower (the collateral provider).",
        ex="The day-count assumption follows the Bund convention in the book's table; verify it yourself."),
    "c06-034": dict(
        q="Exercise: a \\$10m (nominal) T-bill is repoed out; yield 2% (discount basis), 90 days; haircut 5%; repo 2.5%, 1 week. Cash received and interest?",
        a="Price (discount convention): \\(10m(1-0.02\\times90/360)=9.95m\\). Cash after haircut: \\(9.95m\\times0.95=\\)<b>\\$9,452,500</b>. "
          "Interest: \\(9{,}452{,}500\\times0.025\\times7/360\\approx\\)<b>\\$4,595</b>."),
    "c06-035": dict(
        q="Case (2001 BOBL squeeze): a bank bought the March BOBL future, sold June (calendar spread) and borrowed the CTD October 2005 Bund in large size via repo. What was the strategy and why did it work?",
        a="It gathered via repo the CTD bond the shorts needed for delivery (issue size only €10.2 billion; shorts needed to find 82%, normally ~25% is obtainable) and did not return it at maturity. "
          "Shorts had to either deliver a more expensive bond or buy back the now pricier future. Because the penalty for failing to deliver in repo (~1.33 bp/day) was much lower than in futures (40 bp/day + the exchange buying the bond on the short's behalf). "
          "Eurex later introduced position limits tied to the CTD issue size."),
    "c06-036": dict(
        q="Weekly application: pick a TL government bond (DİBS). Build a repo-funded asset swap: buy the bond, fund it in TL repo, in a TL interest rate swap of the same maturity pay fixed/receive floating. Write the net carry and the risks.",
        a="Net ≈ (bond yield − swap fixed rate) + (swap floating rate − repo rate). Risks: narrowing of the repo-floating spread, change in the swap spread (bond-swap) and margin calls, haircut, repo roll risk. "
          "Compare this with the contractual equation of the Singapore example; if an equivalent basis swap exists, check its price.",
        ex="Open-ended; note the source of the rates you used and the day-count convention."),
}
