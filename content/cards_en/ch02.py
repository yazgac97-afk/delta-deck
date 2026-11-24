TITLE = "Concepts, markets and conventions"

DIAG_TEXT = {
    "Profesyonelin uzun pozisyonu (fonlanmış)": "The professional's long position (funded)",
    "Fiyat P": "Price P",
    "Net değer": "Net value",
    "Varlık − borç (eğim +1)": "Asset − loan (slope +1)",
    "Kısa pozisyon (ödünç menkul satılmış)": "Short position (borrowed security sold)",
    "Kazanç / zarar": "Gain / loss",
    "eğim −1": "slope −1",
    "Hedge: kısa tahvil + vadeli/benzer tahvil alımı": "Hedge: short bond + buy a futures/similar bond",
    "Tahvil fiyatı": "Bond price",
    "kısa tahvil": "short bond",
    "uzun (benzer/vadeli)": "long (similar/futures)",
    "net ≈ 0 (baz riski)": "net ≈ 0 (basis risk)",
}

EN = {
    "c02-001": dict(
        q="What two features define onshore (domestic) markets?",
        a="(1) <b>Reserve requirements</b> on deposits. "
          "(2) An official <b>registration process</b> for newly issued securities. Both have cost, liquidity and tax consequences."),
    "c02-002": dict(
        q="In the 10% reserve requirement example, why must the bank charge roughly 10% more on loans?",
        a="It pays interest on the full deposit (100) but can lend/place only 90 at interest; 10 sits interest-free at the central bank. "
          "This extra cost prevents a liquid wholesale money market where large amounts turn over."),
    "c02-003": dict(
        q="What two consequences does the registration process have from a financial engineering point of view?",
        a="(1) Issuance costs of registered securities are higher than those of bearer securities. "
          "(2) An issue that does not need registration discloses less information."),
    "c02-004": dict(
        q="What does the prefix <b>Euro</b> in 'Euromarket' mean?",
        a="Not Europe and not the euro currency. It means a market <b>outside</b> the official control of regulators and central banks regarding reserve requirements and registration. "
          "The two most important: the Eurocurrency and Eurobond markets."),
    "c02-005": dict(
        q="How does a Eurodollar deposit in New York differ from an onshore retail deposit?",
        a="It is an interbank-only market; the money never leaves the US. The deposit settles in <b>2 days</b> (same day onshore). "
          "With no reserve requirement, the <b>entire</b> 100 million can be lent on."),
    "c02-006": dict(
        q="What are the features of a Eurobond (according to the book)?",
        a="Sold in <b>bearer</b> form without official registration; less regulatory oversight; (when the book was written) no withholding tax. "
          "Primary market in London; secondary market/listing in Brussels, Luxembourg etc. Settled through Euroclear or Cedel."),
    "c02-007": dict(
        q="Give examples of instruments other than bonds and currencies marketed offshore. What is the onshore/offshore counterpart in derivatives?",
        a="Euro-equity, Euro-commercial paper (ECP), Euro medium-term notes (EMTN). "
          "In derivatives: offshore <b>non-deliverable forwards and swaps</b> versus onshore forwards and swaps."),
    "c02-008": dict(
        q="What is the main difference between an OTC market and an organized exchange? Example of a giant OTC market?",
        a="OTC developed spontaneously and has no formal organization (it is still supervised and uses standard documents from bodies such as ISDA and ICMA); contracts are flexible. "
          "An exchange is formal; products are homogeneous and contract specs more rigid. "
          "Example: the <b>interest rate swap market</b>, with the highest notional volume and very tight bid-ask spreads."),
    "c02-009": dict(
        q="What are the 4 steps of a trade on a traditional open-outcry exchange?",
        a="1) The client calls the broker and the order is written. 2) The order goes to the <b>booth</b> on the exchange floor. "
          "3) From the booth to the <b>pit</b> where it is traded. 4) Once executed, a verbal confirmation chain travels back to the client."),
    "c02-010": dict(
        q="How do spot and futures trades differ in terms of settlement?",
        a="Spot: the trade is done, confirmed, and cash and security change hands within a few days (settlement period). "
          "Futures: a position is taken and a small deposit (<b>initial margin</b>) is posted; settlement happens later, at contract expiry."),
    "c02-011": dict(
        q="What are the 3 basic services a futures/options exchange provides?",
        a="(1) A physical trading floor and pits, or an electronic platform. "
          "(2) A <b>clearinghouse</b> that becomes the true counterparty of every buyer and seller once the ticket is time-stamped. "
          "(3) Designing the needed contracts and providing a transparent, reliable trading environment."),
    "c02-012": dict(
        q="How does the clearinghouse reduce counterparty risk?",
        a="Until the ticket is stamped, the two pit traders are each other's counterparty; afterwards the clearinghouse becomes the single counterparty to <b>all</b> longs and shorts. "
          "It reduces risk further by dealing with <b>clearing members</b>, not with traders."),
    "c02-013": dict(
        q="A Eurodollar future settles at 98.75 on day T and at 98.10 on T+1. What happens to a long position?",
        a="The price fell 0.65 → a <b>loss</b> for the long. The position is marked to market and the clearing firm debits the client's balance by this amount.",
        ex="The settlement price is set by the exchange; it need not be the last traded price (footnote 5)."),
    "c02-014": dict(
        q="Why does daily mark-to-market exist?",
        a="No cash is paid when buying futures, only margin is posted. This leverage raises liquidity but is risky; the exchange revalues positions at the daily settlement price so that parties realize their gains/losses <b>every day</b>."),
    "c02-015": dict(
        q="What is open interest?",
        a="The number of futures contracts not yet closed by delivery, cash settlement or an offsetting position."),
    "c02-016": dict(
        q="List the differences between a market maker, a trader, a broker and a dealer.",
        a="<b>Market maker:</b> must buy and sell at the quoted prices (bid and ask); does not hold large inventory, nor for long. "
          "<b>Trader:</b> executes client orders and proprietary trades within position limits; does not make markets. "
          "<b>Broker:</b> holds no inventory, brings buyer and seller together; more <b>discreet</b> (a trader learns the client's identity). "
          "<b>Dealer:</b> quotes two-way prices and holds large inventory for longer than a market maker."),
    "c02-017": dict(
        q="What is the difference between a trading book and an investment portfolio?",
        a="The trading book exists because, when trading for clients, products must be held in inventory for short periods; it is hedged periodically. "
          "The investment portfolio is held for investment purposes."),
    "c02-018": dict(
        q="What are the roles of the risk manager, the regulator and the researcher/analyst?",
        a="<b>Risk manager:</b> evaluates and approves whether trades are within predetermined limits. "
          "<b>Regulator:</b> an important player; practitioners take <b>tax arbitrage</b> and <b>regulatory arbitrage</b> positions, and much of the engineering serves these needs. "
          "<b>Analyst/researcher:</b> does not trade, provides information; the analyst recommends buy/sell/hold on companies, the researcher makes macro forecasts."),
    "c02-019": dict(
        q="Describe the journey of an OTC trade through the front, middle and back office.",
        a="The trader writes the ticket and enters it in the front-office system → the <b>middle office</b> (same floor) does the first verification → "
          "the <b>back office</b> (another floor/building) does final verification, settlement instructions, payments, checks incoming cash, SWIFT messaging, and nostro and custody account reconciliation."),
    "c02-020": dict(
        q="What is the difference between a market order, a limit order and a stop-loss order?",
        a="<b>Market order:</b> the current quoted price. <b>Limit order:</b> executed if the stated price or better is available; its validity period must also be stated. "
          "<b>Stop-loss:</b> the position is closed automatically when the target price is reached."),
    "c02-021": dict(
        q="What are price out, quantity out and time out?",
        a="<b>Out-trade</b> errors on an open-outcry exchange: buyer and seller record different prices (price out), different quantities (quantity out; e.g., one says 'bought 100', the other 'sold 50'), "
          "or for options different expiries (time out). They are fixed after the session; missing trades are also settled by negotiation."),
    "c02-022": dict(
        q="What is the difference between settlement, clearing and custody?",
        a="<b>Settlement:</b> receiving the security and paying the money. <b>Clearing:</b> matching both parties' orders and finalizing the trade; a trade is complete only after clearing. "
          "<b>Custody:</b> keeping securities safely in selected depositories (custodian). FedWire, Euroclear and Cedel are securities clearing firms; CHIPS (US) and CHAPS (UK) are multilateral netting payment systems."),
    "c02-023": dict(
        q="What is DVP? What is the advantage of SWIFT?",
        a="<b>DVP (delivery versus payment):</b> in spot trades the security is delivered first, then cash is paid. "
          "<b>SWIFT:</b> a paperless messaging network owned by international banks; its advantage is the <b>standardization</b> of client/bank transfer, FX, loan and deposit messages."),
    "c02-024": dict(
        q="According to the book (2008), what are the 'regular way' settlement periods for US Treasuries, corporate/international bonds, CP, US stocks, Euro deposits and FX?",
        a="US Treasuries T+1 (same-day cash settlement also common at efficient firms); corporate and international bonds T+3; CP same day; US stocks spot T+3; "
          "Euromarket deposits T+2; FX T+2 (<b>spot date</b>). Cash settlement can be chosen for overnight borrowing.",
        ex="These are the rules at the time the book was written; check current settlement cycles in the relevant market."),
    "c02-025": dict(
        q="What do you need to interpret T+2 correctly? What do value date, deal date and effective date mean?",
        a="Settlement days are business days → you must know which <b>holiday convention</b> applies. "
          "<b>Value date:</b> the settlement day, when cash changes hands. <b>Deal date:</b> the day the swap contract is signed. "
          "<b>Effective date:</b> the later day the swap actually starts."),
    "c02-026": dict(
        q="How are interest rates quoted in the London money and FX markets, and in other centers? Give an example.",
        a="In London the <b>offer (ask)</b> comes first, then the bid: 5¼ – 5⅛. In other centers bid first, then ask: 5⅛ – 5¼. "
          "London Eurodollar rates are rounded to 1/16 or 1/32; many centers use two decimals."),
    "c02-027": dict(
        q="Why can decimalization be a problem for brokers/dealers?",
        a="The minimum bid-ask spread disappears; the spread can narrow to zero → lower trading profit, everything else equal."),
    "c02-028": dict(
        q="What is quoted? For stocks, bonds, T-bills, caps/floors/swaptions, and USD vs EUR swaps.",
        a="Stocks: price. Bonds: mostly price (two decimals per 100 nominal), except short-dated T-bills. "
          "Caps/floors/swaptions: <b>volatility</b> directly. Swaps: the <b>spread</b> in USD, the swap rate itself in EUR. "
          "What is quoted affects pricing and risk management."),
    "c02-029": dict(
        q="Write the formulas of the three yield conventions for a zero-coupon \\(B(t,T)\\) (year = 365).",
        a="(1) Compounded / bond equivalent: \\(B=\\dfrac{100}{(1+R)^{(T-t)/365}}\\)<br>"
          "(2) Money market: \\(B=\\dfrac{100}{1+R\\frac{T-t}{365}}\\)<br>"
          "(3) Discount rate: \\(B=100-R\\frac{T-t}{365}100\\)"),
    "c02-030": dict(
        q="B = 95, T−t = 180 days, 365-day year. What is R under the three conventions? Which one is 'correct'?",
        a="(1) 10.9613%, (2) 10.6725%, (3) 10.1389%. All three give the same price; the <b>market convention</b> decides which is used. "
          "The convention is stated explicitly in the contract; a newcomer who misses it makes serious errors.",
        ex="Ordering: compounded > simple > discount. Verify by computing it yourself."),
    "c02-031": dict(
        q="Which yield convention does each US market use?",
        a="Bond markets use formula (1): <b>bond equivalent yield</b>. Interbank deposit/loan markets use formula (2): <b>money-market yield</b>. "
          "CP and T-bills use formula (3): <b>discount rate</b>."),
    "c02-032": dict(
        q="How is the continuously compounded yield defined and how much is it used in markets?",
        a="\\(B(t,T)=100e^{-r(T-t)}\\). Markets do not like to quote it (exception: some retail deposits); common in theoretical models and academia."),
    "c02-033": dict(
        q="When is Libor interest paid? How does this differ from a coupon bond?",
        a="Libor is paid in one lump sum at the end of the loan period: <b>in arrears</b>. Bonds pay periodic coupons on dates before maturity."),
    "c02-034": dict(
        q="Under 30/360, how many days of interest accrue from May 1 to July 13? From Feb 28, 2003 to Mar 1, 2003?",
        a="30 + 30 + 12 = <b>72 days</b> (73 on the calendar). Feb 28 → Mar 1: <b>3 days</b> under 30/360; only 1 day for interbank deposits using ACT/360."),
    "c02-035": dict(
        q="What is the difference between 30/360 and 30E/360? Example March 1 → March 31?",
        a="A small month-end difference. March 1–30: 29 days in both. <b>March 1–31: 30/360 = 30 days, 30E/360 = 29 days.</b> March 1–April 1: 30 in both. "
          "So under 30E/360 you must hold until the start of the month to earn the extra day's interest. 30E/360 is used mainly in the Eurobond market."),
    "c02-036": dict(
        q="Where are ACT/360, ACT/365 and ACT/ACT used (according to the book)?",
        a="ACT/360: most money markets (May 1–July 13 = 73 days). ACT/365: e.g., Eurosterling money markets. ACT/ACT: many bond markets."),
    "c02-037": dict(
        q="Libor 5.01, swap 6.23/6.27. Why can't the receiver of fixed who pays Libor directly compare '6.23 − 5.01'?",
        a="Libor is quoted ACT/360, the swap rate ACT/365 (or 30/360) and may be annual or semiannual. "
          "Day count and payment frequency differ → the rates are not in the same units. Check the confirmation ticket."),
    "c02-038": dict(
        q="According to the book, what are the day count and reference for USD, JPY, GBP and EUR swaps?",
        a="USD: liquid against 3m and 6m Libor; <b>annual, ACT/360</b>. JPY: 6m Libor; <b>semiannual, ACT/365</b>. "
          "GBP: <b>semiannual, ACT/365</b>, against 6m Libor. EUR: against 6m Libor <b>and</b> 6m Euribor; <b>annual 30/360</b>.",
        ex="The book is from 2008; post-Libor reference rates (SOFR, €STR, SONIA, TONA) have changed this table."),
    "c02-039": dict(
        q="From Table 2-1: conventions for US Treasury bonds, US T-bills, Eurobonds, UK gilts and German Bunds?",
        a="US Treasuries: ACT/ACT, semiannual, B-E yield. US T-bill/CP/BA: ACT/360, discount. Eurobond: 30E/360, yield. "
          "Gilt: ACT/365 (semiannual), B-E yield. Bund: 30E/360 (annual), B-E yield.",
        ex="Day count is the convention for measuring time; compounding frequency such as semiannual or quarterly is part of the yield quoting convention (footnote 10)."),
    "c02-040": dict(
        q="Why is the holiday convention written into the contract, and what options are there?",
        a="Countries have different holidays; if the counterparty's market is closed, expected cash may not arrive. The contract specifies which calendar applies (London, New York etc.) and "
          "whether a payment falling on a holiday moves to the <b>next</b> or the <b>previous business day</b> (or another arrangement)."),
    "c02-041": dict(
        q="Eurodollar deposit: \\$100,000, settles June 7, matures July 5, 2002, offer 4.789%. How is interest computed? Three key points?",
        a="Interest \\(=100{,}000\\times0.04789\\times30/360\\). "
          "(1) Interest accrues on the settlement day but not on the maturity day → 30 days. (2) Offer rate → we look from the side of the bank <b>selling</b> the deposit. "
          "(3) Use \\((1+r\\delta)100{,}000-100{,}000\\), not \\((1+r)^\\delta\\)."),
    "c02-042": dict(
        q="What two convention lessons does the Eurobond example (EIB 5%) teach?",
        a="Eurobonds pay coupons <b>annually</b> (not semiannually like US Treasuries) and the Eurobond year has 360 days. Accrued interest is computed as in the money market."),
    "c02-043": dict(
        q="By market convention, into which 6 sectors are instruments grouped?",
        a="(1) Fixed income: money market (CDs, deposits, CP, banker's acceptances, T-bills) and bond market (bonds, notes, FRNs). (2) Equity. (3) FX and commodities. "
          "(4) Derivatives (rates, equity, FX, commodity). (5) Credit instruments (high-yield and corporate bonds, credit derivatives, CDS, guarantees). (6) Structured products (MBS, CDO, ABS)."),
    "c02-044": dict(
        q="Can you be short only an instrument? Give an example.",
        a="No; you can be short/long a <b>risk</b> too. Short volatility: you lose if volatility rises. Short a spread: you lose if the spread widens."),
    "c02-045": dict(
        q="Draw: the payoff diagram of a <b>market professional</b> buying an asset priced at 100. How does it differ from the investor's?",
        a="The investor buys with their own 100; initial net value 100. The professional has no money: buys by <b>borrowing</b> 100 (funding) → "
          "initial net value <b>zero</b>. What they own is not the asset itself but exposure to it."),
    "c02-046": dict(
        q="Draw: the payoff diagram of a short position. Why is its initial value automatically zero?",
        a="The borrowed security is sold at 100; the cash raised equals the value of the borrowed asset → initial value 0. If the price rises a more valuable security must be returned (loss); if it falls, it is bought cheaply and returned (gain). Slope −1."),
    "c02-047": dict(
        q="What is delta? What is the delta of a long and a short position? What changes if the bid-ask spread is added to the diagrams?",
        a="The sensitivity of the position to price changes. Long: +1, short: −1. The other partial derivatives are the 'Greeks'. "
          "With the bid-ask spread, the starting point is not zero but (bid−ask) (footnote 11)."),
    "c02-048": dict(
        q="What is a hedge? How do you hedge a short bond position in two ways? Draw it.",
        a="Hedge: eliminating a position's exposure without closing it. (1) Buy a similar bond in the spot market → <b>basis risk</b> remains. "
          "(2) Buy a forward/futures on the bond → no cash needed; the futures price differs from spot but gains/losses are similar. "
          "Key principle: work as much as possible with positions that <b>need no new funding</b>."),
    "c02-049": dict(
        q="How does the meaning of arbitrage differ in theory and in market practice?",
        a="<b>Theory:</b> prices are <b>arbitrage-free</b> (fair value) if there is no portfolio costing zero today with a non-negative future payoff (or a negatively priced portfolio with zero future payoff). "
          "<b>Practice ('arb'):</b> a risky position that can lose money but has a high probability of a large profit."),
    "c02-050": dict(
        q="What exactly does it mean for asset A to 'outperform' B?",
        a="A outperforms B if being long A and simultaneously short B makes money. It is relative performance, important for spread trades."),
    "c02-051": dict(
        q="What is a sample timetable for a Eurobond syndication (from D-14 to D+24)?",
        a="D-14: lead chosen, <b>mandate</b> given, issue strategy, documentation starts. D-7: documentation completed, co-managers chosen. "
          "D: <b>launch</b>, notice to underwriters and selling group, press announcement. D+8: preliminary allocation. D+9: <b>pricing</b>. D+10: offering, allotment notices. D+24: <b>payment</b>."),
    "c02-052": dict(
        q="What are the differences between a bond issue and a syndicated loan?",
        a="A syndicated loan sits in the banking book/credit department and is monitored like a standard loan; prospectus information is less important; the bank-client relationship continues through an agent. "
          "A bond sits in the investment/trading book; the prospectus is taken seriously; the relationship between lender and borrower is far more distant → open only to names with good credit ratings. Maturities can also be very different."),
    "c02-053": dict(
        q="What 3 features distinguish hedge funds from mutual funds?",
        a="(1) Originally open only to high-net-worth individuals and outside registration/regulation. (2) They can <b>short sell</b> (hence the name 'hedge'). "
          "(3) They target <b>absolute return</b>, not return relative to a benchmark. They can use derivatives, leverage and short sales."),
    "c02-054": dict(
        q="What is the hedge fund fee structure (book, ~2006)? What does a high-water mark do?",
        a="Mutual fund: 30–50 bp a year. Hedge fund: 1–2% a year management + up to 20% of excess return as performance fee. Funds of funds: an extra 1–1.5% management + about 10% performance on average. "
          "<b>High-water mark:</b> if portfolio value falls below its previous peak, no performance fee is charged until that level is exceeded → after a sharp fall, funds may be closed and relaunched under another structure."),
    "c02-055": dict(
        q="List the hedge fund strategy classes and define each in one sentence.",
        a="<b>Global macro:</b> leveraged bets on macro trends using derivatives. <b>Managed futures:</b> trend following in futures with technical analysis. "
          "<b>Long/short:</b> buy the cheap, short the expensive; can be net long/short (short-bias subclass). <b>Emerging markets:</b> mostly buy-and-sell, short selling limited. "
          "<b>Event driven:</b> merger/risk arbitrage and distressed debt. <b>Relative value.</b> <b>Equity neutral:</b> cash and/or market neutral. "
          "<b>Fixed income:</b> corporate vs government, cash vs futures, curve. <b>Convertible arbitrage.</b> <b>Credit derivatives / capital structure arbitrage:</b> bond vs equity."),
    "c02-056": dict(
        q="What does a prime broker provide to hedge funds, and how does it make money?",
        a="Clearing, custody, securities lending, execution, leveraged financing (10x and above), locating borrow for short sales, position keeping and risk management systems. "
          "Revenue: commissions and a credit premium above the money-market rate."),
    "c02-057": dict(
        q="Weekly application: HON 27.80, GE 53.98; you 'know' GE will offer 1.055 GE shares per HON share. What position do you take? Is funding needed? Is it arbitrage in the academic sense? Risks?",
        a="Merger arbitrage: buy HON, short 1.055 GE per share. 1.055 × 53.98 ≈ 56.95 > 27.80 → the spread is large. "
          "The short-sale proceeds partly fund the purchase (the rest by borrowing/margin). It is <b>not</b> arbitrage in the academic sense: deal failure, ratio change, borrow and funding risks remain (the practitioner's 'arb').",
        ex="Recompute with your own numbers. Turkey adaptation: build the same structure when a merger/share exchange ratio is announced on BİST."),
    "c02-058": dict(
        q="Weekly application: prop dealers buy the Liffe Euromark future and sell the Matif Pibor future (a bet that Euribor > Euro BBA Libor). Draw the position. What is on the horizontal and vertical axes? What happens if a sudden recession makes all rates fall?",
        a="For Eurodollar-type futures, price = 100 − rate. Long the Libor-linked contract, short the Euribor-linked contract → effectively <b>receive Euribor, pay Libor</b>. "
          "Horizontal axis: the spread between the two fixings (Euribor − Libor); vertical axis: profit/loss. The position is (approximately) protected against parallel rate moves; profit depends on the <b>spread</b>; "
          "a parallel fall in rates has little effect, but if the spread narrows you lose.",
        ex="Rationale: Euribor was compiled from 57 banks (some lower rated), BBA Libor from 16 banks."),
    "c02-059": dict(
        q="Weekly application: swap 5.06/5.10, notional 100 million. Compute the fixed payments for the fixed payer in USD and EUR, and for the fixed receiver in JPY and GBP.",
        a="The fixed payer pays the offer (5.10), the fixed receiver receives the bid (5.06). USD: annual ACT/360 → 100mn × 5.10% × days/360. EUR: annual 30/360 → 100mn × 5.10% × 360/360 = 5.1mn. "
          "JPY and GBP: semiannual ACT/365 → 100mn × 5.06% × days/365 (≈ half a year).",
        ex="Count the days from the actual calendar; the book's conventions are as of 2008."),
    "c02-060": dict(
        q="Compress Chapter 2 into one sentence: why should a financial engineer never use a formula without checking the conventions?",
        a="The same price maps to different rates under different conventions (95 → 10.96% / 10.67% / 10.14%). What is quoted, with which formula, day count, settlement and holiday rule "
          "determines both pricing and risk; and because the professional has no money, every position is a funded exposure with zero initial value."),
    "c02-061": dict(
        q="Variation: for the same 180-day paper, if the price were 97.5 instead of 95, would the ordering of R across the three conventions change? Why?",
        a="No: compounded > money-market > discount. The discount rate is relative to face value, the money-market rate relates interest to the price; the compounded rate comes out highest because of the exponent. "
          "Compute the numbers yourself (R3 = 2.5×365/180/100 ≈ 5.07%)."),
}
