TITLE = "Principal protection techniques: CPPI and DPPI"

DIAG_TEXT = {
    "CPPI (λ = 4): değer tabanın üstünde kalır, risky pay yastığa orantılı": "CPPI (λ = 4): value stays above the floor, risky share proportional to the cushion",
    "Yıl": "Year",
    "Değer": "Value",
    "CPPI değeri V": "CPPI value V",
    "Taban F = 100·e^{−r(T−t)}": "Floor F = 100·e^{−r(T−t)}",
    "Riskli varlık S": "Risky asset S",
    "Gap riski: ani %35 düşüş yastığı negatife iter (V < F)": "Gap risk: a sudden 35% fall pushes the cushion negative (V < F)",
    "Taban F": "Floor F",
    "S (sıçramalı)": "S (with jump)",
}

EN = {
    "c20-001": dict(
        q="How did principal-protected products evolve? Two regulatory reasons for the popularity of the guaranteed products sector?",
        a="First <b>static</b> protection: a default-free bond + a basket of options. Once dynamic replication was understood, synthetic options for risks without traded options → <b>CPPI</b> (constant proportion portfolio insurance); applied to credit indices/tranches; then <b>DPPI</b>. "
          "Regulation: (1) many countries don't allow structured products with 'exotic' risks to be sold without principal protection (a CPPI-protected note); (2) many funds legally can't invest in speculative-grade securities — some dynamic proportion techniques, even if not principal-protected, can get AAA on principal and coupon.",
        ex="The 'guarantee' was originally against market risk; classic guaranteed products may carry credit risk."),
    "c20-002": dict(
        q="The contractual equation of classic principal protection and the 5-year 4.75% example?",
        a="\\[\\text{Guaranteed product (exposure to }S_t)=\\text{Zero-coupon bond}+\\text{Long option (exposure to }S_t)\\]"
          "\\(PV_{t_0}(1+r)^T=N\\). N = 100, 5-year zero-coupon yield 4.75%: <b>79.29</b> into the bond, <b>20.71</b> into options. Exposure \\(\\lambda g_{t_i}S_{t_0}\\) (λ: participation rate, \\(g_{t_i}\\): period return). In reality the structurer's fees also come out of this remainder (upfront).",
        ex="The book writes the bond amount as 79.21 but gives the remainder as 20.7079; 20.71 is consistent with 100/1.0475⁵ = 79.29."),
    "c20-003": dict(
        q="What are the three practical problems of classic principal protection?",
        a="(1) T-maturity zero-coupon rates are <b>very low</b> → the bond is expensive, little is left for the option (2002–2004 5y USD ~2%: \\(100-100/1.02^5\\approx9.4\\); even less after fees — 30–100 bp in Europe, 60–150 bp in the US). "
          "(2) There are <b>no options</b> on the desired underlying (e.g., hedge funds, credit tranches). (3) Depending on volatility, options are very <b>expensive</b> → no meaningful participation rate."),
    "c20-004": dict(
        q="What is CPPI's basic idea compared with the classic method, and its advantages?",
        a="Classic: buy the zero coupon, use the rest for options. CPPI: <b>any</b> amount can be invested in the risky asset <b>as long as</b> the portfolio value stays above the value of the zero-coupon bond during the investment; if needed the risky position is liquidated and the bond bought → principal is still protected. Not limited to 'leftover' funds. "
          "Advantage: higher participation; applicable even when rates are low or the underlying has no options. <b>Constant leverage</b> (variable in DPPI). Credit example: tranches have limited upside/unlimited downside; CPPI limited downside/unlimited upside but exposed to CDS market risk; the rating of its coupons improves Basel II capital treatment."),
    "c20-005": dict(
        q="Write the CPPI algorithm: floor, cushion, risky investment, cash and rebalancing rules.",
        a="\\(V_{t_0}=N\\). <b>Floor</b> \\(F_{t_0}=\\frac{N}{(1+r)^T}\\) (fees, if any, are deducted from it). <b>Cushion</b> \\(Cu_{t_0}=V_{t_0}-F_{t_0}\\). Constant leverage \\(\\lambda\\gt1\\):"
          "\\[R_{t_0}=\\lambda[V_{t_0}-F_{t_0}],\\quad D_{t_0}=V_{t_0}-R_{t_0}\\]"
          "(If R > V the difference is borrowed.) At each \\(t_i\\) (\\(t_i-t_{i-1}=\\delta_i\\)) repeat while \\(F_{t_i}\\lt V_{t_i}\\): if things go well increase the risky share, if badly reduce it. If \\(V_{\\tau^*}=F_{\\tau^*}\\), liquidate the risky position and move fully to cash → N guaranteed at T."),
    "c20-006": dict(
        q="What is 'gap risk' in CPPI and why does it arise?",
        a="The cash \\(D_{t_0}\\) is <b>less</b> than the value of the T-maturity default-free zero coupon \\(B(t_0,T)N\\). If there is a sudden large downward <b>jump</b> in S, the note won't have enough cash to switch to the zero coupon; worse still if the jump also raises \\(B(t_i,T)\\) through a flight to quality. The portfolio value falls below the floor: \\(V_t\\lt F_t\\)."),
    "c20-007": dict(
        q="Derive the dynamics of the cushion in a Black-Scholes setting.",
        a="\\(dS=\\mu Sdt+\\sigma SdW\\), \\(R_t=\\lambda Cu_t\\), \\(dCu=(V-R)\\frac{dB}{B}+R\\frac{dS}{S}-dF\\), \\(dF=F\\frac{dB}{B}\\) →"
          "\\[dCu_t=(1-\\lambda)Cu_t\\frac{dB_t}{B_t}+\\lambda Cu_t\\frac{dS_t}{S_t}=(\\lambda(\\mu-r)+r)Cu_tdt+\\lambda\\sigma Cu_tdW_t\\]"
          "A geometric SDE: \\(Cu_t=Cu_{t_0}e^{(\\lambda(\\mu-r)+r-\\frac{\\lambda^2\\sigma^2}{2})(t-t_0)+\\lambda\\sigma W_t}\\); \\(V_t=F_{t_0}e^{r(t-t_0)}+Cu_t\\).",
        ex="The book's (18) writes 'λσc dW' in the vol term; the correct form is λσCu dW."),
    "c20-008": dict(
        q="What are CPPI's two 'unrealistic' results in the continuous (jump-free) model? Why is a high λ imprudent in reality?",
        a="(1) The cushion never becomes negative: as Cu → 0 the coefficient \\(\\lambda Cu_t\\) also goes to 0, the Wiener process is continuous → at worst Cu = 0, the zero coupon matures at 100 → principal is 'always' protected. "
          "(2) Under the real measure \\(E^P[V_t]=F_t+Cu_{t_0}e^{(r+\\lambda(\\mu-r))(t-t_0)}\\): with \\(r\\lt\\mu\\) the expected value grows without bound as λ grows → always the highest leverage. "
          "In reality: (a) <b>borrowing limits</b>, (b) S can jump → as Cu → 0 a downward jump makes Cu negative (\\(V_t\\lt F_t\\), gap risk), and λ > 1 magnifies the jump.",
        ex="The book's (21)/(23) are garbled in typesetting; the above is the expectation following directly from (19)–(20)."),
    "c20-009": dict(
        q="How is the leverage λ chosen?",
        a="First set an acceptable <b>gap probability</b> threshold from the investor's risk preferences; working backward with observed volatility and <b>jump</b> parameters, find the λ that equates the gap probability to this threshold (Monte Carlo or the semi-parametric methods in Cont and Tankov 2007). The choice is <b>model-dependent</b>."),
    "c20-010": dict(
        q="The algorithm for applying CPPI to the iTraxx equity tranche, and the ABN AMRO/AXA example?",
        a="(1) Take N = 100 from the investor. (2) Cushion = par − cost of the zero coupon. (3) \\(\\lambda Cu_t\\) into the risky asset = the iTraxx 0–3% equity tranche (unfunded); the remaining cash in deposits/collateral. (4) As the equity price moves, reallocate to keep leverage at λ. "
          "ABN AMRO + AXA: the first principal-protected credit derivative fund aimed at retail (allowed by the French regulator); like an actively managed synthetic CDO, at least 100 CDS references (started with ~120 names); CPPI on a binary basis: if the CDS basket goes very badly, the zero coupon is bought and the fund effectively closes."),
    "c20-011": dict(
        q="If the equity tranche is quoted with an upfront q, how are the risky amount and the tranche notional related? Example: q = 20%, swap curve 5.095%, λ = 2, 5 years.",
        a="\\[N^{Eq}_{t_i}=\\frac{R_{t_i}}{1-q_t}\\]"
          "Floor \\(=100/1.05095^5\\approx\\)<b>78</b>; cushion <b>22</b>; risky \\(2\\times22=\\)<b>44</b>; \\(N^{Eq}=44/0.8=\\)<b>55</b> (sell equity protection; upfront \\(0.2\\times55=11\\)). "
          "Collateral: \\(q_tN^{Eq}+(100-\\lambda Cu)=11+44=55\\); the remaining 56 of the 100 is in a Libor deposit. Net risky exposure 55 − 11 = 44. If q rises (the tranche loses value) reduce the risky share, if it falls increase it.",
        ex="Example: at a quote of q = 12%/12.5%, the seller receives \\$12 upfront for 100 of protection and holds it."),
    "c20-012": dict(
        q="If q falls from 20% to 15%, how do the value of the risky asset and the portfolio value change?",
        a="Risky value \\(55(1-0.15)=46.75\\) → an increase of <b>2.75</b> (= 55 × .05; by closing via buying protection at 15% you take back the 44 of collateral and realize a 2.75 profit; the position isn't closed but adjusted). "
          "\\(V_{t_1}=100(1.05095)+2.75+11(.05)+55(.05)\\approx\\)<b>111.15</b>: interest on 100, capital gain from the q move, the Libor return on the upfront, 500 bp running on 55.",
        ex="Although the book talks about daily rebalancing, this computation uses 1-year interest and running; the logic is illustrative."),
    "c20-013": dict(
        q="Why can CPPI be considered as dynamically replicating a long option position?",
        a="It increases the risky share on the way up and reduces it on the way down → a convex, long-option-like payoff; a long option is <b>long volatility</b>, high volatility is good for the option holder. An option can be replicated with a dynamic adjustment technique that increases instantaneous volatility.",
        ex="But under jump risk (gap) this replication fails; CPPI also reinforces market direction (it sells as the market falls)."),
    "c20-014": dict(
        q="What is DPPI (dynamic/variable proportion portfolio insurance)? To which variables can leverage be tied?",
        a="CPPI's constant λ becomes a <b>variable</b> \\(\\lambda_{t_i}\\) determined by an algorithm (e.g., Goldman's Variable Proportion Portfolio Protection, with PIMCO). It can be tied to: (1) past behavior of returns, (2) volatility of returns, (3) <b>liquidity</b> in the underlying market, (4) gap risk; also swap curve parameters. "
          "E.g., λ falls when volatility is high and rises when low; it can adapt to changes in the yield curve environment better than classic CPPI."),
    "c20-015": dict(
        q="How is gap risk managed/transferred in practice?",
        a="(1) Selling it to investors through other structured products: <b>autocallables</b> pay a high coupon and are automatically called when the underlying hits a chosen level; the investor takes the risk of a large fall in the basket → the extra coupon is the insurance cost of gap risk. (2) <b>Deep OTM puts</b> (if the underlying is liquid). CPPI underlyings are often illiquid → but in stress periods correlations go to 1, and deep OTM options on liquid indices can hedge gap risk. (3) Insuring it with a reinsurance company."),
    "c20-016": dict(
        q="Why is the underlying's liquidity critical for CPPI in three respects? What does the roll bring?",
        a="(1) As the cushion approaches zero the risky position must be closed; hard in an illiquid market, especially in a sharp fall (CPPI reinforces market direction; other CPPIs may be selling at the same time). (2) If the underlying is illiquid it has no options either → gap risk can't be hedged with OTM options. (3) The jump parameters modeling gap risk are calibrated with liquid option prices; otherwise λ rests on arbitrary assumptions/historical data. "
          "In credit: MTM adjustments to stay on-the-run at the <b>roll</b> can act like jumps; the optimal λ is chosen with Monte Carlo but the optimization is hard."),
    "c20-017": dict(
        q="Compress Chapter 20 into two equations and one sentence.",
        a="\\(R_t=\\lambda(V_t-F_t)\\), \\(dCu=(r+\\lambda(\\mu-r))Cu\\,dt+\\lambda\\sigma Cu\\,dW\\). "
          "Sentence: <b>CPPI keeps the value above the floor (the zero coupon) and puts λ times the cushion into the risky asset; in a continuous market principal is always protected and λ raises the expected return, but jumps, illiquidity and curve moves (gap risk) are the real risk limiting λ.</b>"),
    "c20-018": dict(
        q="Variation: in the equity tranche CPPI example, if λ = 3 and the rate 3% (5 years, q = 20%): floor, cushion, risky amount and tranche notional? Roughly how large a fall in the tranche value wipes out the cushion (gap)?",
        a="Floor \\(=100/1.03^5\\approx86.26\\); cushion ≈ 13.74; risky \\(3\\times13.74\\approx41.2\\); \\(N^{Eq}=41.2/0.8\\approx51.5\\). With a risky value of \\(41.2\\), the fall that wipes out the cushion ≈ 13.74/41.2 ≈ <b>33%</b> (= 1/λ) — a gap if it happens without a chance to rebalance. Low rates shrink the cushion, requiring a higher λ for the same risky amount."),
    "c20-019": dict(
        q="Weekly application: simulate a 3-year TL CPPI on BIST100 (TL rate from current DİBS, λ = 3, daily rebalancing). Add a path containing a historical daily shock (e.g., a sharp one-day fall): does a gap occur? Choose λ with Monte Carlo so that the gap probability is ≤ 1%.",
        a="Open-ended. Hint: the one-day fall that wipes out the cushion ≈ 1/λ; ~33% for λ = 3. Model the jump distribution from historical daily returns or with jump-diffusion. A high TL rate lowers the floor and enlarges the cushion."),
}
