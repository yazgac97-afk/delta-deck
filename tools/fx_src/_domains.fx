# Calculator input domains (audit A-06). Every calculator input must appear here; build_fx.js refuses to build otherwise.
# Syntax:  <formula-id>.<input>  <interval>  [int]
#          interval: [a, b] closed, (a, b) open, mixed allowed; inf / -inf for unbounded.
#          <formula-id> req> <expression> :: English reason | Türkçe sebep     (expression must be > 0)
#          <formula-id> req>= <expression> :: English reason | Türkçe sebep    (expression must be ≥ 0)
#          <formula-id> out<n> :: English | Türkçe   (why output n — 1-based — can be undefined for valid inputs)
# Conventions: vol % in (0, 500]; years in (0, 100]; rates % in [-50, 200]; prices and strikes > 0;
# correlations in [-1, 1]; recovery % in [0, 100); counts are integers.

ben-rule16.d [0, 100]
ben-atm04.S (0, inf)
ben-atm04.v (0, 500]
ben-atm04.T (0, 100]
ben-hedgedpnl.G (-inf, inf)
ben-hedgedpnl.v (0, 500]
ben-hedgedpnl.m [-100, 100]
ben-varswap.vega [0, inf)
ben-varswap.K (0, 500]
ben-varswap.R [0, 1000]
ben-volconvexity.P (0, 500]
ben-volconvexity.w [0, 1000]
ben-volconvexity.T (0, 100]
ben-volconvexity.r [-50, 200]
ben-realvol.s [0, inf)
ben-realvol.Tx [1, 100000] int
ben-addvar.N1 [0, 100000] int
ben-addvar.s1 [0, 500]
ben-addvar.N [1, 100000] int
ben-addvar.K (0, 500]
ben-addvar req> N-N1 :: Total days must exceed the days already elapsed | Toplam gün geçen günden fazla olmalı
ben-addvar req>= N*K^2-N1*s1^2 :: Variance realised so far already exceeds the strike's total variance | Şimdiye kadar gerçekleşen varyans strike'ın toplam varyansını zaten aşıyor
ben-varopt.K (0, 500]
ben-varopt.S (0, 500]
ben-varopt.P [0, inf)
ben-dischedge.s (0, 500]
ben-dischedge.vega [0, inf)
ben-dischedge.N [1, 1000000]
ben-fwdvol.s1 (0, 500]
ben-fwdvol.T1 (0, 100]
ben-fwdvol.s2 (0, 500]
ben-fwdvol.T2 (0, 100]
ben-fwdvol req> T2-T1 :: The far expiry must be after the near one | Uzak vade yakın vadeden sonra olmalı
ben-fwdvol req>= s2^2*T2-s1^2*T1 :: Total variance falls with maturity — a calendar arbitrage, no forward vol exists | Toplam varyans vadeyle düşüyor — takvim arbitrajı, forward vol yok
ben-margrabe.a [0, 500]
ben-margrabe.b [0, 500]
ben-margrabe.rho [-1, 1]
ben-contingent.V [0, inf)
ben-contingent.p (0, 100]
ben-composite.s [0, 500]
ben-composite.f [0, 500]
ben-composite.rho [-1, 1]
ben-impcorr.I [0, 500]
ben-impcorr.A (0, 500]
ben-impcorr.n [2, 100000] int
ben-corrswap.rho [-100, 100]
ben-corrswap.a [0, 1]
ben-jumpvol.va (0, 500]
ben-jumpvol.T [1, 10000] int
ben-jumpvol.vd [0, 500]
ben-jumpvol req>= va^2*T-vd^2*(T-1) :: The implied vol is too low to contain any event variance at this diffusive vol | Implied vol bu difüzyon vol'üyle herhangi bir olay varyansı içeremeyecek kadar düşük
ben-sqrtT.d1 (-inf, inf)
ben-sqrtT.T (0, 100]
ben-sqrtT.p [0, 2]
ben-realskew.d (-inf, inf)
ben-realskew.s (-inf, inf)
ben-realskew req> abs(s) :: The skew between the strikes must be non-zero | Strike'lar arasındaki skew sıfırdan farklı olmalı
ben-cashgamma.g (-inf, inf)
ben-cashgamma.S (0, inf)
ben-cashgamma.Q (-inf, inf)
ben-mad.m [0, 100]
ben-ccvol.s [0, inf)
ben-ccvol.N [2, 100000] int
ben-ccvol.F (0, 100000]
ben-ewma.L [0, 1]
ben-ewma.s [0, 100]
ben-ewma.x [-100, 1000]
ben-range.a [0, inf)
ben-range.F (0, 100000]
ben-skewindex.m (-inf, inf)
ben-skewbound.s (0, 500]
ben-skewbound.T (0, 100]
ben-bsm.S (0, inf)
ben-bsm.K (0, inf)
ben-bsm.r [-50, 200]
ben-bsm.v (0, 500]
ben-bsm.T (0, 100]
ben-zerodelta.S (0, inf)
ben-zerodelta.r [-50, 200]
ben-zerodelta.v (0, 500]
ben-zerodelta.T (0, 100]
ben-shortrebate.r [-50, 200]
ben-shortrebate.d [-50, 200]
ben-shortrebate.b [-50, 200]
ben-merton.sv [0, 500]
ben-merton.L [1, 1000]
ben-putcds.Nn [0, inf)
ben-putcds.R [0, 100)
ben-putcds.K (0, inf)
ben-sortino.R (-inf, inf)
ben-sortino.T (-inf, inf)
ben-sortino.D (0, inf)
bou-bond.c [0, inf)
bou-bond.y [-50, 200]
bou-bond.n [1, 200] int
bou-bond req> abs(y) :: At a zero yield the annuity formula divides by zero — use a small non-zero yield | Sıfır getiride annuite formülü sıfıra bölünür — küçük, sıfırdan farklı bir getiri kullan
bou-fwdrepo.S (0, inf)
bou-fwdrepo.r [-50, 200]
bou-fwdrepo.q [-50, 200]
bou-fwdrepo.b [-50, 200]
bou-fwdrepo.T (0, 100]
bou-fwdrepo.K [0, inf)
bou-fxfwd.S (0, inf)
bou-fxfwd.rd [-50, 200]
bou-fxfwd.rf [-50, 200]
bou-fxfwd.T [0, 100]
bou-skewmeasure.a (0, 500]
bou-skewmeasure.b (0, 500]
bou-skewmeasure.c (0, 500]
bou-hedgeqty.N [0, inf)
bou-hedgeqty.d [-1, 1]
bou-hedgeqty.S (0, inf)
bou-hedgeqty.GP (-inf, inf)
bou-hedgeqty.GO (-inf, inf)
bou-hedgeqty req> abs(GO) :: The hedge option's gamma must be non-zero | Hedge opsiyonunun gamması sıfırdan farklı olmalı
bou-atmmental.v (0, 500]
bou-atmmental.T (0, 100]
bou-surfacearb.c1 [0, inf)
bou-surfacearb.c2 [0, inf)
bou-surfacearb.K1 (0, inf)
bou-surfacearb.K2 (0, inf)
bou-surfacearb req> K2-K1 :: K2 must be above K1 | K2, K1'in üstünde olmalı
bou-portvar.a [0, 500]
bou-portvar.b [0, 500]
bou-portvar.rho [-1, 1]
bou-portvar.w [-10, 10]
bou-worstbest.c1 [0, inf)
bou-worstbest.c2 [0, inf)
bou-worstbest.wo [0, inf)
bou-barrierparity.H (0, inf)
bou-barrierparity.v (0, 500]
bou-barrierparity.T (0, 100]
bou-barrierparity.m [1, 100000] int
bou-barrierparity.s [-1, 1] int
bou-barrierparity req> abs(s) :: Use +1 for a short barrier position or −1 for a long one | Short bariyer için +1, long için −1 kullan
bou-revcon.r [-50, 200]
bou-revcon.p [0, 100]
bou-revcon.m [0, 100]
bou-revcon.ST [0, inf)
bou-revcon.K [0, inf)
bou-digital.S (0, inf)
bou-digital.K (0, inf)
bou-digital.r [-50, 200]
bou-digital.v (0, 500]
bou-digital.T (0, 100]
bou-digital.C [0, inf)
bou-digital.sk (-inf, inf)
bou-amdigital.C [0, inf)
bou-amdigital.K (0, inf)
bou-amdigital.S (0, inf)
bou-rangeaccrual.C [0, inf)
bou-rangeaccrual.d [0, 100000] int
bou-rangeaccrual.n [1, 100000] int
bou-rangeaccrual req>= n-d :: Days in range cannot exceed the business days in the period | Aralıktaki gün dönemdeki iş gününü aşamaz
bou-cliquet.r1 [-100, inf)
bou-cliquet.r2 [-100, inf)
bou-cliquet.r3 [-100, inf)
bou-cliquet.r4 [-100, inf)
bou-cliquet.F (-inf, inf)
bou-cliquet.C (-inf, inf)
bou-cliquet.GF (-inf, inf)
bou-cliquet.GC (-inf, inf)
bou-cliquet req>= C-F :: The local cap must be at or above the local floor | Yerel tavan yerel tabanın üstünde olmalı
bou-cliquet req>= GC-GF :: The global cap must be at or above the global floor | Global tavan global tabanın üstünde olmalı
bou-varstrike.s (0, 500]
bou-varstrike.T (0, 100]
bou-varstrike.k (-inf, inf)
bou-varstrike.vn [0, inf)
bou-fra.N [0, inf)
bou-fra.R [-50, 200]
bou-fra.K [-50, 200]
bou-fra.d (0, 100]
bou-duration.D [0, 100]
bou-duration.C [0, 100000]
bou-duration.dr [-50, 50]
bou-zcforward.B1 (0, 2]
bou-zcforward.B2 (0, 2]
bou-zcforward.tau (0, 100]
bou-black76.f (0, inf)
bou-black76.K (0, inf)
bou-black76.v (0, 500]
bou-black76.t (0, 100]
bou-black76.D (0, 2]
bou-commodity.S (0, inf)
bou-commodity.r [-50, 200]
bou-commodity.s [-50, 200]
bou-commodity.F (0, inf)
bou-commodity.T (0, 100]
bou-gk.S (0, inf)
bou-gk.K (0, inf)
bou-gk.rd [-50, 200]
bou-gk.rf [-50, 200]
bou-gk.v (0, 500]
bou-gk.T (0, 100]
bou-fxcorr.s1 (0, 500]
bou-fxcorr.s2 (0, 500]
bou-fxcorr.s3 [0, 500]
bou-fxcorr req>= s3-abs(s1-s2) :: The cross vol must be at least |σ1 − σ2| (correlation above 1 otherwise) | Çapraz vol en az |σ1 − σ2| olmalı (yoksa korelasyon 1'i aşar)
bou-fxcorr req>= s1+s2-s3 :: The cross vol cannot exceed σ1 + σ2 (correlation below −1 otherwise) | Çapraz vol σ1 + σ2'yi aşamaz (yoksa korelasyon −1'in altına iner)
bou-inflation.i (-100, 1000]
bou-inflation.p (-100, 1000]
bou-capm.rho [-1, 1]
bou-capm.si [0, 500]
bou-capm.sm (0, 500]
bou-capm.rf (-100, 1000]
bou-capm.rm (-100, 1000]
bou-models.v0 [0, 25]
bou-models.th [0, 25]
bou-models.k (0, 100]
bou-models.T (0, 100]
edx-tvm.FV (0, inf)
edx-tvm.PV (0, inf)
edx-tvm.r (0, 200]
edx-tvm.T [0, 100]
edx-futlev.M (0, inf)
edx-futlev.n [0, inf)
edx-futlev.F0 (0, inf)
edx-futlev.FT [0, inf)
edx-futlev.S0 (0, inf)
edx-fwdvalue.S (0, inf)
edx-fwdvalue.K [0, inf)
edx-fwdvalue.r [-50, 200]
edx-fwdvalue.q [-50, 200]
edx-fwdvalue.t [0, 100]
edx-fwdvalue.N (-inf, inf)
edx-eqswap.N [0, inf)
edx-eqswap.L [-50, 200]
edx-eqswap.s [-50, 200]
edx-eqswap.d [0, 36500]
edx-eqswap.P (-100, inf)
edx-divswap.n (-inf, inf)
edx-divswap.E [0, inf)
edx-divswap.F [0, inf)
edx-pnlexplain.th (-inf, inf)
edx-pnlexplain.v (0, 500]
edx-pnlexplain.m [-100, 100]
edx-note.y (-100, 200]
edx-note.T (0, 100]
edx-note.C (0, inf)
edx-note.fee [0, 100]
edx-note.P (-100, inf)
edx-strategies.K1 [0, inf)
edx-strategies.K2 [0, inf)
edx-strategies.c1 [0, inf)
edx-strategies.c2 [0, inf)
edx-strategies req> K2-K1 :: The upper strike must be above the lower strike | Üst strike alt strike'ın üstünde olmalı
edx-asian.A [0, inf)
edx-asian.K [0, inf)
edx-asian.ST [0, inf)
edx-asian.n [0, inf)
nefm-fwdstorage.S (0, inf)
nefm-fwdstorage.r [-50, 200]
nefm-fwdstorage.D [0, 100]
nefm-fwdstorage.c [0, inf)
nefm-statecall.S (0, inf)
nefm-statecall.Su (0, inf)
nefm-statecall.Sd (0, inf)
nefm-statecall.K [0, inf)
nefm-statecall.r (-100, 200]
nefm-statecall req> Su-Sd :: The up state must be above the down state | Yukarı durum aşağı durumun üstünde olmalı
nefm-statecall req> S*(1+r/100)-Sd :: No arbitrage needs S·(1 + r) above the down state | Arbitrajsızlık için S·(1 + r) aşağı durumun üstünde olmalı
nefm-statecall req> Su-S*(1+r/100) :: No arbitrage needs S·(1 + r) below the up state | Arbitrajsızlık için S·(1 + r) yukarı durumun altında olmalı
nefm-ito.mu (-inf, inf)
nefm-ito.s [0, 500]
nefm-gbm.S (0, inf)
nefm-gbm.m [-500, 500]
nefm-gbm.s [0, 500]
nefm-gbm.t [0, 100]
nefm-gbm.p (0, 100)
nefm-poisson.L (0, 1000]
nefm-poisson.T (0, 100]
nefm-poisson.k [0, 170] int
nefm-girsanov.mu (-inf, inf)
nefm-girsanov.r (-inf, inf)
nefm-girsanov.s (0, 500]
nefm-bondmpr.a (0, 100]
nefm-bondmpr.k (-inf, inf)
nefm-bondmpr.b [0, inf)
nefm-bondmpr.L (-inf, inf)
nefm-fwdcurve.R1 (-50, 200]
nefm-fwdcurve.T1 (0, 100]
nefm-fwdcurve.R2 (-50, 200]
nefm-fwdcurve.T2 (0, 100]
nefm-fwdcurve req> T2-T1 :: T2 must be after T1 | T2, T1'den sonra olmalı
nefm-caplet.R [-50, 200]
nefm-caplet.L [-50, 200]
nefm-caplet.d (0, 10]
nefm-fdm.fd (-inf, inf)
nefm-fdm.f0 (-inf, inf)
nefm-fdm.fu (-inf, inf)
nefm-fdm.h (0, inf)
nefm-stopping.Fl (-inf, inf)
nefm-stopping.Fr (-inf, inf)
nefm-stopping.F (-inf, inf)
pfe-yieldconv.B (0, 200]
pfe-yieldconv.d [1, 36500]
pfe-fwdrate.L1 [-50, 200]
pfe-fwdrate.d1 [0, 36500]
pfe-fwdrate.L2 [-50, 200]
pfe-fwdrate.d2 (0, 36500]
pfe-fwdrate.B [360, 366]
pfe-fwdrate req> d2-d1 :: The long period must end after the short one | Uzun dönem kısa dönemden sonra bitmeli
pfe-edfutures.Q0 (0, 200]
pfe-edfutures.Q1 (0, 200]
pfe-edfutures.N [0, inf)
pfe-edfutures.dl (0, 10]
pfe-swaprate.B1 (0, 2]
pfe-swaprate.B2 (0, 2]
pfe-swaprate.B3 (0, 2]
pfe-swaprate.dl (0, 10]
pfe-allin.N [0, inf)
pfe-allin.P (0, 200]
pfe-allin.f [0, 100]
pfe-allin.X [0, inf)
pfe-allin.s (-100, 200]
pfe-pv01.B1 (0, 2]
pfe-pv01.B2 (0, 2]
pfe-pv01.B3 (0, 2]
pfe-pv01.dl (0, 10]
pfe-pv01.N [0, inf)
pfe-repo.C [0, inf)
pfe-repo.h [0, 100)
pfe-repo.R [-50, 200]
pfe-repo.d [0, 36500]
pfe-immunize.B1 (-inf, inf)
pfe-immunize.D1 (-inf, inf)
pfe-immunize.B2 (-inf, inf)
pfe-immunize.D2 (-inf, inf)
pfe-immunize.T (-inf, inf)
pfe-immunize.DT (-inf, inf)
pfe-immunize req> abs(B1*D2-D1*B2) :: The two bonds have the same duration profile — the system has no unique solution | İki tahvilin durasyon profili aynı — sistemin tek bir çözümü yok
pfe-chooser.S (0, inf)
pfe-chooser.K (0, inf)
pfe-chooser.r [-50, 200]
pfe-chooser.v (0, 500]
pfe-chooser.T (0, 100]
pfe-chooser.T0 (0, 100]
pfe-chooser req>= T-T0 :: The choice date must be on or before expiry | Seçim tarihi vadede ya da vadeden önce olmalı
pfe-doc.S (0, inf)
pfe-doc.K (0, inf)
pfe-doc.H (0, inf)
pfe-doc.r [-50, 200]
pfe-doc.v [1, 500]
pfe-doc.T (0, 100]
pfe-doc req>= K-H :: This closed form assumes the barrier is at or below the strike | Bu kapalı form bariyerin strike'ta ya da altında olduğunu varsayar
pfe-doc req> S-H :: Spot is at or below the barrier — the option has already knocked out | Spot bariyerde ya da altında — opsiyon zaten knock-out oldu
pfe-vasicek.a (0, 100]
pfe-vasicek.k [-50, 200]
pfe-vasicek.s [0, 500]
pfe-vasicek.r [-50, 200]
pfe-vasicek.T (0, 100]
pfe-quanto.S (0, inf)
pfe-quanto.rs [-50, 200]
pfe-quanto.rho [-1, 1]
pfe-quanto.sx [0, 500]
pfe-quanto.ss [0, 500]
pfe-quanto.T [0, 100]
pfe-stateprices.z1 (-inf, inf)
pfe-stateprices.z2 (-inf, inf)
pfe-stateprices.z3 (-inf, inf)
pfe-stateprices.z4 (-inf, inf)
pfe-stateprices.q1 [0, 1]
pfe-stateprices.q2 [0, 1]
pfe-stateprices.q3 [0, 1]
pfe-stateprices.q4 [0, 1]
pfe-stateprices req> q1+q2+q3+q4 :: State prices must not all be zero | Durum fiyatlarının hepsi sıfır olamaz
pfe-montecarlo.S (0, inf)
pfe-montecarlo.r [-50, 200]
pfe-montecarlo.q [-50, 200]
pfe-montecarlo.v [0, 500]
pfe-montecarlo.d [0, 36500]
pfe-montecarlo.z [-10, 10]
pfe-bdt.Lu (0, 200]
pfe-bdt.Ld (0, 200]
pfe-swaption.f (0, inf)
pfe-swaption.k (0, inf)
pfe-swaption.v (0, 500]
pfe-swaption.T (0, 100]
pfe-swaption.A [0, inf)
pfe-inarrears.F (0, 200]
pfe-inarrears.dl (0, 10]
pfe-inarrears.v [0, 500]
pfe-inarrears.t [0, 100]
pfe-rrbf.a (0, 500]
pfe-rrbf.rr [-100, 100]
pfe-rrbf.bf [-100, 100]
pfe-rrbf req> a+rr/2+bf/2 :: The implied put-wing vol would be zero or negative | Put kanadı vol'ü sıfır ya da negatif çıkıyor
pfe-rrbf req> a-rr/2+bf/2 :: The implied call-wing vol would be zero or negative | Call kanadı vol'ü sıfır ya da negatif çıkıyor
pfe-assetswap.Pt (0, inf)
pfe-assetswap.P (0, inf)
pfe-assetswap.A (0, inf)
pfe-assetswap.Co [-50, 200]
pfe-assetswap.s [-50, 200]
pfe-credittriangle.c [0, 100000]
pfe-credittriangle.R [0, 100)
pfe-credittriangle.T (0, 100]
pfe-credittriangle.dc [-100000, 100000]
pfe-credittriangle.Nn [0, inf)
pfe-credittriangle.A [0, 100]
pfe-tranche.p (0, 100)
pfe-tranche.R [0, 100)
pfe-tranche.rho [0, 1)
pfe-tranche.F [-10, 10]
pfe-cppi.N [0, inf)
pfe-cppi.V [0, inf)
pfe-cppi.r (-100, 200]
pfe-cppi.T [0, 100]
pfe-cppi.L (0, 100]
pfe-cmsspread.s [0, inf)
pfe-cmsspread.a (-inf, inf)
pfe-cmsspread.b (-inf, inf)
pfe-cmsspread.sp (-inf, inf)
pfe-cmsspread.al (-inf, inf)
pfe-cmsspread req> abs(a-b) :: The two CMS spreads must differ — the leverage divides by their difference | İki CMS spread'i farklı olmalı — kaldıraç farklarına bölünür
pfe-convertible.c [0, inf)
pfe-convertible.n [0, inf)
pfe-convertible.C [0, inf)
pfe-convertible.y (-100, 200]
pfe-ddm.e [0, inf)
pfe-ddm.g (-100, 200]
pfe-ddm.r [-50, 200]
pfe-ddm.b [-10, 10]
pfe-ddm.mp [-50, 200]
pfe-ddm.n [1, 1000] int
pfe-ddm req> abs(g-(r+b*mp)) :: Growth equal to the discount rate makes the closed form divide by zero | Büyüme iskonto oranına eşitse kapalı form sıfıra bölünür
pfe-ddm req> r+b*mp+100 :: The discount rate must be above −100% | İskonto oranı −%100'ün üstünde olmalı
sot-forward.S (0, inf)
sot-forward.D [0, inf)
sot-forward.r [-50, 200]
sot-forward.T [0, 100]
sot-bounds.S (0, inf)
sot-bounds.X (0, inf)
sot-bounds.r [-50, 200]
sot-bounds.T [0, 100]
sot-pcp.S (0, inf)
sot-pcp.X (0, inf)
sot-pcp.c [0, inf)
sot-pcp.p [0, inf)
sot-pcp.D [0, inf)
sot-pcp.T (0, 100]
sot-pcp req> S-D-c+p :: S − PV(dividends) − call + put must be positive to imply a rate | Bir faiz çıkarmak için S − BD(temettü) − call + put pozitif olmalı
sot-box.B (0, inf)
sot-box.X1 (0, inf)
sot-box.X2 (0, inf)
sot-box.T (0, 100]
sot-box req> X2-X1 :: The high strike must be above the low strike | Yüksek strike düşük strike'ın üstünde olmalı
sot-butterfly.X1 (0, inf)
sot-butterfly.X2 (0, inf)
sot-butterfly.X3 (0, inf)
sot-butterfly.c1 [0, inf)
sot-butterfly.c2 [0, inf)
sot-butterfly.c3 [0, inf)
sot-butterfly req> X2-X1 :: Strikes must increase: X1 < X2 < X3 | Strike'lar artmalı: X1 < X2 < X3
sot-butterfly req> X3-X2 :: Strikes must increase: X1 < X2 < X3 | Strike'lar artmalı: X1 < X2 < X3
sot-binomial.S (0, inf)
sot-binomial.X (0, inf)
sot-binomial.v (0, 500]
sot-binomial.r [-50, 200]
sot-binomial.t (0, 100]
sot-binomial req> exp(r/100*t)-exp(-v/100*sqrt(t)) :: The risk-neutral probability is outside 0–1: need d < e^{rt} < u | Risk-nötr olasılık 0–1 dışında: d < e^{rt} < u gerekir
sot-binomial req> exp(v/100*sqrt(t))-exp(r/100*t) :: The risk-neutral probability is outside 0–1: need d < e^{rt} < u | Risk-nötr olasılık 0–1 dışında: d < e^{rt} < u gerekir
sot-gbsm.S (0, inf)
sot-gbsm.X (0, inf)
sot-gbsm.r [-50, 200]
sot-gbsm.b [-50, 200]
sot-gbsm.v (0, 500]
sot-gbsm.t (0, 100]
sot-atmdelta.v (0, 500]
sot-atmdelta.t (0, 100]
sot-peaks.X (0, inf)
sot-peaks.b [-50, 200]
sot-peaks.r [-50, 200]
sot-peaks.v [0, 500]
sot-peaks.t [0, 100]
sot-gammatheta.v [0, 500]
sot-gammatheta.S (0, inf)
sot-gammatheta.D [200, 366]
sot-volsampling.s [0, 500]
sot-volsampling.N [2, 100000] int
sot-rule20.m [0, 100]
sot-rule20.S (0, inf)
sot-rule20.v [0, 500]
sot-hodges.T [2, 1000000] int
sot-hodges.h [1, 1000000] int
sot-hodges req>= T-h :: The window cannot be longer than the sample | Pencere örneklemden uzun olamaz
sot-hodges req> 1-h/(T-h+1)+(h^2-1)/(3*(T-h+1)^2) :: The window is too long relative to the sample for the correction | Pencere düzeltme için örnekleme göre fazla uzun
sot-minfwd.s1 (0, 500]
sot-minfwd.T1 (0, 100]
sot-minfwd.s2 (0, 500]
sot-minfwd.T2 (0, 100]
sot-minfwd req> T2-T1 :: The far expiry must be after the near one | Uzak vade yakın vadeden sonra olmalı
sot-volbeta.Tb (0, 1200]
sot-volbeta.T (0, 1200]
sot-volbeta.V (-inf, inf)
sot-kelly.p [0, 1]
sot-kelly.W (0, inf)
sot-kelly.L (0, 1]
sot-bayes.S (-inf, inf)
sot-bayes.sS (0, inf)
sot-bayes.Sb (-inf, inf)
sot-bayes.T (0, inf)
sot-bayes.Tm (0, inf)
sot-bayes req>= Tm-T :: The trade size cannot exceed the maximum size | İşlem büyüklüğü maksimum büyüklüğü aşamaz
sot-ww.B0 [0, inf)
sot-ww.G0 (0, inf)
sot-ww.G1 [0, inf)
sot-vegapnl.V (-inf, inf)
sot-vegapnl.si [0, 500]
sot-vegapnl.sr [0, 500]
sot-thetaexpiry.S (0, inf)
sot-thetaexpiry.v (0, 500]
sot-thetaexpiry.d (0, 36500]
sot-indexdelta.b (-inf, inf)
sot-indexdelta.D (-inf, inf)
sot-indexdelta.SA (0, inf)
sot-indexdelta.SI (0, inf)
sot-earlyex.X [0, inf)
sot-earlyex.r [-50, 200]
sot-earlyex.d [0, 36500]
sot-letf.k [-10, 10]
sot-letf.u (-100, inf)
sot-correl.r [-1, 1]
spot-garch.a [0, 1]
spot-garch.b [0, 1]
spot-garch.s [0, 100]
spot-garch.x [-100, 1000]
spot-garch.LV [0, 500]
spot-garch req>= 1-a-b :: α + β must not exceed 1 (the variance would not mean-revert) | α + β 1'i aşamaz (varyans ortalamaya dönmez)
spot-hedgeshort.Ks (0, inf)
spot-hedgeshort.Ps [0, inf)
spot-hedgeshort.Kl (0, inf)
spot-hedgeshort.Pl [0, inf)
spot-hedgeshort.M (0, inf)
spot-hedgeshort req> Ks-Kl :: The long (hedge) put strike must be below the short put strike | Long (hedge) put strike'ı short put strike'ının altında olmalı
spot-boness.S (0, inf)
spot-boness.X (0, inf)
spot-boness.v (0, 500]
spot-boness.mu [-50, 200]
spot-boness.r [-50, 200]
spot-boness.T (0, 100]
spot-gsr.SR [-10, 10]
spot-gsr.s [-50, 50]
spot-gsr.k [1, 1000]
spot-rrskew.Vc (-inf, inf)
spot-rrskew.Vp (-inf, inf)
spot-rrskew.dc (-inf, inf)
spot-rrskew.dp (-inf, inf)
spot-kellycont.mu (-inf, inf)
spot-kellycont.s (0, inf)
spot-kellycont.n [1, 100000000] int
spot-fractional.f [0.01, 1]
spot-fractional.A (0, 1)
spot-fractional.B (1, inf)
spot-fractional.mu (-inf, inf)
spot-fractional.s (0, inf)
spot-mixkurt.p [0, 1]
spot-mixkurt.a [0, 500]
spot-mixkurt.b [0, 500]
spot-mixkurt req> p*a^2+(1-p)*b^2 :: Both vols are zero — kurtosis is undefined | İki vol da sıfır — basıklık tanımsız
spot-pert.l (-inf, inf)
spot-pert.m (-inf, inf)
spot-pert.h (-inf, inf)
spot-pert req>= m-l :: Low must not exceed most likely | Düşük en olasıyı aşmamalı
spot-pert req>= h-m :: Most likely must not exceed high | En olası yükseği aşmamalı
spot-rule5.n [1, 1000] int
spot-rule3.n [1, 1000000000] int
tal-earlyex.I [0, inf)
tal-earlyex.r [-50, 200]
tal-earlyex.rf [-50, 200]
tal-earlyex.S (0, inf)
tal-earlyex.d [0, 36500]
tal-tailing.r [-50, 200]
tal-tailing.t [0, 100]
tal-tailing.Nf (-inf, inf)
tal-arcsine.x [0, 1]
tal-leland.v (0, 500]
tal-leland.k [0, 100]
tal-leland.dt (0, 1]
tal-arbduration.N1 (-inf, inf)
tal-arbduration.T1 [0, 100]
tal-arbduration.N2 (-inf, inf)
tal-arbduration.T2 [0, 100]
tal-arbduration req> abs(N1)+abs(N2) :: At least one leg must have a non-zero amount | En az bir bacağın tutarı sıfırdan farklı olmalı
tal-rule157.v [0, 500]
tal-rule157.b [0, 10000]
tal-rule157.c (0, 10000]
tal-parkinsonratio.P [0, 100]
tal-parkinsonratio.s (0, 100]
tal-parkinsonratio.q [1, 10000]
tal-parkinsonratio.vq [0, inf)
tal-delta.d [-1, 1]
tal-delta.r [-50, 200]
tal-delta.rf [-50, 200]
tal-delta.t [0, 100]
tal-varequiv.N [0, inf)
tal-varequiv.d [-1, 1]
tal-varequiv.g (-inf, inf)
tal-varequiv.m [-100, 100]
tal-multivega.e1 (-inf, inf)
tal-multivega.e2 (-inf, inf)
tal-multivega.r [-1, 1]
tal-alpha.g (-inf, inf)
tal-alpha.th (-inf, inf)
tal-alpha.v1 (0, 500]
tal-alpha.v2 (0, 500]
tal-fxfwdmm.S (0, inf)
tal-fxfwdmm.d [0, 36500]
tal-fxfwdmm.rd [-50, 200]
tal-fxfwdmm.rf [-50, 200]
tal-fxfwdmm.B [360, 366]
tal-scaledstrike.S (0, inf)
tal-scaledstrike.K (0, inf)
tal-scaledstrike.v (0, 500]
tal-scaledstrike.t (0, 100]
tal-density.c1 [0, inf)
tal-density.c2 [0, inf)
tal-density.c3 [0, inf)
tal-density.h (0, inf)
tal-density.r [-50, 200]
tal-density.T [0, 100]
tal-symmetry.K (0, inf)
tal-symmetry.H (0, inf)
tal-symmetry.S (0, inf)
pfe-fxcontract.S (0, inf)
pfe-fxcontract.rd [-50, 200]
pfe-fxcontract.rf [-50, 200]
pfe-fxcontract.d [0, 36500]
pfe-fxcontract.B [360, 366]
pfe-ccyswap.N [0, inf)
pfe-ccyswap.e (0, inf)
pfe-ccyswap.L1 [-50, 200]
pfe-ccyswap.s [-10000, 10000]
pfe-ccyswap.L2 [-50, 200]
pfe-ccyswap.d (0, 10]
bou-fxinvert.N [0, inf)
bou-fxinvert.K (0, inf)
bou-fxinvert.ST (0, inf)
tal-maxcontango.S (0, inf)
tal-maxcontango.r [-50, 200]
tal-maxcontango.u [-50, 200]
tal-maxcontango.t [0, 100]
tal-maxcontango.F (0, inf)
tal-curveconv.S (0, inf)
tal-curveconv.F1 (0, inf)
tal-curveconv.F2 (0, inf)
tal-curveconv.F3 (0, inf)
pfe-cdsdiscrete.c [0, 100000]
pfe-cdsdiscrete.R [0, 100)
pfe-cdsdiscrete.r [-50, 200]
pfe-cdsdiscrete.n [1, 100] int
pfe-cdsdiscrete.N [0, inf)
pfe-cdsdiscrete.dc [-100000, 100000]
pfe-cdsdiscrete req> 100-c/100/(1-R/100) :: The implied per-period default probability would be 100% or more | İma edilen dönemlik temerrüt olasılığı %100 ya da üstü çıkıyor
pfe-indexcds.n [1, 10000] int
pfe-indexcds.k [0, 10000] int
pfe-indexcds.N [0, inf)
pfe-indexcds.R [0, 100)
pfe-indexcds.c [0, 100000]
pfe-indexcds req>= n-k :: Defaults cannot exceed the number of names | Temerrüt sayısı isim sayısını aşamaz
pfe-creditcppi.V [0, inf)
pfe-creditcppi.G [0, inf)
pfe-creditcppi.r (-100, 200]
pfe-creditcppi.T [0, 100]
pfe-creditcppi.L (0, 100]
pfe-creditcppi.q [0, 100)

# outputs that are legitimately undefined for some valid inputs
ben-varopt out2 :: No put breakeven: the premium exceeds K²/(2S), so the variance option cannot lose on the downside within this payoff | Put başabaşı yok: prim K²/(2S)'yi aşıyor
sot-minfwd out2 :: Total variance falls between the expiries (calendar arbitrage), so no forward vol exists | Toplam varyans vadeler arasında düşüyor (takvim arbitrajı), forward vol yok
tal-leland out3 :: The Leland number A exceeds 1: costs are larger than the vol can pay, so the long hedger has no break-even vol | Leland sayısı A 1'i aşıyor: maliyetler vol'ün ödeyebileceğinden büyük, long hedge'cinin başabaş vol'ü yok
spot-fractional out3 :: With zero drift the growth rate is zero, so the expected time to hit the target is not finite | Sıfır drift'te büyüme oranı sıfırdır; hedefe ulaşma süresi sonlu değildir
