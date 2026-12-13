# Euan Sinclair — Option Trading (2010). Source: the book's own text via the Delta Deck cards in each header.

@ sot-forward | sot | 3 | 22–24 | sot-03-003,sot-03-004,sot-03-005,sot-03-006 | eq | fwd | exact
n: Forward price of a stock (with dividends)
n.tr: Hisse forward fiyatı (temettülü)
f: F = (S - PVD)\,e^{rT}
v: S :: spot price :: spot fiyat
v: PVD :: present value of dividends paid before T :: T'den önce ödenecek temettülerin bugünkü değeri
v: r :: continuously compounded rate :: sürekli bileşik faiz
w: The no-arbitrage price for delivering the stock at T: spot minus the dividends you will not receive, financed at the rate.
w.tr: Hisseyi T'de teslim etmenin arbitrajsız fiyatı: alamayacağın temettüler düşülmüş spot, faizle finanse edilmiş.
u: Pricing single-stock and index futures and forwards; the forward is also the correct delta hedge and the centre of ATM-forward options.
u.tr: Tek hisse ve endeks vadeli/forward fiyatlamak; forward aynı zamanda doğru delta hedge'i ve ATM-forward opsiyonların merkezidir.
i: Buy the stock today with borrowed money and hold it: at T you owe \(Se^{rT}\) but you have collected the dividends. Any other forward price lets someone lock in a riskless profit.
i.tr: Hisseyi bugün borçla al ve tut: T'de \(Se^{rT}\) borçlusun ama temettüleri toplamışsın. Başka herhangi bir forward fiyatı birine risksiz kâr kilitleme imkânı verir.
h: Discount each expected dividend to today and subtract from spot | Grow the result at the financing rate to T | If the market forward is above: sell forward, buy spot (cash-and-carry); below: the reverse
h.tr: Her beklenen temettüyü bugüne iskonto edip spottan çıkar | Sonucu finansman faiziyle T'ye büyüt | Piyasa forward'ı üstteyse: forward sat, spot al (cash-and-carry); alttaysa tersi
e: [book] No dividends, S = 100, r = 5%, one year: \(F = 100e^{0.05} = 105.13\).
e.tr: [book] Temettüsüz, S = 100, r = %5, bir yıl: \(F = 100e^{0,05} = 105,13\).
r: Illustrative: a single-stock future on VİOP trading below \((S - PVD)e^{rT}\) by more than costs invites a reverse cash-and-carry (short stock, long future) — if the stock can be borrowed.
r.tr: Örnek (temsili): VİOP'ta bir pay vadeli kontratı maliyetlerden fazla \((S - PVD)e^{rT}\)'nin altında işlem görüyorsa ters cash-and-carry (hisse short, vadeli long) davet eder — hisse ödünç alınabiliyorsa.
x: Rests on the book's assumptions: no transaction costs, borrowing and lending at the same rate, short selling allowed, known dividends. Relax any one and you get a no-arbitrage band, not a single price.
x.tr: Kitabın varsayımlarına dayanır: işlem maliyeti yok, aynı faizden borç alma/verme, açığa satış serbest, temettüler biliniyor. Birini gevşetince tek fiyat değil arbitrajsız bir bant elde edilir.
calc: S=100 "Spot|Spot"; D=0 "PV of dividends|Temettülerin BD'si"; r=5 "Rate %|Faiz %"; T=1 "Years|Yıl" => "Forward|Forward" = (S-D)*exp(r/100*T)

@ sot-bounds | sot | 3 | 26–28 | sot-03-014,sot-03-015 | vol | arb | exact
n: Lower bounds of European calls and puts
n.tr: Avrupa tipi call ve put'un alt sınırları
f: c \ge \max(S - Xe^{-rT}, 0), \qquad p \ge \max(Xe^{-rT} - S, 0)
v: X :: strike :: kullanım fiyatı
w: The least an option can be worth before any volatility is considered.
w.tr: Herhangi bir volatilite düşünülmeden önce bir opsiyonun değerinin alabileceği en düşük seviye.
u: Spotting mispriced deep ITM options and checking that a quoted price is not an arbitrage.
u.tr: Yanlış fiyatlanmış derin ITM opsiyonları yakalamak ve bir kotasyonun arbitraj olmadığını kontrol etmek.
i: A call plus cash \(Xe^{-rT}\) is worth at least one share at expiry, so today the call is worth at least the share minus that cash.
i.tr: Bir call artı \(Xe^{-rT}\) nakit, vadede en az bir hisse eder; bu yüzden bugün call en az hisse eksi o nakit eder.
h: Discount the strike | Subtract from spot (call) or spot from it (put) | Floor at zero
h.tr: Strike'ı iskonto et | Spottan çıkar (call) ya da ondan spotu çıkar (put) | Sıfırla tabanla
e: [book] One year, X = 95, S = 100, r = 10%: call ≥ \(100 - 95e^{-0.1} = 14.04\). Six months, X = 105, S = 100, r = 8%: put ≥ \(105e^{-0.04} - 100 = 0.88\).
e.tr: [book] Bir yıl, X = 95, S = 100, r = %10: call ≥ \(100 - 95e^{-0,1} = 14,04\). Altı ay, X = 105, S = 100, r = %8: put ≥ \(105e^{-0,04} - 100 = 0,88\).
r: Illustrative: in a high-rate currency a deep ITM call quoted at intrinsic \(S - X\) is actually cheap — the bound is \(S - Xe^{-rT}\), which is well above intrinsic when r is high.
r.tr: Örnek (temsili): yüksek faizli bir para biriminde içsel değerden \(S - X\) kote edilen derin ITM bir call aslında ucuzdur — sınır \(S - Xe^{-rT}\)'dir ve r yüksekken içsel değerin epey üstündedir.
x: For American puts and calls on dividend payers, early exercise changes the bounds.
x.tr: Amerikan put'larda ve temettülü hisselerdeki call'larda erken kullanım sınırları değiştirir.
calc: S=100 "Spot|Spot"; X=95 "Strike|Strike"; r=10 "Rate %|Faiz %"; T=1 "Years|Yıl" => "Call lower bound|Call alt sınırı" = max(S-X*exp(-r/100*T),0) ; "Put lower bound|Put alt sınırı" = max(X*exp(-r/100*T)-S,0)

@ sot-pcp | sot | 3 | 35–39 | sot-03-024,sot-03-025,sot-03-026,sot-03-029,sot-06-027 | vol | arb | exact
n: Put-call parity (with dividends) and implied rate
n.tr: Put-call paritesi (temettülü) ve ima edilen faiz
f: c - p = S - PVD - Xe^{-rT}
v: c, p :: European call and put, same strike and expiry :: aynı strike ve vadeli Avrupa call ve put
w: A call minus a put is a forward. Given any three of call, put, stock and bond, the fourth is fixed.
w.tr: Call eksi put bir forward'dır. Call, put, hisse ve tahvilden üçü verildiğinde dördüncüsü belirlenir.
u: Backing out the implied financing rate or dividend from an option chain; building synthetic stock; conversions and reversals (\(P - C + S\) and \(C - P - S\)).
u.tr: Bir opsiyon zincirinden ima edilen finansman faizini ya da temettüyü çıkarmak; sentetik hisse kurmak; conversion ve reversal (\(P - C + S\) ve \(C - P - S\)).
i: Long call + short put pays \(S_T - X\) in every state — exactly a forward. So its price must equal the forward's present value. When the strike equals the forward, call and put are worth the same.
i.tr: Long call + short put her durumda \(S_T - X\) öder — tam bir forward. Bu yüzden fiyatı forward'ın bugünkü değerine eşit olmalı. Strike forward'a eşitken call ve put aynı değerdedir.
h: Take an ATM call and put with the same strike and expiry | Solve \(Xe^{-rT} = S - PVD - c + p\) | Read the implied rate (or dividend if the rate is known)
h.tr: Aynı strike ve vadeli ATM bir call ve put al | \(Xe^{-rT} = S - PVD - c + p\) denklemini çöz | İma edilen faizi (faiz biliniyorsa temettüyü) oku
e: Illustrative: S = 100, X = 100, c = 7.0, p = 5.0, T = 1, no dividends → \(100e^{-r} = 98\) → r ≈ 2.02%.
e.tr: Örnek: S = 100, X = 100, c = 7,0, p = 5,0, T = 1, temettü yok → \(100e^{-r} = 98\) → r ≈ %2,02.
r: The book's weekly exercise: from a VİOP index option chain (ATM call and put, same strike and expiry) back out the implied rate and compare it with market funding rates.
r.tr: Kitabın haftalık egzersizi: VİOP endeks opsiyon zincirinden (aynı strike ve vadeli ATM call ve put) ima edilen faizi çıkar ve piyasa fonlama faizleriyle karşılaştır.
x: An equality only for European options; for American options on a non-dividend stock it becomes a band: \(S - X \le C - P \le S - Xe^{-rT}\).
x.tr: Yalnızca Avrupa tipi opsiyonlarda eşitliktir; temettüsüz hissede Amerikan opsiyonlar için bir banda dönüşür: \(S - X \le C - P \le S - Xe^{-rT}\).
also: ben | 2 | 36–37 | ben-02-001
calc: S=100 "Spot|Spot"; X=100 "Strike|Strike"; c=7 "Call|Call"; p=5 "Put|Put"; D=0 "PV dividends|Temettü BD"; T=1 "Years|Yıl" => "Implied rate (cont. %)|İma edilen faiz (sürekli %)" = -100*ln((S-D-c+p)/X)/T
also: edx | 4 | 48–49 | edx-04-007
also: tal | 1 | 20–22 | tal-01-010
also: pfe | 10 | 282–288 | c10-005,c10-006,c10-037

@ sot-box | sot | 3 | 38–39 | sot-03-027 | rates | fwd | exact
n: Box spread = a zero-coupon loan
n.tr: Box spread = sıfır kuponlu kredi
f: c(X_1) - c(X_2) + p(X_2) - p(X_1) = (X_2 - X_1)e^{-rT}
w: A bull call spread plus a bear put spread pays exactly \(X_2 - X_1\) at expiry, whatever the stock does.
w.tr: Bir bull call spread artı bir bear put spread, hisse ne yaparsa yapsın vadede tam \(X_2 - X_1\) öder.
u: Borrowing or lending through the options market at an implied rate; checking option chains for consistency.
u.tr: Opsiyon piyasası üzerinden ima edilen bir faizle borç almak/vermek; opsiyon zincirlerinin tutarlılığını kontrol etmek.
i: It is two forwards at different strikes netted against each other: all stock exposure cancels and only a fixed cash flow is left, so it is priced like a bond.
i.tr: Farklı strike'lardaki iki forward'ın netleşmesidir: tüm hisse pozisyonu iptal olur ve geriye sabit bir nakit akışı kalır; bu yüzden tahvil gibi fiyatlanır.
h: Price the four legs | Box value / \((X_2 - X_1)\) = discount factor | Implied rate = \(-\ln(\text{DF})/T\)
h.tr: Dört bacağı fiyatla | Box değeri / \((X_2 - X_1)\) = iskonto faktörü | İma edilen faiz = \(-\ln(\text{DF})/T\)
e: Illustrative: 90/110 box costs 19.20 with one year to expiry → DF = 0.96 → implied rate ≈ 4.08%.
e.tr: Örnek: bir yıl vadeli 90/110 box 19,20 tutuyor → DF = 0,96 → ima edilen faiz ≈ %4,08.
r: Illustrative: selling a box is borrowing; the book warns that with American options the short box can be exercised early against you, so check exercise style first.
r.tr: Örnek (temsili): box satmak borçlanmaktır; kitap Amerikan opsiyonlarda short box'ın aleyhine erken kullanılabileceği konusunda uyarır, önce kullanım stilini kontrol et.
x: Only riskless for European exercise; American boxes carry early-exercise and pin risk.
x.tr: Yalnızca Avrupa tipi kullanımda risksizdir; Amerikan box'lar erken kullanım ve pin riski taşır.
calc: B=19.2 "Box price|Box fiyatı"; X1=90 "Low strike|Düşük strike"; X2=110 "High strike|Yüksek strike"; T=1 "Years|Yıl" => "Implied rate (cont. %)|İma edilen faiz (sürekli %)" = -100*ln(B/(X2-X1))/T

@ sot-butterfly | sot | 3 | 32–33 | sot-03-021 | vol | arb | exact
n: Butterfly (convexity) condition across strikes
n.tr: Strike'lar arası kelebek (konveksite) koşulu
f: \alpha\,c(X_1) + (1-\alpha)\,c(X_3) \ge c(X_2), \qquad \alpha = \frac{X_3 - X_2}{X_3 - X_1}
w: Call prices must be convex in strike: the middle option cannot cost more than the weighted average of its neighbours.
w.tr: Call fiyatları strike'ta konveks olmalı: ortadaki opsiyon komşularının ağırlıklı ortalamasından pahalı olamaz.
u: Checking a smile or a price grid for arbitrage; a butterfly can never have negative value.
u.tr: Bir smile'ı ya da fiyat ızgarasını arbitraj açısından kontrol etmek; bir kelebeğin değeri asla negatif olamaz.
i: A long butterfly pays zero or more in every state, so its price must be zero or more. Equally spaced strikes give \(\alpha = 0.5\).
i.tr: Long kelebek her durumda sıfır ya da daha fazla öder, bu yüzden fiyatı da sıfır ya da daha fazla olmalı. Eşit aralıklı strike'lar \(\alpha = 0,5\) verir.
h: Pick three strikes | Compute \(\alpha\) | Check that the weighted wings cost at least the body
h.tr: Üç strike seç | \(\alpha\)'yı hesapla | Ağırlıklı kanatların en az gövde kadar tuttuğunu kontrol et
e: Illustrative: c(95) = 7.5, c(100) = 4.6, c(105) = 2.4 → \(0.5 \times 7.5 + 0.5 \times 2.4 = 4.95 \ge 4.6\) ✓ — butterfly worth 0.35.
e.tr: Örnek: c(95) = 7,5, c(100) = 4,6, c(105) = 2,4 → \(0,5 \times 7,5 + 0,5 \times 2,4 = 4,95 \ge 4,6\) ✓ — kelebek 0,35 eder.
r: Illustrative: a vol surface fitted too tightly through noisy quotes can produce a negative butterfly — the quant's first check after calibration.
r.tr: Örnek (temsili): gürültülü kotasyonlardan fazla sıkı geçirilen bir vol yüzeyi negatif kelebek üretebilir — kalibrasyondan sonra quant'ın ilk kontrolü.
calc: X1=95 "Low strike|Düşük strike"; X2=100 "Middle strike|Orta strike"; X3=105 "High strike|Yüksek strike"; c1=7.5 "c(X1)|c(X1)"; c2=4.6 "c(X2)|c(X2)"; c3=2.4 "c(X3)|c(X3)" => "α|α" a = (X3-X2)/(X3-X1) ; "Butterfly value (must be ≥ 0)|Kelebek değeri (≥ 0 olmalı)" = a*c1+(1-a)*c3-c2

@ sot-binomial | sot | 4 | 48–55 | sot-04-011,sot-04-012,sot-04-013,sot-04-014,sot-04-015,sot-04-016 | quant | price | exact
n: One-step binomial: hedge ratio, risk-neutral probability, price
n.tr: Tek adımlı binom: hedge oranı, risk-nötr olasılık, fiyat
f: h = \frac{C_u - C_d}{S_u - S_d}, \qquad p = \frac{e^{rT} - d}{u - d}, \qquad C = e^{-rT}\left[pC_u + (1-p)C_d\right], \qquad u = e^{\sigma\sqrt{t}},\ d = e^{-\sigma\sqrt{t}}
v: u, d :: up and down factors per step :: adım başına yukarı ve aşağı çarpanlar
v: C_u, C_d :: option value after an up or down move :: yukarı ya da aşağı hareketten sonra opsiyon değeri
v: p :: risk-neutral up probability (not the real one) :: risk-nötr yukarı olasılığı (gerçek olasılık değil)
w: How an option is priced by building a riskless hedge, and why the real-world probability of an up move never enters the price.
w.tr: Bir opsiyonun risksiz bir hedge kurularak nasıl fiyatlandığı ve gerçek yukarı hareket olasılığının neden fiyata hiç girmediği.
u: Pricing American options and odd payoffs on a tree; understanding risk-neutral valuation.
u.tr: Ağaç üzerinde Amerikan opsiyonlarını ve sıra dışı ödemeleri fiyatlamak; risk-nötr değerlemeyi anlamak.
i: Hold h shares against the option so the portfolio is worth the same up or down. A riskless portfolio must earn the risk-free rate — that fixes the option's price. The p that falls out makes the stock grow at r on average: \(pS_u + (1-p)S_d = Se^{rT}\).
i.tr: Opsiyona karşı h hisse tut ki portföy yukarıda da aşağıda da aynı değerde olsun. Risksiz bir portföy risksiz faizi kazanmalı — bu opsiyonun fiyatını belirler. Çıkan p, hisseyi ortalamada r ile büyütür: \(pS_u + (1-p)S_d = Se^{rT}\).
h: Set u and d from vol and step length | Compute p | Roll back from expiry: each node = discounted p-weighted average (for American: max with exercise value)
h.tr: u ve d'yi vol ve adım uzunluğundan belirle | p'yi hesapla | Vadeden geriye sar: her düğüm = iskontolu, p ağırlıklı ortalama (Amerikan için: kullanım değeriyle max)
e: [book] Toy model: a 100 stock moves ±1, 100-strike call → h = 0.5, call value 0.5 (ignoring r). Three-step tree, σ = 0.3, T = 1, r = 5%: u = 1.19, d = 0.84.
e.tr: [book] Oyuncak model: 100'lük hisse ±1 hareket ediyor, 100 strike call → h = 0,5, call değeri 0,5 (r yok sayılarak). Üç adımlı ağaç, σ = 0,3, T = 1, r = %5: u = 1,19, d = 0,84.
r: Illustrative: an American put on a high-rate underlying, where early exercise matters, is priced on a 200-step tree rather than with Black-Scholes.
r.tr: Örnek (temsili): erken kullanımın önemli olduğu, yüksek faizli bir dayanak üzerindeki Amerikan put, Black-Scholes yerine 200 adımlı bir ağaçta fiyatlanır.
x: The u/d choice is a convention that matches variance, not something fundamental; converges to BSM as steps increase.
x.tr: u/d seçimi varyansı eşleyen bir konvansiyondur, temel bir şey değildir; adım sayısı arttıkça BSM'ye yakınsar.
calc: S=100 "Spot|Spot"; X=100 "Strike|Strike"; v=30 "Vol %|Vol %"; r=5 "Rate %|Faiz %"; t=0.3333 "Step (years)|Adım (yıl)" => "u|u" u = exp(v/100*sqrt(t)) ; "d|d" d = 1/u ; "Risk-neutral p|Risk-nötr p" p = (exp(r/100*t)-d)/(u-d) ; "One-step call|Tek adımlı call" = exp(-r/100*t)*(p*max(S*u-X,0)+(1-p)*max(S*d-X,0)) ; "Hedge ratio h|Hedge oranı h" = (max(S*u-X,0)-max(S*d-X,0))/(S*u-S*d)
also: tal | 25 | 426–430 | tal-25-001,tal-25-002
also: pfe | 7 | 195–201 | c07-020,c07-027,c07-028
also: pfe | 11 | 335–338 | c11-022
also: nefm | 2 | 29–32 | nefm-02-008
also: nefm | 22 | 494–499 | nefm-22-003

@ sot-gbsm | sot | 5 | 64 | sot-05-002,sot-05-005,sot-05-020,sot-05-021 | vol | price | exact
n: Generalised Black-Scholes with cost of carry b
n.tr: Taşıma maliyeti b ile genelleştirilmiş Black-Scholes
f: c = Se^{(b-r)t}N(d_1) - Xe^{-rt}N(d_2), \qquad d_1 = \frac{\ln(S/X) + (b + \sigma^2/2)t}{\sigma\sqrt{t}}
v: b :: cost of carry: r (stock), r − q (dividend yield), 0 (futures), r − r_f (FX) :: taşıma maliyeti: r (hisse), r − q (temettü verimi), 0 (vadeli), r − r_f (döviz)
w: One formula that prices options on stocks, indices with yield, futures (Black-76) and currencies (Garman-Kohlhagen) by changing b.
w.tr: b'yi değiştirerek hisse, verimli endeks, vadeli (Black-76) ve döviz (Garman-Kohlhagen) opsiyonlarını tek formülle fiyatlar.
u: Pricing options on any underlying with one code path; reading carry Greeks (\(\rho^{\text{carry}}_c = tSe^{(b-r)t}N(d_1)\)) and futures-option rho (\(\rho_c = -tc\)).
u.tr: Her dayanaktaki opsiyonu tek kodla fiyatlamak; carry Greek'lerini (\(\rho^{\text{carry}}_c = tSe^{(b-r)t}N(d_1)\)) ve vadeli opsiyon rho'sunu (\(\rho_c = -tc\)) okumak.
i: \(Se^{(b-r)t}\) is the discounted forward. Every underlying differs only in what it costs (or earns) to carry until expiry.
i.tr: \(Se^{(b-r)t}\) iskontolu forward'dır. Her dayanak yalnızca vadeye kadar taşımanın neye mal olduğu (ya da ne kazandırdığı) açısından farklıdır.
h: Choose b for your underlying | Compute d1, d2 | Price; delta = \(e^{(b-r)t}N(d_1)\), and \(\Delta_c - \Delta_p = e^{(b-r)t}\)
h.tr: Dayanağın için b'yi seç | d1, d2'yi hesapla | Fiyatla; delta = \(e^{(b-r)t}N(d_1)\) ve \(\Delta_c - \Delta_p = e^{(b-r)t}\)
e: Illustrative: futures option, F = 100, X = 100, r = 5%, σ = 20%, t = 1, b = 0 → c = 7.58 (the r = 0 price 7.97 discounted once).
e.tr: Örnek: vadeli opsiyonu, F = 100, X = 100, r = %5, σ = %20, t = 1, b = 0 → c = 7,58 (r = 0 fiyatı 7,97'nin bir kez iskontolanmış hali).
r: Illustrative: USDTRY options price with \(b = r_{TRY} - r_{USD}\); a large positive carry pushes the forward and the call delta up — the generalised formula handles it without a separate FX model.
r.tr: Örnek (temsili): USDTRY opsiyonları \(b = r_{TRY} - r_{USD}\) ile fiyatlanır; büyük pozitif carry forward'ı ve call delta'sını yukarı iter — genelleştirilmiş formül bunu ayrı bir FX modeli olmadan karşılar.
x: Same assumptions as BSM; carry rates (repo, hard-to-borrow fees) are harder to estimate than interest rates.
x.tr: BSM ile aynı varsayımlar; carry oranları (repo, ödünç zorluğu ücretleri) faiz oranlarından daha zor tahmin edilir.
also: bou | 2 | 31–36 |
calc: S=100 "Spot/forward|Spot/forward"; X=100 "Strike|Strike"; r=5 "Rate %|Faiz %"; b=0 "Carry b %|Carry b %"; v=20 "Vol %|Vol %"; t=1 "Years|Yıl" => "d1|d1" d1 = (ln(S/X)+(b/100+(v/100)^2/2)*t)/(v/100*sqrt(t)) ; "d2|d2" d2 = d1-v/100*sqrt(t) ; "Call|Call" = S*exp((b-r)/100*t)*N(d1)-X*exp(-r/100*t)*N(d2) ; "Put|Put" = X*exp(-r/100*t)*N(-d2)-S*exp((b-r)/100*t)*N(-d1) ; "Call delta|Call delta" = exp((b-r)/100*t)*N(d1)

@ sot-atmdelta | sot | 5 | 66–71 | sot-05-004,sot-05-008 | vol | greeks | dirty
n: ATM delta ≈ 0.5 + 0.2 σ√t
n.tr: ATM delta ≈ 0,5 + 0,2 σ√t
f: \Delta_c \approx e^{(b-r)t}\left(0.5 + 0.2\,\sigma\sqrt{t}\right), \qquad \Delta_p \approx e^{(b-r)t}\left(0.2\,\sigma\sqrt{t} - 0.5\right)
fx: \Delta_c = e^{(b-r)t}N(d_1)
w: The ATM call delta is a bit above 0.5, and by how much.
w.tr: ATM call delta'sı 0,5'in biraz üstündedir ve ne kadar üstünde olduğunu gösterir.
u: Hedging an ATM position or estimating an OTM premium on the fly.
u.tr: ATM bir pozisyonu hedge etmek ya da anında bir OTM prim tahmini yapmak.
i: Differentiate the ATM value approximation \(0.4\,S\sigma\sqrt{t}\): the extra 0.2σ√t is the lognormal drift that puts more probability mass to the right in delta terms.
i.tr: ATM değer yaklaşımını \(0,4\,S\sigma\sqrt{t}\) türet: fazladan 0,2σ√t, delta açısından lognormal drift'in sağa daha fazla olasılık kütlesi koymasıdır.
h: Compute \(\sigma\sqrt{t}\) | Call delta ≈ 0.5 + 0.2 × that; put delta ≈ that × 0.2 − 0.5 | Rougher: 0.5 and −0.5
h.tr: \(\sigma\sqrt{t}\)'yi hesapla | Call delta ≈ 0,5 + 0,2 × bu; put delta ≈ bu × 0,2 − 0,5 | Daha kaba: 0,5 ve −0,5
e: [book] One year at 30%: call 0.56, put −0.44; true 0.5596 and −0.4403. ATM value at 30% for one year ≈ 12% of spot (true 11.92%).
e.tr: [book] Bir yıl %30'da: call 0,56, put −0,44; gerçek 0,5596 ve −0,4403. %30'da bir yıllık ATM değeri ≈ spotun %12'si (gerçek %11,92).
r: Illustrative: you are asked for an ATM 3-month call on 2,000 lots; at 40% vol you hedge 0.54 × 2,000 = 1,080 lots without opening a pricer.
r.tr: Örnek (temsili): ATM 3 aylık call'dan 2.000 lot isteniyor; %40 vol'de pricer açmadan 0,54 × 2.000 = 1.080 lot hedge edersin.
x: Only near ATM, with modest \(\sigma\sqrt{t}\); ignores carry when \(b \ne r\) unless you keep the \(e^{(b-r)t}\) factor.
x.tr: Yalnızca ATM civarında ve ılımlı \(\sigma\sqrt{t}\)'de geçerli; \(b \ne r\) iken \(e^{(b-r)t}\) çarpanını tutmazsan carry'yi yok sayar.
calc: v=30 "Vol %|Vol %"; t=1 "Years|Yıl" => "Call delta ≈|Call delta ≈" = 0.5+0.2*v/100*sqrt(t) ; "Exact N(d1), r=b=0|Tam N(d1), r=b=0" = N(v/100*sqrt(t)/2) ; "Put delta ≈|Put delta ≈" = 0.2*v/100*sqrt(t)-0.5
cmp: v ;; 5 ;; 150 ;; 1 ;; 2 ;; Exact = N(d1) with r = b = 0 | Tam = r = b = 0 ile N(d1)

@ sot-peaks | sot | 5 | 72–80 | sot-05-009,sot-05-010,sot-05-013,sot-05-017 | vol | greeks | exact
n: Where gamma, theta and vega peak
n.tr: Gamma, theta ve vega'nın zirve yaptığı yer
f: S_{\Gamma\max} = X e^{-(b + 3\sigma^2/2)t}, \qquad S_{\theta\max} = X e^{(r + 3\sigma^2/2)t}, \qquad S_{\nu\max} = X e^{(-b + \sigma^2/2)t}
w: The Greeks do not peak exactly at the strike; each has its own peak spot level.
w.tr: Greek'ler tam strike'ta zirve yapmaz; her birinin kendi zirve spot seviyesi vardır.
u: Knowing where your gamma or vega is largest when managing a book, especially for longer-dated or high-vol options.
u.tr: Bir kitabı yönetirken gamma ya da vega'nın en büyük olduğu yeri bilmek, özellikle uzun vadeli ya da yüksek vol'lü opsiyonlarda.
i: Gamma is scaled by S (delta change per absolute move), which tilts its peak below the strike. Relative gamma \(\Gamma S\) removes that tilt.
i.tr: Gamma S ile ölçeklenir (mutlak hareket başına delta değişimi), bu da zirvesini strike'ın altına eğer. Göreli gamma \(\Gamma S\) bu eğikliği kaldırır.
h: Plug strike, carry, vol and time | Compare with spot to see if you are left or right of the peak
h.tr: Strike, carry, vol ve süreyi yerleştir | Zirvenin solunda mı sağında mı olduğunu görmek için spotla karşılaştır
e: [book] For Figure 5.10's parameters gamma peaks at 96.37 for a 100 strike. For short times or low vol "gamma peaks ATM" is a workable approximation.
e.tr: [book] Şekil 5.10'un parametrelerinde 100 strike için gamma 96,37'de zirve yapar. Kısa vade ya da düşük vol'de "gamma ATM'de zirve yapar" kullanılabilir bir yaklaşım.
r: Illustrative: a 2-year 50% vol single-stock option's gamma peaks well below the strike — a desk that assumes ATM peak will under-hedge on a sell-off.
r.tr: Örnek (temsili): 2 yıllık %50 vol'lü tek hisse opsiyonunun gamma'sı strike'ın epey altında zirve yapar — zirvenin ATM'de olduğunu varsayan masa bir satış dalgasında eksik hedge eder.
calc: X=100 "Strike|Strike"; b=0 "Carry b %|Carry b %"; r=0 "Rate %|Faiz %"; v=20 "Vol %|Vol %"; t=0.5 "Years|Yıl" => "Gamma peak spot|Gamma zirve spotu" = X*exp(-(b/100+1.5*(v/100)^2)*t) ; "Theta peak spot|Theta zirve spotu" = X*exp((r/100+1.5*(v/100)^2)*t) ; "Vega peak spot|Vega zirve spotu" = X*exp((-b/100+0.5*(v/100)^2)*t)

@ sot-gammatheta | sot | 5 | 76–81 | sot-05-013,sot-05-015,sot-05-016,sot-05-018,sot-11-001 | vol | greeks | exact
n: Gamma–theta–vega links and the breakeven move
n.tr: Gamma–theta–vega bağları ve başabaş hareket
f: \Gamma = -\frac{2\theta}{S^2\sigma^2}, \qquad \text{Vega} = \sigma S^2 t\,\Gamma, \qquad \frac{\delta S}{S}\Big|_{\text{breakeven}} = \sigma_{\text{implied}}\sqrt{\delta t}
v: \theta :: driftless (volatility) theta :: driftsiz (volatilite) theta
w: Long gamma is paid for with theta; vega and gamma are the same exposure seen over different horizons; the move that pays for one day's theta is implied vol times the square root of the day.
w.tr: Long gamma'nın bedeli theta ile ödenir; vega ve gamma farklı ufuklardan bakılan aynı pozisyondur; bir günlük theta'yı ödeyen hareket, implied vol çarpı günün kareköküdür.
u: Translating between Greeks; knowing the daily move you need when long options, and the move you can afford when short.
u.tr: Greek'ler arasında çeviri yapmak; long opsiyondayken ihtiyaç duyduğun günlük hareketi, short'tayken kaldırabileceğin hareketi bilmek.
i: From the BSM equation without carry, \(\tfrac{1}{2}\sigma^2S^2\Gamma + \theta = 0\). Gamma earns \(\tfrac{1}{2}\Gamma(\delta S)^2\), theta costs the same at the implied move.
i.tr: Carry'siz BSM denkleminden \(\tfrac{1}{2}\sigma^2S^2\Gamma + \theta = 0\). Gamma \(\tfrac{1}{2}\Gamma(\delta S)^2\) kazandırır, theta implied hareket seviyesinde aynı tutarı götürür.
h: Breakeven daily move = implied vol / √252 (or /√365 if theta is per calendar day) | Compare with expected realised moves
h.tr: Başabaş günlük hareket = implied vol / √252 (theta takvim günü başınaysa /√365) | Beklenen gerçekleşen hareketlerle karşılaştır
e: Illustrative: 32% implied → breakeven daily move ≈ 2.0% (\(32/\sqrt{252}\)); a stock at 50 must move about 1.0 a day for a long straddle to break even.
e.tr: Örnek: %32 implied → başabaş günlük hareket ≈ %2,0 (\(32/\sqrt{252}\)); 50'deki bir hisse, long straddle'ın başabaşı için günde yaklaşık 1,0 oynamalı.
r: Illustrative: before buying a weekly straddle into an event, a trader checks whether the stock's typical daily move beats the breakeven implied by the price.
r.tr: Örnek (temsili): bir olay öncesi haftalık straddle almadan önce trader, hissenin tipik günlük hareketinin fiyatın ima ettiği başabaşı geçip geçmediğine bakar.
also: ben | 2 | 45–47 | ben-02-006
calc: v=32 "Implied vol %|Implied vol %"; S=50 "Spot|Spot"; D=252 "Days per year|Yıllık gün" => "Breakeven daily move %|Başabaş günlük hareket %" m = v/sqrt(D) ; "Breakeven daily move (price)|Başabaş günlük hareket (fiyat)" = m/100*S
also: tal | 9 | 149–150 | tal-09-003

@ sot-secondorder | sot | 5 | 84–88 | sot-05-022,sot-05-023,sot-05-024 | vol | greeks | exact
n: Vanna, charm and volga
n.tr: Vanna, charm ve volga
f: \frac{\partial^2 c}{\partial\sigma\,\partial S} = -\frac{e^{(b-r)t}d_2\,n(d_1)}{\sigma}, \qquad \frac{\partial^2 c}{\partial\sigma^2} = \text{Vega}\,\frac{d_1 d_2}{\sigma}, \qquad \Delta_{\text{tomorrow}} \approx \Delta - \text{DdelT}
v: \text{DdelT} :: charm — change in delta for one day passing :: charm — bir gün geçtiğinde delta'daki değişim
w: How delta reacts to vol (vanna), how vega reacts to vol (volga) and how delta drifts with time (charm).
w.tr: Delta'nın vol'e (vanna), vega'nın vol'e (volga) tepkisini ve delta'nın zamanla kaymasını (charm) gösterir.
u: Managing skew and wing risk; pre-hedging the delta change over a weekend or holiday.
u.tr: Skew ve kanat riskini yönetmek; hafta sonu ya da tatil boyunca delta değişimini önceden hedge etmek.
i: OTM options are most sensitive to vol-of-vol: volga is near zero ATM and large in the wings. With spot-vol correlation, vanna makes 30-delta index calls gain less delta in a rally than spot alone suggests.
i.tr: OTM opsiyonlar vol'ün vol'üne en duyarlıdır: volga ATM'de sıfıra yakın, kanatlarda büyüktür. Spot-vol korelasyonu nedeniyle vanna, 30 deltalık endeks call'larının bir yükselişte spot'un tek başına ima ettiğinden daha az delta kazanmasına yol açar.
h: Read vanna and charm from your risk system | Before a long weekend, adjust the hedge for (days × charm) | Check volga before selling wings
h.tr: Vanna ve charm'ı risk sisteminden oku | Uzun bir hafta sonundan önce hedge'i (gün × charm) kadar ayarla | Kanat satmadan önce volga'ya bak
e: [book] A 0.30-delta option with DdelT 0.03 will have delta 0.27 tomorrow (all else equal).
e.tr: [book] DdelT'si 0,03 olan 0,30 deltalık bir opsiyonun yarın deltası 0,27 olur (diğer her şey sabitken).
r: Illustrative: a short OTM put book looks vega-neutral but is short volga — a vol spike costs far more than the vega report suggests.
r.tr: Örnek (temsili): short OTM put kitabı vega-nötr görünür ama short volga'dır — bir vol sıçraması vega raporunun gösterdiğinden çok daha pahalıya patlar.

@ sot-volsampling | sot | 7 | 123–125 | sot-07-010,sot-08-015 | vol | volest | dirty
n: Sampling error of a vol estimate
n.tr: Vol tahmininin örnekleme hatası
f: \text{var}(s) \approx \frac{\sigma^2}{2N} \quad\Rightarrow\quad \text{s.e.}(s) \approx \frac{\sigma}{\sqrt{2N}}
v: N :: number of observations :: gözlem sayısı
w: How uncertain a historical vol number is, purely from having a finite sample.
w.tr: Bir tarihsel vol rakamının, yalnızca sınırlı örnekten dolayı ne kadar belirsiz olduğu.
u: Deciding how much to trust a 20- or 30-day vol; setting a minimum edge before trading implied versus realised.
u.tr: 20 ya da 30 günlük bir vol'e ne kadar güvenileceğine karar vermek; implied-gerçekleşen işleminden önce minimum avantajı belirlemek.
i: Like a hitter going five for five: the stats are exact but say little about the true ability. The error shrinks only with the square root of the data.
i.tr: Beş vuruşta beş isabet yapan bir oyuncu gibi: istatistik kesin ama gerçek yetenek hakkında az şey söyler. Hata ancak verinin kareköküyle küçülür.
h: Divide the vol by \(\sqrt{2N}\) | Two standard errors give a rough 95% interval | Only trade when implied is outside that interval (or use more data/range estimators)
h.tr: Vol'ü \(\sqrt{2N}\)'ye böl | İki standart hata kabaca %95 aralık verir | Yalnızca implied bu aralığın dışındaysa işlem yap (ya da daha fazla veri/aralık tahmin edicisi kullan)
e: [book] True vol 30%, N = 30: \(0.3^2/60 = 0.0015\) → s.e. ≈ 3.9 points → 95% interval ±7.8 points, about 26% of the quantity measured.
e.tr: [book] Gerçek vol %30, N = 30: \(0,3^2/60 = 0,0015\) → s.h. ≈ 3,9 puan → %95 aralık ±7,8 puan, ölçülen büyüklüğün yaklaşık %26'sı.
r: Illustrative: 20-day realised is 25% and implied is 28%. With N = 20 the standard error is about 4 points, so the "3 points rich" signal is inside the noise.
r.tr: Örnek (temsili): 20 günlük gerçekleşen %25, implied %28. N = 20 ile standart hata yaklaşık 4 puan; "3 puan pahalı" sinyali gürültünün içinde.
x: Assumes normal, independent returns and a true constant vol. Real markets change, so more data is not always better.
x.tr: Normal, bağımsız getiriler ve gerçek sabit bir vol varsayar. Gerçek piyasalar değişir; bu yüzden daha fazla veri her zaman daha iyi değildir.
calc: s=30 "Vol %|Vol %"; N=30 "Observations|Gözlem" => "Standard error (vol pts)|Standart hata (vol puanı)" e = s/sqrt(2*N) ; "95% half-width (vol pts)|%95 yarı genişlik (vol puanı)" = 2*e ; "Exact SE of sample SD (normal)|Örnek SS'nin tam standart hatası (normal)" = s*sqrt(1-2/(N-1)*exp(2*(lgamma(N/2)-lgamma((N-1)/2))))
cmp: N ;; 3 ;; 100 ;; 1 ;; 3 ;; Exact = σ√(1 − c₄²) for normal data, c₄ the usual bias factor | Tam = normal veride σ√(1 − c₄²), c₄ bilinen sapma çarpanı

@ sot-rule20 | sot | 7 | 125–126 | sot-07-011 | vol | volest | dirty
n: Rule of 20 — quick-and-dirty vol from average moves
n.tr: 20 kuralı — ortalama hareketlerden hızlı-kirli vol
f: \sigma = \sqrt{126\pi}\,\frac{1}{N}\sum|R_t| \approx 20 \times \text{average |daily return|}
fx: E|R_t| = \sigma_{\text{daily}}\sqrt{2/\pi}
w: Annual vol from the average absolute daily return: multiply by about 20, not 16, because the average move is smaller than one standard deviation.
w.tr: Ortalama mutlak günlük getiriden yıllık vol: yaklaşık 20 ile çarp, 16 ile değil; çünkü ortalama hareket bir standart sapmadan küçüktür.
u: Estimating vol in your head from the moves you have watched; the reverse: average daily move ≈ σS/20.
u.tr: İzlediğin hareketlerden kafadan vol tahmin etmek; tersi: ortalama günlük hareket ≈ σS/20.
i: \(\sqrt{126\pi} = \sqrt{252}\times\sqrt{\pi/2} \approx 16 \times 1.25 \approx 19.9\). Same normal-distribution fact as "vol ≈ 1.25 × average move".
i.tr: \(\sqrt{126\pi} = \sqrt{252}\times\sqrt{\pi/2} \approx 16 \times 1,25 \approx 19,9\). "Vol ≈ 1,25 × ortalama hareket" ile aynı normal dağılım gerçeği.
h: Average the absolute daily % moves | Multiply by 20 | Or invert: expected daily move ≈ σ × S / 20
h.tr: Günlük % hareketlerin mutlak değer ortalamasını al | 20 ile çarp | Ya da tersine çevir: beklenen günlük hareket ≈ σ × S / 20
e: [book] MSFT on 31 Oct 2008: range 3.51% of the price; the book estimates annual vol at about 70%.
e.tr: [book] MSFT 31 Ekim 2008: aralık fiyatın %3,51'i; kitap yıllık vol'ü yaklaşık %70 tahmin eder.
r: Illustrative: a stock at 80 with 40% vol should move about \(0.40 \times 80/20 = 1.6\) on an average day — if it routinely moves 3, implied is too low.
r.tr: Örnek (temsili): 80'deki %40 vol'lü bir hisse ortalama bir günde yaklaşık \(0,40 \times 80/20 = 1,6\) oynamalı — rutin olarak 3 oynuyorsa implied çok düşük.
x: Normal-distribution constant; fat tails or a single large day distort the average. Using one day's range, as in the MSFT example, is only a rough single observation.
x.tr: Normal dağılım sabitidir; kalın kuyruklar ya da tek bir büyük gün ortalamayı bozar. MSFT örneğindeki gibi tek bir günün aralığını kullanmak yalnızca kaba, tek bir gözlemdir.
also: ben | 8 | 232–233 | ben-08-002
calc: m=2 "Average |daily return| %|Ortalama |günlük getiri| %"; S=80 "Spot (for reverse)|Spot (ters hesap için)"; v=40 "Vol % (for reverse)|Vol % (ters hesap için)" => "Annual vol ≈ %|Yıllık vol ≈ %" = sqrt(126*pi)*m ; "Average daily move (price)|Ortalama günlük hareket (fiyat)" = v/100*S/sqrt(126*pi) ; "Annual vol, rule of 20 %|Yıllık vol, 20 kuralı %" = 20*m
cmp: m ;; 0.2 ;; 5 ;; 3 ;; 1 ;; Exact = √(126π) ≈ 19.90 for normally distributed returns | Tam = normal dağılan getiriler için √(126π) ≈ 19,90

@ sot-hodges | sot | 7 | 133–134 | sot-07-020,sot-07-019 | vol | volest | exact
n: Overlapping-data correction (Hodges–Tompkins)
n.tr: Örtüşen veri düzeltmesi (Hodges–Tompkins)
f: m = \frac{1}{1 - \dfrac{h}{n} + \dfrac{h^2 - 1}{3n^2}}, \qquad n = T - h + 1
v: h :: length of each subseries (e.g. 30-day window) :: her alt serinin uzunluğu (ör. 30 günlük pencere)
v: T :: total observations :: toplam gözlem
v: n :: number of distinct (overlapping) subseries :: farklı (örtüşen) alt seri sayısı
w: The factor to multiply a variance from rolling (overlapping) windows by, to remove the bias overlapping creates.
w.tr: Kayan (örtüşen) pencerelerden elde edilen varyansın, örtüşmenin yarattığı yanlılığı gidermek için çarpılacağı katsayı.
u: Building volatility cones from rolling windows.
u.tr: Kayan pencerelerden volatilite konileri kurmak.
i: Rolling a 30-day window by one day shares 29 points, so the estimates are artificially similar and their spread is understated.
i.tr: 30 günlük pencereyi bir gün kaydırmak 29 noktayı paylaştırır; tahminler yapay olarak birbirine benzer ve dağılımları olduğundan dar görünür.
h: Choose window h and data length T | Compute n and m | Multiply the rolling-window variance by m
h.tr: Pencere h ve veri uzunluğu T'yi seç | n ve m'yi hesapla | Kayan pencere varyansını m ile çarp
e: Illustrative: T = 500 days, h = 60 → n = 441, m ≈ 1.149.
e.tr: Örnek: T = 500 gün, h = 60 → n = 441, m ≈ 1,149.
r: Illustrative: a vol cone for 1-, 3- and 6-month windows on 2 years of data — the 6-month band would look too narrow without this correction.
r.tr: Örnek (temsili): 2 yıllık veride 1, 3 ve 6 aylık pencereler için vol konisi — bu düzeltme olmadan 6 aylık bant olduğundan dar görünür.
calc: T=500 "Total observations|Toplam gözlem"; h=60 "Window length|Pencere uzunluğu" => "n (subseries)|n (alt seri)" n = T-h+1 ; "Multiplier m|Çarpan m" = 1/(1-h/n+(h^2-1)/(3*n^2))

@ sot-minfwd | sot | 8 | 145 | sot-08-012 | vol | arb | exact
n: Calendar arbitrage bound: minimum far-month vol
n.tr: Takvim arbitraj sınırı: uzak vadenin minimum vol'ü
f: \sigma_{2,\min} = \sigma_1\sqrt{\frac{T_1}{T_2}}
w: The lowest the far implied vol can go before forward variance turns negative (an arbitrage).
w.tr: Forward varyans negatife dönmeden (arbitraj) önce uzak implied vol'ün inebileceği en düşük seviye.
u: Checking that a term structure is arbitrage-free; seeing how loose cross-expiry constraints are compared with cross-strike ones.
u.tr: Vade yapısının arbitrajsız olduğunu kontrol etmek; vadeler arası kısıtların strike'lar arası kısıtlara göre ne kadar gevşek olduğunu görmek.
i: Total variance can only grow with time: \(\sigma_2^2T_2 \ge \sigma_1^2T_1\).
i.tr: Toplam varyans zamanla yalnızca artabilir: \(\sigma_2^2T_2 \ge \sigma_1^2T_1\).
h: Take the near vol and both times | Compute the bound | A far vol below it means total variance falls — arbitrageable with a calendar spread
h.tr: Yakın vol'ü ve iki süreyi al | Sınırı hesapla | Uzak vol bunun altındaysa toplam varyans düşüyor demektir — takvim spread'iyle arbitraj edilir
e: [book] \(\sigma_1 = 15\%\) at 3 months, \(\sigma_2 = 30\%\) at 6 months → forward vol \(\sqrt{(0.09 \times 0.5 - 0.0225 \times 0.25)/0.25} = 39.69\%\); minimum far vol 10.61%.
e.tr: [book] 3 ayda \(\sigma_1 = \%15\), 6 ayda \(\sigma_2 = \%30\) → forward vol \(\sqrt{(0,09 \times 0,5 - 0,0225 \times 0,25)/0,25} = \%39,69\); minimum uzak vol %10,61.
r: Illustrative: after an event the front month collapses while the back month barely moves; the bound tells you how far the back could fall before the curve becomes inconsistent.
r.tr: Örnek (temsili): bir olaydan sonra ön ay çökerken arka ay zar zor kıpırdıyor; sınır, eğri tutarsızlaşmadan arka ayın ne kadar düşebileceğini söyler.
x: Different expiries can have different underlyings (crops, oil not yet extracted, uncertain dividends), so in commodities the bound may not apply directly.
x.tr: Farklı vadelerin dayanağı farklı olabilir (farklı hasat, henüz çıkarılmamış petrol, belirsiz temettü); emtialarda sınır doğrudan uygulanmayabilir.
also: ben | 4 | 103–104 | ben-04-004
calc: s1=15 "Near vol %|Yakın vol %"; T1=0.25 "Near T (y)|Yakın T (yıl)"; s2=30 "Far vol %|Uzak vol %"; T2=0.5 "Far T (y)|Uzak T (yıl)" => "Minimum far vol %|Minimum uzak vol %" = s1*sqrt(T1/T2) ; "Forward vol %|Forward vol %" = sqrt((s2^2*T2-s1^2*T1)/(T2-T1))

@ sot-volbeta | sot | 5 | 81–82, 148–149 | sot-05-019,sot-08-015 | vol | risk | dirty
n: Vega weighting / vol beta ≈ √(T_ref / T)
n.tr: Vega ağırlıklandırma / vol beta ≈ √(T_ref / T)
f: w_i = \sqrt{\frac{T_{\text{base}}}{T_i}}, \qquad \beta = \sqrt{\frac{T_{\text{ref}}}{T_1}}
fx: \beta = \rho_{1,\text{ref}}\,\frac{\Sigma_1}{\Sigma_{\text{ref}}}
v: T_{\text{base}} :: reference expiry (often the 2nd or 3rd month) :: referans vade (genelde 2. ya da 3. ay)
v: \Sigma :: standard deviation of implied vol changes :: implied vol değişimlerinin standart sapması
w: Short-dated implieds move more than long-dated ones, so a vega in the front month is riskier than the same vega in the back.
w.tr: Kısa vadeli implied'lar uzun vadelilerden çok oynar; bu yüzden ön aydaki bir vega, arka aydaki aynı vega'dan daha risklidir.
u: Aggregating vega across expiries into one risk number; sizing calendar spreads.
u.tr: Vadeler boyunca vega'yı tek bir risk rakamında toplamak; takvim spread'lerini boyutlandırmak.
i: If implied changes come from realised-vol sampling noise, their standard deviation scales like \(1/\sqrt{T}\), so the beta of a short expiry to a longer one is the square root of the time ratio.
i.tr: Implied değişimleri gerçekleşen vol'ün örnekleme gürültüsünden geliyorsa standart sapmaları \(1/\sqrt{T}\) gibi ölçeklenir; kısa vadenin uzuna betası süre oranının kareköküdür.
h: Pick a base expiry | Multiply each expiry's vega by \(\sqrt{T_{\text{base}}/T_i}\) | Add the weighted vegas
h.tr: Bir baz vade seç | Her vadenin vega'sını \(\sqrt{T_{\text{base}}/T_i}\) ile çarp | Ağırlıklı vega'ları topla
e: [book] Six-month vega relative to a three-month base: \(\sqrt{3/6} = 0.71\). One month versus four months: beta \(\sqrt{4} = 2\).
e.tr: [book] Üç aylık baza göre altı aylık vega: \(\sqrt{3/6} = 0,71\). Bir ay ile dört ay: beta \(\sqrt{4} = 2\).
r: Illustrative: long 10k vega in the 1-month and short 10k vega in the 6-month looks flat, but weighted to a 3-month base it is +17.3k − 7.1k ≈ +10k: still long vol.
r.tr: Örnek (temsili): 1 aylıkta 10 bin vega long, 6 aylıkta 10 bin vega short düz görünür; ama 3 aylık baza ağırlıklandırınca +17,3 bin − 7,1 bin ≈ +10 bin: hâlâ long vol.
x: Assumes the same true vol in all months and perfectly correlated implieds; otherwise use an empirical (historical) beta, which has its own sampling error.
x.tr: Tüm aylarda aynı gerçek vol'ü ve tam korelasyonlu implied'ları varsayar; aksi halde kendi örnekleme hatası olan ampirik (tarihsel) bir beta kullan.
calc: Tb=3 "Base expiry (months)|Baz vade (ay)"; T=6 "This expiry (months)|Bu vade (ay)"; V=10000 "Vega|Vega" => "Weight|Ağırlık" w = sqrt(Tb/T) ; "Weighted vega|Ağırlıklı vega" = w*V
also: tal | 9 | 150–151 | tal-09-004,tal-09-005

@ sot-kelly | sot | 9 | 155–162 | sot-09-004,sot-09-010,sot-09-011,sot-09-013,sot-09-014 | quant | risk | exact
n: Expected value and the Kelly fraction
n.tr: Beklenen değer ve Kelly oranı
f: EV = pW - qL, \qquad f^* = \frac{pW - qL}{WL}, \qquad g(f) = (1 + fW)^p(1 - fL)^q
v: p, q :: probabilities of winning and losing :: kazanma ve kaybetme olasılıkları
v: W, L :: fractional win and loss per trade :: işlem başına kesirli kazanç ve kayıp
v: f :: fraction of bankroll risked :: riske edilen sermaye oranı
w: Positive EV is necessary but not enough: the size you bet decides whether wealth grows. Kelly is the fraction that maximises long-run growth.
w.tr: Pozitif beklenen değer gerekli ama yeterli değil: servetin büyüyüp büyümeyeceğine bahis büyüklüğü karar verir. Kelly, uzun vadeli büyümeyi maksimize eden orandır.
u: Position sizing for any repeated edge; spotting over-betting (above twice Kelly, growth turns negative).
u.tr: Tekrarlanan herhangi bir avantaj için pozisyon büyüklüğü; aşırı bahsi fark etmek (Kelly'nin iki katının üstünde büyüme negatife döner).
i: Wealth compounds multiplicatively, so what matters is the geometric mean per trade. Betting everything at p = 0.55 still bankrupts you with probability \(1 - p^N\).
i.tr: Servet çarpımsal büyür; önemli olan işlem başına geometrik ortalamadır. p = 0,55'te her şeyi bahse koymak yine de \(1 - p^N\) olasılıkla iflas ettirir.
h: Estimate p, W and L honestly | Compute \(f^*\) | Bet a fraction of Kelly (half-Kelly is common) because the inputs are uncertain
h.tr: p, W ve L'yi dürüstçe tahmin et | \(f^*\)'ı hesapla | Girdiler belirsiz olduğu için Kelly'nin bir kısmını oyna (yarım Kelly yaygın)
e: [book] 55% win, ±1: EV = 0.10, \(f = (0.55 - 0.45)/1 = 0.1\). A lottery-like game with the same EV (win 999,999,999 with probability 0.00000011%) has \(f \approx 1 \times 10^{-10}\).
e.tr: [book] %55 kazanç, ±1: EV = 0,10, \(f = (0,55 - 0,45)/1 = 0,1\). Aynı EV'li piyango benzeri bir oyunda (0,00000011% olasılıkla 999.999.999 kazan) \(f \approx 1 \times 10^{-10}\).
r: Illustrative: a vol-selling strategy wins 1% 80% of the time and loses 5% 20% of the time: EV = −0.2%, so Kelly says zero, however attractive the hit rate looks.
r.tr: Örnek (temsili): bir vol satış stratejisi %80 olasılıkla %1 kazanıp %20 olasılıkla %5 kaybediyor: EV = −%0,2; isabet oranı ne kadar cazip görünse de Kelly sıfır der.
x: Needs known probabilities and payoffs; estimation error makes full Kelly too aggressive. Assumes independent repeated bets.
x.tr: Bilinen olasılık ve ödemeler gerektirir; tahmin hatası tam Kelly'yi fazla agresif yapar. Bağımsız ve tekrarlanan bahisler varsayar.
calc: p=0.55 "Win probability|Kazanma olasılığı"; W=1 "Win (fraction)|Kazanç (oran)"; L=1 "Loss (fraction)|Kayıp (oran)" => "Expected value per unit|Birim başına beklenen değer" = p*W-(1-p)*L ; "Kelly fraction f*|Kelly oranı f*" k = (p*W-(1-p)*L)/(W*L) ; "Growth per trade at f*|f*'da işlem başına büyüme" = (1+k*W)^p*(1-k*L)^(1-p)
also: spot | 9 | 171–173 | spot-09-002

@ sot-bayes | sot | 10 | 176–179 | sot-10-011,sot-10-012 | quant | model | exact
n: Bayes and the market maker's Kalman update
n.tr: Bayes ve piyasa yapıcının Kalman güncellemesi
f: P(F|E) = \frac{P(E|F)P(F)}{P(E|F)P(F) + P(E|F')P(F')}, \qquad S_{\text{new}} = S + k(S_b - S),\ \ k = \frac{\sigma_S^2}{\sigma_S^2 + \sigma_e^2}
v: k :: how far the value estimate moves toward the trade price (0 to 1) :: değer tahmininin işlem fiyatına ne kadar yaklaştığı (0–1)
v: \sigma_S :: uncertainty of our value estimate :: değer tahminimizin belirsizliği
v: \sigma_e :: how little we trust the trade's information (size-dependent) :: işlemin taşıdığı bilgiye ne kadar az güvendiğimiz (büyüklüğe bağlı)
w: How a quote should move after a trade: toward the traded price, by more when our own estimate is uncertain and the trade is informative.
w.tr: Bir işlemden sonra kotasyonun nasıl kayması gerektiği: işlem fiyatına doğru; kendi tahminimiz belirsiz ve işlem bilgi taşıyorsa daha fazla.
u: Information-based market making; avoiding the base-rate fallacy (the doctor example).
u.tr: Bilgi tabanlı piyasa yapıcılık; taban oranı yanılgısından kaçınmak (doktor örneği).
i: Being hit on your bid is evidence your price was too high. Weight that evidence by how much you trust it versus your prior. Uncertainty shrinks: \(\sigma_{S,\text{new}} = \sqrt{1-k}\,\sigma_S\).
i.tr: Alışına satılmak, fiyatının yüksek olduğuna dair kanıttır. Bu kanıtı önsel tahminine göre ne kadar güvendiğinle ağırlıklandır. Belirsizlik azalır: \(\sigma_{S,\text{new}} = \sqrt{1-k}\,\sigma_S\).
h: Set your value S and its uncertainty | Map trade size to \(\sigma_e = \sigma_S(T_{\max}/T - 1)\) | Update S and \(\sigma_S\) after each fill
h.tr: Değerin S'yi ve belirsizliğini belirle | İşlem büyüklüğünü \(\sigma_e = \sigma_S(T_{\max}/T - 1)\) ile eşle | Her işlemden sonra S'yi ve \(\sigma_S\)'yi güncelle
e: [book] Test 95% reliable, 5% of people sick: \(P(\text{sick}|+) = \frac{0.95 \times 0.05}{0.95 \times 0.05 + 0.05 \times 0.95} = 50\%\).
e.tr: [book] Test %95 güvenilir, insanların %5'i hasta: \(P(\text{hasta}|+) = \frac{0,95 \times 0,05}{0,95 \times 0,05 + 0,05 \times 0,95} = \%50\).
r: Illustrative: a 10-lot fill barely moves your mid; a fill at your maximum size moves it all the way to the traded price — size correlates with counterparty skill.
r.tr: Örnek (temsili): 10 lotluk bir işlem orta fiyatı zar zor oynatır; maksimum büyüklüğündeki bir işlem onu işlem fiyatına kadar taşır — büyüklük karşı tarafın becerisiyle ilişkilidir.
calc: S=100 "Value estimate|Değer tahmini"; sS=0.5 "Uncertainty σS|Belirsizlik σS"; Sb=99.6 "Trade price|İşlem fiyatı"; T=50 "Trade size|İşlem büyüklüğü"; Tm=100 "Max size|Maks. büyüklük" => "σe|σe" e = sS*(Tm/T-1) ; "k|k" k = sS^2/(sS^2+e^2) ; "New value|Yeni değer" = S+k*(Sb-S) ; "New uncertainty|Yeni belirsizlik" = sqrt(1-k)*sS

@ sot-ww | sot | 11 | 197–201 | sot-11-007,sot-11-009,sot-11-011,sot-11-012 | vol | hedge | exact
n: Hedging band with transaction costs (Whalley–Wilmott)
n.tr: İşlem maliyetli hedge bandı (Whalley–Wilmott)
f: \Delta = \frac{\partial V}{\partial S} \pm \left(\frac{3}{2}\,\frac{e^{-r(T-t)}\lambda S\Gamma^2}{\gamma}\right)^{1/3} \quad\Rightarrow\quad \text{band} \propto \Gamma^{2/3}
v: \lambda :: proportional transaction cost (\(tc = \lambda|N|S\)) :: oransal işlem maliyeti (\(tc = \lambda|N|S\))
v: \gamma :: risk aversion (exponential utility) :: risk kaçınması (üstel fayda)
w: How far delta may drift from the BSM delta before you rehedge, given costs and risk aversion.
w.tr: Maliyet ve risk kaçınması göz önüne alındığında, yeniden hedge etmeden önce delta'nın BSM delta'sından ne kadar uzaklaşabileceği.
u: Choosing when to hedge instead of hedging on a clock; scaling hedge bands across positions.
u.tr: Saate göre değil, ne zaman hedge edileceğini seçmek; hedge bantlarını pozisyonlar arasında ölçeklemek.
i: Hedging costs money each time; not hedging adds variance. The optimal compromise is a no-trade band that widens with costs and gamma and narrows with risk aversion. Zero costs give back continuous BSM hedging.
i.tr: Her hedge para tutar; hedge etmemek varyans ekler. En iyi uzlaşma, maliyet ve gamma ile genişleyen, risk kaçınmasıyla daralan bir işlem yapmama bandıdır. Sıfır maliyet sürekli BSM hedge'ine geri götürür.
h: Estimate cost λ and risk aversion γ (direct method: \(\gamma = 2(\mu - W_0)/\sigma^2\)) | Compute the half-width | Rehedge only when delta leaves the band, back to its edge
h.tr: Maliyet λ'yı ve risk kaçınması γ'yı tahmin et (doğrudan yöntem: \(\gamma = 2(\mu - W_0)/\sigma^2\)) | Yarı genişliği hesapla | Yalnızca delta bant dışına çıkınca, bandın kenarına kadar yeniden hedge et
e: [book] Gamma ratio 1,000/200 = 5 → band ratio \(5^{2/3} \approx 2.92\); Sinclair's own bands 2,000/700 ≈ 2.86 — consistent. Risk aversion for indifference between mean 20,000 / SD 5,000 and a certain 15,000: \(\gamma = 0.0004\).
e.tr: [book] Gamma oranı 1.000/200 = 5 → bant oranı \(5^{2/3} \approx 2,92\); Sinclair'in kendi bantları 2.000/700 ≈ 2,86 — tutarlı. Ortalama 20.000 / SS 5.000 ile kesin 15.000 arasında kayıtsız kalan için risk kaçınması: \(\gamma = 0,0004\).
r: Illustrative: you hedge a 500-gamma position at ±1,200 deltas; when the position grows to 2,000 gamma, scale the band by \(4^{2/3} \approx 2.5\) to about ±3,000.
r.tr: Örnek (temsili): 500 gamma'lık pozisyonu ±1.200 deltada hedge ediyorsun; pozisyon 2.000 gamma'ya büyüyünce bandı \(4^{2/3} \approx 2,5\) ile ölçekleyip yaklaşık ±3.000 yap.
x: Assumes costs are small relative to option value; loses the long/short gamma asymmetry of the full Hodges–Neuberger solution and centres the band on BSM delta. Parameters are hard to estimate.
x.tr: Maliyetlerin opsiyon değerine göre küçük olduğunu varsayar; tam Hodges–Neuberger çözümündeki long/short gamma asimetrisini kaybeder ve bandı BSM delta'sına ortalar. Parametreleri tahmin etmek zordur.
calc: B0=1200 "Current band (deltas)|Mevcut bant (delta)"; G0=500 "Current gamma|Mevcut gamma"; G1=2000 "New gamma|Yeni gamma" => "New band (deltas)|Yeni bant (delta)" = B0*(G1/G0)^(2/3)

@ sot-vegapnl | sot | 11 | 191–193, 203–212 | sot-11-001,sot-11-003,sot-11-015,sot-11-021 | vol | pnl | exact
n: Hedged option P/L: at expiry and when hedging at implied
n.tr: Hedge'li opsiyon K/Z'si: vadede ve implied'dan hedge ederken
f: P/L \approx \text{Vega}\,(\sigma_{\text{implied}} - \sigma_{\text{realized}}) \ (\text{short}), \qquad dP/L = \tfrac{1}{2}(\sigma_i^2 - \sigma_r^2)S^2\Gamma(\sigma_i)\,dt
v: \sigma_i, \sigma_r :: implied (hedge) vol and realised vol :: implied (hedge) vol'ü ve gerçekleşen vol
w: The expected profit of a delta-hedged option position is the vol edge times vega; when you hedge at implied vol the profit accrues smoothly in proportion to dollar gamma, so it is path dependent.
w.tr: Delta-hedge'li bir opsiyonun beklenen kârı vol avantajı çarpı vega'dır; implied vol'den hedge edildiğinde kâr dolar gamma ile orantılı biçimde yumuşakça birikir, yani yola bağımlıdır.
u: Estimating the payoff of a vol trade before costs and deciding which vol to hedge at.
u.tr: Bir vol işleminin maliyet öncesi getirisini tahmin etmek ve hangi vol'den hedge edileceğine karar vermek.
i: Hedging at realised vol locks the final profit but it swings along the way; hedging at implied keeps the daily marks smooth but the final total depends on where the stock spent its time (where gamma was).
i.tr: Gerçekleşen vol'den hedge etmek nihai kârı kilitler ama yolda dalgalanır; implied'dan hedge etmek günlük değerlemeyi yumuşak tutar ama nihai toplam hissenin zamanını nerede geçirdiğine (gamma'nın nerede olduğuna) bağlıdır.
h: Compute edge = implied − expected realised | Expected profit ≈ vega × edge | Subtract hedging costs (cross the spread each hedge)
h.tr: Avantaj = implied − beklenen gerçekleşen hesapla | Beklenen kâr ≈ vega × avantaj | Hedge maliyetlerini düş (her hedge'de spread'i geçersin)
e: [book] Short USD 1,000 vega at 50% with true vol 40% → USD 10,000 theoretical. Paying the USD 0.10 spread on each hedge (10,000 simulated paths): weekly 9,791, daily 9,220, twice daily 8,830, five times daily 7,952.
e.tr: [book] %50'den 1.000 USD vega short, gerçek vol %40 → teorik 10.000 USD. Her hedge'de 0,10 USD spread ödenirse (10.000 simüle yol): haftalık 9.791, günlük 9.220, günde iki kez 8.830, günde beş kez 7.952.
r: Illustrative: the transaction-cost table is the reason a retail-size vol seller with wide spreads rarely captures the theoretical edge.
r.tr: Örnek (temsili): geniş spread'lerle işlem yapan küçük ölçekli bir vol satıcısının teorik avantajı nadiren yakalamasının sebebi bu maliyet tablosudur.
calc: V=1000 "Vega|Vega"; si=50 "Implied (sold) %|Implied (satılan) %"; sr=40 "Realised %|Gerçekleşen %" => "Expected P/L before costs|Maliyet öncesi beklenen K/Z" = V*(si-sr)
also: spot | 1 | 25–27 | spot-01-003
also: spot | 6 | 105–106 | spot-06-001

@ sot-thetaexpiry | sot | 12 | 223–224 | sot-12-016 | vol | greeks | dirty
n: ATM value and theta near expiry
n.tr: Vadeye yakın ATM değer ve theta
f: C_{\text{ATM}} \approx 0.4\,S\sigma\sqrt{\tau}, \qquad \theta_{\text{daily}} \approx -\frac{S\sigma\,\varphi(0)}{2\sqrt{\tau}}\cdot\frac{1}{365}
v: \tau :: time to expiry in years :: vadeye kalan süre (yıl)
v: \varphi(0) :: normal density at zero ≈ 0.399 :: sıfırda normal yoğunluk ≈ 0,399
w: ATM value shrinks like \(\sqrt{\tau}\) while theta grows like \(1/\sqrt{\tau}\) — so quoted daily theta becomes misleading in the last days.
w.tr: ATM değer \(\sqrt{\tau}\) gibi küçülürken theta \(1/\sqrt{\tau}\) gibi büyür — bu yüzden son günlerde kote edilen günlük theta yanıltıcı olur.
u: Expiration-week trading: knowing that a one-day theta can exceed the option's whole value.
u.tr: Vade haftası trading'i: bir günlük theta'nın opsiyonun tüm değerini aşabileceğini bilmek.
i: Theta is a slope, quoted as a one-day change. When the curve is steep near expiry, the slope times one day overshoots what is actually left.
i.tr: Theta bir eğimdir, bir günlük değişim olarak kote edilir. Vadeye yakın eğri dikken eğim çarpı bir gün, gerçekte kalandan fazlasını gösterir.
h: Use value ≈ 0.4Sσ√τ to see what is left | Treat quoted theta with suspicion inside the last few days; reprice with a shorter time step instead
h.tr: Kalanı görmek için değer ≈ 0,4Sσ√τ kullan | Son birkaç gün içinde kote edilen theta'ya şüpheyle yaklaş; bunun yerine daha kısa zaman adımıyla yeniden fiyatla
e: [book] S = K = 100, implied 50%, zero rates (Figures 12.3–12.4): "with one day left" theta is −1.17 while the whole option is worth only 0.466. With the approximations above, quoted daily theta exceeds the remaining value once less than about half a day is left (\(\tau < 1/730\)).
e.tr: [book] S = K = 100, implied %50, sıfır faiz (Şekil 12.3–12.4): "bir gün kala" theta −1,17 iken opsiyonun tamamı yalnızca 0,466 eder. Yukarıdaki yaklaşımlarla, kote edilen günlük theta, yaklaşık yarım günden az kaldığında (\(\tau < 1/730\)) kalan değeri aşar.
r: Illustrative: a market maker short weekly ATM options sees a huge "theta" on Thursday; the actual decay to Friday's close is capped by the remaining premium.
r.tr: Örnek (temsili): haftalık ATM opsiyonlarda short olan bir piyasa yapıcı perşembe günü devasa bir "theta" görür; cuma kapanışına kadarki gerçek erime kalan primle sınırlıdır.
x: Driftless approximation for ATM; the theta figure is a derivative, not a forecast of tomorrow's change.
x.tr: ATM için driftsiz yaklaşımdır; theta rakamı bir türevdir, yarınki değişimin tahmini değildir.
also: ben | 2 | 41–44 | ben-02-004
calc: S=100 "Spot|Spot"; v=50 "Vol %|Vol %"; d=0.25 "Days to expiry|Vadeye gün" => "ATM value ≈|ATM değer ≈" = 0.4*S*v/100*sqrt(d/365) ; "Daily theta ≈|Günlük theta ≈" = -S*v/100*0.3989/(2*sqrt(d/365))/365 ; "Exact 1-day decay (BS, r = 0)|Tam 1 günlük erime (BS, r = 0)" = -S*((N(v/100*sqrt(d/365)/2)-N(-v/100*sqrt(d/365)/2))-(N(v/100*sqrt(max(d-1,0)/365)/2)-N(-v/100*sqrt(max(d-1,0)/365)/2)))
cmp: d ;; 0.25 ;; 30 ;; 2 ;; 3 ;; Exact = ATM value today minus ATM value one day later; below one day the formula overshoots the whole premium | Tam = bugünkü ATM değer eksi bir gün sonraki; bir günün altında formül primin tamamını aşar

@ sot-indexdelta | sot | 13 | 240–241 | sot-13-020 | eq | hedge | exact
n: Beta-weighted delta and gamma in index terms
n.tr: Endeks cinsinden beta ağırlıklı delta ve gamma
f: \Delta_I = \beta\,\Delta_A\,\frac{S_A}{S_I}, \qquad \Gamma_I = \beta^2\,\Gamma_A\left(\frac{S_A}{S_I}\right)^2
v: \beta :: beta of stock A to the index :: A hissesinin endekse betası
v: S_A, S_I :: stock and index (ETF/future) prices :: hisse ve endeks (ETF/vadeli) fiyatları
w: How many index units hedge a single-stock option position, and how its gamma looks in index terms.
w.tr: Tek hisse opsiyon pozisyonunu kaç endeks birimiyle hedge edeceğini ve gamma'sının endeks cinsinden nasıl göründüğünü gösterir.
u: Hedging a book of single-stock options with index futures or ETFs; aggregating risk to one underlying.
u.tr: Tek hisse opsiyon kitabını endeks vadelisi ya da ETF ile hedge etmek; riski tek dayanakta toplamak.
i: A 1% index move moves the stock by β%, i.e. by \(\beta S_A/100\) in price; convert that cash P/L into index units.
i.tr: Endeksteki %1'lik hareket hisseyi β% oynatır, yani fiyat olarak \(\beta S_A/100\); bu nakit K/Z'yi endeks birimine çevir.
h: Get β, stock delta (shares) and both prices | \(\Delta_I = \beta\Delta_A S_A/S_I\) | Short that many index units; gamma converts with \(\beta^2\)
h.tr: β'yı, hisse delta'sını (adet) ve iki fiyatı al | \(\Delta_I = \beta\Delta_A S_A/S_I\) | O kadar endeks birimi short'la; gamma \(\beta^2\) ile çevrilir
e: [book] \(S_A = 100\), β = 1.2, 1,000 shares of delta, index ETF at 100: a 1% index rise makes \(0.01 \times 1.2 \times 100 \times 1{,}000 = 1{,}200\); each ETF unit short loses 10 → hedge with 120 ETFs short.
e.tr: [book] \(S_A = 100\), β = 1,2, 1.000 hisselik delta, endeks ETF'si 100: endeksin %1 yükselişi \(0,01 \times 1,2 \times 100 \times 1.000 = 1.200\) kazandırır; her short ETF birimi 10 kaybettirir → 120 ETF short ile hedge.
r: Illustrative: a desk long calls on several BIST bank stocks hedges the aggregate beta-weighted delta with XU030 futures instead of each stock.
r.tr: Örnek (temsili): birkaç BİST banka hissesinde long call taşıyan bir masa, toplam beta ağırlıklı delta'yı her hisse yerine XU030 vadelisiyle hedge eder.
x: Leaves idiosyncratic risk unhedged; β and correlation are estimates. Vega needs a separate "vol beta".
x.tr: Hisseye özgü riski hedge'siz bırakır; β ve korelasyon tahmindir. Vega için ayrıca bir "vol beta" gerekir.
calc: b=1.2 "Beta|Beta"; D=1000 "Stock delta (shares)|Hisse delta (adet)"; SA=100 "Stock price|Hisse fiyatı"; SI=1000 "Index unit price|Endeks birim fiyatı" => "Index-equivalent delta (units)|Endeks eşdeğer delta (birim)" = b*D*SA/SI

@ sot-earlyex | sot | 13 | 244–247 | sot-13-026,sot-13-027 | vol | price | exact
n: Early exercise: interest threshold and critical strike
n.tr: Erken kullanım: faiz eşiği ve kritik strike
f: \text{Put: } rX^*T = P(X^*) - (X^* - S), \qquad \text{Put + call held: } rX^*T = C(X^*), \qquad \text{Call (dividend): } C(S - D, T-1) = S - X^*
w: An American put is worth exercising when the interest earned on the strike exceeds the option's remaining time value; a call when the dividend is worth more than its time value.
w.tr: Amerikan put'u, strike üzerinden kazanılacak faiz opsiyonun kalan zaman değerini aştığında kullanılmaya değer; call ise temettü zaman değerinden değerliyken.
u: Deciding exercise on deep ITM American options; finding the strike above which exercise pays.
u.tr: Derin ITM Amerikan opsiyonlarda kullanım kararı vermek; üstünde kullanımın kazandırdığı strike'ı bulmak.
i: Exercising a put gives you X now to invest; holding it keeps the vol (insurance) value. Compare the two.
i.tr: Put'u kullanmak sana X'i hemen yatırım için verir; tutmak ise vol (sigorta) değerini korur. İkisini karşılaştır.
h: Compute interest = X × r × days/365 | If the put trades less than that over intrinsic, exercise | For the full position, include the same-strike call you may need to buy
h.tr: Faiz = X × r × gün/365 hesapla | Put içsel değerin üstünde bundan az fiyatlanıyorsa kullan | Tüm pozisyon için almak zorunda kalabileceğin aynı strike'lı call'u da hesaba kat
e: [book] Underlying 100, 120 put, 30 days, 5%: interest \(120 \times 0.05 \times 30/365 = 0.49\) → exercise if the put is less than 49 cents over intrinsic.
e.tr: [book] Dayanak 100, 120 put, 30 gün, %5: faiz \(120 \times 0,05 \times 30/365 = 0,49\) → put içsel değerin 49 sent altından az üstündeyse kullan.
r: Illustrative: in a high-rate environment the threshold is large, so deep ITM American puts are exercised much earlier — the time value left must beat a big interest number.
r.tr: Örnek (temsili): yüksek faiz ortamında eşik büyüktür; bu yüzden derin ITM Amerikan put'lar çok daha erken kullanılır — kalan zaman değeri büyük bir faiz rakamını yenmek zorundadır.
x: The relevant rate is what you earn on short-sale proceeds; the book's CHK example shows many holders fail to exercise when they should.
x.tr: İlgili faiz, açığa satış gelirinden kazandığın faizdir; kitabın CHK örneği birçok sahibin gerektiğinde kullanmadığını gösterir.
calc: X=120 "Strike|Strike"; r=5 "Rate %|Faiz %"; d=30 "Days to expiry|Vadeye gün" => "Interest threshold (max time value to exercise)|Faiz eşiği (kullanım için maks. zaman değeri)" = X*r/100*d/365

@ sot-letf | sot | 2 | 8 | sot-02-002 | eq | pnl | exact
n: Leveraged ETF path decay
n.tr: Kaldıraçlı ETF yol erimesi
f: Y_T = Y_0\prod_{t}(1 + k\,r_t) \ne Y_0(1 + k\,R_{\text{total}})
v: k :: daily leverage (e.g. 2×) :: günlük kaldıraç (ör. 2×)
v: r_t :: daily return of the underlying :: dayanağın günlük getirisi
w: A daily-rebalanced leveraged fund does not deliver k times the period return; volatility erodes it.
w.tr: Günlük yeniden dengelenen kaldıraçlı bir fon, dönem getirisinin k katını vermez; volatilite onu aşındırır.
u: Understanding why leveraged/inverse products lose value in choppy markets even when the index ends flat.
u.tr: Kaldıraçlı/ters ürünlerin endeks yatay bitse bile dalgalı piyasalarda neden değer kaybettiğini anlamak.
i: Compounding k-times-larger daily returns: up then down by the same % always loses, and more so with leverage.
i.tr: k kat büyük günlük getirileri bileşiklemek: aynı % kadar yukarı sonra aşağı her zaman kaybettirir ve kaldıraçla daha fazla.
h: Compound the leveraged daily returns | Compare with k × the underlying's total return | The gap grows with vol and holding period
h.tr: Kaldıraçlı günlük getirileri bileşikle | Dayanağın toplam getirisinin k katıyla karşılaştır | Fark vol ve tutma süresiyle büyür
e: [book] X: 100 → 110 → 100. 2× fund Y: +20% → 120, then −18.18% → 98.18. X flat, Y −1.82%.
e.tr: [book] X: 100 → 110 → 100. 2× fon Y: +%20 → 120, sonra −%18,18 → 98,18. X yatay, Y −%1,82.
r: Illustrative: a client holding a 2× index product for a month of whipsaw trading asks why he lost money while the index is unchanged — this arithmetic is the answer.
r.tr: Örnek (temsili): bir ay boyunca testere gibi işlem gören bir piyasada 2× endeks ürünü tutan müşteri, endeks değişmezken neden para kaybettiğini soruyor — cevap bu aritmetik.
calc: k=2 "Leverage|Kaldıraç"; u=10 "Day 1 move %|1. gün hareket %" => "Day 2 move to return to start %|Başa dönmek için 2. gün %" d = 100*(1/(1+u/100)-1) ; "Leveraged fund after 2 days (from 100)|2 gün sonra kaldıraçlı fon (100'den)" = 100*(1+k*u/100)*(1+k*d/100)

@ sot-moments | sot | 14 | 253–262 | sot-14-001,sot-14-003,sot-14-004,sot-14-007 | quant | volest | exact
n: Sample skewness, kurtosis and robust dispersion
n.tr: Örnek çarpıklığı, basıklık ve sağlam dağılım ölçüleri
f: \gamma_1 = \frac{N}{(N-1)(N-2)}\sum\frac{(x_i - \bar{x})^3}{\sigma^3}, \qquad \gamma_2 = \frac{(N+1)N}{(N-1)(N-2)(N-3)}\sum\frac{(x_i - \bar{x})^4}{\sigma^4}, \qquad MAD = \text{median}(|x_i - x_{\text{median}}|)
w: Shape of a return distribution beyond its width: asymmetry (skew), tail weight (kurtosis), and outlier-resistant spread.
w.tr: Getiri dağılımının genişliğinin ötesindeki şekli: asimetri (çarpıklık), kuyruk ağırlığı (basıklık) ve aykırı değerlere dayanıklı yayılım.
u: Checking whether normal-distribution shortcuts (rule of 16, 0.8 × σ) can be trusted for an underlying; describing P/L distributions of strategies.
u.tr: Normal dağılım kısayollarına (16 kuralı, 0,8 × σ) bir dayanak için güvenilip güvenilemeyeceğini kontrol etmek; stratejilerin K/Z dağılımlarını tanımlamak.
i: Dividing by \(\sigma^3\) or \(\sigma^4\) makes the measures unit-free. Excess kurtosis (kurtosis − 3) is zero for a normal; option markets live in its tails.
i.tr: \(\sigma^3\) ya da \(\sigma^4\)'e bölmek ölçüleri birimsiz yapar. Fazla basıklık (basıklık − 3) normalde sıfırdır; opsiyon piyasaları onun kuyruklarında yaşar.
h: Compute mean and SD | Apply the sample-corrected formulas | Compare MAD-based and SD-based widths: a big gap flags outliers
h.tr: Ortalama ve SS'yi hesapla | Örnek düzeltmeli formülleri uygula | MAD ve SS bazlı genişlikleri karşılaştır: büyük fark aykırı değerleri işaret eder
e: [book] Distributions A = (−4, −3, 0, 3, 4) and B = (−5, 0, 0, 0, 5) have similar spread but different kurtosis — B's mass sits in the centre and the tails.
e.tr: [book] A = (−4, −3, 0, 3, 4) ve B = (−5, 0, 0, 0, 5) dağılımlarının yayılımı benzer ama basıklıkları farklı — B'nin kütlesi merkezde ve kuyruklarda.
r: Illustrative: daily returns of a stock with frequent limit moves show high kurtosis — the rule-of-16 vol understates the size of the days that matter.
r.tr: Örnek (temsili): sık tavan/taban hareketi yapan bir hissenin günlük getirileri yüksek basıklık gösterir — 16 kuralı vol'ü önemli günlerin büyüklüğünü olduğundan küçük gösterir.

@ sot-correl | sot | 15 | 263–265 | sot-15-001,sot-15-002,sot-15-006 | quant | rv | exact
n: Correlation and R²
n.tr: Korelasyon ve R²
f: r_{xy} = \frac{\sum_{i=1}^{N}(x_i - \bar{x})(y_i - \bar{y})}{(N-1)s_x s_y}, \qquad r_{xy}^2 = 1 - \frac{s_{x|y}^2}{s_y^2}
w: How tightly two series move together linearly, and how much of one's variance a linear fit on the other explains.
w.tr: İki serinin doğrusal olarak ne kadar sıkı birlikte hareket ettiği ve birinin varyansının ne kadarının diğerine doğrusal uyumla açıklandığı.
u: Hedge ratios, dispersion and pairs; reading "a stock's return is X% explained by the market".
u.tr: Hedge oranları, dispersiyon ve çiftler; "bir hissenin getirisinin %X'i piyasayla açıklanıyor" ifadesini okumak.
i: Correlation is covariance with the units removed. Anscombe's Quartet: four data sets with the same correlation and regression line look completely different — always plot.
i.tr: Korelasyon, birimleri atılmış kovaryanstır. Anscombe Dörtlüsü: aynı korelasyon ve regresyon doğrusuna sahip dört veri seti tamamen farklı görünür — her zaman çiz.
h: Use returns, not prices | Compute r and R² | Plot the scatter before trusting either
h.tr: Fiyat değil getiri kullan | r ve R²'yi hesapla | İkisine de güvenmeden önce dağılım grafiğini çiz
e: [book] All four Anscombe sets share the fitted line \(y = 3 + 0.5x\) and the same correlation, yet one is curved, one has an outlier, one is a vertical cluster.
e.tr: [book] Dört Anscombe setinin hepsi aynı \(y = 3 + 0,5x\) doğrusunu ve aynı korelasyonu paylaşır; yine de biri eğri, birinde aykırı değer var, biri dikey bir küme.
r: Illustrative: a bank stock with 0.8 correlation to the index has R² = 0.64 — 36% of its variance remains after an index hedge.
r.tr: Örnek (temsili): endekse 0,8 korelasyonlu bir banka hissesinin R²'si 0,64 — endeks hedge'inden sonra varyansının %36'sı kalır.
calc: r=0.8 "Correlation|Korelasyon" => "R²|R²" = r^2 ; "Variance left after linear hedge %|Doğrusal hedge sonrası kalan varyans %" = 100*(1-r^2)
