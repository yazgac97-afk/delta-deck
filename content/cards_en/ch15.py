TITLE = "Volatility as an asset class and the smile"

DIAG_TEXT = {
    "β → 0: yoğunluk K'da bir 'spike'a döner (alan hep 1)": "β → 0: the density becomes a 'spike' at K (area always 1)",
    "Call payoff'u ve türevleri: kink → basamak → Dirac δ": "Call payoff and its derivatives: kink → step → Dirac δ",
    "(S−K)⁺ (ölçekli)": "(S−K)⁺ (scaled)",
    "OEX Haziran 2002 (kitap tablosu): equity skew": "OEX June 2002 (book table): equity skew",
    "OTM put'lar": "OTM puts",
    "OTM call'lar": "OTM calls",
    "FX smile, delta ekseninde: RR = eğiklik, BF = eğrilik": "FX smile on the delta axis: RR = skew, BF = curvature",
    "ort. kanat − ATM = BF/2 = 0.7": "avg. wing − ATM = BF/2 = 0.7",
}

EN = {
    "c15-001": dict(
        q="Why is implied volatility accepted as an asset class? The main players and the strategies of institutional investors mentioned?",
        a="Players: (1) institutional investors, (2) hedge funds, (3) banks. Increasing liquidity makes structured products with embedded volatility, and standard trading in the volatility of volatility and skew, possible. "
          "The variance swap is the most popular and most liquid route (traded via Bloomberg). Volatility is both a downside diversifier and a global hedge for equity portfolios; pension funds turn to long-dated <b>strangles</b> without reducing equity exposure; private banks want forward volatility strategies. CBOE's VIX options made volatility trading easier."),
    "c15-002": dict(
        q="Which kinds of funding besides Libor can a hedge fund use to buy a Brazil Eurobond? How is a relative value trade set up?",
        a="Standard: borrow N, buy the bond (similar to an interest rate swap). <b>Relative value</b>: compute that the Venezuela Eurobond will lose value, borrow it in repo, sell it → N in cash, buy the Brazil bond. If the Venezuela bond falls the short is covered below N. "
          "Carry = \\(r_{t_0}-R_{t_0}\\) (positive-carry positions can be held longer). The best funding can sometimes have a negative rate: earning from both the investment and the funding."),
    "c15-003": dict(
        q="What is funding with volatility? Its difference from credit flows and its practical problem?",
        a="Sell options worth N and delta-hedge → the position is funded with volatility. A delta-hedged short option pays <b>gamma</b>: cash outflows unknown at the start, depending on observed volatility — like paying a floating money-market rate. Risk premium = implied − realized. "
          "Difference: the principal is not repaid at maturity; it is paid over time as gamma gains. Problem: the option market may not be deep enough for large sales; if selling depresses the price (volatility), the idea cannot be implemented. (2005 Merrill: one of the most crowded trades was selling vol and earning carry with MBS.)"),
    "c15-004": dict(
        q="What is missing from Chapter 8's 'option = volatility instrument' interpretation? Which new interpretation does this chapter bring?",
        a="All else equal, the implied volatility of OTM puts/calls is <b>higher</b> than ATM: the volatility smile. In Chapter 8 the option price was related to expected gamma gains; here these gains are shown to be <b>strike-dependent</b>. "
          "The price is different mathematics (<b>Dirac delta</b>, Tanaka); the advantage is that the smile is a <b>natural</b> result, plus a discussion of a dynamic hedge other than delta hedging (stop-loss).",
        ex="The book: the textbook approach treats a call as a bet on a rise and a put on a fall; the volatility interpretation shows that calls and puts are the same from a volatility standpoint."),
    "c15-005": dict(
        q="Define the Dirac delta function. What is its most useful property?",
        a="A normal density \\(f(x)\\) with mean K and 'variance' β² is used as a <b>tool</b>; as β → 0 it becomes a spike of area 1 at K. "
          "\\[\\delta_K(x)=\\lim_{\\beta\\to0}f(x,K,\\beta),\\quad\\lim_{\\beta\\to0}\\int C(x)f(x)dx=C(K)\\]"
          "Multiplied by a function and integrated, it <b>picks the function's value at x = K</b>."),
    "c15-006": dict(
        q="What are the first and second derivatives of the call payoff? What does the Tanaka formula extend?",
        a="\\(r=0\\), risk-neutral \\(dS_t=\\sigma(S_t)S_tdW_t\\) (not in BS form). \\(f=(S-K)^+\\) is not differentiable at K: \\(\\partial f/\\partial S=1_{S\\gt K}\\) (step), \\(\\partial^2f/\\partial S^2=\\delta_K(S)\\). "
          "<b>Tanaka formula</b>: extends Itô's lemma to functions that are not differentiable everywhere (with a kink): \\(d(S_t-K)^+=1_{S_t\\gt K}dS_t+\\frac12\\delta_K(S_t)\\sigma(S_t)^2dt\\). Barriers are such points too."),
    "c15-007": dict(
        q="Derive the characterization of the option price with Tanaka + Dirac delta. Why is the smile a natural result?",
        a="Integrate, take the expectation under \\(\\tilde P\\), \\(E[\\int1_{S\\gt K}dS]=0\\) (r = 0), use the Dirac property:"
          "\\[C(S_{t_0})=(S_{t_0}-K)^++\\int_{t_0}^T\\tfrac12\\sigma(K)^2\\varphi_t(K)\\,dt\\]"
          "Time value depends on (1) intrinsic value, (2) <b>the time spent around K</b> over the option's life (\\(\\varphi_t(K)\\)), (3) <b>the volatility at that strike</b> \\(\\sigma(K)\\). The price depends not on general volatility but on S's volatility around K → this is exactly the smile.",
        ex="The book's (15) omits the ½ factor; the version above is consistent with the ½ in (13) and with (47)."),
    "c15-008": dict(
        q="What is the stop-loss dynamic hedge strategy? Why is its cost not zero?",
        a="To replicate a long call, hold <b>one</b> unit of S when \\(K\\lt S_t\\), otherwise <b>none</b>; buy immediately when S crosses K from left to right, sell immediately when it crosses from right to left. "
          "The crossings can't be done instantly and for free: the trader moves at speed Δ while the Wiener process moves at speed \\(\\sqrt\\Delta\\) → you buy slightly above K and sell slightly below. The sum of these losses is the term \\(\\frac12\\int\\delta_K(S_t)\\sigma^2dt\\); hedge cost = option value."),
    "c15-009": dict(
        q="Simplified Breeden-Litzenberger: derive with equally spaced strikes (ΔK) and 4 states. The meaning of the butterfly?",
        a="\\(\\omega_i=K_i\\), \\(p_i=P(S_T=K_i)\\). \\(C^1=\\frac{p_2\\Delta K+p_3(2\\Delta K)+p_4(3\\Delta K)}{1+L\\delta}\\), \\(C^2=\\frac{p_3\\Delta K+p_4(2\\Delta K)}{1+L\\delta}\\), \\(C^3=\\frac{p_4\\Delta K}{1+L\\delta}\\). Second difference:"
          "\\[(C^1+C^3)-2C^2=\\frac{p_2\\Delta K}{1+L\\delta}\\ \\xrightarrow{\\Delta K\\to0}\\ \\frac{\\partial^2C}{\\partial K^2}=\\frac{\\varphi(S_T=K)}{1+L\\delta}\\]"
          "A <b>butterfly</b> centered on \\(K_2\\) (long both wings, short the center twice) × \\((1+L\\delta)\\Delta K\\) = the risk-adjusted probability that S ends at \\(K_2\\) → this is why butterflies trade like vanillas. No distributional assumption (vol may be stochastic)."),
    "c15-010": dict(
        q="Prove the Breeden-Litzenberger theorem with the Dirac delta. What are its conditions?",
        a="Conditions: (a) European vanilla prices exist for all \\(0\\le K\\), (b) \\(C(S_t,K)\\) is twice differentiable in K. "
          "\\(\\frac{\\partial^2C}{\\partial K^2}=\\frac{1}{1+L\\delta}\\int_0^\\infty\\frac{\\partial^2}{\\partial K^2}(S_T-K)^+\\varphi(S_T)dS_T\\), \\(\\frac{\\partial^2}{\\partial K^2}(S_T-K)^+=\\delta_K(S_T)\\) →"
          "\\[\\frac{\\partial^2C}{\\partial K^2}=\\frac{\\varphi(S_T=K)}{1+L\\delta}\\]"
          "Risk-adjusted density = the second derivative of vanilla prices with respect to K."),
    "c15-011": dict(
        q="Characterize the option price as gamma gains. Where does the trader evaluate gamma? The link to Tanaka?",
        a="r = 0: \\(C(S_{t_0},T)=\\max[S_{t_0}-K,0]\\); with the BS PDE \\(\\partial C/\\partial t=\\frac12C_{SS}\\sigma^2\\)"
          "\\[C(S_{t_0},t_0)=\\max[S_{t_0}-K,0]+\\int_{t_0}^T\\tfrac12\\frac{\\partial^2C(S_{t_0},t)}{\\partial S^2}\\sigma^2_t(S_{t_0},t)dt\\]"
          "Gamma is evaluated <b>at the initial \\(S_{t_0}\\)</b> (adjusted over time), not at random future S → no expectation needed. Via Breeden-Litzenberger this integrand relates to the risk-adjusted density, recovering the Tanaka/Dirac result (<b>local time</b> for ATM)."),
    "c15-012": dict(
        q="Define the volatility smile (skew). Why does it seem at first that it shouldn't exist?",
        a="The underlying has one price and one volatility at any moment → options with the same maturity differing only in strike seemingly should have the same implied vol. "
          "In reality they are <b>different</b>: generally the more OTM the call (put), the higher the implied vol. It matters a great deal for hedging, pricing and MTM. The book calls a one-sided skew a 'smile' too."),
    "c15-013": dict(
        q="Skew trade example: who, why, how? An alternative explanation?",
        a="In the 1990s bubble, investors loaded with equities bought puts for <b>crash protection</b>; as ATM puts became expensive they moved to 20% OTM (80) puts → OTM vol rose abnormally relative to ATM (steep skew). "
          "Hedge funds <b>sold</b> OTM vol and <b>bought</b> ATM vol: they gain if the skew flattens. "
          "Alternative: unwinding protection bought at 120 and <b>rolling</b> it to K = 80 has the same effect; it's hard to separate the true cause.",
        ex="OTM puts are still cheaper than ATM puts in money terms; only the volatility they embed is higher."),
    "c15-014": dict(
        q="Why do traders still use the BS formula whose assumptions are unrealistic? Four points.",
        a="(1) <b>Simple</b>, one main parameter σ: easy to see where/when it's wrong and to adjust σ informally (parsimony). "
          "(2) A <b>convention</b>: a common standard linking a volatility quote to a dollar value (platforms). "
          "(3) The critical variable is no longer the price but <b>volatility</b> → for caps, floors and swaptions vol is quoted directly; BS's flaws are compensated by adjusting σ. "
          "(4) The convention brings new risks: a <b>risk premium</b> may be added to quoted vols; the smile and volatility surface carry a lot of information, including arbitrage relations."),
    "c15-015": dict(
        q="Why should there be no smile in a BS world? How are implied vols ordered in reality?",
        a="BS: \\(\\sqrt{E[(\\Delta S-\\mu S\\Delta)^2]}/S\\cong\\sigma\\sqrt\\Delta\\): percentage volatility is independent of S. Put formula \\(P=-SN(-d_1)+Ke^{-r(T-t)}N(-d_2)\\). "
          "For OTM puts \\(K_n\\lt\\dots\\lt K_1\\lt K_0=S_t\\), if BS were right, \\(\\sigma_{K_0}=\\sigma_{K_1}=\\dots=\\sigma\\). In reality"
          "\\[\\sigma_{K_0}\\lt\\sigma_{K_1}\\lt\\dots\\lt\\sigma_{K_n}\\]"
          "The more OTM the put → the higher the vol; the second half from OTM calls → a 'smiling' curve."),
    "c15-016": dict(
        q="What are the stylized facts of the smile in three markets?",
        a="(1) <b>Equity indices</b>: asymmetric, one-sided → <b>skew</b>. (2) <b>FX</b>: a roughly <b>symmetric</b> smile; but rarely exactly symmetric, the asymmetry is traded with <b>risk reversals</b>. (3) <b>Rates</b>: a more monotonic one-sided smile than equities. Different markets imply different explanations and different smile dynamics (important for swaption/cap books)."),
    "c15-017": dict(
        q="OEX example (S = 589.14, r = 1.98%, T = 8/365): implied vols of the ATM and the 32% OTM put? Which adjustment should be made?",
        a="January 400 put (~32% OTM) ≈ <b>26%</b>, ATM ≈ <b>18.5%</b> → a clear smile. OEX options are <b>American</b>; this was ignored → upward bias in the computed vols; it should be corrected in real trading (e.g., Barone-Adesi and Whaley 1987).",
        ex="The 'Vol' column in the table is trading volume, not volatility."),
    "c15-018": dict(
        q="How is the smile's horizontal axis (moneyness) defined? Three options and their problems.",
        a="(1) \\(K_i/S_t\\): if the smile depends only on OTM-ness, this fixes the smile when S changes (but there are other factors too). "
          "(2) \\(K_ie^{-r(T-t)}/S_t\\): tries to remove the effect of remaining life; small difference at short maturities, important at long ones. "
          "(3) <b>Delta</b> (FX traders): can be criticized because delta also depends on implied vol besides moneyness, but in FX trading at certain deltas (25, 50) is very liquid. A smile belongs to a given t and T; it shifts when these change."),
    "c15-019": dict(
        q="With which trades are the smile's symmetry and curvature measured? Write the formulas.",
        a="Symmetric smile: similar OTM puts and calls have the same vol → buying a call/selling a put at the same moneyness is worth zero. Asymmetry = <b>bias</b>, measured by the <b>risk reversal</b>:"
          "\\[\\sigma_{RR}=\\sigma_{25\\Delta put}-\\sigma_{25\\Delta call}\\]"
          "Curvature: sell ATM put + ATM call, buy 25Δ put + 25Δ call → <b>butterfly</b>; with no smile the net vol position is zero, positive as the smile becomes pronounced:"
          "\\[\\sigma_{BF}=\\sigma_{25\\Delta put}+\\sigma_{25\\Delta call}-2\\sigma_{ATM}\\]",
        ex="By market convention BF is often quoted as ½(25P + 25C) − ATM; the book's definition is twice that. Always check the definition of the quote."),
    "c15-020": dict(
        q="Write the contractual equations for 25-delta put and call volatilities. Where do they not work?",
        a="\\[\\sigma_{25\\Delta P}=\\sigma_{ATM}+\\tfrac12RR+\\tfrac12BF,\\quad\\sigma_{25\\Delta C}=\\sigma_{ATM}-\\tfrac12RR+\\tfrac12BF\\]"
          "If ATM, RR and butterfly vols are liquid, the OTM vols are 'computed' (for vanillas). For <b>exotic</b> options adjusting the volatility parameter this way doesn't work."),
    "c15-021": dict(
        q="What are the two kinds of smile dynamics?",
        a="(1) t fixed, <b>maturity T lengthens</b>: how do the smiles of two series (T1, T2) with similar strikes trading at the same time compare? "
          "(2) T fixed, <b>t passes</b>: how does the same series' smile move when S changes; is the smile a function of \\(K_i/S_t\\) only, or does it also depend on the level of S? The answer depends on the underlying, because different explanations hold in different sectors."),
    "c15-022": dict(
        q="How can a 'wrong' BS formula give the 'right' price? Explain the Libor analogy.",
        a="The PV of 3-month Libor by market convention is \\(\\frac{100}{1+L_t/4}\\); if an economist uses \\(\\frac{100}{(1+L_t)^{1/4}}\\) with the same \\(L_t\\) it is wrong, but choosing \\(L^*_t\\) by \\(\\frac{100}{1+L_t/4}=\\frac{100}{(1+L^*_t)^{1/4}}\\) gives the right PV. Which formula is right depends on the quoting convention. "
          "For options: the right price is \\(C(S_t,t,T,K,\\sigma^*_t,\\theta_t)\\) (θ: stochastic vol parameters etc., may have no closed form). The trader puts into BS a σ such that \\(F(S_t,t,\\sigma)=C(\\dots)\\): σ may not be the true instantaneous volatility."),
    "c15-023": dict(
        q="How is the volatility adjustment for OTM options written? Which three inconsistencies can this adjustment fix?",
        a="Markets quote the ATM vol \\(\\sigma_0\\) (provided it's used with BS). For OTM \\[\\sigma(S/K_i,S)=\\sigma_0+f(S/K_i,S),\\quad F(S_t,t,K_i,\\sigma_0+f)=C(S_t,t,K_i,\\sigma^*_t,\\theta_t)\\]"
          "f is generally positive (smile), set by the trader's experience and the environment; RR/BF relations can be used. Inconsistencies fixed: (1) the <b>lognormal process</b> assumption, (2) sharp falls raising volatility through a 'fear factor' (<b>crash</b>), (3) <b>organizational/regulatory</b> assumptions."),
    "c15-024": dict(
        q="Case 1 (non-geometric process): why does \\(dS=rSdt+\\sigma S^\\alpha dW\\) with α < 1 produce a skew?",
        a="\\[\\frac{dS_t}{S_t}=rdt+\\sigma S_t^{\\alpha-1}dW_t\\]"
          "Percentage volatility \\(\\sigma S^{\\alpha-1}\\) is a <b>decreasing</b> function of S when α < 1: as S falls percentage volatility rises → the trader must put a higher vol into BS for lower-strike puts. (α = 1: lognormal, no smile.)"),
    "c15-025": dict(
        q="Case 2 (crash probability): why is the 60-strike put priced with a higher vol than the 90-strike put? Why do equity and FX smile shapes differ?",
        a="S = 100, 2-month puts 90/80/70/60. If 90 ends ITM it's a 10% fall (large but not catastrophic); if 60 ends ITM it's a 40% fall (crisis) → most likely it becomes ITM when volatility is very high; its gamma, ~0 at the start, rises → the seller's delta-hedge payments increase → higher vol for more OTM puts. "
          "In FX a sudden fall <b>and</b> a sudden rise are each a collapse of one currency → roughly symmetric. In equities a sudden rise is not a crisis (a 'happy' outcome) → one-sided; the data support this: OTM puts have a smile, OTM calls almost none."),
    "c15-026": dict(
        q="OEX June 2002 options (S = 589.15, r = 1.90%, T = 0.416): what do the OTM put and call implied vols show?",
        a="Puts (ask): K/S 0.74 → 26%, 0.84 → 25%, 0.91 → 24%, 0.95 → 23%, 0.98 → 22%, 1.01 → 21%. Market makers: a 25% fall in 6 months would raise fear vol from 21% to 26%. "
          "Calls: 0.98 → 23% … 1.18 → 18%: the more OTM the call, the <b>lower</b> the vol; with a 20% rise, fear and vol decrease.",
        ex="Python check (book parameters, no dividends, European): the call vols match the book (≈ .23 → .19); from the put ask prices ≈ .35 → .24, higher than the book's .26 → .21. Likely reasons: OEX dividends and American exercise; the skew direction is the same."),
    "c15-027": dict(
        q="Write the jump-diffusion model. How do jumps create the smile?",
        a="\\[dS_t=rS_tdt+\\sigma S_tdW_t+S_t[(e^j-1)dJ_t-\\lambda mdt]\\]"
          "j: random log-jump size (independent of occurrence); \\(dJ_t\\): Poisson, 1 with probability \\(\\lambda dt\\); \\(m=E[e^j-1]\\) → \\(E[(e^j-1)dJ-\\lambda mdt]=0\\). PDE:"
          "\\[\\tfrac12C^*_{ss}\\sigma^2S^2+C^*_t+(r-\\lambda m)C^*_sS-rC^*+\\lambda E[C^*(Se^j,t)-C^*(S,t)]=0\\]"
          "If you use BS as a convention and choose the \\(\\tilde\\sigma\\) giving the same price: OTM options have small gamma → if the expected jump is negative, \\(\\tilde\\sigma\\) is larger for more OTM options. As T increases \\(C_{ss}\\) increases and the smile <b>softens</b>. (Crashes, large defaults, 9/11-type events, devaluations.)"),
    "c15-028": dict(
        q="What is a stochastic volatility model, how does it differ from local volatility, and what problem does it have?",
        a="\\(dS=\\mu Sdt+\\sigma S^\\alpha dW\\) (α < 1) also makes percentage volatility random, but that's not what is meant. Stochastic vol: an additional Wiener \\(dB_t\\) (partly correlated with dW) drives volatility:"
          "\\[dS_t=\\mu S_tdt+\\sigma_tS_tdW_t,\\quad d\\sigma_t=a(\\sigma_t,S_t)dt+\\kappa\\sigma_tdB_t\\]"
          "κ: the volatility of volatility. It produces a smile (analysis similar to the jump PDE). Problem: <b>incomplete market</b> — there may not be enough instruments to fully hedge the dW and dB risks and build a risk-free, self-financing portfolio (same for jump-diffusion).",
        ex="Mean-reverting example (footnote 14): \\(d\\sigma_t=\\lambda(\\sigma_0-\\sigma_t)dt+\\kappa\\sigma_tdW_t\\)."),
    "c15-029": dict(
        q="What are the structural/regulatory explanations of the smile?",
        a="Tax effects (Merton 1976) and the <b>capital requirements</b> of carrying OTM options. Negative gamma (selling options, delta-hedging, paying gamma through rebalancing) is considered riskier the more OTM the option: deep OTM gamma is ~0 but jumps if it suddenly becomes ITM (especially near expiry) → large loss → more capital → the market maker sells OTM more expensively than the ATM vol would require."),
    "c15-030": dict(
        q="Why is the smile important in financial engineering? Three reasons.",
        a="(1) If risk factors' smiles shift randomly over time, they can be <b>traded</b>, spreads taken, arbitrage done. "
          "(2) It contains <b>information</b> about the underlying realized volatility process (constant, stochastic, with jumps?) → pricing/hedging exotics becomes very complex. "
          "(3) When creating new products and synthetics, pay attention to the <b>causes</b> of the smile: if it comes from market conventions rather than volatility processes, these must be taken into account."),
    "c15-031": dict(
        q="How is the smile traded in which sectors? What is a skew swap and why is it hard to hedge?",
        a="FX: part of daily business, RRs and butterflies are quoted. Equities: vol arbitrage between indices; in a steep skew sell deep OTM, buy near-ATM. Rates: risk management of cap/floor and swaption books. "
          "<b>Skew swap</b>: exchanging realized skew on the S&P against implied skew. Skew above 30: a 10% strike shift changes vol by 3 points (slope .3; normally 15–20, i.e., .15) → expectation of flattening. Difficulty: no mathematical formula captures implied skew; hedging requires closing with vol swaps every night, not always possible."),
    "c15-032": dict(
        q="Even if realized volatility doesn't change, how does the smile affect pricing with replicating portfolios?",
        a="Methods such as the variance swap hedge (Chapter 14) and static replication (Chapter 11) use portfolios of options at different strikes. If implied vol depends on moneyness, as the market moves and the options' moneyness changes, the vol parameters in the formulas <b>change automatically</b> — even if the underlying's realized volatility stays the same. Examples: caps/floors and exotics."),
    "c15-033": dict(
        q="How do you replicate a down-and-out call (barrier H) with vanillas? The 'symmetry' principle with no smile.",
        a="{short x units of the \\(K^*\\)-put, long 1 K-call} (\\(K^*\\lt K\\)), a kind of risk reversal. As S moves away from H the put becomes worthless → a vanilla call; as S → H the put gains value, at H the portfolio must be zero; liquidate below H. "
          "With no smile: choose \\(K^*K=H^2\\); at S = H \\(\\frac{K^*\\text{-put}}{K\\text{-call}}=\\sqrt{\\frac{K^*}{K}}\\) → \\(x=\\sqrt{K/K^*}\\) (= K/H).",
        ex="The book's (92) writes x = K/K*; but with the ratio in (91), x·put = call gives x = √(K/K*) = K/H. Python check (S = H = 90, K = 100, K* = 81, r = 0): C/P = 1.111 = √(100/81); K/K* = 1.235."),
    "c15-034": dict(
        q="In which two ways does the smile affect barrier replication?",
        a="(1) <b>Constant</b> smile: each vanilla gets its own vol. A downward-sloping smile over \\([K^*,K]\\) → the \\(K^*\\)-put is more valuable than with a flat smile → the knock-out can be sold <b>cheaper</b>; if upward-sloping, more expensive. "
          "(2) <b>Shifting</b> smile: as S → H the relative values of the call and put deviate from the intended ratio → the replication logic collapses; since the smile is unstable in most markets, the hedge and price are unreliable."),
    "c15-035": dict(
        q="Why may the down-and-out call formula not be fixable with a single σ when there is a smile?",
        a="\\(C_b=C-J\\), \\(J=S(H/S)^{\\frac{2(r-\\sigma^2/2)}{\\sigma^2}+2}N(c_1)-Ke^{-r(T-t)}(H/S)^{\\frac{2(r-\\sigma^2/2)}{\\sigma^2}}N(c_2)\\), \\(c_{1,2}=\\frac{\\log\\frac{H^2}{SK}+(r\\pm\\frac12\\sigma^2)(T-t)}{\\sigma\\sqrt{T-t}}\\). "
          "For a vanilla (and caps/floors) a single σ is manipulated to find the right price. If the smile shifts stochastically there may be no single σ that behaves well for this formula; even if realized and ATM vol stay the same, a change in the smile slope changes the price (a less negatively sloped smile → the short put cheapens → the down-and-out's value can rise)."),
    "c15-036": dict(
        q="How are exotics priced in a smile environment? The effect of the smile on digital option replication?",
        a="As time passes the exotic book's vega hedge must be adjusted; cash gains/losses arise depending on the net position → their expected present value is built into the price; the market price may be above or below the theoretical (94). "
          "Digital call ≈ buy 1/h K-calls, sell 1/h (K+h)-calls. Smile → the two strikes have different vols; if h is small the difference is small but 1/h is large → small vol differences change the result (also exposed to the vol bid-ask)."),
    "c15-037": dict(
        q="What does the USD/JPY risk reversal example (1997) teach?",
        a="When spot is expected to fall, demand for puts exceeds calls → puts trade at higher vol than calls; the 1-month USD/JPY RR jumped to ~3 (not seen since summer 1995). Sophisticated houses saw that 'naive' competitors using off-the-shelf software that couldn't input different vols for different deltas were mispricing knock-outs and path-dependent products. "
          "Some say this too is a simplification: at very high RR there are 'third-order' effects; the barrier may be not overpriced but mispriced by a BS user.",
        ex="Practitioners multiply the BS delta by 100 (25, 50, 75-delta)."),
    "c15-038": dict(
        q="Compress Chapter 15 into two equations and one sentence.",
        a="\\(C=(S_0-K)^++\\int\\frac12\\sigma(K)^2\\varphi_t(K)dt\\) and \\(\\partial^2C/\\partial K^2=\\varphi(K)/(1+L\\delta)\\). "
          "Sentence: <b>An option prices the time S spends around K and the volatility there; that's why each strike carries its own vol (smile), butterflies give risk-neutral probabilities, RR and BF give the smile's skew and curvature; as the smile shifts, vanilla vol adjustment doesn't rescue exotics.</b>"),
    "c15-039": dict(
        q="Variation: ATM = 10%, 25Δ RR = +0.6 (in favor of puts), 25Δ BF (book definition) = 1.4. 25Δ put and call vols? What if RR were zero?",
        a="\\(\\sigma_{25P}=10+0.3+0.7=\\)<b>11.0%</b>, \\(\\sigma_{25C}=10-0.3+0.7=\\)<b>10.4%</b>. RR = 0 → both 10.7% (symmetric smile); the difference comes only from curvature."),
    "c15-040": dict(
        q="Weekly application: find USD/TRY 1-month ATM, 25Δ RR and 25Δ BF quotes (bank/Bloomberg screen). Compute 25Δ put and call vols with the contractual equations; which direction of fear does the RR's sign indicate?",
        a="Open-ended. In USD/TRY the RR is generally in favor of USD calls (TRY weakness): fear of a sudden TL depreciation. First verify the quote's BF definition (½ wing sum − ATM?) and the delta convention (premium-adjusted?)."),
    "c15-041": dict(
        q="Weekly application: in VİOP BIST30 index options, extract and plot the risk-neutral probability distribution from butterfly prices with 3 consecutive strikes (Breeden-Litzenberger). Is the left tail fatter than the normal?",
        a="Open-ended. \\(p_i\\approx(1+L\\delta)\\frac{C_{i-1}+C_{i+1}-2C_i}{\\Delta K}\\). If a negative value appears: bid-ask, stale price or arbitrage; check by comparing the sum of probabilities and the mean with the forward."),
}
