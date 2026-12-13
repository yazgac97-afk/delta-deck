# Euan Sinclair — Positional Option Trading (2020). Source: the book's own text via the Delta Deck cards in each header.

@ spot-garch | spot | 3 | 54–57 | spot-03-003 | vol | volest | exact
n: Vol forecasting: naive, EWMA and GARCH(1,1)
n.tr: Vol tahmini: naif, EWMA ve GARCH(1,1)
f: \sigma_t^2 = \alpha\,\sigma_{t-1}^2 + \beta\,r_{t-1}^2 + \gamma V, \qquad \alpha + \beta + \gamma = 1
v: V :: long-term variance the forecast reverts to :: tahminin döndüğü uzun dönem varyansı
v: r_{t-1} :: latest return :: son getiri
w: A variance forecast that reacts to news (the \(\beta r^2\) term), persists (\(\alpha\)) and pulls back toward a long-run level (\(\gamma V\)); EWMA is the special case without V.
w.tr: Haberlere tepki veren (\(\beta r^2\)), kalıcı olan (\(\alpha\)) ve uzun dönem seviyesine geri çeken (\(\gamma V\)) bir varyans tahmini; EWMA, V olmayan özel durumdur.
u: Forecasting vol for sizing and allocation; avoiding the windowing jumps of a simple N-day vol.
u.tr: Büyüklük ve dağılım kararları için vol tahmini; basit N günlük vol'ün pencere sıçramalarından kaçınmak.
i: Vol clusters but does not stay extreme forever. GARCH blends yesterday's estimate, today's shock and the long-run average.
i.tr: Vol kümelenir ama sonsuza kadar uçta kalmaz. GARCH dünkü tahmini, bugünkü şoku ve uzun dönem ortalamasını harmanlar.
h: Estimate α, β, γ and V (or take EWMA's λ in [0.9, 1]) | Update each day with the new squared return | Annualise
h.tr: α, β, γ ve V'yi tahmin et (ya da EWMA için λ'yı [0,9, 1] aralığında al) | Her gün yeni karesel getiriyle güncelle | Yıllıklandır
e: [book] Windowing effect: Maximus (MMS) 30-day vol jumped from 17.8% to 39.3% on a 12% earnings day (8 Aug 2019) and dropped to 23.3% thirty days later when that day left the window.
e.tr: [book] Pencere etkisi: Maximus (MMS) 30 günlük vol'ü %12'lik bilanço gününde (8 Ağustos 2019) %17,8'den %39,3'e sıçradı ve o gün pencereden çıktığında otuz gün sonra %23,3'e düştü.
r: Illustrative: a risk desk running GARCH sees vol jump after a shock and then decay smoothly toward the long-run level, instead of falling off a cliff 30 days later.
r.tr: Örnek (temsili): GARCH kullanan bir risk masası, bir şoktan sonra vol'ün sıçradığını ve 30 gün sonra uçurumdan düşmek yerine uzun dönem seviyesine yumuşakça söndüğünü görür.
x: The book notes that easy time-series forecasts are no longer much of an edge by themselves; they are still needed for sizing. Known outliers (earnings days) should be removed first.
x.tr: Kitap, kolay zaman serisi tahminlerinin tek başına artık pek avantaj sağlamadığını not eder; ama büyüklük kararları için hâlâ gereklidir. Bilinen aykırı günler (bilanço günleri) önce çıkarılmalı.
calc: a=0.9 "α (persistence)|α (kalıcılık)"; b=0.08 "β (shock)|β (şok)"; s=1.2 "Yesterday's daily vol %|Dünkü günlük vol %"; x=3 "Today's return %|Bugünkü getiri %"; LV=20 "Long-run annual vol %|Uzun dönem yıllık vol %" => "New daily vol %|Yeni günlük vol %" d = sqrt(a*s^2+b*x^2+(1-a-b)*(LV/sqrt(252))^2) ; "Annualised %|Yıllık %" = d*sqrt(252)
also: ben | 8 | 236–238 | ben-08-006
also: tal | 6 | 102–103 | tal-06-013

@ spot-hedgeshort | spot | 6 | 129–132 | spot-06-008 | vol | risk | exact
n: Choosing the hedge for a short option (max-loss rule)
n.tr: Short opsiyon için hedge seçimi (maksimum zarar kuralı)
f: \text{Max loss} = \text{Hedge profit} + \text{Short put loss} - \text{Hedge premium} + \text{Short put premium}
fx: 2 \times 0.4\,S\sigma\sqrt{T/2} = \sqrt{2}\times 0.4\,S\sigma\sqrt{T} > P
w: Which protective option caps the loss of a short put at your limit for the least money — and why rolling cheap short-dated hedges costs more than one longer hedge.
w.tr: Short put'un zararını, en az parayla limitinde sınırlayan koruyucu opsiyon hangisi — ve ucuz kısa vadeli hedge'leri yuvarlamanın neden tek bir uzun hedge'den pahalıya geldiği.
u: Building defined-risk short vol positions (put spreads) to a risk budget.
u.tr: Risk bütçesine göre tanımlı riskli short vol pozisyonları (put spread) kurmak.
i: Below the long strike the two puts cancel, so the worst case sits right at the long strike: the short put's loss down to there, less the net premium. Two consecutive half-length options cost about \(\sqrt{2}\) times one full-length option, because value scales with \(\sqrt{T}\).
i.tr: Long strike'ın altında iki put birbirini götürür, bu yüzden en kötü durum tam long strike'tadır: short put'un oraya kadarki zararı, net prim düşülerek. Art arda iki yarım vadeli opsiyon, değer \(\sqrt{T}\) ile ölçeklendiği için, tek bir tam vadeli opsiyonun yaklaşık \(\sqrt{2}\) katına mal olur.
h: For each candidate long strike K: max loss = (short strike − K) − short premium + hedge premium, times the multiplier | Pick the cheapest hedge that keeps max loss under the limit
h.tr: Her aday long strike K için: maks. zarar = (short strike − K) − short prim + hedge primi, çarpı kontrat çarpanı | Maks. zararı limitin altında tutan en ucuz hedge'i seç
e: [book] 260 put sold at 6.28, limit USD 5,000 (×100): the 205 put at 1.45 gives max loss USD 5,017, the 210 put at 1.68 gives USD 4,540 (Table 6.22); the book picks the 205 put, cost USD 145.
e.tr: [book] 260 put 6,28'den satıldı, limit 5.000 USD (×100): 1,45'ten 205 put maks. zararı 5.017 USD, 1,68'den 210 put 4.540 USD yapar (Tablo 6.22); kitap 205 put'u seçer, maliyet 145 USD.
r: Illustrative: a fund selling index puts under a per-trade loss limit uses this table every month instead of buying weekly crash puts.
r.tr: Örnek (temsili): işlem başına zarar limitiyle endeks put'u satan bir fon, haftalık çöküş put'ları almak yerine her ay bu tabloyu kullanır.
x: Long hedges have negative expected value when implied is rich — they are a cost of doing business. The \(\sqrt{2}\) shortcut ignores skew and term structure.
x.tr: Implied pahalıyken long hedge'lerin beklenen değeri negatiftir — işin maliyetidir. \(\sqrt{2}\) kısayolu skew ve vade yapısını yok sayar.
calc: Ks=260 "Short put strike|Short put strike"; Ps=6.28 "Short put premium|Short put primi"; Kl=205 "Long put strike|Long put strike"; Pl=1.45 "Long put premium|Long put primi"; M=100 "Multiplier|Çarpan" => "Max loss|Maks. zarar" = (Ks-Kl-Ps+Pl)*M ; "Hedge cost|Hedge maliyeti" = Pl*M

@ spot-boness | spot | 7 | 136–142 | spot-07-002,spot-07-004 | vol | price | exact
n: Subjective option value with drift (Boness) and real-world odds
n.tr: Drift'li öznel opsiyon değeri (Boness) ve gerçek dünya olasılıkları
f: C = S e^{\mu T}N(d_3) - e^{-rT}X N(d_4), \qquad d_{3,4} = \frac{\ln(S/X) + (r + \mu \pm \sigma^2/2)T}{\sigma\sqrt{T}}, \qquad P(\text{ITM}) = N(d_4)
v: \mu :: your expected drift (above the rate) :: beklediğin drift (faizin üstünde)
v: N(d_4) :: real-world probability of finishing in the money :: parada bitmenin gerçek dünya olasılığı
w: What an option is worth to someone with a directional view, and the real (not risk-neutral) chance it pays.
w.tr: Yönlü görüşü olan biri için bir opsiyonun değeri ve ödeme yapmasının gerçek (risk-nötr olmayan) olasılığı.
u: Directional option trading: deciding which strike and expiry to buy if you expect a rise; median, percentile and chance-of-profit follow from the same lognormal set-up.
u.tr: Yönlü opsiyon trading'i: yükseliş bekliyorsan hangi strike ve vadeyi alacağına karar vermek; medyan, yüzdelik ve kâr olasılığı aynı lognormal kurgudan çıkar.
i: BSM removes drift by hedging. A speculator does not hedge, so drift is back in the expectation. \(N(d_2)\) is the risk-neutral probability; \(N(d_4)\) is yours.
i.tr: BSM drift'i hedge ile ortadan kaldırır. Spekülatör hedge etmez, bu yüzden drift beklentiye geri döner. \(N(d_2)\) risk-nötr olasılıktır; \(N(d_4)\) seninki.
h: Set μ and σ | Compute subjective value and compare with market price | Chance of profit = \(N(d_5)\) with \(X + \text{cost}\) in place of X; median price = \(S_0e^{\mu T}\)
h.tr: μ ve σ'yı belirle | Öznel değeri hesaplayıp piyasa fiyatıyla karşılaştır | Kâr olasılığı = X yerine \(X + \text{maliyet}\) ile \(N(d_5)\); medyan fiyat = \(S_0e^{\mu T}\)
e: [book] One-year 110 call, S = 100, σ = 30%, drift 10%, zero rates: risk-neutral ITM probability 32%, subjective 45%.
e.tr: [book] Bir yıllık 110 call, S = 100, σ = %30, drift %10, sıfır faiz: risk-nötr ITM olasılığı %32, öznel %45.
r: Illustrative: you expect a bank stock to outperform by 15% a year; Boness tells you whether the 3-month 10% OTM call or the 6-month ATM call gives the better expected return per lira.
r.tr: Örnek (temsili): bir banka hissesinin yılda %15 daha iyi performans göstermesini bekliyorsun; Boness, 3 aylık %10 OTM call mı yoksa 6 aylık ATM call mı lira başına daha iyi beklenen getiri verir, söyler.
x: Not arbitrage-free (it breaks put-call parity); all depends on your drift estimate. At very short horizons vol swamps drift.
x.tr: Arbitrajsız değildir (put-call paritesini bozar); her şey drift tahminine bağlıdır. Çok kısa ufuklarda vol drift'i ezer.
calc: S=100 "Spot|Spot"; X=110 "Strike|Strike"; v=30 "Vol %|Vol %"; mu=10 "Drift %|Drift %"; r=0 "Rate %|Faiz %"; T=1 "Years|Yıl" => "d3|d3" d3 = (ln(S/X)+(r/100+mu/100+(v/100)^2/2)*T)/(v/100*sqrt(T)) ; "d4|d4" d4 = d3-v/100*sqrt(T) ; "Subjective call value|Öznel call değeri" = S*exp(mu/100*T)*N(d3)-exp(-r/100*T)*X*N(d4) ; "Real-world P(ITM)|Gerçek dünya P(ITM)" = N(d4) ; "Risk-neutral P(ITM)|Risk-nötr P(ITM)" = N(d4-mu/100*sqrt(T)/(v/100)) ; "Median final price|Medyan son fiyat" = S*exp(mu/100*T)

@ spot-gsr | spot | 7 | 142–145 | spot-07-005 | quant | risk | exact
n: Generalised Sharpe ratio (skew and kurtosis adjusted)
n.tr: Genelleştirilmiş Sharpe oranı (çarpıklık ve basıklık düzeltmeli)
f: \text{GSR} = \text{SR}\left(1 + \frac{\lambda_3}{6}\,\text{SR} - \frac{\lambda_4 - 3}{24}\,\text{SR}^2\right)
v: \text{SR} :: ordinary Sharpe ratio :: sıradan Sharpe oranı
v: \lambda_3, \lambda_4 :: skewness and kurtosis of returns :: getirilerin çarpıklığı ve basıklığı
w: A Sharpe ratio that rewards positive skew and penalises fat tails, so option strategies can be compared fairly.
w.tr: Pozitif çarpıklığı ödüllendiren, kalın kuyrukları cezalandıran bir Sharpe oranı; opsiyon stratejileri adil karşılaştırılabilsin diye.
u: Ranking strikes and strategies whose returns are far from normal (long calls vs. short puts).
u.tr: Getirileri normalden çok uzak olan strike ve stratejileri sıralamak (long call'a karşı short put).
i: Plain Sharpe treats a strategy that occasionally wins big the same as one that occasionally loses big. The expansion adds the third and fourth moments.
i.tr: Düz Sharpe, ara sıra büyük kazanan bir stratejiyle ara sıra büyük kaybedeni aynı görür. Açılım üçüncü ve dördüncü momentleri ekler.
h: Compute SR, skew and kurtosis of the strategy's returns | Plug in | Compare GSRs, not SRs
h.tr: Stratejinin getirilerinden SR, çarpıklık ve basıklığı hesapla | Yerleştir | SR'leri değil GSR'leri karşılaştır
e: Illustrative: SR 0.5, skew −2, kurtosis 9 → GSR = 0.5 × (1 − 0.1667 − 0.0625) ≈ 0.385.
e.tr: Örnek: SR 0,5, çarpıklık −2, basıklık 9 → GSR = 0,5 × (1 − 0,1667 − 0,0625) ≈ 0,385.
r: Illustrative: a short-put strategy and a covered-call strategy both show SR 0.6; the short put's negative skew drags its GSR lower.
r.tr: Örnek (temsili): short put ve covered call stratejilerinin ikisi de SR 0,6 gösteriyor; short put'un negatif çarpıklığı GSR'sini aşağı çeker.
x: Sharpe itself has large sampling error; the book stresses no single risk measure is enough and risk is partly personal.
x.tr: Sharpe'ın kendisinin örnekleme hatası büyüktür; kitap tek bir risk ölçüsünün yetmediğini ve riskin kısmen kişisel olduğunu vurgular.
calc: SR=0.5 "Sharpe ratio|Sharpe oranı"; s=-2 "Skewness|Çarpıklık"; k=9 "Kurtosis|Basıklık" => "Generalised Sharpe|Genelleştirilmiş Sharpe" = SR*(1+s/6*SR-(k-3)/24*SR^2)

@ spot-rrskew | spot | 8 | 163–164 | spot-08-007 | vol | pnl | exact
n: Risk-reversal P/L from a skew move
n.tr: Skew hareketinden risk reversal K/Z'si
f: \text{Profit} = \text{Vega}_{\text{call}}(\sigma_{\text{call,new}} - \sigma_{\text{call,old}}) + \text{Vega}_{\text{put}}(\sigma_{\text{put,old}} - \sigma_{\text{put,new}})
w: What a short-put/long-call risk reversal earns if skew flattens, before any spot move.
w.tr: Short put / long call risk reversal'ın, spot hareketi olmadan skew yassılaşırsa ne kazandırdığı.
u: Judging whether a risk reversal is a sensible way to trade a skew view (the book: good for collecting the skew premium, poor for speculating on skew moves).
u.tr: Risk reversal'ın bir skew görüşünü işlemenin makul bir yolu olup olmadığına karar vermek (kitap: skew primini toplamak için iyi, skew hareketine spekülasyon için zayıf).
i: You gain on the call if its vol rises and on the put if its vol falls. But daily delta/gamma noise from the stock is usually bigger than any realistic skew move.
i.tr: Call'un vol'ü yükselirse call'dan, put'un vol'ü düşerse put'tan kazanırsın. Ama hisseden gelen günlük delta/gamma gürültüsü genelde gerçekçi herhangi bir skew hareketinden büyüktür.
h: Get each leg's vega | Apply the expected vol changes | Compare with the expected daily delta P/L from spot noise
h.tr: Her bacağın vega'sını al | Beklenen vol değişimlerini uygula | Spot gürültüsünden gelecek günlük delta K/Z'siyle karşılaştır
e: [book] One-month RR on a USD 100 stock: put 40.8%, call 23.1%. A one-point flattening on both legs makes about USD 18; three points USD 52. A one-day USD 1.50 stock move swings the RR by −94/+16, average about USD 55.
e.tr: [book] 100 USD'lik hissede bir aylık RR: put %40,8, call %23,1. Her iki bacakta bir puanlık yassılaşma yaklaşık 18 USD kazandırır; üç puan 52 USD. Hissedeki 1,50 USD'lik günlük hareket RR'yi −94/+16 oynatır, ortalama yaklaşık 55 USD.
r: Illustrative: a trader convinced index skew is too steep finds that a risk reversal's P/L is dominated by the index direction — a delta-hedged, vega-matched structure isolates skew better.
r.tr: Örnek (temsili): endeks skew'inin fazla dik olduğuna inanan bir trader, risk reversal K/Z'sine endeks yönünün hâkim olduğunu görür — delta-hedge'li, vega eşleştirilmiş bir yapı skew'i daha iyi ayrıştırır.
calc: Vc=6 "Call vega (per vol pt)|Call vega (vol puanı başına)"; Vp=12 "Put vega (per vol pt)|Put vega (vol puanı başına)"; dc=1 "Call vol change (pts)|Call vol değişimi (puan)"; dp=-1 "Put vol change (pts)|Put vol değişimi (puan)" => "Profit (long call, short put)|Kâr (long call, short put)" = Vc*dc-Vp*dp

@ spot-kellycont | spot | 9 | 171–183 | spot-09-002,spot-09-003,spot-09-004,spot-09-005 | quant | risk | dirty
n: Continuous Kelly ≈ μ/σ² and its estimation error
n.tr: Sürekli Kelly ≈ μ/σ² ve tahmin hatası
f: f^* \approx \frac{\mu}{\sigma^2}, \qquad n\,\text{Var}(f) = \frac{1}{\sigma^2} + \frac{2\hat\mu^2}{\sigma^4}
fx: \int \frac{g(x)}{1 + f g(x)}\,\Phi(x)\,dx = 0 \quad (\text{exact optimum}), \qquad f^* \approx \frac{\mu}{\mu^2 + \sigma^2}
v: \mu, \sigma :: mean and standard deviation of per-trade P/L (per unit bet) :: işlem başına K/Z'nin ortalaması ve standart sapması (birim bahis başına)
v: n :: number of observed trades :: gözlemlenen işlem sayısı
w: Kelly size for normally distributed results, and how uncertain that size is when μ and σ are estimated from data.
w.tr: Normal dağılan sonuçlar için Kelly büyüklüğü ve μ ile σ veriden tahmin edildiğinde bu büyüklüğün ne kadar belirsiz olduğu.
u: Sizing a strategy from its track record without over-betting; deciding how much to scale Kelly down.
u.tr: Bir stratejiyi geçmiş performansından aşırı bahse girmeden boyutlandırmak; Kelly'yi ne kadar küçülteceğine karar vermek.
i: A second-order Taylor expansion of \(\ln(1 + fB)\) gives growth \(f\mu - f^2\sigma^2/2\), maximised at \(\mu/\sigma^2\). If the estimate is positive but the truth is negative, any positive bet over-bets — so the standard error matters.
i.tr: \(\ln(1 + fB)\)'nin ikinci dereceden Taylor açılımı büyümeyi \(f\mu - f^2\sigma^2/2\) verir; maksimumu \(\mu/\sigma^2\)'de. Tahmin pozitif ama gerçek negatifse her pozitif bahis aşırı bahistir — bu yüzden standart hata önemlidir.
h: Estimate μ and σ from n trades | f* = μ/σ² | SE(f) = \(\sqrt{(1/\sigma^2 + 2\mu^2/\sigma^4)/n}\) | Size well below f* if f*/SE is small (negative skew needs even more scaling)
h.tr: n işlemden μ ve σ'yı tahmin et | f* = μ/σ² | SH(f) = \(\sqrt{(1/\sigma^2 + 2\mu^2/\sigma^4)/n}\) | f*/SH küçükse f*'ın epey altında oyna (negatif çarpıklık daha fazla küçültme ister)
e: [book] Proprietary short-vol example: n = 1,000, mean USD 0.059, SD USD 1.137, skew −6.2 → Kelly ≈ \(0.059/1.137^2 = 0.046\), SE about 0.031 (skew-adjusted) → ~7% chance true Kelly < 0 and ~25% chance even half-Kelly over-bets.
e.tr: [book] Şirket içi short vol örneği: n = 1.000, ortalama 0,059 USD, SS 1,137 USD, çarpıklık −6,2 → Kelly ≈ \(0,059/1,137^2 = 0,046\), SH yaklaşık 0,031 (çarpıklık düzeltmeli) → gerçek Kelly'nin < 0 olma şansı ~%7 ve yarım Kelly'nin bile aşırı bahis olma şansı ~%25.
r: Illustrative: a systematic option-selling book with two years of daily P/L sizes at a quarter of the estimated Kelly because the strategy's skew makes the estimate fragile.
r.tr: Örnek (temsili): iki yıllık günlük K/Z'si olan sistematik bir opsiyon satış kitabı, stratejinin çarpıklığı tahmini kırılgan yaptığı için tahmini Kelly'nin dörtte biriyle boyutlanır.
x: The normal formula ignores skew; the book's skew-adjusted variance (using the third moment) is larger. Assumes IID returns.
x.tr: Normal formül çarpıklığı yok sayar; kitabın üçüncü momenti kullanan çarpıklık düzeltmeli varyansı daha büyüktür. IID getiriler varsayar.
calc: mu=0.059 "Mean P/L per trade|İşlem başına ortalama K/Z"; s=1.137 "SD of P/L|K/Z standart sapması"; n=1000 "Trades|İşlem sayısı" => "Kelly f* = μ/σ²|Kelly f* = μ/σ²" f = mu/s^2 ; "Std. error (normal case)|Standart hata (normal durum)" e = sqrt((1/s^2+2*mu^2/s^4)/n) ; "f*/SE|f*/SH" = f/e

@ spot-fractional | spot | 9 | 183–186 | spot-09-006 | quant | risk | exact
n: Fractional Kelly: growth, and odds of hitting a target before a stop
n.tr: Kesirli Kelly: büyüme ve stop'tan önce hedefe ulaşma olasılığı
f: GR(f) = \left(f - \frac{f^2}{2}\right)\frac{\mu^2}{\sigma^2}, \qquad P(A,B) = \frac{1 - A^{1-2/f}}{B^{1-2/f} - A^{1-2/f}}
v: f :: fraction of full Kelly traded :: oynanan tam Kelly oranı
v: A, B :: stop level and target as multiples of starting wealth :: başlangıç servetinin katı olarak stop seviyesi ve hedef
w: Trading half Kelly keeps 75% of the growth with half the volatility; and the probability of reaching B before A depends only on the Kelly fraction, not on the edge.
w.tr: Yarım Kelly oynamak büyümenin %75'ini yarı volatiliteyle korur; B'ye A'dan önce ulaşma olasılığı ise avantaja değil, yalnızca Kelly oranına bağlıdır.
u: Choosing a Kelly fraction to meet drawdown tolerance; computing the chance of hitting a profit target before a stop-out.
u.tr: Düşüş toleransını karşılayacak Kelly oranını seçmek; stop olmadan önce kâr hedefine ulaşma şansını hesaplamak.
i: Growth is a parabola in f with its top at full Kelly; vol is linear in f. Cutting f costs little growth near the top but a lot of risk. A good trade reaches levels sooner but does not change the relative odds.
i.tr: Büyüme f'de tepesi tam Kelly'de olan bir paraboldür; vol f'de doğrusaldır. Tepe civarında f'yi düşürmek az büyüme ama çok risk götürür. İyi bir işlem seviyelere daha erken ulaşır ama göreli olasılıkları değiştirmez.
h: Choose f (0.25–0.5 common) | Compute P(A, B) for your stop and target | Check expected time \(E[T] = \frac{1}{GR}\ln\left(B^{P}/A^{P-1}\right)\): too small an f takes forever
h.tr: f'yi seç (0,25–0,5 yaygın) | Stop ve hedefin için P(A, B)'yi hesapla | Beklenen süreyi kontrol et \(E[T] = \frac{1}{GR}\ln\left(B^{P}/A^{P-1}\right)\): çok küçük f sonsuza kadar sürer
e: Illustrative: half Kelly, stop at 50%, target 200% → \(P = (1 - 0.5^{-3})/(2^{-3} - 0.5^{-3}) = (1-8)/(0.125-8) \approx 0.889\).
e.tr: Örnek: yarım Kelly, stop %50, hedef %200 → \(P = (1 - 0,5^{-3})/(2^{-3} - 0,5^{-3}) = (1-8)/(0,125-8) \approx 0,889\).
r: Illustrative: a trader allowed to lose half his allocation before being stopped wants better than 85% odds of doubling first — the formula says trade at most about half Kelly.
r.tr: Örnek (temsili): tahsisinin yarısını kaybetmeden önce durdurulacak bir trader, önce ikiye katlama şansının %85'ten iyi olmasını istiyor — formül en fazla yaklaşık yarım Kelly oynamasını söyler.
calc: f=0.5 "Kelly fraction f|Kelly oranı f"; A=0.5 "Stop (× start)|Stop (× başlangıç)"; B=2 "Target (× start)|Hedef (× başlangıç)"; mu=0.05 "μ|μ"; s=0.3 "σ|σ" => "P(target before stop)|P(stop'tan önce hedef)" P = (1-A^(1-2/f))/(B^(1-2/f)-A^(1-2/f)) ; "Growth rate GR|Büyüme oranı GR" g = (f-f^2/2)*mu^2/s^2 ; "Expected time E[T]|Beklenen süre E[T]" = ln(B^P/A^(P-1))/g

@ spot-mixkurt | spot | 11 | 217–219 | spot-11-006 | vol | model | exact
n: Kurtosis from a vol mixture (why changing vol makes a smile)
n.tr: Vol karışımından basıklık (değişen vol neden smile yaratır)
f: \kappa = \frac{3\,(p_1\sigma_1^4 + p_2\sigma_2^4)}{(p_1\sigma_1^2 + p_2\sigma_2^2)^2}
v: p_1, p_2 :: probabilities of the low- and high-vol states :: düşük ve yüksek vol durumlarının olasılıkları
v: \sigma_1, \sigma_2 :: vols in each state :: her durumdaki vol
w: Any uncertainty about vol creates fat tails, even if returns are normal in each state.
w.tr: Vol hakkındaki her belirsizlik, her durumda getiriler normal olsa bile, kalın kuyruklar yaratır.
u: Explaining the smile from first principles; sanity-checking tail risk when vol regimes switch.
u.tr: Smile'ı temel ilkelerden açıklamak; vol rejimleri değiştiğinde kuyruk riskini kontrol etmek.
i: A mixture of a narrow and a wide normal has more mass in the centre and in the tails than a single normal with the same variance — exactly the shape that makes OTM options worth more than one vol suggests.
i.tr: Dar ve geniş bir normalin karışımı, aynı varyanslı tek bir normale göre merkezde ve kuyruklarda daha fazla kütleye sahiptir — tam da OTM opsiyonları tek bir vol'ün ima ettiğinden değerli kılan şekil.
h: Set state probabilities and vols | Compute κ (3 = normal) | Price options in each state and average to see the implied smile
h.tr: Durum olasılıklarını ve vol'leri belirle | κ'yı hesapla (3 = normal) | Opsiyonları her durumda fiyatlayıp ortalamasını alarak ima edilen smile'ı gör
e: [book] 50% chance of 20% vol, 50% of 80% → kurtosis 5.3. The 30-day 100 call is worth 2.29 or 9.13, average 5.71 → implied 50%; OTM strikes get higher implieds.
e.tr: [book] %50 olasılıkla %20 vol, %50 olasılıkla %80 → basıklık 5,3. 30 günlük 100 call 2,29 ya da 9,13 eder, ortalama 5,71 → implied %50; OTM strike'lar daha yüksek implied alır.
r: Illustrative: a stock facing a binary regulatory decision (calm or chaotic afterwards) behaves like this mixture — expect a pronounced smile in its options.
r.tr: Örnek (temsili): ikili bir düzenleyici kararla karşı karşıya olan bir hisse (sonrası sakin ya da kaotik) bu karışım gibi davranır — opsiyonlarında belirgin bir smile bekle.
calc: p=0.5 "P(low-vol state)|P(düşük vol durumu)"; a=20 "Low vol %|Düşük vol %"; b=80 "High vol %|Yüksek vol %" => "Kurtosis κ|Basıklık κ" = 3*(p*a^4+(1-p)*b^4)/(p*a^2+(1-p)*b^2)^2 ; "Average of state vols % (≈ ATM implied in the book)|Durum vol'lerinin ortalaması % (kitapta ≈ ATM implied)" = p*a+(1-p)*b

@ spot-pert | spot | 12 | 221–222 | spot-12-001 | quant | risk | dirty
n: Three-point estimate: (l + 4m + h) / 6
n.tr: Üç noktalı tahmin: (l + 4m + h) / 6
f: \text{mean} \approx \frac{l + 4m + h}{6} \quad\text{or}\quad \frac{l + m + h}{3}
v: l, m, h :: low, most likely and high estimates :: düşük, en olası ve yüksek tahminler
w: A quick expected value from an analyst's low / most-likely / high scenario.
w.tr: Bir analistin düşük / en olası / yüksek senaryosundan hızlı bir beklenen değer.
u: Turning scenario views (price targets, vol after an event) into one number to compare with the market.
u.tr: Senaryo görüşlerini (fiyat hedefleri, olay sonrası vol) piyasayla karşılaştırmak için tek bir sayıya çevirmek.
i: The most likely value deserves the most weight, but the extremes still pull the mean toward the skewed side.
i.tr: En olası değer en çok ağırlığı hak eder, ama uçlar yine de ortalamayı çarpık tarafa çeker.
h: Ask for low, most likely, high | Weight 1-4-1 and divide by 6
h.tr: Düşük, en olası ve yüksek değeri iste | 1-4-1 ağırlıkla topla ve 6'ya böl
e: Illustrative: post-earnings vol low 18, most likely 24, high 40 → (18 + 96 + 40)/6 = 25.7.
e.tr: Örnek: bilanço sonrası vol düşük 18, en olası 24, yüksek 40 → (18 + 96 + 40)/6 = 25,7.
r: Illustrative: a strategist gives bear/base/bull targets of 80/110/130 for a stock; the PERT mean 108.3 is what an option buyer should compare with forwards.
r.tr: Örnek (temsili): bir stratejist bir hisse için ayı/baz/boğa hedeflerini 80/110/130 veriyor; option alıcısının forward'larla karşılaştırması gereken PERT ortalaması 108,3.
x: A rule of thumb (beta-PERT); assumes the three points really are a low, a mode and a high of a unimodal distribution.
x.tr: Pratik bir kuraldır (beta-PERT); üç noktanın gerçekten tek tepeli bir dağılımın düşük, tepe ve yüksek değerleri olduğunu varsayar.
calc: l=18 "Low|Düşük"; m=24 "Most likely|En olası"; h=40 "High|Yüksek" => "Mean (l+4m+h)/6|Ortalama (l+4m+h)/6" = (l+4*m+h)/6 ; "Mean (l+m+h)/3|Ortalama (l+m+h)/3" = (l+m+h)/3

@ spot-rule5 | spot | 12 | 222–223 | spot-12-002 | quant | volest | dirty
n: Rule of Five — the median is inside the range of 5 samples 94% of the time
n.tr: Beş kuralı — 5 örneğin aralığı medyanı %94 olasılıkla içerir
f: P(\text{median} \in [\min, \max] \text{ of 5}) = 1 - 2 \times 0.5^5 = 93.75\%
w: With only five measurements you already have a 94% confidence interval for the median: their min and max.
w.tr: Yalnızca beş ölçümle bile medyan için %94'lük bir güven aralığına sahipsin: en küçüğü ve en büyüğü.
u: Fast, assumption-light estimates when data are scarce (e.g. five vol measurements from different methods or periods).
u.tr: Veri azken hızlı, az varsayımlı tahminler (ör. farklı yöntem ya da dönemlerden beş vol ölçümü).
i: The median lies outside the range only if all five land on the same side of it: \(0.5^5\) for each side.
i.tr: Medyan aralığın dışında ancak beş ölçümün hepsi aynı tarafına düşerse kalır: her taraf için \(0,5^5\).
h: Take any five independent observations | Their min–max is a ~94% interval for the median
h.tr: Herhangi beş bağımsız gözlem al | En küçük–en büyük aralığı medyan için ~%94'lük bir aralıktır
e: [book] \(0.5^5 = 0.03125\); two sides → 0.0625; \(1 - 0.0625 = 93.75\%\).
e.tr: [book] \(0,5^5 = 0,03125\); iki taraf → 0,0625; \(1 - 0,0625 = \%93,75\).
r: Illustrative: five realised-vol estimates of 22, 25, 27, 30, 34 → the median vol is between 22 and 34 with ~94% confidence, so an implied of 40 looks rich.
r.tr: Örnek (temsili): beş gerçekleşen vol tahmini 22, 25, 27, 30, 34 → medyan vol ~%94 güvenle 22 ile 34 arasında; 40'lık bir implied pahalı görünür.
x: Says nothing about the mean; needs independent draws from the same distribution.
x.tr: Ortalama hakkında bir şey söylemez; aynı dağılımdan bağımsız çekilişler gerektirir.
calc: n=5 "Number of samples|Örnek sayısı" => "P(median inside range) %|P(medyan aralıkta) %" = 100*(1-2*0.5^n)

@ spot-rule3 | spot | 12 | 223–224 | spot-12-003 | quant | risk | dirty
n: Rule of Three — upper bound for an event never seen
n.tr: Üç kuralı — hiç görülmemiş bir olay için üst sınır
f: p \le \frac{3}{n} \quad (95\%)
fx: (1-p)^n < 0.05 \;\Rightarrow\; n\ln(1-p) < \ln 0.05 \approx -3
v: n :: number of observations with no event :: olayın görülmediği gözlem sayısı
w: A 95% upper bound on the probability of something that has not happened in n tries.
w.tr: n denemede hiç gerçekleşmemiş bir şeyin olasılığı için %95'lik üst sınır.
u: Setting a base rate for tail events (a limit-down day, a default, a market closure) before using judgement.
u.tr: Muhakemeye geçmeden önce kuyruk olayları için (taban günü, temerrüt, piyasa kapanışı) bir taban oranı belirlemek.
i: If p were larger than 3/n, seeing zero events in n tries would be less than 5% likely. Uses \(\ln 0.05 \approx -3\) and \(\ln(1-p) \approx -p\).
i.tr: p, 3/n'den büyük olsaydı n denemede sıfır olay görmenin olasılığı %5'ten az olurdu. \(\ln 0,05 \approx -3\) ve \(\ln(1-p) \approx -p\) kullanır.
h: Count observations without the event | Bound = 3/n
h.tr: Olayın görülmediği gözlemleri say | Sınır = 3/n
e: [book] No event in 30 observations → bound 3/30 = 10% for the next period.
e.tr: [book] 30 gözlemde olay yok → bir sonraki dönem için sınır 3/30 = %10.
r: Illustrative: a stock has never gapped more than 10% in 250 trading days; the rule says the daily chance could still be as high as 1.2% — not zero.
r.tr: Örnek (temsili): bir hisse 250 işlem gününde hiç %10'dan fazla boşluklu açılmadı; kural günlük olasılığın yine de %1,2'ye kadar çıkabileceğini söyler — sıfır değil.
x: Assumes constant p and independent observations; it is an upper bound using no situation-specific information.
x.tr: Sabit p ve bağımsız gözlemler varsayar; duruma özgü hiçbir bilgi kullanmayan bir üst sınırdır.
calc: n=30 "Observations without the event|Olaysız gözlem sayısı" => "95% upper bound %|%95 üst sınır %" = 300/n ; "Exact bound %|Tam sınır %" = 100*(1-0.05^(1/n))
cmp: n ;; 5 ;; 200 ;; 1 ;; 2 ;; Exact 95% bound: 1 − 0.05^(1/n) | Tam %95 sınır: 1 − 0,05^(1/n)
