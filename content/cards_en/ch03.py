TITLE = "Cash flow engineering and forward contracts"

DIAG_TEXT = {
    "Kredi (borçlu gözünden)": "Loan (borrower's view)",
    "Aynı kredi (borç veren gözünden) = mevduat": "Same loan (lender's view) = deposit",
    "Değişken (Libor) öde, forward oranı (sabit) al": "Pay floating (Libor), receive the forward rate (fixed)",
    "$t_0$'da belli": "known at $t_0$",
    "$t_1$'de belli": "known at $t_1$",
    "Forward: t1'de USD 100 al, EUR öde": "Forward: receive USD 100 at t1, pay EUR",
    "t0'da hiçbir şey el değiştirmez": "nothing changes hands at t0",
    "(d) EUR kredisi": "(d) EUR loan",
    "(f) Spot: EUR ver, USD al": "(f) Spot: give EUR, get USD",
    "(e) USD mevduatı": "(e) USD deposit",
    "Spot EUR al (USD öde)": "Buy EUR spot (pay USD)",
    "EUR cinsi iskontolu tahvil al": "Buy EUR discount bond",
    "+EUR (vade)": "+EUR (maturity)",
    "Vadedeki EUR'yu forward sat": "Sell the maturing EUR forward",
    "($F_{t_0}$ ile)": "(at $F_{t_0}$)",
    "= Sentetik risksiz USD iskontolu tahvil": "= Synthetic default-free USD discount bond",
    "Forward: uzun ve kısa pozisyon": "Forward: long and short position",
    "Vadedeki fiyat $F_{t_1}$": "Price at expiry $F_{t_1}$",
    "Kâr / zarar": "Profit / loss",
    "uzun: eğim +1": "long: slope +1",
    "kısa: eğim −1": "short: slope −1",
    "Spot: Z ver, X al": "Spot: give Z, get X",
    "−Z (100 Z'nin bugünkü değeri)": "−Z (PV of 100 Z)",
    "X cinsi T-bill al / X'i borç ver": "Buy X T-bill / lend X",
    "Forward: X ver, Z al": "Forward: give X, get Z",
    "= Sentetik Z cinsi T-bill (nominal 100 Z)": "= Synthetic Z T-bill (face 100 Z)",
    "X mevduatı (yatır)": "X deposit (place)",
    "+X faiziyle": "+X with interest",
    "USD kredisi (borçlan)": "USD loan (borrow)",
    "−USD faiziyle": "−USD with interest",
    "Forward: X sat, USD al (t1)": "Forward: sell X, buy USD (t1)",
    "−X faiziyle": "−X with interest",
    "+USD faiziyle": "+USD with interest",
    "= Sentetik spot USD alımı": "= Synthetic spot USD purchase",
    "TWD ile USD al": "Buy USD with TWD",
    "USD ile CHF al": "Buy CHF with USD",
    "= Çapraz kur: TWD ile CHF al": "= Cross rate: buy CHF with TWD",
    "USD mevduatı": "USD deposit",
    "EUR kredisi": "EUR loan",
    "= FX swap (tek fiş): bugün spot, vadede ters forward": "= FX swap (one ticket): spot today, reverse forward at maturity",
    "−EUR faiziyle": "−EUR with interest",
    "Spot: EUR ver, USD al": "Spot: give EUR, get USD",
    "= Forward USD alımı ($F_{t_0}$ kuruyla)": "= Forward USD purchase (at $F_{t_0}$)",
    "Uzun futures: her akşam kapat-aç": "Long futures: close and reopen every evening",
    "Uzun forward: tek akış vadede": "Long forward: single flow at maturity",
    "USD borçlan": "Borrow USD",
    "Spot kahve al + T'ye kadar depola": "Buy coffee spot + store until T",
    "depolama": "storage",
    "+1 birim kahve": "+1 unit coffee",
    "= Uzun kahve futures (vade T)": "= Long coffee futures (expiry T)",
    "Vadeli fiyat eğrisi": "Futures price curve",
    "Vadeli fiyat": "Futures price",
    "Vade": "Maturity",
    "contango (ör. altın)": "contango (e.g., gold)",
    "backwardation (ör. petrol)": "backwardation (e.g., oil)",
}

EN = {
    "c03-001": dict(
        q="What is the core proposition of Chapter 3? Under which assumptions does it work?",
        a="All financial instruments can be seen as <b>packages of cash flows</b>; synthetics are built by copying and repackaging the flows, and the method is summarized by a <b>contractual equation</b>. "
          "Assumptions: <b>no default risk</b> and only <b>static replication</b> (the position is not changed until maturity; dynamic replication is Chapter 7)."),
    "c03-002": dict(
        q="What is a synthetic (replicating portfolio) and why do we build one?",
        a="Exactly copying the cash flows an instrument generates over its life with a portfolio of <b>simpler and more liquid</b> instruments. "
          "The components are easier to price, understand and analyze than the original → for pricing, hedging and understanding risk."),
    "c03-003": dict(
        q="According to Neftci, what three features define a 'cash flow'?",
        a="A payment or receipt made at a specific <b>time</b>, in a specific <b>currency</b>, with a specific <b>credit risk</b>."),
    "c03-004": dict(
        q="Draw: a 1-year USD 100 loan at 5%, first from the borrower's then from the lender's view. What is the relation between the two?",
        a="Borrower: +100 at t<sub>0</sub>, −105 at t<sub>1</sub>. For the lender the diagram flips (multiply by −1) → a deposit. "
          "In bid-ask terms the rate is the <b>ask</b> rate."),
    "c03-005": dict(
        q="How does the cash flow diagram of a defaultable deposit differ from a default-free one?",
        a="<b>Two states</b> are drawn at t<sub>1</sub>: +105 if no default, 0 if default (assuming no partial recovery). Uncertainty is shown by separate flows for each state of the world."),
    "c03-006": dict(
        q="Exchanging which four 'attributes' of cash flows gives rise to different instrument families?",
        a="(1) <b>Currency</b> → spot FX. (2) <b>Market risk</b> (floating vs fixed) → swaps. "
          "(3) <b>Credit risk</b> → credit instruments (a fee in exchange for a default-contingent payment; e.g., AA flows against BBB). "
          "(4) <b>Volatility</b> → volatility (vol) swaps: realized volatility over [t<sub>1</sub>,t<sub>2</sub>] against a fixed volatility."),
    "c03-007": dict(
        q="Draw: on notional N, pay \\(L_{t_1}\\) and receive \\(F_{t_0}\\) at t<sub>2</sub>. When does each rate become known?",
        a="\\(F_{t_0}\\) is fixed at t<sub>0</sub> (the forward rate). \\(L_{t_1}\\) is unknown at t<sub>0</sub> and learned at t<sub>1</sub>. Payment at t<sub>2</sub>. "
          "This structure exchanging floating risk for fixed is a <b>swap</b>; it can be built for oil and other commodities too."),
    "c03-008": dict(
        q="Why are forwards, futures and money-market products ideal for building synthetics?",
        a="Usually <b>linear</b> → static replication is possible. Most are very <b>liquid</b>. In FX forwards the underlying is <b>homogeneous</b> (a currency), removing technical complications. "
          "Interest rate forwards/futures are harder (Chapter 4)."),
    "c03-009": dict(
        q="What do liquid USD/CHF forwards give a Swiss bank?",
        a="When liquid CHF products are scarce, it can do the desired trade with a USD instrument by buying and selling USD today; the forward converts future USD flows into CHF from today. "
          "<b>Entry and exit are fixed at t<sub>0</sub></b> → it can use markets in another currency without taking FX risk."),
    "c03-010": dict(
        q="How do you build a <b>synthetic default-free USD discount bond</b> from the EUR bond market and FX?",
        a="1) Buy EUR spot (pay USD). 2) Buy a EUR discount bond with the same maturity and credit risk. 3) <b>Sell forward</b> today the EUR to be received at maturity (\\(F_{t_0}\\)). "
          "Sum: pay USD today, receive known USD at maturity → under no-arbitrage, the same flows as a USD bond. The EUR flows cancel in the vertical sum."),
    "c03-011": dict(
        q="What is the definition of a forward contract? Does the spot price appear in the contract?",
        a="A commitment written at t<sub>0</sub> to take (make) delivery of N units of the underlying at t<sub>1</sub>&gt;t<sub>0</sub> at the forward price \\(F_{t_0}\\). "
          "Nothing changes hands at t<sub>0</sub>. The spot price \\(S_{t_0}\\) does <b>not</b> appear in the contract; \\(F_{t_0}\\) is used at settlement. The parties freely set N, maturity and other terms (flexible)."),
    "c03-012": dict(
        q="Under what conditions does a forward transaction become a <b>futures</b>?",
        a="A <b>homogeneous contract</b> with size, maturity and other terms set in advance; trading on an <b>organized exchange</b>; transfer of counterparty risk to the <b>clearinghouse</b>; formal <b>mark-to-market</b>."),
    "c03-013": dict(
        q="Draw: the profit/loss diagram of a long and a short forward. Why is the initial value on the x-axis?",
        a="Long: \\(F_{t_1}-F_{t_0}\\); short: \\(F_{t_0}-F_{t_1}\\). Since no cash is paid at the start, the t<sub>0</sub> value is on the x-axis, i.e., the market value is <b>zero</b>. "
          "At expiry spot and forward prices are the same (or very close): \\(S_{t_1}\\approx F_{t_1}\\)."),
    "c03-014": dict(
        q="List the book's 6 basic forward/futures types.",
        a="(1) Currency (FX forward). (2) Loans and deposits (forward loan/<b>forward-forward</b>; forward loans are illiquid, futures on them are among the most liquid). "
          "(3) Commodities (oil, corn, gold, even weather). (4) Stocks and indices (a basket cannot be delivered → <b>cash settlement</b>). "
          "(5) Swap futures (cash-settled; the OTC forward market dominates). (6) Volatility indices."),
    "c03-015": dict(
        q="Draw: the cash flows of buying USD 100 forward against EUR at t<sub>1</sub>. What is the t<sub>0</sub> value?",
        a="At t<sub>1</sub>: +USD 100, −(100/\\(F_{t_0}\\)) EUR. Since \\(F_{t_0}\\) is chosen so that neither side wants an upfront payment, the initial value is <b>zero</b>; later it can turn positive/negative as markets move."),
    "c03-016": dict(
        q="What is the 4-step general method for engineering (decomposing) any linear instrument?",
        a="1) Start with the cash flow diagram. 2) Split the rectangles (flows) into separate diagrams. "
          "3) <b>Add and subtract</b> new flows at selected dates to turn each piece into a meaningful contract players would trade. "
          "4) In the vertical sum the added flows must cancel and the original flows must reappear."),
    "c03-017": dict(
        q="Why must new flows be added to the two separated legs of the forward (only paying EUR / only receiving USD at t<sub>1</sub>)? Why are the new flows added at t<sub>0</sub>?",
        a="Nobody buys a flow that pays with nothing in return, nor sells one that receives with nothing in return → they are not tradable contracts. "
          "Adding them at t<sub>0</sub> gives the simplest synthetic; adding at another date produces a more complex, less liquid and usually more expensive synthetic (footnote 2)."),
    "c03-018": dict(
        q="Money-market synthetic: with which three trades is an FX forward (buy USD against EUR) built?",
        a="(d) Take an interbank <b>EUR loan</b> → (f) <b>buy USD spot</b> with this EUR → (e) place the USD in an interbank <b>deposit</b>. "
          "\\(C^{EUR}\\) and \\(C^{USD}\\) at t<sub>0</sub> cancel; the forward's t<sub>1</sub> flows remain."),
    "c03-019": dict(
        q="How are \\(C^{USD}_{t_0}\\) and \\(C^{EUR}_{t_0}\\) in the synthetic computed? Which day count?",
        a="\\[C^{USD}_{t_0}=\\frac{100}{1+L^{USD}_{t_0}\\frac{t_1-t_0}{360}}\\qquad C^{EUR}_{t_0}=\\frac{100/F_{t_0}}{1+L^{EUR}_{t_0}\\frac{t_1-t_0}{360}}\\]"
          "ACT/360 and money-market convention for Eurodollars. A domestic or Eurosterling deposit would use 365 (footnote 3)."),
    "c03-020": dict(
        q="Compare money-market products: deposit/loan, CD, T-bill, CP, Euro-CP (maturity, quoting, settlement, transferability).",
        a="<b>Deposit/loan:</b> &lt;1 year; domestic same day, Euro 2 business days; unregistered, not transferable. "
          "<b>CD:</b> up to 1 year; coupon (sometimes discount); quoted on yield; usually bearer, transferable. "
          "<b>T-bill:</b> 13, 26, 52 weeks; discount basis in US/UK; bearer. "
          "<b>CP:</b> 1–270 days; discount; same-day settlement; bearer. "
          "<b>Euro-CP:</b> 2–365 days (mostly 30 or 180); issued at a discount, quoted on yield; 2-business-day settlement."),
    "c03-021": dict(
        q="T-bill synthetic: how is an FX forward (buy USD against EUR) built with Treasury bills?",
        a="(d) <b>Borrow and sell</b> 1/\\(F_{t_0}\\) units of the EUR bill (short) → get \\(B^{EUR}/F_{t_0}\\) EUR. (f) Convert the EUR to USD spot. "
          "(e) Buy 1 unit of the USD bill. When the bills mature at par at t<sub>1</sub>, EUR 100/\\(F_{t_0}\\) has been exchanged for USD 100."),
    "c03-022": dict(
        q="If there is more than one synthetic for the same instrument, which one is chosen?",
        a="(1) The <b>cheapest</b>. (2) The most <b>liquid</b> (ceteris paribus usually the cheapest). (3) The best from a <b>regulatory</b> point of view. (4) The best for the <b>balance sheet</b>. The result is a compromise."),
    "c03-023": dict(
        q="What assumption lets us switch freely between the loan and the T-bill synthetics?",
        a="The <b>no credit risk</b> assumption. With credit risk, loan flows would have to be drawn with default states; T-bills carry no default risk."),
    "c03-024": dict(
        q="Starting from the synthetic, derive the <b>covered interest parity</b> formula.",
        a="Values must be equal on the spot leg: \\(C^{USD}_{t_0}=C^{EUR}_{t_0}e_{t_0}\\). Substitute (1) and (2):"
          "\\[F_{t_0}=e_{t_0}\\frac{1+L^{USD}_{t_0}\\frac{t_1-t_0}{360}}{1+L^{EUR}_{t_0}\\frac{t_1-t_0}{360}}\\]"
          "The unknown \\(F_{t_0}\\) is expressed in terms of variables observed at t<sub>0</sub>."),
    "c03-025": dict(
        q="Why is it wrong to use an exchange-rate forecasting model to compute the forward rate?",
        a="CIP fully determines the forward from today's observed spot and interest rates; <b>no forecast is needed</b>. Pricing with a forecasting model produces a wrong market price and creates an <b>arbitrage opportunity</b>."),
    "c03-026": dict(
        q="Write the forward rate formula from the T-bill synthetic. When does it deviate from the money-market formula?",
        a="\\[F_{t_0}B(t_0,t_1)^{USD}=e_{t_0}B(t_0,t_1)^{EUR}\\Rightarrow F_{t_0}=e_{t_0}\\frac{B(t_0,t_1)^{EUR}}{B(t_0,t_1)^{USD}}\\]"
          "If bill and deposit markets are equally liquid and free of credit risk the results are very close. In practice liquidity and credit-risk differences separate them (footnote 6)."),
    "c03-027": dict(
        q="Write the book's first <b>contractual equation</b>: FX forward (buy USD against EUR) = ?",
        a="\\[\\text{FX forward (buy USD/EUR)}=\\text{borrow EUR }(t_0\\to t_1)+\\text{spot: buy USD with EUR}+\\text{USD deposit }(t_0\\to t_1)\\]"
          "Applies to any two currencies."),
    "c03-028": dict(
        q="Under which 4 (unrealistic) assumptions is the contractual equation written? What exactly does the '=' sign say?",
        a="Assumptions: no transaction costs, no bid-ask spread, no credit risk, liquid markets. "
          "'=' says the contract on the left produces the same cash flows and risk characteristics as those on the right <b>together</b>; it does <b>not</b> say the monetary values are always equal. "
          "A contract on the right may not even exist in that economy. If the assumptions hold, arbitrage equalizes the values."),
    "c03-029": dict(
        q="When manipulating a contractual equation algebraically, what does a minus sign mean?",
        a="Moving a contract to the other side changes its sign = its cash flows are reversed. Minus deposit = <b>loan</b>; minus loan = deposit; "
          "minus spot trade = <b>the currencies swap places</b>; minus long forward = short forward."),
    "c03-030": dict(
        q="Withholding tax problem: zero-coupon bond at 92, face 100, 20% withholding on interest. Interest earned and received?",
        a="Earned: 100 − 92 = 8. Received: 8 − 0.2(8) = <b>6.4</b>. If a synthetic delivers the same risk without withholding, the client can be offered a much higher net return."),
    "c03-031": dict(
        q="Derive the contractual equation of a <b>synthetic Z-denominated T-bill</b> to avoid withholding tax.",
        a="(13): FX forward (sell Z/buy X) = short Z bill + spot (buy X with Z) + buy X bill. Move the Z bill to the left and flip signs:"
          "\\[\\text{Long Z bill}=\\text{FX forward (buy Z/sell X)}+\\text{spot (buy X with Z)}+\\text{buy X bill}\\]"
          "Logic: carry funds through time using another currency without withholding as a <b>vehicle</b>; entry and exit fixed at t<sub>0</sub>."),
    "c03-032": dict(
        q="The 1997 Hokkaido Takushoku event: what happened to the 'Japan premium' and what did Japanese banks do?",
        a="Japanese banks' Eurodollar funding cost went from ~30 bp below similar US banks to ~40 bp above. "
          "The banks borrowed yen, sold yen spot to buy dollars, and bought yen/sold dollars forward → the USD/JPY forward clearly 'richened' (became expensive). A synthetic USD loan.",
        ex="1 basis point = 0.01%; 1% = 100 bp."),
    "c03-033": dict(
        q="Derive the <b>synthetic USD loan</b> from the contractual equation (USD/JPY).",
        a="(16) FX forward (sell USD/buy JPY) = borrow USD + spot (give USD, get JPY) + JPY deposit. Isolate the loan and flip signs:"
          "\\[\\text{USD loan}=\\text{FX forward (sell USD/buy JPY)}+\\text{spot (buy USD with JPY)}+\\text{borrow JPY}\\]"
          "This is exactly what the Japanese banks did."),
    "c03-034": dict(
        q="Capital controls: buying USD spot is banned in country X. How is a <b>synthetic spot</b> built?",
        a="\\[\\text{Buy USD spot (with X)}=\\text{FX forward (sell X/buy USD, }t_1)+\\text{borrow USD }(t_0)+\\text{X deposit }(t_0\\to t_1)\\]"
          "Its forerunners are <b>parallel loans</b>; it was especially common in Brazil. The USD borrowing is done with a foreign counterparty (footnote 8)."),
    "c03-035": dict(
        q="Why does a trader in Taiwan who wants to buy CHF do two trades? Write the contractual equation.",
        a="\\[\\text{Buy CHF spot with TWD}=\\text{buy USD with TWD}+\\text{buy CHF with USD}\\]"
          "USD/TWD and USD/CHF are more liquid with low transaction costs → here the <b>synthetic is cheaper</b>. Lesson: before buying an instrument, check whether a cheaper synthetic does the same job. "
          "Price differences cannot always be arbitraged away because of transaction costs, liquidity and legal structure."),
    "c03-036": dict(
        q="Draw: an FX swap. According to Neftci, what are its two interpretations?",
        a="(1) A money-market <b>deposit and loan</b> in different currencies written on the same ticket. "
          "(2) <b>Buying one currency spot and selling it forward</b> against the other on the same ticket."),
    "c03-037": dict(
        q="Contractual equation: FX swap + spot trade = ?",
        a="An <b>outright forward</b> (USD purchase at \\(F_{t_0}\\)). The spot leg cancels the FX swap's t<sub>0</sub> flows, leaving the exchange at maturity."),
    "c03-038": dict(
        q="In an FX swap, why do the parties exchange different amounts at t<sub>1</sub> than at t<sub>0</sub>?",
        a="One party gives the currency that earns higher interest; this 'loss' must be compensated. The compensation comes back as a proportionally higher payment at t<sub>1</sub> → the interest differential drives the FX swap."),
    "c03-039": dict(
        q="Why do banks use FX swaps instead of an outright forward or the loan+deposit synthetic? (4 advantages)",
        a="(1) <b>One bid-ask spread</b> is paid (two separate spreads in the synthetic). (2) An interbank product; banks trade every day → low <b>counterparty risk</b>. "
          "(3) <b>Liquidity:</b> you exchange rather than buy/sell deposits → you can borrow and lend in two currencies without moving the price. "
          "(4) <b>Off balance sheet:</b> the loan+deposit synthetic grows assets and liabilities (new credit risk, capital); the FX swap's balance-sheet effect is small."),
    "c03-040": dict(
        q="Outright forward EUR/USD 1.0210/1.0220, spot 1.0202/1.0205. What are the forward points?",
        a="Forward − spot: bid 1.0210 − 1.0202 = <b>8</b>, ask 1.0220 − 1.0205 = <b>15</b> → 8/15. In reality the points are set directly from equation (5) or (7)."),
    "c03-041": dict(
        q="Why do banks quote <b>forward points</b> rather than the outright? Show it mathematically.",
        a="\\[F_{t_0}-e_{t_0}\\cong(r^d_{t_0}-r^f_{t_0})\\frac{t_1-t_0}{360}e_{t_0}\\Rightarrow\\partial(F-e)\\cong(r^d-r^f)\\frac{t_1-t_0}{360}\\partial e\\cong0\\]"
          "With rates unchanged, normal daily FX moves barely change the points. Example: \\(0.0133\\times90/360\\times0.0100=0.00003325\\); negligible at four decimals. "
          "So spot FX risk stays with the spot trader and interest-differential risk with the forward trader → <b>the FX forward is a 'hidden' interest rate contract</b>."),
    "c03-042": dict(
        q="Why can futures and forward prices differ even on the same underlying?",
        a="Futures must be <b>homogeneous</b>: maturity and delivery terms are set, but players get last-minute choices; these 'options' can have market value. "
          "Futures are <b>always</b> marked to market (optional for forwards) → the flows change and mild convexities arise."),
    "c03-043": dict(
        q="From the CBOT soybean example: why do most futures positions not end in delivery? If delivery is the goal, which is more suitable?",
        a="The taker of delivery receives a specific grade (No.2 yellow at par; No.1 +6 cents, No.3 −6 cents); the same quantity can be found elsewhere on better terms → positions are closed by an offsetting trade before expiry. "
          "If delivery is the goal, a <b>forward</b> with a flexible delivery date is more suitable.",
        ex="The book's sample spec: 5000 bushels, tick ¼ cent = \\$12.50, daily limit 50 cents = \\$2500. Exchanges can change specs; check the current one."),
    "c03-044": dict(
        q="LIFFE 3-month Euro Libor futures (book example): how is the price quoted, and why does it matter for engineering?",
        a="Price = <b>100 − rate</b> (three decimals; BBA Libor used at settlement). €1,000,000; Mar/Jun/Sep/Dec; tick 0.005 (12.50); last trading: 2 business days before the 3rd Wednesday of the delivery month. "
          "This quoting convention creates a <b>linear</b> relation between the forward rate and the futures price (Chapter 4)."),
    "c03-045": dict(
        q="Draw: the cash flows of a long futures and a long forward when \\(f_t>f_{t+1}>f_{t+2}=f_{t+3}\\). What is the futures' 'effective maturity'?",
        a="Futures: as if closed every evening and reopened at the settlement price → \\(f_{t+1}-f_t\\lt0\\) at t+1, \\(f_{t+2}-f_{t+1}\\lt0\\) at t+2, 0 at T. "
          "Forward: a single loss at maturity. Because of mark-to-market the futures' effective maturity is <b>1 day</b>."),
    "c03-046": dict(
        q="Contractual equation: long coffee futures (expiry T) = ?",
        a="\\[\\text{Long futures}=\\text{borrow USD }(t_0\\to T)+\\text{buy 1 unit coffee spot }(S_{t_0})+\\text{store until T at daily }q_{t_0}\\]"),
    "c03-047": dict(
        q="Derive a <b>synthetic spot</b> commodity purchase from equation (30). What do you do in practice?",
        a="Buy spot = −loan + long futures − storage. Flipping signs: <b>borrow one unit of coffee, deposit \\(S_{t_0}\\) dollars, go long futures</b>."),
    "c03-048": dict(
        q="Write the futures price with cost of carry: storage as a fixed amount and as an annual percentage.",
        a="\\[f_{t_0}=(1+r_{t_0}\\delta)S_{t_0}+q_{t_0}(T-t_0)\\qquad f_{t_0}=(1+r_{t_0}\\delta+q_{t_0}\\delta)S_{t_0}\\]"
          "Cost of carry = interest + storage."),
    "c03-049": dict(
        q="What are contango and backwardation? When is backwardation seen?",
        a="<b>Contango:</b> the futures price rises with maturity (the normal outcome of the cost-of-carry formula; e.g., gold). "
          "<b>Backwardation:</b> a downward-sloping curve; when storage is impossible (seasonality) or very expensive (e.g., crude oil)."),
    "c03-050": dict(
        q="Buying a forward/futures needs no upfront payment; why is it still not 'free'?",
        a="Without storage \\(P^f_{t_0}=(1+r_{t_0}\\delta)P_{t_0}\\). If the spot price stays constant, \\(P^f-P=r_{t_0}\\delta P_{t_0}\\) is the cost of the position: "
          "as if \\(P_{t_0}\\) had been borrowed for δ to carry the long position. But there is no principal exchange; principal is not lost on default."),
    "c03-051": dict(
        q="EUR/USD spot 0.8567/0.8572; 1-year points −28.3/−27.3; 2-year 44/54. Compute the outright forwards.",
        a="1 year (negative points subtracted): 0.8567 − 0.00283 = <b>0.85387</b> / 0.8572 − 0.00273 = <b>0.85447</b>. "
          "2 years (positive points added): 0.8567 + 0.0044 = <b>0.8611</b> / 0.8572 + 0.0054 = <b>0.8626</b>."),
    "c03-052": dict(
        q="When forward points are quoted without signs, when are they added and when subtracted? Examples 1.0110/1.0120 with 12/16 and 23/18.",
        a="Bid points &lt; ask points → <b>add</b>: 1.0122 / 1.0136. Bid points &gt; ask points → <b>subtract</b> (the minus sign is sometimes omitted): 1.0087 / 1.0102. "
          "In both cases the outright's bid-ask spread is <b>wider</b> than the spot's. That is the check rule."),
    "c03-053": dict(
        q="At the end of Chapter 3, what three features make forward contracts (and swap-type derivatives) useful?",
        a="(1) <b>No cash payment</b> at the start → no funding issue. (2) Zero initial value → nothing to put on the balance sheet, <b>off balance sheet</b>. "
          "(3) The exchange is in the future → if the counterparty fails early the damage is limited; no principal was lent, only accrued gains are at risk."),
    "c03-054": dict(
        q="Compress Chapter 3 into one equation and one rule.",
        a="Equation: <b>FX forward = borrow in one currency + convert spot + deposit in the other.</b> "
          "Rule: use the contractual equation like algebra; isolate the contract you want and move the others across, flipping signs (minus deposit = loan, minus spot = reverse the currencies). "
          "The same equation then yields the synthetic loan, synthetic spot, synthetic bill, synthetic commodity and the CIP price."),
    "c03-055": dict(
        q="How do you rebuild CIP in 10 seconds without memorizing it?",
        a="'Carry 1 EUR today into USD in two ways; the result must be the same': (a) EUR deposit \\(\\times(1+L^{EUR}\\delta)\\) then convert forward \\(\\times F\\); "
          "(b) convert spot today \\(\\times e\\) then USD deposit \\(\\times(1+L^{USD}\\delta)\\). Equate: \\(F(1+L^{EUR}\\delta)=e(1+L^{USD}\\delta)\\).",
        ex="With the rate written as USD per EUR (EUR/USD). If the quoting direction changes the interest rates swap places too; always check units."),
    "c03-056": dict(
        q="Variation: if the EUR rate is above the USD rate, are EUR/USD forward points positive or negative? Why?",
        a="In CIP the numerator (USD rate) is smaller than the denominator (EUR rate) → \\(F\\lt e\\), points <b>negative</b>. The high-yield currency trades at a forward discount; "
          "otherwise there would be an arbitrage 'earn the high rate, cover FX risk with the forward'."),
    "c03-057": dict(
        q="Variation: no storage, and the commodity/stock underlying pays a yield (e.g., dividend rate \\(d\\)). How does the cost-of-carry formula change?",
        a="If holding the underlying provides a yield, it <b>reduces</b> the cost of carry: approximately \\(f=(1+r\\delta-d\\delta)S\\). If the yield exceeds the rate the curve turns to backwardation. "
          "(Derived by replacing the storage term in the book's (33) with the yield; same logic as the 'convenience yield' caveat in Chapter 1.)"),
    "c03-058": dict(
        q="Weekly application: find today's USD/TRY spot, the 1-month TL rate (e.g., TLREF or deposit/repo) and the USD rate (e.g., SOFR). Compute the 1-month forward rate and forward points with CIP; compare with the USD/TRY futures price on VİOP.",
        a="\\(F=e\\,(1+r^{TL}\\delta_{TL})/(1+r^{USD}\\delta_{USD})\\); apply each day count separately. If there is a gap: which rate did you use (credit risk, funding access), bid-ask spreads, futures-forward difference (mark-to-market, margin), liquidity. "
          "Verify that the points are a 'hidden' price of the interest differential.",
        ex="Open-ended; note the source and day-count convention of the rates you used."),
    "c03-059": dict(
        q="Weekly application: write and draw with the contractual equation how a bank meets a TL-for-USD funding need (or the reverse) with an FX swap. Why does the synthetic help when credit lines are insufficient?",
        a="USD loan = FX forward (sell USD/buy TL) + spot (buy USD with TL) + borrow TL; on one ticket it is an FX swap + spot. "
          "The counterparty's risk is not principal but only the replacement cost on the forward/swap leg → less of the credit line is used (Chapters 1 and 3)."),
    "c03-060": dict(
        q="Exercise: March 1, 2004, ACT/365. Spot EUR/USD 1.1500/1.1505; USD rates 2.25/2.27; EUR rates 2.35/2.36. A: sell €1mn on March 15 (\\(F^1\\)). B: buy €1mn on April 30 (\\(F^2\\)). Compute the forwards. If the market points for \\(F^1\\) are 10/20, is there arbitrage?",
        a="A (sell EUR, 14 days): borrow EUR (2.36), sell spot (1.1500), deposit USD (2.25): \\(F^1=1.1500\\frac{1+0.0225\\cdot14/365}{1+0.0236\\cdot14/365}\\approx1.14995\\). "
          "B (buy EUR, 60 days): borrow USD (2.27), buy spot (1.1505), deposit EUR (2.35): \\(F^2\\approx1.15035\\). "
          "Market 10/20 → outright 1.1510/1.1525. <b>Sell</b> EUR forward in the market at 1.1510 and <b>buy</b> it forward synthetically at ~1.15047 (USD borrowing 2.27, spot ask, EUR deposit 2.35) → roughly \\$535 profit on €1mn.",
        ex="Settlement lag (T+2) ignored; verify with your own calculation."),
    "c03-061": dict(
        q="Exercise: what is a gold miner's natural position? How does it hedge if prices are expected to fall for years? Can the hedge lose money?",
        a="The natural position is <b>long gold</b> (production will be sold in the future) → payoff slope +1. Hedge: <b>sell</b> gold forward/futures (short, slope −1) → net flat. "
          "If prices rise the hedge loses (opportunity cost; the mine is worth more but the forward loses) and margin/cash-flow pressure can arise."),
    "c03-062": dict(
        q="Case (HKMA, 1998): what was the cost of selling HKD 1-year forward? At what probability should a fund manager enter the trade? What is the 'double play'?",
        a="If the band holds, cost ≈ the 12-month interest differential: 6.3% → <b>\\$63,000</b> on a \\$1mn position. With an expected 30% devaluation the potential gain is \\$300,000 → sensible if the probability of the band breaking within a year is at least <b>1/4</b>. "
          "Double play: under a currency board, selling HKD automatically raises rates (HIBOR), which pushes stocks down → short HKD forward + short HSI futures at the same time.",
        ex="Case question 6: did Hong Kong abandon the peg? Research the answer yourself."),
}
