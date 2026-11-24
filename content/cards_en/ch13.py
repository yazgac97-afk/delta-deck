TITLE = "Fixed-income engineering: swap framework, forward Libor model, change of measure"

DIAG_TEXT = {
    "3 dönemlik forward ödeyici swap (t0'da imza, t1'de başlar)": "3-period forward payer swap (signed at t0, starts at t1)",
    "FRA şeridi: Libor al, farklı F'ler öde (t0 değeri 0)": "FRA strip: receive Libor, pay different F's (t0 value 0)",
    "Swap'ı tersle: sabit s al, Libor öde (t0 değeri 0)": "Reverse the swap: receive fixed s, pay Libor (t0 value 0)",
    "Sonuç: iki BİLİNEN akış takası → PV eşit": "Result: exchange of two KNOWN flows → equal PV",
    "t1 vadeli iskonto bonosu al": "Buy the t1 discount bond",
    "t4 vadeli, s kuponlu tahvili açığa sat (değeri = B(t0,t1))": "Short the t4-maturity bond with coupon s (value = B(t0,t1))",
    "= Sabit ödeyici forward swap (t1'deki 1$ Libor'la çevrilir → değişken bacak)": "= Forward payer swap (the 1$ at t1 is rolled at Libor → floating leg)",
    "Vanilya: Libor t_i'de belirlenir, t_{i+1}'de ödenir": "Vanilla: Libor set at t_i, paid at t_{i+1}",
    "In-arrears: t_{i+1}'de az önce gözlenen L_{t_{i+1}} ödenir": "In-arrears: at t_{i+1} the just-observed L_{t_{i+1}} is paid",
}

EN = {
    "c13-001": dict(
        q="The history of fixed-income modeling: short rate → HJM → BGM. Which is the market standard today?",
        a="For a long time <b>short-rate</b> modeling was most common. In 1992 <b>HJM</b> made multifactor arbitrage-free term structures possible but the market continued with the short rate. "
          "Today the <b>Forward Libor / Brace-Gatarek-Musiela (BGM)</b> model is becoming the market standard in pricing and risk management."),
    "c13-002": dict(
        q="What are the three basic principles of swap engineering (Chapter 5), and how do they connect to swaptions?",
        a="(1) Swaps are almost always designed to have <b>zero</b> initial value. (2) What delivers the zero is a <b>spread or rate</b> chosen for that purpose. "
          "(3) Multiple settlements → the swap rate is a kind of <b>average</b> of short-term floating rates. This both imposes arbitrage conditions and allows trading the volatility of the average through <b>swaptions</b>; swaption volatility depends on the sub-period (cap/floor) volatilities → complex products like CMS."),
    "c13-003": dict(
        q="Draw the cash flows of a 3-period forward payer swap. Which are the reset and settlement dates?",
        a="Notional N, tenor δ. Signed at t0, starts at t1 (forward), ends at \\(T=t_4\\). Reset dates \\(\\{t_1,t_2,t_3\\}\\): \\(L_{t_i}\\) is set. "
          "Settlement \\(\\{t_2,t_3,t_4\\}\\): \\(\\delta Ns_{t_0}\\) against \\(\\delta NL_{t_i}\\). \\(t_1-t_0\\) need not equal δ (taken equal for convenience of notation)."),
    "c13-004": dict(
        q="What are the three components of the fixed-income framework?",
        a="(1) <b>Swaps</b>. (2) Default-free <b>discount bonds</b> \\(B(t_0,T_i)\\): 'discounts'; regardless of slope \\(B(t_0,T_1)\\gt B(t_0,T_2)\\gt\\dots\\). "
          "(3) Paid-in-arrears <b>FRAs</b> \\(t_i\\times t_{i+1}\\): net \\([L_{t_i}-F(t_0,t_i)]N\\delta\\) at \\(t_{i+1}\\). FRA fixed payments are not equal to each other or to the swap rate."),
    "c13-005": dict(
        q="Cash flow equivalence: what follows from an FRA strip and a swap?",
        a="The market is willing to give both \\(\\{F(t_0,t_i)N\\delta\\}\\) (FRAs) and \\(\\{s_{t_0}N\\delta\\}\\) (swap) for the same floating strip \\(\\{L_{t_i}N\\delta\\}\\), both with no upfront payment and on the same dates. "
          "Combining: a <b>known</b> fixed \\(\\{s_{t_0}N\\delta\\}\\) is exchanged for a <b>known</b> floating \\(\\{F(t_0,t_i)N\\delta\\}\\) at no cost → equal t0 values; an <b>equation</b> to be used in pricing."),
    "c13-006": dict(
        q="Derive the forward swap rate (general, n payments).",
        a="Value both known flows with discount bonds and equate: \\([\\sum B(t_0,t_{i+1})F(t_0,t_i)]\\delta N=[\\sum B(t_0,t_{i+1})]\\delta Ns_{t_0}\\):"
          "\\[s_{t_0}=\\frac{\\sum_{i=1}^nB(t_0,t_{i+1})F(t_0,t_i)}{\\sum_{i=1}^nB(t_0,t_{i+1})}\\]"
          "The equality says two things: the swap's t0 value is zero; and it is the equation that determines the only unknown \\(s_{t_0}\\). (Default-free bonds → counterparty risk ignored.)"),
    "c13-007": dict(
        q="Interpretation of the swap rate: a weighted average of what? What do the weights depend on? For which FRA type is it valid?",
        a="\\[s_{t_0}=\\sum\\omega_iF(t_0,t_i),\\quad\\omega_i=\\frac{B(t_0,t_{i+1})}{\\sum_jB(t_0,t_{j+1})},\\quad\\sum\\omega_i=1\\]"
          "An average of <b>paid-in-arrears</b> FRA rates (a Libor-in-arrears FRA requires a convexity adjustment). The weights come from bond prices, which come from forwards: \\(B(t_0,t_i)=1/\\prod_{j=0}^{i-1}(1+\\delta F(t_0,t_j))\\) → swap, FRA and bond markets are linked through <b>nonlinear</b> functions of forwards; the arbitrage-free dynamics of forwards is the key to everything."),
    "c13-008": dict(
        q="What is the terminological difference between paid-in-arrears and Libor-in-arrears?",
        a="<b>Paid-in-arrears</b>: the \\(t_i\\) payment is determined by the Libor observed at the previous settlement (\\(t_{i-1}\\)) (normal). "
          "<b>Libor-in-arrears</b>: the Libor of \\(t_i\\) is used to determine the \\(t_i\\) cash flow (unnatural; convexity adjustment)."),
    "c13-009": dict(
        q="Example: FRA (semiannual) 0×6 4.05–4.07, 6×12 4.15–4.17, 12×18 4.32–4.34, 18×24 4.50–4.54; strip 12m 96.00–96.02, 18m 93.96–93.99, 24m 91.88–91.92. Are the data arbitrage-free? Bid/ask of the 6–24 month forward swap?",
        a="Check: \\(B(0,2)^{ask}=\\frac{100}{(1+.5(.0405))(1+.5(.0415))}=96.02\\) ✓ (the others match too). "
          "Weights (with ask bond prices): \\(96.02/281.93=.341\\), \\(.333\\), \\(.326\\) (roughly equal). "
          "\\(s^{ask}=.341(4.17)+.333(4.34)+.326(4.54)=\\)<b>4.34</b>; \\(s^{bid}=.341(4.15)+.333(4.32)+.326(4.50)=\\)<b>4.32</b>.",
        ex="Note: the bond's <b>ask</b> price comes from the FRA's <b>bid</b> rates (lower rate → higher price)."),
    "c13-010": dict(
        q="What is the closest real-market counterpart of \\(B(t_0,t_i)\\), and why can't it be used directly?",
        a="In the US, <b>Treasury strips</b> (cash flows separated from existing Treasuries). They are not few in number but are <b>illiquid</b>, and for technical reasons their quotes cannot be used in place of \\(B(t_0,t_i)\\). Swap and FRA markets, by contrast, are liquid."),
    "c13-011": dict(
        q="By substituting \\(1+\\delta F=B(t_i)/B(t_{i+1})\\) into the swap formula, derive an alternative synthetic for the forward swap.",
        a="Telescoping sum: \\[s_{t_0}=\\frac{B(t_0,t_1)-B(t_0,t_4)}{\\delta\\sum_{i=1}^3B(t_0,t_{i+1})}\\]"
          "→ \\(B(t_0,t_1)-[s\\delta B(t_0,t_2)+s\\delta B(t_0,t_3)+B(t_0,t_4)(1+\\delta s)]=0\\). "
          "<b>Forward payer swap = {buy the t1 discount bond, sell (forward) the t4-maturity bond with coupon s}</b>; (41) says the two prices are equal → no net cash at t0, +1 at t1, then outflows of coupons and principal. No need to replicate the floating flows: the 1\\$ at t1 is deposits rolled at each future day's Libor."),
    "c13-012": dict(
        q="Mark the swap to market after time Δ (from the fixed payer's view). Why does swap book management depend nonlinearly on forward dynamics?",
        a="The new swap rate \\(s_{t_0+\\Delta}\\) is against the same floating strip. Value:"
          "\\[[s_{t_0+\\Delta}-s_{t_0}]N\\delta\\sum_iB(t_0+\\Delta,t_{i+1})\\]"
          "In terms of FRAs: \\((N\\delta\\sum\\omega_{it_0}F(t_0,t_i)-N\\delta\\sum\\omega_{i,t_0+\\Delta}F(t_0+\\Delta,t_i))\\sum B(t_0+\\Delta,t_{i+1})\\) (fixed receiver). The weights also change over time → nonlinear dependence."),
    "c13-013": dict(
        q="If two of the swap, FRA and bond markets are given, how is the third found? What is the 'curve algorithm'?",
        a="With spot swap rates \\(s^n_{t_0}\\) (n = 1…30 years) and \\(B_i/B_{i+1}=1+\\delta F_i\\), for δ = 1 n equations in n forwards → all forwards. "
          "Then \\(B(t_0,t_{i+1})=1/\\prod_{j=0}^i(1+\\delta F(t_0,t_j))\\) → pricing FRAs and bonds from the swap market = <b>curve algorithm</b>. In reverse: bonds from forwards, then the <b>swap curve</b> with the swap formula.",
        ex="If δ = ¼ or ½ there are more forward unknowns than annual swap quotes → interpolation/modeling needed. Swaps trade from 2 years (a 1-year swap is a trivial FRA)."),
    "c13-014": dict(
        q="What are the three real-world complications of moving between swaps/FRAs/bonds?",
        a="(1) Swaps are annual, FRAs/Eurodollars have 3–6 month tenors → <b>interpolating</b> swap rates within the year. "
          "(2) Market-traded FRAs settle when Libor is observed (not paid-in-arrears) but are consistent with the formulas; <b>futures</b> (Eurocurrency) are more transparent and liquid but need a <b>convexity adjustment</b>. "
          "(3) Liquidity depends on maturity: FRAs are liquid at the short end, swaps at the long end → beyond 5 years you can't go from FRAs to swaps, and at very short maturities you can't go from swap quotes."),
    "c13-015": dict(
        q="Why is the curve built from the Libor curve a 'swap curve' and not the Treasury curve?",
        a="Libor in fact applies to <b>AA</b> credits (BBA panel banks AA/AA−). The academic convention treats Libor as default-free but this procedure gives the <b>swap curve</b>; it lies above the Treasury/government curve, the difference = the <b>swap spread</b> curve.",
        ex="The book: in the 2007–2008 credit crisis Libor was unstable, sometimes behaving like an A or lower rated credit."),
    "c13-016": dict(
        q="What is the basic idea of the Forward Libor Model? Why does it look hard?",
        a="Turn each forward rate's dynamics into a <b>martingale</b> under an appropriately chosen <b>forward measure</b>; thanks to the links, the dynamics of other fixed-income instruments are generated from these. "
          "Difficulty: depending on the instrument, the dynamics of <b>different</b> forward rates must be written under the <b>same</b> measure → recursive Girsanov-type changes of measure are needed. The discrete framework makes this intuitive."),
    "c13-017": dict(
        q="What are the four simple securities and the payoff matrix D (4 states at t2) in the discrete framework?",
        a="(1) \\(B(t_0,t_2)\\), (2) \\(B(t_0,t_3)\\), (3) the savings account paying in arrears \\(R_{t_2}=(1+\\delta L_{t_0})(1+\\delta L_{t_1})\\), (4) an FRA made at t0 and settled at t2 (notional 1): \\((L_{t_1}-F_{t_0})\\delta\\). "
          "\\[\\begin{bmatrix}1\\\\B(t_0,t_2)\\\\B(t_0,t_3)\\\\0\\end{bmatrix}=\\begin{bmatrix}R^{uu}&R^{ud}&R^{du}&R^{dd}\\\\1&1&1&1\\\\B^{uu}_{t_2}&\\cdots&&B^{dd}_{t_2}\\\\\\delta(F-L^u_{t_1})&\\delta(F-L^u_{t_1})&\\delta(F-L^d_{t_1})&\\delta(F-L^d_{t_1})\\end{bmatrix}Q\\]"
          "\\(Q_{ij}\\gt0\\). The FRA's value is zero at the start; \\(B^{ij}_{t_2}\\) is the (random) value at t2 of the t3-maturity bond."),
    "c13-018": dict(
        q="Why is the risk-neutral measure inconvenient in an interest rate setting? Derive.",
        a="\\(\\tilde p_{ij}=R^{ij}_{t_2}Q_{ij}\\); from the FRA row:"
          "\\[F_{t_0}=\\frac{E^{\\tilde P}_{t_0}[L_{t_1}/R_{t_2}]}{E^{\\tilde P}_{t_0}[1/R_{t_2}]}\\]"
          "\\(R_{t_2}\\) is random and not independent of \\(L_{t_1}\\) → cannot be taken outside the expectation: \\(F(t,t_i)\\ne E^{\\tilde P}_t[L_{t_i}]\\). The forward is a <b>biased</b> forecast under \\(\\tilde P\\); \\(E^{\\tilde P}_t[L_{t_i}]\\) is in fact the <b>futures</b> rate → the bias = the convexity adjustment. "
          "F is not a martingale: \\(F_{t+\\Delta}-F_t=a(F_t,t)F_t\\Delta+\\sigma F_t\\Delta W\\); a(.) must be calibrated (HJM does this with continuously compounded instantaneous forwards, far from Libor markets and numerically unstable)."),
    "c13-019": dict(
        q="Define the t2-forward measure. What is the general pricing equation under the T-forward measure; which ratio is a martingale?",
        a="Second row \\(B(t_0,t_2)=\\sum Q_{ij}\\) → \\(\\tilde p^{t_2}_{ij}=Q_{ij}/B(t_0,t_2)\\). The superscript is essential (a separate measure for each forward)."
          "\\[C_t=B(t,T)E^{\\tilde P^T}_t[C_T]\\]"
          "\\(Z_t=C_t/B(t,T)\\) — i.e., the <b>T-forward value</b> of \\(C_t\\) — is a martingale under \\(\\tilde P^T\\); the measure works with 'dollars dated T'."),
    "c13-020": dict(
        q="Derive the critical result of the Forward Libor Model: under which measure is the forward rate a martingale?",
        a="Divide the FRA row by \\(B(t_0,t_2)\\), substitute \\(\\tilde p^{t_2}\\): \\(F_{t_0}=\\sum L^i_{t_1}\\tilde p^{t_2}_i=E^{\\tilde P^{t_2}}_{t_0}[L_{t_1}]\\) → the forward is <b>unbiased</b> under its own measure. "
          "General: \\(1+\\delta F(t,T)=\\frac{B(t,T)}{B(t,T+\\delta)}\\) → \\(F(t,T,T+\\delta)\\) is a martingale under \\(\\tilde P^{T+\\delta}\\), no drift:"
          "\\[F_{t+\\Delta}-F_t=\\sigma_tF_t\\Delta W_t\\]"
          "<b>Each forward rate is a martingale under its own forward measure \\(\\tilde P^{T_i+\\delta}\\)</b>; the only parameter needed is its volatility. But the [T−δ,T] forward is not a martingale under \\(\\tilde P^{T+\\delta}\\)."),
    "c13-021": dict(
        q="Two forward rates F(t0,t1) and F(t0,t2): the dynamics of each under its own measure, and the mean of the Wiener increment under the 'foreign' measure?",
        a="\\(F(t_1,t_2)-F(t_0,t_2)=\\sigma_2F(t_0,t_2)\\Delta W^{t_3}_{t_1}\\), \\(F(t_2,t_2)-F(t_1,t_2)=\\sigma_2F(t_1,t_2)\\Delta W^{t_3}_{t_2}\\) (\\(\\tilde P^{t_3}\\)); \\(F(t_1,t_1)-F(t_0,t_1)=\\sigma_1F(t_0,t_1)\\Delta W^{t_2}_{t_1}\\) (\\(\\tilde P^{t_2}\\)). "
          "But \\(E^{\\tilde P^{t_2}}_{t_0}[\\Delta W^{t_3}_{t_1}]=\\lambda^{t_2}_{t_0}\\Delta\\ne0\\): a <b>mean correction</b>. Variances are the same across measures (Girsanov, approximately in discrete time); single factor → increments of the same period are perfectly correlated, covariance ≈ Δ."),
    "c13-022": dict(
        q="Why is the risk-neutral measure the right working probability for equity products and the forward measure for rate products?",
        a="Equities: \\(\\tilde P\\) fits lognormal models, the drift is a known simple function of r; a constant short rate is reasonable at short maturities. "
          "Contracts written on rates: \\(\\tilde P\\) gives complex drifts that cannot be captured by martingales, hard to calibrate. Appropriate forward (and swap) measures give martingale equalities and make computing drifts easier even when they are not zero."),
    "c13-023": dict(
        q="Monte Carlo: you simulated F(t,t2) under \\(\\tilde P^{t_3}\\). Can you use the same random numbers for F(t,t1)?",
        a="No: the \\(\\Delta W^3\\) have zero mean under \\(\\tilde P^{t_3}\\); under \\(\\tilde P^{t_2}\\) they are \\(N(\\lambda^{t_2}_{t_0}\\Delta,\\Delta)\\). Corrected dynamics:"
          "\\[F(t_1,t_1)=F(t_0,t_1)-\\sigma_1F(t_0,t_1)\\lambda^{t_2}_{t_0}\\Delta+\\sigma_1F(t_0,t_1)\\Delta W^{t_3}_{t_1}\\]"
          "The \\(\\tilde P^{t_2}\\) expectation gives \\(F(t_0,t_1)\\). λ must be computed in advance."),
    "c13-024": dict(
        q="When is a change of measure unnecessary and when is it essential? Give an example.",
        a="If cash flows are <b>additive</b> and each flow depends on a <b>single</b> forward (FRA, each leg of a swap): each flow is valued with its own zero-drift equation and summed with the observed \\(B(t,T_i)\\). "
          "In a <b>CMS swap</b> each settlement depends nonlinearly on several forwards → all forwards must be projected jointly under a single measure."),
    "c13-025": dict(
        q="Write the three results needed for the change-of-measure technique.",
        a="<b>Result 1:</b> \\(1+F(t,t_i)\\delta=\\frac{B(t,t_i)}{B(t,t_{i+1})}\\): a normalized asset price → a martingale under \\(\\tilde P^{t_{i+1}}\\). "
          "<b>Result 2:</b> \\(\\tilde p^{t_i}_j=Q_j/B(t,t_i)\\) (the conversion factor is constant across j). "
          "<b>Result 3:</b> \\(\\tilde P^{t_{i+1}}\\) for \\(t_i\\) probabilities: \\(\\tilde p^{t_{i+1}}_j=\\frac{B(t_i,t_{i+1})_j}{B(t,t_{i+1})}Q_j\\) — since the bond hasn't matured yet at \\(t_i\\), the factors depend on the state."),
    "c13-026": dict(
        q="Derive the mean under \\(\\tilde P^{t_{i+2}}\\) of \\(\\Delta W^1\\) (zero-mean under \\(\\tilde P^{t_{i+1}}\\)).",
        a="Insert \\(\\frac{B(t,t_{i+2})B(t_i,t_{i+2})_j}{B(t,t_{i+2})B(t_i,t_{i+2})_j}\\equiv1\\) into \\(\\sum\\Delta W^{1j}\\tilde p^{t_{i+1}}_j=0\\), change the probabilities with Result 3, and recognize \\(\\frac{B(t_i,t_{i+1})_j}{B(t_i,t_{i+2})_j}=1+\\delta F(t_i,t_{i+1})_j\\) via Result 1:"
          "\\[E^{\\tilde P^{t_{i+2}}}_t[\\Delta W^1]=-\\delta E^{\\tilde P^{t_{i+2}}}_t[\\Delta W^1F(t_i,t_{i+1})]\\equiv\\lambda_th\\]"
          "If the forwards are correlated it is nonzero → the mean is a <b>covariance</b>."),
    "c13-027": dict(
        q="Using λ, how do you move the dynamics of F(t,t_i) under \\(\\tilde P^{t_{i+2}}\\)?",
        a="Add and subtract \\(\\sigma_iF\\lambda_th\\): \\(\\Delta W^2=\\lambda_th+\\Delta W^1\\) (zero mean under the new measure):"
          "\\[F(t+h,t_i)=F(t,t_i)-\\sigma_iF(t,t_i)\\lambda_th+\\sigma_iF(t,t_i)\\Delta W^2_{t+h}\\]"
          "It now has a drift, it's not a martingale but it is arbitrage-free; the two forwards are under the same measure → the <b>same</b> random numbers can be used in both SDEs (ideal for Monte Carlo)."),
    "c13-028": dict(
        q="Single-factor Forward Libor Model: SDEs under its own measure and under the terminal measure \\(\\tilde P^{t_n}\\).",
        a="Under its own measure: \\(dF(t,t_i)=\\sigma_iF(t,t_i)dW^{i+1}_t\\) — no rate model needed, only volatility. Under the terminal measure, recursive drift corrections:"
          "\\[dF(t,t_i)=-\\Big[\\sigma_iF(t,t_i)\\sum_{j=i+1}^{n-1}\\frac{\\delta\\sigma_jF(t,t_j)}{1+\\delta F(t,t_j)}\\Big]dt+\\sigma_iF(t,t_i)dW^{t_n}_t\\]"
          "Only the last rate \\(F(t,t_{n-1})\\) is a martingale. Every term in the correction is <b>observable</b> at t → no real drift modeling needed.",
        ex="The book's (133) starts the sum at j = i; this contradicts (134) (it would give F_{n−1} a drift too). Under the terminal measure the standard sum starts at j = i+1."),
    "c13-029": dict(
        q="What is a CMS swap? Explain the book's IFR example and why it is hard to price.",
        a="The fixed leg is exchanged not against single-period Libor but against a <b>multi-period swap rate</b> to be set in the future (e.g., pay 4% for 3 years, receive the 2-year swap rate set at the start of each year). "
          "IFR (1999): European institutional investors bought \\$4 billion+ of CMS-linked notes to bet on rising euro rates; an Italy issue: 4% in year 1, then 78% of the 10-year CMS for 19 years, with a floor coupon. "
          "Each leg depends nonlinearly on several forwards → forwards must be projected <b>jointly</b> under one measure."),
    "c13-030": dict(
        q="Write the settlement of the three FRA types. Using a change of measure, show that the rate of the market-traded FRA equals that of the paid-in-arrears FRA.",
        a="Paid-in-arrears: \\(N\\delta[F-L_{t_i}]\\) at \\(t_{i+1}\\). Market FRA: \\(\\frac{N\\delta[F-L_{t_i}]}{1+\\delta L_{t_i}}\\) at \\(t_i\\). Libor-in-arrears: \\(N\\delta[F-L_{t_i}]\\) at \\(t_i\\). "
          "Market FRA: \\(F=\\frac{E^{\\tilde P^{t_i}}[L/(1+\\delta L)]}{E^{\\tilde P^{t_i}}[1/(1+\\delta L)]}\\). With \\(\\tilde p^{t_i}_j=\\frac{B(t_0,t_{i+1})}{B(t_0,t_i)B(t_i,t_{i+1})_j}\\tilde p^{t_{i+1}}_j\\), \\(1/B(t_i,t_{i+1})_j=1+L^j\\) → the random \\((1+L^j)\\) cancel:"
          "\\[F(t_0,t_i)=E^{\\tilde P^{t_{i+1}}}_{t_0}[L_{t_i}]\\]"
          "The same forward rate; the unbiased forecast of Libor under the right measure."),
    "c13-031": dict(
        q="Mark a paid-in-arrears FRA to market at t1 when t0 < t1 < t_i. Why is the market convention correct?",
        a="Convention: substitute the t1 forward for the random \\(L_{t_i}\\) → \\([F(t_1,t_i)-F(t_0,t_i)]N\\delta\\). Its correctness: under the natural measure \\(\\tilde P^{t_{i+1}}\\)"
          "\\[E^{\\tilde P^{t_{i+1}}}_{t_1}[L_{t_i}-F(t_0,t_i)]N\\delta=[F(t_1,t_i)-F(t_0,t_i)]N\\delta\\]"
          "because under this measure \\(F(t_1,t_i)\\) is the unbiased forecast of \\(L_{t_i}\\). (A value dated \\(t_{i+1}\\); multiply by \\(B(t_1,t_{i+1})\\) to discount to today.)"),
    "c13-032": dict(
        q="How is the CMS rate priced? The industry approach and the Forward Libor + Monte Carlo approach.",
        a="Industry: take swaption volatilities, use that the swap rate is a martingale under the <b>annuity measure</b>, estimate the convexity adjustment \\(cms_t=s^f_t+\\epsilon_t\\). "
          "Forward Libor: a 2-period forward CMS (pay \\(x_{t_0}\\) at t2 and t3, receive the 2-period spot swap rate), under \\(\\tilde P^{t_3}\\):"
          "\\[x_{t_0}=\\frac{\\sum_j[s^j_{t_1}D^j_2+s^j_{t_2}D^j_3]}{\\sum_j[D^j_2+D^j_3]},\\quad D^j_2=\\frac{1}{(1+L^j_{t_0})(1+L^j_{t_1})},\\ D^j_3=\\frac{D^j_2}{1+L^j_{t_2}}\\]"
          "F(t0,t1), F(t0,t2) are simulated under the same measure (with corrections); the swap rates come from the same paths. Shock the volatilities/initial forwards and repeat → Greeks."),
    "c13-033": dict(
        q="What is the difference between a Libor in-arrears swap and a vanilla swap?",
        a="In a vanilla swap \\(L_{t_i}\\) is set at \\(t_i\\) and paid at \\(t_{i+1}\\). In in-arrears the payment dates are the same but the settlement at \\(t_{i+1}\\) uses \\(L_{t_{i+1}}\\) observed <b>just</b> at \\(t_{i+1}\\) (the fixing is delayed). This small change seriously changes pricing; forward Libor volatilities enter the price directly through the convexity adjustment.",
        ex="In reality Libor is set 2 business days before t_i; the book ignores this to simplify the formulas."),
    "c13-034": dict(
        q="Value the floating leg of an in-arrears swap with a change of measure. Why does the convexity adjustment increase the in-arrears rate?",
        a="\\(L_{t_2}\\) paid at \\(t_2\\): multiply and divide by \\((1+\\delta L)\\), change measure with \\(\\tilde p^{t_2}_i\\frac{B(t_2,t_3)_iB(t_0,t_2)}{B(t_0,t_3)}=\\tilde p^{t_3}_i\\): \\(E^{t_2}[B(t_0,t_2)L_{t_2}]=B(t_0,t_3)E^{t_3}[L_{t_2}(1+\\delta L_{t_2})]\\). "
          "\\(E^{t_3}[L_{t_2}]=F\\), lognormal: \\(E^{t_3}[L^2_{t_2}]=F^2e^{\\sigma^2(t_2-t_0)}\\) →"
          "\\[\\text{Float}=\\underbrace{\\sum B(t_0,t_{i+1})F_i\\delta N}_{\\text{vanilla}}+\\underbrace{\\sum B(t_0,t_{i+1})\\delta F_i^2e^{\\sigma_i^2\\tau_i}\\delta N}_{\\text{convexity}\\gt0}\\]"
          "Positive → \\(s_{t_0}\\lt\\tilde s_{t_0}\\). The volatilities are <b>caplet</b> volatilities; the value doesn't depend on correlation between forwards; it may differ from swaption volatilities.",
        ex="The book writes the volatility as time-dependent \\(\\sigma_{t_2}(u)\\): \\(e^{\\int_{t_0}^{t_2}\\sigma_{t_2}(u)^2du}\\); with constant σ, \\(e^{\\sigma^2\\tau}\\). In (180)'s first convexity term the square of F seems to be missing (typesetting)."),
    "c13-035": dict(
        q="Single-period in-arrears special case: the futures-forward convexity adjustment. Is the futures price above or below the forward price?",
        a="A Eurodollar futures exchanges \\(f_{t_0}\\) for \\(L_{t_i}\\) at \\(t_i\\); a forward exchanges \\(F_{t_0}\\) for \\(L_{t_{i-1}}\\) at \\(t_i\\) → a single-period in-arrears comparison. "
          "The futures rate is <b>higher</b> than the forward rate by the convexity adjustment; therefore the futures <b>price</b> (100 − rate) is <b>lower</b> than the forward price.",
        ex="The book writes \\(f-F=\\delta F^2e^{\\int\\sigma^2}\\). With the logic in (174), going back to the \\(t_i\\) measure gives \\(f-F=\\frac{\\delta F^2(e^{\\sigma^2\\tau}-1)}{1+\\delta F}\\) (it must vanish as σ → 0). There is also a separate daily margining effect."),
    "c13-036": dict(
        q="The basic features of a cross-currency swap: principal exchange, replication, users.",
        a="Two principals (one per currency), at the spot rate. Exchange at the start is optional (required for the bank), <b>exchange at maturity is essential</b>: the swap is replicated with money-market deposits/FRNs in different currencies, which are repaid at maturity. "
          "The initial exchange is replicated by a spot trade at the same rate. All FX forwards are in fact cross-currency swaps; banks manage long-dated FX forwards on this desk. It carries FX risk. Eurobond issuers issue in the cheapest currency and swap into the currency they want."),
    "c13-037": dict(
        q="Why isn't Libor flat exchanged for Libor flat in a cross-currency swap? How is the basis quoted?",
        a="Two reasons: (1) daily <b>supply-demand</b> imbalances (excess demand to pay Libor in a given currency → positive spread; below 15 bp in major currencies). (2) <b>Credit risk</b> difference (e.g., the party paying Philippine peso Libor is riskier → higher spread). "
          "Convention: the currency swap spread (<b>basis</b>) is quoted against USD Libor."),
    "c13-038": dict(
        q="What is a quanto (differential) swap? When does it become 'cheap'? Why are FAS 133 / IAS 39 relevant?",
        a="One party pays USD Libor and receives Euro Libor but <b>both payments are in the same currency</b> → a pure international interest differential position, no FX risk. "
          "It becomes cheap if one of the two forward curves is low at the short end and high at the long end. FAS 133 (US) and IAS 39 (Europe): unless derivatives qualify for hedge accounting they are MTM'd through the income statement (vanilla swaps qualify relatively easily)."),
    "c13-039": dict(
        q="What is a basis swap? The most common types and who uses which?",
        a="One party pays USD Libor and receives another money-market rate. Bank liabilities are mostly Libor-based, assets are not. "
          "Common: <b>Fed Funds–Libor</b>, <b>T-bill–Libor</b>, <b>CP–Libor</b>, <b>Prime–Libor</b>. Those fearing a credit crunch: Fed Funds or T-bill basis swaps (the spread widens in a flight to quality). Those in credit card, auto and consumer lending: Prime–Libor."),
    "c13-040": dict(
        q="Difference between par yield and zero-coupon yield. Example: B(0,1) = 96, B(0,2) = 91, B(0,3) = 87 → compute both curves.",
        a="Par yield: the yield of a bond priced exactly at 100 (coupon = yield): \\(\\tilde y\\sum B(t_0,t_i)+B(t_0,T)=1\\) (100 nominal). Zero coupon: \\(B=100/(1+y)^{T-t}\\). "
          "Zero: <b>4.167%, 4.828%, 4.752%</b>. Par: <b>4.167%, 4.813%, 4.745%</b>. Generally different; for coupon bonds maturity doesn't give the average timing of cash and different coupons mean different duration/yield."),
    "c13-041": dict(
        q="Zero-coupon curve from coupon bond prices (bootstrap): how is a synthetic built with a 2-year bond with coupon c and the 1-year rate \\(r_t\\)?",
        a="Portfolio: borrow \\(\\frac{100c}{1+r_t}\\) + buy the 2-year coupon bond → the first coupon repays the loan, leaving \\((1+c)\\) units of a 2-year discount bond:"
          "\\[P(t,t+2)-\\frac{100c}{1+r_t}=\\frac{100(1+c)}{(1+y^2_t)^2}\\]"
          "\\(y^2_t\\) is found; longer ones recursively. Dated but useful in emerging markets without derivatives markets; with default-free bonds."),
    "c13-042": dict(
        q="Compress Chapter 13 into two equations and one sentence.",
        a="\\(s_{t_0}=\\sum\\omega_iF(t_0,t_i)\\), \\(\\omega_i\\propto B(t_0,t_{i+1})\\); and \\(F(t,t_i)=E^{\\tilde P^{t_{i+1}}}_t[L_{t_i}]\\) (a martingale under its own measure). "
          "Sentence: <b>Swap, FRA and bond markets are linked through forwards; each forward is driftless under its own T-forward measure; for products depending nonlinearly on several forwards (CMS, in-arrears) you move to a single measure and add an observable drift/convexity adjustment.</b>"),
    "c13-043": dict(
        q="Variation: if in the example all FRA rates including 18×24 were 4.32 (ask), what would the forward swap rate be? Do the weights need recomputing?",
        a="If all F's are equal the weighted average is that value whatever the weights: <b>4.32</b>. The weights matter only when the F's differ (as the slope increases, the weight of the long end and discounting matter)."),
    "c13-044": dict(
        q="Weekly application: apply the 'curve algorithm' in TL with TLREF OIS/swap quotes and DİBS yields: extract forwards and discount factors from swap rates; compare with the curve from DİBS and interpret the difference (swap spread).",
        a="Open-ended. Steps: (1) collect quotes (note the source and date), (2) bootstrap, (3) difference between the two curves. Per the book the Libor/swap curve is a credit-risky bank curve; in TL a similar bank-government credit spread and liquidity effect is expected. Verify that the quotes are current."),
    "c13-045": dict(
        q="Weekly application: write a single-factor Forward Libor simulation with 2 forward rates in Python (σ1 = 20%, σ2 = 18%). First simulate each under its own measure, then both under the terminal measure with the drift correction; check that the mean of F(t0,t1) is preserved under its own measure and compute the 2-period CMS rate.",
        a="Open-ended. Checkpoints: E[F] ≈ F(t0) under its own measure; under the terminal measure only the last forward is a martingale; the CMS rate should come out slightly above the forward swap rate (convexity)."),
}
