TITLE = "Credit indices and their tranches"

DIAG_TEXT = {
    "100 isim, p = %5: temerrüt sayısı dağılımı (ρ = .1 vs .9)": "100 names, p = 5%: distribution of the number of defaults (ρ = .1 vs .9)",
    "Temerrüt sayısı D": "Number of defaults D",
    "Olasılık": "Probability",
    "ρ = 0.9 (P(D=0) ≈ .81, kuyruk kalın)": "ρ = 0.9 (P(D=0) ≈ .81, fat tail)",
    "Tranş kaybı = min(max(L − a, 0), d − a)": "Tranche loss = min(max(L − a, 0), d − a)",
    "Portföy kaybı L (%)": "Portfolio loss L (%)",
    "Tranş kaybı (%)": "Tranche loss (%)",
}

EN = {
    "c18-001": dict(
        q="What does tranching a credit basket make possible? Is the technique specific to credit?",
        a="Trading and pricing credit <b>correlation</b>: correlation can be extracted from tranched products, priced and traded. The techniques are general: buying and selling correlation is routine in equity and FX structured products too. The chapter focuses on default correlation via iTraxx/CDX; ABX and LCDX are also covered."),
    "c18-002": dict(
        q="How is iTraxx Europe constructed? Which sub-investment-grade indices trade most?",
        a="IIC (International Index Company) builds it after a dealer liquidity survey: (1) names incorporated in Europe with the highest CDS volume over the last 6 months (names under the same ticker are grouped, the most liquid enters); (2) ranked by volume, names below BBB− at S&P or on negative outlook removed; (3) <b>125</b> names (10 autos, 30 consumer, 20 energy, 20 industrials, 20 TMT, 25 financials), equally weighted. "
          "Most traded: <b>iTraxx Crossover (XO)</b> and <b>CDX High Yield</b> (fewer names, much higher spreads). Dow Jones CDX in the US, iTraxx in Europe/Asia/Australia.",
        ex="A custom tranche = bespoke tranche; a bank hedging a credit basket usually buys/sells bespokes."),
    "c18-003": dict(
        q="What is the basic difference between an ABS and a (cash) CDO? CBO, CLO, CDO-squared?",
        a="<b>ABS</b>: the debt pool is split into subclasses by rating and each class is placed 'behind' a different class of the ABS → the classes are backed by <b>different assets</b> (usually credit card, auto, home loans; mortgages give MBS). "
          "<b>CDO</b>: all tranches are backed by the <b>same</b> pool; what separates them is the <b>priority</b> of default risk (subordination): the first defaults hit the first tranche. ABS classify securities, CDOs payment priority. A bond pool → <b>CBO</b>, loans → <b>CLO</b>; if the pool is other CDO tranches → <b>CDO-squared</b>. In a cash (funded) CDO the investor pays 100."),
    "c18-004": dict(
        q="Why is a credit index a 'synthetic, unfunded CDO'? Its relation to a cash CDO?",
        a="The bonds of the reference portfolio names are <b>not bought</b> → unfunded; the index and most tranches have no cash flow at the start (only the riskiest tranche with an upfront). A cash CDO pays Libor + spread, a synthetic only the spread. "
          "Relation: index / funded CDO ≈ CDS / cash bond. Standard iTraxx tranches: Equity 0–3% (upfront + 500 bp), Mezz 3–6%, Senior 6–9%, Super senior 9–12%; what is tranched is <b>default risk</b>."),
    "c18-005": dict(
        q="How is a credit index contract defined? Why is the index spread not equal to the simple average of the component CDS?",
        a="n reference names; selling N of protection on the index is equivalent to selling \\(N/n\\) on each name. The index spread \\(I_t\\) is quoted separately (maturity, coupon, documentation standardized). "
          "\\[I_t\\le\\frac1n\\sum c^j_t\\]"
          "Generally not equal (unless all CDS and their volatilities are the same): the composition is equally weighted but the spread is <b>DV01-weighted</b> — weighted by survival probabilities and CDS levels.",
        ex="Indices trade differently from CDS: single names 'first short coupon', indices accrued; a fixed contract coupon; differences in recovery, restructuring, settlement."),
    "c18-006": dict(
        q="Two-name index: c₁ = 20 bp, c₂ = 4,500 bp. The simple average, and why does the index deviate far from it?",
        a="\\(\\frac{4500+20}{2}=2260\\) bp. If you sell 50 of protection on each CDS: name 2 almost surely defaults; if it defaults immediately, the remaining 50 earns only <b>20 bp</b> for the next 5 years. If the index traded at 2260, the seller would keep receiving 2260 on the remaining \\$50 → inconsistent. "
          "The more dispersed the spreads, the more the index deviates from the simple average (DV01 weighting). Unlike equity indices (S&P, Dow), where the difference is arbitraged to zero; in credit the difference is large and trades when it deviates from fair value."),
    "c18-007": dict(
        q="What happens when a name in the index defaults? The possible states in an n = 3, 1-year example?",
        a="Like a single-name CDS: the seller pays the buyer \\(N/n\\) (\\(N/125\\) in iTraxx) and receives deliverable bonds of the same notional. The index keeps trading, the notional falls:"
          "\\[N-\\frac1nN=\\frac{n-1}{n}N\\]"
          "n = 3, N = 3 (\\$1 per name): at year-end 0, 1, 2 or 3 defaults; at each step the loss increases by \\((1-R)\\). Over many years the probability tree grows rapidly.",
        ex="Series 9 iTraxx Europe 5-year: fixed coupon, quarterly settlement (the value given as '1656' in the book is probably a typo)."),
    "c18-008": dict(
        q="Why is credit index arbitrage harder than equity index arbitrage? Two main reasons.",
        a="Equities: a carry strategy with index futures (if the index is rich, sell the index, buy and carry the stocks). In credit, index vs single-name CDS: "
          "(1) <b>Restructuring</b>: CDX trades without restructuring, while most IG single-name CDS count restructuring as a credit event → the restructuring value must be stripped from single names, but it isn't observed separately and must be estimated. "
          "(2) <b>Convexity</b>: a CDS's value is a nonlinear function of c through survival-probability discounting; the index pays a single coupon and the convexity of the average isn't the average of the convexities. Both must be removed explicitly for fair value.",
        ex="Also, not all 125 names are liquid; trading the underlyings with wide bid-asks is expensive."),
    "c18-009": dict(
        q="Standard iTraxx tranches: attachment points, quoting of the equity tranche. What is a bespoke?",
        a="<b>Equity</b> 0–3% (first loss, highest risk and highest delta to the index): <b>upfront</b> (quoted by the market maker, held by the investor) + <b>500 bp running</b> (depends on time elapsed between events; e.g., if the whole 3% defaults within 6 months, the running is paid only for 6 months). "
          "<b>Mezzanine</b> 3–6% (3–7% in CDX), <b>senior</b> 6–9%, <b>super senior</b> 9–12%. Numbers like 0–3% are the lower/upper <b>attachment</b> points. Different points or a different reference portfolio → <b>bespoke</b> (less liquid). The index is used to hedge the tranches' sensitivity to default probability."),
    "c18-010": dict(
        q="What two factors determine tranche value? Why is default correlation critical for banks, and why is it stochastic?",
        a="(1) Changes in the average default probability, (2) changes in <b>default correlation</b> → correlation trades. Banks set aside provisions for 'expected' defaults; individual defaults don't do damage, clients defaulting <b>at the same time</b> can be fatal. "
          "In good times (ample liquidity) correlation is low, defaults are <b>idiosyncratic</b>; in stress periods defaults <b>cluster</b> for common macro reasons → correlation itself is a stochastic process. Equity tranche value <b>rises</b> with correlation (spread falls); senior/super senior value <b>falls</b> (spread rises) → the correlation smile (next chapter)."),
    "c18-011": dict(
        q="3 names (A, B, C), 1 year, the same p: what are the probabilities that the equity, mezzanine and senior tranches pay out? Why is equity much riskier?",
        a="Equity: <b>any</b> first default: \\(P(D=1)+P(D=2)+P(D=3)=1-P(D=0)\\). Mezzanine (second default; there is subordination): \\(P(D=2)+P(D=3)\\). Senior (third default, two names must default first): \\(P(D=3)\\). "
          "Writing insurance on the first default is much riskier than on a single name. Analogy: in a class of 50, the probability that you catch a cold tomorrow is low, but that <b>someone</b> does is almost certain in winter.",
        ex="In the example in the figure the book gives this probability as 20% and the single-name probability as 5%. With independent names and p = 5%, 1 − 0.95³ ≈ 14.3%; the 20% depends on the assumptions in the figure."),
    "c18-012": dict(
        q="If correlation rises from .1 to .9 (p constant), how does the distribution of the number of defaults change? Are sellers of equity, mezzanine and super senior long or short correlation?",
        a="Lower attachment = subordination (cushion); the area to the right of the upper attachment = the probability that the tranche loses its entire investment. As correlation rises the distribution is squeezed in the middle and weight goes to <b>both ends</b>: the probabilities of no defaults and of many defaults rise. "
          "The area to the right of equity's upper point (3%) shrinks → the equity seller is <b>long correlation</b> (spread falls, MTM gain). Super senior's cushion thins → the seller is <b>short correlation</b>. In mezzanine the right of the upper point changes little → roughly neutral. ρ → 1: D is either n or 0 (binomial extremes).",
        ex="Python (one-factor Gaussian copula, 100 names, p = 5%): P(D ≥ 3) ≈ .69 at ρ = .1, ≈ .14 at ρ = .9; P(D ≥ 12) ≈ .07 → .09."),
    "c18-013": dict(
        q="Write a tranche's loss in terms of the portfolio loss L and the attachment points (a, d).",
        a="\\[\\text{Tranche loss}=\\min(\\max(L-a,0),\\ d-a)\\]"
          "L < a: no loss (cushion); a < L < d: rises linearly; L > d: the tranche is wiped out (no investment left, further defaults don't affect this tranche). A tranche is a <b>call spread</b>: buy a call on L with strike a, sell a call with strike d."),
    "c18-014": dict(
        q="What is the index roll? Three technical effects created by the roll?",
        a="Every 6 months (20 March, 20 September) a new <b>series</b>: names that defaulted, changed sector, merged, were downgraded or became illiquid are replaced with the most liquid candidate; the old series keeps trading off-the-run. "
          "(1) Since weak names leave and good ones enter, the new series should start tighter, but protection <b>buyers</b> (mostly hedge funds hedging tranches) close positions (sell protection) before the roll, tightening the spread, then buy again when the new series starts, widening it. "
          "(2) <b>Roll down</b>: in 6 months a 5-year index becomes 4.5-year; if the curve slopes upward the spread tightens by itself (products like CPDO rely on this). (3) The <b>basis</b> between the index and the intrinsic value of component CDS narrowed noticeably at rolls."),
    "c18-015": dict(
        q="How does the roll change the default risk of an index position? What is 'jump to default'?",
        a="At each roll the index's credit quality improves; a company usually deteriorates before default and has probably been removed from the index at a previous roll. A position staying in the same series for 5 years carries the deterioration/default risk of the same names; a position moving to the new series each time is mainly exposed to <b>sudden</b> default: defaulting from AA before the rating agencies can downgrade and the roll can come = <b>jump to default</b> (much lower probability)."),
    "c18-016": dict(
        q="What is the difference between the default loss distribution and the credit (MTM) loss distribution? Which is appropriate when?",
        a="<b>Default loss</b>: n names, \\$1 each, loss \\((1-R)\\) on default; the expected loss and threshold \\(L_\\alpha\\) from the distribution of D → the bank holds capital up to \\(L_\\alpha\\) (portfolios held to maturity, where MTM is irrelevant). "
          "<b>Credit loss</b>: if it's a trading portfolio/MTM matters, there is a loss when credit quality deteriorates even without default (e.g., a repo-funded hedge fund). Required: in addition to default probabilities and correlations, each name's <b>rating migration probabilities</b> and correlations → much harder. Related to Basel II."),
    "c18-017": dict(
        q="5-year CDS (defaults only at the \\(t_i\\), annual p): expected receipts, defaultable discount factor, annuity, expected payments.",
        a="\\(E[Rec]=[B_1+B_2(1-p)+B_3(1-p)^2+B_4(1-p)^3+B_5(1-p)^4]c\\delta N\\); \\(\\tilde B(t_0,t_i)=B(t_0,t_i)(1-p)^{i-1}\\); \\(A=\\sum\\tilde B\\delta\\) ≈ defaultable DV01 (\\(\\partial E[Rec]/\\partial c=A\\), but p changes when c changes: \\(dE[Rec]/dc=\\)DV01). "
          "\\(E[Pay]=\\sum B(t_0,t_i)(1-p)^{i-1}p(1-R)N\\). A 5-year CDS = one spot + four forward-start 1-year CDS (traded together) →"
          "\\[p=\\frac{c}{1-R}\\]"
          "(p depends on the 5-year spread; it differs with the 3-year, like swap rates.)"),
    "c18-018": dict(
        q="Valuing a 2-name, 2-year index and tranche: what are the two differences from a CDS?",
        a="(1) The number of nodes increases: 3 states at t1 (0/1/2 defaults), 5 at t2. (2) In a CDS premiums stop at default; in an index they <b>continue</b>, the notional falls by \\(\\frac knN\\) (one default at t1 → the t2 spread on \\(\\frac12N\\)). "
          "\\[E[Rec]=\\{B(t_0,t_1)+B(t_0,t_2)[(1-p)^2+\\tfrac12\\cdot2p(1-p)]\\}c\\delta N\\]"
          "Defaultable discount factors are defined for the index too (more complex than for a CDS). First-to-default tranche: premiums until the first default, payment at the first default. With 125 names the computational burden is very heavy.",
        ex="The book's (19) and (20) contain typesetting glitches (B(t0,t−1), (1−(1−p)⁴)); the logic: discounting weighted at each date by the probability of reaching that point without default."),
    "c18-019": dict(
        q="What is the ABX.HE index? Who is it useful for?",
        a="From the obligations of 20 <b>home equity</b> MBS issuers; 5 sub-indices (one security from each issuer), ratings from AAA to BBB−. Rolls on 19 January and 19 July; each series with new mortgage loans → unlike iTraxx/CDX there are <b>vintages</b>. "
          "The investor receives (pays) the fixed coupon set at the roll and makes (receives) floating payments on interest/principal shortfalls. Those hedging mortgage debt exposure (e.g., short mortgage debt) buy ABX. Started in 2006–2007; quoted on a price basis."),
    "c18-020": dict(
        q="What are LCDS and LCDX? The basic difference from CDS (cancellability) and quoting?",
        a="LCDS: the deliverable obligation is not a bond but a <b>secured</b> syndicated loan in the US (unfunded). LCDX: 100 equally weighted LCDS; the secondary leveraged loan market; fixed coupon (quarterly), <b>clean price</b> basis (if the price falls the spread rises). On a credit event the seller pays N and takes the loan (cash settlement via auction also possible). "
          "<b>Cancellable</b>: if the issuer repays the loan and takes no new debt, there is no deliverable obligation → if no new loan within 30 business days it leaves the index by dealer vote; uncertain maturity → the PV must account for the probability of early repayment (like a risky DV01). iTraxx/CDX are quoted in spread, LCDX/ABX in price (equity tranche upfront + fixed 500 bp running).",
        ex="An upgraded issuer can repay old debt and take cheaper new debt. LevX: the European leveraged loan index."),
    "c18-021": dict(
        q="How did the 2007–2008 crisis affect these markets? A short history of the indices?",
        a="The crisis brought the funded CDO market to a standstill; indices and tranches kept trading without structural changes, interest in ABX, LCDX and LevX increased. "
          "History: in 2003 JP Morgan and Morgan Stanley <b>Trac-X</b>; a few months later Deutsche Börse + 7 banks <b>iBoxx</b>. Competition split the market; iBoxx prevailed; merger → <b>Dow Jones iTraxx</b> in Europe/Asia (International Index Co), <b>Dow Jones CDX</b> in North America (CDS IndexCo)."),
    "c18-022": dict(
        q="Compress Chapter 18 into one sentence and one relation.",
        a="Relation: tranche loss = \\(\\min(\\max(L-a,0),d-a)\\); its price depends on the distribution of L, which depends on the average p and the correlation ρ. "
          "Sentence: <b>Index = a DV01-weighted unfunded CDO; tranches are different slices of the same loss distribution; as correlation rises probability mass escapes to the ends → the equity seller is long, the senior seller short correlation; the roll, restructuring and convexity complicate index arbitrage.</b>"),
    "c18-023": dict(
        q="Variation: 3 independent names, p = 10%. Payout probabilities of the equity (first default), mezzanine (second) and senior (third) tranches? What if correlation were 1?",
        a="Independent: \\(1-0.9^3=\\)<b>27.1%</b>; \\(P(D\\ge2)=3(.01)(.9)+.001=\\)<b>2.8%</b>; \\(P(D=3)=\\)<b>0.1%</b>. ρ = 1: all three together → all <b>10%</b>. Equity's risk falls (27% → 10%), senior's rises (0.1% → 10%): correlation redistributes risk across tranches."),
    "c18-024": dict(
        q="Weekly application: find the current series, coupon and spread of iTraxx Europe Main and Crossover from Markit/news sources. How many names changed at the last roll? Is there a Turkish company in Crossover? What data would you need to compare the index spread with the simple average of its components?",
        a="Open-ended. Check: roll dates (20 March/September), series number, fixed coupon (Main generally trades with a 100 bp coupon, Crossover 500 bp — verify from the current document), upfront ↔ spread conversion with the risky annuity."),
}
