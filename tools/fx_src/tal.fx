# Nassim Nicholas Taleb — Dynamic Hedging (1997). Source: the book's own text via the Delta Deck cards in each header.

@ tal-mirror | tal | 1 | 20–24 | tal-01-010,tal-01-011,tal-01-012 | vol | hedge | exact
n: Mirror-image rule (puts ↔ calls with forwards)
n.tr: Ayna kuralı (forward'larla put ↔ call)
f: P + xF = C - (1 - x)F, \qquad \text{Straddle} = 2P + 0.6F = 2C - 1.4F
v: x :: delta hedge (in forward units) held against the put :: put'a karşı tutulan delta hedge'i (forward birimi)
v: F :: forward on the same expiry :: aynı vadeli forward
w: Any delta-hedged put is the same position as the same-strike call with the opposite forward hedge; butterflies built with calls equal those built with puts.
w.tr: Delta-hedge'li her put, aynı strike'lı call'un ters forward hedge'li haliyle aynı pozisyondur; call'larla kurulan kelebekler put'larla kurulanlara eşittir.
u: Translating positions between calls and puts; spotting that two "different" books are identical; pin risk on listed options where parity can fail at expiry.
u.tr: Pozisyonları call ve put arasında çevirmek; "farklı" iki kitabın aynı olduğunu görmek; vadede paritenin bozulabildiği listeli opsiyonlarda pin riski.
i: \(C = P + F\) (put–call parity in forward terms). Substitute and the deltas simply move between the option and the forward.
i.tr: \(C = P + F\) (forward cinsinden put–call paritesi). Yerine koyunca deltalar yalnızca opsiyon ile forward arasında yer değiştirir.
h: Write every put as C − F (or call as P + F) | Collect the forward terms | Read the net forward as the true hedge
h.tr: Her put'u C − F (ya da call'u P + F) olarak yaz | Forward terimlerini topla | Net forward'ı gerçek hedge olarak oku
e: [book] A 30%-delta-hedged put: \(P + 0.3F = (C - F) + 0.3F = C - 0.7F\). A straddle hedged with 0.6F: \(2P + 0.6F = 2C - 1.4F\).
e.tr: [book] %30 deltayla hedge'lenmiş put: \(P + 0,3F = (C - F) + 0,3F = C - 0,7F\). 0,6F ile hedge'li straddle: \(2P + 0,6F = 2C - 1,4F\).
r: Illustrative: one trader is "long puts, long futures", another "long calls" — same strikes, same risk; the mirror rule ends the argument.
r.tr: Örnek (temsili): bir trader "long put, long vadeli", diğeri "long call" — aynı strike'lar, aynı risk; ayna kuralı tartışmayı bitirir.
also: sot | 3 | 35–39 | sot-03-024

@ tal-earlyex | tal | 1 | 24–26 | tal-01-013,tal-01-014 | fx | price | dirty
n: Soft vs hard American: early-exercise carry test
n.tr: Yumuşak ve sert Amerikan: erken kullanım carry testi
f: \text{Soft: } \text{Intrinsic}\times r\times\frac{d}{360} \;\;\text{vs time value}, \qquad \text{Hard: } (r_f - r_d)\times S\times\frac{d}{360} + \text{soft term}
v: d :: days to expiry :: vadeye gün
v: r_f - r_d :: carry earned by owning the high-yield asset :: yüksek getirili varlığı tutmanın kazandırdığı carry
w: Whether holding an American option instead of exercising costs more than its remaining time value — through financing the premium (soft) and through the underlying's carry (hard).
w.tr: Kullanmak yerine bir Amerikan opsiyonu tutmanın, primi finanse etmek (yumuşak) ve dayanağın carry'si (sert) yoluyla, kalan zaman değerinden fazlaya mal olup olmadığı.
u: Deciding early exercise; treating "pseudo-European" options correctly; FX options on high-yield currencies.
u.tr: Erken kullanım kararı; "sözde Avrupa" opsiyonları doğru ele almak; yüksek faizli para birimleri üzerindeki FX opsiyonları.
i: Deep ITM, the option is mostly cash tied up; if what that cash (or owning the high-yielder) earns exceeds the option's remaining insurance value, exercise. Calls on the high-yield currency get exercised; puts on it behave European.
i.tr: Derin ITM'de opsiyon büyük ölçüde bağlanmış nakittir; o nakdin (ya da yüksek faizliyi tutmanın) kazandıracağı, opsiyonun kalan sigorta değerini aşarsa kullan. Yüksek faizli para birimi üzerindeki call'lar kullanılır; put'lar Avrupa tipi gibi davranır.
h: Compute intrinsic × rate × days/360 | Add the carry differential × spot × days/360 for hard Americans | Exercise if the sum exceeds time value
h.tr: İçsel değer × faiz × gün/360 hesapla | Sert Amerikanlarda carry farkı × spot × gün/360 ekle | Toplam zaman değerini aşarsa kullan
e: [book] 3-month 80 call, spot 100, 6% rates: financing the 20 of intrinsic costs \(20 \times 90/360 \times 0.06 = 0.30\). On a currency paying 20% vs 6% domestic: \(0.14 \times 100 \times 90/360 = 3.5\) more.
e.tr: [book] 3 aylık 80 call, spot 100, faiz %6: 20'lik içsel değeri finanse etmek \(20 \times 90/360 \times 0,06 = 0,30\) tutar. %20 faizli bir para biriminde, yerli %6'ya karşı: \(0,14 \times 100 \times 90/360 = 3,5\) daha.
r: Illustrative: an American USD put / TRY call deep in the money is a strong exercise candidate because holding TRY earns far more than USD.
r.tr: Örnek (temsili): derin ITM bir Amerikan USD put / TRY call güçlü bir kullanım adayıdır çünkü TL tutmak USD'den çok daha fazla kazandırır.
x: Ignores the option's remaining optionality beyond time value; the book warns never to trust American prices on cash instruments since carry can change.
x.tr: Zaman değeri dışındaki kalan opsiyonelliği yok sayar; kitap carry değişebileceği için nakit enstrümanlardaki Amerikan fiyatlara asla güvenilmemesi gerektiği konusunda uyarır.
calc: I=20 "Intrinsic value|İçsel değer"; r=6 "Domestic rate %|Yerli faiz %"; rf=20 "Underlying yield %|Dayanak getirisi %"; S=100 "Spot|Spot"; d=90 "Days|Gün" => "Soft cost of not exercising|Kullanmamanın yumuşak maliyeti" a = I*r/100*d/360 ; "Hard carry term|Sert carry terimi" b = (rf-r)/100*S*d/360 ; "Total threshold vs time value|Zaman değerine karşı toplam eşik" = a+b

@ tal-tailing | tal | 1 | 29–32 | tal-01-016,tal-01-018 | rates | hedge | exact
n: Tailing a forward hedge with futures; forward-forward
n.tr: Forward hedge'ini vadeliyle "tailing"; forward-forward
f: h = e^{-rt}, \qquad FF(t_1, t_2) = \frac{F(t_2)}{F(t_1)}
v: h :: futures per unit of forward :: forward birimi başına vadeli
v: r :: zero rate to forward delivery :: forward teslimine sıfır faiz
w: Futures pay P/L today, forwards at delivery, so a forward is hedged with slightly fewer futures.
w.tr: Vadeliler K/Z'yi bugün, forward'lar teslimde öder; bu yüzden bir forward biraz daha az vadeliyle hedge edilir.
u: Hedging OTC forwards with listed futures; long-dated hedges where the difference is material.
u.tr: OTC forward'ları listeli vadelilerle hedge etmek; farkın önemli olduğu uzun vadeli hedge'ler.
i: A futures gain can be invested until the forward settles; the forward's gain is only a present value. Scale futures by the discount factor.
i.tr: Vadeli kazancı forward kapanana kadar yatırılabilir; forward'ın kazancı yalnızca bir bugünkü değerdir. Vadelileri iskonto faktörüyle ölçekle.
h: Compute the zero rate to delivery | Futures = forward face × \(e^{-rt}\)
h.tr: Teslime sıfır faizi hesapla | Vadeli = forward nominali × \(e^{-rt}\)
e: [book] 90 days at 6%: \(h = e^{-0.06 \times 0.25} = 0.985\). DEM futures up one tick to 0.71 on DEM 12.5m: futures profit 125,000 paid now vs forward 126,900 realised in 90 days.
e.tr: [book] %6'dan 90 gün: \(h = e^{-0,06 \times 0,25} = 0,985\). 12,5 milyon DEM'de DEM vadelisi 0,71'e çıkıyor: vadeli kârı 125.000 şimdi, forward 126.900 ise 90 gün sonra.
r: Illustrative: hedging a 1-year USDTRY forward at a 40% TRY rate with VİOP futures needs noticeably fewer contracts than the face — tailing matters at high rates.
r.tr: Örnek (temsili): %40 TL faizinde 1 yıllık USDTRY forward'ını VİOP vadelisiyle hedge etmek nominalden belirgin şekilde daha az kontrat gerektirir — yüksek faizde tailing önemlidir.
calc: r=6 "Rate %|Faiz %"; t=0.25 "Years|Yıl"; Nf=12500000 "Forward face|Forward nominali" => "Hedge ratio h|Hedge oranı h" h = exp(-r/100*t) ; "Futures face needed|Gereken vadeli nominali" = Nf*h

@ tal-arcsine | tal | 3 | 66–67 | tal-03-014 | quant | risk | exact
n: Arcsine law of trader P/L
n.tr: Trader K/Z'sinin arksinüs yasası
f: f(x) = \frac{1}{\pi\sqrt{x(1-x)}}, \qquad P(X \le x) = \frac{2}{\pi}\arcsin\sqrt{x}
v: x :: fraction of the year a fair-game trader is "in the black" :: adil oyundaki bir trader'ın yılın "kârda" geçirdiği kısmı
w: In a purely random P/L, being in the black 1 or 11 months a year is much more likely than 6 — 6 is the least likely.
w.tr: Tamamen rastgele bir K/Z'de yılın 1 ya da 11 ayını kârda geçirmek 6 aydan çok daha olasıdır — 6 en az olası olandır.
u: Judging trader performance: long winning or losing streaks are expected from luck alone.
u.tr: Trader performansını değerlendirmek: uzun kazanç ya da kayıp serileri yalnızca şanstan da beklenir.
i: A random walk that drifts away from zero tends to stay on that side for a long time; crossings are rarer than intuition says.
i.tr: Sıfırdan uzaklaşan bir rastgele yürüyüş uzun süre o tarafta kalma eğilimindedir; geçişler sezgiden daha seyrektir.
h: Plug a fraction x | P(X ≤ x) is the chance of being in the black at most that fraction of the time
h.tr: Bir oran x yerleştir | P(X ≤ x), en fazla o oranda kârda kalma olasılığıdır
e: Illustrative: \(P(X \le 1/12) = \tfrac{2}{\pi}\arcsin\sqrt{0.0833} \approx 18.6\%\) — a pure-luck trader is in the black at most one month in nearly a fifth of years, and (by symmetry) at least eleven months in another fifth.
e.tr: Örnek: \(P(X \le 1/12) = \tfrac{2}{\pi}\arcsin\sqrt{0,0833} \approx \%18,6\) — salt şansla işlem yapan bir trader yılların yaklaşık beşte birinde en fazla bir ay kârdadır ve (simetriden) başka bir beşte birinde en az on bir ay.
r: Illustrative: the book's rules: a large share of a non-market-maker's profit is luck; the luck/skill ratio falls with trading frequency; do not use Sharpe ratios on nonlinear books.
r.tr: Örnek (temsili): kitabın kuralları: piyasa yapıcı olmayan bir trader'ın kârının büyük kısmı şanstır; şans/beceri oranı işlem sıklığıyla düşer; doğrusal olmayan kitaplarda Sharpe oranı kullanma.
x: Exact for a driftless random walk; a strong drift changes it.
x.tr: Driftsiz rastgele yürüyüş için tamdır; güçlü bir drift değiştirir.
calc: x=0.0833 "Fraction of time in the black|Kârda geçen zaman oranı" => "P(X ≤ x)|P(X ≤ x)" = 2/pi*asin(sqrt(x))

@ tal-leland | tal | 4 | 77 | tal-04-008 | vol | price | exact
n: Leland break-even vol with transaction costs
n.tr: İşlem maliyetli Leland başabaş vol'ü
f: \sigma_L = \sigma\sqrt{1 + A}, \qquad A = \sqrt{\frac{2}{\pi}}\,\frac{k}{\sigma\sqrt{\delta t}}, \qquad \sigma(\Gamma) = \sigma\sqrt{1 + A\,\text{sign}(\Gamma)}
v: k :: round-trip transaction cost (%) :: gidiş-dönüş işlem maliyeti (%)
v: \delta t :: time between rehedges (years) :: yeniden hedge'ler arası süre (yıl)
w: The vol a short-option hedger must charge (and a long hedger can afford) once rehedging costs are included.
w.tr: Yeniden hedge maliyetleri dahil edildiğinde short opsiyon hedge edenin istemesi (ve long hedge edenin ödeyebileceği) vol.
u: Setting bid/offer vols according to the cost of hedging; seeing why frequent hedging is expensive.
u.tr: Bid/offer vol'lerini hedge maliyetine göre belirlemek; sık hedge'in neden pahalı olduğunu görmek.
i: Each rehedge crosses the spread; more frequent hedges and wider spreads mean a bigger markup. Short gamma pays it (higher break-even), long gamma receives it (lower).
i.tr: Her yeniden hedge spread'i geçer; daha sık hedge ve daha geniş spread daha büyük ek fiyat demektir. Short gamma bunu öder (daha yüksek başabaş), long gamma alır (daha düşük).
h: Estimate k and your hedging interval | Compute A | Short: price at \(\sigma\sqrt{1+A}\); long: \(\sigma\sqrt{1-A}\)
h.tr: k'yı ve hedge aralığını tahmin et | A'yı hesapla | Short: \(\sigma\sqrt{1+A}\)'dan fiyatla; long: \(\sigma\sqrt{1-A}\)
e: Illustrative: σ = 20%, k = 0.2%, daily hedging → \(A = 0.798 \times 0.002/(0.2 \times 0.063) = 0.127\) → short break-even 21.2%, long 18.7%.
e.tr: Örnek: σ = %20, k = %0,2, günlük hedge → \(A = 0,798 \times 0,002/(0,2 \times 0,063) = 0,127\) → short başabaş %21,2, long %18,7.
r: Illustrative: a market maker in illiquid single-stock options widens vol quotes because the stock's spread makes every rehedge costly.
r.tr: Örnek (temsili): likit olmayan tek hisse opsiyonlarında piyasa yapıcı, hissenin spread'i her yeniden hedge'i pahalı kıldığı için vol kotasyonlarını genişletir.
x: A book is not monotonically long or short vol, and real costs depend on more than gamma's sign — the book calls dynamic analysis under variable costs an open area.
x.tr: Bir kitap tek yönlü long ya da short vol değildir ve gerçek maliyetler gamma'nın işaretinden fazlasına bağlıdır — kitap değişken maliyetler altında dinamik analizi açık bir alan olarak niteler.
calc: v=20 "Vol %|Vol %"; k=0.2 "Round-trip cost %|Gidiş-dönüş maliyet %"; dt=0.003968 "Hedge interval (y)|Hedge aralığı (yıl)" => "A|A" A = sqrt(2/pi)*k/100/(v/100*sqrt(dt)) ; "Short break-even vol %|Short başabaş vol %" = v*sqrt(1+A) ; "Long break-even vol %|Long başabaş vol %" = v*sqrt(1-A)

@ tal-arbduration | tal | 5 | 84–85 | tal-05-006 | vol | risk | exact
n: Duration of arbitrage
n.tr: Arbitraj süresi (duration of arbitrage)
f: D_{arb} = \frac{\sum_i |N_i|\,T_i}{\sum_i |N_i|}
v: N_i, T_i :: absolute amount and time to expiry of each leg :: her bacağın mutlak tutarı ve vadeye süresi
w: How long the capital and attention of a relative-value book are tied up, regardless of its P/L risk.
w.tr: Bir göreli değer kitabının sermaye ve ilgisinin, K/Z riskinden bağımsız olarak ne kadar süre bağlı kaldığı.
u: Comparing arbitrage books; seeing why "guaranteed profit later" is unattractive under short accounting horizons.
u.tr: Arbitraj kitaplarını karşılaştırmak; kısa muhasebe ufuklarında "sonra garantili kâr"ın neden cazip olmadığını görmek.
i: Absolute values: long and short legs both tie up the book, they do not cancel here.
i.tr: Mutlak değerler: long ve short bacakların ikisi de kitabı bağlar, burada birbirini götürmez.
h: Take absolute notionals and maturities | Weighted average maturity
h.tr: Mutlak nominalleri ve vadeleri al | Ağırlıklı ortalama vade
e: [book] Long 1 year and short 2 years in equal amounts → 1.5 years.
e.tr: [book] Eşit tutarda 1 yıl long ve 2 yıl short → 1,5 yıl.
r: Illustrative: a convergence trade between two government curves pays in three years — the book's point: the same trade is great for a patient fund and terrible for a desk judged quarterly.
r.tr: Örnek (temsili): iki devlet eğrisi arasındaki bir yakınsama işlemi üç yılda kazandırır — kitabın noktası: aynı işlem sabırlı bir fon için harika, çeyreklik değerlendirilen bir masa için berbattır.
calc: N1=100 "Leg 1 amount|1. bacak tutarı"; T1=1 "Leg 1 years|1. bacak yıl"; N2=-100 "Leg 2 amount|2. bacak tutarı"; T2=2 "Leg 2 years|2. bacak yıl" => "Duration of arbitrage (y)|Arbitraj süresi (yıl)" = (abs(N1)*T1+abs(N2)*T2)/(abs(N1)+abs(N2))

@ tal-rule157 | tal | 6 | 89–98 | tal-06-003,tal-06-009,tal-24-001 | vol | conv | dirty
n: 15.7% vol ≈ 1% a day; "rubber time" vol for weekends
n.tr: %15,7 vol ≈ günde %1; hafta sonu için "lastik zaman" vol'ü
f: \sigma_t = \sigma_{\text{day}}\sqrt{t}, \qquad \sigma_{\text{input}} = \frac{\text{expected move over the period}}{\sqrt{\text{calendar days}}}\times\sqrt{247}
v: 247 :: business days per year in the book :: kitapta yıllık iş günü
w: Taleb's anchor: 15.7% annual vol is 1% a day (\(\sqrt{247} \approx 15.7\)); and how to adjust the vol you type into a model when calendar days and trading days differ.
w.tr: Taleb'in çapası: %15,7 yıllık vol günde %1'dir (\(\sqrt{247} \approx 15,7\)); ve takvim günleri ile işlem günleri farklı olduğunda modele girilen vol'ün nasıl ayarlanacağı.
u: Pricing short-dated options across weekends and holidays; converting between daily and annual vol.
u.tr: Hafta sonları ve tatiller boyunca kısa vadeli opsiyon fiyatlamak; günlük ve yıllık vol arasında dönüşüm.
i: Vol and the square root of time do the same job. If the model counts 4 calendar days but only 2 trade, lower the input vol so \(\sigma\sqrt{t}\) gives the real expected move.
i.tr: Vol ve zamanın karekökü aynı işi görür. Model 4 takvim günü sayıyor ama yalnızca 2'sinde işlem varsa, \(\sigma\sqrt{t}\) gerçek beklenen hareketi versin diye girdi vol'ünü düşür.
h: Expected move = daily vol × √(business days) | Divide by √(calendar days) | Multiply by √247 for the annual input
h.tr: Beklenen hareket = günlük vol × √(iş günü) | √(takvim günü)'ne böl | Yıllık girdi için √247 ile çarp
e: [book] 15.7% vol → 1% a day, 2.23% in 5 days, 4.47% in 20 days. A Friday-to-Tuesday option (2 business days, 4 calendar): \(\sigma_{input} = 1.41\%/\sqrt{4} \times \sqrt{247} = 11.08\%\).
e.tr: [book] %15,7 vol → günde %1, 5 günde %2,23, 20 günde %4,47. Cuma'dan Salı'ya bir opsiyon (2 iş günü, 4 takvim günü): \(\sigma_{input} = \%1,41/\sqrt{4} \times \sqrt{247} = \%11,08\).
r: Illustrative: pricing a weekly option across a long holiday on BIST: input vol should drop so the holiday days carry little or no variance.
r.tr: Örnek (temsili): BİST'te uzun bir bayram boyunca haftalık opsiyon fiyatlarken: bayram günleri az ya da hiç varyans taşımasın diye girdi vol'ü düşmeli.
x: Some desks give weekends partial weight (news happens on idle days); the right split is a judgement call.
x.tr: Bazı masalar hafta sonlarına kısmi ağırlık verir (haberler boş günlerde de olur); doğru bölüşüm bir muhakeme meselesidir.
calc: v=15.7 "Annual vol %|Yıllık vol %"; b=2 "Business days|İş günü"; c=4 "Calendar days|Takvim günü" => "Daily move %|Günlük hareket %" d = v/sqrt(247) ; "Expected move over period %|Dönem boyunca beklenen hareket %" m = d*sqrt(b) ; "Vol to input (calendar-day model) %|Girilecek vol (takvim günü modeli) %" = m/sqrt(c)*sqrt(247)
also: pfe | 8 | 205 | c08-004
also: pfe | 10 | 291–292 | c10-014

@ tal-parkinsonratio | tal | 6 | 101–107 | tal-06-011,tal-06-012,tal-06-014 | vol | volest | dirty
n: Parkinson number ≈ 1.67 × vol; variance ratio test
n.tr: Parkinson sayısı ≈ 1,67 × vol; varyans oranı testi
f: P = \sqrt{\frac{1}{n}\sum\left(\ln\frac{S_H}{S_L}\right)^2} \approx 1.67\,\sigma', \qquad VR(q) = \frac{\text{Var}(r_t + \cdots + r_{t-q+1})}{q\,\text{Var}(r_t)}
v: \sigma' :: close-to-close (mean-free) vol over the same period :: aynı dönemin kapanıştan kapanışa (ortalamasız) vol'ü
v: VR :: 1 random walk, < 1 mean reversion, > 1 trend :: 1 rastgele yürüyüş, < 1 ortalamaya dönüş, > 1 trend
w: The average high-low range should be about 1.67 times the vol if prices follow a random walk; and vol measured at different sampling frequencies should agree. Deviations reveal mean reversion or trend.
w.tr: Fiyatlar rastgele yürüyüşse ortalama en yüksek-en düşük aralık vol'ün yaklaşık 1,67 katı olmalı; farklı örnekleme sıklıklarında ölçülen vol'ler tutmalı. Sapmalar ortalamaya dönüşü ya da trendi ele verir.
u: Barrier pricing and stop placement (how far does the day travel?); detecting intraday mean reversion or trends.
u.tr: Bariyer fiyatlama ve stop yerleşimi (gün ne kadar yol alır?); gün içi ortalamaya dönüşü ya da trendi fark etmek.
i: If the range is small relative to close-to-close vol, the market reverts intraday; if hourly vol beats daily vol, the same. Use it in reverse to infer the distribution of daily highs and lows from known vol.
i.tr: Aralık kapanıştan kapanışa vol'e göre küçükse piyasa gün içinde geri döner; saatlik vol günlüğü geçerse aynı şey. Bilinen vol'den günlük en yüksek ve en düşüklerin dağılımını çıkarmak için tersine kullan.
h: Compute P from highs and lows | Divide by close-to-close vol (same units) | ≈ 1.67 random walk; well below → mean reversion; also compare q-day variance with q × 1-day variance
h.tr: En yüksek ve en düşüklerden P'yi hesapla | Kapanıştan kapanışa vol'e böl (aynı birim) | ≈ 1,67 rastgele yürüyüş; belirgin altı → ortalamaya dönüş; ayrıca q günlük varyansı q × 1 günlük varyansla karşılaştır
e: [book] A market moving 1% a day should move \(\sqrt{20} = 4.47\%\) over 20 business days; otherwise it is trending or mean-reverting.
e.tr: [book] Günde %1 oynayan bir piyasa 20 iş gününde \(\sqrt{20} = \%4,47\) oynamalı; yoksa trend ya da ortalamaya dönüş vardır.
r: Illustrative: the book notes traders see higher vol when sampling hourly in the S&P 500 and Eurodollars — intraday mean reversion.
r.tr: Örnek (temsili): kitap, trader'ların S&P 500 ve Eurodolar'da saatlik örneklemede daha yüksek vol gördüğünü not eder — gün içi ortalamaya dönüş.
x: Parkinson assumes a 24-hour market with no gaps; highs and lows can be misprints or manipulated; otherwise prefer Garman–Klass.
x.tr: Parkinson boşluksuz 24 saatlik bir piyasa varsayar; en yüksek ve en düşükler hatalı ya da manipüle edilmiş olabilir; aksi halde Garman–Klass tercih et.
also: ben | 8 | 242–244 | ben-08-009
calc: P=1.6 "Average daily range ln(H/L) %|Ortalama günlük aralık ln(Y/D) %"; s=1 "Daily close-to-close vol %|Günlük kapanıştan kapanışa vol %"; q=20 "q days|q gün"; vq=4 "Observed q-day move SD %|Gözlenen q günlük hareket SS %" => "P / σ' (≈ 1.67 random walk)|P / σ' (≈ 1,67 rastgele yürüyüş)" = P/s ; "Expected q-day SD %|Beklenen q günlük SS %" = s*sqrt(q) ; "Variance ratio VR(q)|Varyans oranı VR(q)" = vq^2/(q*s^2)

@ tal-delta | tal | 7 | 118–127 | tal-07-009,tal-07-012,tal-07-013 | fx | greeks | exact
n: Discrete delta; cash, forward and futures deltas
n.tr: Kesikli delta; nakit, forward ve vadeli deltaları
f: \Delta = \tfrac12\left(\frac{\Delta F^-}{\Delta U^-} + \frac{\Delta F^+}{\Delta U^+}\right), \qquad \Delta_{\text{fwd}} = e^{-r_f t}, \qquad \Delta_{\text{fut}} = e^{(r - r_f)t}
w: A trader's delta uses finite up and down moves (it picks up some gamma); and the hedge quantity differs depending on whether you hedge with spot, forwards or futures.
w.tr: Trader'ın delta'sı sonlu yukarı ve aşağı hareketleri kullanır (biraz gamma yakalar); ve hedge miktarı spot, forward ya da vadeli ile hedge etmene göre değişir.
u: Hedging FX options with the right instrument; converting a forward-based 50 delta into cash.
u.tr: FX opsiyonlarını doğru araçla hedge etmek; forward bazlı 50 deltayı nakde çevirmek.
i: A forward pays its P/L at maturity, so its spot sensitivity is \(e^{(r-r_f)t}\) discounted by \(e^{-rt}\): only the foreign rate survives. A future pays now, so no discounting.
i.tr: Forward K/Z'sini vadede öder; spot duyarlılığı \(e^{(r-r_f)t}\), \(e^{-rt}\) ile iskontolanır: yalnızca yabancı faiz kalır. Vadeli hemen öder, iskonto yok.
h: Reprice the option a set amount up and down | Average the two slopes | Convert to the hedge instrument with the forward or futures factor
h.tr: Opsiyonu belirli bir miktar yukarı ve aşağı yeniden fiyatla | İki eğimin ortalamasını al | Forward ya da vadeli çarpanıyla hedge aracına çevir
e: [book] A call gaining 0.05 when the underlying goes from 100 to 100.1 has delta 0.05/0.10 = 50%.
e.tr: [book] Dayanak 100'den 100,1'e çıkınca 0,05 kazanan bir call'un deltası 0,05/0,10 = %50'dir.
r: Illustrative: a USDTRY option desk hedging with VİOP futures divides spot delta by \(e^{(r_{TRY} - r_{USD})t}\) — at high TRY rates that is far from 1.
r.tr: Örnek (temsili): VİOP vadelisiyle hedge eden bir USDTRY opsiyon masası spot deltayı \(e^{(r_{TRY} - r_{USD})t}\)'ye böler — yüksek TL faizinde bu 1'den çok uzaktır.
calc: d=0.5 "Spot (cash) delta|Spot (nakit) delta"; r=40 "Domestic rate %|Yerli faiz %"; rf=4 "Foreign rate %|Yabancı faiz %"; t=0.5 "Years|Yıl" => "Forward-equivalent hedge|Forward eşdeğer hedge" = d/exp(-rf/100*t) ; "Futures-equivalent hedge|Vadeli eşdeğer hedge" = d/exp((r-rf)/100*t)

@ tal-varequiv | tal | 7 | 127 | tal-07-014 | vol | risk | dirty
n: Delta-gamma "equivalent position" for VaR
n.tr: VaR için delta-gamma "eşdeğer pozisyon"
f: \text{Equivalent position} = \text{face}\times\left(\Delta\times\text{move} + \tfrac{1}{2}\Gamma\times\text{move}^2\right)
w: The common (and, per the book, poor) way to feed options into VaR.
w.tr: Opsiyonları VaR'a sokmanın yaygın (ve kitaba göre zayıf) yolu.
u: Quick risk aggregation — and knowing its blind spots.
u.tr: Hızlı risk toplama — ve kör noktalarını bilmek.
i: It is a second-order Taylor expansion. A vega-neutral risk reversal shows zero VaR here while carrying real risk; you need shadow gamma (delta change including the vol move) or full repricing.
i.tr: İkinci dereceden Taylor açılımıdır. Vega-nötr bir risk reversal burada sıfır VaR gösterir ama gerçek risk taşır; gölge gamma (vol hareketini de içeren delta değişimi) ya da tam yeniden fiyatlama gerekir.
h: Choose the expected move (e.g. one daily SD) | Apply the formula | Cross-check by repricing at large moves
h.tr: Beklenen hareketi seç (ör. bir günlük SS) | Formülü uygula | Büyük hareketlerde yeniden fiyatlayarak kontrol et
e: Illustrative: face 10m, Δ = 0.4, Γ = 0.05 per 1%, move 2% → \(10\text{m} \times (0.8\% + 0.1\%) = 90{,}000\).
e.tr: Örnek: nominal 10 milyon, Δ = 0,4, Γ = %1 başına 0,05, hareket %2 → \(10\text{m} \times (\%0,8 + \%0,1) = 90.000\).
r: Illustrative: the book's example: a risk reversal with zero delta, zero gamma and zero vega reports no VaR, yet it loses badly when the market drops and vol jumps.
r.tr: Örnek (temsili): kitabın örneği: sıfır delta, sıfır gamma ve sıfır vega'lı bir risk reversal VaR göstermez, ama piyasa düşüp vol sıçrayınca ağır kaybettirir.
x: Misses vol moves, skew, jumps and higher-order terms; the book says practice moved to repricing at simulated large moves.
x.tr: Vol hareketlerini, skew'i, sıçramaları ve yüksek dereceli terimleri kaçırır; kitap pratiğin simüle büyük hareketlerde yeniden fiyatlamaya geçtiğini söyler.
calc: N=10000000 "Face|Nominal"; d=0.4 "Delta|Delta"; g=0.05 "Gamma (delta per 1%)|Gamma (%1 başına delta)"; m=2 "Move %|Hareket %" => "Equivalent position|Eşdeğer pozisyon" = N*(d*m/100+0.5*g*m*m/100)

@ tal-shadowgamma | tal | 8 | 138–140 | tal-08-004 | vol | greeks | exact
n: Shadow gamma
n.tr: Gölge gamma
f: \Gamma^{+}_{\text{shadow}}(x_0) = \frac{\Delta(x, V + \text{Sig}(x)) - \Delta(x_0, V)}{x - x_0}
v: \text{Sig}(x) :: the vol change you predict when spot moves to x :: spot x'e gittiğinde öngördüğün vol değişimi
w: Gamma recomputed with the vol you expect after the move, not today's vol.
w.tr: Bugünkü vol ile değil, hareketten sonra beklediğin vol ile yeniden hesaplanmış gamma.
u: Managing wings and skew positions where spot and vol move together; overnight hedging plans.
u.tr: Spot ve vol'ün birlikte hareket ettiği kanat ve skew pozisyonlarını yönetmek; gece hedge planları.
i: Jumps almost always bring vol moves. Ignoring that makes gamma "an entirely theoretical workout" — the book's rule: predict, don't model.
i.tr: Sıçramalar neredeyse her zaman vol hareketi getirir. Bunu yok saymak gamma'yı "tamamen teorik bir egzersiz" yapar — kitabın kuralı: modelleme, tahmin et.
h: Choose scenario spots (e.g. ±2%) | Predict vol at each | Reprice delta with that vol | Divide delta change by spot change
h.tr: Senaryo spotları seç (ör. ±%2) | Her birinde vol'ü tahmin et | Delta'yı o vol ile yeniden fiyatla | Delta değişimini spot değişimine böl
e: [book] Long wings, vol +1 point at 98 or 102: overnight at 98 he buys 731 units instead of 645; at 102 sells 698 instead of 612.
e.tr: [book] Long kanatlar, 98'de ya da 102'de vol +1 puan: gece 98'de 645 yerine 731 birim alır; 102'de 612 yerine 698 satar.
r: Illustrative: a short-put book's plain gamma says "buy 1,000 on a 3% drop", but with the vol jump the deltas balloon — shadow gamma gives the real order size.
r.tr: Örnek (temsili): short put kitabının düz gamma'sı "%3 düşüşte 1.000 al" der, ama vol sıçramasıyla deltalar şişer — gölge gamma gerçek emir büyüklüğünü verir.

@ tal-multivega | tal | 9 | 158–161, 446–449 | tal-09-010,tal-28-002 | vol | risk | exact
n: Multifactor vega and correlation-matrix VaR
n.tr: Çok faktörlü vega ve korelasyon matrisli VaR
f: E_i = \text{vega}_i\times\text{vol-of-vol}_i, \qquad \text{Risk} = \sqrt{E^{\top} M E}
v: E :: vector of exposures per bucket (in money for a 1-SD move) :: kova başına pozisyon vektörü (1 SS hareket için para cinsinden)
v: M :: correlation matrix between buckets :: kovalar arası korelasyon matrisi
w: One risk number for exposures spread across vol buckets (or assets), letting neighbouring buckets offset more than distant ones.
w.tr: Vol kovalarına (ya da varlıklara) yayılmış pozisyonlar için tek bir risk rakamı; komşu kovaların uzak olanlardan daha fazla birbirini dengelemesine izin verir.
u: Aggregating term-structure vega risk; simple parametric VaR across instruments.
u.tr: Vade yapısı vega riskini toplamak; enstrümanlar arası basit parametrik VaR.
i: Exposures are combined like portfolio variance: perfectly correlated buckets add, uncorrelated ones add in quadrature, negatively correlated ones offset.
i.tr: Pozisyonlar portföy varyansı gibi birleştirilir: tam korelasyonlu kovalar toplanır, korelasyonsuzlar karelerin karekökü gibi, negatif korelasyonlular birbirini dengeler.
h: Bucket vega by forward-forward period | Multiply by each bucket's daily vol-of-vol | Combine with the correlation matrix
h.tr: Vega'yı forward-forward dönemlerine göre kovala | Her kovanın günlük vol-of-vol'üyle çarp | Korelasyon matrisiyle birleştir
e: Illustrative: two buckets with exposures +100k and −80k and correlation 0.33 → \(\sqrt{100^2 + 80^2 - 2 \times 0.33 \times 100 \times 80}\,\text{k} \approx 105\text{k}\).
e.tr: Örnek: +100 bin ve −80 bin pozisyonlu, 0,33 korelasyonlu iki kova → \(\sqrt{100^2 + 80^2 - 2 \times 0,33 \times 100 \times 80}\,\text{bin} \approx 105\text{ bin}\).
r: Illustrative: long 1-month, short 6-month vega looks hedged, but with the book's DEM matrix (0–30 vs 180–360 correlation about 0.1) almost none of it offsets.
r.tr: Örnek (temsili): 1 aylık long, 6 aylık short vega hedge'li görünür, ama kitabın DEM matrisiyle (0–30 ile 180–360 arası korelasyon yaklaşık 0,1) neredeyse hiçbiri dengelenmez.
x: The matrix depends on the sample period; correlation may not capture how vol buckets really co-move.
x.tr: Matris örnek dönemine bağlıdır; korelasyon vol kovalarının gerçekte nasıl birlikte hareket ettiğini yakalamayabilir.
calc: e1=100000 "Exposure 1|Pozisyon 1"; e2=-80000 "Exposure 2|Pozisyon 2"; r=0.33 "Correlation|Korelasyon" => "Combined risk|Birleşik risk" = sqrt(e1^2+e2^2+2*r*e1*e2)

@ tal-alpha | tal | 10 | 178–182 | tal-10-009,tal-10-010 | vol | greeks | exact
n: Gamma rent (alpha) and the market maker's scaling rules
n.tr: Gamma kirası (alpha) ve piyasa yapıcının ölçekleme kuralları
f: \alpha = \frac{\Theta}{\Gamma} = \tfrac12\sigma^2S^2, \qquad \Gamma_{\sigma_2} = \Gamma_{\sigma_1}\frac{\sigma_1}{\sigma_2}, \qquad \Theta_{\sigma_2} = \Theta_{\sigma_1}\frac{\sigma_2}{\sigma_1}
w: Theta paid per unit of gamma; with a flat vol term structure it is the same for every expiry. Gamma scales inversely with vol, theta proportionally.
w.tr: Gamma birimi başına ödenen theta; düz vol vade yapısında her vade için aynıdır. Gamma vol ile ters, theta doğru orantılı ölçeklenir.
u: Judging which options give the cheapest gamma; adjusting memorised Greek tables to a new vol level.
u.tr: Hangi opsiyonların en ucuz gamma'yı verdiğine karar vermek; ezberlenmiş Greek tablolarını yeni bir vol seviyesine uyarlamak.
i: Short-dated options have more gamma but proportionally more decay — selling them does not capture more decay per unit of risk, contrary to beginner intuition.
i.tr: Kısa vadeli opsiyonların gamma'sı daha fazladır ama erimesi de orantılı olarak fazladır — yeni başlayanların sezgisinin aksine onları satmak risk birimi başına daha fazla erime yakalamaz.
h: Compare Θ/Γ across options | Lower alpha = cheaper gamma for a buyer | Rescale tables: gamma × σ_old/σ_new, theta × σ_new/σ_old
h.tr: Opsiyonlar arasında Θ/Γ'yı karşılaştır | Düşük alpha = alıcı için daha ucuz gamma | Tabloları ölçekle: gamma × σ_eski/σ_yeni, theta × σ_yeni/σ_eski
e: [book] From 15% to 10% vol: \(\Gamma_{10\%} = 1.5\,\Gamma_{15\%}\), \(\Theta_{10\%} = 0.667\,\Theta_{15\%}\). Vega ratio by forward delta: 50 → 100%, 25 → 77%, 10 → 43%.
e.tr: [book] %15'ten %10 vol'e: \(\Gamma_{10\%} = 1,5\,\Gamma_{15\%}\), \(\Theta_{10\%} = 0,667\,\Theta_{15\%}\). Forward deltaya göre vega oranı: 50 → %100, 25 → %77, 10 → %43.
r: Illustrative: a spread buying a cheap-vol option and selling an expensive one improves alpha — the book's reason for preferring spreads over naked positions.
r.tr: Örnek (temsili): ucuz vol'lü bir opsiyonu alıp pahalısını satan bir spread alpha'yı iyileştirir — kitabın çıplak pozisyonlar yerine spread'leri tercih etme sebebi.
calc: g=100 "Gamma at old vol|Eski vol'de gamma"; th=50 "Theta at old vol|Eski vol'de theta"; v1=15 "Old vol %|Eski vol %"; v2=10 "New vol %|Yeni vol %" => "Gamma at new vol|Yeni vol'de gamma" = g*v1/v2 ; "Theta at new vol|Yeni vol'de theta" = th*v2/v1

@ tal-convergence | tal | 12 | 215–216 | tal-12-007 | rates | pnl | exact
n: Carry versus convergence
n.tr: Carry'ye karşı yakınsama
f: \text{Convergence} = \text{Carry} + \text{drop on the curve (bp)}
w: The P/L of holding a fixed-income position for a day: the cash-flow carry plus the price change from rolling down the curve.
w.tr: Sabit getirili bir pozisyonu bir gün tutmanın K/Z'si: nakit akışı carry'si artı eğri boyunca aşağı kaymaktan gelen fiyat değişimi.
u: Attributing bond and futures P/L; comparing trades that look equal on carry alone.
u.tr: Tahvil ve vadeli K/Z'sini ayrıştırmak; yalnızca carry'de eşit görünen işlemleri karşılaştırmak.
i: Tomorrow the bond is one day shorter; on an upward-sloping curve it is repriced at a lower yield. A futures contract has no carry, only the drop; for a currency cash position the carry is the convergence.
i.tr: Yarın tahvil bir gün daha kısa vadelidir; yukarı eğimli eğride daha düşük getiriden yeniden fiyatlanır. Vadeli kontratın carry'si yoktur, yalnızca düşüş vardır; döviz nakit pozisyonunda carry yakınsamadır.
h: Compute carry (coupon accrual minus financing) | Reprice the cash flows on the curve one day shorter | Add
h.tr: Carry'yi hesapla (kupon tahakkuku eksi finansman) | Nakit akışlarını bir gün kısa eğride yeniden fiyatla | Topla
e: Illustrative: carry 2 bp a day and roll-down 1 bp a day on a duration-4 bond → about \((2 + 4 \times 1)\) bp of price a day.
e.tr: Örnek: durasyonu 4 olan tahvilde günlük 2 bp carry ve günlük 1 bp aşağı kayma → günde yaklaşık \((2 + 4 \times 1)\) bp fiyat.
r: Illustrative: on a steep TRY curve a 2-year bond financed overnight has negative carry but strong roll-down — convergence, not carry, decides the trade.
r.tr: Örnek (temsili): dik bir TL eğrisinde gecelik finanse edilen 2 yıllık bir tahvilin carry'si negatif ama aşağı kayması güçlüdür — işleme carry değil yakınsama karar verir.
x: Seasonal effects (year-end liquidity premia) distort the curve drop; the book uses seasonally adjusted prices.
x.tr: Mevsimsel etkiler (yıl sonu likidite primleri) eğri düşüşünü bozar; kitap mevsimsellikten arındırılmış fiyatlar kullanır.

@ tal-fxfwdmm | tal | 14 | 229–231 | tal-14-001 | fx | fwd | exact
n: FX forward with money-market (simple) rates
n.tr: Para piyasası (basit) faizleriyle döviz forward'ı
f: F = S\times\frac{1 + \frac{d}{360}r_d}{1 + \frac{d}{360}r_f}
v: d :: days to delivery :: teslime gün
v: r_d, r_f :: simple money-market rates on a 360-day basis :: 360 gün bazlı basit para piyasası faizleri
w: The forward the way the market actually computes it: simple interest, day count, no continuous compounding.
w.tr: Piyasanın gerçekte hesapladığı şekliyle forward: basit faiz, gün sayımı, sürekli bileşik yok.
u: Pricing and checking FX forwards and swap points; bucketing option risk.
u.tr: FX forward ve swap puanlarını fiyatlamak ve kontrol etmek; opsiyon riskini kovalara ayırmak.
i: Same no-arbitrage as covered interest parity, written in the convention deposits are quoted in.
i.tr: Karşılanmış faiz paritesiyle aynı arbitrajsızlık, mevduatların kote edildiği konvansiyonla yazılmış hali.
h: Use the right day basis per currency (some use 365) | Grow spot by the domestic factor, divide by the foreign factor
h.tr: Her para birimi için doğru gün bazını kullan (bazıları 365) | Spotu yerli çarpanla büyüt, yabancı çarpana böl
e: [book] GBPUSD 1.6050, 183 days, USD 5.8438%, GBP 6.915% (360 basis): \(F = 1.6050 \times \frac{1 + 0.5083 \times 0.058438}{1 + 0.5083 \times 0.06915} = 1.5973\) as printed (these inputs give 1.5966 with the formula; the gap is in the book).
e.tr: [book] GBPUSD 1,6050, 183 gün, USD %5,8438, GBP %6,915 (360 baz): \(F = 1,6050 \times \frac{1 + 0,5083 \times 0,058438}{1 + 0,5083 \times 0,06915} = 1,5973\) (kitapta böyle; bu girdilerle formül 1,5966 verir, fark kitaptadır).
r: Illustrative: USDTRY 3-month forward with TRY on an ACT/365 basis and USD on ACT/360 — mixing bases is a classic source of a few pips of error.
r.tr: Örnek (temsili): TL'nin ACT/365, USD'nin ACT/360 bazında olduğu USDTRY 3 aylık forward — bazları karıştırmak klasik birkaç pip'lik hata kaynağıdır.
also: bou | 1 | 10–11 | bou-01-005
calc: S=1.605 "Spot|Spot"; d=183 "Days|Gün"; rd=5.8438 "Domestic rate %|Yerli faiz %"; rf=6.915 "Foreign rate %|Yabancı faiz %"; B=360 "Day basis|Gün bazı" => "Forward|Forward" F = S*(1+d/B*rd/100)/(1+d/B*rf/100) ; "Forward points|Forward puanı" = F-S
also: pfe | 3 | 57–78 | c03-019,c03-024,c03-041,c03-055,c03-058,c03-060

@ tal-scaledstrike | tal | 14 | 235 | tal-14-005 | vol | conv | exact
n: Strike in standard deviations (scaled strike)
n.tr: Standart sapma cinsinden strike (ölçekli strike)
f: k_{sd} = \frac{\ln(K/S)}{\sigma\sqrt{t}}
w: Distance to strike measured in standard deviations of the move to expiry — so a 1-point gap overnight and a 15.7-point gap over a year look the same.
w.tr: Strike'a uzaklığın vadeye kadarki hareketin standart sapması cinsinden ölçümü — gecelik 1 puanlık boşluk ile yıllık 15,7 puanlık boşluk aynı görünür.
u: Comparing strikes across expiries; building risk reports (topography) and skew in comparable units.
u.tr: Vadeler arası strike karşılaştırmak; risk raporlarını (topografi) ve skew'i karşılaştırılabilir birimde kurmak.
i: What matters is how many typical moves away the strike is, not how many points.
i.tr: Önemli olan strike'ın kaç puan değil, kaç tipik hareket uzakta olduğudur.
h: Take log-moneyness | Divide by σ√t
h.tr: Log-moneyness'i al | σ√t'ye böl
e: [book] At 15.7% vol: overnight, 100 → 101 is one SD; over a year, 100 → 115.7 is roughly one SD (the book puts them in the same column).
e.tr: [book] %15,7 vol'de: gecelik 100 → 101 bir SS; bir yılda 100 → 115,7 kabaca bir SS (kitap ikisini aynı sütuna koyar).
r: Illustrative: a 5% OTM weekly is about 1.4 SD at 25% vol; a 5% OTM 1-year is 0.2 SD — they are very different options.
r.tr: Örnek (temsili): %25 vol'de %5 OTM haftalık yaklaşık 1,4 SS; %5 OTM 1 yıllık 0,2 SS — çok farklı opsiyonlardır.
calc: S=100 "Spot|Spot"; K=105 "Strike|Strike"; v=25 "Vol %|Vol %"; t=0.0192 "Years|Yıl" => "Strike in SDs|SS cinsinden strike" = ln(K/S)/(v/100*sqrt(t))

@ tal-density | tal | 15 | 245–248 | tal-15-005,tal-15-006 | vol | model | exact
n: Risk-neutral density from option prices (Breeden–Litzenberger)
n.tr: Opsiyon fiyatlarından risk-nötr yoğunluk (Breeden–Litzenberger)
f: q(K) = e^{rT}\frac{\partial^2 C}{\partial K^2} \approx e^{rT}\frac{C(K-h) - 2C(K) + C(K+h)}{h^2}
w: The market-implied probability density of the price at expiry, read from the curvature of call prices in strike — a butterfly's price per unit of width squared.
w.tr: Vadedeki fiyatın piyasanın ima ettiği olasılık yoğunluğu, call fiyatlarının strike'taki eğriliğinden okunur — genişliğin karesi başına bir kelebek fiyatı.
u: Comparing what options imply with a historical histogram; pricing any European payoff off the smile.
u.tr: Opsiyonların ima ettiğini tarihsel histogramla karşılaştırmak; smile'dan herhangi bir Avrupa tipi ödemeyi fiyatlamak.
i: A tight butterfly pays only if spot ends near K, so its price is (discounted) probability of ending there.
i.tr: Dar bir kelebek yalnızca spot K yakınında biterse öder; fiyatı orada bitmenin (iskontolu) olasılığıdır.
h: Take three equally spaced calls | Butterfly value / h² | Grow by \(e^{rT}\)
h.tr: Eşit aralıklı üç call al | Kelebek değeri / h² | \(e^{rT}\) ile büyüt
e: Illustrative: C(95) = 7.5, C(100) = 4.6, C(105) = 2.4, r = 0 → \(q(100) \approx (7.5 - 9.2 + 2.4)/25 = 0.028\) per point (about 14% probability in a 5-point band).
e.tr: Örnek: C(95) = 7,5, C(100) = 4,6, C(105) = 2,4, r = 0 → \(q(100) \approx (7,5 - 9,2 + 2,4)/25 = 0,028\) puan başına (5 puanlık bantta yaklaşık %14 olasılık).
r: Illustrative: the book warns a nearly symmetric return histogram can coexist with expensive puts, because the histogram does not show how vol rises as price falls.
r.tr: Örnek (temsili): kitap, neredeyse simetrik bir getiri histogramının pahalı put'larla bir arada olabileceği konusunda uyarır; çünkü histogram fiyat düşerken vol'ün nasıl arttığını göstermez.
calc: c1=7.5 "C(K−h)|C(K−h)"; c2=4.6 "C(K)|C(K)"; c3=2.4 "C(K+h)|C(K+h)"; h=5 "h|h"; r=0 "Rate %|Faiz %"; T=1 "Years|Yıl" => "Density q(K) per point|Puan başına yoğunluk q(K)" q = exp(r/100*T)*(c1-2*c2+c3)/h^2 ; "Probability in a band of width h|h genişliğinde bantta olasılık" = q*h
also: pfe | 15 | 446–450 | c15-009,c15-010,c15-041

@ tal-symmetry | tal | 19 | 324–339 | tal-19-007,tal-19-008,tal-19-011 | vol | hedge | exact
n: Put–call symmetry and the reflection principle
n.tr: Put–call simetrisi ve yansıma ilkesi
f: K' = \frac{F^2}{K}, \qquad \frac{\text{Put}(K')}{\text{Call}(K)} = \sqrt{\frac{K'}{K}}, \qquad \text{reflected point} = \frac{H^2}{S}
w: With no skew, a call at K mirrors a put at \(F^2/K\); this lets a knock-out be roughly replicated with a risk reversal struck at the reflected point.
w.tr: Skew yokken K'deki bir call \(F^2/K\)'daki bir put'u yansıtır; bu, bir knock-out'un yansıma noktasında kurulmuş bir risk reversal ile kabaca replike edilmesini sağlar.
u: Static hedging of barriers (pedagogical — the book calls it questionable in practice); understanding barrier pricing by reflection.
u.tr: Bariyerlerin statik hedge'i (pedagojik — kitap pratikte şüpheli bulur); bariyer fiyatlamayı yansımayla anlamak.
i: The forward is the geometric mean of the two symmetric strikes; at the barrier the call and the scaled put are worth the same, so the package is worth zero there — like a knock-out.
i.tr: Forward, iki simetrik strike'ın geometrik ortalamasıdır; bariyerde call ile ölçeklenmiş put aynı değerdedir, paket orada sıfır eder — bir knock-out gibi.
h: For a down-and-out call with barrier H: put strike = H²/K | Number of puts = √(K/K') | Long call, short those puts; unwind when H is hit
h.tr: H bariyerli down-and-out call için: put strike = H²/K | Put sayısı = √(K/K') | Call long, o put'lar short; H'ye değince kapat
e: [book] 6-month 105 call KO 98: put strike \(98^2/105 = 91.47\), ratio \(\sqrt{105/91.47} = 1.0714\); at 98, \(1.74 - 1.0714 \times 1.63 \approx 0\); at 100, \(2.35 - 1.0714 \times 1.21 = 1.06\) = KO value. Reflection of 100 in a 98 barrier: 96.04.
e.tr: [book] 6 aylık 105 call KO 98: put strike \(98^2/105 = 91,47\), oran \(\sqrt{105/91,47} = 1,0714\); 98'de \(1,74 - 1,0714 \times 1,63 \approx 0\); 100'de \(2,35 - 1,0714 \times 1,21 = 1,06\) = KO değeri. 98 bariyerinde 100'ün yansıması: 96,04.
r: Illustrative: a structurer checks a knock-out price against this static replica; a big gap flags skew or drift effects the symmetry ignores.
r.tr: Örnek (temsili): bir structurer knock-out fiyatını bu statik replikaya karşı kontrol eder; büyük bir fark simetrinin yok saydığı skew ya da drift etkilerini işaret eder.
x: Holds only with no skew and no drift (rates ≈ dividends); dynamic hedgers consider symmetry unstable.
x.tr: Yalnızca skew ve drift yokken (faiz ≈ temettü) geçerlidir; dinamik hedge yapanlar simetriyi kararsız bulur.
calc: K=105 "Call strike|Call strike"; H=98 "Barrier|Bariyer"; S=100 "Spot|Spot" => "Symmetric put strike|Simetrik put strike" k = H^2/K ; "Puts per call|Call başına put" = sqrt(K/k) ; "Reflected spot|Yansıyan spot" = H^2/S
also: pfe | 15 | 471–472 | c15-033

@ tal-ito | tal | 30 | 459–464 | tal-30-001,tal-30-002 | quant | model | exact
n: Itô's lemma with two factors (multiplication table)
n.tr: İki faktörlü Itô lemması (çarpım tablosu)
f: dF = F_t\,dt + F_1\,dW_1 + F_2\,dW_2 + \tfrac12F_{11}\,dW_1^2 + \tfrac12F_{22}\,dW_2^2 + F_{12}\,dW_1dW_2, \qquad dW_i^2 = \sigma_i^2dt,\ dW_1dW_2 = \rho\sigma_1\sigma_2dt,\ dt\cdot dt = 0
w: How a function of random processes changes: the second-order terms do not vanish because squared Brownian increments are of order dt.
w.tr: Rastgele süreçlerin bir fonksiyonunun nasıl değiştiği: ikinci derece terimler kaybolmaz çünkü karesel Brownian artışlar dt mertebesindedir.
u: Deriving option PDEs, quanto/composite drifts and any multi-asset dynamics.
u.tr: Opsiyon kısmi diferansiyel denklemlerini, quanto/composite drift'lerini ve her türlü çok varlıklı dinamiği türetmek.
i: \(\Delta Z = \sqrt{\Delta t}\,u\): the variance of a step is proportional to its length, so \((dW)^2\) behaves like dt while \(dt^2\) and \(dt\,dW\) disappear.
i.tr: \(\Delta Z = \sqrt{\Delta t}\,u\): bir adımın varyansı uzunluğuyla orantılıdır; \((dW)^2\) dt gibi davranır, \(dt^2\) ve \(dt\,dW\) kaybolur.
h: Taylor-expand F to second order | Replace products with the table | Collect dt and dW terms
h.tr: F'yi ikinci dereceye kadar Taylor açılımı yap | Çarpımları tabloyla değiştir | dt ve dW terimlerini topla
e: Illustrative: \(F = \ln S\) with \(dS = \mu S\,dt + \sigma S\,dW\) gives \(dF = (\mu - \tfrac12\sigma^2)dt + \sigma dW\) — the \(-\tfrac12\sigma^2\) drift in every lognormal simulation.
e.tr: Örnek: \(dS = \mu S\,dt + \sigma S\,dW\) ile \(F = \ln S\), \(dF = (\mu - \tfrac12\sigma^2)dt + \sigma dW\) verir — her lognormal simülasyondaki \(-\tfrac12\sigma^2\) drift'i.
r: Illustrative: the quanto adjustment \(-\rho\sigma_S\sigma_{FX}\) comes straight from the cross term \(dW_1dW_2\).
r.tr: Örnek (temsili): quanto düzeltmesi \(-\rho\sigma_S\sigma_{FX}\) doğrudan çapraz terim \(dW_1dW_2\)'den gelir.
also: nefm | 10 | 0 |
