# Salih N. Neftci — An Introduction to the Mathematics of Financial Derivatives, 2nd ed. (2000). Source: the book's own text via the Delta Deck cards in each header.

@ nefm-fwdstorage | nefm | 4 | 11–12, 78–80 | nefm-01-006,nefm-04-002 | cmdty | fwd | exact
n: Commodity forward with financing, storage and insurance
n.tr: Finansman, depolama ve sigortalı emtia forward'ı
f: F(S_t, t) = e^{r(T-t)}S_t + (T-t)\,c, \qquad F_t \approx S_t(1 + r\Delta) + (c + s)\Delta
v: c, s :: storage and insurance costs per year (money amounts) :: yıllık depolama ve sigorta maliyetleri (tutar olarak)
v: \Delta :: time to delivery in years :: teslime süre (yıl)
w: The no-arbitrage forward of a storable commodity: spot financed to delivery plus the cost of carrying it; at expiry F equals spot.
w.tr: Depolanabilir bir emtianın arbitrajsız forward'ı: teslime kadar finanse edilen spot artı taşıma maliyeti; vadede F spota eşittir.
u: Pricing gold and other storable commodity forwards; spotting cash-and-carry opportunities.
u.tr: Altın ve diğer depolanabilir emtia forward'larını fiyatlamak; cash-and-carry fırsatlarını yakalamak.
i: Buy now with borrowed money, store and insure it, deliver at T: the forward must cover exactly those costs.
i.tr: Şimdi borçla al, depola ve sigortala, T'de teslim et: forward tam olarak bu maliyetleri karşılamalı.
h: Grow spot at the financing rate for the period | Add storage and insurance for the period | Compare with the quoted forward
h.tr: Spotu dönem için finansman faiziyle büyüt | Dönemin depolama ve sigortasını ekle | Kote edilen forward'la karşılaştır
e: [book] Spot 1470, 3 months at 5% (factor 1.0125), carrying cost 250 a year: \(F^* = 1470 \times 1.0125 + 250 \times 0.25 = 1550.875\).
e.tr: [book] Spot 1470, %5'ten 3 ay (çarpan 1,0125), yıllık taşıma maliyeti 250: \(F^* = 1470 \times 1,0125 + 250 \times 0,25 = 1550,875\).
r: Illustrative: a jeweller hedging gold purchases checks whether the forward premium over spot is just financing plus vault costs, or more.
r.tr: Örnek (temsili): altın alımlarını hedge eden bir kuyumcu, forward'ın spot üzerindeki priminin yalnızca finansman artı kasa maliyeti mi, yoksa fazlası mı olduğunu kontrol eder.
also: bou | 17 | 275–276 | bou-17-015
calc: S=1470 "Spot|Spot"; r=5 "Rate %|Faiz %"; D=0.25 "Years|Yıl"; c=250 "Storage + insurance per year|Yıllık depolama + sigorta" => "Forward (simple)|Forward (basit)" = S*(1+r/100*D)+c*D ; "Forward (continuous financing)|Forward (sürekli finansman)" = exp(r/100*D)*S+D*c

@ nefm-statecall | nefm | 2 | 17–42 | nefm-02-003,nefm-02-004,nefm-02-007,nefm-02-009,nefm-02-012 | quant | price | exact
n: Two-state pricing: state prices ψ and risk-adjusted probabilities
n.tr: İki durumlu fiyatlama: durum fiyatları ψ ve risk ayarlı olasılıklar
f: \begin{bmatrix} 1 \\ S_t \\ C_t \end{bmatrix} = \begin{bmatrix} 1+r & 1+r \\ S_1 & S_2 \\ C_1 & C_2 \end{bmatrix}\begin{bmatrix}\psi_1 \\ \psi_2\end{bmatrix}, \qquad \tilde P_i = (1+r)\psi_i
w: With two states, two traded assets fix the two state prices; any third asset (an option) must then have a consistent price or there is an arbitrage.
w.tr: İki durumla, işlem gören iki varlık iki durum fiyatını belirler; üçüncü herhangi bir varlığın (bir opsiyon) fiyatı tutarlı olmalıdır, yoksa arbitraj vardır.
u: The arbitrage theorem as a pricing tool; the logic behind every binomial tree.
u.tr: Arbitraj teoremini fiyatlama aracı olarak kullanmak; her binom ağacının arkasındaki mantık.
i: Solve the bond and stock equations for ψ; price the option with the same ψ. If an observed option price breaks the system, no positive ψ exists — free money.
i.tr: Tahvil ve hisse denklemlerini ψ için çöz; opsiyonu aynı ψ ile fiyatla. Gözlenen bir opsiyon fiyatı sistemi bozuyorsa pozitif ψ yoktur — bedava para.
h: Write the payoff matrix | Solve the first two rows for ψ | Option price = Σ payoff × ψ; risk-adjusted probabilities = (1+r)ψ
h.tr: Ödeme matrisini yaz | İlk iki satırı ψ için çöz | Opsiyon fiyatı = Σ ödeme × ψ; risk ayarlı olasılıklar = (1+r)ψ
e: [book] S = 100 → 100 or 150, K = 100, r = 10%: \(\psi_1 = 0.7273\), \(\psi_2 = 0.1818\), C = 9.09 (a quoted 25 would be an arbitrage). Exercise: 280 → 320/260, r = 5%, 3 months: \(p^* = 0.39167\), C = 15.47.
e.tr: [book] S = 100 → 100 ya da 150, K = 100, r = %10: \(\psi_1 = 0,7273\), \(\psi_2 = 0,1818\), C = 9,09 (kote edilen 25 arbitraj olurdu). Egzersiz: 280 → 320/260, r = %5, 3 ay: \(p^* = 0,39167\), C = 15,47.
r: Illustrative: a quick sanity check of a broker's option quote on an event with two clear outcomes (approval or rejection).
r.tr: Örnek (temsili): iki net sonucu olan bir olay (onay ya da ret) üzerindeki opsiyon kotasyonunun hızlı kontrolü.
also: pfe | 11 | 319–330 | c11-007,c11-013,c11-015
calc: S=100 "Spot|Spot"; Su=150 "Up state|Yukarı durum"; Sd=100 "Down state|Aşağı durum"; K=100 "Strike|Strike"; r=10 "Period rate %|Dönem faizi %" => "ψ up|ψ yukarı" pu = (S-Sd/(1+r/100))/(Su-Sd) ; "ψ down|ψ aşağı" pd = 1/(1+r/100)-pu ; "Call|Call" = pu*max(Su-K,0)+pd*max(Sd-K,0) ; "Risk-adjusted P(up)|Risk ayarlı P(yukarı)" = (1+r/100)*pu

@ nefm-ito | nefm | 10 | 230–251 | nefm-10-002,nefm-10-004,nefm-10-005,nefm-10-006,nefm-10-007 | quant | model | exact
n: Itô's lemma and the integral ∫W dW
n.tr: Itô lemması ve ∫W dW integrali
f: dF = \left(F_t + F_s a + \tfrac12F_{ss}\sigma^2\right)dt + F_s\sigma\,dW_t, \qquad \int_0^T W_t\,dW_t = \tfrac12W_T^2 - \tfrac12T, \qquad (dW_t)^2 = dt
v: a, \sigma :: drift and diffusion of \(dS = a\,dt + \sigma\,dW\) :: \(dS = a\,dt + \sigma\,dW\)'nin drift ve difüzyonu
w: The stochastic chain rule: the second-order term survives because \((dW)^2\) behaves like dt; that is why \(\int W\,dW\) has an extra \(-\tfrac12T\).
w.tr: Stokastik zincir kuralı: ikinci dereceden terim yaşar çünkü \((dW)^2\) dt gibi davranır; \(\int W\,dW\)'de fazladan \(-\tfrac12T\) olmasının sebebi budur.
u: Moving from the underlying's SDE to the derivative's SDE; deriving every pricing PDE; evaluating stochastic integrals.
u.tr: Dayanağın SDE'sinden türevin SDE'sine geçmek; her fiyatlama denklemini türetmek; stokastik integralleri hesaplamak.
i: Terms of order \(h^2\) or \(h\,\Delta W\) vanish; \(\Delta W^2\) is of order h and its randomness averages out in mean square. Convexity (\(F_{ss}\)) times variance becomes a drift.
i.tr: \(h^2\) ya da \(h\,\Delta W\) mertebesindeki terimler kaybolur; \(\Delta W^2\) h mertebesindedir ve rastgeleliği ortalama karesel anlamda söner. Konveksite (\(F_{ss}\)) çarpı varyans bir drift olur.
h: Write the SDE of the underlying | Take \(F_t, F_s, F_{ss}\) | Plug into the formula; check with known cases (e.g. \(F = W^2\) gives \(dF = 2W\,dW + dt\))
h.tr: Dayanağın SDE'sini yaz | \(F_t, F_s, F_{ss}\)'yi al | Formüle yerleştir; bilinen durumlarla kontrol et (ör. \(F = W^2\), \(dF = 2W\,dW + dt\) verir)
e: Illustrative: \(F = \ln S\), \(dS = \mu S\,dt + \sigma S\,dW\) → \(d\ln S = (\mu - \tfrac12\sigma^2)dt + \sigma\,dW\): with μ = 10%, σ = 30%, the median growth is 5.5% a year, not 10%.
e.tr: Örnek: \(F = \ln S\), \(dS = \mu S\,dt + \sigma S\,dW\) → \(d\ln S = (\mu - \tfrac12\sigma^2)dt + \sigma\,dW\): μ = %10, σ = %30 ile medyan büyüme yılda %10 değil %5,5'tir.
r: Illustrative: why a leveraged or high-vol product "decays": the \(-\tfrac12\sigma^2\) term from Itô is the same volatility drag.
r.tr: Örnek (temsili): kaldıraçlı ya da yüksek vol'lü bir ürünün neden "eridiği": Itô'dan gelen \(-\tfrac12\sigma^2\) terimi aynı volatilite sürüklenmesidir.
also: tal | 30 | 459–464 | tal-30-001,tal-30-002
calc: mu=10 "Drift μ %|Drift μ %"; s=30 "Vol σ %|Vol σ %" => "Median (log) growth rate %|Medyan (log) büyüme oranı %" = mu-0.5*s^2/100

@ nefm-gbm | nefm | 15 | 346–353 | nefm-15-002,nefm-15-003,nefm-15-004,nefm-15-005,nefm-07-007 | quant | model | exact
n: Geometric Brownian motion: moments, MGF and percentiles
n.tr: Geometrik Brown hareketi: momentler, moment çıkaran fonksiyon ve yüzdelikler
f: S_t = S_0e^{Y_t},\ Y_t \sim N(\mu t, \sigma^2 t), \qquad E[e^{\lambda Y_t}] = e^{\lambda\mu t + \frac12\sigma^2\lambda^2 t}, \qquad E[S_t] = S_0e^{\mu t + \frac12\sigma^2 t}
v: \mu, \sigma :: drift and vol of the log price :: log fiyatın drift'i ve vol'ü
w: The lognormal model's mean, median and quantiles follow from the normal moment-generating function; under the martingale measure \(\mu = r - \tfrac12\sigma^2\) so that \(e^{-rt}S_t\) is a martingale.
w.tr: Lognormal modelin ortalaması, medyanı ve yüzdelikleri normal moment çıkaran fonksiyondan çıkar; martingale ölçüsü altında \(\mu = r - \tfrac12\sigma^2\) olur ki \(e^{-rt}S_t\) martingale olsun.
u: Scenario ranges for a price; deriving Black–Scholes by expectation; simulation.
u.tr: Bir fiyat için senaryo aralıkları; Black–Scholes'u beklenen değerle türetmek; simülasyon.
i: The mean exceeds the median by \(e^{\frac12\sigma^2t}\): a few huge outcomes pull the average up.
i.tr: Ortalama medyanı \(e^{\frac12\sigma^2t}\) kadar aşar: birkaç devasa sonuç ortalamayı yukarı çeker.
h: Set log drift and vol | Median = \(S_0e^{\mu t}\); mean adds \(\tfrac12\sigma^2t\) | Percentile = \(S_0e^{\mu t + \sigma\sqrt{t}z_p}\)
h.tr: Log drift ve vol'ü belirle | Medyan = \(S_0e^{\mu t}\); ortalama \(\tfrac12\sigma^2t\) ekler | Yüzdelik = \(S_0e^{\mu t + \sigma\sqrt{t}z_p}\)
e: [book] Exercise: \(\mu = 0.01\), quarterly steps → \(\log(S_t/S_{t-\Delta}) \sim N(\mu\Delta, \sigma^2\Delta)\); annualised quarterly returns are \(N(0.01, 0.09)\) when \(\sigma^2 = 0.0225\).
e.tr: [book] Egzersiz: \(\mu = 0,01\), çeyreklik adımlar → \(\log(S_t/S_{t-\Delta}) \sim N(\mu\Delta, \sigma^2\Delta)\); \(\sigma^2 = 0,0225\) iken yıllıklandırılmış çeyreklik getiriler \(N(0,01, 0,09)\).
r: Illustrative: a stock at 100 with 40% vol and zero log drift has a 1-year median of 100 but a mean of 108.3, and a 5th percentile near 51.8.
r.tr: Örnek (temsili): log drift'i sıfır ve vol'ü %40 olan 100'lük bir hissenin 1 yıllık medyanı 100, ortalaması 108,3 ve %5'lik yüzdeliği 51,8 civarıdır.
calc: S=100 "Spot|Spot"; m=0 "Log drift μ %|Log drift μ %"; s=40 "Vol %|Vol %"; t=1 "Years|Yıl"; p=5 "Percentile %|Yüzdelik %" => "Median|Medyan" = S*exp(m/100*t) ; "Mean|Ortalama" = S*exp(m/100*t+0.5*(s/100)^2*t) ; "Percentile price|Yüzdelik fiyat" = S*exp(m/100*t+s/100*sqrt(t)*Ninv(p/100))

@ nefm-poisson | nefm | 8 | 178–203 | nefm-05-007,nefm-08-003,nefm-08-006,nefm-08-009 | quant | risk | exact
n: Poisson jumps: rare events and the compensated martingale
n.tr: Poisson sıçramaları: nadir olaylar ve telafi edilmiş martingale
f: P(dN_t = 1) = \lambda\,dt, \qquad M_t = N_t - \lambda t,\ E[M_t^2] = \lambda t, \qquad P(N_T = k) = \frac{(\lambda T)^k e^{-\lambda T}}{k!}
v: \lambda :: jump intensity (expected jumps per year) :: sıçrama yoğunluğu (yılda beklenen sıçrama)
w: The building block for rare, large events: the size is fixed and the probability scales with dt — the opposite of the Wiener process.
w.tr: Nadir ve büyük olayların yapı taşı: büyüklük sabittir ve olasılık dt ile ölçeklenir — Wiener sürecinin tersi.
u: Modelling crashes, defaults and jumps; jump-diffusion option pricing.
u.tr: Çöküşleri, temerrütleri ve sıçramaları modellemek; sıçramalı difüzyon opsiyon fiyatlaması.
i: Normal tails shrink as h → 0, so a Wiener process cannot produce big moves in small intervals. Subtracting the expected count makes the jump process a martingale.
i.tr: Normal kuyruklar h → 0 iken küçülür; bu yüzden Wiener süreci küçük aralıklarda büyük hareket üretemez. Beklenen sayıyı çıkarmak sıçrama sürecini martingale yapar.
h: Pick λ | Probability of k jumps over T from the Poisson formula | For pricing, add a compensated jump term to the SDE
h.tr: λ'yı seç | T boyunca k sıçrama olasılığını Poisson formülünden al | Fiyatlama için SDE'ye telafi edilmiş bir sıçrama terimi ekle
e: [book] The binomial with \(p = \lambda/n\) converges to the Poisson: \((1 - \lambda/n)^n \to e^{-\lambda}\).
e.tr: [book] \(p = \lambda/n\) olan binom Poisson'a yakınsar: \((1 - \lambda/n)^n \to e^{-\lambda}\).
r: Illustrative: with one "crash day" expected every 4 years (λ = 0.25), the chance of at least one in a 1-year option's life is about 22%.
r.tr: Örnek (temsili): her 4 yılda bir "çöküş günü" beklenirse (λ = 0,25), 1 yıllık bir opsiyonun ömründe en az bir tane görme olasılığı yaklaşık %22'dir.
calc: L=0.25 "Intensity λ per year|Yıllık yoğunluk λ"; T=1 "Years|Yıl"; k=0 "Number of jumps k|Sıçrama sayısı k" => "P(exactly k)|P(tam k)" = exp(k*ln(L*T)-L*T-lgamma(k+1)) ; "P(at least one)|P(en az bir)" = 1-exp(-L*T)

@ nefm-girsanov | nefm | 14 | 316–342 | nefm-14-003,nefm-14-005,nefm-14-007,nefm-14-008,nefm-14-009,nefm-14-010 | quant | model | exact
n: Change of measure: Radon–Nikodym and Girsanov
n.tr: Ölçü değişimi: Radon–Nikodym ve Girsanov
f: \xi(z) = e^{\mu z - \frac12\mu^2} \;\Rightarrow\; d\tilde P = \xi\,dP \text{ shifts } N(0,1) \text{ to } N(\mu,1), \qquad \xi_t = e^{\int_0^t X_u dW_u - \frac12\int_0^t X_u^2du}, \qquad \tilde W_t = W_t - \int_0^t X_u du
v: X_t :: market price of risk, e.g. \((\mu - r)/\sigma\) :: riskin piyasa fiyatı, ör. \((\mu - r)/\sigma\)
w: Re-weighting probabilities moves the mean without changing the variance; Girsanov does this for whole paths, turning a risky drift into the risk-free one.
w.tr: Olasılıkları yeniden ağırlıklandırmak varyansı değiştirmeden ortalamayı kaydırır; Girsanov bunu tüm yollar için yapar ve riskli drift'i risksiz olana çevirir.
u: Pricing by expectation under the risk-neutral (or forward, or swap) measure; understanding why the real drift does not enter option prices.
u.tr: Risk-nötr (ya da forward, swap) ölçü altında beklenen değerle fiyatlamak; gerçek drift'in neden opsiyon fiyatlarına girmediğini anlamak.
i: Expected return = r + risk premium. Instead of discounting at r + premium, change the probabilities so the asset earns r on average and discount at r.
i.tr: Beklenen getiri = r + risk primi. r + primle iskonto etmek yerine olasılıkları değiştir ki varlık ortalamada r kazansın ve r ile iskonto et.
h: Identify the market price of risk | Build ξ | Under \(\tilde P\), replace μ by r in the SDE and price as a discounted expectation
h.tr: Riskin piyasa fiyatını belirle | ξ'yi kur | \(\tilde P\) altında SDE'de μ'yü r ile değiştir ve iskontolu beklenen değer olarak fiyatla
e: Illustrative: μ = 12%, r = 4%, σ = 20% → market price of risk 0.4; under \(\tilde P\) the Brownian motion is shifted by \(-0.4t\).
e.tr: Örnek: μ = %12, r = %4, σ = %20 → riskin piyasa fiyatı 0,4; \(\tilde P\) altında Brown hareketi \(-0,4t\) kadar kayar.
r: Illustrative: two analysts disagree on a stock's expected return but agree on its option price — the change of measure explains why.
r.tr: Örnek (temsili): iki analist bir hissenin beklenen getirisinde anlaşamaz ama opsiyon fiyatında anlaşır — ölçü değişimi bunun nedenini açıklar.
calc: mu=12 "Real drift μ %|Gerçek drift μ %"; r=4 "Risk-free %|Risksiz %"; s=20 "Vol %|Vol %" => "Market price of risk|Riskin piyasa fiyatı" = (mu-r)/s

@ nefm-bondmpr | nefm | 20 | 455–464 | nefm-20-002,nefm-20-003,nefm-20-004 | rates | arb | exact
n: One market price of risk for all bonds; Vasicek long yield
n.tr: Tüm tahviller için tek risk piyasa fiyatı; Vasicek uzun vade getirisi
f: \frac{\mu_1 - r}{\sigma_1} = \frac{\mu_2 - r}{\sigma_2} = \lambda, \qquad \theta_1 = \frac{\sigma_2}{B^1(\sigma_2 - \sigma_1)},\ \theta_2 = \frac{\sigma_1}{B^2(\sigma_2 - \sigma_1)}, \qquad R_\infty = \kappa - \frac{b\lambda}{\alpha} - \frac{b^2}{2\alpha^2}
v: \lambda :: market price of interest-rate risk :: faiz riskinin piyasa fiyatı
v: \alpha, \kappa, b :: Vasicek speed, level and absolute vol of the short rate :: Vasicek hız, seviye ve kısa faizin mutlak vol'ü
w: Two bonds driven by the same shock can be combined into a riskless portfolio, so every bond must offer the same excess return per unit of risk. In Vasicek this pins the long-end yield.
w.tr: Aynı şokla hareket eden iki tahvil risksiz bir portföyde birleştirilebilir; bu yüzden her tahvil risk birimi başına aynı fazla getiriyi sunmalıdır. Vasicek'te bu uzun vade getirisini sabitler.
u: Deriving the bond PDE; understanding term premia; calibrating short-rate models.
u.tr: Tahvil denklemini türetmek; vade primlerini anlamak; kısa faiz modellerini kalibre etmek.
i: The weights kill the \(dW\) term; a riskless portfolio must earn r, which forces a common λ. Long yields sit below κ by a convexity term and are shifted by the risk premium.
i.tr: Ağırlıklar \(dW\) terimini yok eder; risksiz portföy r kazanmalıdır, bu da ortak bir λ zorunlu kılar. Uzun getiriler κ'nın konveksite terimi kadar altında durur ve risk primiyle kayar.
h: Estimate α, κ, b and λ | Long yield = κ − bλ/α − b²/(2α²) | Yields at all maturities from the closed form B = A e^{−Cr}
h.tr: α, κ, b ve λ'yı tahmin et | Uzun getiri = κ − bλ/α − b²/(2α²) | Tüm vadelerdeki getiriler kapalı form B = A e^{−Cr}'den
e: [book] Figure (Vasicek, α = 0.25, κ = 0.05, b = 0.015, λ = −0.10): long yield R ≈ 5.42%; 10-year yields 8.97% (r = 15%), 5.30% (r = 5%), 3.64% (r = 0.5%).
e.tr: [book] Şekil (Vasicek, α = 0,25, κ = 0,05, b = 0,015, λ = −0,10): uzun getiri R ≈ %5,42; 10 yıllık getiriler %8,97 (r = %15), %5,30 (r = %5), %3,64 (r = %0,5).
r: Illustrative: with a steeply inverted TL curve, the model says long yields converge toward κ adjusted for risk premium and convexity, whatever today's policy rate.
r.tr: Örnek (temsili): sert ters bir TL eğrisinde model, bugünkü politika faizi ne olursa olsun uzun getirilerin risk primi ve konveksiteyle düzeltilmiş κ'ya yakınsadığını söyler.
also: pfe | 9 | 260–261 | c09-012
calc: a=0.25 "α|α"; k=5 "κ %|κ %"; b=1.5 "b % (absolute)|b % (mutlak)"; L=-0.1 "λ|λ" => "Long-run yield R∞ %|Uzun dönem getiri R∞ %" = k-b*L/a-(b/100)^2/(2*a^2)*100

@ nefm-fwdcurve | nefm | 18 | 408–422 | nefm-18-002,nefm-18-005,nefm-19-005,nefm-19-006 | rates | conv | exact
n: Yields, forward rates and bond prices (continuous) — HJM starting point
n.tr: Getiriler, forward faizler ve tahvil fiyatları (sürekli) — HJM başlangıç noktası
f: B(t,T) = e^{-R(t,T)(T-t)} = e^{-\int_t^T F(t,s)ds}, \qquad F(t,T) = -\frac{\partial \ln B(t,T)}{\partial T}, \qquad 1 + F(t,T,U) = \frac{B(t,T)}{B(t,U)}
w: Three equivalent descriptions of one curve: discount bonds, continuously compounded yields and instantaneous forwards. The yield is the average of forwards out to T.
w.tr: Tek bir eğrinin üç eşdeğer tanımı: iskontolu tahviller, sürekli bileşik getiriler ve anlık forward'lar. Getiri, T'ye kadarki forward'ların ortalamasıdır.
u: Building and interpolating curves; HJM modelling, where forwards are the state variables.
u.tr: Eğri kurmak ve enterpolasyon; forward'ların durum değişkeni olduğu HJM modellemesi.
i: Moving along the curve (dT) is a static comparison; the curve shifting (dt) is the random part. Under the risk-neutral measure forwards are biased predictors of future spot rates.
i.tr: Eğri boyunca hareket (dT) statik bir karşılaştırmadır; eğrinin kayması (dt) rastgele kısımdır. Risk-nötr ölçü altında forward'lar gelecekteki spot faizlerin yanlı tahmin edicileridir.
h: From two bond prices get the forward | From yields, forward ≈ (R₂T₂ − R₁T₁)/(T₂ − T₁) | Check that yields are averages of forwards
h.tr: İki tahvil fiyatından forward'ı al | Getirilerden, forward ≈ (R₂T₂ − R₁T₁)/(T₂ − T₁) | Getirilerin forward'ların ortalaması olduğunu kontrol et
e: Illustrative: 1-year yield 4%, 2-year yield 5% (continuous) → 1y1y forward \((0.05 \times 2 - 0.04)/1 = 6\%\).
e.tr: Örnek: 1 yıllık getiri %4, 2 yıllık %5 (sürekli) → 1y1y forward \((0,05 \times 2 - 0,04)/1 = \%6\).
r: Illustrative: a TL curve with 1-year at 40% and 2-year at 32% implies a 1y1y forward near 24% — the market's priced path of easing.
r.tr: Örnek (temsili): 1 yıllığı %40, 2 yıllığı %32 olan bir TL eğrisi 1y1y forward'ı %24 civarında ima eder — piyasanın fiyatladığı gevşeme patikası.
also: pfe | 4 | 88 | c04-007
calc: R1=4 "Yield to T1 % (cont.)|T1'e getiri % (sürekli)"; T1=1 "T1|T1"; R2=5 "Yield to T2 % (cont.)|T2'ye getiri % (sürekli)"; T2=2 "T2|T2" => "Forward T1→T2 % (cont.)|T1→T2 forward % (sürekli)" = (R2*T2-R1*T1)/(T2-T1) ; "B(0,T2)|B(0,T2)" = exp(-R2/100*T2)

@ nefm-caplet | nefm | 16 | 372–374 | nefm-16-004 | rates | price | exact
n: A caplet is a put on a discount bond
n.tr: Caplet, iskontolu bir tahvil üzerine put'tur
f: N\max[\delta(L_{t_i} - R_{cap}), 0] \text{ at } t_{i+1} \;\equiv\; \text{put at } t_i \text{ on } B(t_i, t_{i+1}) \text{ with strike } \frac{100}{1 + R_{cap}\delta}
w: Protection against high rates is the same as protection against low bond prices: a caplet equals a put on the zero-coupon bond covering the caplet period.
w.tr: Yüksek faize karşı koruma, düşük tahvil fiyatına karşı korumayla aynıdır: caplet, caplet dönemini kapsayan sıfır kuponlu tahvil üzerine bir put'a eşittir.
u: Pricing caps and floors with bond-option models; hedging cap books with bond options.
u.tr: Cap ve floor'ları tahvil opsiyonu modelleriyle fiyatlamak; cap kitaplarını tahvil opsiyonlarıyla hedge etmek.
i: Rates up ⇔ bond down. Paying at \(t_i\) the discounted difference \(\frac{100}{1+R\delta} - \frac{100}{1+L\delta}\) is the same as paying the rate difference at \(t_{i+1}\).
i.tr: Faiz yukarı ⇔ tahvil aşağı. \(t_i\)'de iskontolu farkı \(\frac{100}{1+R\delta} - \frac{100}{1+L\delta}\) ödemek, \(t_{i+1}\)'de faiz farkını ödemekle aynıdır.
h: Convert the cap rate to a bond strike 100/(1 + Rδ) | Price a put on the zero for that period | Scale by notional/100 and by (1 + Rδ)
h.tr: Cap faizini tahvil strike'ına çevir 100/(1 + Rδ) | O dönem için sıfır kupon üzerine put fiyatla | Nominal/100 ve (1 + Rδ) ile ölçekle
e: Illustrative: cap 6.75%, δ = 0.25 → bond strike \(100/1.016875 = 98.34\); if Libor fixes at 8%, the bond is \(100/1.02 = 98.04\) and the put pays 0.30 per 100 at \(t_i\).
e.tr: Örnek: cap %6,75, δ = 0,25 → tahvil strike'ı \(100/1,016875 = 98,34\); Libor %8'den belirlenirse tahvil \(100/1,02 = 98,04\) olur ve put \(t_i\)'de 100 başına 0,30 öder.
r: Illustrative: a bank hedging caps sold to floating-rate borrowers can use options on short-dated bills instead of caplets.
r.tr: Örnek (temsili): değişken faizli borçlulara sattığı cap'leri hedge eden bir banka, caplet'ler yerine kısa vadeli bono opsiyonları kullanabilir.
calc: R=6.75 "Cap rate %|Cap faizi %"; L=8 "Libor fixing %|Libor fixing %"; d=0.25 "Accrual δ|Tahakkuk δ" => "Bond strike|Tahvil strike'ı" = 100/(1+R/100*d) ; "Put payoff at t_i (per 100)|t_i'de put ödemesi (100 başına)" = max(100/(1+R/100*d)-100/(1+L/100*d),0) ; "Caplet payoff at t_{i+1} (per 100)|t_{i+1}'de caplet ödemesi (100 başına)" = 100*max(d*(L-R)/100,0)

@ nefm-fdm | nefm | 13 | 306–309 | nefm-13-007,nefm-04-004 | quant | price | exact
n: Finite differences: numerical Greeks and PDE grids
n.tr: Sonlu farklar: sayısal Greek'ler ve kısmi diferansiyel denklem ızgaraları
f: F_s \approx \frac{F_{i+1,j} - F_{i-1,j}}{2\Delta S}, \qquad F_{ss} \approx \frac{F_{i+1,j} - 2F_{i,j} + F_{i-1,j}}{\Delta S^2}, \qquad F_t \approx \frac{F_{i,j+1} - F_{i,j}}{\Delta t}
v: F_{ij} :: value at price \(S_i\) and time \(t_j\) on the grid :: ızgarada \(S_i\) fiyatı ve \(t_j\) zamanındaki değer
w: Replace derivatives by differences on a price–time grid, then solve the pricing PDE backward from the payoff.
w.tr: Türevleri fiyat–zaman ızgarasında farklarla değiştir, sonra fiyatlama denklemini ödemeden geriye doğru çöz.
u: Pricing without a closed form (American, barrier); computing delta and gamma from any pricer by bumping.
u.tr: Kapalı form yokken fiyatlamak (Amerikan, bariyer); herhangi bir pricer'dan dürterek delta ve gamma hesaplamak.
i: The PDE is assumed to hold for small but finite steps; grid size is chosen by trial and error between accuracy and stability.
i.tr: Denklemin küçük ama sonlu adımlarda geçerli olduğu varsayılır; ızgara boyutu doğruluk ile kararlılık arasında deneme yanılmayla seçilir.
h: Choose ΔS, Δt, S range and boundary conditions | Fill the grid backward from expiry | Read value, delta and gamma from neighbouring nodes
h.tr: ΔS, Δt, S aralığını ve sınır koşullarını seç | Izgarayı vadeden geriye doldur | Değeri, delta'yı ve gamma'yı komşu düğümlerden oku
e: Illustrative: prices 4.51, 5.00, 5.53 at spots 99, 100, 101 → delta ≈ \((5.53 - 4.51)/2 = 0.51\), gamma ≈ \((5.53 - 10.00 + 4.51)/1 = 0.04\).
e.tr: Örnek: 99, 100, 101 spotlarında fiyatlar 4,51, 5,00, 5,53 → delta ≈ \((5,53 - 4,51)/2 = 0,51\), gamma ≈ \((5,53 - 10,00 + 4,51)/1 = 0,04\).
r: Illustrative: a risk system revalues every exotic at spot ±1% to report delta and gamma — central differences are the standard.
r.tr: Örnek (temsili): bir risk sistemi her egzotiği spot ±%1'de yeniden değerleyip delta ve gamma raporlar — merkezi farklar standarttır.
also: tal | 7 | 118–119 | tal-07-009
calc: fd=4.51 "Value at S − ΔS|S − ΔS'de değer"; f0=5 "Value at S|S'de değer"; fu=5.53 "Value at S + ΔS|S + ΔS'de değer"; h=1 "ΔS|ΔS" => "Delta ≈|Delta ≈" = (fu-fd)/(2*h) ; "Gamma ≈|Gamma ≈" = (fu-2*f0+fd)/h^2

@ nefm-feynmankac | nefm | 21 | 467–487 | nefm-21-002,nefm-21-003,nefm-21-005,nefm-21-006 | quant | model | exact
n: Feynman–Kac: conditional expectations ↔ PDEs
n.tr: Feynman–Kac: koşullu beklenen değerler ↔ kısmi diferansiyel denklemler
f: F(x_t) = E_t\left[\int_t^\infty e^{-\beta s}g(x_s)ds\right] \;\Longleftrightarrow\; \tfrac12\sigma^2F_{xx} + \mu F_x - \beta F + g = 0, \qquad B(t,T) = E_t^{\tilde P}\left[e^{-\int_t^T r_s ds}\right] \Longleftrightarrow \text{bond PDE}
w: The two pricing routes of the book — expectation under a measure and PDE — give the same price for Markov processes; Feynman–Kac is the bridge.
w.tr: Kitabın iki fiyatlama yolu — bir ölçü altında beklenen değer ve kısmi diferansiyel denklem — Markov süreçleri için aynı fiyatı verir; Feynman–Kac köprüdür.
u: Choosing the convenient method: simulate the expectation (Monte Carlo) or solve the PDE (finite differences).
u.tr: Uygun yöntemi seçmek: beklenen değeri simüle et (Monte Carlo) ya da denklemi çöz (sonlu farklar).
i: Split the integral at a small Δ, apply Itô to the future value, and let Δ → 0: the expectation satisfies a PDE whose coefficients are the drift and variance of x.
i.tr: İntegrali küçük bir Δ'da böl, gelecek değere Itô uygula ve Δ → 0'a götür: beklenen değer, katsayıları x'in drift ve varyansı olan bir denklemi sağlar.
h: Write the price as a discounted expectation | Read off drift (risk-neutral) and variance | Write the PDE with the same terminal payoff
h.tr: Fiyatı iskontolu bir beklenen değer olarak yaz | Drift'i (risk-nötr) ve varyansı oku | Aynı vade ödemesiyle denklemi yaz
e: Illustrative: for a perpetual flow g = 1 discounted at β = 5%, the PDE gives F = 1/β = 20, matching the integral directly.
e.tr: Örnek: β = %5 ile iskontolanan sürekli akış g = 1 için denklem F = 1/β = 20 verir, integralle doğrudan örtüşür.
r: Illustrative: a quant prices the same barrier both by Monte Carlo and by a PDE grid — agreement is the Feynman–Kac check.
r.tr: Örnek (temsili): bir quant aynı bariyeri hem Monte Carlo hem kısmi diferansiyel denklem ızgarasıyla fiyatlar — tutarlılık Feynman–Kac kontrolüdür.
x: Requires Markov processes and technical conditions; the drift used is the risk-adjusted one.
x.tr: Markov süreçleri ve teknik koşullar gerektirir; kullanılan drift risk ayarlı olandır.

@ nefm-stopping | nefm | 22 | 489–507 | nefm-22-001,nefm-22-002,nefm-22-003,nefm-22-004,nefm-22-007 | quant | price | exact
n: Optimal stopping and American exercise (concave envelope)
n.tr: Optimal durma ve Amerikan kullanım (içbükey zarf)
f: V(a) = \max\left[F(a),\ \tfrac12V(a^-) + \tfrac12V(a^+)\right], \qquad \tau^* = \min\{t : V(S_t) = F(S_t)\}
v: F :: payoff from stopping (exercise) now :: şimdi durmanın (kullanmanın) ödemesi
v: V :: value of the optimally managed position :: en iyi yönetilen pozisyonun değeri
w: The value of an option with an exercise decision is the smallest concave function above the payoff (in the symmetric random-walk example); stop where the payoff touches it.
w.tr: Kullanım kararı içeren bir opsiyonun değeri, ödemenin üstündeki en küçük içbükey fonksiyondur (simetrik rastgele yürüyüş örneğinde); ödemenin ona değdiği yerde dur.
u: American options, callable bonds, any "when to act" problem; backward induction on trees.
u.tr: Amerikan opsiyonlar, geri çağrılabilir tahviller, her "ne zaman harekete geçmeli" problemi; ağaçlarda geriye doğru tümevarım.
i: At each node compare stopping now with the expected value of waiting; the decision uses only current information (a stopping time).
i.tr: Her düğümde şimdi durmayı beklemenin beklenen değeriyle karşılaştır; karar yalnızca güncel bilgiyi kullanır (bir durma zamanı).
h: Build the tree | At expiry value = payoff | Roll back: value = max(payoff, discounted expected continuation) | Exercise where they are equal
h.tr: Ağacı kur | Vadede değer = ödeme | Geriye sar: değer = max(ödeme, iskontolu beklenen devam değeri) | Eşit oldukları yerde kullan
e: [book] Payoffs 0, 1, 3, 2, 8, 4, 5, 10, 3, 4, 0 on eleven states: stop at a1, a5, a7, a9, a10; at the starting state the value is 8.667 against an immediate payoff of 4 — continue.
e.tr: [book] On bir durumda ödemeler 0, 1, 3, 2, 8, 4, 5, 10, 3, 4, 0: a1, a5, a7, a9, a10'da dur; başlangıç durumunda değer 8,667, anında ödeme 4 — devam et.
r: Illustrative: deciding when to call a callable TL bond is the issuer's optimal stopping problem — the call is exercised when continuing is worth no more than redeeming.
r.tr: Örnek (temsili): geri çağrılabilir bir TL tahvilinin ne zaman çağrılacağına karar vermek ihraççının optimal durma problemidir — devam etmek itfadan değerli değilse çağrılır.
calc: Fl=8 "Left neighbour value V(a−)|Sol komşu değeri V(a−)"; Fr=9.333 "Right neighbour value V(a+)|Sağ komşu değeri V(a+)"; F=4 "Payoff now F(a)|Şimdiki ödeme F(a)" => "Continuation value|Devam değeri" c = 0.5*Fl+0.5*Fr ; "Value V(a)|Değer V(a)" = max(F,c)
