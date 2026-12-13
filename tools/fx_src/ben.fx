# Colin Bennett — Trading Volatility (2014). Source: the book's own text via the Delta Deck cards listed in each header.

@ ben-rule16 | ben | 2 | 41–44 | ben-02-004 | vol | volest | dirty
n: Rule of 16 — daily move to annual vol
n.tr: 16 kuralı — günlük hareketten yıllık vol'e
f: \sigma_{\text{annual}} \approx 16 \times |\text{typical daily \% move}|
fx: \sigma_{\text{annual}} = \sigma_{\text{daily}}\sqrt{252}, \qquad \sqrt{252} \approx 15.87
v: \sigma_{\text{annual}} :: annualised volatility (standard deviation of log returns) :: yıllıklandırılmış volatilite (log getirilerin standart sapması)
v: \sigma_{\text{daily}} :: standard deviation of daily returns :: günlük getirilerin standart sapması
v: 252 :: trading days per year used by the book :: kitabın kullandığı yıllık işlem günü sayısı
w: Translates "how much does it move per day" into the annualised vol number that option prices are quoted in. Weekly and monthly versions use \(\sqrt{52} \approx 7\) and \(\sqrt{12} \approx 3.5\).
w.tr: "Günde ne kadar oynuyor" sorusunu opsiyon fiyatlarının kote edildiği yıllık vol rakamına çevirir. Haftalık ve aylık versiyonlarda \(\sqrt{52} \approx 7\) ve \(\sqrt{12} \approx 3,5\) kullanılır.
u: Sanity-checking an implied vol against what the underlying is actually doing, before any model. One of Bennett's four option rules of thumb.
u.tr: Herhangi bir modele girmeden önce implied vol'ü dayanağın gerçekte yaptığı hareketle karşılaştırıp akıl sağlığı kontrolü yapmak. Bennett'in dört opsiyon pratik kuralından biri.
i: Variance adds up over independent days, so standard deviation grows with the square root of time. A year has about 252 trading days and \(\sqrt{252}\) is almost exactly 16, so one standard daily move times 16 is one standard yearly move.
i.tr: Birbirinden bağımsız günlerde varyans toplanır, bu yüzden standart sapma zamanın karekökü ile büyür. Bir yılda yaklaşık 252 işlem günü var ve \(\sqrt{252}\) neredeyse tam 16; yani tipik bir günlük hareketin 16 katı, tipik bir yıllık harekettir.
h: Take the typical (one standard deviation) daily % move | Multiply by 16 for annual vol (by 7 for weekly data, 3.5 for monthly) | Compare with the implied vol quoted on screen: implied far above → options look rich, far below → cheap
h.tr: Tipik (bir standart sapmalık) günlük % hareketi al | Yıllık vol için 16 ile çarp (haftalık veride 7, aylıkta 3,5) | Ekrandaki implied vol ile karşılaştır: implied çok üstteyse opsiyonlar pahalı, çok alttaysa ucuz görünür
e: [book] 1% a day ≈ 16% annual vol; 2% a day ≈ 32%. Exact: \(1\% \times \sqrt{252} = 15.87\%\).
e.tr: [book] Günde %1 ≈ yıllık %16 vol; günde %2 ≈ %32. Tam hesap: \(\%1 \times \sqrt{252} = \%15,87\).
r: Illustrative: an index has been moving about 1.5% a day. \(16 \times 1.5\% = 24\%\). If one-month implied is 35%, the market is pricing a lot more movement than is being realised — a short-vol desk would look at this, a hedger would ask why.
r.tr: Örnek (temsili): bir endeks günde yaklaşık %1,5 oynuyor. \(16 \times \%1,5 = \%24\). Bir aylık implied %35 ise piyasa gerçekleşenden çok daha fazla hareket fiyatlıyor — short vol masası buna bakar, hedge eden "neden?" diye sorar.
x: Assumes independent returns. With autocorrelation daily and weekly vol differ: in the book's 100% autocorrelation example 1% a day gives 15.9% daily-based vol but 36% weekly-based vol. Holidays and trading-hour gaps also distort it.
x.tr: Getirilerin bağımsız olduğunu varsayar. Otokorelasyon varsa günlük ve haftalık vol ayrışır: kitabın %100 otokorelasyon örneğinde günde %1, günlük veriden %15,9 ama haftalık veriden %36 vol verir. Tatiller ve seans boşlukları da bozar.
calc: d=1 "Typical daily move %|Tipik günlük hareket %" => "Annual vol, rule of 16 (%)|Yıllık vol, 16 kuralı (%)" = 16*d ; "Annual vol, exact √252 (%)|Yıllık vol, tam √252 (%)" = d*sqrt(252)
cmp: d ;; 0.2 ;; 5 ;; 1 ;; 2 ;; √252 = 15.87, so the rule of 16 overstates vol by a constant 0.8% | √252 = 15,87; 16 kuralı vol'ü sabit %0,8 fazla gösterir

@ ben-atm04 | ben | 2 | 41–44 | ben-02-004 | vol | price | dirty
n: ATM option ≈ 0.4 × σ × √T
n.tr: ATM opsiyon ≈ 0,4 × σ × √T
f: C_{\text{ATM}} \approx 0.4\,\sigma\sqrt{T} \;(\%\text{ of spot})
fx: C_{\text{ATM}} = S\,N(\sigma\sqrt{T}/2) - S\,N(-\sigma\sqrt{T}/2) \approx \frac{S\sigma\sqrt{T}}{\sqrt{2\pi}}
v: \sigma :: implied volatility (decimal) :: implied volatilite (ondalık)
v: T :: time to expiry in years :: vadeye kalan süre (yıl)
v: S :: spot (= strike for ATM) :: spot (ATM için = kullanım fiyatı)
w: The price of an at-the-money call or put as a percentage of spot, without a calculator. A straddle is twice that.
w.tr: Hesap makinesi olmadan, ATM bir call ya da put'un spotun yüzdesi olarak fiyatı. Straddle bunun iki katı.
u: Quoting, checking a broker's price, or converting a premium budget into a vol level on the spot.
u.tr: Anında kotasyon vermek, aracının fiyatını kontrol etmek ya da bir prim bütçesini hemen vol seviyesine çevirmek.
i: With zero rates and dividends the ATM option is worth \(S[N(\sigma\sqrt{T}/2) - N(-\sigma\sqrt{T}/2)]\). Near zero the normal density is \(1/\sqrt{2\pi} \approx 0.4\), so the bracket is about \(0.4\,\sigma\sqrt{T}\). The ATM price is linear in vol — this is why ATM vega is almost constant.
i.tr: Faiz ve temettü sıfırken ATM opsiyon \(S[N(\sigma\sqrt{T}/2) - N(-\sigma\sqrt{T}/2)]\) eder. Sıfır civarında normal yoğunluk \(1/\sqrt{2\pi} \approx 0,4\) olduğundan parantez yaklaşık \(0,4\,\sigma\sqrt{T}\). ATM fiyat vol'de doğrusaldır — ATM vega'nın neredeyse sabit olmasının sebebi bu.
h: Write vol as a decimal and T in years | Multiply \(0.4 \times \sigma \times \sqrt{T}\) to get % of spot, then times spot for points | For a nearby OTM strike, assume 50% delta: OTM call ≈ ATM − 0.5 × (K − S); the matching put ≈ ATM + 0.5 × (K − S)
h.tr: Vol'ü ondalık, T'yi yıl olarak yaz | \(0,4 \times \sigma \times \sqrt{T}\) ile spotun %'sini bul, spotla çarpıp puana çevir | Yakın bir OTM strike için %50 delta varsay: OTM call ≈ ATM − 0,5 × (K − S); aynı strike'taki put ≈ ATM + 0,5 × (K − S)
e: [book] 20% implied: one year ≈ 8%, three months ≈ \(0.4 \times 20\% \times 0.5 = 4\%\). Index 3000, 1Y ATM ≈ 240 points; 3200 call ≈ \(240 - 0.5 \times 200 = 140\), 3200 put ≈ \(240 + 100 = 340\).
e.tr: [book] %20 implied: bir yıl ≈ %8, üç ay ≈ \(0,4 \times \%20 \times 0,5 = \%4\). Endeks 3000, 1Y ATM ≈ 240 puan; 3200 call ≈ \(240 - 0,5 \times 200 = 140\), 3200 put ≈ \(240 + 100 = 340\).
r: Illustrative: someone offers you a 1-month ATM straddle on an index at 4.6% of spot. \(2 \times 0.4 \times \sigma \times \sqrt{1/12} = 4.6\%\) gives \(\sigma \approx 20\%\) — you know the implied before opening a pricer.
r.tr: Örnek (temsili): bir endekste 1 aylık ATM straddle'ı spotun %4,6'sına teklif ediyorlar. \(2 \times 0,4 \times \sigma \times \sqrt{1/12} = \%4,6\) → \(\sigma \approx \%20\); pricer açmadan implied'ı biliyorsun.
x: Assumes rates and dividends near zero (true ATM-forward). Breaks for long maturities or high vol where \(\sigma\sqrt{T}\) is large (the normal curve is no longer flat over the range), and the 50%-delta OTM shortcut only works for strikes close to spot.
x.tr: Faiz ve temettünün sıfıra yakın olduğunu (gerçek ATM-forward) varsayar. Uzun vade veya yüksek vol'de \(\sigma\sqrt{T}\) büyür, normal eğri o aralıkta düz kalmaz ve yaklaşım bozulur; %50 delta OTM kısayolu yalnızca spota yakın strike'larda çalışır.
calc: S=3000 "Spot|Spot"; v=20 "Implied vol %|Implied vol %"; T=1 "Years to expiry|Vadeye yıl" => "ATM ≈ (% of spot)|ATM ≈ (spotun %'si)" = 0.4*v*sqrt(T) ; "ATM ≈ (points)|ATM ≈ (puan)" = 0.4*v/100*sqrt(T)*S ; "Exact BS, r=q=0 (points)|Tam BS, r=q=0 (puan)" = S*(N(v/100*sqrt(T)/2)-N(-v/100*sqrt(T)/2)) ; "Straddle ≈ (points)|Straddle ≈ (puan)" = 0.8*v/100*sqrt(T)*S
cmp: v ;; 5 ;; 150 ;; 2 ;; 3 ;; Exact = Black-Scholes ATM call with r = q = 0 | Tam = r = q = 0 ile Black-Scholes ATM call
also: sot | 5 | 66–67 | sot-05-004

@ ben-hedgedpnl | ben | 2 | 45–48 | ben-02-006,ben-02-007 | vol | pnl | exact
n: Delta-hedged option P/L (gamma vs theta)
n.tr: Delta-hedge'li opsiyon K/Z (gamma'ya karşı theta)
f: \text{Daily P/L} = \delta\,\Delta S + \tfrac{\gamma}{2}\Delta S^2 + \theta\,\Delta t \;\;\Rightarrow\;\; \text{Hedged P/L} = \text{Dollar gamma} \times (\text{return}^2 - \sigma^2 dt)
v: \delta,\ \gamma,\ \theta :: option delta, gamma and theta :: opsiyonun delta, gamma ve theta'sı
v: \Delta S :: spot move over the day :: gün içindeki spot hareketi
v: \sigma :: implied vol the option was bought at :: opsiyonun alındığı implied vol
v: \text{Dollar gamma} :: \(\tfrac{1}{2}\gamma S^2\) — P/L per unit of squared return :: \(\tfrac{1}{2}\gamma S^2\) — karesel getiri başına K/Z
w: Splits one day of an option position into the delta part (removed by the hedge), the gamma part (earned on the squared move) and theta (paid for holding gamma).
w.tr: Bir opsiyon pozisyonunun bir günlük K/Z'sini delta kısmına (hedge ile silinir), gamma kısmına (hareketin karesinden kazanılır) ve theta'ya (gamma taşımanın bedeli) ayırır.
u: Understanding and attributing the daily P/L of a vol book; knowing what you are really betting on when you are long or short options and hedge the delta.
u.tr: Bir vol kitabının günlük K/Z'sini anlamak ve ayrıştırmak; opsiyon alıp/satıp delta'yı hedge ettiğinde gerçekte neye bahis yaptığını bilmek.
i: Once delta is hedged, only curvature is left. The gamma term grows with the square of the move, theta drains a fixed amount per day. At the implied vol the two balance exactly, so you win when the day's squared return beats \(\sigma^2 dt\) — double the move, four times the profit.
i.tr: Delta hedge'lendikten sonra elde yalnızca eğrilik kalır. Gamma terimi hareketin karesiyle büyür, theta her gün sabit bir tutar eritir. Implied vol seviyesinde ikisi tam dengelenir; günün karesel getirisi \(\sigma^2 dt\)'yi geçerse kazanırsın — hareket iki katına çıkarsa kâr dört katına çıkar.
h: Compute dollar gamma \(\tfrac{1}{2}\gamma S^2\) for the position | Each day compare the squared return with \(\sigma_{\text{implied}}^2/252\) | Sum the differences times dollar gamma to see whether realised vol is paying for the theta
h.tr: Pozisyonun dolar gamma'sını \(\tfrac{1}{2}\gamma S^2\) hesapla | Her gün karesel getiriyi \(\sigma_{\text{implied}}^2/252\) ile karşılaştır | Farkları dolar gamma ile çarpıp topla; gerçekleşen vol theta'yı ödüyor mu gör
e: Illustrative: dollar gamma = 1,000,000 (per unit squared return), implied 20% → daily breakeven move \(20\%/\sqrt{252} \approx 1.26\%\). A 2% day earns \(1{,}000{,}000 \times (0.02^2 - 0.2^2/252) \approx 241\); a flat day loses \(\approx 159\).
e.tr: Örnek: dolar gamma = 1.000.000 (karesel getiri başına), implied %20 → günlük başabaş hareket \(\%20/\sqrt{252} \approx \%1,26\). %2'lik bir gün \(1.000.000 \times (0,02^2 - 0,2^2/252) \approx 241\) kazandırır; yatay bir gün \(\approx 159\) kaybettirir.
r: Illustrative: a desk long index straddles and hedging delta at the close sees the P/L jump on a 3% day and bleed on quiet days. The formula tells the risk manager the bleed is theta, not a mistake.
r.tr: Örnek (temsili): endeks straddle'ı long olup delta'yı kapanışta hedge eden bir masa, %3'lük bir günde K/Z'nin sıçradığını, sakin günlerde eridiğini görür. Formül risk yöneticisine bu erimenin hata değil theta olduğunu söyler.
x: Taylor expansion: valid for small moves and continuous hedging. Large jumps add higher-order terms; vega, rates and dividends are ignored; dollar gamma itself moves with spot and time, so path matters.
x.tr: Taylor açılımıdır: küçük hareketlerde ve sürekli hedge'de geçerli. Büyük sıçramalar yüksek dereceli terimler ekler; vega, faiz ve temettü dışarıda kalır; dolar gamma'nın kendisi spot ve zamanla değiştiği için izlenen yol önemlidir.
calc: G=1000000 "Dollar gamma ½γS²|Dolar gamma ½γS²"; v=20 "Implied vol %|Implied vol %"; m=2 "Today's move %|Bugünkü hareket %" => "Breakeven daily move (%)|Başabaş günlük hareket (%)" = v/sqrt(252) ; "Hedged P/L today|Bugünkü hedge'li K/Z" = G*((m/100)^2-(v/100)^2/252)
also: sot | 5 | 78–80 | sot-05-016
also: spot | 1 | 25–27 | spot-01-003
also: pfe | 8 | 215–221 | c08-015,c08-016,c08-018,c08-020

@ ben-carry-diff | ben | 2 | 47–48 | ben-02-007 | vol | pnl | dirty
n: Vol carry ≈ realised − implied
n.tr: Vol carry ≈ gerçekleşen − implied
f: \text{P/L} \approx \text{const}\cdot dt \cdot \left(2x + \frac{x^2}{\sigma}\right) \approx \text{const}\cdot dt \cdot 2x, \qquad x = \sigma_{\text{realised}} - \sigma_{\text{implied}}
v: x :: realised minus implied vol :: gerçekleşen eksi implied vol
v: \sigma :: implied vol :: implied vol
w: Even though the hedged payout is variance-based, the daily carry of a long-option position is roughly proportional to the vol-point difference between realised and implied.
w.tr: Hedge'li getiri varyansa dayalı olsa da, long opsiyon pozisyonunun günlük carry'si kabaca gerçekleşen ile implied arasındaki vol puanı farkıyla orantılıdır.
u: Quick reading of whether a hedged long or short vol position is carrying positively: track realised minus implied in vol points.
u.tr: Hedge'li long ya da short vol pozisyonunun pozitif carry yapıp yapmadığını hızla okumak: gerçekleşen eksi implied'ı vol puanı olarak izle.
i: Dollar gamma is inversely proportional to vol, so dividing \((\sigma+x)^2 - \sigma^2\) by \(\sigma\) leaves \(2x\) plus a small \(x^2/\sigma\). Being 2 vol points over implied earns about the same whether implied is 15 or 30.
i.tr: Dolar gamma vol ile ters orantılıdır; \((\sigma+x)^2 - \sigma^2\)'yi \(\sigma\)'ya bölünce geriye \(2x\) ve küçük bir \(x^2/\sigma\) kalır. Implied 15 de olsa 30 da olsa, implied'ın 2 vol puanı üstünde gerçekleşmek kabaca aynı kazancı verir.
h: Estimate realised vol over the holding period | Subtract the implied you traded | Positive → long gamma is carrying; negative → short gamma is carrying
h.tr: Tutma dönemindeki gerçekleşen vol'ü tahmin et | İşlem yaptığın implied'ı çıkar | Pozitifse long gamma carry yapıyor; negatifse short gamma carry yapıyor
e: Illustrative: implied 20%, realised 23% → x = 3 points; the exact term \(2x + x^2/\sigma = 6 + 0.45\) is within 8% of the \(2x = 6\) approximation.
e.tr: Örnek: implied %20, gerçekleşen %23 → x = 3 puan; tam terim \(2x + x^2/\sigma = 6 + 0,45\), \(2x = 6\) yaklaşımından %8'den az sapar.
r: Illustrative: a trader short 1-month index vol at 18% sees realised running at 14%. The 4-point gap is her carry engine; if realised jumps to 25% the same arithmetic says the carry has flipped by 7 points.
r.tr: Örnek (temsili): 1 aylık endeks vol'ünü %18'den short olan bir trader gerçekleşenin %14'te seyrettiğini görüyor. 4 puanlık fark onun carry motoru; gerçekleşen %25'e sıçrarsa aynı aritmetik carry'nin 7 puan ters döndüğünü söyler.
x: Drops the \(x^2/\sigma\) term — large when the gap is big relative to implied (e.g. crash regimes). Also assumes constant dollar gamma, which changes with spot.
x.tr: \(x^2/\sigma\) terimini atar — fark implied'a göre büyükse (örneğin çöküş rejimlerinde) bu terim büyür. Ayrıca spotla değişen dolar gamma'yı sabit varsayar.

@ ben-varswap | ben | 2 | 53–54, 65–66, 250 | ben-02-011,ben-02-021,ben-08-012 | vol | conv | exact
n: Vol swap, variance swap and variance notional
n.tr: Vol swap, varyans swap ve varyans nominali
f: \text{Vol swap: } (\sigma_F - \sigma_S)\times\text{vega}, \qquad \text{Var swap: } (\sigma_F^2 - \sigma_S^2)\times\frac{\text{vega}}{2\sigma_S}
v: \sigma_F :: realised (future) vol over the swap's life :: swap süresince gerçekleşen vol
v: \sigma_S :: strike (traded level) of the swap :: swap'ın kullanım (işlem) seviyesi
v: \text{vega} :: vol notional — P/L per vol point near the strike :: vol nominali — strike civarında vol puanı başına K/Z
w: How the two products pay, and how to size a variance swap so that, for small moves around the strike, it has the same vega as a vol swap.
w.tr: İki ürünün nasıl ödediğini ve küçük hareketlerde vol swap ile aynı vega'yı taşıması için varyans swap'ın nasıl boyutlandırılacağını gösterir.
u: Sizing and comparing vol and variance swaps; knowing the maximum loss of a long variance swap.
u.tr: Vol ve varyans swap'ları boyutlandırmak ve karşılaştırmak; long varyans swap'ın maksimum zararını bilmek.
i: Variance is vol squared, so near the strike \(d(\sigma^2) = 2\sigma\,d\sigma\). Dividing vega by \(2\sigma_S\) makes one vol point of the variance swap worth the same as one vol point of the vol swap. Far from the strike variance is convex: it gains more when vol spikes and loses less when vol collapses.
i.tr: Varyans vol'ün karesidir; strike civarında \(d(\sigma^2) = 2\sigma\,d\sigma\). Vega'yı \(2\sigma_S\)'ye bölmek, varyans swap'ın bir vol puanını vol swap'ın bir vol puanına eşitler. Strike'tan uzakta varyans konvekstir: vol sıçrayınca daha çok kazanır, çökünce daha az kaybeder.
h: Decide the vega you want | Variance notional = vega / (2 × strike) | P/L at expiry = (realised² − strike²) × variance notional | Max loss for the long (realised → 0) = strike × vega / 2
h.tr: İstediğin vega'yı belirle | Varyans nominali = vega / (2 × strike) | Vadede K/Z = (gerçekleşen² − strike²) × varyans nominali | Long için maksimum zarar (gerçekleşen → 0) = strike × vega / 2
e: Illustrative: vega 100,000 at a 20 strike → variance notional 2,500. Realised 25: \((625 - 400) \times 2{,}500 = 562{,}500\), versus 500,000 on a vol swap. Realised 15: \(-437{,}500\) versus \(-500{,}000\).
e.tr: Örnek: 20 strike'ta vega 100.000 → varyans nominali 2.500. Gerçekleşen 25: \((625 - 400) \times 2.500 = 562.500\); vol swap'ta 500.000. Gerçekleşen 15: \(-437.500\); vol swap'ta \(-500.000\).
r: Illustrative: a fund wanting "100k per vol point" exposure to index vol buys a variance swap with 2,500 variance notional at a 20 strike, and knows in advance that a crash pays it more than a vol swap would.
r.tr: Örnek (temsili): endeks vol'üne "vol puanı başına 100 bin" pozisyon isteyen bir fon, 20 strike'ta 2.500 varyans nominalli varyans swap alır ve bir çöküşün ona vol swap'tan daha fazla ödeyeceğini baştan bilir.
x: The vega equivalence holds only for small moves around the strike (proof uses \(\sigma_F = \sigma + x\) with small x). Variance swaps on single stocks stopped trading after the credit crunch because of the short-tail risk.
x.tr: Vega eşdeğerliği yalnızca strike civarındaki küçük hareketlerde geçerli (ispat küçük x ile \(\sigma_F = \sigma + x\) kullanır). Tek hisse varyans swap'ları, short kuyruk riski yüzünden kredi krizinden sonra işlem görmez oldu.
calc: vega=100000 "Vega (vol notional)|Vega (vol nominali)"; K=20 "Strike (vol pts)|Strike (vol puanı)"; R=25 "Realised vol|Gerçekleşen vol" => "Variance notional|Varyans nominali" = vega/(2*K) ; "Var swap P/L|Var swap K/Z" = (R^2-K^2)*vega/(2*K) ; "Vol swap P/L|Vol swap K/Z" = (R-K)*vega ; "Long var max loss|Long var maks. zarar" = K*vega/2

@ ben-volconvexity | ben | 2 | 65–66 | ben-02-021 | vol | price | dirty
n: Vol swap ≈ var swap − convexity adjustment
n.tr: Vol swap ≈ var swap − konveksite düzeltmesi
f: c \approx \tfrac{1}{6}\,\omega^2 T \times \text{variance swap price} \times e^{rT}
v: c :: convexity gap between variance swap strike and vol swap strike :: varyans swap strike'ı ile vol swap strike'ı arasındaki konveksite farkı
v: \omega :: vol of vol :: vol'ün vol'ü
v: T :: maturity in years :: vade (yıl)
w: Why a vol swap strikes below the variance swap on the same underlying and maturity, and by roughly how much.
w.tr: Aynı dayanak ve vadede vol swap'ın neden varyans swap'tan düşük kote edildiğini ve kabaca ne kadar düşük olduğunu gösterir.
u: Pricing a vol swap off a variance swap quote, or judging whether a quoted gap is reasonable.
u.tr: Bir varyans swap kotasyonundan vol swap fiyatlamak ya da kote edilen farkın makul olup olmadığına karar vermek.
i: The square root is concave (Jensen): the expected value of realised vol is below the square root of expected variance. The more vol itself moves (ω) and the longer the time, the bigger the gap.
i.tr: Karekök fonksiyonu içbükeydir (Jensen): gerçekleşen vol'ün beklenen değeri, beklenen varyansın karekökünden küçüktür. Vol'ün kendisi ne kadar oynaklıysa (ω) ve süre ne kadar uzunsa fark o kadar büyür.
h: Take the variance swap strike in vol points | Estimate vol of vol for the maturity | Gap ≈ \(\omega^2 T \times \text{price}/6\); subtract from the variance strike | Simpler desk rule from the book: vol swap ≈ ATM-forward implied
h.tr: Varyans swap strike'ını vol puanı olarak al | O vade için vol'ün vol'ünü tahmin et | Fark ≈ \(\omega^2 T \times \text{fiyat}/6\); varyans strike'ından çıkar | Kitaptaki daha basit masa kuralı: vol swap ≈ ATM-forward implied
e: [book] Typical values (Figure 39) at 30% vol: 3M ω 85% gap 0.90; 6M ω 70% gap 1.23; 1Y ω 55% gap 1.51; 2Y ω 40% gap 1.60 vol points.
e.tr: [book] %30 vol'de tipik değerler (Şekil 39): 3A ω %85 fark 0,90; 6A ω %70 fark 1,23; 1Y ω %55 fark 1,51; 2Y ω %40 fark 1,60 vol puanı.
r: Illustrative: a dealer shows 1Y index variance at 30 and vol swap at 27. With ω = 55% the formula gives a gap near 1.5, so 3 points of gap suggests the vol swap is cheap or the dealer is charging heavily for vol-of-vol risk.
r.tr: Örnek (temsili): bir dealer 1Y endeks varyansını 30'dan, vol swap'ı 27'den gösteriyor. ω = %55 ile formül 1,5 civarı fark verir; 3 puanlık fark vol swap'ın ucuz olduğunu ya da dealer'ın vol-of-vol riski için yüksek ücret aldığını düşündürür.
x: Breaks when maturity and vol of vol are both large. Hedging vol of vol carries model risk, so quoted gaps include a risk premium.
x.tr: Vade ve vol'ün vol'ü ikisi birden büyükse bozulur. Vol of vol hedge'i model riski taşır, bu yüzden kote edilen farklar risk primi içerir.
calc: P=30 "Variance swap strike (vol pts)|Varyans swap strike (vol puanı)"; w=55 "Vol of vol %|Vol of vol %"; T=1 "Years|Yıl"; r=0 "Rate %|Faiz %" => "Convexity gap (vol pts)|Konveksite farkı (vol puanı)" c = (w/100)^2*T*P*exp(r/100*T)/6 ; "Vol swap ≈|Vol swap ≈" = P-c

@ ben-realvol | ben | 2 | 57–58 | ben-02-015 | vol | volest | exact
n: Realised vol as used in vol/var swaps
n.tr: Vol/var swap'larda kullanılan gerçekleşen vol
f: \sigma_F = 100\sqrt{\frac{252}{T_{\text{exp}}}\sum_{i=1}^{T}\left[\ln\frac{P_i}{P_{i-1}}\right]^2}
v: P_i :: closing price on day i :: i. gündeki kapanış fiyatı
v: T_{\text{exp}} :: expected number of trading days in the swap :: swap'taki beklenen işlem günü sayısı
w: The floating leg of a vol or variance swap: zero-mean, close-to-close realised vol in vol points.
w.tr: Vol ya da varyans swap'ın değişken bacağı: sıfır ortalamalı, kapanıştan kapanışa gerçekleşen vol (vol puanı).
u: Settling a swap, or marking how much variance has already accrued mid-life.
u.tr: Bir swap'ı kapatmak (settle) ya da vade ortasında ne kadar varyansın tahakkuk ettiğini işaretlemek.
i: No mean is subtracted: the squared log returns are simply added up. That makes variance additive over time — past variance plus future variance equals total variance — which is why these swaps behave like forwards on variance.
i.tr: Ortalama çıkarılmaz: karesel log getiriler doğrudan toplanır. Bu, varyansı zamanda toplanabilir yapar — geçmiş varyans + gelecek varyans = toplam varyans — ve bu swap'ların varyans üzerine forward gibi davranmasının sebebi budur.
h: Collect closes over the swap period | Sum the squared daily log returns | Annualise with 252 / expected days, take the square root, times 100
h.tr: Swap dönemindeki kapanışları topla | Günlük log getirilerin karelerini topla | 252 / beklenen gün ile yıllıklandır, karekök al, 100 ile çarp
e: Illustrative: over 21 expected days the squared log returns sum to 0.0042 → \(\sigma_F = 100\sqrt{252/21 \times 0.0042} = 22.4\).
e.tr: Örnek: 21 beklenen günde karesel log getirilerin toplamı 0,0042 → \(\sigma_F = 100\sqrt{252/21 \times 0,0042} = 22,4\).
r: Illustrative: halfway through a 3-month variance swap struck at 20, realised so far is 26. Because variance adds, the remaining half only needs about 11.1 realised for the swap to finish at 20 (\(\sqrt{2 \times 400 - 676}\)) — the past is locked in.
r.tr: Örnek (temsili): 20'den yapılmış 3 aylık bir varyans swap'ın yarısında şimdiye kadar gerçekleşen 26. Varyans toplandığı için kalan yarıda swap'ın 20'de bitmesine yaklaşık 11,1 gerçekleşen yeter (\(\sqrt{2 \times 400 - 676}\)) — geçmiş kilitlenmiştir.
x: Market conventions (dividend adjustment, disruption days, caps on single-stock variance) are set in each contract; this is the book's generic definition.
x.tr: Piyasa konvansiyonları (temettü düzeltmesi, kesinti günleri, tek hisse varyans tavanı) her sözleşmede ayrıca tanımlanır; bu kitabın genel tanımıdır.
calc: s=0.0042 "Sum of squared log returns|Karesel log getiri toplamı"; Tx=21 "Expected trading days|Beklenen işlem günü" => "Realised vol (vol pts)|Gerçekleşen vol (vol puanı)" = 100*sqrt(252/Tx*s)

@ ben-addvar | ben | 8 | 233–234 | ben-08-003,ben-02-016 | vol | volest | exact
n: Variance is additive (zero-mean)
n.tr: Varyans toplanabilir (sıfır ortalama)
f: \sigma_{\text{total}}^2 = \frac{N_1}{N}\sigma_1^2 + \frac{N_2}{N}\sigma_2^2
v: N_1, N_2 :: days in the first and second period :: birinci ve ikinci dönemdeki gün sayısı
v: \sigma_1, \sigma_2 :: annualised vol in each period :: her dönemdeki yıllık vol
w: Total realised variance over a period is the day-weighted average of the variances of its sub-periods, if the mean return is taken as zero.
w.tr: Ortalama getiri sıfır kabul edilirse, bir dönemin toplam gerçekleşen varyansı alt dönem varyanslarının gün ağırlıklı ortalamasıdır.
u: Marking a variance swap mid-life, splitting vol around an event, building forward vol and jump vol.
u.tr: Bir varyans swap'ı vade ortasında işaretlemek, bir olay etrafında vol'ü bölmek, forward vol ve jump vol kurmak.
i: Squared returns just add. With a mean subtracted they would not, because the mean of the whole period differs from the means of the parts — that is why practitioners assume zero drift.
i.tr: Karesel getiriler doğrudan toplanır. Ortalama çıkarılsaydı toplanmazdı, çünkü tüm dönemin ortalaması parçaların ortalamasından farklıdır — pratisyenlerin sıfır drift varsaymasının sebebi bu.
h: Weight each sub-period's variance by its share of days | Add | Take the square root for total vol — or solve for an unknown sub-period vol
h.tr: Her alt dönemin varyansını gün payıyla ağırlıklandır | Topla | Toplam vol için karekök al — ya da bilinmeyen bir alt dönem vol'ünü çöz
e: Illustrative: 30 days at 26 and 33 days still to come; a swap struck at 20 over 63 days needs \(\sigma_2 = \sqrt{(63 \times 400 - 30 \times 676)/33} \approx 12.2\) for the rest.
e.tr: Örnek: 30 gün 26'dan gerçekleşmiş, 33 gün kaldı; 63 günlük 20 strike'lı swap'ın başabaşı için kalan dönemde \(\sigma_2 = \sqrt{(63 \times 400 - 30 \times 676)/33} \approx 12,2\) gerekir.
r: Illustrative: a structurer explaining to a client why the variance swap they bought at 20 is deep in the money after a volatile first month — the past variance is locked in.
r.tr: Örnek (temsili): bir structurer, müşterinin 20'den aldığı varyans swap'ın oynak ilk aydan sonra neden derin kârda olduğunu anlatıyor — geçmiş varyans kilitlenmiş durumda.
x: Requires the zero-mean convention; with large drifts the sample-variance version is not additive.
x.tr: Sıfır ortalama konvansiyonunu gerektirir; büyük drift varsa örnek varyansı versiyonu toplanabilir değildir.
calc: N1=30 "Days elapsed|Geçen gün"; s1=26 "Vol so far|Şimdiye kadarki vol"; N=63 "Total days|Toplam gün"; K=20 "Strike|Strike" => "Vol needed for the rest to finish at strike|Kalan dönemde strike'a bitmek için gereken vol" = sqrt((N*K^2-N1*s1^2)/(N-N1))

@ ben-varopt | ben | 2 | 68–70 | ben-02-023,ben-02-024 | vol | price | exact
n: Options on variance — payoff and breakevens
n.tr: Varyans üzerine opsiyon — ödeme ve başabaşlar
f: \max(\sigma_F^2 - \sigma_K^2, 0)\times\frac{\text{vega}}{2\sigma_S}, \qquad \sigma_{\text{call BE}} = \sqrt{\sigma_K^2 + 2\sigma_S P}, \quad \sigma_{\text{put BE}} = \sqrt{\sigma_K^2 - 2\sigma_S P}
v: \sigma_K :: strike of the option on variance (vol points) :: varyans opsiyonunun strike'ı (vol puanı)
v: \sigma_S :: current variance swap level :: güncel varyans swap seviyesi
v: P :: premium in vol points :: vol puanı cinsinden prim
w: Where an option on variance breaks even — always closer to the strike than the "strike ± premium" of an option on vol.
w.tr: Varyans opsiyonunun nerede başabaş olduğu — vol opsiyonundaki "strike ± prim"den her zaman strike'a daha yakındır.
u: Evaluating calls and puts on realised variance; converting premium quotes (variance points = \(2\sigma_S\) × vol points).
u.tr: Gerçekleşen varyans üzerine call ve put'ları değerlendirmek; prim kotasyonlarını çevirmek (varyans puanı = \(2\sigma_S\) × vol puanı).
i: The payoff is in variance, which is convex in vol, so a call on variance gains faster above the strike and needs less vol to repay its premium.
i.tr: Ödeme varyans cinsinden ve varyans vol'de konvekstir; bu yüzden varyans call'u strike üstünde daha hızlı kazanır ve primini geri ödemek için daha az vol gerekir.
h: Convert the premium to vol points | Call breakeven = \(\sqrt{\sigma_K^2 + 2\sigma_S P}\); put breakeven = \(\sqrt{\sigma_K^2 - 2\sigma_S P}\) | Compare with \(\sigma_K \pm P\)
h.tr: Primi vol puanına çevir | Call başabaşı = \(\sqrt{\sigma_K^2 + 2\sigma_S P}\); put başabaşı = \(\sqrt{\sigma_K^2 - 2\sigma_S P}\) | \(\sigma_K \pm P\) ile karşılaştır
e: Illustrative: strike 25, variance swap 20, premium 2 vol points → call breakeven \(\sqrt{625 + 80} = 26.55\) (vs 27); put on strike 25 breakeven \(\sqrt{625 - 80} = 23.35\) (vs 23).
e.tr: Örnek: strike 25, varyans swap 20, prim 2 vol puanı → call başabaşı \(\sqrt{625 + 80} = 26,55\) (27 yerine); 25 strike'lı put başabaşı \(\sqrt{625 - 80} = 23,35\) (23 yerine).
r: Illustrative: a hedge fund buying a call on 6-month index variance as tail protection checks that its breakeven is under the vol level it expects in a sell-off.
r.tr: Örnek (temsili): kuyruk koruması olarak 6 aylık endeks varyansı üzerine call alan bir hedge fon, başabaşın bir satış dalgasında beklediği vol seviyesinin altında olduğunu kontrol eder.
x: Put-call parity for options on variance uses the variance swap price; the underlying is realised variance, so the option is Asian-like and has its own skew and term structure.
x.tr: Varyans opsiyonlarında put-call paritesi varyans swap fiyatını kullanır; dayanak gerçekleşen varyans olduğu için opsiyon Asya tipine benzer ve kendine özgü skew ve vade yapısı vardır.
calc: K=25 "Strike (vol pts)|Strike (vol puanı)"; S=20 "Variance swap level|Varyans swap seviyesi"; P=2 "Premium (vol pts)|Prim (vol puanı)" => "Call breakeven|Call başabaşı" = sqrt(K^2+2*S*P) ; "Put breakeven|Put başabaşı" = sqrt(K^2-2*S*P) ; "Premium in variance pts|Varyans puanı cinsinden prim" = 2*S*P

@ ben-dischedge | ben | 3 | 93–95 | ben-03-013 | vol | risk | dirty
n: Discrete hedging error
n.tr: Kesikli hedge hatası
f: \sigma_{P\&L} \approx \sigma \times \text{vega} \times \sqrt{\frac{\pi}{4N}}
v: N :: number of rehedges per year :: yıllık yeniden hedge sayısı
v: \sigma :: volatility :: volatilite
v: \text{vega} :: position vega :: pozisyon vega'sı
w: How noisy the P/L of a delta-hedged option is when you hedge N times a year instead of continuously, even if you knew the right vol.
w.tr: Doğru vol'ü bilsen bile, sürekli değil de yılda N kez hedge ettiğinde delta-hedge'li opsiyon K/Z'sinin ne kadar gürültülü olduğu.
u: Choosing hedge frequency and understanding why a cheap option can still lose money.
u.tr: Hedge sıklığını seçmek ve ucuz alınmış bir opsiyonun neden yine de zarar ettirebileceğini anlamak.
i: The error shrinks with the square root of the number of hedges: quadruple the frequency to halve the noise. The noise is independent of whether the option was cheap or dear.
i.tr: Hata, hedge sayısının kareköküyle azalır: gürültüyü yarıya indirmek için sıklığı dört katına çıkar. Gürültü, opsiyonun ucuz ya da pahalı alınmış olmasından bağımsızdır.
h: Compute position vega | Pick N (e.g. 252 for daily) | Expected one-sigma P/L noise ≈ \(\sigma \times \text{vega} \times \sqrt{\pi/(4N)}\) — compare with the edge you think you have
h.tr: Pozisyon vega'sını hesapla | N'yi seç (günlük için 252) | Beklenen bir sigmalık K/Z gürültüsü ≈ \(\sigma \times \text{vega} \times \sqrt{\pi/(4N)}\) — sahip olduğunu düşündüğün avantajla karşılaştır
e: Illustrative: vega 50,000 per point, σ = 20 points, daily hedging → \(20 \times 50{,}000 \times \sqrt{\pi/1008} \approx 55{,}800\) of noise; hedging four times a day halves it.
e.tr: Örnek: puan başına 50.000 vega, σ = 20 puan, günlük hedge → \(20 \times 50.000 \times \sqrt{\pi/1008} \approx 55.800\) gürültü; günde dört kez hedge yarıya indirir.
r: Illustrative: you bought vol 2 points cheap on a 50k-vega position (100k of edge). With daily hedging the noise is about 56k, so there is a real chance of losing even though the trade was right.
r.tr: Örnek (temsili): 50 bin vega'lık pozisyonda vol'ü 2 puan ucuz aldın (100 bin avantaj). Günlük hedge'de gürültü yaklaşık 56 bin; işlem doğru olsa bile zarar etme ihtimali gerçek.
x: Breaks at very high frequencies: close-to-open gaps (markets are not open 24/7) are noise no hedging frequency removes. Assumes known, constant vol.
x.tr: Çok yüksek frekanslarda bozulur: kapanış-açılış boşlukları (piyasalar 7/24 açık değil) hiçbir hedge sıklığının silemeyeceği gürültüdür. Vol'ün bilinen ve sabit olduğunu varsayar.
calc: s=20 "Vol (vol pts)|Vol (vol puanı)"; vega=50000 "Vega per vol pt|Vol puanı başına vega"; N=252 "Hedges per year|Yıllık hedge sayısı" => "P/L standard deviation|K/Z standart sapması" = s*vega*sqrt(pi/(4*N))
also: sot | 11 | 207–208 | sot-11-018

@ ben-fwdvol | ben | 4 | 103–104, 106–108 | ben-04-004,ben-04-006,ben-04-017 | vol | fwd | exact
n: Forward volatility from two implied vols
n.tr: İki implied vol'den forward volatilite
f: \sigma_{12} = \sqrt{\frac{\sigma_2^2 T_2 - \sigma_1^2 T_1}{T_2 - T_1}}
v: \sigma_1, \sigma_2 :: implied vols to \(T_1\) and \(T_2\) :: \(T_1\) ve \(T_2\) vadelerine implied vol
v: \sigma_{12} :: vol between \(T_1\) and \(T_2\) :: \(T_1\) ile \(T_2\) arasındaki vol
w: The vol the market implies for a future period, from additive variance.
w.tr: Toplanabilir varyanstan, piyasanın gelecekteki bir dönem için ima ettiği vol.
u: Pricing forward-starting options and variance swaps; spotting where the term structure is rich or cheap; replicating a forward variance swap with two swaps (\(N_1/N_2 = T_1/T_2\)).
u.tr: Forward başlangıçlı opsiyon ve varyans swap fiyatlamak; vade yapısının nerede pahalı/ucuz olduğunu görmek; iki swap ile forward varyans swap replikasyonu (\(N_1/N_2 = T_1/T_2\)).
i: Total variance to \(T_2\) = variance to \(T_1\) + variance in between. Subtract and divide by the gap in time.
i.tr: \(T_2\)'ye kadar toplam varyans = \(T_1\)'e kadar varyans + aradaki varyans. Çıkar ve aradaki süreye böl.
h: Square each vol and multiply by its time | Subtract the near from the far | Divide by \(T_2 - T_1\) and take the square root | If the result is imaginary the term structure is arbitrageable
h.tr: Her vol'ün karesini kendi süresiyle çarp | Uzaktan yakını çıkar | \(T_2 - T_1\)'e bölüp karekök al | Sonuç sanal çıkarsa vade yapısında arbitraj vardır
e: [book] \(\sigma_{12} = \sqrt{(0.206^2 \times 2 - 0.20^2 \times 1)/1} = \sqrt{0.04487} \approx 21.2\%\).
e.tr: [book] \(\sigma_{12} = \sqrt{(0,206^2 \times 2 - 0,20^2 \times 1)/1} = \sqrt{0,04487} \approx \%21,2\).
r: Illustrative weekly exercise in the book's spirit: from 1M and 2M ATM implieds on an index (e.g. XU030 if quotes exist), compute the 1M→2M forward vol and compare it with the current 1M — a forward far above spot vol is what a calendar spread trades.
r.tr: Kitabın ruhuna uygun haftalık egzersiz: bir endeksin (kotasyon varsa XU030) 1A ve 2A ATM implied'larından 1A→2A forward vol'ü hesapla ve bugünkü 1A ile karşılaştır — spot vol'ün çok üstündeki forward, takvim spread'inin işlem yaptığı şeydir.
x: For forward-starting options the book prefers the constant smile rule to sticky-delta or plain ATM forward vol, which usually underprice. Skew is not captured by one ATM forward vol.
x.tr: Forward başlangıçlı opsiyonlar için kitap, genelde düşük fiyatlayan sticky-delta ya da düz ATM forward vol yerine sabit smile kuralını tercih eder. Tek bir ATM forward vol skew'i yakalamaz.
calc: s1=20 "Near vol %|Yakın vol %"; T1=1 "Near T (y)|Yakın T (yıl)"; s2=20.6 "Far vol %|Uzak vol %"; T2=2 "Far T (y)|Uzak T (yıl)" => "Forward vol %|Forward vol %" = sqrt((s2^2*T2-s1^2*T1)/(T2-T1)) ; "Near notional / far notional|Yakın nominal / uzak nominal" = T1/T2
also: sot | 8 | 145 | sot-08-012
also: tal | 9 | 154–155 | tal-09-007
also: tal | 19 | 343–346 | tal-19-013
also: pfe | 17 | 520–521 | c17-011

@ ben-margrabe | ben | 5 | 144–145 | ben-05-007 | multi | price | exact
n: Outperformance (spread) vol — Margrabe
n.tr: Outperformance (spread) vol'ü — Margrabe
f: \sigma_{A-B} = \sqrt{\sigma_A^2 + \sigma_B^2 - 2\rho\,\sigma_A\sigma_B}
v: \sigma_A, \sigma_B :: vols of the two assets :: iki varlığın vol'ü
v: \rho :: correlation between them :: aralarındaki korelasyon
w: The vol that prices an option on A outperforming B.
w.tr: A'nın B'den daha iyi performans göstermesi üzerine opsiyonu fiyatlayan vol.
u: Pricing outperformance options and relative-value structures; seeing why they are short correlation.
u.tr: Outperformance opsiyonlarını ve göreli değer yapılarını fiyatlamak; neden short korelasyon olduklarını görmek.
i: The more the two assets move together, the less the gap between them moves. Equal vols with 50% correlation give a spread vol equal to each vol.
i.tr: İki varlık ne kadar birlikte hareket ederse aralarındaki fark o kadar az oynar. Eşit vol ve %50 korelasyon, her birinin vol'üne eşit spread vol'ü verir.
h: Plug both vols and the correlation | Use the result as the vol in a Black-type formula for \(\max(r_A - r_B, 0)\)
h.tr: İki vol'ü ve korelasyonu yerleştir | Sonucu \(\max(r_A - r_B, 0)\) için Black tipi formülde vol olarak kullan
e: [book] With \(\sigma_A = \sigma_B = \sigma\) and \(\rho = 50\%\): \(\sigma_{A-B} = \sqrt{2\sigma^2 - \sigma^2} = \sigma\).
e.tr: [book] \(\sigma_A = \sigma_B = \sigma\) ve \(\rho = \%50\) ile: \(\sigma_{A-B} = \sqrt{2\sigma^2 - \sigma^2} = \sigma\).
r: Illustrative: a bank vs. bank-index outperformance option with 30% and 22% vols and 80% correlation has spread vol \(\approx 18\%\) — cheap, which is why the book says these trade on highly correlated pairs.
r.tr: Örnek (temsili): %30 ve %22 vol'lü, %80 korelasyonlu bir banka hissesi / banka endeksi outperformance opsiyonunun spread vol'ü \(\approx \%18\) — ucuz; kitabın bu ürünlerin yüksek korelasyonlu çiftlerde işlem gördüğünü söylemesinin sebebi bu.
x: Uses a single constant correlation; correlation is unstable and tends to fall exactly when the spread moves most.
x.tr: Tek ve sabit bir korelasyon kullanır; korelasyon kararsızdır ve tam da spread'in en çok oynadığı anda düşme eğilimindedir.
calc: a=30 "Vol A %|Vol A %"; b=22 "Vol B %|Vol B %"; rho=0.8 "Correlation|Korelasyon" => "Spread vol %|Spread vol %" = sqrt(a^2+b^2-2*rho*a*b)

@ ben-contingent | ben | 5 | 148 | ben-05-009 | multi | price | dirty
n: Contingent premium ≈ vanilla / probability of touch
n.tr: Koşullu prim ≈ vanilla / dokunma olasılığı
f: \text{Contingent premium} \approx \frac{\text{vanilla premium}}{P(\text{spot trades through the strike during the life})}
w: Roughly how big the premium of a "pay only if needed" option is.
w.tr: "Yalnızca gerekirse öde" tipi bir opsiyonun priminin kabaca ne kadar büyük olduğu.
u: Evaluating zero-upfront protection (most often an OTM one-year put) whose premium is paid only if spot reaches the strike.
u.tr: Primi yalnızca spot strike'a ulaşırsa ödenen, peşin ücretsiz korumayı (çoğunlukla bir yıllık OTM put) değerlendirmek.
i: Expected payment must equal the vanilla price, and you only pay with probability P, so the amount paid is the vanilla divided by P.
i.tr: Beklenen ödeme vanilla fiyatına eşit olmalı; ödemeyi yalnızca P olasılıkla yaptığın için ödenen tutar vanilla bölü P'dir.
h: Price the vanilla | Estimate the probability that spot touches the strike before expiry | Divide
h.tr: Vanilla'yı fiyatla | Spotun vadeden önce strike'a dokunma olasılığını tahmin et | Böl
e: Illustrative: an 80% one-year put costs 3% and the chance of touching 80% is 25% → contingent premium ≈ 12%, paid the moment the index first closes below 80%.
e.tr: Örnek: %80'lik bir yıllık put %3 tutuyor ve %80'e dokunma olasılığı %25 → koşullu prim ≈ %12; endeks ilk kez %80 altında kapandığında ödenir.
r: Illustrative: a pension fund that wants crash protection but cannot show a premium line in calm years; the book calls the structure a kind of "crash put".
r.tr: Örnek (temsili): çöküş koruması isteyen ama sakin yıllarda prim gideri göstermek istemeyen bir emeklilik fonu; kitap bu yapıya bir tür "çöküş put'u" der.
x: Ignores discounting and the timing of the payment; the triggered premium is usually larger than the put's payout unless the fall continues well below the strike.
x.tr: İskontoyu ve ödemenin zamanlamasını yok sayar; tetiklenen prim, düşüş strike'ın epey altına devam etmedikçe genellikle put'un ödemesinden büyüktür.
calc: V=3 "Vanilla premium %|Vanilla prim %"; p=25 "Probability of touch %|Dokunma olasılığı %" => "Contingent premium %|Koşullu prim %" = V/(p/100)

@ ben-composite | ben | 5 | 149–151 | ben-05-010,ben-05-011 | fx | price | exact
n: Composite and quanto adjustments
n.tr: Composite ve quanto düzeltmeleri
f: \sigma_{\text{Payout}} = \sqrt{\sigma_{\text{Sec}}^2 + \sigma_{FX}^2 + 2\rho\,\sigma_{\text{Sec}}\sigma_{FX}}, \qquad c_{\text{Quanto}} = r_{\text{Sec}} - d - \rho\,\sigma_{\text{Sec}}\sigma_{FX}
v: \sigma_{\text{Sec}} :: vol of the security in its own currency :: menkulün kendi para birimindeki vol'ü
v: \sigma_{FX} :: FX vol :: kur vol'ü
v: \rho :: correlation between security and FX :: menkul ile kur arasındaki korelasyon
v: d :: dividend yield :: temettü verimi
w: Composite: the vol of a foreign stock measured in your currency. Quanto: the drift adjustment when the payout is the foreign return paid in your currency at a fixed rate.
w.tr: Composite: yabancı bir hissenin senin para birimine çevrilmiş vol'ü. Quanto: ödeme, yabancı getirinin sabit kurla senin para biriminde ödenmesi olduğunda drift düzeltmesi.
u: Pricing options on foreign underlyings for a domestic investor; understanding the correlation exposure (composite is long correlation, quanto's value depends on the sign of ρ).
u.tr: Yerli yatırımcı için yabancı dayanaklı opsiyon fiyatlamak; korelasyon pozisyonunu anlamak (composite long korelasyondur, quanto'nun değeri ρ'nun işaretine bağlıdır).
i: Composite: your return is stock return plus FX return, so their variances and covariance add. Quanto: the dealer hedging the fixed-rate payout loses or gains on FX in proportion to ρ, which shows up as a shift in carry: dividend yield effectively rises by \(\rho\sigma_{\text{Sec}}\sigma_{FX}\).
i.tr: Composite: senin getirin hisse getirisi + kur getirisi; varyanslar ve kovaryans toplanır. Quanto: sabit kurlu ödemeyi hedge eden dealer kurdan ρ ile orantılı kazanır ya da kaybeder; bu carry'de kayma olarak görünür: temettü verimi fiilen \(\rho\sigma_{\text{Sec}}\sigma_{FX}\) kadar artar.
h: Composite: compute payout vol, then use payout-currency rate | Quanto: keep the security vol, replace carry with \(r - d - \rho\sigma_{\text{Sec}}\sigma_{FX}\) (equivalently \(d_{\text{Quanto}} = d + \rho\sigma_{\text{Sec}}\sigma_{FX}\))
h.tr: Composite: ödeme vol'ünü hesapla, sonra ödeme para biriminin faizini kullan | Quanto: menkul vol'ünü koru, carry'yi \(r - d - \rho\sigma_{\text{Sec}}\sigma_{FX}\) ile değiştir (eşdeğeri \(d_{\text{Quanto}} = d + \rho\sigma_{\text{Sec}}\sigma_{FX}\))
e: Illustrative: stock vol 25%, FX vol 12%, ρ = 0.3 → composite vol \(\sqrt{625 + 144 + 180} = 30.8\%\); quanto dividend adds \(0.3 \times 0.25 \times 0.12 = 0.9\%\).
e.tr: Örnek: hisse vol %25, kur vol %12, ρ = 0,3 → composite vol \(\sqrt{625 + 144 + 180} = \%30,8\); quanto temettüye \(0,3 \times 0,25 \times 0,12 = \%0,9\) ekler.
r: Illustrative: a TRY-based investor buying a call on a USD-listed index paid in TRY. Composite if the payout is converted at the then-current rate; quanto if it is paid at a fixed rate — different vols, different prices.
r.tr: Örnek (temsili): TL bazlı bir yatırımcı USD cinsinden bir endeks üzerine TL ödemeli call alıyor. Ödeme o günkü kurdan çevriliyorsa composite, sabit kurdan ödeniyorsa quanto — farklı vol, farklı fiyat.
x: Sign conventions for ρ depend on how FX is quoted (domestic per foreign vs. the reverse); check before plugging in. Correlation is unstable.
x.tr: ρ'nun işaret konvansiyonu kurun nasıl kote edildiğine bağlıdır (yabancı başına yerli ya da tersi); yerleştirmeden önce kontrol et. Korelasyon kararsızdır.
calc: s=25 "Security vol %|Menkul vol %"; f=12 "FX vol %|Kur vol %"; rho=0.3 "Correlation|Korelasyon" => "Composite vol %|Composite vol %" = sqrt(s^2+f^2+2*rho*s*f) ; "Quanto dividend add-on %|Quanto temettü eki %" = rho*s*f/100
also: bou | 20 | 311 | bou-20-008

@ ben-impcorr | ben | 6 | 161–164 | ben-06-006,ben-06-007,ben-07-005 | multi | rv | dirty
n: Implied correlation ≈ index variance / average single-stock variance
n.tr: Implied korelasyon ≈ endeks varyansı / ortalama tek hisse varyansı
f: \rho_{\text{imp}} \approx \frac{\sigma_I^2}{\sum_{i=1}^{n} w_i\sigma_i^2}
fx: \rho_{\text{imp}} = \frac{\sigma_I^2 - \sum w_i^2\sigma_i^2}{\sum_{i \ne j} w_i w_j\sigma_i\sigma_j}
v: \sigma_I :: index implied vol :: endeks implied vol'ü
v: \sigma_i, w_i :: member implied vols and index weights :: bileşen implied vol'leri ve endeks ağırlıkları
w: The single average correlation that makes the members' vols consistent with the index vol.
w.tr: Bileşenlerin vol'lerini endeks vol'ü ile tutarlı yapan tek bir ortalama korelasyon.
u: Dispersion and correlation trading; judging whether index options are rich relative to single stocks. The index vol is capped: \(0 \le \sigma_I^2 \le (\sum w_i\sigma_i)^2\).
u.tr: Dispersiyon ve korelasyon trading'i; endeks opsiyonlarının tek hisselere göre pahalı olup olmadığına karar vermek. Endeks vol'ünün tavanı var: \(0 \le \sigma_I^2 \le (\sum w_i\sigma_i)^2\).
i: Index variance = members' own variances + all the cross terms. If every pair had the same correlation, you can solve for it. With many members the own-variance term is tiny, which gives the quick ratio.
i.tr: Endeks varyansı = bileşenlerin kendi varyansları + tüm çapraz terimler. Her çiftin korelasyonu aynı olsaydı onu çözebilirdin. Bileşen sayısı fazlaysa kendi-varyans terimi küçülür ve hızlı oran ortaya çıkar.
h: Square the index vol | Compute the weighted average of member variances | Divide
h.tr: Endeks vol'ünün karesini al | Bileşen varyanslarının ağırlıklı ortalamasını hesapla | Böl
e: [book] \(0.20^2 / 0.25^2 = 0.64\) → implied correlation ≈ 64%. The approximation runs about 1–2 points above the true implied correlation.
e.tr: [book] \(0,20^2 / 0,25^2 = 0,64\) → implied korelasyon ≈ %64. Yaklaşım gerçek implied korelasyonun yaklaşık 1–2 puan üstünde çıkar.
r: Illustrative: index 3M vol 22%, weighted member variance average equivalent to 30% → \(\rho \approx 54\%\). If realised correlation has been 40%, selling index vol and buying single-stock vol (dispersion) is the trade the formula points to.
r.tr: Örnek (temsili): endeks 3A vol %22, ağırlıklı bileşen varyans ortalaması %30'a denk → \(\rho \approx \%54\). Gerçekleşen korelasyon %40 ise formülün işaret ettiği işlem endeks vol'ü satıp tek hisse vol'ü almaktır (dispersiyon).
x: The book's conditions: correlation above ~15%, about 20+ members, sensible weights and vols. Assumes all pairwise correlations are equal.
x.tr: Kitabın koşulları: korelasyon ~%15'in üzerinde, yaklaşık 20+ bileşen, makul ağırlık ve vol'ler. Tüm ikili korelasyonların eşit olduğunu varsayar.
calc: I=20 "Index vol %|Endeks vol %"; A=25 "Avg member vol % (variance-weighted)|Ortalama bileşen vol % (varyans ağırlıklı)"; n=50 "Number of members (equal weight, equal vol)|Bileşen sayısı (eşit ağırlık, eşit vol)" => "Implied correlation ≈ %|Implied korelasyon ≈ %" = 100*I^2/A^2 ; "Exact, n equal members %|Tam, n eşit bileşen %" = 100*(I^2-A^2/n)/(A^2*(1-1/n))
cmp: I ;; 5 ;; 25 ;; 1 ;; 2 ;; Exact for n equally weighted members with the same vol; the shortcut ignores the diagonal terms | n eşit ağırlıklı ve aynı vol'lü bileşen için tam; kısayol köşegen terimleri ihmal eder
also: sot | 8 | 141–142 | sot-08-007

@ ben-corrswap | ben | 6 | 168–171 | ben-06-011,ben-06-012 | multi | rv | dirty
n: Correlation swap level and dispersion P/L
n.tr: Korelasyon swap seviyesi ve dispersiyon K/Z'si
f: \text{Corr. swap level} \approx \rho + \alpha(1-\rho),\ \alpha \approx 0.1; \qquad P\&L_{\text{disp}} = \sum_{i=1}^{n} w_i\sigma_i^2(\rho_{\text{imp}} - \rho)
v: \rho :: realised correlation :: gerçekleşen korelasyon
v: \rho_{\text{imp}} :: implied correlation sold in the dispersion :: dispersiyonda satılan implied korelasyon
w: Where correlation swaps trade relative to realised, and what a theta-weighted dispersion trade earns.
w.tr: Korelasyon swap'larının gerçekleşene göre nerede işlem gördüğü ve theta ağırlıklı bir dispersiyonun ne kazandırdığı.
u: Quoting correlation swaps; sizing and explaining dispersion P/L.
u.tr: Korelasyon swap kotasyonu; dispersiyon K/Z'sini boyutlandırmak ve açıklamak.
i: Market-value-weighted correlation swaps trade about 5 points over realised; the \(\alpha(1-\rho)\) form makes that premium shrink to zero as correlation approaches 100% (above it would be an arbitrage). Dispersion earns the gap between implied and realised correlation, scaled by the members' variance.
i.tr: Piyasa değeri ağırlıklı korelasyon swap'ları gerçekleşenin yaklaşık 5 puan üstünde işlem görür; \(\alpha(1-\rho)\) biçimi bu primi korelasyon %100'e yaklaştıkça sıfıra indirir (üstü arbitraj olurdu). Dispersiyon, implied ile gerçekleşen korelasyon farkını bileşen varyansıyla ölçekleyerek kazanır.
h: Take realised correlation | Add \(0.1 \times (1 - \rho)\) for a fair-looking swap level | For dispersion, multiply the correlation gap by \(\sum w_i\sigma_i^2\)
h.tr: Gerçekleşen korelasyonu al | Makul swap seviyesi için \(0,1 \times (1 - \rho)\) ekle | Dispersiyonda korelasyon farkını \(\sum w_i\sigma_i^2\) ile çarp
e: Illustrative: realised 50% → swap ≈ 55%; realised 90% → 91%.
e.tr: Örnek: gerçekleşen %50 → swap ≈ %55; gerçekleşen %90 → %91.
r: Illustrative: a bank short correlation from autocallables buys correlation swaps from a hedge fund to offload part of that risk — the book describes this flow from 2002 to the credit crunch.
r.tr: Örnek (temsili): autocallable'lardan short korelasyon taşıyan bir banka, riskin bir kısmını boşaltmak için bir hedge fondan korelasyon swap'ı alır — kitap bu akışı 2002'den kredi krizine kadar anlatır.
x: Equal-weighted swaps trade about 5 points below market-value-weighted ones. Liquidity is thin; dispersion is also short vol of vol, so implied correlation from dispersion and correlation swap levels are not the same measure.
x.tr: Eşit ağırlıklı swap'lar, piyasa değeri ağırlıklılardan yaklaşık 5 puan aşağıda işlem görür. Likidite sığdır; dispersiyon ayrıca short vol-of-vol'dür, bu yüzden dispersiyondan çıkan implied korelasyon ile korelasyon swap seviyeleri aynı ölçü değildir.
calc: rho=50 "Realised correlation %|Gerçekleşen korelasyon %"; a=0.1 "α|α" => "Swap level ≈ %|Swap seviyesi ≈ %" = rho+a*(100-rho)

@ ben-jumpvol | ben | 6 | 178–182, 245–247 | ben-06-016,ben-06-017,ben-08-010 | eq | volest | exact
n: Implied earnings jump and expected move
n.tr: Bilanço günü implied sıçraması ve beklenen hareket
f: \sigma_{\text{jump}} = \sqrt{\sigma_{\text{after}}^2 T - \sigma_{\text{diffusive}}^2 (T-1)}, \qquad E|\text{move}| = e^{\sigma_{\text{jump}}^2/2}\left[2N(\sigma_{\text{jump}}) - 1\right]
v: \sigma_{\text{after}} :: implied vol of the first expiry after the event :: olaydan sonraki ilk vadenin implied vol'ü
v: T :: trading days to that expiry :: o vadeye işlem günü
v: \sigma_{\text{diffusive}} :: normal daily vol on non-event days (daily units) :: olay dışı günlerin normal günlük vol'ü (günlük birim)
w: How much of an option's vol is the earnings day, and the expected absolute move it implies.
w.tr: Bir opsiyonun vol'ünün ne kadarının bilanço gününden geldiği ve bunun ima ettiği beklenen mutlak hareket.
u: Trading earnings: comparing the implied jump with the stock's historical earnings moves.
u.tr: Bilanço dönemi trading'i: implied sıçramayı hissenin geçmiş bilanço hareketleriyle karşılaştırmak.
i: Variance is additive: the expiry's total variance is T−1 ordinary days plus one jump day. Remove the ordinary days and what is left is the jump day's variance.
i.tr: Varyans toplanır: vadenin toplam varyansı T−1 sıradan gün artı bir sıçrama günüdür. Sıradan günleri çıkarınca kalan, sıçrama gününün varyansıdır.
h: Convert implied vols to daily (÷ √252) | Estimate diffusive vol from a no-event expiry or the index term structure | Solve for the jump | Expected move = \(e^{\sigma_j^2/2}[2N(\sigma_j) - 1]\) ≈ 0.8 × \(\sigma_j\)
h.tr: Implied vol'leri günlüğe çevir (÷ √252) | Diffüzyon vol'ünü olaysız bir vadeden ya da endeks vade yapısından tahmin et | Sıçramayı çöz | Beklenen hareket = \(e^{\sigma_j^2/2}[2N(\sigma_j) - 1]\) ≈ 0,8 × \(\sigma_j\)
e: Illustrative: expiry in 10 days at 40% (daily 2.52%), diffusive 25% (1.57% daily) → \(\sigma_j = \sqrt{0.0252^2 \times 10 - 0.0157^2 \times 9} \approx 6.4\%\); expected absolute move ≈ 5.1%.
e.tr: Örnek: 10 gün sonraki vade %40 (günlük %2,52), diffüzyon %25 (günlük %1,57) → \(\sigma_j = \sqrt{0,0252^2 \times 10 - 0,0157^2 \times 9} \approx \%6,4\); beklenen mutlak hareket ≈ %5,1.
r: Illustrative: a stock historically moves about 4% on results while options imply 5.1% → selling the event (straddle sold, hedged) is the relative-value idea.
r.tr: Örnek (temsili): bir hisse bilançolarda tarihsel olarak yaklaşık %4 oynuyor, opsiyonlar %5,1 ima ediyor → olayı satmak (hedge'li straddle satışı) göreli değer fikridir.
x: Assumes a flat diffusive term structure; with a positive index term structure the jump comes out too big unless the stock's term structure is adjusted by the index's (book's footnote assumes flat implied correlation term structure).
x.tr: Düz bir diffüzyon vade yapısı varsayar; endeks vade yapısı pozitifse, hissenin vade yapısı endeksinkine göre düzeltilmedikçe sıçrama fazla çıkar (kitabın dipnotu düz implied korelasyon vade yapısını varsayar).
calc: va=40 "Implied vol after event %|Olay sonrası implied vol %"; T=10 "Trading days to expiry|Vadeye işlem günü"; vd=25 "Diffusive vol %|Diffüzyon vol %" => "Jump (one-day) vol %|Sıçrama (bir günlük) vol %" j = 100*sqrt((va/100)^2/252*T-(vd/100)^2/252*(T-1)) ; "Expected absolute move %|Beklenen mutlak hareket %" = 100*exp((j/100)^2/2)*(2*N(j/100)-1)

@ ben-sqrtT | ben | 7 | 193–197 | ben-07-006,ben-07-008,ben-08-014 | vol | model | dirty
n: Square-root-of-time rule for vol moves and term structure
n.tr: Vol hareketleri ve vade yapısı için zamanın karekökü kuralı
f: \Delta\sigma_T \approx \frac{\Delta\sigma_{1Y}}{\sqrt{T}}, \qquad V(T) = V_\infty - \frac{z}{\sqrt{T}}
fx: \Delta\sigma_T = \frac{\Delta\sigma_{1Y}}{T^p}\ (p \approx 0.44 \text{ in practice})
v: \Delta\sigma_{1Y} :: move in one-year implied :: bir yıllık implied'daki hareket
v: p :: decay exponent (0.5 = square root rule, 0 = parallel) :: sönüm üssü (0,5 = karekök kuralı, 0 = paralel)
v: V_\infty, z :: long-run vol and normalised term-structure slope :: uzun vade vol'ü ve normalize vade yapısı eğimi
w: How a shock to implied vol spreads across maturities: short dates move most, long dates least. The second form normalises a term structure so different shapes can be compared.
w.tr: Implied vol'e gelen bir şokun vadelere nasıl yayıldığı: kısa vadeler en çok, uzun vadeler en az hareket eder. İkinci form vade yapısını normalize ederek farklı şekillerin karşılaştırılmasını sağlar.
u: Scenario-shocking a whole vol surface with one number; comparing skew across expiries (multiply by \(\sqrt{T}\)); finding rich/cheap points on the term structure.
u.tr: Tüm vol yüzeyini tek bir sayıyla şoklamak; vadeler arası skew'i karşılaştırmak (\(\sqrt{T}\) ile çarp); vade yapısında pahalı/ucuz noktaları bulmak.
i: Short-dated vol is tied to realised vol, which spikes and mean-reverts; long-dated vol is anchored by the long-run average. Halving the move for every quadrupling of maturity captures that.
i.tr: Kısa vadeli vol, sıçrayıp ortalamaya dönen gerçekleşen vol'e bağlıdır; uzun vadeli vol uzun dönem ortalamasına çapalıdır. Vade dört katına çıktıkça hareketi yarıya indirmek bunu yakalar.
h: Decide the one-year move | Shock each maturity by \(\Delta\sigma_{1Y}/\sqrt{T}\) | For term structure: from two points solve \(z = (V_2 - V_1)\sqrt{T_2T_1}/(\sqrt{T_2} - \sqrt{T_1})\) and compare z across underlyings or dates
h.tr: Bir yıllık hareketi belirle | Her vadeyi \(\Delta\sigma_{1Y}/\sqrt{T}\) kadar şokla | Vade yapısı için: iki noktadan \(z = (V_2 - V_1)\sqrt{T_2T_1}/(\sqrt{T_2} - \sqrt{T_1})\) çöz ve z'yi dayanaklar ya da tarihler arasında karşılaştır
e: [book] Figure 105: one-year implied moves half as much as three-month (+2% → +1%); four-year half the one-year (−1% → −0.5%). After a spike, three-month realised takes on average eight months to return to pre-spike levels.
e.tr: [book] Şekil 105: bir yıllık implied, üç aylığın yarısı kadar hareket eder (+%2 → +%1); dört yıllık, bir yıllığın yarısı (−%1 → −%0,5). Bir sıçramadan sonra üç aylık gerçekleşen vol ortalama sekiz ayda eski seviyesine döner.
r: Illustrative: risk asks "what if vol jumps 4 points at one year?" — the 3-month bucket gets +8, the 4-year bucket +2 under this rule, instead of a naive parallel +4 everywhere.
r.tr: Örnek (temsili): risk "bir yılda vol 4 puan sıçrarsa?" diye soruyor — bu kurala göre 3 aylık kova +8, 4 yıllık kova +2 alır; her yere düz +4 vermek yerine.
x: The book notes implied actually moves with \(p \approx 0.44\): mostly square-root, sometimes parallel. The put-spread arbitrage bound on skew also decays roughly by \(\sqrt{T}\), giving the rule some mathematical basis.
x.tr: Kitap, implied'ın gerçekte \(p \approx 0,44\) ile hareket ettiğini not eder: çoğunlukla karekök, bazen paralel. Skew üzerindeki put-spread arbitraj sınırı da kabaca \(\sqrt{T}\) ile söner; bu da kurala matematiksel bir dayanak verir.
calc: d1=4 "1Y implied move (pts)|1Y implied hareketi (puan)"; T=0.25 "Maturity (y)|Vade (yıl)"; p=0.5 "Exponent p|Üs p" => "Move at this maturity (pts)|Bu vadedeki hareket (puan)" = d1/T^p

@ ben-realskew | ben | 7 | 221–223 | ben-07-019,ben-07-022 | vol | pnl | exact
n: Realised skew and the new ATM
n.tr: Gerçekleşen skew ve yeni ATM
f: ATM_1 = ATM_0 + \text{skew}\,(1 + RS), \qquad RS = \frac{\Delta ATM - \text{skew}}{\text{skew}}
v: \text{skew} :: change in implied between the old and new ATM strikes on the old surface :: eski yüzeyde eski ve yeni ATM strike'ları arasındaki implied farkı
v: RS :: realised skew :: gerçekleşen skew
w: After spot moves, how the new ATM implied compares with what the old skew predicted: RS = 0 is sticky strike, RS = −1 sticky moneyness, RS > 0 jumpy vol.
w.tr: Spot hareket ettikten sonra yeni ATM implied'ın, eski skew'in tahminiyle nasıl kıyaslandığı: RS = 0 sticky strike, RS = −1 sticky moneyness, RS > 0 sıçramalı (jumpy) vol.
u: Diagnosing the vol regime and whether long skew is being paid — the book says only the jumpy regime pays long skew.
u.tr: Vol rejimini teşhis etmek ve long skew'in kazandırıp kazandırmadığını görmek — kitaba göre long skew'i yalnızca jumpy rejim öder.
i: If the surface just slides along the old smile, ATM picks up exactly the skew (RS = 0). Extra rise means implied jumped more than skew implied — the regime where buying downside vol was right.
i.tr: Yüzey eski smile boyunca kayıyorsa ATM tam olarak skew kadar değişir (RS = 0). Fazladan yükseliş, implied'ın skew'in ima ettiğinden fazla sıçradığı anlamına gelir — aşağı yönlü vol almanın doğru olduğu rejim.
h: Note ATM implied before the move and the skew between old and new ATM strikes | After the move, measure the new ATM | RS = (ΔATM − skew)/skew
h.tr: Hareketten önce ATM implied'ı ve eski/yeni ATM strike'ları arasındaki skew'i not et | Hareketten sonra yeni ATM'yi ölç | RS = (ΔATM − skew)/skew
e: Illustrative: ATM 20, spot falls 5%, the old surface had 2 points more vol at the new strike; new ATM is 23 → RS = (3 − 2)/2 = 0.5 → jumpy.
e.tr: Örnek: ATM 20, spot %5 düşüyor, eski yüzeyde yeni strike'ta 2 puan fazla vol vardı; yeni ATM 23 → RS = (3 − 2)/2 = 0,5 → jumpy.
r: Illustrative: on a sharp sell-off day a vol desk computes RS across expiries to tell the head of trading whether the long-put-spread book is actually earning its skew theta.
r.tr: Örnek (temsili): sert bir satış gününde vol masası, long put-spread kitabının gerçekten skew theta'sını kazanıp kazanmadığını trading müdürüne söylemek için vadeler boyunca RS hesaplar.
calc: d=3 "Change in ATM (pts)|ATM değişimi (puan)"; s=2 "Skew between strikes (pts)|Strike'lar arası skew (puan)" => "Realised skew RS|Gerçekleşen skew RS" = (d-s)/s

@ ben-cashgamma | ben | 2 | 67, 226–228 | ben-02-022,ben-07-021 | vol | greeks | exact
n: Share gamma, cash gamma and skew theta
n.tr: Hisse gamma'sı, nakit gamma ve skew theta
f: \text{share gamma} = \frac{\gamma S}{100}, \qquad \text{Cash gamma} = \frac{\gamma S^2}{100}, \qquad \text{Total theta} = \gamma\,\text{theta} + \text{skew theta}
v: \gamma :: BS gamma (shares per one-unit move) :: BS gamma (birim hareket başına hisse)
v: S :: spot :: spot
w: Gamma restated in units a trader can act on: shares (share gamma) or cash (cash gamma) to buy or sell for a 1% move.
w.tr: Gamma'nın trader'ın uygulayabileceği birime çevrilmiş hali: %1'lik hareket için alınacak/satılacak hisse (hisse gamma'sı) ya da nakit (nakit gamma).
u: Sizing rehedges and comparing gamma across underlyings with different prices; splitting theta into the part paying for gamma and the part paying for skew.
u.tr: Yeniden hedge'leri boyutlandırmak ve farklı fiyatlı dayanaklar arasında gamma'yı karşılaştırmak; theta'yı gamma'nın bedeli ve skew'in bedeli olarak ikiye ayırmak.
i: Raw gamma is per unit of price, which means nothing across a 5-lira stock and a 5,000-point index. Multiplying by S/100 gives shares per 1%; by S²/100 gives money per 1%.
i.tr: Ham gamma fiyat birimi başınadır; 5 liralık bir hisse ile 5.000 puanlık bir endeks arasında anlamsızdır. S/100 ile çarpmak %1 başına hisse, S²/100 ile çarpmak %1 başına para verir.
h: Get BS gamma per share | Multiply by S/100 for shares per 1% | Multiply by S²/100 for cash delta change per 1%
h.tr: Hisse başına BS gamma'yı al | %1 başına hisse için S/100 ile çarp | %1 başına nakit delta değişimi için S²/100 ile çarp
e: Illustrative: γ = 0.002 per share on 10,000 options at S = 150 → share gamma = 0.002 × 150/100 × 10,000 = 30 shares per 1%; cash gamma = 4,500 per 1%.
e.tr: Örnek: S = 150'de 10.000 opsiyonda hisse başına γ = 0,002 → hisse gamma'sı = 0,002 × 150/100 × 10.000 = %1 başına 30 hisse; nakit gamma = %1 başına 4.500.
r: Illustrative: a market maker in single-stock options on VİOP-listed names keeps a cash-gamma limit per name so that a 1% move never needs more rehedging than the stock's liquidity can absorb.
r.tr: Örnek (temsili): VİOP'ta tek hisse opsiyonlarında piyasa yapıcı, %1'lik bir hareketin hissenin likiditesinin kaldıramayacağı kadar hedge gerektirmemesi için isim başına nakit gamma limiti tutar.
calc: g=0.002 "Gamma per share|Hisse başına gamma"; S=150 "Spot|Spot"; Q=10000 "Number of options|Opsiyon adedi" => "Share gamma (shares per 1%)|Hisse gamma (%1 başına hisse)" = g*S/100*Q ; "Cash gamma (per 1%)|Nakit gamma (%1 başına)" = g*S^2/100*Q

@ ben-mad | ben | 8 | 232–233 | ben-08-002 | vol | volest | dirty
n: Vol ≈ 1.25 × expected absolute move
n.tr: Vol ≈ 1,25 × beklenen mutlak hareket
f: E|\text{return}| = \sqrt{2/\pi}\,\sigma \approx 0.8\,\sigma \quad\Leftrightarrow\quad \sigma \approx 1.25 \times E|\text{return}|
v: \sigma :: standard deviation of returns over the period :: dönem getirilerinin standart sapması
w: The link between the standard deviation and the average absolute move people actually see.
w.tr: Standart sapma ile insanların gerçekte gördüğü ortalama mutlak hareket arasındaki bağ.
u: Explaining vol to clients ("the average daily move is about 0.8 of the daily vol"); converting an average-range estimate into a vol.
u.tr: Vol'ü müşterilere anlatmak ("ortalama günlük hareket, günlük vol'ün yaklaşık 0,8'i"); ortalama aralık tahminini vol'e çevirmek.
i: For a normal distribution the mean absolute deviation is \(\sqrt{2/\pi} \approx 0.8\) standard deviations: big moves are rare enough that the average move sits below one sigma.
i.tr: Normal dağılımda ortalama mutlak sapma \(\sqrt{2/\pi} \approx 0,8\) standart sapmadır: büyük hareketler yeterince seyrek olduğundan ortalama hareket bir sigmanın altında kalır.
h: Average the absolute daily % moves | Multiply by 1.25 for daily vol | Multiply by 16 for annual vol
h.tr: Günlük % hareketlerin mutlak değerlerinin ortalamasını al | Günlük vol için 1,25 ile çarp | Yıllık vol için 16 ile çarp
e: Illustrative: average absolute move 1.0% → daily vol 1.25% → annual ≈ 20%.
e.tr: Örnek: ortalama mutlak hareket %1,0 → günlük vol %1,25 → yıllık ≈ %20.
r: Illustrative: a client says "it moves about 1% a day". Your answer: that is roughly 20% vol, not 16% — the rule of 16 applies to the standard deviation, not the average move.
r.tr: Örnek (temsili): müşteri "günde %1 kadar oynuyor" diyor. Cevabın: bu kabaca %20 vol, %16 değil — 16 kuralı ortalama harekete değil standart sapmaya uygulanır.
x: Exact only for normal returns; fat tails make the ratio lower than 0.8.
x.tr: Yalnızca normal getirilerde tam; kalın kuyruklar oranı 0,8'in altına çeker.
calc: m=1 "Average absolute daily move %|Ortalama mutlak günlük hareket %" => "Daily vol %|Günlük vol %" d = m*sqrt(pi/2) ; "Annual vol %|Yıllık vol %" = d*sqrt(252) ; "Annual vol, 1.25 shortcut %|Yıllık vol, 1,25 kısayolu %" = 1.25*m*sqrt(252)
cmp: m ;; 0.2 ;; 5 ;; 3 ;; 2 ;; Exact = √(π/2) ≈ 1.2533 for normally distributed returns | Tam = normal dağılan getiriler için √(π/2) ≈ 1,2533

@ ben-ccvol | ben | 8 | 232–244 | ben-08-002,ben-08-009 | vol | volest | exact
n: Close-to-close historical volatility
n.tr: Kapanıştan kapanışa tarihsel volatilite
f: x_i = \ln\frac{c_i + d_i}{c_{i-1}}, \qquad \sigma_{cc} = \sqrt{\frac{F}{N-1}\sum_{i=1}^{N}(x_i - \bar{x})^2}
v: c_i, d_i :: close and ordinary dividend on day i :: i. gün kapanışı ve olağan temettü
v: F :: observations per year (252 daily, 52 weekly, 12 monthly) :: yıllık gözlem sayısı (252 günlük, 52 haftalık, 12 aylık)
v: N :: number of returns :: getiri sayısı
w: The standard historical vol: annualised standard deviation of dividend-adjusted log returns.
w.tr: Standart tarihsel vol: temettü düzeltilmiş log getirilerin yıllıklandırılmış standart sapması.
u: The benchmark every other estimator is compared with; input for implied-vs-realised analysis.
u.tr: Diğer tüm tahmin edicilerin karşılaştırıldığı referans; implied-gerçekleşen analizinin girdisi.
i: Log returns add across days; the dividend is added back so an ex-date is not mistaken for a price move. The \(N-1\) corrects the bias of a sample variance.
i.tr: Log getiriler günler boyunca toplanır; temettü geri eklenir ki hak kullanım günü fiyat hareketi sanılmasın. \(N-1\), örnek varyansının yanlılığını düzeltir.
h: Compute dividend-adjusted log returns | Subtract the mean (or assume zero, as the book prefers) | Square, sum, divide by N−1, multiply by F, take the square root
h.tr: Temettü düzeltilmiş log getirileri hesapla | Ortalamayı çıkar (ya da kitabın tercih ettiği gibi sıfır varsay) | Karesini al, topla, N−1'e böl, F ile çarp, karekök al
e: Illustrative: 20 daily log returns whose squares sum to 0.0050, zero mean → \(\sqrt{252/19 \times 0.0050} \approx 25.8\%\).
e.tr: Örnek: kareleri toplamı 0,0050 olan 20 günlük log getiri, sıfır ortalama → \(\sqrt{252/19 \times 0,0050} \approx \%25,8\).
r: Illustrative: before selling 1-month options on a BIST stock, compare 20-day close-to-close vol with the implied; also look at 60 days so one event does not dominate.
r.tr: Örnek (temsili): bir BİST hissesinde 1 aylık opsiyon satmadan önce 20 günlük kapanıştan kapanışa vol'ü implied ile karşılaştır; tek bir olay baskın olmasın diye 60 güne de bak.
x: Uses only closes, so it is inefficient; per the book, Hull's n-day vol uses n returns and n+1 prices while Bloomberg uses n prices and n−1 returns — know which one a screen shows.
x.tr: Yalnızca kapanışları kullandığı için verimsizdir; kitaba göre Hull'un n günlük vol'ü n getiri ve n+1 fiyat, Bloomberg ise n fiyat ve n−1 getiri kullanır — ekranın hangisini gösterdiğini bil.
calc: s=0.005 "Sum of squared (demeaned) log returns|Karesel (ortalamadan arındırılmış) log getiri toplamı"; N=20 "Number of returns|Getiri sayısı"; F=252 "Observations per year|Yıllık gözlem" => "Annual vol %|Yıllık vol %" = 100*sqrt(F/(N-1)*s)
also: sot | 7 | 119–122 | sot-07-004,sot-07-006
also: edx | 1 | 10–12 | edx-01-006
also: tal | 6 | 92–95 | tal-06-006,tal-06-007

@ ben-ewma | ben | 8 | 236–238 | ben-08-006 | vol | volest | exact
n: Exponentially weighted (EWMA) volatility
n.tr: Üstel ağırlıklı (EWMA) volatilite
f: \sigma_i^2 = \lambda\,\sigma_{i-1}^2 + (1-\lambda)\,x_i^2
v: \lambda :: decay factor (close to 1 = long memory) :: sönüm katsayısı (1'e yakın = uzun hafıza)
v: x_i :: latest return :: son getiri
w: A vol estimate that reacts to new data quickly and forgets old data smoothly, instead of dropping it off a cliff.
w.tr: Eski veriyi uçurumdan düşürmek yerine yumuşakça unutan ve yeni veriye hızlı tepki veren bir vol tahmini.
u: Risk systems and real-time realised-vol monitoring; avoiding the "ghost" jump when a big day leaves a fixed window.
u.tr: Risk sistemleri ve gerçek zamanlı gerçekleşen vol takibi; büyük bir günün sabit pencereden çıkınca yarattığı "hayalet" sıçramayı önlemek.
i: Each day today's squared return gets weight \(1-\lambda\) and yesterday's estimate gets \(\lambda\). A return k days old carries weight \((1-\lambda)\lambda^k\).
i.tr: Her gün bugünün karesel getirisi \(1-\lambda\), dünkü tahmin \(\lambda\) ağırlık alır. k gün önceki bir getiri \((1-\lambda)\lambda^k\) ağırlık taşır.
h: Choose λ | Start from a seed variance | Update daily with the new squared return | Annualise (× 252) and take the square root
h.tr: λ'yı seç | Bir başlangıç varyansından başla | Her gün yeni karesel getiriyle güncelle | Yıllıklandır (× 252) ve karekök al
e: Illustrative: λ = 0.94, yesterday's daily vol 1.2%, today's return 3% → \(\sigma^2 = 0.94 \times 0.012^2 + 0.06 \times 0.03^2 = 0.0001894\) → daily 1.38%, annual ≈ 21.8%.
e.tr: Örnek: λ = 0,94, dünkü günlük vol %1,2, bugünkü getiri %3 → \(\sigma^2 = 0,94 \times 0,012^2 + 0,06 \times 0,03^2 = 0,0001894\) → günlük %1,38, yıllık ≈ %21,8.
r: Illustrative: a VaR engine that must react the day after a shock but not keep vol artificially high for exactly 20 days afterwards.
r.tr: Örnek (temsili): bir şoktan sonraki gün tepki vermesi gereken ama vol'ü tam 20 gün boyunca yapay olarak yüksek tutmaması gereken bir VaR motoru.
x: λ is a choice, not an estimate; too low and the estimate is noisy, too high and it is slow. No mean reversion toward a long-run level.
x.tr: λ bir tahmin değil bir seçimdir; çok düşükse tahmin gürültülü, çok yüksekse yavaştır. Uzun dönem seviyesine ortalamaya dönüş içermez.
calc: L=0.94 "λ|λ"; s=1.2 "Yesterday's daily vol %|Dünkü günlük vol %"; x=3 "Today's return %|Bugünkü getiri %" => "New daily vol %|Yeni günlük vol %" d = sqrt(L*s^2+(1-L)*x^2) ; "Annualised %|Yıllık %" = d*sqrt(252)
also: sot | 7 | 130–131 | sot-07-016
also: tal | 6 | 95–97 | tal-06-008

@ ben-range | ben | 8 | 239–244 | ben-08-008,ben-08-009 | vol | volest | exact
n: Range-based vol: Parkinson and Garman-Klass
n.tr: Aralık tabanlı vol: Parkinson ve Garman-Klass
f: \sigma_P = \sqrt{\frac{F}{N}\cdot\frac{1}{4\ln 2}\sum_{i=1}^{N}\ln\left(\frac{h_i}{l_i}\right)^2}, \qquad \sigma_{GK} = \sqrt{\frac{F}{N}\sum_{i=1}^{N}\left[\tfrac{1}{2}\ln\left(\frac{h_i}{l_i}\right)^2 - (2\ln 2 - 1)\ln\left(\frac{c_i}{o_i}\right)^2\right]}
v: h_i, l_i :: high and low on day i :: i. günün en yükseği ve en düşüğü
v: o_i, c_i :: open and close on day i :: i. günün açılışı ve kapanışı
w: Vol estimators that use the day's high/low (and open/close), extracting more information per day than closes alone.
w.tr: Günün en yüksek/en düşüğünü (ve açılış/kapanışını) kullanan, yalnızca kapanışlardan daha fazla bilgi çıkaran vol tahmin edicileri.
u: Getting a reliable vol estimate from a short window; efficiency is measured as \(\sigma_{cc}^2/\sigma_x^2\).
u.tr: Kısa bir pencereden güvenilir vol tahmini almak; verimlilik \(\sigma_{cc}^2/\sigma_x^2\) olarak ölçülür.
i: A day that ranges widely but closes flat had real volatility that close-to-close misses. The high-low range captures it; \(4\ln 2\) rescales the range of a Brownian path to a variance.
i.tr: Geniş bir aralıkta dolaşıp yatay kapanan bir günde, kapanıştan kapanışa ölçümün kaçırdığı gerçek bir oynaklık vardır. En yüksek-en düşük aralığı bunu yakalar; \(4\ln 2\), Brownian bir yolun aralığını varyansa çevirir.
h: Collect OHLC data | Parkinson: average \(\ln(h/l)^2\), divide by \(4\ln 2\), annualise | Garman-Klass: add the open-close term as shown | Compare with close-to-close
h.tr: OHLC verisini topla | Parkinson: \(\ln(h/l)^2\) ortalamasını al, \(4\ln 2\)'ye böl, yıllıklandır | Garman-Klass: açılış-kapanış terimini formüldeki gibi ekle | Kapanıştan kapanışa ile karşılaştır
e: Illustrative: average \(\ln(h/l)^2\) = 0.00025 → \(\sigma_P = \sqrt{252 \times 0.00025/2.773} \approx 15.1\%\).
e.tr: Örnek: \(\ln(h/l)^2\) ortalaması 0,00025 → \(\sigma_P = \sqrt{252 \times 0,00025/2,773} \approx \%15,1\).
r: Illustrative: a week after a regime change you want today's vol, not last month's; Parkinson on 10 days of OHLC gives a far tighter estimate than 10 closes.
r.tr: Örnek (temsili): bir rejim değişikliğinden bir hafta sonra geçen ayın değil bugünün vol'ünü istiyorsun; 10 günlük OHLC üzerinde Parkinson, 10 kapanıştan çok daha dar bir tahmin verir.
x: Parkinson ignores overnight gaps and drift; on real data the efficiency gain is smaller than theory. The book also lists Rogers-Satchell and Yang-Zhang for drift and opening jumps.
x.tr: Parkinson gece boşluklarını ve drift'i yok sayar; gerçek veride verimlilik kazancı teoriden küçüktür. Kitap drift ve açılış sıçramaları için Rogers-Satchell ve Yang-Zhang'ı da verir.
calc: a=0.00025 "Average ln(h/l)²|ln(h/l)² ortalaması"; F=252 "Observations per year|Yıllık gözlem" => "Parkinson annual vol %|Parkinson yıllık vol %" = 100*sqrt(F*a/(4*ln(2)))
also: sot | 7 | 126–127 | sot-07-012

@ ben-skewindex | ben | 7 | 201–209 | ben-07-011,ben-07-014 | vol | volest | exact
n: Measuring skew: moments, CBOE SKEW and strike skew
n.tr: Skew ölçümü: momentler, CBOE SKEW ve strike skew'i
f: \text{SKEW} = 100 - 10 \times \text{(3rd normalised moment)}, \qquad \text{Normalised moment}_k = \frac{E[(X-\mu)^k]}{\sigma^k}
w: Three ways to put a number on skew: the risk-neutral third moment (CBOE SKEW), the difference between two strikes' implieds (e.g. 90%−110%), or a delta-based measure.
w.tr: Skew'i sayıya dökmenin üç yolu: risk-nötr üçüncü moment (CBOE SKEW), iki strike'ın implied farkı (ör. %90−%110) ya da delta bazlı ölçü.
u: Comparing skew through time and across underlyings.
u.tr: Skew'i zaman içinde ve dayanaklar arasında karşılaştırmak.
i: Negative third moment = fatter left tail. The SKEW index flips its sign and scales it so that 100 means normal and higher means more crash risk priced.
i.tr: Negatif üçüncü moment = daha kalın sol kuyruk. SKEW endeksi işaretini çevirip ölçekler; 100 normal, daha yüksek değer fiyatlanan daha fazla çöküş riski demektir.
h: Pick one measure and stick to it | For strike skew use a fixed % of spot (90–110%) | Do not divide strike skew by ATM vol — the book shows that just gives back the 90–110% difference
h.tr: Bir ölçü seç ve ona sadık kal | Strike skew'i için spotun sabit %'sini kullan (%90–110) | Strike skew'ini ATM vol'e bölme — kitap bunun sadece %90–110 farkını geri verdiğini gösterir
e: Illustrative: a risk-neutral third moment of −2.5 gives SKEW = 125.
e.tr: Örnek: −2,5'lik risk-nötr üçüncü moment SKEW = 125 verir.
r: Illustrative: SKEW rising while VIX stays low tells a strategist that tail puts are getting expensive even though ATM vol looks calm.
r.tr: Örnek (temsili): VIX düşük kalırken SKEW'in yükselmesi, bir stratejiste ATM vol sakin görünse de kuyruk put'larının pahalandığını söyler.
calc: m=-2.5 "3rd normalised moment|3. normalize moment" => "SKEW index|SKEW endeksi" = 100-10*m

@ ben-skewbound | ben | 8 | 251–254 | ben-08-014 | vol | arb | exact
n: Arbitrage bound on skew (put-spread condition)
n.tr: Skew üzerindeki arbitraj sınırı (put-spread koşulu)
f: -\sqrt{2\pi}\,e^{d_1^2/2}\left[1 - N(d_2)\right] \le \frac{d\sigma}{dx} \le \sqrt{2\pi}\,e^{d_1^2/2}N(d_2), \qquad x = \frac{K}{F}
v: x :: strike over forward :: strike bölü forward
v: d\sigma/dx :: slope of implied vol in moneyness :: implied vol'ün moneyness'a göre eğimi
w: How steep skew can get before a put spread (or call spread) would cost less than zero.
w.tr: Bir put spread'in (ya da call spread'in) sıfırdan ucuza düşmeden önce skew'in ne kadar dikleşebileceği.
u: Sanity-checking extreme skew quotes and vol-surface fits.
u.tr: Aşırı skew kotasyonlarını ve vol yüzeyi uyumlarını kontrol etmek.
i: A put spread always pays something non-negative, so it must cost something non-negative. If the low strike's vol were too high, selling it would pay more than the higher strike costs — free money. The bound shrinks roughly with \(\sqrt{T}\).
i.tr: Bir put spread her zaman negatif olmayan bir şey öder, bu yüzden maliyeti de negatif olamaz. Düşük strike'ın vol'ü çok yüksek olsaydı, onu satmak yüksek strike'ın maliyetinden fazla kazandırırdı — bedava para. Sınır kabaca \(\sqrt{T}\) ile daralır.
h: Compute d1 and d2 at the strike | Evaluate the lower bound | Compare with the surface's slope (per unit of K/F)
h.tr: Strike'ta d1 ve d2'yi hesapla | Alt sınırı hesapla | Yüzeyin eğimiyle (K/F birimi başına) karşılaştır
e: [book] 25% vol, one year: lower bound −1.39 → the 99% vs 100% implied gap is at most 1.39 points (90–100% skew capped at 13.9). Check: 100% put at 25% = 9.95%; 99% put at 26.39% = 9.95%.
e.tr: [book] %25 vol, bir yıl: alt sınır −1,39 → %99 ile %100 implied farkı en fazla 1,39 puan (%90–100 skew'i 13,9'da sınırlı). Kontrol: %25'ten %100 put = %9,95; %26,39'dan %99 put = %9,95.
r: Illustrative: a model calibration that produces a 99–100% gap of 2 points at 25% one-year vol is arbitrageable — the quant should reject it.
r.tr: Örnek (temsili): %25 bir yıllık vol'de %99–100 farkını 2 puan veren bir model kalibrasyonu arbitraj içerir — quant bunu reddetmeli.
calc: s=25 "Vol %|Vol %"; T=1 "Years|Yıl" => "Lower bound on dσ/dx (ATM)|dσ/dx alt sınırı (ATM)" = -sqrt(2*pi)*exp((s/100*sqrt(T)/2)^2/2)*(1-N(-s/100*sqrt(T)/2)) ; "Max 1%-strike skew (vol pts)|Maks. %1 strike skew (vol puanı)" = sqrt(2*pi)*exp((s/100*sqrt(T)/2)^2/2)*(1-N(-s/100*sqrt(T)/2))
also: sot | 8 | 143–144 | sot-08-010

@ ben-bsm | ben | 9 | 255–261 | ben-09-001,ben-09-002,ben-09-003,ben-01-009 | vol | price | exact
n: Black-Scholes-Merton price and Greeks
n.tr: Black-Scholes-Merton fiyatı ve Greek'ler
f: C = S N(d_1) - K e^{-rT} N(d_2), \quad d_{1,2} = \frac{\ln(S/K) + (r \pm \sigma^2/2)T}{\sigma\sqrt{T}}, \quad \Gamma = \frac{N'(d_1)}{S\sigma\sqrt{T}}, \quad \nu = S\sqrt{T}N'(d_1)
v: S, K :: spot and strike :: spot ve strike
v: r :: continuously compounded rate :: sürekli bileşik faiz
v: N, N' :: standard normal CDF and density :: standart normal dağılım ve yoğunluk
w: The European option price and its sensitivities; delta \(N(d_1)\) is not the probability of finishing in the money — that is \(N(d_2)\).
w.tr: Avrupa tipi opsiyon fiyatı ve duyarlılıkları; delta \(N(d_1)\), parada bitme olasılığı değildir — o \(N(d_2)\)'dir.
u: The common language of option pricing, hedging and risk.
u.tr: Opsiyon fiyatlama, hedge ve riskin ortak dili.
i: The call is a long position in \(N(d_1)\) shares financed by borrowing \(Ke^{-rT}N(d_2)\). Gamma and vega share the same density \(N'(d_1)\), so they peak at the same place (near ATM).
i.tr: Call, \(Ke^{-rT}N(d_2)\) borçlanarak finanse edilmiş \(N(d_1)\) adet hisse pozisyonudur. Gamma ve vega aynı yoğunluğu \(N'(d_1)\) paylaşır; bu yüzden aynı yerde (ATM yakınında) zirve yaparlar.
h: Compute d1 and d2 | Price with the formula; put = \(Ke^{-rT}N(-d_2) - SN(-d_1)\) | Theta is usually divided by 252 or 365 for the daily figure, vega by 100 for per-vol-point
h.tr: d1 ve d2'yi hesapla | Formülle fiyatla; put = \(Ke^{-rT}N(-d_2) - SN(-d_1)\) | Theta genelde günlük rakam için 252 ya da 365'e, vega vol puanı başına için 100'e bölünür
e: Illustrative: S = K = 100, r = 0, σ = 20%, T = 1 → d1 = 0.1, d2 = −0.1, C = 7.97; vega = 39.7 (0.397 per vol point), delta 0.54, P(ITM) = 0.46.
e.tr: Örnek: S = K = 100, r = 0, σ = %20, T = 1 → d1 = 0,1, d2 = −0,1, C = 7,97; vega = 39,7 (vol puanı başına 0,397), delta 0,54, P(ITM) = 0,46.
r: Illustrative: a structured-products desk prices every vanilla leg of a capital-protected note with this formula before adding skew.
r.tr: Örnek (temsili): bir yapılandırılmış ürün masası, anapara korumalı bir notun her vanilla bacağını skew eklemeden önce bu formülle fiyatlar.
x: Constant vol, no jumps, continuous hedging, no transaction costs; the smile exists precisely because these fail.
x.tr: Sabit vol, sıçrama yok, sürekli hedge, işlem maliyeti yok; smile tam da bu varsayımlar tutmadığı için vardır.
calc: S=100 "Spot|Spot"; K=100 "Strike|Strike"; r=0 "Rate %|Faiz %"; v=20 "Vol %|Vol %"; T=1 "Years|Yıl" => "d1|d1" d1 = (ln(S/K)+(r/100+(v/100)^2/2)*T)/(v/100*sqrt(T)) ; "d2|d2" d2 = d1-v/100*sqrt(T) ; "Call|Call" = S*N(d1)-K*exp(-r/100*T)*N(d2) ; "Put|Put" = K*exp(-r/100*T)*N(-d2)-S*N(-d1) ; "Call delta|Call delta" = N(d1) ; "P(call ITM)|P(call ITM)" = N(d2) ; "Gamma|Gamma" = n(d1)/(S*v/100*sqrt(T)) ; "Vega per vol pt|Vol puanı başına vega" = S*sqrt(T)*n(d1)/100
also: sot | 5 | 64–82 | sot-05-002,sot-05-009,sot-05-013,sot-05-017,sot-05-020
also: edx | 4 | 45–47 | edx-04-005
also: edx | 5 | 54–68 | edx-05-001,edx-05-004,edx-05-005,edx-05-006,edx-05-007
also: pfe | 8 | 223–238 | c08-024,c08-030,c08-033,c08-035,c08-039
also: nefm | 13 | 296–297 | nefm-13-001
also: nefm | 15 | 353–358 | nefm-15-006

@ ben-zerodelta | ben | 2 | 38 | ben-02-002 | vol | greeks | exact
n: Strike of a zero-delta straddle
n.tr: Sıfır deltalı straddle'ın strike'ı
f: K_{0\Delta} = S\,e^{(r + \sigma^2/2)T}
w: A straddle with zero delta is struck slightly above the forward, not at spot.
w.tr: Sıfır deltalı bir straddle spotta değil, forward'ın biraz üstünde kurulur.
u: Setting up a delta-neutral straddle for a pure vol trade; explaining why an "ATM" straddle still has delta.
u.tr: Saf vol işlemi için delta-nötr straddle kurmak; "ATM" bir straddle'ın neden hâlâ delta taşıdığını açıklamak.
i: Call delta \(N(d_1)\) equals 0.5 when \(d_1 = 0\), i.e. \(\ln(S/K) + (r + \sigma^2/2)T = 0\). The \(\sigma^2/2\) term pushes the strike above the forward.
i.tr: Call delta'sı \(N(d_1)\), \(d_1 = 0\) iken 0,5 olur; yani \(\ln(S/K) + (r + \sigma^2/2)T = 0\). \(\sigma^2/2\) terimi strike'ı forward'ın üstüne iter.
h: Plug spot, rate, vol and time | Strike the straddle there for zero delta
h.tr: Spot, faiz, vol ve süreyi yerleştir | Sıfır delta için straddle'ı orada kur
e: Illustrative: S = 100, r = 0, σ = 30%, T = 1 → \(K = 100 e^{0.045} = 104.6\).
e.tr: Örnek: S = 100, r = 0, σ = %30, T = 1 → \(K = 100 e^{0,045} = 104,6\).
r: Illustrative: a trader buying a 1-year straddle on a high-vol stock strikes it about 5% above spot to avoid starting with a delta bias.
r.tr: Örnek (temsili): yüksek vol'lü bir hissede 1 yıllık straddle alan trader, delta yanlılığıyla başlamamak için strike'ı spotun yaklaşık %5 üstüne koyar.
calc: S=100 "Spot|Spot"; r=0 "Rate %|Faiz %"; v=30 "Vol %|Vol %"; T=1 "Years|Yıl" => "Zero-delta strike|Sıfır delta strike" = S*exp((r/100+(v/100)^2/2)*T)

@ ben-shortrebate | ben | 9 | 268 | ben-09-007 | eq | fwd | exact
n: Short rebate
n.tr: Açığa satış iadesi (short rebate)
f: \text{Short rebate} = \text{interest (usually central bank rate)} - \text{dividends} - \text{borrow cost}
w: What a short seller earns (or pays) for carrying a short stock position.
w.tr: Açığa satış yapanın short hisse pozisyonu taşıması karşılığında kazandığı (ya da ödediği).
u: Computing the carry of a short hedge, and why borrow cost enters option prices (usually on one side).
u.tr: Short hedge'in carry'sini hesaplamak ve ödünç maliyetinin opsiyon fiyatlarına neden (genelde tek tarafta) girdiğini anlamak.
i: You sell the stock and hold cash that earns interest, but you owe the dividends and pay the lender a fee. If the fee is high enough the rebate turns negative.
i.tr: Hisseyi satarsın ve faiz kazanan nakit tutarsın; ama temettüleri borçlusundur ve ödünç verene ücret ödersin. Ücret yeterince yüksekse iade negatife döner.
h: Take the cash rate | Subtract dividend yield and borrow fee | Positive = carry earned by the short
h.tr: Nakit faizini al | Temettü verimini ve ödünç ücretini çıkar | Pozitifse short'un kazandığı carry
e: Illustrative: rate 4%, dividend 2%, borrow 0.5% → rebate +1.5% a year.
e.tr: Örnek: faiz %4, temettü %2, ödünç %0,5 → iade yıllık +%1,5.
r: Illustrative: a hard-to-borrow stock with a 10% borrow fee makes a delta-hedged long put expensive to carry; puts on that name trade richer as a result.
r.tr: Örnek (temsili): %10 ödünç ücretli, bulunması zor bir hisse, delta-hedge'li long put'u taşımayı pahalılaştırır; sonuçta o isimdeki put'lar daha pahalı işlem görür.
calc: r=4 "Cash rate %|Nakit faizi %"; d=2 "Dividend yield %|Temettü verimi %"; b=0.5 "Borrow cost %|Ödünç maliyeti %" => "Short rebate %|Short iadesi %" = r-d-b

@ ben-merton | ben | 9 | 274–279 | ben-09-011 | credit | rv | dirty
n: Equity vol ≈ asset vol × leverage (Merton)
n.tr: Hisse vol'ü ≈ varlık vol'ü × kaldıraç (Merton)
f: \sigma_E = N(d_1)\,\sigma_V\,\frac{V}{E} \approx \sigma_V \times \frac{V}{E}
v: V, E :: firm (asset) value and equity value :: firma (varlık) değeri ve özsermaye değeri
v: \sigma_V :: asset volatility :: varlık volatilitesi
w: In Merton's model equity is a call on the firm's assets, so equity vol is asset vol amplified by leverage.
w.tr: Merton modelinde özsermaye firma varlıkları üzerine bir call'dur; bu yüzden hisse vol'ü kaldıraçla büyütülmüş varlık vol'üdür.
u: Capital-structure arbitrage: linking credit spreads and implied equity vol; seeing why falling equity raises vol (skew).
u.tr: Sermaye yapısı arbitrajı: kredi spread'leri ile hisse implied vol'ünü ilişkilendirmek; düşen hissenin vol'ü neden artırdığını (skew) görmek.
i: \(V = E + D\), \(E = \max(V - K, 0)\), \(D = K - \max(K - V, 0)\). The same asset moves are spread over a thinner slice of equity when leverage is high.
i.tr: \(V = E + D\), \(E = \max(V - K, 0)\), \(D = K - \max(K - V, 0)\). Kaldıraç yüksekken aynı varlık hareketleri daha ince bir özsermaye dilimine yayılır.
h: Estimate V/E (assets over market cap) | Multiply asset vol by it (and by \(N(d_1)\) if not deep ITM) | Compare with option implied
h.tr: V/E'yi (varlık bölü piyasa değeri) tahmin et | Varlık vol'ünü bununla (derin ITM değilse \(N(d_1)\) ile de) çarp | Opsiyon implied'ı ile karşılaştır
e: Illustrative: asset vol 10%, assets 3× equity → equity vol ≈ 30%; if equity halves and debt is unchanged, leverage rises and so does vol.
e.tr: Örnek: varlık vol %10, varlıklar özsermayenin 3 katı → hisse vol ≈ %30; hisse yarıya düşer ve borç aynı kalırsa kaldıraç ve vol artar.
r: Illustrative: a bank stock with thin equity versus assets shows high implied vol even in calm markets — Merton explains it as leverage, not news.
r.tr: Örnek (temsili): varlıklarına göre ince özsermayeli bir banka hissesi sakin piyasada bile yüksek implied vol gösterir — Merton bunu haber değil kaldıraç olarak açıklar.
x: \(N(d_1) \approx 1\) only when equity is deep in the money (low default risk). One of four credit-vol models the book lists; jump-diffusion and credit-induced skew add the default leg.
x.tr: \(N(d_1) \approx 1\) yalnızca özsermaye derin ITM'deyken (düşük temerrüt riski) geçerli. Kitabın sıraladığı dört kredi-vol modelinden biri; sıçramalı difüzyon ve kredi kaynaklı skew temerrüt bacağını ekler.
calc: sv=10 "Asset vol %|Varlık vol %"; L=3 "Assets / equity|Varlık / özsermaye" => "Equity vol ≈ %|Hisse vol ≈ %" = sv*L

@ ben-putcds | ben | 9 | 275, 281–284 | ben-09-013 | credit | hedge | exact
n: Deep OTM puts as a CDS substitute
n.tr: CDS yerine derin OTM put
f: \text{Number of puts} = \frac{(100\% - R)\times\text{Notional}}{\text{Strike}}, \qquad \text{Put price} \ge \frac{\text{Strike}\times\text{CDS price}}{100\% - R_{\text{implied}}}
v: R :: recovery rate :: geri kazanım oranı
w: How many low-strike puts pay the same as a CDS on default, and the floor that CDS pricing puts under those puts.
w.tr: Temerrütte bir CDS ile aynı ödemeyi yapmak için kaç düşük strike'lı put gerektiği ve CDS fiyatlamasının bu put'ların altına koyduğu taban.
u: Cross-asset hedging and relative value between credit and equity options.
u.tr: Kredi ile hisse opsiyonları arasında çapraz varlık hedge'i ve göreli değer.
i: On default the stock goes to near zero, so each put pays its strike. Match strike × number of puts to the CDS loss \((1 - R)\) × notional.
i.tr: Temerrütte hisse sıfıra yakın düşer, bu yüzden her put strike'ını öder. Strike × put sayısını CDS kaybına \((1 - R)\) × nominal eşitle.
h: Choose a deep OTM strike | Number of puts = \((1 - R) \times\) notional / strike | Compare put cost with CDS premium for the same horizon
h.tr: Derin OTM bir strike seç | Put sayısı = \((1 - R) \times\) nominal / strike | Aynı vade için put maliyetini CDS primiyle karşılaştır
e: Illustrative: notional 10m, recovery 40%, strike 5 → 1.2m puts.
e.tr: Örnek: nominal 10 milyon, geri kazanım %40, strike 5 → 1,2 milyon put.
r: Illustrative: a credit desk with no CDS liquidity on a name hedges jump-to-default with listed deep OTM puts instead.
r.tr: Örnek (temsili): bir isimde CDS likiditesi olmayan bir kredi masası, temerrüde sıçrama riskini listeli derin OTM put'larla hedge eder.
x: Puts pay strike only if the stock really goes to (near) zero; they also carry vol and skew exposure a CDS does not.
x.tr: Put'lar ancak hisse gerçekten sıfıra (yakın) düşerse strike öder; ayrıca CDS'te olmayan vol ve skew pozisyonu taşırlar.
calc: Nn=10000000 "CDS notional|CDS nominali"; R=40 "Recovery %|Geri kazanım %"; K=5 "Put strike|Put strike" => "Number of puts|Put sayısı" = (1-R/100)*Nn/K

@ ben-sortino | ben | 9 | 269 | ben-09-008 | eq | risk | exact
n: Sortino ratio
n.tr: Sortino oranı
f: \text{Sortino} = \frac{R - T}{DR}, \qquad DR = \left[\int_{-\infty}^{T}(T - x)^2 f(x)\,dx\right]^{1/2}
v: R :: return :: getiri
v: T :: target return :: hedef getiri
v: DR :: downside risk below the target :: hedefin altındaki aşağı yön riski
w: Return per unit of downside risk only.
w.tr: Yalnızca aşağı yönlü risk birimi başına getiri.
u: Judging skewed strategies (call overwriting, option selling) where standard deviation treats upside as risk.
u.tr: Standart sapmanın yukarı yönü de risk saydığı çarpık stratejileri (call overwriting, opsiyon satışı) değerlendirmek.
i: Investors mind losses, not gains. Counting only outcomes below the target stops a strategy from being punished for upside volatility.
i.tr: Yatırımcı kayıplara bakar, kazançlara değil. Yalnızca hedefin altındaki sonuçları saymak, stratejinin yukarı yönlü oynaklık yüzünden cezalandırılmasını önler.
h: Pick a target (e.g. zero or the risk-free rate) | Compute the root-mean-square shortfall below it | Divide excess return by it
h.tr: Bir hedef seç (sıfır ya da risksiz faiz) | Hedefin altındaki açığın karesel ortalamasının karekökünü al | Fazla getiriyi buna böl
e: Illustrative: return 8%, target 2%, downside deviation 6% → Sortino 1.0.
e.tr: Örnek: getiri %8, hedef %2, aşağı yön sapması %6 → Sortino 1,0.
r: Illustrative: comparing a call-overwriting fund with its index — Sharpe may look similar, but Sortino shows which one protects better on the downside.
r.tr: Örnek (temsili): call-overwriting yapan bir fonu endeksiyle karşılaştırmak — Sharpe benzer görünebilir, Sortino hangisinin aşağı yönde daha iyi koruduğunu gösterir.
calc: R=8 "Return %|Getiri %"; T=2 "Target %|Hedef %"; D=6 "Downside deviation %|Aşağı yön sapması %" => "Sortino|Sortino" = (R-T)/D
