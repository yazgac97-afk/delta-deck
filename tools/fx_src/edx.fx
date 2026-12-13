# Mohamed Bouzoubaa — Equity Derivatives Explained (2014). Source: the book's own text via the Delta Deck cards in each header.

@ edx-tvm | edx | 1 | 6–7 | edx-01-003 | rates | conv | exact
n: Present value: discrete and continuous compounding, doubling time
n.tr: Bugünkü değer: kesikli ve sürekli bileşik, ikiye katlanma süresi
f: PV = \frac{FV}{(1+i)^n}, \qquad PV = FV\,e^{-rT}, \qquad N_{\times 2} = \frac{\ln 2}{r} \approx \frac{0.7}{r}
v: i :: rate per compounding period :: bileşik dönem başına faiz
v: r :: continuously compounded annual rate :: sürekli bileşik yıllık faiz
w: How much a future cash flow is worth today, and how long money takes to double at a given rate.
w.tr: Gelecekteki bir nakit akışının bugün ne ettiği ve paranın belli bir faizle ne kadar sürede ikiye katlandığı.
u: Every valuation in the book starts here; equity derivatives usually assume continuous compounding.
u.tr: Kitaptaki her değerleme buradan başlar; hisse türevleri genelde sürekli bileşik varsayar.
i: Continuous compounding is the limit of compounding more and more often; \(e^{-rT}\) is the discount factor. Doubling needs \(rN = \ln 2 \approx 0.693\).
i.tr: Sürekli bileşik, giderek daha sık bileşiklemenin limitidir; \(e^{-rT}\) iskonto faktörüdür. İkiye katlanma için \(rN = \ln 2 \approx 0,693\) gerekir.
h: Pick the compounding convention of the rate you have | Discount with \((1+i)^{-n}\) or \(e^{-rT}\) | For doubling time divide 0.693 by the continuous rate
h.tr: Elindeki faizin bileşik konvansiyonunu seç | \((1+i)^{-n}\) ya da \(e^{-rT}\) ile iskonto et | İkiye katlanma süresi için 0,693'ü sürekli faize böl
e: [book] GBP 100,000 at 3% → GBP 103,000 in a year. USD 300,000 at a continuous 7%: \(N = \ln(600{,}000/300{,}000)/7\% = 9.9\) years — the book rounds to 10.
e.tr: [book] %3'ten 100.000 GBP → bir yılda 103.000 GBP. Sürekli %7'den 300.000 USD: \(N = \ln(600.000/300.000)/\%7 = 9,9\) yıl — kitap 10'a yuvarlar.
r: Illustrative: a TRY deposit at a continuous 40% doubles in \(0.693/0.40 \approx 1.7\) years — useful for sanity-checking high-rate forward points and carry.
r.tr: Örnek (temsili): sürekli %40'tan TL mevduat \(0,693/0,40 \approx 1,7\) yılda ikiye katlanır — yüksek faizli forward puanlarını ve carry'yi kontrol etmek için kullanışlı.
x: The 0.7/r shortcut is exact only for continuous rates; with annual compounding use \(\ln 2/\ln(1+i)\).
x.tr: 0,7/r kısayolu yalnızca sürekli faizde tamdır; yıllık bileşikte \(\ln 2/\ln(1+i)\) kullan.
calc: FV=600000 "Future value|Gelecek değer"; PV=300000 "Present value|Bugünkü değer"; r=7 "Rate % (continuous)|Faiz % (sürekli)"; T=3 "Years (for PV)|Yıl (BD için)" => "Years to reach FV|FV'ye ulaşma süresi (yıl)" = ln(FV/PV)/(r/100) ; "PV of FV over T|T boyunca FV'nin BD'si" = FV*exp(-r/100*T) ; "Doubling time (years)|İkiye katlanma süresi (yıl)" = ln(2)/(r/100)

@ edx-futlev | edx | 3 | 23–24 | edx-03-002 | eq | risk | exact
n: Futures leverage: return on initial margin
n.tr: Vadeli kaldıracı: başlangıç teminatı üzerinden getiri
f: \text{Return on margin} = \frac{\text{Margin} + n\,(F_T - F_0)}{\text{Margin}} - 1
v: n :: number of shares (contracts × multiplier) :: hisse adedi (kontrat × çarpan)
v: F_0, F_T :: futures price at entry and at expiry (= spot at expiry) :: girişte ve vadede vadeli fiyatı (vadede = spot)
w: Why a futures position is leveraged: you post only the initial margin (typically 5–15% of exposure per the book) but earn the full price move.
w.tr: Vadeli pozisyonun neden kaldıraçlı olduğu: yalnızca başlangıç teminatı yatırırsın (kitaba göre tipik olarak pozisyonun %5–15'i) ama fiyat hareketinin tamamını kazanırsın.
u: Comparing a futures trade with a cash purchase; understanding how fast losses eat the margin.
u.tr: Vadeli işlemi nakit alımla karşılaştırmak; zararların teminatı ne kadar hızlı erittiğini anlamak.
i: The same lira profit on a much smaller investment means a much larger percentage — in both directions.
i.tr: Çok daha küçük bir yatırımda aynı lira kâr, çok daha büyük bir yüzde demektir — her iki yönde de.
h: Compute P/L = n × (F_T − F_0) | Divide by margin posted | Compare with the cash return (S_T/S_0 − 1)
h.tr: K/Z = n × (F_T − F_0) hesapla | Yatırılan teminata böl | Nakit getiriyle karşılaştır (S_T/S_0 − 1)
e: [book] Spot 100, 2-month future 101.5, 1,000 shares, margin 5,100. At 120: cash return 20%; futures \(5{,}100 + 1{,}000 \times 18.5 = 23{,}600\) → \(23{,}600/5{,}100 - 1 = 363\%\).
e.tr: [book] Spot 100, 2 aylık vadeli 101,5, 1.000 hisse, teminat 5.100. 120'de: nakit getiri %20; vadeli \(5.100 + 1.000 \times 18,5 = 23.600\) → \(23.600/5.100 - 1 = \%363\).
r: Illustrative: a VİOP index future with margin around a tenth of exposure turns a 5% index fall into roughly a 50% loss of margin — hence margin calls.
r.tr: Örnek (temsili): teminatı pozisyonun yaklaşık onda biri olan bir VİOP endeks vadelisinde endeksteki %5'lik düşüş teminatın yaklaşık %50'sini götürür — teminat tamamlama çağrıları bundandır.
x: Ignores daily variation margin and interest on margin; exchange margin rules differ and change.
x.tr: Günlük değişim teminatını ve teminat faizini yok sayar; borsa teminat kuralları farklıdır ve değişir.
calc: M=5100 "Initial margin|Başlangıç teminatı"; n=1000 "Shares|Adet"; F0=101.5 "Entry futures price|Giriş vadeli fiyatı"; FT=120 "Final price|Son fiyat"; S0=100 "Spot at entry|Girişte spot" => "Futures return on margin %|Teminat üzerinden vadeli getirisi %" = 100*((M+n*(FT-F0))/M-1) ; "Cash return %|Nakit getiri %" = 100*(FT/S0-1)

@ edx-fwdvalue | edx | 3 | 25–29 | edx-03-004,edx-03-006 | eq | fwd | exact
n: Forward with dividend yield, and its mark-to-market
n.tr: Temettü verimli forward ve piyasa değeri
f: F = S\,e^{(r-q)T}, \qquad \text{Forward}_{\text{long}}(t) = N\left(S_t e^{-q(T-t)} - K e^{-r(T-t)}\right)
v: q :: continuous dividend yield :: sürekli temettü verimi
v: K :: delivery price agreed at inception :: başlangıçta anlaşılan teslim fiyatı
v: N :: number of shares :: hisse adedi
w: The fair forward price, and how much an existing forward is worth today (zero at inception when \(K = S_0e^{(r-q)T}\)).
w.tr: Adil forward fiyatı ve mevcut bir forward'ın bugün ne ettiği (başlangıçta \(K = S_0e^{(r-q)T}\) iken sıfır).
u: Marking OTC equity forwards; the forward's delta is \(e^{-q(T-t)}\), not 1.
u.tr: OTC hisse forward'larını değerlemek; forward'ın delta'sı 1 değil \(e^{-q(T-t)}\)'dir.
i: Value = PV of what you will receive (the stock, minus dividends you miss) minus PV of what you will pay (K).
i.tr: Değer = alacağının BD'si (kaçıracağın temettüler düşülmüş hisse) eksi ödeyeceğinin BD'si (K).
h: Compute today's forward for the remaining life | Value = N × (forward − K) × discount factor
h.tr: Kalan süre için bugünkü forward'ı hesapla | Değer = N × (forward − K) × iskonto faktörü
e: [book] Forward delta with q = 2% over one year: \(e^{-0.02} = 98.02\%\).
e.tr: [book] Bir yılda q = %2 ile forward delta'sı: \(e^{-0,02} = \%98,02\).
r: Illustrative: a corporate locked in a forward purchase of its own shares at K; six months later the bank shows the mark-to-market from this formula.
r.tr: Örnek (temsili): bir şirket kendi hisselerini K'den forward alımla kilitledi; altı ay sonra banka piyasa değerini bu formülle gösterir.
x: Continuous yield is a simplification; discrete dividends use the PVD form. Futures are marked daily, forwards are not — so their values can differ slightly.
x.tr: Sürekli verim bir basitleştirmedir; kesikli temettülerde BDT formu kullanılır. Vadeliler günlük değerlenir, forward'lar değerlenmez — değerleri biraz farklılaşabilir.
also: sot | 3 | 22–24 | sot-03-006
calc: S=100 "Spot now|Şimdiki spot"; K=102 "Delivery price K|Teslim fiyatı K"; r=4 "Rate %|Faiz %"; q=2 "Dividend yield %|Temettü verimi %"; t=0.5 "Remaining years|Kalan yıl"; N=1000 "Shares|Adet" => "Fair forward now|Şimdiki adil forward" = S*exp((r-q)/100*t) ; "Long forward value|Long forward değeri" = N*(S*exp(-q/100*t)-K*exp(-r/100*t)) ; "Forward delta per share|Hisse başına forward delta" = exp(-q/100*t)

@ edx-eqswap | edx | 3 | 29–31 | edx-03-007,edx-03-008 | eq | pnl | exact
n: Equity swap cash flows
n.tr: Hisse swap nakit akışları
f: \text{Floating leg} = (L + s)\times N\times\frac{d}{360}, \qquad \text{Equity leg} = \text{Perf}\times N, \qquad \text{Net} = \text{Equity leg} - \text{Floating leg}
v: L, s :: floating rate and spread :: değişken faiz ve spread
v: d :: days in the period (ACT/360 in the book's example) :: dönemdeki gün (kitap örneğinde ACT/360)
v: \text{Perf} :: equity return over the period :: dönem boyunca hisse getirisi
w: What each side pays on a reset date of an equity swap, netted.
w.tr: Bir hisse swap'ının yenileme tarihinde her tarafın ne ödediği, netleştirilmiş.
u: Synthetic equity exposure without owning shares; hedging and swapping exposure between stocks.
u.tr: Hisseye sahip olmadan sentetik hisse pozisyonu; hedge ve hisseler arası pozisyon takası.
i: The equity receiver gets the stock's performance and pays financing — economically the same as buying the stock with borrowed money, without the balance sheet.
i.tr: Hisse alan taraf hissenin performansını alır ve finansman öder — ekonomik olarak borçla hisse almakla aynı, bilanço olmadan.
h: Compute the equity return × notional | Compute (rate + spread) × notional × days/360 | Net the two
h.tr: Hisse getirisi × nominali hesapla | (faiz + spread) × nominal × gün/360 hesapla | İkisini netleştir
e: [book] USD 10m, 180 days, 6m LIBOR 5% + 20 bp, S&P +8%: floating \((5.2\%)\times 10\text{m}\times 180/360 = 260{,}000\); equity 800,000; bank receives net 540,000.
e.tr: [book] 10 milyon USD, 180 gün, 6A LIBOR %5 + 20 bp, S&P +%8: değişken \((\%5,2)\times 10\text{m}\times 180/360 = 260.000\); hisse 800.000; banka net 540.000 alır.
r: Illustrative: a foreign fund gets BIST 30 exposure through a total-return swap with a local bank, paying a TRY funding rate plus spread instead of buying the shares.
r.tr: Örnek (temsili): yabancı bir fon, hisseleri almak yerine yerli bir bankayla total return swap yaparak BİST 30 pozisyonu alır; TL fonlama faizi artı spread öder.
x: The book's example ignores dividends (a total return swap includes them). LIBOR examples are book-era.
x.tr: Kitabın örneği temettüleri yok sayar (total return swap bunları içerir). LIBOR örnekleri kitap dönemine aittir.
calc: N=10000000 "Notional|Nominal"; L=5 "Floating rate %|Değişken faiz %"; s=0.2 "Spread %|Spread %"; d=180 "Days|Gün"; P=8 "Equity performance %|Hisse performansı %" => "Floating leg|Değişken bacak" fl = (L+s)/100*N*d/360 ; "Equity leg|Hisse bacağı" eq = P/100*N ; "Net to floating payer (receives equity)|Değişken ödeyene net (hisse alan)" = eq-fl
also: pfe | 5 | 120–122 | c05-013

@ edx-divswap | edx | 3 | 35–37 | edx-03-010 | eq | fwd | exact
n: Dividend swap payoff
n.tr: Temettü swap ödemesi
f: \text{Payoff}_{\text{buyer}} = \text{Number of shares}\times(\text{Equity Amount} - \text{Fixed Income Amount})
v: \text{Equity Amount} :: dividends actually paid per share in the period :: dönemde hisse başına fiilen ödenen temettü
v: \text{Fixed Income Amount} :: dividend strike agreed at inception :: başlangıçta anlaşılan temettü strike'ı
w: A swap of realised dividends against a fixed amount; priced so the PV of the fixed leg equals the PV of expected dividends.
w.tr: Gerçekleşen temettülerin sabit bir tutarla takası; sabit bacağın BD'si beklenen temettülerin BD'sine eşit olacak şekilde fiyatlanır.
u: Hedging the dividend exposure banks accumulate from structured notes (they are long dividends through their hedges); trading dividend views.
u.tr: Bankaların yapılandırılmış notlardan biriktirdiği temettü pozisyonunu hedge etmek (hedge'leri yoluyla temettüde long'durlar); temettü görüşü işlemek.
i: Structured notes pay on price, not total return, so the issuing bank's hedge leaves it holding the dividends — it sells them through dividend swaps.
i.tr: Yapılandırılmış notlar toplam getiriye değil fiyata göre öder; ihraççı bankanın hedge'i ona temettüleri bırakır — bunları temettü swap'larıyla satar.
h: Agree the dividend strike per share | At each payment, buyer receives (realised − strike) × shares
h.tr: Hisse başına temettü strike'ını anlaş | Her ödemede alıcı (gerçekleşen − strike) × adet alır
e: Illustrative: 1m shares, strike 2.00, realised 2.30 → buyer receives 300,000.
e.tr: Örnek: 1 milyon hisse, strike 2,00, gerçekleşen 2,30 → alıcı 300.000 alır.
r: Illustrative: a bank that issued capital-protected notes on an index sells next year's index dividends to a fund that thinks payouts will hold up.
r.tr: Örnek (temsili): bir endeks üzerine anapara korumalı not ihraç eden banka, temettülerin sürdüğünü düşünen bir fona gelecek yılın endeks temettülerini satar.
calc: n=1000000 "Shares|Adet"; E=2.3 "Realised dividend|Gerçekleşen temettü"; F=2 "Dividend strike|Temettü strike'ı" => "Buyer payoff|Alıcı ödemesi" = n*(E-F)

@ edx-pnlexplain | edx | 5 | 68–71 | edx-05-009,edx-05-010 | vol | pnl | exact
n: BS Greek identity and daily P&L explain
n.tr: BS Greek özdeşliği ve günlük K/Z açıklaması
f: \Theta + rS\Delta + \tfrac{1}{2}\sigma^2S^2\Gamma = rV, \qquad V_1 - V_0 = \Theta\,\delta t + \rho\,\delta r + \text{Vega}\,\delta\sigma + \Delta\,\delta S + \tfrac{1}{2}\Gamma\,\delta S^2
w: Under BS the Greeks of one option are tied together; and one day's P&L can be split into time, rates, vol, delta and gamma pieces.
w.tr: BS altında bir opsiyonun Greek'leri birbirine bağlıdır; bir günlük K/Z zaman, faiz, vol, delta ve gamma parçalarına ayrılabilir.
u: Explaining the daily P&L of a hedged options book to risk and management; finding the realised move that wipes out theta.
u.tr: Hedge'li bir opsiyon kitabının günlük K/Z'sini risk birimine ve yönetime açıklamak; theta'yı silen gerçekleşen hareketi bulmak.
i: If delta is hedged and rates and vol do not move, only theta and gamma remain. A short-gamma book earns theta on quiet days and loses on big ones; the breakeven daily move is \(\sigma/\sqrt{252}\).
i.tr: Delta hedge'liyse ve faiz ile vol oynamıyorsa yalnızca theta ve gamma kalır. Short gamma kitap sakin günlerde theta kazanır, büyük günlerde kaybeder; başabaş günlük hareket \(\sigma/\sqrt{252}\)'dir.
h: Take the day's Greeks (1-day theta, gamma) | Plug in the realised move | Anything not explained by the Greeks is the unexplained P&L to investigate
h.tr: Günün Greek'lerini al (1 günlük theta, gamma) | Gerçekleşen hareketi yerleştir | Greek'lerle açıklanamayan kısım incelenecek açıklanamayan K/Z'dir
e: [book] Fadia: short calls, delta-hedged, daily theta +3,500, implied 24% → breakeven daily move \(24\%/\sqrt{252} \approx 1.5\%\). A 3% move (two sigma) gives \(3{,}500 - 4 \times 3{,}500 = -10{,}500\) (the book rounds \(\sqrt{252}\) to 16; the calculator uses the exact value).
e.tr: [book] Fadia: short call, delta-hedge'li, günlük theta +3.500, implied %24 → başabaş günlük hareket \(\%24/\sqrt{252} \approx \%1,5\). %3'lük hareket (iki sigma) \(3.500 - 4 \times 3.500 = -10.500\) verir (kitap \(\sqrt{252}\)'yi 16'ya yuvarlar; hesaplayıcı tam değeri kullanır).
r: Illustrative: the morning P&L report of an options desk is exactly this table: theta, gamma, vega, delta and "unexplained".
r.tr: Örnek (temsili): bir opsiyon masasının sabah K/Z raporu tam olarak bu tablodur: theta, gamma, vega, delta ve "açıklanamayan".
also: ben | 2 | 45–47 | ben-02-006
calc: th=3500 "Daily theta (short gamma +)|Günlük theta (short gamma +)"; v=24 "Implied vol %|Implied vol %"; m=3 "Today's move %|Bugünkü hareket %" => "Breakeven daily move %|Başabaş günlük hareket %" b = v/sqrt(252) ; "P&L today (delta-hedged, vol flat)|Bugünkü K/Z (delta-hedge'li, vol sabit)" = th-th*(m/b)^2

@ edx-note | edx | 7 | 89–91 | edx-07-001,edx-07-002 | multi | price | exact
n: Capital-protected note: zero-coupon + participation
n.tr: Anapara korumalı not: sıfır kupon + katılım oranı
f: ZC = \frac{100\%}{(1+y)^T}, \qquad \text{Participation} = \frac{100\% - ZC - \text{fee}}{\text{Call price}}, \qquad \text{Payoff} = N\left[100\% + PR\times\max(0, \text{Perf}_T)\right]
v: y :: issuer funding rate = risk-free + issuer CDS spread :: ihraççı fonlama faizi = risksiz + ihraççı CDS spread'i
v: PR :: participation rate :: katılım oranı
w: How a bank builds a 100%-protected note: buy a zero-coupon bond for the guarantee and spend what is left on a call.
w.tr: Bir bankanın %100 korumalı notu nasıl kurduğu: garanti için sıfır kuponlu tahvil al, kalanı bir call'a harca.
u: Pricing and comparing structured notes; seeing why participation is higher when rates or the issuer's spread are higher, or vol is lower.
u.tr: Yapılandırılmış notları fiyatlamak ve karşılaştırmak; faiz ya da ihraççı spread'i yüksekken veya vol düşükken katılımın neden yüksek olduğunu görmek.
i: The investor's real risk is the forgone interest and the issuer's credit (the guarantee is only as good as the issuer). The option budget = 100% − ZC − fee.
i.tr: Yatırımcının gerçek riski kaçan faiz ve ihraççının kredisidir (garanti ihraççı kadar sağlamdır). Opsiyon bütçesi = %100 − ZC − ücret.
h: Discount 100% at the issuer's funding rate | Subtract the fee | Divide the remainder by the call price for participation
h.tr: %100'ü ihraççının fonlama faiziyle iskonto et | Ücreti düş | Kalanı call fiyatına bölerek katılımı bul
e: [book] 3 years, funding 5.5% (2% risk-free + 3.5% CDS): ZC = 85.2%; 3-year S&P call 26%; at 55% participation the option costs 14.3%; fee 0.5% → \(85.2 + 14.3 + 0.5 = 100\%\). S&P +40% pays 122%.
e.tr: [book] 3 yıl, fonlama %5,5 (%2 risksiz + %3,5 CDS): ZC = %85,2; 3 yıllık S&P call %26; %55 katılımla opsiyon %14,3 tutar; ücret %0,5 → \(85,2 + 14,3 + 0,5 = \%100\). S&P +%40 → %122 öder.
r: Illustrative: when TRY rates are high the zero-coupon is cheap, leaving a large option budget — that is why high-rate markets can offer protected notes with generous participation.
r.tr: Örnek (temsili): TL faizleri yüksekken sıfır kupon ucuzdur ve geriye büyük bir opsiyon bütçesi kalır — yüksek faizli piyasaların cömert katılımlı korumalı notlar sunabilmesinin sebebi budur.
x: Uses annual compounding for the ZC as in the book; the "guarantee" depends on the issuer and on holding to maturity.
x.tr: Kitaptaki gibi ZC için yıllık bileşik kullanır; "garanti" ihraççıya ve vadeye kadar tutmaya bağlıdır.
calc: y=5.5 "Issuer funding rate %|İhraççı fonlama faizi %"; T=3 "Years|Yıl"; C=26 "Call price % of notional|Call fiyatı (nominal %)"; fee=0.5 "Fee %|Ücret %"; P=40 "Index performance %|Endeks performansı %" => "Zero-coupon %|Sıfır kupon %" z = 100/(1+y/100)^T ; "Participation %|Katılım %" pr = 100*(100-z-fee)/C ; "Payoff % at maturity|Vadede ödeme %" = 100+pr/100*max(0,P)
also: pfe | 20 | 596–597 | c20-002,c20-003

@ edx-strategies | edx | 6 | 73–88 | edx-06-001,edx-06-002,edx-06-003,edx-06-004,edx-06-005,edx-06-006,edx-06-007 | vol | pnl | exact
n: Vanilla strategy arithmetic: max profit, max loss, breakevens
n.tr: Vanilla strateji aritmetiği: maksimum kâr, maksimum zarar, başabaşlar
f: \text{Straddle BE} = K \pm (C + P), \quad \text{Bull spread: max} = K_2 - K_1 - \text{cost}, \quad \text{Covered call: max profit} = \text{Prem} + K - S_0
w: The few numbers that describe every vanilla combination: what it costs, the most it can make or lose, and where it breaks even.
w.tr: Her vanilla kombinasyonu tanımlayan birkaç sayı: maliyeti, en fazla ne kazandırıp kaybettirebileceği ve nerede başabaş olduğu.
u: Choosing between covered calls, protective puts, spreads, collars, butterflies, straddles and strangles for a view and a budget.
u.tr: Bir görüş ve bütçe için covered call, koruyucu put, spread, collar, kelebek, straddle ve strangle arasında seçim yapmak.
i: Every strategy is a sum of hockey sticks. Kinks are at the strikes; slopes add up; premiums shift the whole line up or down.
i.tr: Her strateji hokey sopalarının toplamıdır. Kırılmalar strike'larda; eğimler toplanır; primler tüm çizgiyi yukarı ya da aşağı kaydırır.
h: Write the payoff as sums of max(0, ·) | Find the payoff at each strike and beyond | Subtract net premium for profit; solve profit = 0 for breakevens
h.tr: Ödemeyi max(0, ·) toplamları olarak yaz | Her strike'ta ve ötesinde ödemeyi bul | Kâr için net primi çıkar; başabaşlar için kâr = 0'ı çöz
e: [book] Straddle: ATM call 9% + put 8% = 17% → needs a ±17% move. Bull call spread ATM/120% at 15%/8%: cost 7%, max payoff 20%, max profit 13%. Covered call 110% strike, 12% premium: max profit \(12\% + 110\% - 100\% = 22\%\).
e.tr: [book] Straddle: ATM call %9 + put %8 = %17 → ±%17 hareket gerekir. ATM/%120 bull call spread %15/%8'den: maliyet %7, maks. ödeme %20, maks. kâr %13. %110 strike'lı covered call, %12 prim: maks. kâr \(\%12 + \%110 - \%100 = \%22\).
r: Illustrative: a fund manager who would sell at +10% anyway writes 110% calls (covered call) and keeps the premium if the stock stalls.
r.tr: Örnek (temsili): zaten +%10'da satacak olan bir fon yöneticisi %110 call yazar (covered call) ve hisse durursa primi cebine koyar.
calc: K1=100 "Lower strike %|Alt strike %"; K2=120 "Upper strike %|Üst strike %"; c1=15 "Lower call premium %|Alt call primi %"; c2=8 "Upper call premium %|Üst call primi %" => "Bull spread cost %|Bull spread maliyeti %" = c1-c2 ; "Max profit %|Maks. kâr %" = K2-K1-(c1-c2) ; "Breakeven %|Başabaş %" = K1+c1-c2

@ edx-asian | edx | 4 | 52–53 | edx-04-009 | multi | price | exact
n: Asian (average-price) option payoffs
n.tr: Asya tipi (ortalama fiyat) opsiyon ödemeleri
f: \text{Average price call} = n\max(0, S_{\text{avg}} - K), \qquad \text{Average strike call} = n\max(0, S_T - S_{\text{avg}})
w: Options on the average price over the life (or with the average as strike); cheaper than Europeans because averaging lowers effective vol.
w.tr: Ömür boyunca ortalama fiyat üzerine (ya da ortalamanın strike olduğu) opsiyonlar; ortalama almak efektif vol'ü düşürdüğü için Avrupa tipinden ucuzdur.
u: Hedging exposures that are themselves averages (monthly purchases, FX conversion over a period); reducing manipulation risk at expiry.
u.tr: Kendisi ortalama olan pozisyonları hedge etmek (aylık alımlar, bir dönem boyunca döviz çevirimi); vadede manipülasyon riskini azaltmak.
i: One extraordinary day at expiry hardly moves an average, so the payoff is less uncertain — less vol, lower price.
i.tr: Vadedeki olağanüstü tek bir gün ortalamayı zar zor oynatır; ödeme daha az belirsizdir — daha az vol, daha düşük fiyat.
h: Define the averaging dates | Compute the average at expiry | Apply the payoff; for a quick price the book uses a BS-type formula with adjusted inputs
h.tr: Ortalama alma tarihlerini tanımla | Vadede ortalamayı hesapla | Ödemeyi uygula; hızlı fiyat için kitap düzeltilmiş girdilerle BS tipi bir formül kullanır
e: Illustrative: monthly closes average 104, strike 100, 1,000 options → payoff 4,000, even if the last close was 95.
e.tr: Örnek: aylık kapanışların ortalaması 104, strike 100, 1.000 opsiyon → son kapanış 95 olsa bile ödeme 4.000.
r: Illustrative: an importer buying USD every week hedges with an average-rate USDTRY call — it matches the average cost of the purchases.
r.tr: Örnek (temsili): her hafta USD alan bir ithalatçı ortalama kurlu USDTRY call ile hedge eder — alımların ortalama maliyetiyle örtüşür.
calc: A=104 "Average price|Ortalama fiyat"; K=100 "Strike|Strike"; ST=95 "Final price|Son fiyat"; n=1000 "Options|Opsiyon adedi" => "Average-price call payoff|Ortalama fiyat call ödemesi" = n*max(0,A-K) ; "Average-strike call payoff|Ortalama strike call ödemesi" = n*max(0,ST-A) ; "European call payoff (compare)|Avrupa call ödemesi (karşılaştır)" = n*max(0,ST-K)
