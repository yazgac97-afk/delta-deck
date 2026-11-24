TITLE = "Introduction to swap engineering"

DIAG_TEXT = {
    "t0'da yapılan, t1→t2 Libor kredisi (değeri hep 0)": "Libor loan made at t0 (value always 0)",
    "t1'de yenile": "roll over at t1",
    "t2'de yenile": "roll over at t2",
    "Toplam: Libor flat ödeyen FRN (ihraççı gözünden)": "Sum: FRN paying Libor flat (issuer's view)",
    "Hisse yatırımı: N yatır, her dönem kazanç/zararı realize et": "Equity investment: invest N, realize gain/loss each period",
    "Risksiz Libor kredisi ('sıfır')": "Default-free Libor loan ('zero')",
    "Hisse swapı: hisse getirisini al, Libor öde": "Equity swap: receive equity return, pay Libor",
    "Riskli kuponlu tahvil + yenilenen Libor kredisi": "Defaultable coupon bond + rolled Libor loan",
    "temerrütte: elde batık tahvil, krediyi öde": "on default: left with defaulted bond, repay the loan",
    "Ödeyici faiz swapı: s öde, Libor al": "Payer IRS: pay s, receive Libor",
    "CDS (koruma satıcısı)": "CDS (protection seller)",
    "temerrütte $-(1+s\\delta)N$, batık tahvili al": "on default $-(1+s\\delta)N$, take the defaulted bond",
    "Sabit ödemeler: ½·7%·1m = 35,000": "Fixed payments: ½·7%·1m = 35,000",
    "Değişken alımlar: ½·L·N (başta belirlenir, sonda ödenir)": "Floating receipts: ½·L·N (set in advance, paid in arrears)",
    "Ödeyici swap + başta/sonda ±N ekle": "Payer swap + add ±N at start/end",
    "Uzun FRN (Libor flat)": "Long FRN (Libor flat)",
    "Kısa par kuponlu tahvil (kupon s)": "Short par coupon bond (coupon s)",
    "AAA FRN al: Libor − 10 bp": "Buy AAA FRN: Libor − 10 bp",
    "Swap sat: sabit s al, Libor öde": "Sell swap: receive fixed s, pay Libor",
    "Sentetik AAA kuponlu tahvil (kupon s − 10 bp)": "Synthetic AAA coupon bond (coupon s − 10 bp)",
    "FRA (t0'da, t2'de ödenir): sabit F(t0,t1)": "FRA (at t0, paid at t2): fixed F(t0,t1)",
    "Swap'ın t2 dilimi: sabit s": "Swap's t2 slice: fixed s",
    "FRA al − swap dilimi = bilinen akış, PV ≠ 0": "Buy FRA − swap slice = known flow, PV ≠ 0",
    "Döviz (currency) swapı": "Currency swap",
    "anaparalar AYNI kurla geri değişilir": "principals re-exchanged at the SAME rate",
    "ara faiz yok; geri değişim forward kurla": "no interim interest; re-exchange at the forward rate",
    "Tahvil ihracı (ihraççı)": "Bond issue (issuer)",
    "Alıcı swap: sabit %3.369 al (6.738m), Libor öde": "Receiver swap: receive fixed 3.369% (6.738m), pay Libor",
    "Net ≈ Libor + spread (değişken all-in-cost)": "Net ≈ Libor + spread (floating all-in cost)",
    "6a": "6m", "12a": "12m", "18a": "18m", "24a": "24m",
}

EN = {
    "c05-001": dict(
        q="According to Chapter 5, what single logic unifies all swaps?",
        a="Add to any asset a contract whose market risk (volatility) is <b>exactly zero</b>. The basket's risk stays the same as the original asset's, "
          "but its cash flow, regulatory, tax and balance-sheet characteristics change → more liquid, practical, convenient for hedging/pricing/administration. This is the move from cash security to swap."),
    "c05-002": dict(
        q="Why is the volatility of the forward Libor loan identically zero, while that of a forward loan at a fixed rate \\(F_{t_0}\\) is not?",
        a="Libor loan: \\(\\frac{(1+L_{t_1}\\delta)100}{1+L_{t_1}\\delta}=100\\), exactly matching the 100 at t<sub>1</sub> → \\(\\text{Vol}(V_t)\\equiv0\\). Even if the forward rate changes, \\(\\frac{(1+F_{t_0+\\Delta}\\delta)100}{1+F_{t_0+\\Delta}\\delta}=100\\). "
          "In the fixed-\\(F_{t_0}\\) contract, \\(\\frac{(1+F_{t_0}\\delta)100}{1+F_{t_0+\\Delta}\\delta}\\neq100\\) because generally \\(F_{t_0}\\neq F_{t_0+\\Delta}\\). The zero property is <b>specific to Libor contracts</b>."),
    "c05-003": dict(
        q="When \\(S_t+V_t\\) (asset + 'zero') is formed, what changes about the asset and what doesn't?",
        a="Unchanged: volatility and correlation (\\(\\text{Vol}(S+V)=\\text{Vol}(S)\\)). Changed: (1) it can go off balance sheet (nothing was bought with cash), "
          "(2) registration features (what is bought is a derivative of the asset), (3) regulatory and tax treatment, (4) no upfront cash needed → far more liquid."),
    "c05-004": dict(
        q="What are the four advantages of swaps (Remarks 1–4)?",
        a="(1) A US Treasury or US stock can only be bought in the US; a swap can be done anywhere (only cash is settled). "
          "(2) A natural extension of the trader's daily work: <b>funding</b> the asset with a Libor loan = adding the 'zero'. "
          "(3) No default risk since nobody lends (counterparty risk remains). (4) Accounting, tax and regulatory treatment can be more favorable."),
    "c05-005": dict(
        q="Draw: the vertical sum of n Libor loans of the same tenor starting at different times. What are its two interpretations and its value?",
        a="(1) An <b>FRN</b> paying Libor flat: its value \\(V^1_t+\\dots+V^n_t=0\\) (net, since the principal was received). (2) A sequence of money-market loans rolled over each period."),
    "c05-006": dict(
        q="Equity portfolio (invest N, dividend d, take each period's gain/loss, get N back at the end) + Libor loan = ? What is exchanged in the swap?",
        a="The principals cancel; at each \\(t_i\\), \\((\\Delta S_{t_i}+d)\\delta N\\) is exchanged for \\(L_{t_{i-1}}\\delta N\\). Equivalently "
          "\\(\\Delta S_{t_i}\\delta N\\) for \\((L_{t_i}-d_i)\\delta N\\). \\(d_i\\) is the unknown dividend yield → the market quotes it as the <b>equity swap spread</b> (expected dividends + supply-demand). No upfront payment."),
    "c05-007": dict(
        q="What does the equity swap structure imply about the market's expectation of the equity portfolio's periodic change?",
        a="\\[E^{P}_t[\\Delta S_{t_i}]=L_{t_{i-1}}-d_{t_i}\\]"
          "Normally proven with the fundamental theorem of asset pricing and the risk-neutral probability; swap engineering gives the same result."),
    "c05-008": dict(
        q="Why can the swap spread in a commodity swap deviate from zero?",
        a="Because of the commodity's <b>convenience yield</b> (the counterpart of a stock's dividend) or short-term supply-demand imbalances. Structure: pay the capital gain, receive the capital loss and Libor + d."),
    "c05-009": dict(
        q="What special difference does a cross-currency swap built by treating the exchange rate as a 'commodity' have?",
        a="The notionals are usually <b>exchanged</b> at the start and re-exchanged at maturity (Figure 5-4). Structure: capital gain on the currency + that currency's interest rate (foreign Libor) against capital loss + Libor."),
    "c05-010": dict(
        q="Defaultable coupon bond + rolled Libor loan + (pay fixed s, receive Libor) IRS = ? Write the three elements of the CDS.",
        a="<b>CDS (protection seller = holder of the defaultable bond):</b> (1) receives \\(Sp_{t_0}=cds_{t_0}=c_{t_0}-s_{t_0}\\) on each payment date; "
          "(2) pays \\((1+s_{t_0}\\delta)N\\) as soon as default occurs; (3) in return takes <b>physical delivery</b> of the defaulted bond with face N."),
    "c05-011": dict(
        q="What are the two principles of designing a swap? The role of the swap spread?",
        a="(1) A pure exchange of cash flows → initial value <b>zero</b>, no additional net payment. (2) The contract specifies a <b>swap spread</b>/rate \\(s_{t_0}\\), set so that both parties accept the exchange with no upfront payment. "
          "If in the same currency only the <b>net</b> amount is paid."),
    "c05-012": dict(
        q="Why does a swap with zero initial value acquire positive/negative value over time? Give an example.",
        a="The flows depend on different risk factors (\\(x_{t_i}\\), \\(y_{t_i}\\)); as these change, one leg becomes worth more than the other. "
          "Example: receive 7% USD / pay 6% EUR. If USD rates later fall relative to EUR, receiving 7% USD becomes more valuable → the swap has positive value for the USD receiver, negative for the counterparty. "
          "Payment, price, holiday and similar details are set by ISDA documentation."),
    "c05-013": dict(
        q="Equity swap: N = \\$1mn, every 90 days, index 800 → 850, \\(L_{t_0}=5\\%\\), Libor − 20 bp. Flows at t<sub>1</sub>?",
        a="Equity leg: \\(1{,}000{,}000\\times\\frac{850-800}{800}=62{,}500\\). Libor leg: \\(1{,}000{,}000\\times(0.05-0.002)\\times\\frac{90}{360}=12{,}000\\). "
          "The notional can be reset each period or a fixed N can be chosen."),
    "c05-014": dict(
        q="What does an index-for-index equity swap (pay S&P 500, receive Nikkei/FTSE) provide? Its advantage over futures?",
        a="No upfront premium. The same position can be built by selling S&P futures and buying the other index's futures, but the swap simplifies index tracking (no roll and MtM). "
          "It references the index directly, so <b>no tracking error</b>; the same position cannot be built by selling and buying the stocks."),
    "c05-015": dict(
        q="Why does a refinery use commodity swaps? The Japanese oil companies example?",
        a="A refinery buys crude and sells products → it wants to lock a fixed crude price: <b>receive the floating oil price, pay a fixed price per barrel</b>. "
          "Japanese companies are naturally short crude and long products; long heavy oil products and short light ones → a swap market of Singapore light products vs Japanese heavy products; a cash-settled 'paper balance' market."),
    "c05-016": dict(
        q="How does a swap exchanging the flows of two different credits (Figure 5-10) give a CDS?",
        a="(a) A 4-year flow paying Libor + credit spread, where everything is lost on default (zero recovery); (b) a default-free 6-month Libor flow. "
          "Summing vertically the Libors cancel → receive the spread, pay the principal on default = <b>CDS</b>."),
    "c05-017": dict(
        q="Define a plain vanilla interest rate swap. Who is the buyer?",
        a="A commitment starting at t<sub>0</sub> to exchange interest on notional N on dates \\(\\{t_1..t_n\\}\\). The <b>buyer</b> pays fixed \\(s_{t_0}N\\delta\\) and receives floating \\(L_{t_i}N\\delta\\); "
          "\\(L_{t_i}\\) is set on the reset dates \\(\\{t_0..t_{n-1}\\}\\). Maturity \\(m=n\\delta\\) years."),
    "c05-018": dict(
        q="Draw: \\$1mn, 2 years, 7% fixed (semiannual) against 6-month Libor. Which flows are known at t<sub>0</sub>? What does 'paid in arrears' mean?",
        a="Four fixed payments × \\(\\tfrac12\\times7\\%\\times1m=35{,}000\\), known at t<sub>0</sub>. Floating: \\(\\tfrac12L_{t_i}N\\); only \\(L_{t_0}\\) is known, the others are learned over time. "
          "\\(L_{t_i}\\) is observed at \\(t_i\\) but paid at \\(t_{i+1}\\) → <b>paid in arrears</b>."),
    "c05-019": dict(
        q="What is the terminology of swap buyer/seller, payer/receiver, long/short? How is the swap rate decomposed?",
        a="Fixed payer = <b>buyer = payer = long the swap</b> (the client locking the rate, buying 'protection', similar to FRA terminology). Fixed receiver = <b>seller = receiver = short</b>. "
          "Swap rate = <b>benchmark rate</b> (usually the government bond of the same maturity) + <b>swap spread</b>."),
    "c05-020": dict(
        q="What are the two ways for a company that wants to raise its floating-rate debt share from 30% to 50–55%?",
        a="(1) Issue CP and roll it at maturity (a \\$700mn CP program). (2) Issue medium-term fixed-rate notes (MTN) and swap the rate to floating. "
          "The existence of swaps links rates in the CP and MTN markets."),
    "c05-021": dict(
        q="In which three respects does a currency swap differ from an interest rate swap?",
        a="(1) The flows are in <b>different currencies</b> → two yield curves in pricing. (2) Mostly <b>floating against floating</b>. "
          "(3) Principals are exchanged at the start and re-exchanged at maturity (no issue in an IRS, since it is the same currency)."),
    "c05-022": dict(
        q="Currency swap: USD notional 1mn, USD/EUR 0.95, spread 6 bp (on the USD leg), \\(L^{\\$}=3\\%\\), \\(L^{€}=3.5\\%\\), quarterly. First exchange flows?",
        a="USD: \\(1{,}000{,}000(0.03+0.0006)\\tfrac14=\\$7{,}650\\). EUR: \\(0.95(1{,}000{,}000)(0.035)\\tfrac14=€8{,}312.5\\). The principals are linked by \\(e_{t_0}N^{\\$}=M^{€}\\)."),
    "c05-023": dict(
        q="What is a basis swap? Why does Fannie Mae use one?",
        a="An exchange of two <b>floating</b> rates in the same currency; one is usually a non-Libor rate. Fannie Mae borrows at USD Libor and lends at the US discount rate → basis risk. "
          "With a discount/Libor basis swap it <b>receives Libor, pays the discount rate</b>; receipts and payments become tied to the same risk."),
    "c05-024": dict(
        q="What is an asset swap (narrow sense) and what does it give the investor?",
        a="An exchange of a defaultable par bond's fixed coupons for 6-month Libor + spread \\(s_{t_0}\\). The investor keeps the bond but exits the fixed-rate risk: "
          "<b>issuer risk remains, fixed-rate risk goes</b>. The spread is computed relative to the relevant fixed swap rate. The credit risk stays with the bondholder."),
    "c05-025": dict(
        q="Swap quoting conventions: how are USD, Australian and EUR swaps quoted? Day count?",
        a="USD: <b>spread</b> over Treasuries. Australia: spread over bond <b>futures</b>. EUR: the swap <b>rate</b>. Quotes are sometimes annual, sometimes semiannual. "
          "Day count: USD usually ACT/360, EUR 30/360."),
    "c05-026": dict(
        q="In which two ways can an interest rate swap be reverse engineered?",
        a="(1) <b>Horizontal:</b> split into the two sequences of fixed and floating flows; each is tied to a bond. "
          "(2) <b>Vertical:</b> slice the exchange at each payment date; each slice resembles an in-arrears FRA, but the fixed rate is the same in all slices."),
    "c05-027": dict(
        q="Horizontal decomposition: add ±N at the start and end. What is the contractual equation?",
        a="\\[\\text{Long swap (payer)}=\\text{short a par bond with coupon }s_{t_0}+\\text{long an FRN paying Libor flat}\\]"
          "The bond's credit risk must equal that of a Libor-based loan."),
    "c05-028": dict(
        q="An AAA entity issues only a 3-year FRN paying Libor − 10 bp. How do you build a <b>synthetic coupon bond</b> of this entity for a client?",
        a="\\[\\text{Long par bond (coupon }s_{t_0}-10bp)=\\text{sell swap (receive }s_{t_0}\\text{, pay Libor)}+\\text{long FRN (Libor}-10bp)\\]"
          "The Libor payments cancel, leaving fixed \\(s_{t_0}-10\\) bp. The −10 bp reflects the issuer's AAA quality (before 2007–08, AAAs had negative spreads to Libor)."),
    "c05-029": dict(
        q="Show that an FRN's (Libor flat) present value on a reset date is N (δ = 1, 3 periods).",
        a="Start from the last term: \\(\\frac{L_{t_2}N+N}{(1+L_{t_0})(1+L_{t_1})(1+L_{t_2})}=\\frac{N}{(1+L_{t_0})(1+L_{t_1})}\\). Add the previous term → \\(\\frac{N}{1+L_{t_0}}\\), then the first → <b>N</b>. "
          "Not even forward rates are needed. Not valid between reset dates (the Libor observed since the last reset is used, footnote 19)."),
    "c05-030": dict(
        q="How do you find the swap rate from FRA rates (horizontal method)?",
        a="Discount the PV of the fixed leg using FRA rates in place of the unknown Libors and set it equal to FRN = N:"
          "\\[\\frac{s N}{1+F(t_0,t_0)}+\\frac{sN}{(1+F_0)(1+F_1)}+\\frac{sN+N}{(1+F_0)(1+F_1)(1+F_2)}=N\\]"
          "N cancels and \\(s_{t_0}\\) is solved."),
    "c05-031": dict(
        q="Why is substituting \\(F(t_0,t_i)\\) for the unknown \\(L_{t_i}\\) a 'very delicate' operation? Why is it allowed here?",
        a="The formulas are nonlinear in \\(L\\); even if \\(F=E^{P^*}_{t_0}[L]\\), by Jensen's inequality "
          "\\(E\\left[\\frac1{1+L\\delta}\\right]\\gt\\frac1{1+E[L]\\delta}\\), i.e., the expectation cannot be moved inside the nonlinear formula. "
          "It is allowed here because the forward rate is the price the market <b>pays</b> at t<sub>0</sub> for that Libor. General framework: risk-neutral and forward measures (Chapters 11–12)."),
    "c05-032": dict(
        q="Vertical decomposition: why is each swap slice not a valid FRA on its own?",
        a="Generally \\(F(t_0,t_i)\\neq s_{t_0}\\). Buy the FRA, sell the swap slice → the Libors cancel but the fixed rates don't → a known flow remains, with PV \\(B(t_0,t_2)[F(t_0,t_1)-s_{t_0}]\\delta N\\neq0\\). "
          "Since the new FRA is worth zero, the swap slice's PV is not zero; the slice becomes tradable if a missing t<sub>0</sub> flow of this amount is added. "
          "\\(s_{t_0}\\) is the fair price for the <b>average</b> of the Libor risks."),
    "c05-033": dict(
        q="From the vertical decomposition, derive the general formula linking the swap rate to FRA rates.",
        a="The slices' PVs are not individually zero but their sum is: \\(\\sum_iB(t_0,t_i)[F(t_0,t_{i-1})-s_{t_0}]\\delta N=0\\)."
          "\\[s_{t_0}=\\frac{\\sum_{i=1}^nB(t_0,t_i)F(t_0,t_{i-1})}{\\sum_{i=1}^nB(t_0,t_i)}\\]"
          "The swap rate is the discount-factor-weighted <b>average</b> of FRA rates. Used routinely throughout the book."),
    "c05-034": dict(
        q="What is the general summary of the uses of swaps?",
        a="Cash flows arise from assets, liabilities and commitments → a swap is the standard, liquid and cheap <b>alternative</b> to buying and selling cash assets: the flows the asset generates are traded instead of the asset itself. "
          "Zero initial value and very liquid → cheap for position taking, hedging and risk management."),
    "c05-035": dict(
        q="What are the uses of equity swaps in fund management and tax?",
        a="<b>Fund management:</b> holding a basket of stocks to track an index is complex; futures require roll + MtM. Equity swap: pay Libor ± spread, receive the S&P 500 return (n years). "
          "<b>Tax:</b> selling a stock with large gains triggers capital gains tax; keep the stock, pay the gain + dividends, receive Libor + spread → equivalent to selling it and placing the cash in an interbank deposit."),
    "c05-036": dict(
        q="Kospi 200 example: how does an equity swap get around foreign investment limits? Which three constraints does it solve?",
        a="Foreigners could hold only up to 15% of open interest, the allocation vanished at expiry, and positions could not be rolled. A master swap agreement with the Korean broker's offshore affiliate/SPV; "
          "the swaps replicate the futures, are between two non-resident parties and booked abroad → the limit does not apply. The Korean firm hedges for its own account with futures (as a resident, no limit). "
          "Constraints solved: (1) ownership, (2) trading, (3) rolling."),
    "c05-037": dict(
        q="When short-selling stocks is banned in Taiwan/Korea, how does a convertible bond arbitrageur get short?",
        a="An equity swap with a natural holder of the stock: the CB trader pays the stock return to the holder (short the swap), the holder converts its long stock into a long swap and lends the physical shares to the CB trader for hedging. "
          "At maturity (usually 1 year) the shares are returned and the swap is cash settled. Hedging the CB's embedded option requires a constantly changing short position."),
    "c05-038": dict(
        q="How do you 'strip' the credit risk out of a defaultable coupon bond? What is the result called?",
        a="The bond's return depends on two risks: the credit spread and interest rates. With an asset swap, pay the fixed swap rate and receive Libor → rate risk goes, credit risk remains. Result: the <b>asset swap spread</b>."),
    "c05-039": dict(
        q="What three spread trades can be built with swaps? The benefit of turning every product into a 'spread product'?",
        a="(1) Pay fixed s for n periods, receive Libor. (2) Two floating rates in the same currency: pay Libor, receive another rate (basis swap). (3) Two floating rates in different currencies (currency swap). "
          "Benefit: lower credit risk, zero initial value, easier valuation."),
    "c05-040": dict(
        q="How can governments use interest rate swaps in debt management? The risk in the France example?",
        a="To adjust the average maturity (duration) of debt and lower interest cost. France considered using up to €150 billion of swaps to markedly shorten the average maturity (~6 years 73 days) of €644.8 billion of debt. "
          "Risk: government OTC derivative trading could distort spreads, banks could front-run the government's positions; 'if it spread to the market at once it would be a terrible mess'."),
    "c05-041": dict(
        q="Why was LIFFE's swap-referenced 'Libor Financed Bond' future designed?",
        a="To avoid the <b>short squeeze</b> in the DTB Bund future (the cheapest-to-deliver bond's price was being inflated near settlement). "
          "It references the ISDA benchmark swap rate instead of a basket of bonds and is <b>cash settled</b> → no squeeze; it replicates the convexity of a swap position, reducing basis risk."),
    "c05-042": dict(
        q="What are the four practical complications in swapping new issues?",
        a="(1) Fees, commissions, expenses → not the coupon but the <b>all-in cost</b>. (2) Money market (ACT/360), bond (30/360 annual/semiannual) and swap quoting conventions differ → conversion needed. "
          "(3) Credit risk: the issuer's credit spread differs from the swap spread. (4) How to reach sub-Libor funding with a swap."),
    "c05-043": dict(
        q="Shinhan Bank: \\$200mn, 3 years, 4% coupon, reoffer 99.659, fee 20 bp, expenses \\$75,000. Net proceeds and fixed all-in cost?",
        a="Proceeds = \\(200m(0.99659-0.0020)-75{,}000=198{,}843{,}000\\). IRR: \\(198.843m=\\frac{8m}{1+y}+\\frac{8m}{(1+y)^2}+\\frac{208m}{(1+y)^3}\\Rightarrow y\\approx\\) <b>4.209%</b> (30/360). Not the 4% coupon; this is the true cost."),
    "c05-044": dict(
        q="Swap the Shinhan issue to floating: 3-year receiver swap at 3.341% (semiannual 30/360). Annual equivalent, fixed receipt and shortfall?",
        a="\\((1+r)=(1+0.03341/2)^2\\Rightarrow r=3.369\\%\\) → annual \\(200m\\times0.03369=6{,}738{,}000\\). Coupon 8m → shortfall \\(1{,}262{,}000\\). "
          "To cover it the issuer pays Libor + spread. Book: ~66 bp on a 30/360 basis (≈ coupon − swap rate), <b>~60 bp</b> after converting to the ACT/360 Libor convention; the market report said 63 bp (difference: 12-month Libor used for simplicity).",
        ex="Check: 1,262,000 / 200m = 63.1 bp; 4% − 3.341% = 65.9 bp. Watch which rate you equate to what."),
    "c05-045": dict(
        q="A-rated UK entity: \\$100mn, 2 years, 6% coupon, issue price 100¾, commission 1¼, expenses \\$75,000. Net proceeds and IRR? What does it do next?",
        a="\\((100.75-1.25)/100\\times100m=99.5m\\); after expenses <b>99,425,000</b>. IRR: \\(99.425m=\\frac{6m}{1+y}+\\frac{106m}{(1+y)^2}\\Rightarrow y\\approx\\) <b>6.315%</b>. "
          "Then it <b>sells</b> a swap (receive fixed 5.46%, pay Libor) → roughly USD Libor + 54 bp; then converts USD floating to GBP floating with a currency swap.",
        ex="The book's equation (66) shows the coupon as '60,000'; it should be 6,000,000."),
    "c05-046": dict(
        q="What do negative pledge, pari passu and cross default mean?",
        a="<b>Negative pledge:</b> these investors are not made worse off if the issuer later improves the risk of other bonds. "
          "<b>Pari passu:</b> no investor in this bond is advantaged over another. <b>Cross default:</b> if the issuer defaults on another bond, this bond is in default too even if its maturity is far off."),
    "c05-047": dict(
        q="If a payment date falls on a holiday, how do bond and swap conventions differ? Consequence?",
        a="Bond: moves to the first business day, <b>the amount does not change</b>. Swap: moves to the next business day (previous one if that is in the next month) and <b>the amount is adjusted for the actual day count</b>. "
          "When a swap hedges a bond portfolio, dates and amounts may not match exactly. Also, swap rates seen on screens may be valid only for the best clients."),
    "c05-048": dict(
        q="Draw and compare: currency swap vs FX swap. Why does one re-exchange principals at the same rate and the other at a different rate?",
        a="Currency swap: principals exchanged at \\(e_{t_0}\\), Libor interest paid in both currencies in the interim, re-exchanged at maturity at the <b>same</b> \\(e_{t_0}\\). "
          "FX swap: no interim interest, re-exchange at \\(f_{t_0}=e_{t_0}\\frac{1+L^{USA}\\delta}{1+L^{EUR}\\delta}\\). "
          "In the currency swap the interest differential is paid explicitly through interim payments; in the FX swap it is embedded in the maturity exchange rate."),
    "c05-049": dict(
        q="From an engineering point of view, what do a currency swap and an FX swap resemble?",
        a="Currency swap ≈ an exchange of two <b>FRNs</b> in different currencies (no credit risk). FX swap ≈ an exchange of two <b>zero-coupon bonds</b> in different currencies. "
          "Since future Libors are unknown, their risk profiles differ slightly."),
    "c05-050": dict(
        q="What are a par swap, accrual swap, commodity-linked IRS, crack spread swap, extendible swap and power Libor swap?",
        a="<b>Par swap:</b> the standard IRS computed with an exchange of 100 nominal at start/end. <b>Accrual:</b> Libor + spread accrues only while Libor is within a band. "
          "<b>Commodity-linked IRS:</b> a fixed rate tied to a commodity price against Libor (an oil buyer: the fixed rate it pays falls as oil rises). "
          "<b>Crack spread:</b> the refinery pays the floating product price, receives crude + a fixed margin. <b>Extendible:</b> one party may extend the maturity. <b>Power Libor:</b> Libor²/³ minus a fixed rate, against floating."),
    "c05-051": dict(
        q="Define PV01 and DV01.",
        a="<b>PV01:</b> the present value, with Libor/forward rates, of an annuity of 0.0001 paid at the \\(t_i\\): \\(PV01=\\sum_{i=1}^n\\frac{(.01)\\delta}{\\prod_{j=1}^i(1+L_{t_j}\\delta)}\\) (divide by 100 for 1 bp sensitivity). "
          "<b>DV01:</b> the dollar value of a 1 bp change in yield: \\(DV01=m\\times(\\text{bond price})\\times(.01)\\); m is the modified duration. The price is always the <b>dirty</b> price (clean + accrued)."),
    "c05-052": dict(
        q="Chapter 5's conclusion: why can swapping returns be better than buying and selling securities? (three reasons)",
        a="(1) A sale/purchase generates cash that must be managed. (2) The security may be illiquid, hard to sell. (3) If needed again after selling, there is a search cost: can it be found, at what price, with what commission? "
          "Swaps remove the use of cash, reduce two trades to one and eliminate potential credit risk."),
    "c05-053": dict(
        q="Compress Chapter 5 into one sentence and one formula.",
        a="Sentence: <b>Every swap = an asset + a Libor FRN whose value is always zero; the principals cancel, leaving 'receive the asset's return, pay Libor'.</b> "
          "Formula: \\(s_{t_0}=\\dfrac{\\sum B(t_0,t_i)F(t_0,t_{i-1})}{\\sum B(t_0,t_i)}\\) (and since FRN = par, \\(s=\\frac{1-B(t_0,t_n)}{\\sum B(t_0,t_i)}\\), δ = 1)."),
    "c05-054": dict(
        q="Variation: if FRN = N, write the swap rate using only discount factors (δ = 1). Why is this consistent with (54)?",
        a="Fixed leg = par bond: \\(s\\sum B_i+B_n=1\\Rightarrow s=\\frac{1-B_n}{\\sum_iB_i}\\). In (54) \\(B_iF_{i-1}=B_{i-1}-B_i\\) (because \\(1+F_{i-1}=B_{i-1}/B_i\\)); the numerator telescopes: \\(\\sum(B_{i-1}-B_i)=1-B_n\\). Same result.",
        ex="With Exercise 4 data (mid prices f0=8.11, f1=9.02, f2=10.14): B1≈0.9250, B2≈0.8485, B3≈0.7703 → 3-period swap rate ≈ 9.03%."),
    "c05-055": dict(
        q="Variation: compare an asset swap and a CDS with contractual equations. Which leg makes the difference?",
        a="Asset swap = defaultable bond + (pay fixed, receive Libor) IRS → receive Libor + spread, <b>you still hold the bond</b> (credit risk + principal funding). "
          "CDS = defaultable bond + IRS + <b>Libor loan</b> (add the funding too) → the principals cancel, only the spread and the default payment remain. The difference: whether the 'zero' Libor loan is added."),
    "c05-056": dict(
        q="Weekly application: pick a recent Turkish Eurobond issue (Treasury, bank or corporate). Compute the fixed all-in cost (IRR) with coupon, issue price and estimated fees; find the floating all-in cost (SOFR + spread) with the USD swap rate of the same maturity.",
        a="Steps: net proceeds = amount × (price/100 − fee) − expenses → IRR → the spread covering the coupon–swap rate gap → day-count conversion (30/360 ↔ ACT/360). "
          "Compare the result with the issuer's CDS level.",
        ex="Open-ended; note the source of the data you used."),
    "c05-057": dict(
        q="Weekly application: a company borrowed in USD but has TL revenue. Compare the choice between a currency swap and a (rolled) FX swap with contractual equations: where is the interest differential paid in interim payments, and where in the maturity rate?",
        a="Currency swap: receive USD Libor/SOFR, pay TL floating (or fixed), principals re-exchanged at the same rate → interest differential in interim payments. "
          "Rolled FX swap: the interest differential embedded in the forward rate at each maturity + repricing (roll) risk. For long-dated debt a currency swap provides maturity matching."),
    "c05-058": dict(
        q="Exercise: a company wants to borrow \\$10mn. EUR Libor 5.7%, USD Libor 6.7%; EUR-USD currency swap spread −90 bp for 2 years. Should it borrow USD directly or borrow EUR and swap?",
        a="Compare: the direct USD cost (USD Libor + the company's spread) vs borrowing in EUR (EUR Libor + EUR spread) + in the currency swap receive EUR Libor / pay USD Libor + spread. "
          "Write explicitly which leg the swap spread applies to and with what sign; if the synthetic USD cost is below the direct cost, go via EUR. The company's credit spread in the two markets drives the decision."),
}
