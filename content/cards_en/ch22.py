TITLE = "Engineering of equity instruments: pricing and replication"

DIAG_TEXT = {
    "Convertible (vade) = tahvil 100 + n call (nK = 100)": "Convertible (maturity) = bond 100 + n calls (nK = 100)",
    "Vade değeri (kupon hariç)": "Maturity value (excluding coupons)",
    "Vade değeri": "Maturity value",
    "sadece tahvil anaparası": "bond principal only",
    "Alıcı swap (s al, Libor öde)": "Receiver swap (receive s, pay Libor)",
    "Risksiz değişken mevduat (FRN / repo)": "Risk-free floating deposit (FRN / repo)",
    "CDS sat: spread al, temerrütte 100 öde": "Sell CDS: receive spread, pay 100 on default",
    "−100 (temerrüt)": "−100 (default)",
    "n call (K), sadece temerrüt yoksa": "n calls (K), only if no default",
    "Reverse convertible = tahvil − n put (yüksek kupon, anapara korumasız)": "Reverse convertible = bond − n puts (high coupon, no principal protection)",
    "vanilya tahvil": "vanilla bond",
    "Securitization: alacaklar SPV'ye 'true sale', SPV ABS ihraç eder": "Securitization: receivables 'true sale' to SPV, SPV issues ABS",
    "ihraççı": "issuer",
    "yat. bankası": "inv. bank",
    "yatırımcı": "investor",
    "alacaklar →": "receivables →",
    "anapara+faiz": "principal+interest",
    "← nakit": "← cash",
    "SPV iflastan uzak (bankruptcy remote)": "SPV is bankruptcy remote",
}

EN = {
    "c22-001": dict(
        q="What makes equity analysis harder than fixed income? (the four 'luxuries' of fixed income)",
        a="In fixed income: (1) payoffs are generally known and 'fixed', (2) a set <b>maturity</b>, (3) simple cash flows depending on a small set of known risk factors, the term structure is computed accurately, (4) liquid derivatives that simplify replication (swaps, FRAs, futures). "
          "In equity: no set maturity; nontransparent idiosyncratic risks; the timing and size of future cash flows are unknown; growth, investment and management decisions; few liquid derivatives usable for replication. Yet the principles must be the same: what's possible in fixed income is, <b>in principle</b>, possible in equity; but approximation becomes harder and the success rate may drop.",
        ex="Footnote 1: some replication is possible with options written on the stock, but this is very different from splitting a coupon bond into zero coupons."),
    "c22-002": dict(
        q="What are the two additional difficulties with equity, and what do securitization and hybrid assets have in common?",
        a="(1) Equity analysis may require projecting the underlying <b>earnings</b> (a stock's implied cash flows are never known exactly). (2) The fundamental theorem gets around this by replacing 'true expected returns' with the risk-free return, but this can't always be done; some exercises require projections with real-world probabilities. "
          "Securitization and hybrid asset creation are <b>similar procedures with different objectives</b>: for the issuer a solution to balance sheet problems and lower funding costs; for the investor access to payoffs previously unavailable and better diversification; a hybrid = a ready-made complex portfolio. Engineering is implicit in this class; pricing and risk management are then straightforward."),
    "c22-003": dict(
        q="What is the basic legal/economic difference between a bond and a stock? The Euro-equity exception?",
        a="Bond: a promise of known (sometimes floating) cash flows on known dates; the holder is a <b>lender</b> → covenants. Stock: <b>ownership</b> in the issuer; benefits directly from profits, hurt by losses; the company is run by people chosen by stockholders. A stock is a traded security whose underlying cash flows are the company's future earnings. "
          "Euro-equity: bearer, unregistered; the owner is anonymous, no voting rights but access to earnings → not a 'real' owner."),
    "c22-004": dict(
        q="Replicate a 3-period default-free coupon bond with zero coupons and write the risk-neutral price representation.",
        a="With \\(P(t_0,T)\\) dollars: (a) roll at the short rate → \\(P(1+\\delta L_{t_0})(1+\\delta L_{t_1})(1+\\delta L_{t_2})\\); (b) buy the bond; (c) buy k units of the stock. "
          "The portfolio \\(\\{c\\ B(t_0,t_1),\\ c\\ B(t_0,t_2),\\ (c+100)\\ B(t_0,t_3)\\}\\) gives the same flows → \\(P=cB_1+cB_2+(c+100)B_3\\); \\(B(t_0,t_1)=\\frac{1}{1+\\delta L_{t_0}}\\), the later ones are expectations:"
          "\\[P(t_0,T)=E^{\\tilde P}_{t_0}\\left[\\frac{c}{1+\\delta L_{t_0}}+\\frac{c}{(1+\\delta L_{t_0})(1+\\delta L_{t_1})}+\\frac{c+100}{(1+\\delta L_{t_0})(1+\\delta L_{t_1})(1+\\delta L_{t_2})}\\right]\\]"
          "Not yet an operational formula but a <b>representation</b> (it contains an expectation operator)."),
    "c22-005": dict(
        q="Applying the same method to a stock (\\(\\{e_{t_i}\\) units of \\(B(t_0,t_i)\\}\\)), what are the two problems?",
        a="Assumptions: no dividends, no splits/capital increases, a market index exists. (1) The dollars promised by the company's earnings and those promised by zero coupons don't have the same <b>credit risk</b> → \\(B(t_0,t_i)\\) may not be the right present value for \\(e_{t_i}\\) (removed by assuming no credit risk). "
          "(2) Coupons were constant and gave <b>constant weights</b>; future earnings \\(e_{t_i}\\) are <b>random</b> → the portfolio weights are unknown, so it can't be a replicating portfolio. The pricing logic is not the same; a similar route with additional restrictive assumptions: its one-factor version is <b>CAPM</b>."),
    "c22-006": dict(
        q="The two-factor model (one diversifiable) and the real-world valuation representation of the stock.",
        a="Risk-neutral: \\(\\Delta S_t=rS_t\\Delta+\\sigma_sS_t\\Delta W_{st}+\\sigma_mS_t\\Delta W_{mt}\\), \\(\\Delta Z_t=rZ_t\\Delta+\\sigma Z_t\\Delta W_{mt}\\). \\(W_{st}\\): stock-specific, <b>diversifiable</b>; \\(W_{mt}\\): affects the index, nondiversifiable. Two factors, but one is not a true risk (still a source of fluctuation). "
          "With the real-world probability P and the discount rate \\(d_t\\) appropriate to the company's dollars:"
          "\\[S_t=E^P_t\\left[\\sum_{i=1}^\\infty\\frac{e_{t+i}}{\\prod_{j=1}^i(1+d_{t+j})}\\right],\\quad d_t\\ne r\\]"),
    "c22-007": dict(
        q="Derive beta and the CAPM return with the book's argument.",
        a="Equilibrium condition: <b>the price of diversifiable risk is zero</b>. Substitute \\(\\Delta W_{mt}=\\frac{\\Delta Z_t-rZ_t\\Delta}{\\sigma Z_t}\\) into the stock equation and divide by \\(\\sigma_mS_t\\): \\(\\frac{\\Delta S-rS\\Delta}{\\sigma_mS}=\\frac{\\sigma_s}{\\sigma_m}\\Delta W_s+\\frac{\\Delta Z-rZ\\Delta}{\\sigma Z}\\). The diversifiable term drops in expectation: \\(\\frac{R^s\\Delta-r\\Delta}{\\sigma_m}=\\frac{R^m\\Delta-r\\Delta}{\\sigma}\\). With \\(\\sigma_m=\\beta\\sigma\\):"
          "\\[R^s_t=r+\\beta(R^m_t-r)\\]"
          "The rate for discounting earnings. β = covariance of stock and index returns / variance of the index return (footnote 5)."),
    "c22-008": dict(
        q="How is the bond representation turned into an operational formula with FRAs?",
        a="FRAs show the market is willing to pay known \\(F(t_0,t_1)\\), \\(F(t_0,t_2)\\) against unknown \\(L_{t_1}\\), \\(L_{t_2}\\) → risk premia are already in the forwards. No arbitrage allows 'replacing' the random Libors with forwards:"
          "\\[P(t_0,T)=\\frac{c}{1+\\delta L_{t_0}}+\\frac{c}{(1+\\delta L_{t_0})(1+\\delta F(t_0,t_1))}+\\frac{c+100}{(1+\\delta L_{t_0})(1+\\delta F(t_0,t_1))(1+\\delta F(t_0,t_2))}\\]"
          "All that's needed is to take spot and forward Libors from the market and substitute."),
    "c22-009": dict(
        q="With which assumptions is an operational formula reached for the stock? The formula analysts use.",
        a="(1) Truncate the infinite sum at a large but finite n. (2) Earnings grow at a constant rate g: \\(e_{t+i}=e_t(1+g)^i\\). (3) Estimate \\(e_t\\), β, \\(R^m_{t+i}\\) econometrically or judgmentally:"
          "\\[S_t=\\sum_{i=1}^n\\frac{e_t(1+g)^i}{\\prod_{j=1}^i[1+(r+\\beta(R^m_{t+j}-r))]}\\]"
          "Most equity analysts use some version of this logic; the assumptions are more numerous and stronger than in fixed income."),
    "c22-010": dict(
        q="Why is fixed-income valuation simple, and which additional restrictions does equity valuation require? (3 + 3)",
        a="Fixed income: (1) c is known → a replicating portfolio of zero coupons with coupon-dependent weights is easy; (2) maturity known and finite → a finite number of instruments; (3) FRAs allow 'replacing' unknowns with market-equivalent known dollar amounts. "
          "Equity: (1) a <b>model</b> for the market return must be adopted; (2) the <b>number of factors</b> must be specified explicitly; (3) <b>economic equilibrium</b> must be invoked: diversifiable risks aren't rewarded and only nondiversifiable volatility 'matters'."),
    "c22-011": dict(
        q="What are companies' four objectives in equity-linked engineering? The three groups of products?",
        a="Objectives: (1) <b>lower the cost</b> of equity financing, (2) modify <b>balance sheet composition</b>, (3) better <b>timing</b> of issuance depending on rates, stock markets and currencies, (4) <b>broaden the investor base</b>. "
          "Groups: (1) the earliest and best-known equity-linked instruments: <b>convertibles</b> and warrant-linked bonds (they clarify all engineering issues); (2) <b>index-linked</b> products using indices instead of single stocks; (3) newer <b>hybrid</b> securities with wider application.",
        ex="Footnote 6: between debt and equity there is also 'mezzanine finance'."),
    "c22-012": dict(
        q="What are the three basic building blocks of equity-linked products and the two complements?",
        a="(1) The company's <b>straight coupon bond</b> (assumed default-free, coupon c, 100 at par, 3 years in the example). (2) A dividend-paying <b>stock</b> (price \\(S_t\\), random dividends, never bankrupt). (3) A European <b>call</b> on the stock: expiry T, strike K, premium \\(C(t_0)\\), \\(C(T)=\\max[S_T-K,0]\\). "
          "Complements: a (European) <b>call on the bond</b> and, in special cases, a <b>CDS</b>."),
    "c22-013": dict(
        q="Engineer a default-free convertible: the portfolio, the maturity payoff and why the yield is below the coupon.",
        a="\\[\\text{Portfolio}=\\{1\\text{ bond},\\ n\\text{ calls on the stock},\\ nK=100\\}\\]"
          "ITM: \\(n[S_T-K]\\): buying n shares for \\(nK=100\\) = buying shares with the principal → \\(\\max(100,nS_T)\\) at maturity. The investor pays \\(100+nC(t_0)\\) and receives coupons c. If the option ends OTM (the bond <b>fails to convert</b>), it's a coupon bond bought above par:"
          "\\[100+nC(t_0)=\\frac{c}{1+y}+\\frac{c}{(1+y)^2}+\\frac{c+100}{(1+y)^3}\\Rightarrow y\\lt c\\]"
          "Pricing: price the components separately and add."),
    "c22-014": dict(
        q="Why did convertible arbitrage hedge funds turn to the CDS market? Why is the asset swap 'optimal' but harder?",
        a="Investment-grade convertible issuance rose, the US asset swap market became illiquid, portfolios' credit sensitivity increased. Funds use CDS to <b>strip credit risk</b> from the convertible, leaving the embedded equity derivative + rate risk (rate risk hedged with futures/Treasuries); depending on the convertible's price this is often cheaper than buying equity options outright. "
          "The asset swap (stripping the equity derivative from the convertible) is optimal: it funds the position cheaply and removes rate and credit risk in one go; but with issuer credit quality declining over 12–18 months, finding counterparties for asset swaps became harder."),
    "c22-015": dict(
        q="Write the contractual equation for a credit-risky convertible. What do you do to isolate the embedded call?",
        a="Assumptions: the bond has credit risk; it converts only if the company does not default (\\(S_T\\gt K\\)). Risky bond = receiver swap + deposit + CDS (Chapter 16):"
          "\\[\\text{Risky convertible}=\\text{3-period receiver swap}+\\text{3-period risk-free FRN (or repo)}+\\text{3-period CDS (sold)}+n\\text{ calls (strike }K)\\]"
          "To isolate the call: (1) enter a <b>payer swap</b>, (2) <b>buy</b> default <b>protection</b> with CDS, (3) <b>borrow</b> at floating Libor, (4) <b>buy the convertible</b> — exactly what the funds in the reading do."),
    "c22-016": dict(
        q="A two-currency convertible (USD bond, baht shares): the conversion condition and the embedded FX option.",
        a="Not just \\(100\\$=Kn\\) but \\(e_t\\,100\\$=Kn\\) is needed (\\(e_t\\): baht price of 1 USD, K in baht, face value in USD; often the current rate). Conversion occurs only if"
          "\\[nS_{t_3}\\gt100\\,e_{t_3}\\]"
          "If shares rise and the rate is stable it converts: the Thai firm meets its obligation <b>with its own shares</b>. But if the baht is devalued (\\(e_t\\) rises), even with higher share prices the baht value of \\$100 may exceed \\(nS_T\\) → no conversion, and the company faces a large <b>dollar cash outflow</b> — at exactly the bad moment when international markets aren't willing to roll over dollar debt. A convertible issued in a major currency on domestic shares carries <b>FX exposure</b> (an embedded call/put on the currency).",
        ex="The book writes 'S·n/e_{t0}'; the conversion comparison is made at the maturity rate (e_{t3})."),
    "c22-017": dict(
        q="Callable convertible: what right does it give the issuer, and under which two conditions does it force conversion? The benefit?",
        a="If maturity is T, the right to buy the bond back at U < T at"
          "\\[\\max[\\$100,\\ nS_U]\\]"
          "(a call on the bond) → the issuer can <b>force</b> conversion. Conditions: (1) the share trades above the conversion price (K); (2) expected future dividends are below the convertible's current coupon. "
          "Benefit: debt on the balance sheet becomes equity (affecting important ratios); the firm's immediate cash flow improves."),
    "c22-018": dict(
        q="What is an exchangeable? How does it differ from a convertible in pricing and dilution?",
        a="If company A has acquired an interest in company B, it can sell bonds that convert into <b>B's</b> shares. The engineering structure is the same; but <b>two credits</b> affect the price (the issuer and the company converted into). "
          "Dilution: when a convertible converts there may be new shares → dilution; in an exchangeable the exchanged shares generally come from the <b>free float</b>.",
        ex="Footnote 11: LYON — the underlying is not a coupon bond but a long-maturity discount bond."),
    "c22-019": dict(
        q="What are the four uses of a convertible from the issuer's view? Its attraction for investors?",
        a="Investor: exposure to the share price; if S rises a lot the bond becomes a portfolio of shares; if it fails to convert, a minimum income and (with no default) the principal. "
          "Issuer: (1) a <b>lower coupon</b> than a straight bond → funds 'seem' cheaper; (2) <b>balance sheet management</b>: if equity-linked capital counts as equity, less effect on ratios like debt to equity (but rating agencies generally treat straight convertibles as debt); (3) if conversion occurs, shares are sold at a <b>higher price</b> than at issue; (4) sold as Euro-convertibles to reach a <b>new investor base</b>. Combined with other instruments there can be significant, subtle <b>tax</b> advantages."),
    "c22-020": dict(
        q="The ABC Capital example: why and how were the two total return swaps set up? What was the convertible arbitrage itself?",
        a="TRS on Cox Communications preferred exchangeable into Sprint PCS (154,000): the fund pays 3-month Libor + 50 bp and receives the preferred's return. TRS on Sprint PCS (225,000): the fund pays the stock return and receives Libor − 25 bp. ~13 months. "
          "Why: <b>tax</b>. Positions in the Caymans; no tax treaty with the US → income on these securities subject to 30% withholding; with a TRS no physical holding → no withholding. "
          "Arbitrage: buy the exchangeable preferred (trading at USD76.50, model ~USD87), <b>delta hedge</b> the embedded equity option with the cash stock. Model: underlying volatility, issuer credit quality, convertible features; the market may not be pricing the complex features and the general telecom malaise."),
    "c22-021": dict(
        q="What three differences separate warrants from convertibles? Which suits which currency of borrower?",
        a="(1) A warrant is <b>detachable</b> and can be sold separately → the principal must always be paid at maturity; the number of warrants needn't make the exercise cash inflow equal the principal outflow → the investor can end up with both the debt and the equity from the same issue. "
          "(2) In a convertible the FX rate is fixed; a warrant has no such requirement → <b>no embedded option on the exchange rate</b>. Hence warrants are more attractive to <b>strong</b>-currency borrowers, convertibles to <b>weak</b>-currency borrowers. "
          "(3) Being detachable, a warrant <b>can't be forced</b> to convert; the bond can be called but conversion isn't required."),
    "c22-022": dict(
        q="What is the basic idea of securitization? Why does it lower funding costs?",
        a="A company can be seen as the receiver of future cash flows with different credit ratings. Ordinary debt issuance rests on the <b>average</b> quality of receivables (the company's rating). Instead, special bonds backed only by the <b>higher-rated subset</b> of receivables are issued → low default probability → funding cost falls significantly. "
          "Securitization is a way to issue debt <b>rated higher</b> than the company and to repackage cash flows. Engineering: analyze the flows, select an optimal basket, sell it through special bonds; plus (1) legal, (2) balance sheet, (3) tax aspects."),
    "c22-023": dict(
        q="The three-flow bank example (BBB credit cards, B, A mortgages): what is the company's rating, and what packaging options exist?",
        a="A company receiving only these three flows with similar liabilities would average perhaps <b>~BBB+</b>; its corporate bond carries a BBB+ spread. (People pay mortgages more reliably than unsecured credit cards → the mortgage flow is A.) "
          "(1) 'Sell' only flow 3 (A) and back an issue with it → much lower default probability, lower rate. (2) Flows 1 + 3 → a slightly lower rating, funding cost still below a general issue, but a bigger pool → <b>more</b> can be borrowed."),
    "c22-024": dict(
        q="The critical step: how is it ensured that receivables really back the ABS? Bankruptcy-remote SPV and 'true sale'.",
        a="After the ABS is issued it's still the company that processes new receivables and uses the cash → the flows must not be used for other purposes and must be there in bankruptcy. "
          "(1) The company forms an often independent shell company (<b>SPV</b>) whose sole purpose is to be the vehicle for the ABS. (2) The SPV is made <b>bankruptcy remote</b>: with no meaningful economic activity its own default probability is zero; if the company goes bankrupt the flows stay in the SPV. (3) Legally the flows are <b>sold</b> to the SPV: a 'true sale at law' (confirmed by an opinion letter from respected counsel). "
          "Several SPVs can be layered: for tax, balance sheet, other regulations. The first SPV is a subsidiary (so it can 'buy' the flows), but if the flows stay there they're still on the company's balance sheet. The investment bank handles the sale of the ABS. Purposes: funding cost, balance sheet management, tax/accounting restrictions.",
        ex="Footnote 13: even a bankruptcy-remote SPV doesn't fully guarantee the flows will be there; bankruptcy can be chaotic and legally difficult."),
    "c22-025": dict(
        q="Compare securitization with whole-loan sales and with secured lending.",
        a="General: a form of funding, unconstrained, <b>off-balance-sheet</b> liquidity for small and medium companies, a diversified funding source → can lower leverage; less public disclosure. Neither secured corporate financing nor an asset sale: a <b>hybrid</b> of both. "
          "<b>Loan sale</b>: securitization is service-retained, a loan sale service-released; in a loan sale 100% of credit and prepayment risk is transferred, in securitization some may be retained; loan sales usually at a premium, securitizations around par; in securitization flows are first invested short-term and then passed to bondholders (the investor receives later than the servicer); credit enhancement makes the paper more liquid. "
          "<b>Secured lending</b>: in an ABS the issuing company is <b>not liable</b> for the ABS; a separate legal entity borrows and becomes the legal owner of the asset → bondholders have an <b>ownership</b> interest; in secured lending only a <b>security</b> interest."),
    "c22-026": dict(
        q="Exercise (IFR 1998): decompose a reverse convertible into a risky bond + an option. Why is its yield high, why is the principal unprotected? Why was Italy debating its taxation?",
        a="Reverse convertible = risky bond + <b>short equity put</b> (n units, strike K): if the stock is above the level at maturity, a high coupon + normal redemption; below it the investor receives <b>physical shares</b> instead of cash → long stock at a low level, erosion of principal. The premium of the sold put raises the coupon. "
          "A risky bond isn't principal-protected either (default), but there the loss depends on a credit event; in a reverse convertible on an <b>equity decline</b> (market risk). The Bank of Italy worried investors might think these were capital-protected fixed income; if classified as 'abnormal securities' the coupon would be taxed at 27% (instead of 12.5%) → lira issuance stopped."),
    "c22-027": dict(
        q="Case (IFR 1998): why was there a squeeze in long-dated implied vol? The cause and structure of the reverse convertible 'flood'?",
        a="Reading 1: as guaranteed equity funds boomed, arrangers bought long-dated options from banks; no natural sellers → a <b>vol short squeeze</b>; banks closing their short options pushed vol higher still (a chain reaction). Some blamed risk controllers' tight limits; some argued vol is <b>mean-reverting</b> (3-year FTSE 100 historical vol ~11%, implied much higher) → hedge funds sold long-dated vol. In guaranteed products, as the floor (the option) got expensive, <b>participation rates fell</b>. "
          "Reading 2: European index vols in the high twenties since the start of the year → reverse convertibles an ideal way to exploit high vol (a 'flood'); spread from Switzerland and Germany across Europe. Structure: a credit product with an embedded <b>put</b> on a stock; e.g., Credit Lyonnais: VW (10% coupon), Telecom Italia (11%), ABN AMRO; 100% cash if the stock on the final date is ≥ 95% of initial, otherwise physical shares.",
        ex="Case questions: volatility models (mean-reverting), conversion premium, dilution, synthetic convertibles, French regulators' view of reverse convertibles."),
    "c22-028": dict(
        q="Compress Chapter 22 into two contractual equations and one sentence.",
        a="Risky convertible = receiver swap + risk-free FRN + CDS (sold) + n calls; reverse convertible = risky bond − n puts. Valuation: \\(S_t=\\sum\\frac{e_t(1+g)^i}{\\prod[1+r+\\beta(R^m-r)]}\\). "
          "Sentence: <b>In equity, random earnings prevent fixed-weight replication, so model and equilibrium assumptions like CAPM are needed; but equity-linked products (convertibles, exchangeables, warrants, reverse convertibles) and securitization are still sums of known building blocks (bonds, swaps, CDS, options, SPVs).</b>"),
    "c22-029": dict(
        q="Variation: a default-free 3-year convertible, c = 3%, n = 1.25 (K = 80), call premium 6 (per share). The price the investor pays and the yield if the option ends OTM (approximately)?",
        a="Price \\(100+nC=100+1.25\\times6=\\)<b>107.5</b>. If OTM: \\(107.5=\\frac{3}{1+y}+\\frac{3}{(1+y)^2}+\\frac{103}{(1+y)^3}\\Rightarrow y\\approx\\)<b>0.48%</b> (far below the 3% coupon). That's the cost of participating in the stock's upside."),
    "c22-030": dict(
        q="Weekly application: compute the β of a BIST30 stock against BIST100 from 2 years of weekly returns; find the CAPM return with the current DİBS rate and an assumed market risk premium; derive a value from formula (24) with an analyst EPS forecast and a growth assumption. Which assumption changes the result most?",
        a="Open-ended. β = Cov(r_s, r_m)/Var(r_m). Sensitivity: small changes in g and the risk premium move the value a lot (the book's warning: equity valuation rests on many more and stronger assumptions than fixed income). Note the data source and date."),
    "c22-031": dict(
        q="Weekly application: find a Turkish company's foreign-currency convertible or exchangeable bond (prospectus/KAP). Write the contractual equation: risky bond (swap + FRN + CDS) + equity call + (if any) FX component. Write the conversion condition as \\(nS_T\\gt100\\,e_T\\); how does TL depreciation affect the conversion probability?",
        a="Open-ended. If TL depreciates (e rises), conversion becomes harder at the same TL share price → the company may have to pay the FX principal in cash (the Thai example). Verify from the document whether the rate is fixed, in which currency the conversion price is set, and whether there is a call feature."),
    "c22-032": dict(
        q="Weekly application: find an asset-backed security (VDMK) or asset-covered security (VTMK) issue in Turkey. Which receivables were transferred, is the structure a 'true sale' or secured, and is there a difference between the issuer's and the issue's rating?",
        a="Open-ended. The book's distinction: in securitization bondholders have an <b>ownership</b> interest (the SPV/fund owns the asset), in secured lending a <b>security</b> interest. Check the legal nature of the Turkish structure from CMB (SPK) regulation and the issue documents; don't guess."),
}
