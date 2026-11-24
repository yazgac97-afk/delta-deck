TITLE = "Simple interest rate derivatives: forward loans, FRAs, Eurodollar futures"

DIAG_TEXT = {
    "Forward kredi: $F(t_0,t_1,t_2)$ t0'da sabit": "Forward loan: $F(t_0,t_1,t_2)$ fixed at t0",
    "t1 vadeli iskontolu tahvil al": "Buy the t1 discount bond",
    "adet t2 tahvilini açığa sat": "units of the t2 bond, sold short",
    "Forward kredi (t0'da kilitle)": "Forward loan (locked in at t0)",
    "Forward kredi": "Forward loan",
    "t1'e kadar mevduat ($L^1_{t_0}$)": "Deposit to t1 ($L^1_{t_0}$)",
    "t2'ye kadar kredi ($L^2_{t_0}$)": "Loan to t2 ($L^2_{t_0}$)",
    "t1'de spot mevduat (Libor ile)": "Spot deposit at t1 (at Libor)",
    "FRA alımı: değişken al, sabit öde": "Buy FRA: receive floating, pay fixed",
    "adet t2 tahvili al": "units of the t2 bond, bought",
    "t1'de 1.00 forward borçlan": "Borrow 1.00 forward at t1",
    "Sentetik t1 vadeli tahvil (nominal 1.00)": "Synthetic t1 bond (face 1.00)",
    "Bugün 3 aylık Libor kredisi": "3-month Libor loan today",
    "3×6 FRA al + 6×9 FRA al (sabit öde)": "Buy 3×6 FRA + buy 6×9 FRA (pay fixed)",
    "Libor ayakları kredinin yenilenen faizini götürür": "the Libor legs cancel the loan's rollover interest",
    "= Sentetik 9 aylık sabit faizli kredi": "= Synthetic 9-month fixed-rate loan",
    "−N − sabit": "−N − fixed",
    "sabit": "fixed",
    "3a": "3m", "6a": "6m", "9a": "9m",
}

EN = {
    "c04-001": dict(
        q="Why are strategies, hedging and risk management for interest rate derivatives harder than for FX/equity/commodities? (two reasons)",
        a="(1) The payoff depends on an interest rate, but so does the discount factor → if rates are stochastic, the present value is a <b>nonlinear</b> random variable; there are two sources of fluctuation: the flow itself and the discount factor. "
          "(2) Every rate has a <b>tenor</b> → not a single random variable but a <b>vector-valued</b> stochastic process."),
    "c04-002": dict(
        q="Pre-euro 'convergence play': JP Morgan recommended buying a 12×24 Spain FRA and selling a 12×24 Italy FRA. What was the logic? Why is this called 'selling' the spread?",
        a="If Spain joins the euro, Italy joins too → the Italian curve converges to the Spanish one, the expectation being that the 133 bp spread falls below 50 bp. "
          "You gain as the spread falls → you are <b>short</b> the spread, i.e., you have sold it. Individual rates can rise or fall; the gain depends on the difference."),
    "c04-003": dict(
        q="What is Libor? (definition, quoting, publication according to the book)",
        a="The arithmetic average of the borrowing costs of preselected contributor banks in London: London Interbank <b>Offered</b> Rate. The <b>ask/offer</b> price of money available only to banks; <b>unsecured</b>. "
          "Published daily at 11:00 London time for nine currencies via the BBA panel survey. A money-market yield; ACT/360 for most currencies. "
          "Key tenors: overnight, 1 week, 1, 2, 3, 6, 9, 12 months. Relatives: Euribor (Brussels, continental European panel), Tibor, Hibor.",
        ex="The book is from 2008; note separately the post-Libor move to risk-free overnight rates."),
    "c04-004": dict(
        q="Draw: a forward loan agreed at t<sub>0</sub>, starting at t<sub>1</sub> and ending at t<sub>2</sub>. How is δ defined?",
        a="+100 at t<sub>1</sub>, \\(-(1+F_{t_0}\\delta)100\\) at t<sub>2</sub>; \\(\\delta=(t_2-t_1)/360\\) (ACT/360). \\(F(t_0,t_1,t_2)\\) is set at t<sub>0</sub> and removes the risk of the unknown \\(L_{t_1}\\)."),
    "c04-005": dict(
        q="In which three situations is a forward loan needed?",
        a="(1) A company wants to lock in today's <b>low</b> borrowing rate. (2) A bank wants to lock in today's <b>high</b> lending rate. "
          "(3) A company has a floating-rate liability at t<sub>1</sub> and wants to hedge it with a future loan of known cost."),
    "c04-006": dict(
        q="Replicate the forward loan with the bond market. Why are λ units, not one, of the t<sub>2</sub> bond sold short?",
        a="Buy the t<sub>1</sub> bond (\\(C_{t_0}=B(t_0,t_1)\\)) + sell \\(\\lambda\\) units of the t<sub>2</sub> bond. "
          "Since \\(B(t_0,t_2)\\lt B(t_0,t_1)\\), selling a single t<sub>2</sub> bond is not enough to fund the purchase; \\(\\lambda B(t_0,t_2)=C_{t_0}\\Rightarrow\\lambda=\\dfrac{B(t_0,t_1)}{B(t_0,t_2)}\\gt1\\)."),
    "c04-007": dict(
        q="What is the basic arbitrage equality linking the forward rate to discount bond prices?",
        a="\\[1+F(t_0,t_1,t_2)\\delta=\\frac{B(t_0,t_1)}{B(t_0,t_2)}\\]"
          "It prices the forward loan off the bond market; more importantly it sets up a basic relation between forward rates and discount factors → forward rates are central to pricing and risk management."),
    "c04-008": dict(
        q="If \\(1+F_{t_0}\\delta\\gt B(t_0,t_1)/B(t_0,t_2)\\), build the arbitrage step by step. What do you do in the opposite case?",
        a="Synthetic funding cost \\(F^*=\\frac{B_1}{\\delta B_2}-\\frac1\\delta\\lt F\\). (1) Sell \\(B_1/B_2\\) units of the t<sub>2</sub> bond → \\(B_1\\) cash. (2) Buy one t<sub>1</sub> bond. "
          "(3) Lend forward at F the 100 received at t<sub>1</sub>. At t<sub>2</sub> pay \\((B_1/B_2)100\\), receive \\((1+F\\delta)100\\) → riskless profit. "
          "<b>Opposite:</b> buy \\(B_1/B_2\\) units of the t<sub>2</sub> bond, short the t<sub>1</sub> bond and borrow the 100 forward."),
    "c04-009": dict(
        q="Replicate the forward loan with the money market. Write the contractual equation.",
        a="Borrow \\(C_{t_0}\\) to t<sub>2</sub> at \\(L^2_{t_0}\\), immediately deposit it to t<sub>1</sub> at \\(L^1_{t_0}\\):"
          "\\[\\text{Forward loan }(t_1\\to t_2)=\\text{loan to }t_2+\\text{deposit to }t_1\\]"),
    "c04-010": dict(
        q="Derive the forward rate pricing formula from the money-market synthetic.",
        a="\\(C_{t_0}(1+L^1\\delta_1)=100\\) and \\((1+F\\delta)100=C_{t_0}(1+L^2\\delta_2)\\). Combine:"
          "\\[1+F_{t_0}\\delta=\\frac{1+L^2_{t_0}\\delta_2}{1+L^1_{t_0}\\delta_1}\\]"
          "\\(\\delta_1=(t_1-t_0)/360,\\ \\delta_2=(t_2-t_0)/360,\\ \\delta=(t_2-t_1)/360\\). Shows the role of Libor in determining forward rates."),
    "c04-011": dict(
        q="Contractual equation of the forward loan with the bond-market version?",
        a="\\[\\text{Forward loan }(t_1\\to t_2)=\\text{short }\\frac{B(t_0,t_1)}{B(t_0,t_2)}\\text{ units of the }t_2\\text{ bond}+\\text{long one }t_1\\text{ bond}\\]"),
    "c04-012": dict(
        q="Application 1: only the longer on-the-run bond is liquid. How do you build a liquid <b>synthetic t<sub>1</sub> bond</b>?",
        a="Rearrange (16): long t<sub>1</sub> bond = forward loan (t<sub>1</sub>→t<sub>2</sub>) − short \\(B_1/B_2\\) units of the t<sub>2</sub> bond. "
          "I.e., <b>borrow</b> forward t<sub>1</sub>→t<sub>2</sub> and <b>buy</b> \\(B_1/B_2\\) units of the t<sub>2</sub> bond. If the forward loan and the long bond are liquid, the synthetic is more liquid than the off-the-run t<sub>1</sub> bond.",
        ex="On-the-run: the latest issue at that maturity, the liquid bond traders use. Off-the-run: a bond that has lost that role and sits in investor portfolios, illiquid."),
    "c04-013": dict(
        q="Application 2: a bank has borrowed to t<sub>1</sub> and lent to t<sub>2</sub> (maturity mismatch). Find the hedge with the contractual equation.",
        a="Risk: rolling the borrowing at t<sub>1</sub> at the unknown \\(L_{t_1}\\). From (17): loan to t<sub>2</sub> = forward loan (t<sub>1</sub>→t<sub>2</sub>) − deposit to t<sub>1</sub>. Changing sign:"
          "\\[\\text{loan to }t_2=\\text{forward loan }(t_1\\to t_2)+\\text{loan to }t_1\\]"
          "The forward loan turns the short borrowing into a long one and locks in the t<sub>1</sub> funding cost."),
    "c04-014": dict(
        q="What are the three drawbacks of the forward loan as a financial engineering tool?",
        a="(1) Two obligations: receive 100 cash at t<sub>1</sub> and pay F. The hedger/arbitrageur needs no cash, only wants to lock the rate (in the convergence play nobody wanted a loan). "
          "(2) It carries <b>credit risk</b>; putting credit risk on the balance sheet just to lock a rate makes no sense. (3) So speculators/arbitrageurs stay away → <b>illiquid</b>. "
          "A good instrument should <b>separate</b> credit risk from the interest rate commitment."),
    "c04-015": dict(
        q="Contractual equation: forward loan at t<sub>0</sub> + spot deposit at Libor at t<sub>1</sub> = ? Net flow at t<sub>2</sub>?",
        a="The ±100 at t<sub>1</sub> and the principals at t<sub>2</sub> cancel; only the interest remains: \\(N(L_{t_1}-F_{t_0})\\delta\\). This is an <b>FRA</b> paid in arrears: "
          "\\[\\text{Buy FRA}=\\text{fixed-rate loan }(t_1\\to t_2)+\\text{floating-rate deposit }(t_1\\to t_2)\\]"),
    "c04-016": dict(
        q="Define the FRA. When does the buyer receive and when does it pay? Why is N 'notional'?",
        a="A contract specifying N, t<sub>1</sub>, t<sub>2</sub> and the 'price' \\(F_{t_0}\\), with payoff \\(N(L_{t_1}-F_{t_0})\\delta\\). "
          "<b>The buyer pays fixed and receives floating:</b> receives \\((L-F)\\delta N\\) if \\(L_{t_1}\\gt F_{t_0}\\), pays \\((F-L)\\delta N\\) if \\(L\\lt F\\). "
          "N is notional because the principal never changes hands; it is only needed to compute the interest amount."),
    "c04-017": dict(
        q="Market-traded FRAs settle at t<sub>1</sub>, not t<sub>2</sub>. What is the settlement amount and who benefits?",
        a="\\[\\frac{(L_{t_1}-F_{t_0})\\delta N}{1+L_{t_1}\\delta}\\]"
          "(the buyer receives if positive, pays if negative). If rates moved in the bank's favor over [t<sub>0</sub>,t<sub>1</sub>], settling at t<sub>1</sub> reduces the marginal credit risk on the payment → the bank, usually the seller, can work with lower credit lines."),
    "c04-018": dict(
        q="How do we interpret \\(F_{t_0}\\delta N\\)?",
        a="The FRA is an exchange of two interest payments: the unknown \\(L_{t_1}\\delta N\\) against the known \\(F_{t_0}\\delta N\\). "
          "\\(F_{t_0}\\delta N\\) is the fair amount the market is willing to pay at t<sub>0</sub> for the random \\(L_{t_1}\\delta N\\); i.e., its 'market value' today."),
    "c04-019": dict(
        q="Substitute the forward loan in the FRA contractual equation and write the FRA using only spot money-market products.",
        a="\\[\\text{Buy FRA}=\\text{loan to }t_2+\\text{deposit to }t_1+\\text{spot deposit }t_1\\to t_2\\text{ (to be made at }t_1)\\]"
          "The FRA eliminates principal-related credit risk (the N's cancel), leaving the exchange of interest rate risk."),
    "c04-020": dict(
        q="FRA strip: how do you build a 9-month <b>fixed-rate</b> borrowing synthetically? What does '3×6' mean?",
        a="Take a 3-month cash loan today (\\(L_{t_0}\\)) + buy a <b>3×6 FRA</b> and a <b>6×9 FRA</b>. The FRAs' floating legs cancel the Libor at each rollover, leaving fixed payments. "
          "'3×6': t<sub>1</sub> = 3 months, t<sub>2</sub> = 6 months. FRA strips are used to build synthetic loans/deposits and to hedge swap positions."),
    "c04-021": dict(
        q="What does the buyer of a Eurodollar future commit to? What is the relation between price and implied rate?",
        a="The buyer is a potential 3-month Eurodollar <b>depositor</b> (locks in a future deposit rate). It 'promises' to deposit \\(100(1-\\tilde F_{t_0}\\tfrac14)\\) at t<sub>1</sub> and receive 100 three months later; no deposit is delivered, it is cash settled. "
          "\\[\\tilde F_{t_0}=\\frac{100-Q_{t_0}}{100}\\qquad Q_{t_0}=100(1-\\tilde F_{t_0})\\]"),
    "c04-022": dict(
        q="Why can't the forward rates in a forward loan and a Eurodollar future be the same? (two reasons)",
        a="(1) Convention: the forward loan uses a <b>money-market yield</b>: \\(PV=100/(1+F\\delta)\\); the future is like a <b>discount rate</b>: \\(\\tilde{PV}=100(1-\\tilde F\\delta)\\). If the amounts are equal, the rates must differ. "
          "(2) Futures have daily mark-to-market; daily gains/losses may be correlated with the overnight funding rate → an adjustment is needed between the FRA forward and the futures forward."),
    "c04-023": dict(
        q="December ED future bought at 94.67; final settlement price 95.60. Implied rates, 'delivery' amounts and gain?",
        a="Start: \\(F=5.33\\%\\), \\(100(1-0.0533/4)=98.67\\). Expiry: \\(F=4.40\\%\\), \\(100(1-0.0440/4)=98.90\\). "
          "The buyer is compensated as if it deposited 98.67 and got a 98.90 deposit → a gain of <b>0.23 per 100 dollars</b>. The forward deposit rate fell from 5.33% to 4.40%. "
          "In reality the gain accrues daily through mark-to-market and also earns interest."),
    "c04-024": dict(
        q="What are the (book's) specs of the CME Eurodollar contract, and what three reasons made its design successful?",
        a="Mar/Jun/Sep/Dec (10 years); expiry: 3rd Wednesday of the month; last trading: 11:00, 2 business days before expiry; tick 0.0025 (spot month) = \\$6.25; settlement: BBA Libor. "
          "Success: (1) Quoting Q instead of the rate makes it resemble T-bill futures, easing hedging and arbitrage. (2) <b>Cash settlement</b> separates obtaining credit from locking a rate. "
          "(3) The <b>linear</b> relation between Q and \\(\\tilde F\\)."),
    "c04-025": dict(
        q="Why is the ED future's sensitivity to interest rate risk constant? What is its value?",
        a="\\(D=100(1-\\tilde F\\delta)\\Rightarrow\\dfrac{\\partial D}{\\partial\\tilde F}=-\\delta100=-25\\) (δ = 1/4). The sensitivity is constant → the product is truly <b>linear</b> in \\(\\tilde F\\).",
        ex="Practical: 1 bp = 0.01 → on \\$1mn notional 0.0001 × 0.25 × 1,000,000 = <b>\\$25</b>."),
    "c04-026": dict(
        q="What is the TED spread, what does it measure and how is it traded?",
        a="The difference between Treasury (T-Note) rates and Eurodollar futures rates. The T-Note is the government's medium-term, ED the private sector's short-term borrowing cost → the spread contains <b>credit risk</b> (used as a gauge of banking credit risk in the 2007–08 crisis). "
          "An ED futures strip trades against a T-Note of similar maturity; yield convention differences (BEY vs discount basis) must be adjusted. Those expecting the spread to widen go <b>long</b>, those expecting it to narrow go <b>short</b>."),
    "c04-027": dict(
        q="Compare FRAs and Eurodollar futures along 6 dimensions.",
        a="(1) FRA is OTC, flexible; ED is homogeneous. (2) FRA is <b>private</b>; ED terms are known. (3) FRAs usually have no margin, loose MtM, money changes hands only at settlement; ED has margin and daily MtM. "
          "(4) FRAs carry counterparty risk; ED credit risk is negligible. (5) FRAs are quoted in rates, ED in price → <b>an FRA seller hedges by selling ED</b>. "
          "(6) <b>Fungibility:</b> ED contracts of the same expiry net out even if bought at different times/for different purposes; FRAs do not net even with the same counterparty unless specially agreed."),
    "c04-028": dict(
        q="Where does the convexity difference between FRAs and ED futures come from?",
        a="The ED price equation is <b>linear</b> in \\(\\tilde F\\); the market FRA's price equation (settlement amount discounted at Libor) is <b>nonlinear</b> in Libor → a <b>convexity adjustment</b> is needed. That is why the two forward rates get different symbols."),
    "c04-029": dict(
        q="June 17, 2002: September ED 96.50 (3.50%). How does a trader who sold a \\$100mn 3×6 FRA hedge with ED? What differences must be adjusted?",
        a="FRA Sep 19–Dec 19 (92 days), against the Sep 17 fixing: \\(100m\\frac{((0.035+\\Delta)-L)\\frac{92}{360}}{1+L\\frac{92}{360}}\\). "
          "ED: \\(\\alpha\\cdot1m(0.035-L)\\frac{90}{360}\\); α is the number of contracts, chosen to make the two settlement amounts as close as possible; the FRA seller also <b>sells</b> ED. "
          "Differences: contract notional \\$1mn; 3 months = 90 days in ED, actual days in the FRA; fixing dates 1–2 days apart; convexity; contract-number adjustment for rising notionals in an FRA strip."),
    "c04-030": dict(
        q="Derive the FRA bid and ask rates from the bond-market synthetic. Which is larger?",
        a="To borrow forward, buy the t<sub>1</sub> bond at the <b>ask</b> and sell the t<sub>2</sub> bond at the <b>bid</b>: \\(1+F^{ask}\\delta=\\frac{B_1^{ask}}{B_2^{bid}}\\); the reverse \\(1+F^{bid}\\delta=\\frac{B_1^{bid}}{B_2^{ask}}\\) → \\(F^{bid}\\lt F^{ask}\\). "
          "Same with the money market. In practice FRA quotes are made by deriving a rate from Libors and adding a spread on each side, or from liquid ED futures."),
    "c04-031": dict(
        q="Asymmetry in FRA hedging: what net rate does a company hedging a floating borrowing cost get, versus one hedging a floating return?",
        a="The FRA settles against <b>Libor</b> (offer rate) in both directions. "
          "Borrowing hedge: pay Libor + margin, pay the FRA rate, receive Libor → net <b>FRA + margin</b>. "
          "Return hedge: receive Libid (deposit rate), receive the FRA rate, pay Libor → net <b>FRA − (Libor − Libid)</b>."),
    "c04-032": dict(
        q="How is a default-free asset paying deterministic flows \\(C_{t_i}\\) priced with the family of discount bonds?",
        a="\\[A_{t_0}=\\sum_iC_{t_i}B(t_0,t_i)\\]"
          "Multiply each flow by the present value of 1 unit of money at that date and sum. For a coupon bond the last flow also includes the principal."),
    "c04-033": dict(
        q="Express the discount bond price in terms of the family of forward rates and derive it.",
        a="For each consecutive pair \\(1+F(t_0,t_{i-1},t_i)\\delta=B(t_0,t_{i-1})/B(t_0,t_i)\\). Substitute successively, with \\(B(t_0,t_0)=1\\):"
          "\\[B(t_0,t_n)=\\frac{1}{(1+F(t_0,t_0,t_1)\\delta)\\cdots(1+F(t_0,t_{n-1},t_n)\\delta)}\\]"
          "If all bond prices are known the forward rates are determined (and vice versa)."),
    "c04-034": dict(
        q="What is the first forward rate \\(F(t_0,t_0,t_1)\\) equal to?",
        a="Since it applies to a loan contracted at t<sub>0</sub> and starting at t<sub>0</sub>, it is the <b>spot rate</b>: \\(1+F(t_0,t_0,t_1)\\delta=1+L_{t_0}\\delta=1/B(t_0,t_1)\\). "
          "Modeling forward rates means modeling the yield/discount curve."),
    "c04-035": dict(
        q="FRA quote: 3×9 4.90/4.95. A client wants to lock in paying fixed for 6 months starting in 3 months on \\$1mn. What does it do, and what is the settlement amount?",
        a="It <b>buys</b> '3s against 9s' and pays 4.95. Net settlement (in month 3):"
          "\\[1{,}000{,}000\\frac{(L_3/100-0.0495)\\frac12}{1+\\frac12L_3/100}\\]"
          "\\(L_3\\): the 6-month Libor observed in 3 months. For the FRA seller too the reference rate is Libor; it does not change.",
        ex="Quote series: 1×4, 2×5, 3×6… (3-month); 1×7, 2×8, 3×9… (6-month). The first number is the start month, the second the end month."),
    "c04-036": dict(
        q="What are strips and how are they created? Into how many pieces is a 10-year gilt split?",
        a="Each coupon payment and the principal of a coupon government bond split into separately traded zero-coupon pieces; they can be reconstituted. The closest real-world counterpart of the default-free discount bond. "
          "Only designated dealers can strip/reconstitute; strippable bonds are designated by the authority (US Treasury, Bank of England). 10-year gilt → 20 coupons + principal = <b>21</b> zero-coupon bonds.",
        ex="Coupon dates must be common so that coupon strips of different bonds are interchangeable → liquidity rises (footnote 15)."),
    "c04-037": dict(
        q="Compress Chapter 4 into one chain: forward loan → FRA → ED futures → discount curve.",
        a="Forward loan = long loan + short deposit (\\(1+F\\delta=B_1/B_2\\)). Drop the principal and the credit risk (add a Libor deposit at t<sub>1</sub>) → FRA = interest exchange \\(N(L-F)\\delta\\). "
          "Make it homogeneous, cash-settle it, quote it linearly as 100 − rate → ED futures. Multiply the forward rates: \\(B(t_0,t_n)=\\prod1/(1+F\\delta)\\) → the discount curve."),
    "c04-038": dict(
        q="Variation: if you <b>sell</b> an FRA (receive fixed, pay floating), what contractual equation do you get and whose hedge is it?",
        a="Sell FRA = fixed-rate deposit (t<sub>1</sub>→t<sub>2</sub>) + floating-rate loan. Locks the deposit rate for someone who will receive a floating return in the future (e.g., a company placing cash at t<sub>1</sub>); mind the Libid asymmetry."),
    "c04-039": dict(
        q="Variation: \\(L^1=4\\%\\) (3 months, 90 days), \\(L^2=5\\%\\) (6 months, 180 days). Roughly what is the 3×6 forward rate? Where is the forward relative to spot on an upward-sloping curve?",
        a="\\(1+F\\cdot\\frac{90}{360}=\\frac{1+0.05\\cdot0.5}{1+0.04\\cdot0.25}=\\frac{1.025}{1.01}\\Rightarrow F\\approx5.94\\%\\). "
          "On an upward-sloping curve the forward rate is <b>above</b> both spot rates; 'long rate ≈ average of the short rate and the forward'."),
    "c04-040": dict(
        q="Exercise: 1 ED contract bought at 94.13. Settlement prices 94.23, 94.03, 93.93, 93.43, 93.53. Daily MtM and total?",
        a="1 bp = \\$25. Changes: +10, −20, −10, −50, +10 bp → +\\$250, −\\$500, −\\$250, −\\$1,250, +\\$250. Total <b>−\\$1,500</b> (= (93.53 − 94.13) × 2500). "
          "Interest effect on the margin account: computed by applying the spot rate (6.9%) to daily balances; do it yourself."),
    "c04-041": dict(
        q="Exercise: a treasurer borrowed for 3 months at 6.73% and lent for 6 months at 7.87%, \\$38mn. 3×6 quotes: A 6.92–83, B 6.87–78, C 6.89–80. Risk, break-even forward, best FRA, settlement if Libor fixes at 6.09?",
        a="Risk: the 3-month refunding rate rising in 3 months. Break-even: \\((1+0.0787\\cdot\\frac12)=(1+0.0673\\cdot\\frac14)(1+F\\frac14)\\Rightarrow F\\approx8.86\\%\\). "
          "<b>Buy</b> the FRA (pay fixed) → lowest offer: <b>Bank B, 6.87%</b> (offer first under the London convention). "
          "Libor 6.09%: \\(38m\\frac{(0.0609-0.0687)\\cdot\\frac14}{1+0.0609\\cdot\\frac14}\\approx-\\$73{,}000\\) → the treasurer pays (but cash borrowing becomes cheaper).",
        ex="1/4 used instead of the day count; recompute with actual days."),
    "c04-042": dict(
        q="Exercise: 3m Libor 3.2% (92 days); 3×6 3.3–3.4; 6×9 3.6–3.7 (90 days each). Synthetic 9-month fixed loan and its cost?",
        a="Take a 3-month loan + <b>buy</b> the 3×6 and 6×9 FRAs (offers: 3.4 and 3.7). "
          "\\((1+0.032\\tfrac{92}{360})(1+0.034\\tfrac{90}{360})(1+0.037\\tfrac{90}{360})=1.02615\\) → over 272 days, annual ≈ <b>3.46%</b> (ACT/360, simple)."),
    "c04-043": dict(
        q="Exercise: the BBA will remove weak Japanese banks from the yen Libor panel and add strong ones. How do you profit regardless of market direction?",
        a="Yen Libor is expected to fall not in absolute terms but <b>relative to</b> Tibor → <b>pay Libor, receive Tibor</b>: <b>sell</b> a yen Libor FRA (receive fixed, pay Libor) + <b>buy</b> a Tibor FRA of the same tenor (pay fixed, receive Tibor). "
          "The fixed legs and parallel rate moves largely cancel; what remains is the (Tibor − Libor) spread, and the only key variable is the BBA decision. "
          "In the actual event Libor fell 8 bp in one day and the spread widened from 17 bp to ~22 bp; dealers who bet that Japanese banks would stay on the panel and were short the spread lost.",
        ex="Always check the buy/sell direction by drawing, according to which rate minus which defines the spread."),
    "c04-044": dict(
        q="Weekly application: pick two tenors on the TL rate curve (e.g., TLREF futures or TL repo/deposit rates). Compute the implied forward rate with \\(1+F\\delta=(1+L^2\\delta_2)/(1+L^1\\delta_1)\\) and build a synthetic fixed-rate TL borrowing with an 'FRA strip'.",
        a="Open-ended. Check: the forward rate should be above both spot rates on an upward-sloping curve, below them on a downward-sloping one. Note the convention (ACT/365?) and source of the rates you used."),
}
