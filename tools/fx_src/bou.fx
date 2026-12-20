# Bouzoubaa & Osseiran — Exotic Options and Hybrids (2010). Source: the book's own text via the Delta Deck cards in each header.

@ bou-bond | bou | 1 | 6–7 | bou-01-003 | rates | price | exact
n: Bond price from discount factors or yield; clean vs dirty
n.tr: İskonto faktörü ya da getiriden tahvil fiyatı; temiz ve kirli fiyat
f: \text{Bond}(t,T) = \sum_{i=1}^{n} C_i\,e^{-r(t,t_i)(t_i - t)} = \sum_{i=1}^{n} C_i\,e^{-y(t_i - t)}, \qquad \text{Clean} = \text{Dirty} - \text{Accrued interest}
v: C_i :: remaining cash flows (last one includes principal) :: kalan nakit akışları (sonuncusu anaparayı içerir)
v: r(t,t_i) :: zero rate to each payment date :: her ödeme tarihine sıfır kupon faizi
v: y :: yield to maturity (one rate for all flows) :: vadeye kadar getiri (tüm akışlar için tek faiz)
w: A bond is the sum of its discounted cash flows; YTM is the single rate that reproduces the price. The price you pay (dirty) includes accrued interest; screens often show clean.
w.tr: Tahvil, iskonto edilmiş nakit akışlarının toplamıdır; vadeye kadar getiri fiyatı yeniden üreten tek faizdir. Ödediğin fiyat (kirli) işlemiş faizi içerir; ekranlar çoğunlukla temiz fiyatı gösterir.
u: Valuing bonds and the zero-coupon leg of structured notes; converting between price and yield.
u.tr: Tahvilleri ve yapılandırılmış notların sıfır kuponlu bacağını değerlemek; fiyat ile getiri arasında dönüşüm yapmak.
i: Each coupon is a small zero-coupon bond. Higher rates shrink every PV, so price falls when rates rise — interest rate risk; a downgrade raises the yield investors demand — credit risk.
i.tr: Her kupon küçük bir sıfır kuponlu tahvildir. Faiz yükselince her BD küçülür ve fiyat düşer — faiz riski; not indirimi yatırımcının istediği getiriyi yükseltir — kredi riski.
h: List cash flows and dates | Discount each with its zero rate (or one YTM) | Sum for the dirty price; subtract accrued for clean
h.tr: Nakit akışlarını ve tarihlerini listele | Her birini kendi sıfır faiziyle (ya da tek bir getiriyle) iskonto et | Kirli fiyat için topla; temiz için işlemiş faizi çıkar
e: Illustrative: 3-year 5% annual coupon, continuous YTM 6% → \(5e^{-0.06} + 5e^{-0.12} + 105e^{-0.18} = 4.71 + 4.43 + 87.70 = 96.85\).
e.tr: Örnek: 3 yıllık yıllık %5 kuponlu, sürekli getiri %6 → \(5e^{-0,06} + 5e^{-0,12} + 105e^{-0,18} = 4,71 + 4,43 + 87,70 = 96,85\).
r: Illustrative: a DİBS trader converts a quoted yield into the price paid by adding accrued interest since the last coupon.
r.tr: Örnek (temsili): bir DİBS trader'ı kote edilen getiriyi, son kupondan beri işlemiş faizi ekleyerek ödenecek fiyata çevirir.
x: The book's formula uses continuous compounding; market yields follow each bond's own conventions (annual/semi-annual, day count).
x.tr: Kitabın formülü sürekli bileşik kullanır; piyasa getirileri her tahvilin kendi konvansiyonunu (yıllık/yarı yıllık, gün sayımı) izler.
calc: c=5 "Annual coupon|Yıllık kupon"; y=6 "Yield % (continuous)|Getiri % (sürekli)"; n=3 "Years (integer)|Yıl (tam sayı)" => "Price (per 100)|Fiyat (100 başına)" = c*(exp(-y/100)*(1-exp(-y/100*n))/(1-exp(-y/100)))+100*exp(-y/100*n)

@ bou-fwdrepo | bou | 1 | 8–12 | bou-01-004,bou-01-006 | eq | fwd | exact
n: Stock forward with dividends and repo, and forward value
n.tr: Temettü ve repo ile hisse forward'ı, forward değeri
f: F_0(T) = S_0\,e^{(r - q - b)T}, \qquad \text{Forward}_t(T) = (F_t(T) - K)\,e^{-r(T-t)}
v: b :: repo (stock-lending) rate earned by the holder :: hisse sahibinin kazandığı repo (ödünç verme) oranı
v: q :: dividend yield :: temettü verimi
w: Forward = spot + cost of carry: rates raise it, dividends and stock-lending income lower it.
w.tr: Forward = spot + taşıma maliyeti: faiz yükseltir, temettü ve hisse ödünç geliri düşürür.
u: Pricing forwards, futures and the forward that sits inside every option; valuing an existing forward.
u.tr: Forward, vadeli ve her opsiyonun içindeki forward'ı fiyatlamak; mevcut bir forward'ı değerlemek.
i: Holding the stock costs the interest you could earn on its cash, but earns dividends and lending fees; the forward buyer avoids both, so the forward price nets them out.
i.tr: Hisseyi tutmak nakdinin kazanacağı faize mal olur ama temettü ve ödünç ücreti kazandırır; forward alıcısı ikisinden de kaçınır, bu yüzden forward fiyatı ikisini netleştirir.
h: Net carry = r − q − b | Forward = spot × \(e^{\text{carry} \times T}\) | Existing forward value = (today's forward − K) discounted
h.tr: Net carry = r − q − b | Forward = spot × \(e^{\text{carry} \times T}\) | Mevcut forward değeri = (bugünkü forward − K) iskontolu
e: [book] Non-dividend 50 stock, 6-month rate 6%: \(F = 50e^{0.03} = 51.52\). Forward on 80, r 6%, q 2%, one year: \(F_0 = 80e^{0.04} = 83.30\) as printed (exact 83.27); 1,000 forwards struck at 82 are worth \(1{,}000 \times 1.30 \times e^{-0.06} = 1{,}224\) (the calculator, using the exact forward, gives about 1,191).
e.tr: [book] Temettüsüz 50'lik hisse, 6 aylık faiz %6: \(F = 50e^{0,03} = 51,52\). 80 üzerinde forward, r %6, q %2, bir yıl: \(F_0 = 80e^{0,04} = 83,30\) (kitapta böyle; tam değer 83,27); 82 strike'lı 1.000 forward \(1.000 \times 1,30 \times e^{-0,06} = 1.224\) eder (tam forward'la hesaplayıcı yaklaşık 1.191 verir).
r: Illustrative: a stock in high demand to borrow (high b) trades with futures below the plain cost-of-carry level — the lending income is priced in.
r.tr: Örnek (temsili): ödünç talebi yüksek (yüksek b) bir hissenin vadelisi düz taşıma maliyeti seviyesinin altında işlem görür — ödünç geliri fiyata yansımıştır.
also: edx | 3 | 25–29 | edx-03-004,edx-03-006
calc: S=80 "Spot|Spot"; r=6 "Rate %|Faiz %"; q=2 "Dividend yield %|Temettü verimi %"; b=0 "Repo/lending rate %|Repo/ödünç oranı %"; T=1 "Years|Yıl"; K=82 "Strike of existing forward|Mevcut forward strike'ı" => "Forward|Forward" F = S*exp((r-q-b)/100*T) ; "Value of long forward (per unit)|Long forward değeri (birim)" = (F-K)*exp(-r/100*T)

@ bou-fxfwd | bou | 1 | 10–11, 279–280 | bou-01-005,bou-18-001,bou-18-002 | fx | fwd | exact
n: FX forward (covered interest parity) and cross rates
n.tr: Döviz forward'ı (karşılanmış faiz paritesi) ve çapraz kurlar
f: F(T) = S\,e^{(r_d - r_f)T}, \qquad A/B = A/C \times C/B
v: S :: spot, domestic units per one unit of foreign :: spot, bir yabancı birim başına yerli birim
v: r_d, r_f :: domestic and foreign continuously compounded rates :: yerli ve yabancı sürekli bileşik faizler
w: A currency behaves like a stock paying a dividend equal to its own interest rate; the forward reflects the rate differential.
w.tr: Bir para birimi, kendi faizine eşit temettü ödeyen bir hisse gibi davranır; forward faiz farkını yansıtır.
u: Pricing FX forwards and swaps; building cross rates; checking forward points.
u.tr: FX forward ve swap fiyatlamak; çapraz kur kurmak; forward puanlarını kontrol etmek.
i: Borrow domestic, convert at spot, deposit foreign, convert back at the forward: any other forward price is a free lunch. The high-rate currency trades at a forward discount.
i.tr: Yerli para borçlan, spottan çevir, yabancı parayı mevduata koy, forward'dan geri çevir: başka her forward fiyatı bedava öğle yemeğidir. Yüksek faizli para birimi forward'da iskontolu işlem görür.
h: Quote spot as domestic per foreign | Multiply by \(e^{(r_d - r_f)T}\) | Forward points = F − S
h.tr: Spotu yabancı başına yerli olarak kote et | \(e^{(r_d - r_f)T}\) ile çarp | Forward puanı = F − S
e: Illustrative: USDTRY spot 40.00, TRY rate 40%, USD rate 4% (continuous), 3 months → \(F = 40 \times e^{0.36 \times 0.25} = 43.77\).
e.tr: Örnek: USDTRY spot 40,00, TL faizi %40, USD faizi %4 (sürekli), 3 ay → \(F = 40 \times e^{0,36 \times 0,25} = 43,77\).
r: Illustrative: a treasury hedging a 3-month USD payable uses this to judge whether the bank's forward quote is fair given the two money-market rates.
r.tr: Örnek (temsili): 3 aylık USD borcunu hedge eden bir hazine birimi, bankanın forward kotasyonunun iki para piyasası faizine göre adil olup olmadığına bununla karar verir.
x: Real forwards use each currency's money-market convention (simple rates, ACT/360 or ACT/365) and include basis; continuous rates are the book's simplification.
x.tr: Gerçek forward'lar her para biriminin para piyasası konvansiyonunu (basit faiz, ACT/360 ya da ACT/365) kullanır ve baz içerir; sürekli faiz kitabın basitleştirmesidir.
also: bou | 18 | 279–280 | bou-18-002
calc: S=40 "Spot (dom per for)|Spot (yabancı başına yerli)"; rd=40 "Domestic rate %|Yerli faiz %"; rf=4 "Foreign rate %|Yabancı faiz %"; T=0.25 "Years|Yıl" => "Forward|Forward" F = S*exp((rd-rf)/100*T) ; "Forward points|Forward puanı" = F-S
also: tal | 22 | 398–402 | tal-22-009

@ bou-skewmeasure | bou | 4 | 53–57 | bou-04-004,bou-04-005 | vol | volest | exact
n: Skew slope and skew convexity
n.tr: Skew eğimi ve skew konveksitesi
f: \text{Skew}_{90-100} = \frac{\sigma(90\%) - \sigma(100\%)}{10\%}, \qquad \text{Convexity} = \frac{\sigma(90\%) + \sigma(110\%) - 2\sigma(100\%)}{(10\%)^2}
w: Two numbers that summarise a smile: how steep it is on the downside and how curved it is.
w.tr: Bir smile'ı özetleyen iki sayı: aşağı tarafta ne kadar dik ve ne kadar eğri olduğu.
u: Comparing smiles over time; expressing a skew view (put spread) or a convexity view (butterfly — long skew convexity).
u.tr: Smile'ları zaman içinde karşılaştırmak; skew görüşünü (put spread) ya da konveksite görüşünü (kelebek — long skew konveksitesi) ifade etmek.
i: Slope is a first difference across strikes, convexity a second difference — like delta and gamma, but in strike space.
i.tr: Eğim strike'lar boyunca birinci fark, konveksite ikinci farktır — delta ve gamma gibi, ama strike uzayında.
h: Read the 90%, 100% and 110% implieds | Slope = (σ90 − σ100)/10% | Convexity = (σ90 + σ110 − 2σ100)/(10%)²
h.tr: %90, %100 ve %110 implied'larını oku | Eğim = (σ90 − σ100)/%10 | Konveksite = (σ90 + σ110 − 2σ100)/(%10)²
e: Illustrative: σ90 = 24%, σ100 = 20%, σ110 = 18% → slope 0.4 (4 vol points per 10%); convexity \((0.24 + 0.18 - 0.40)/0.01 = 2\).
e.tr: Örnek: σ90 = %24, σ100 = %20, σ110 = %18 → eğim 0,4 (%10 başına 4 vol puanı); konveksite \((0,24 + 0,18 - 0,40)/0,01 = 2\).
r: Illustrative: a structurer selling downside protection tracks the 90–100 slope daily; when it steepens, the puts they sell in notes are worth more.
r.tr: Örnek (temsili): aşağı yönlü koruma satan bir structurer 90–100 eğimini günlük izler; dikleştiğinde notlarda sattıkları put'lar daha değerli olur.
calc: a=24 "σ(90%) %|σ(%90) %"; b=20 "σ(100%) %|σ(%100) %"; c=18 "σ(110%) %|σ(%110) %" => "Slope (vol per 100% strike)|Eğim (%100 strike başına vol)" = (a-b)/100/0.1 ; "Convexity|Konveksite" = (a+c-2*b)/100/0.01

@ bou-hedgeqty | bou | 5 | 66–74 | bou-05-002,bou-05-004 | vol | hedge | exact
n: Delta hedge size and gamma hedge ratio
n.tr: Delta hedge büyüklüğü ve gamma hedge oranı
f: \text{Shares} = \frac{\text{Notional}\times\Delta}{S}, \qquad \Delta_P = \sum_k \Delta_{O_k}, \qquad n \approx -\frac{\Gamma_P}{\Gamma_O}
v: \Gamma_P, \Gamma_O :: gamma of the portfolio and of the hedge option :: portföyün ve hedge opsiyonunun gamma'sı
w: How many shares to trade against an option sold on a notional, and how many options neutralise a portfolio's gamma.
w.tr: Bir nominal üzerinden satılan opsiyona karşı kaç hisse işlem yapılacağı ve bir portföyün gamma'sını kaç opsiyonun nötrleyeceği.
u: Day-to-day hedging; Greeks add across positions, so book-level hedges are sums.
u.tr: Günlük hedge; Greek'ler pozisyonlar boyunca toplanır, kitap düzeyindeki hedge'ler toplamdır.
i: Delta is the first Taylor term: a 1% move changes the option by Δ × 1%. Gamma can only be hedged with another option, since stock has zero gamma; then re-hedge the new delta with stock.
i.tr: Delta birinci Taylor terimidir: %1'lik hareket opsiyonu Δ × %1 değiştirir. Hisse gamma'sı sıfır olduğundan gamma ancak başka bir opsiyonla hedge edilir; sonra yeni delta hisseyle yeniden hedge'lenir.
h: Cash delta = notional × Δ; shares = cash delta / spot | Sum deltas across the book | For gamma: buy n = −Γ_P/Γ_O options, then re-hedge delta
h.tr: Nakit delta = nominal × Δ; hisse = nakit delta / spot | Kitap boyunca deltaları topla | Gamma için: n = −Γ_P/Γ_O opsiyon al, sonra delta'yı yeniden hedge et
e: [book] Call sold on USD 1m notional, stock 24.5, ATM delta 0.5635 → cash delta 563,500 → \(563{,}500/24.5 = 23{,}000\) shares bought.
e.tr: [book] 1 milyon USD nominal üzerinden call satıldı, hisse 24,5, ATM delta 0,5635 → nakit delta 563.500 → \(563.500/24,5 = 23.000\) hisse alınır.
r: Illustrative: a desk short 2,000 gamma uses a listed option with gamma 40 → buys 50 of them, then trades stock to flatten the delta they add.
r.tr: Örnek (temsili): 2.000 gamma short olan bir masa gamma'sı 40 olan listeli bir opsiyonla hedge eder → 50 adet alır, sonra eklenen delta'yı düzlemek için hisse işler.
calc: N=1000000 "Notional|Nominal"; d=0.5635 "Delta|Delta"; S=24.5 "Spot|Spot"; GP=-2000 "Portfolio gamma|Portföy gamma"; GO=40 "Hedge option gamma|Hedge opsiyonu gamma" => "Shares to buy|Alınacak hisse" = N*d/S ; "Options to buy for gamma|Gamma için alınacak opsiyon" = -GP/GO

@ bou-atmmental | bou | 5 | 82–86, 349–350 | bou-05-009,bou-22-010 | vol | greeks | dirty
n: Mental ATM Greeks: vega, price, delta, gamma, rho
n.tr: Kafadan ATM Greek'ler: vega, fiyat, delta, gamma, rho
f: \mathcal V_{ATM} \approx 0.4\sqrt{T},\quad C_{ATM} \approx 0.4\,\sigma\sqrt{T},\quad \Delta \approx 0.5 + 0.2\,\sigma\sqrt{T},\quad \Gamma \approx \frac{0.4}{\sigma\sqrt{T}},\quad \rho \approx T\,(\Delta - C_{ATM})
fx: N(x) \approx \tfrac{1}{2} + \frac{x}{\sqrt{2\pi}},\qquad \phi(x) \approx \frac{1}{\sqrt{2\pi}}
v: S = 100\% :: everything in % of spot, zero rates and dividends :: her şey spotun %'si, faiz ve temettü sıfır
w: The whole Greek sheet of an ATM option from \(\sigma\) and \(\sqrt{T}\) alone (Table 5.1 of the book).
w.tr: ATM bir opsiyonun tüm Greek tablosu yalnızca \(\sigma\) ve \(\sqrt{T}\)'den (kitabın Tablo 5.1'i).
u: Checking a pricer, quoting on the phone, estimating OTM prices: OTM ≈ ATM + Δ × δS, with \(\ln(S/K) \approx (S-K)/K\).
u.tr: Pricer'ı kontrol etmek, telefonda kotasyon vermek, OTM fiyat tahmin etmek: OTM ≈ ATM + Δ × δS, \(\ln(S/K) \approx (S-K)/K\) ile.
i: Near ATM \(d_1 = \sigma\sqrt{T}/2\) is small, so the normal CDF is a straight line through 0.5 with slope 0.4 and the density is about 0.4. ATM price is linear in vol, so vega ≈ price/σ and volga ≈ 0.
i.tr: ATM civarında \(d_1 = \sigma\sqrt{T}/2\) küçüktür; normal dağılım 0,5'ten geçen 0,4 eğimli bir doğru, yoğunluk da yaklaşık 0,4'tür. ATM fiyat vol'de doğrusaldır, bu yüzden vega ≈ fiyat/σ ve volga ≈ 0.
h: Compute \(\sigma\sqrt{T}\) | Price = 0.4 × that; vega = 0.4√T (% per vol point); delta = 0.5 + 0.2σ√T; gamma = 0.4/(σ√T) per 100% move | Rho (per 1% rate): T × (Δ − price) — the book's example is one year, where this is Δ − price
h.tr: \(\sigma\sqrt{T}\)'yi hesapla | Fiyat = 0,4 × bu; vega = 0,4√T (vol puanı başına %); delta = 0,5 + 0,2σ√T; gamma = 0,4/(σ√T), %100 hareket başına | Rho (%1 faiz başına): T × (Δ − fiyat) — kitabın örneği bir yıllık; orada bu Δ − fiyat olur
e: [book] 1-year ATM at 32%: vega ≈ 0.40 (40 bp per vol point), price ≈ 12.8%, delta ≈ 0.564; rho ≈ 0.564 − 0.128 = 0.436% per 1% rates → at 4% rates C ≈ 12.8 + 4 × 0.436 = 14.54% (actual 14.51%); gamma ≈ 1.25% per 1% move.
e.tr: [book] %32'de 1 yıllık ATM: vega ≈ 0,40 (vol puanı başına 40 bp), fiyat ≈ %12,8, delta ≈ 0,564; rho ≈ 0,564 − 0,128 = %1 faiz başına %0,436 → %4 faizde C ≈ 12,8 + 4 × 0,436 = %14,54 (gerçek %14,51); gamma ≈ %1 hareket başına %1,25.
r: Illustrative: a salesperson asked for a 6-month ATM call at 28% vol answers "about 7.9%, delta 0.54" without a screen — and is right to a few basis points.
r.tr: Örnek (temsili): %28 vol'de 6 aylık ATM call fiyatı sorulan bir satışçı ekran olmadan "yaklaşık %7,9, delta 0,54" der — ve birkaç baz puan hatayla haklıdır.
x: Zero rates and dividends, near ATM only; accuracy degrades quickly away from the strike (the \(\ln(S/K)\) shortcut is −5% vs −4.88% for a 5% OTM strike). Rho scales with maturity: the book's \(\Delta - C\) is its one-year example; for other maturities use \(T(\Delta - C)\) (exact at zero rates: \(T\,N(-d_1)\)).
x.tr: Sıfır faiz ve temettü, yalnızca ATM civarı; strike'tan uzaklaştıkça doğruluk hızla bozulur (%5 OTM strike için \(\ln(S/K)\) kısayolu −%4,88 yerine −%5 verir). Rho vadeyle ölçeklenir: kitaptaki \(\Delta - C\) bir yıllık örnektir; başka vadeler için \(T(\Delta - C)\) kullan (sıfır faizde tam değer: \(T\,N(-d_1)\)).
also: ben | 2 | 41–44 | ben-02-004
also: sot | 5 | 66–71 | sot-05-004,sot-05-008
calc: v=32 "Vol %|Vol %"; T=1 "Years|Yıl" => "Price % of spot|Fiyat (spot %)" p = 0.4*v*sqrt(T) ; "Vega (% per vol pt)|Vega (vol puanı başına %)" = 0.4*sqrt(T) ; "Delta|Delta" = 0.5+0.2*v/100*sqrt(T) ; "Gamma (% delta per 1% move)|Gamma (%1 hareket başına % delta)" = 0.4/(v/100*sqrt(T)) ; "Rho (% per 1% rate)|Rho (%1 faiz başına %)" = T*(0.5+0.2*v/100*sqrt(T)-p/100) ; "Exact BS rho, r = 0 (% per 1% rate)|Tam BS rho, r = 0 (%1 faiz başına %)" = T*N(-v/100*sqrt(T)/2) ; "Exact BS price, r = 0 (% of spot)|Tam BS fiyatı, r = 0 (spot %)" = 100*(N(v/100*sqrt(T)/2)-N(-v/100*sqrt(T)/2))
cmp: T ;; 0.05 ;; 10 ;; 1 ;; 7 ;; Price as % of spot; exact = Black-Scholes ATM call with r = q = 0 | Spotun %'si olarak fiyat; tam = r = q = 0 ile Black-Scholes ATM call

@ bou-surfacearb | bou | 6 | 102–103 | bou-06-009 | vol | arb | exact
n: Arbitrage-free conditions for a call price grid
n.tr: Call fiyat ızgarası için arbitrajsız koşullar
f: C(K_j) - C(K_{j+1}) \ge 0, \quad \frac{C(K_j) - C(K_{j+1})}{K_{j+1} - K_j} \le 1, \quad C(K_j, T_{i+1}) - C(K_j, T_i) \ge 0, \quad \text{butterflies} \ge 0
w: Four checks any finite set of quotes must pass: call spreads non-negative and at most worth the strike gap, longer maturity worth more, butterflies non-negative.
w.tr: Sonlu her kotasyon setinin geçmesi gereken dört kontrol: call spread'ler negatif değil ve en fazla strike farkı kadar değerli, uzun vade daha değerli, kelebekler negatif değil.
u: Validating a fitted vol surface or a dealer's price grid before using it.
u.tr: Uydurulmuş bir vol yüzeyini ya da bir dealer'ın fiyat ızgarasını kullanmadan önce doğrulamak.
i: Each check is a portfolio with a non-negative payoff (call spread, calendar, butterfly), so its price cannot be negative.
i.tr: Her kontrol, ödemesi negatif olmayan bir portföydür (call spread, takvim, kelebek); bu yüzden fiyatı negatif olamaz.
h: Sort strikes and maturities | Run the four inequalities on neighbours | Any failure = arbitrage or a bad fit
h.tr: Strike ve vadeleri sırala | Dört eşitsizliği komşular üzerinde çalıştır | Herhangi biri tutmazsa = arbitraj ya da kötü uyum
e: Illustrative: C(95) = 7.0, C(100) = 4.0 → normalised call spread \(3/5 = 0.6 \le 1\) ✓; if C(100) were 1.5, the spread would be worth 1.1 per point of strike — impossible.
e.tr: Örnek: C(95) = 7,0, C(100) = 4,0 → normalize call spread \(3/5 = 0,6 \le 1\) ✓; C(100) 1,5 olsaydı spread strike puanı başına 1,1 ederdi — imkânsız.
r: Illustrative: risk control runs these checks every night on the marked surface; one breach can mean a pricing bug that hands money to counterparties.
r.tr: Örnek (temsili): risk kontrol her gece işaretli yüzeyde bu kontrolleri çalıştırır; tek bir ihlal, karşı taraflara para kaptıran bir fiyatlama hatası anlamına gelebilir.
also: sot | 3 | 32–33 | sot-03-021
calc: c1=7 "C(K1)|C(K1)"; c2=4 "C(K2)|C(K2)"; K1=95 "K1|K1"; K2=100 "K2|K2" => "Call spread (≥ 0)|Call spread (≥ 0)" = c1-c2 ; "Normalised spread (≤ 1)|Normalize spread (≤ 1)" = (c1-c2)/(K2-K1)

@ bou-portvar | bou | 7 | 109–111, 351 | bou-07-003,bou-07-004,bou-22-011,bou-19-002 | multi | rv | exact
n: Portfolio / basket variance and basket-option vol
n.tr: Portföy / sepet varyansı ve sepet opsiyonu vol'ü
f: \sigma_p^2 = \sum_{i}\sum_{j} w_iw_j\sigma_i\sigma_j\rho_{ij}, \qquad C_B \approx B(0)N(d_1) - KN(d_2)\ \text{with}\ \sigma_B
fx: B = \sum w_iS_i \approx \prod S_i^{w_i}\ (\text{sum} \approx \text{product})
w: The variance of a weighted sum depends on every pair's correlation; the same number gives the vol to plug into a Black-type formula for a basket option.
w.tr: Ağırlıklı bir toplamın varyansı her çiftin korelasyonuna bağlıdır; aynı sayı sepet opsiyonu için Black tipi formüle konacak vol'ü verir.
u: Risk of a portfolio; quick pricing of basket calls; seeing why baskets are cheaper than the sum of single-stock options (diversification).
u.tr: Portföy riski; sepet call'larının hızlı fiyatlaması; sepetlerin neden tek hisse opsiyonlarının toplamından ucuz olduğunu görmek (çeşitlendirme).
i: Lower correlation → more cancellation → lower basket vol → cheaper basket option. The lognormal sum is not lognormal, so this is an approximation (the book takes sum ≈ product).
i.tr: Düşük korelasyon → daha fazla iptal → düşük sepet vol'ü → daha ucuz sepet opsiyonu. Lognormal toplam lognormal değildir; bu bir yaklaşımdır (kitap toplam ≈ çarpım alır).
h: Build the weights and correlation matrix (symmetric, positive definite) | Compute \(\sigma_B\) | Price the basket call with B(0) as spot and \(\sigma_B\) as vol
h.tr: Ağırlıkları ve korelasyon matrisini kur (simetrik, pozitif tanımlı) | \(\sigma_B\)'yi hesapla | Sepet call'unu spot olarak B(0), vol olarak \(\sigma_B\) ile fiyatla
e: [book] Two assets, 20% vol each, ρ = 0.4, 50/50: \(\sigma_p^2 = 2 \times 0.25 \times 0.04 + 2 \times 0.25 \times 0.04 \times 0.4 = 0.020 + 0.008 = 0.028\) → σ ≈ 16.7%.
e.tr: [book] İki varlık, her biri %20 vol, ρ = 0,4, 50/50: \(\sigma_p^2 = 2 \times 0,25 \times 0,04 + 2 \times 0,25 \times 0,04 \times 0,4 = 0,020 + 0,008 = 0,028\) → σ ≈ %16,7.
r: Illustrative: a note on a basket of three BIST bank stocks prices off the basket vol — with bank-to-bank correlation high, the discount to single-stock vol is small.
r.tr: Örnek (temsili): üç BİST banka hissesinden oluşan sepet üzerine bir not sepet vol'ünden fiyatlanır — bankalar arası korelasyon yüksek olduğundan tek hisse vol'üne göre indirim küçüktür.
also: sot | 8 | 141–142 | sot-08-007
calc: a=20 "Vol A %|Vol A %"; b=20 "Vol B %|Vol B %"; rho=0.4 "Correlation|Korelasyon"; w=0.5 "Weight of A|A'nın ağırlığı" => "Portfolio variance|Portföy varyansı" v = w^2*(a/100)^2+(1-w)^2*(b/100)^2+2*w*(1-w)*a/100*b/100*rho ; "Portfolio vol %|Portföy vol %" = 100*sqrt(v)
also: tal | 22 | 391–394 | tal-22-005,tal-22-006

@ bou-worstbest | bou | 8 | 125–133 | bou-08-003,bou-08-005,bou-08-007,bou-08-008,bou-09-001 | multi | arb | exact
n: Worst-of / best-of payoffs and parities
n.tr: Worst-of / best-of ödemeleri ve pariteleri
f: \text{BO}_{\text{call}}(K) + \text{WO}_{\text{call}}(K) = C(S_1,K) + C(S_2,K), \qquad \text{WO}_{\text{put}}(K) = e^{-rT}K - \text{WO}_{\text{call}}(0) + \text{WO}_{\text{call}}(K)
v: \text{WO}, \text{BO} :: options on the worst or best performer :: en kötü ya da en iyi performans gösteren üzerine opsiyonlar
w: For two assets, best-of plus worst-of equals the two vanillas (one of them is always the max, the other the min); put prices follow from calls.
w.tr: İki varlık için best-of artı worst-of iki vanillaya eşittir (biri her zaman maksimum, diğeri minimum); put fiyatları call'lardan çıkar.
u: Pricing and sanity-checking multi-asset options; understanding the correlation position: worst-of calls cheap and long correlation, worst-of puts dear and short correlation.
u.tr: Çok varlıklı opsiyonları fiyatlamak ve kontrol etmek; korelasyon pozisyonunu anlamak: worst-of call ucuz ve long korelasyon, worst-of put pahalı ve short korelasyon.
i: max(a, b) + min(a, b) = a + b, applied to payoffs. Lower correlation spreads the assets apart: the worst gets worse, the best gets better.
i.tr: max(a, b) + min(a, b) = a + b, ödemelere uygulanmış hali. Düşük korelasyon varlıkları birbirinden uzaklaştırır: en kötü daha kötü, en iyi daha iyi olur.
h: Price the two vanillas | Price (or get) the worst-of call | Best-of call = sum of vanillas − worst-of call
h.tr: İki vanillayı fiyatla | Worst-of call'u fiyatla (ya da al) | Best-of call = vanillalar toplamı − worst-of call
e: Illustrative: vanillas 8% and 6%, worst-of call 3% → best-of call \(8 + 6 - 3 = 11\%\).
e.tr: Örnek: vanillalar %8 ve %6, worst-of call %3 → best-of call \(8 + 6 - 3 = \%11\).
r: Illustrative: a worst-of autocallable on three stocks pays a high coupon because the investor has sold an expensive worst-of put — he is short correlation and long dispersion risk.
r.tr: Örnek (temsili): üç hisse üzerine worst-of autocallable yüksek kupon öder çünkü yatırımcı pahalı bir worst-of put satmıştır — short korelasyon, long dispersiyon riskindedir.
also: ben | 5 | 140–142 | ben-05-004,ben-05-005
also: edx | 7 | 93–94 | edx-07-004
calc: c1=8 "Vanilla call on asset 1 %|1. varlık vanilla call %"; c2=6 "Vanilla call on asset 2 %|2. varlık vanilla call %"; wo=3 "Worst-of call %|Worst-of call %" => "Best-of call %|Best-of call %" = c1+c2-wo
also: tal | 22 | 389–391 | tal-22-004

@ bou-barrierparity | bou | 10 | 151–155 | bou-10-006,bou-10-007,bou-10-008 | multi | price | dirty
n: Knock-in + knock-out = vanilla; discrete-barrier shift
n.tr: Knock-in + knock-out = vanilla; kesikli bariyer kaydırması
f: \text{KI}(K,T,H) + \text{KO}(K,T,H) = \text{Vanilla}(K,T), \qquad H' = H\,e^{\pm 0.5826\,\sigma\sqrt{T/m}}
v: m :: number of barrier observations :: bariyer gözlem sayısı
v: \pm :: + if you are short the barrier, − if long :: bariyerde short isen +, long isen −
w: An in plus an out with the same terms is always a vanilla; and a discretely monitored barrier can be priced with the continuous formula by shifting the barrier slightly away (Broadie et al.).
w.tr: Aynı koşullu bir in artı bir out her zaman bir vanilladır; kesikli izlenen bir bariyer, bariyeri biraz kaydırarak sürekli formülle fiyatlanabilir (Broadie vd.).
u: Pricing barriers quickly; knowing whether you are long or short the barrier level (Table 10.2).
u.tr: Bariyerleri hızlı fiyatlamak; bariyer seviyesinde long mu short mu olduğunu bilmek (Tablo 10.2).
i: Exactly one of the two is alive at expiry. Fewer observations = fewer chances to touch, which is like moving the barrier further away.
i.tr: Vadede ikisinden tam olarak biri yaşar. Daha az gözlem = dokunmak için daha az şans; bu, bariyeri uzaklaştırmak gibidir.
h: Decide long/short barrier (would a higher barrier raise or lower what you sold?) | Shift H by \(e^{\pm 0.5826\sigma\sqrt{T/m}}\) | Price with the continuous formula; get the other leg by parity
h.tr: Bariyerde long/short olduğuna karar ver (daha yüksek bariyer sattığını değerlendirir mi ucuzlatır mı?) | H'yi \(e^{\pm 0,5826\sigma\sqrt{T/m}}\) ile kaydır | Sürekli formülle fiyatla; diğer bacağı pariteyle bul
e: [book] 1-year 100 call KO 80, daily monitoring, 20% vol, seller long the barrier: \(H' = 80\% \times e^{-0.5826 \times 0.2 \times \sqrt{1/252}} = 79.4\%\).
e.tr: [book] 1 yıllık 100 call KO 80, günlük izleme, %20 vol, satıcı bariyerde long: \(H' = \%80 \times e^{-0,5826 \times 0,2 \times \sqrt{1/252}} = \%79,4\).
r: Illustrative: a capital-protected note embeds a down-and-in put; the desk prices the knock-out version and takes vanilla minus knock-out to cross-check.
r.tr: Örnek (temsili): anapara korumalı bir not down-and-in put içerir; masa knock-out versiyonunu fiyatlayıp vanilla eksi knock-out ile çapraz kontrol eder.
x: The shift is an asymptotic correction; poor very close to the barrier or for few observations. Parity needs no rebate.
x.tr: Kaydırma asimptotik bir düzeltmedir; bariyere çok yakınken ya da az gözlemde zayıftır. Parite rebate olmamasını gerektirir.
also: ben | 5 | 136–137 | ben-05-002
calc: H=80 "Barrier % of spot|Bariyer (spot %)"; v=20 "Vol %|Vol %"; T=1 "Years|Yıl"; m=252 "Observations|Gözlem sayısı"; s=-1 "+1 short barrier / −1 long|+1 short bariyer / −1 long" => "Shifted barrier %|Kaydırılmış bariyer %" = H*exp(s*0.5826*v/100*sqrt(T/m))
also: tal | 19 | 317–319 | tal-19-004

@ bou-revcon | bou | 10 | 163–165 | bou-10-013 | multi | price | exact
n: Reverse convertible coupon
n.tr: Reverse convertible kuponu
f: \text{Coupon} = \text{ZCB interest} + \text{DIP price} - \text{Seller P\&L}
v: \text{DIP} :: down-and-in put the investor sells :: yatırımcının sattığı down-and-in put
w: Where an above-market coupon comes from: the interest on the notional plus the premium of a down-and-in put the investor implicitly sells.
w.tr: Piyasa üstü kuponun nereden geldiği: nominal üzerindeki faiz artı yatırımcının örtük olarak sattığı down-and-in put'un primi.
u: Pricing and explaining yield-enhancement notes; seeing what the investor is really short.
u.tr: Getiri artırıcı notları fiyatlamak ve açıklamak; yatırımcının gerçekte neyi short'ladığını görmek.
i: No knock-in → coupon plus capital back. Knock-in and finishing below the strike → the stock's loss eats the coupon and capital. Not capital-protected.
i.tr: Knock-in yoksa → kupon artı anapara geri. Knock-in olup strike'ın altında bitince → hissenin kaybı kuponu ve anaparayı yer. Anapara korumalı değildir.
h: Take the rate for the term | Add the DIP bid | Subtract the seller's margin | Worst-of version: use a worst-of DIP → higher coupon, more risk
h.tr: Vade için faizi al | DIP alış fiyatını ekle | Satıcı marjını çıkar | Worst-of versiyon: worst-of DIP kullan → daha yüksek kupon, daha fazla risk
e: [book] KI 80%, 1 year, rates 4%, DIP 6.5%, margin 50 bp → coupon \(4\% + 6.5\% - 0.5\% = 10\%\).
e.tr: [book] KI %80, 1 yıl, faiz %4, DIP %6,5, marj 50 bp → kupon \(\%4 + \%6,5 - \%0,5 = \%10\).
r: Illustrative: after the 2008–09 crisis many embedded puts knocked in and investors took delivery of stocks at large losses — the book's warning about who really bears the risk.
r.tr: Örnek (temsili): 2008–09 krizinden sonra birçok gömülü put knock-in oldu ve yatırımcılar hisseleri büyük zararla teslim aldı — kitabın riski gerçekte kimin taşıdığına dair uyarısı.
calc: r=4 "Rate for the term %|Vade faizi %"; p=6.5 "DIP price %|DIP fiyatı %"; m=0.5 "Seller margin %|Satıcı marjı %"; ST=72 "Final level % (if KI)|Son seviye % (KI olduysa)"; K=100 "Put strike %|Put strike %" => "Coupon %|Kupon %" c = r+p-m ; "Redemption + coupon if knocked in %|Knock-in olduysa itfa + kupon %" = 100+c-max(0,K-ST)

@ bou-digital | bou | 11 | 167–176, 352–353 | bou-11-001,bou-11-002,bou-11-003,bou-11-006,bou-22-013 | vol | price | exact
n: Digitals: BS price, call-spread replication and barrier shift
n.tr: Dijitaller: BS fiyatı, call-spread replikasyonu ve bariyer kaydırması
f: \text{CoN} = C\,N(d_2)e^{-rT}, \quad \text{AoN} = Se^{-qT}N(d_1), \quad \text{Digital}(K) = -\frac{\partial C}{\partial K} = N(d_2) - \frac{\partial C}{\partial\sigma}\frac{\partial\sigma}{\partial K}, \quad \text{Shift} = \tfrac{1}{2}\frac{\text{Size}\times\text{Notional}}{\text{MaxDelta}}
v: \text{MaxDelta} :: largest amount of the underlying you can trade (from daily volume) :: işlem yapabileceğin en büyük dayanak miktarı (günlük hacimden)
w: A digital is the limit of a tight call spread; with skew its price is not just \(N(d_2)\) but corrected by vega × skew slope; in practice it is priced as a slightly wider, shifted call spread.
w.tr: Dijital, dar bir call spread'in limitidir; skew varken fiyatı yalnızca \(N(d_2)\) değil, vega × skew eğimi ile düzeltilmiş halidir; pratikte biraz daha geniş, kaydırılmış bir call spread olarak fiyatlanır.
u: Pricing and hedging binaries and the conditional coupons in autocallables.
u.tr: Binary opsiyonları ve autocallable'lardaki koşullu kuponları fiyatlamak ve hedge etmek.
i: Near the barrier a true digital's gamma explodes and flips sign. A call spread over-replicates slightly but keeps Greeks tradeable — the width is chosen from liquidity.
i.tr: Bariyer yakınında gerçek bir dijitalin gamma'sı patlar ve işaret değiştirir. Call spread hafifçe fazla replike eder ama Greek'leri işlem yapılabilir tutar — genişlik likiditeye göre seçilir.
h: Price \(N(d_2)\) | Add the skew correction (negative skew makes a digital call dearer) | For hedging, shift the barrier by \(\tfrac12\) × size × notional / MaxDelta and use that call spread
h.tr: \(N(d_2)\)'yi fiyatla | Skew düzeltmesini ekle (negatif skew dijital call'u pahalılaştırır) | Hedge için bariyeri \(\tfrac12\) × büyüklük × nominal / MaxDelta kadar kaydır ve o call spread'i kullan
e: [book] A 10% digital at 100%: the 90–100 call spread over-replicates; centring it gives a shifted barrier of 95% (shift = ½ × width).
e.tr: [book] %100'de %10'luk dijital: 90–100 call spread fazla replike eder; ortalamak %95'lik kaydırılmış bariyer verir (kaydırma = ½ × genişlik).
r: Illustrative: a 10% coupon on 20m notional with 1m of tradable delta gives a shift of \(\tfrac12 \times 2\text{m}/1\text{m} = 1\) point of the barrier — the cost of being hedgeable.
r.tr: Örnek (temsili): 20 milyon nominal üzerinde %10 kupon ve 1 milyonluk işlem yapılabilir delta → bariyerde \(\tfrac12 \times 2\text{m}/1\text{m} = 1\) puanlık kaydırma — hedge edilebilir olmanın bedeli.
calc: S=100 "Spot|Spot"; K=100 "Barrier/strike|Bariyer/strike"; r=0 "Rate %|Faiz %"; v=20 "Vol %|Vol %"; T=1 "Years|Yıl"; C=10 "Digital payout|Dijital ödemesi"; sk=-0.1 "Skew slope (vol pts per 1 strike point)|Skew eğimi (1 strike puanı başına vol puanı)" => "d2|d2" d2 = (ln(S/K)+(r/100-(v/100)^2/2)*T)/(v/100*sqrt(T)) ; "BS digital (flat vol)|BS dijital (düz vol)" = C*N(d2)*exp(-r/100*T) ; "With skew correction|Skew düzeltmeli" = C*exp(-r/100*T)*(N(d2)-S*sqrt(T)*n(d2+v/100*sqrt(T))*sk/100)
also: tal | 17 | 275–286 | tal-17-003,tal-17-006,tal-17-008
also: pfe | 10 | 297–310 | c10-020,c10-021,c10-031

@ bou-amdigital | bou | 11 | 172–173 | bou-11-004,bou-11-005 | vol | price | dirty
n: American (one-touch) digital: hedging upper bound
n.tr: Amerikan (one-touch) dijital: hedge üst sınırı
f: \text{Price} \le \frac{C}{K}\times S(0), \qquad P(\text{no touch}) + P(\text{one touch}) = 1
v: C :: payout when spot reaches K :: spot K'ye ulaşınca ödeme
v: K :: trigger level above spot :: spotun üstündeki tetik seviyesi
w: The most you should charge for a no-maturity digital paying C when spot rises to K.
w.tr: Spot K'ye yükseldiğinde C ödeyen vadesiz bir dijital için en fazla ne istenmeli.
u: Quoting a touch digital with no pricer; bounding exotic coupons.
u.tr: Pricer olmadan touch dijital kotasyonu vermek; egzotik kuponları sınırlamak.
i: Buy C/K shares now: when spot reaches K they are worth exactly C. That static hedge costs \(C/K \times S(0)\), so the digital cannot be worth more.
i.tr: Şimdi C/K adet hisse al: spot K'ye ulaştığında tam C ederler. Bu statik hedge \(C/K \times S(0)\) tutar; dijital bundan değerli olamaz.
h: Compute C/K shares | Multiply by spot | Quote below that
h.tr: C/K hisse adedini hesapla | Spotla çarp | Bunun altında kote et
e: [book] Pay USD 100 when KOS reaches 1, spot 0.7 → bound \(100 \times 0.7 = 70\).
e.tr: [book] KOS 1'e ulaştığında 100 USD öde, spot 0,7 → sınır \(100 \times 0,7 = 70\).
r: Illustrative: a client wants 1,000 whenever a stock at 40 reaches 50 — never pay more than 800 for that idea.
r.tr: Örnek (temsili): müşteri 40'taki bir hisse 50'ye ulaştığında 1.000 istiyor — bu fikir için asla 800'den fazla ödeme.
x: An upper bound only (ignores dividends and borrow); the fair value is lower and needs a model.
x.tr: Yalnızca bir üst sınırdır (temettü ve ödünç maliyetini yok sayar); adil değer daha düşüktür ve model gerektirir.
calc: C=100 "Payout|Ödeme"; K=1 "Trigger|Tetik"; S=0.7 "Spot|Spot" => "Upper bound|Üst sınır" = C/K*S

@ bou-rangeaccrual | bou | 11 | 184–185 | bou-11-013 | multi | price | exact
n: Range accrual coupon
n.tr: Range accrual kuponu
f: \text{Payoff} = \frac{C}{n}\sum_{t}\mathbf{1}_{\{L \le S(t) \le H\}}
v: n :: business days in the period :: dönemdeki iş günü
v: [L, H] :: the range :: aralık
w: A coupon proportional to the share of days the underlying stays inside a range — a strip of daily digitals.
w.tr: Dayanağın bir aralık içinde kaldığı günlerin payıyla orantılı bir kupon — günlük dijitallerden oluşan bir dizi.
u: Earning an above-market coupon on a view of low volatility (centred range) or a direction (shifted range).
u.tr: Düşük volatilite (merkezli aralık) ya da yön (kaydırılmış aralık) görüşüyle piyasa üstü kupon kazanmak.
i: Each day is a bet that spot is inside the range; the coupon is the average. Multi-asset versions need every asset in range on the same day — higher coupon, more risk.
i.tr: Her gün, spotun aralık içinde olduğuna dair bir bahistir; kupon ortalamadır. Çok varlıklı versiyonlar aynı gün tüm varlıkların aralıkta olmasını ister — daha yüksek kupon, daha fazla risk.
h: Count in-range business days | Divide by total business days | Multiply by the coupon (apply any minimum guarantee)
h.tr: Aralık içindeki iş günlerini say | Toplam iş gününe böl | Kuponla çarp (varsa minimum garantiyi uygula)
e: [book] Range [90%, 110%], 12% coupon, 144 of 252 days in range → \(144/252 = 57.14\%\) → \(12\% \times 57.14\% = 6.86\%\).
e.tr: [book] Aralık [%90, %110], %12 kupon, 252 günün 144'ü aralıkta → \(144/252 = \%57,14\) → \(\%12 \times \%57,14 = \%6,86\).
r: Illustrative: an investor expecting a currency pair to stay range-bound buys a range accrual note instead of selling a strangle — same view, capped downside on the coupon.
r.tr: Örnek (temsili): bir döviz çiftinin bantta kalmasını bekleyen yatırımcı strangle satmak yerine range accrual not alır — aynı görüş, kupon tarafında sınırlı risk.
calc: C=12 "Coupon %|Kupon %"; d=144 "Days in range|Aralıktaki gün"; n=252 "Business days|İş günü" => "Coupon paid %|Ödenen kupon %" = C*d/n

@ bou-autocall | bou | 12 | 187–203 | bou-12-001,bou-12-002,bou-12-008,bou-12-009,bou-12-010 | multi | price | exact
n: Autocallable coupon and redemption (single, worst-of, snowball)
n.tr: Autocallable kupon ve itfa (tek varlık, worst-of, snowball)
f: \text{Coupon}(t_i) = N\,C\,\mathbf{1}_{\{\text{Ret}(t_i) > B\}}\mathbf{1}_{\{\max_{j<i}\text{Ret}(t_j) < H\}}, \qquad \text{Redemption}(t_i) = N\,\mathbf{1}_{\{\text{Ret}(t_i) > H\}}\mathbf{1}_{\{\max_{j<i}\text{Ret}(t_j) < H\}}
v: H :: autocall trigger :: otomatik itfa tetiği
v: B :: coupon trigger (usually below H) :: kupon tetiği (genelde H'nin altında)
v: \text{Ret}(t) :: S(t)/S(0), or the worst performer's for worst-of :: S(t)/S(0); worst-of'ta en kötü performans gösterenin
w: On each date: pay a coupon if above B; redeem early (and stop) if above H. Snowball: coupon \(N[1 + iC]\) accumulates the missed ones.
w.tr: Her tarihte: B'nin üstündeyse kupon öde; H'nin üstündeyse erken itfa et (ve dur). Snowball: kupon \(N[1 + iC]\) kaçırılanları biriktirir.
u: Reading and pricing the most common structured product; mapping scenarios to cash flows.
u.tr: En yaygın yapılandırılmış ürünü okumak ve fiyatlamak; senaryoları nakit akışlarına eşlemek.
i: The investor sells volatility (and for worst-of, correlation): the uncertain maturity, conditional coupons and any down-and-in put are what fund the high coupon.
i.tr: Yatırımcı volatilite (worst-of'ta korelasyon da) satar: belirsiz vade, koşullu kuponlar ve varsa down-and-in put yüksek kuponu finanse eder.
h: Walk dates in order | Above H → coupon + 100%, stop | Between B and H → coupon only | Below B → nothing; at maturity apply any knock-in put
h.tr: Tarihleri sırayla yürü | H üstü → kupon + %100, dur | B ile H arası → yalnızca kupon | B altı → hiçbir şey; vadede varsa knock-in put'u uygula
e: [book] USD 5m, 3 years on the CAC 40: coupon trigger 70%, autocall 100%, coupon 8% (USD 400,000). Autocalled in year 1 → 108%; never called and below 70% in year 3 → 8%, 8%, then capital only (100%).
e.tr: [book] 5 milyon USD, CAC 40 üzerine 3 yıl: kupon tetiği %70, otomatik itfa %100, kupon %8 (400.000 USD). 1. yılda itfa → %108; hiç itfa olmadı ve 3. yılda %70 altında → %8, %8, sonra yalnızca anapara (%100).
r: Illustrative: a retail note on a BIST index pays 25% a year conditionally — the formula shows the coupon disappears in exactly the scenarios where the investor most wants it.
r.tr: Örnek (temsili): bir BİST endeksi üzerine bireysel not koşullu olarak yılda %25 öder — formül kuponun tam da yatırımcının en çok istediği senaryolarda kaybolduğunu gösterir.

@ bou-cliquet | bou | 13 | 207–213 | bou-13-001,bou-13-002,bou-13-004,bou-13-005,bou-13-006 | multi | price | exact
n: Cliquet payoffs: local and global caps and floors
n.tr: Cliquet ödemeleri: yerel ve global tavan/tabanlar
f: \text{GFGC} = \max\left[GF,\ \min\left(GC,\ \sum_{i=1}^{n}\max(F, \min(\text{Ret}_{t_i}, C))\right)\right], \qquad \text{Ret}_{t_i} = \frac{S_{t_i}}{S_{t_{i-1}}} - 1
v: F, C :: local floor and cap per period :: dönem başına yerel taban ve tavan
v: GF, GC :: global floor and cap on the sum :: toplam üzerindeki global taban ve tavan
w: A sum of capped and floored period returns, itself floored and capped — a strip of forward-starting call spreads wrapped in an option on the total.
w.tr: Tavanlı ve tabanlı dönem getirilerinin toplamı, kendisi de tabanlı ve tavanlı — toplam üzerine bir opsiyona sarılmış forward başlangıçlı call spread dizisi.
u: Pricing ratchet products; understanding their exposure to forward skew and vol-of-vol (book: decompose LFGC into forward-starting calls and a compound option using \(\min(A,B) + \max(A,B) = A + B\)).
u.tr: Ratchet ürünlerini fiyatlamak; forward skew ve vol-of-vol pozisyonlarını anlamak (kitap: LFGC'yi \(\min(A,B) + \max(A,B) = A + B\) ile forward başlangıçlı call'lara ve bileşik bir opsiyona ayırır).
i: Each period's return is clipped, so the payoff depends on how returns are spread over time, not just where the index ends.
i.tr: Her dönemin getirisi kırpılır; ödeme endeksin nerede bittiğine değil, getirilerin zamana nasıl yayıldığına bağlıdır.
h: Compute each period return | Clip to [F, C] | Sum, then clip to [GF, GC]
h.tr: Her dönem getirisini hesapla | [F, C] aralığına kırp | Topla, sonra [GF, GC] aralığına kırp
e: Illustrative: quarterly returns +6%, −8%, +3%, +2% with local cap 5%, local floor −5%, global floor 0: \(5 - 5 + 3 + 2 = 5\%\).
e.tr: Örnek: çeyreklik getiriler +%6, −%8, +%3, +%2; yerel tavan %5, yerel taban −%5, global taban 0: \(5 - 5 + 3 + 2 = \%5\).
r: Illustrative: a 3-year capital-protected cliquet sold to savers — the local cap keeps it cheap, the global floor gives the guarantee.
r.tr: Örnek (temsili): tasarruf sahiplerine satılan 3 yıllık anapara korumalı cliquet — yerel tavan ucuz tutar, global taban garantiyi verir.
calc: r1=6 "Period 1 return %|1. dönem getiri %"; r2=-8 "Period 2 %|2. dönem %"; r3=3 "Period 3 %|3. dönem %"; r4=2 "Period 4 %|4. dönem %"; F=-5 "Local floor %|Yerel taban %"; C=5 "Local cap %|Yerel tavan %"; GF=0 "Global floor %|Global taban %"; GC=100 "Global cap %|Global tavan %" => "Payoff %|Ödeme %" = max(GF,min(GC,max(F,min(r1,C))+max(F,min(r2,C))+max(F,min(r3,C))+max(F,min(r4,C))))
also: pfe | 17 | 522–523 | c17-013

@ bou-varstrike | bou | 16 | 244–250 | bou-16-003,bou-16-006,bou-16-007,bou-16-008 | vol | price | dirty
n: Variance swap: fair strike from skew, cap, notional and Greeks
n.tr: Varyans swap: skew'den adil strike, tavan, nominal ve Greek'ler
f: K_{var} \approx \sigma_{ATMF}\sqrt{1 + 3T\times\text{Skew}^2}, \qquad N = \frac{\text{Vol notional}}{2K_{var}}, \qquad \text{Capped payoff} = \min[RV, 2.5K_{var}^2] - K_{var}^2
fx: K_{var} \approx \sqrt{\sigma_{ATMF}^2 + \beta\sigma_{ATMF}^3T + \tfrac{\beta^2}{4}\left(12\sigma_{ATMF}^2T + 5\sigma_{ATMF}^4T^2\right)}
v: \text{Skew} :: slope of implied vol per unit of strike (linear skew) :: strike birimi başına implied vol eğimi (doğrusal skew)
v: \beta :: slope in log-strike, \(\sigma(K) = \sigma_{ATMF} - \beta\ln(K/F)\) :: log-strike'taki eğim
w: Why a variance swap strikes above ATM vol (it is long the whole skew through OTM puts), the notional for a given vega, and why single-stock swaps are capped.
w.tr: Varyans swap'ın neden ATM vol'ün üstünde kurulduğu (OTM put'lar üzerinden tüm skew'de long'dur), belli bir vega için nominal ve tek hisse swap'larının neden tavanlı olduğu.
u: Quick fair-strike checks; sizing; understanding the swap's Greeks: constant cash gamma, variance vega \((T-t)/T\), theta \(-\sigma^2/T\).
u.tr: Hızlı adil strike kontrolü; boyutlandırma; swap'ın Greek'lerini anlamak: sabit nakit gamma, varyans vega'sı \((T-t)/T\), theta \(-\sigma^2/T\).
i: The replicating portfolio weights options by \(1/K^2\), so low-strike puts (high vol under skew) pull the strike up. A default would send realised variance to extreme levels — hence the 2.5× cap.
i.tr: Replike eden portföy opsiyonları \(1/K^2\) ile ağırlıklandırır; skew altında yüksek vol'lü düşük strike put'lar strike'ı yukarı çeker. Bir temerrüt gerçekleşen varyansı aşırı seviyelere fırlatır — bu yüzden 2,5× tavan.
h: Take ATMF vol, maturity and skew slope | Compute the quick strike | Variance notional = vega notional / (2 K_var)
h.tr: ATMF vol'ü, vadeyi ve skew eğimini al | Hızlı strike'ı hesapla | Varyans nominali = vega nominali / (2 K_var)
e: [book] A 320 variance strike is quoted as \(K_{var} = 17.89\); USD 100,000 vega → \(N = 100{,}000/(2 \times 17.89) = 2{,}795\) per variance point.
e.tr: [book] 320'lik varyans strike'ı \(K_{var} = 17,89\) olarak kote edilir; 100.000 USD vega → \(N = 100.000/(2 \times 17,89) = 2.795\) varyans puanı başına.
r: Illustrative: ATMF 20%, 1 year, skew −0.2 per 100% of strike → \(K_{var} \approx 20 \times \sqrt{1 + 3 \times 0.04} = 21.2\) — the swap should trade about a point over ATM.
r.tr: Örnek (temsili): ATMF %20, 1 yıl, %100 strike başına −0,2 skew → \(K_{var} \approx 20 \times \sqrt{1 + 3 \times 0,04} = 21,2\) — swap ATM'nin yaklaşık bir puan üstünde işlem görmeli.
x: Both quick formulas lose accuracy as skew steepens; quotes also differ from theory because deep OTM puts are illiquid.
x.tr: İki hızlı formül de skew dikleştikçe doğruluk kaybeder; kotasyonlar ayrıca derin OTM put'lar likit olmadığı için teoriden ayrışır.
also: ben | 2 | 53–54 | ben-02-011
calc: s=20 "ATMF vol %|ATMF vol %"; T=1 "Years|Yıl"; k=-0.2 "Skew slope (per 100% strike)|Skew eğimi (%100 strike başına)"; vn=100000 "Vega notional|Vega nominali" => "Fair strike ≈ (vol pts)|Adil strike ≈ (vol puanı)" K = s*sqrt(1+3*T*k^2) ; "Variance notional|Varyans nominali" = vn/(2*K) ; "Cap on realised variance|Gerçekleşen varyans tavanı" = 2.5*K^2

@ bou-varrep | bou | 16 | 246–255 | bou-16-005,bou-16-011,bou-16-013 | vol | hedge | exact
n: Variance swap replication and the VIX formula
n.tr: Varyans swap replikasyonu ve VIX formülü
f: K_{VIX}^2 = \frac{2e^{rT}}{T}\left[\sum_{K_i \le F}\frac{\Delta K_i}{K_i^2}\text{Put}(K_i) + \sum_{K_i > F}\frac{\Delta K_i}{K_i^2}\text{Call}(K_i)\right] - \frac{1}{T}\left(\frac{F}{K_0} - 1\right)^2, \qquad \text{VIX} = 100\,K_{VIX}
w: Fair variance is a strip of OTM options weighted by \(1/K^2\); the VIX is exactly this computed on S&P 500 options.
w.tr: Adil varyans, \(1/K^2\) ile ağırlıklandırılmış OTM opsiyon dizisidir; VIX tam olarak bu, S&P 500 opsiyonları üzerinde hesaplanmış halidir.
u: Pricing and hedging variance swaps model-free; understanding what a vol index measures (a gamma swap uses \(1/K\) weights instead).
u.tr: Varyans swap'larını modelden bağımsız fiyatlamak ve hedge etmek; bir vol endeksinin neyi ölçtüğünü anlamak (gamma swap bunun yerine \(1/K\) ağırlık kullanır).
i: An option's dollar gamma is highest near its strike; mixing strikes with \(1/K^2\) weights makes total cash gamma flat across spot levels — so the portfolio earns realised variance regardless of where spot goes.
i.tr: Bir opsiyonun dolar gamma'sı strike'ı civarında en yüksektir; strike'ları \(1/K^2\) ağırlıkla karıştırmak toplam nakit gamma'yı spot seviyeleri boyunca düzleştirir — portföy spot nereye giderse gitsin gerçekleşen varyansı kazanır.
h: Take OTM puts below and calls above the forward | Weight each by \(\Delta K/K^2\) | Sum, scale by \(2e^{rT}/T\), subtract the small \(K_0\) correction
h.tr: Forward'ın altında OTM put'ları, üstünde call'ları al | Her birini \(\Delta K/K^2\) ile ağırlıklandır | Topla, \(2e^{rT}/T\) ile ölçekle, küçük \(K_0\) düzeltmesini çıkar
e: Illustrative: on a 25-strike grid, a put at 80 with price 1.0 and \(\Delta K = 5\) contributes \(5/6{,}400 \times 1.0 = 0.00078\) before scaling — low strikes count more per unit of premium.
e.tr: Örnek: 25 strike'lık bir ızgarada, fiyatı 1,0 ve \(\Delta K = 5\) olan 80 put'u ölçeklemeden önce \(5/6.400 \times 1,0 = 0,00078\) katkı yapar — düşük strike'lar prim birimi başına daha çok sayılır.
r: Illustrative: when the VIX spikes while ATM vol barely moves, the formula tells you the wings (deep OTM puts) are being bid.
r.tr: Örnek (temsili): ATM vol zar zor kıpırdarken VIX sıçrıyorsa, formül kanatların (derin OTM put'lar) alıcı bulduğunu söyler.
x: Needs a continuum of strikes; truncation and illiquid wings bias the result.
x.tr: Sürekli bir strike yelpazesi gerektirir; kesme ve likit olmayan kanatlar sonucu saptırır.
also: pfe | 14 | 424–431 | c14-011,c14-012,c14-015,c14-017

@ bou-fra | bou | 17 | 262–263 | bou-17-002 | rates | price | exact
n: FRA settlement
n.tr: FRA ödemesi
f: \text{FRA}(T_{eff}) = N\times\frac{(R_{ref} - R_{fixed})\,d}{1 + R_{ref}\,d}
v: d :: day count fraction (days/365 GBP, /360 EUR, USD) :: gün sayım oranı (GBP için gün/365, EUR ve USD için /360)
v: R_{ref} :: reference rate fixed on the effective date :: başlangıç tarihinde belirlenen referans faiz
w: The netted amount paid at the start of the FRA period, discounted because the period's interest would normally be paid at its end.
w.tr: FRA döneminin başında ödenen netleştirilmiş tutar; dönemin faizi normalde sonunda ödeneceği için iskontolanır.
u: Locking a future borrowing or lending rate; a swap is a strip of FRAs.
u.tr: Gelecekteki bir borçlanma ya da borç verme faizini kilitlemek; swap bir FRA dizisidir.
i: Long the FRA = pay fixed, receive floating: you gain if the reference fixes above the agreed rate.
i.tr: Long FRA = sabit öde, değişken al: referans anlaşılan faizin üstünde belirlenirse kazanırsın.
h: Take the fixing and the contract rate | Multiply the difference by notional and day fraction | Discount by \(1 + R_{ref}d\)
h.tr: Fixing'i ve sözleşme faizini al | Farkı nominal ve gün oranıyla çarp | \(1 + R_{ref}d\) ile iskonto et
e: [book] 3% fixed vs 1-year LIBOR on 10m starting in 2 years; LIBOR fixes at 3.2% → net 20,000 paid by the fixed receiver (ignoring day count and discounting).
e.tr: [book] 2 yıl sonra başlayan 10 milyon üzerinde %3 sabit / 1 yıllık LIBOR; LIBOR %3,2'den belirleniyor → sabit alan 20.000 net öder (gün sayımı ve iskonto yok sayılarak).
r: Illustrative: a company planning a 6-month TRY loan in three months fixes its cost today with a 3×9 FRA on a TRY reference rate (where such contracts trade).
r.tr: Örnek (temsili): üç ay sonra 6 aylık TL kredi planlayan bir şirket, maliyetini bugünden bir TL referans faizi üzerine 3×9 FRA ile sabitler (böyle kontratların işlem gördüğü yerde).
x: LIBOR-based examples are book-era; most markets now reference risk-free rates.
x.tr: LIBOR bazlı örnekler kitap dönemine aittir; çoğu piyasa artık risksiz faizleri referans alıyor.
calc: N=10000000 "Notional|Nominal"; R=3.2 "Reference fixing %|Referans fixing %"; K=3 "Fixed rate %|Sabit faiz %"; d=1 "Day fraction|Gün oranı" => "Settlement at start (to long)|Başta ödeme (long'a)" = N*(R-K)/100*d/(1+R/100*d) ; "Undiscounted|İskontosuz" = N*(R-K)/100*d

@ bou-duration | bou | 17 | 265 | bou-17-005 | rates | greeks | dirty
n: Duration and convexity price change
n.tr: Durasyon ve konveksite ile fiyat değişimi
f: \frac{\Delta P}{P} \approx -D\,\Delta r + \tfrac{1}{2}C\,\Delta r^2
v: D :: duration (years, between 0 and maturity) :: durasyon (yıl, 0 ile vade arasında)
v: C :: convexity :: konveksite
w: The percentage price change of a bond for a rate move: linear duration term plus a convexity correction.
w.tr: Bir tahvilin faiz hareketi karşısındaki yüzde fiyat değişimi: doğrusal durasyon terimi artı konveksite düzeltmesi.
u: Rate risk of bonds and bond books; convexity plays the role of gamma.
u.tr: Tahvillerin ve tahvil kitaplarının faiz riski; konveksite gamma rolünü oynar.
i: Price is a convex function of yield: falls are a bit smaller and rises a bit larger than duration alone says.
i.tr: Fiyat getirinin konveks bir fonksiyonudur: düşüşler durasyonun söylediğinden biraz küçük, yükselişler biraz büyüktür.
h: Get D and C | Multiply duration by the rate change | Add half convexity times the squared change
h.tr: D ve C'yi al | Durasyonu faiz değişimiyle çarp | Yarım konveksite çarpı değişimin karesini ekle
e: [book] 10-year bond with duration 5: rates +1% → price ≈ −5%.
e.tr: [book] Durasyonu 5 olan 10 yıllık tahvil: faiz +%1 → fiyat ≈ −%5.
r: Illustrative: a DİBS portfolio with duration 3 and convexity 15 loses about \(3 \times 2\% - \tfrac12 \times 15 \times 0.02^2 = 5.7\%\) on a 200 bp rise.
r.tr: Örnek (temsili): durasyonu 3, konveksitesi 15 olan bir DİBS portföyü 200 bp yükselişte yaklaşık \(3 \times \%2 - \tfrac12 \times 15 \times 0,02^2 = \%5,7\) kaybeder.
x: A Taylor approximation; large moves and non-parallel curve shifts need full revaluation.
x.tr: Taylor yaklaşımıdır; büyük hareketler ve paralel olmayan eğri kaymaları tam yeniden değerleme ister.
calc: D=5 "Duration|Durasyon"; C=0 "Convexity|Konveksite"; dr=1 "Rate change %|Faiz değişimi %" => "Price change %|Fiyat değişimi %" = 100*(-D*dr/100+0.5*C*(dr/100)^2) ; "Exact, zero-coupon bond with maturity D (continuous yield) %|Tam, vadesi D olan sıfır kuponlu tahvil (sürekli getiri) %" = 100*(exp(-D*dr/100)-1)
cmp: dr ;; -5 ;; 5 ;; 1 ;; 2 ;; Exact reference: a zero-coupon bond whose maturity equals D, continuous compounding; set convexity to 0 to see duration alone | Tam referans: vadesi D'ye eşit sıfır kuponlu tahvil, sürekli bileşik; yalnız durasyonu görmek için konveksiteyi 0 bırak
also: tal | 10 | 183–187 | tal-10-012

@ bou-zcforward | bou | 17 | 267–269 | bou-17-007,bou-17-009,bou-20-002 | rates | conv | exact
n: Zero-coupon bonds, LIBOR, forward rates and caplets
n.tr: Sıfır kuponlu tahviller, LIBOR, forward faizler ve caplet'ler
f: B(t,T) = E\left[e^{-\int_t^T r_s ds}\right], \quad L(t,T) = \frac{1 - B(t,T)}{(T-t)B(t,T)}, \quad F_i(t) = \frac{1}{T_i - T_{i-1}}\left(\frac{B(t,T_{i-1})}{B(t,T_i)} - 1\right), \quad \text{Caplet} = N\alpha\max(L - K, 0)
w: How simple (money-market) rates and forward rates come out of discount factors, and what a caplet pays.
w.tr: Basit (para piyasası) faizlerin ve forward faizlerin iskonto faktörlerinden nasıl çıktığı ve bir caplet'in ne ödediği.
u: Building a curve; pricing FRAs, caps and floors; a cap is a strip of caplets, each a call on the rate.
u.tr: Eğri kurmak; FRA, cap ve floor fiyatlamak; cap, her biri faiz üzerine call olan caplet'lerin dizisidir.
i: Investing 1 until \(T_{i-1}\) and then at the forward rate must equal investing straight to \(T_i\) — that fixes the forward.
i.tr: \(T_{i-1}\)'e kadar 1 yatırıp sonra forward faizden yatırmak, doğrudan \(T_i\)'ye yatırmaya eşit olmalı — bu forward'ı belirler.
h: Get discount factors | Forward = (ratio of discount factors − 1) / period length | Caplet payoff = notional × accrual × max(L − K, 0)
h.tr: İskonto faktörlerini al | Forward = (iskonto faktörleri oranı − 1) / dönem uzunluğu | Caplet ödemesi = nominal × tahakkuk × max(L − K, 0)
e: Illustrative: B(0, 0.5) = 0.98, B(0, 1) = 0.955 → 6×12 forward \(= (0.98/0.955 - 1)/0.5 = 5.24\%\).
e.tr: Örnek: B(0; 0,5) = 0,98, B(0; 1) = 0,955 → 6×12 forward \(= (0,98/0,955 - 1)/0,5 = \%5,24\).
r: Illustrative: a borrower with a floating loan buys a cap struck at 45% on a TRY reference rate; each quarter's caplet pays only if the fixing is above 45%.
r.tr: Örnek (temsili): değişken faizli kredisi olan bir borçlu, TL referans faizi üzerine %45 strike'lı cap alır; her çeyreğin caplet'i yalnızca fixing %45'in üstündeyse öder.
calc: B1=0.98 "DF to T1|T1'e iskonto faktörü"; B2=0.955 "DF to T2|T2'ye iskonto faktörü"; tau=0.5 "Period length (y)|Dönem uzunluğu (yıl)" => "Forward rate %|Forward faiz %" = 100*(B1/B2-1)/tau ; "Simple rate to T1 %|T1'e basit faiz %" = 100*(1-B1)/(tau*B1)

@ bou-black76 | bou | 17 | 268–271 | bou-17-008,bou-17-010,bou-22-007 | rates | price | exact
n: Black-76 for swaptions and caps; SABR smile
n.tr: Swaption ve cap'ler için Black-76; SABR smile'ı
f: \text{Call} = e^{-rt_{set}}\left[fN(d_1) - KN(d_2)\right], \quad d_{1,2} = \frac{\ln(f/K) \pm \tfrac12\sigma_B^2 t_{exp}}{\sigma_B\sqrt{t_{exp}}}, \qquad dF = \alpha F^\beta dW,\ \ d\alpha = \nu\alpha\,dZ
v: f :: forward rate (or forward swap rate) :: forward faiz (ya da forward swap faizi)
v: \sigma_B :: Black (lognormal) vol :: Black (lognormal) vol'ü
v: \alpha, \beta, \nu, \rho :: SABR level, CEV exponent, vol of vol, correlation :: SABR seviye, CEV üssü, vol of vol, korelasyon
w: Options on rates are priced as options on a forward with Black's formula; SABR gives the smile of \(\sigma_B\) across strikes.
w.tr: Faiz opsiyonları Black formülüyle forward üzerine opsiyon olarak fiyatlanır; SABR, \(\sigma_B\)'nin strike'lar boyunca smile'ını verir.
u: Pricing caps, floors and swaptions; the book calls SABR the market standard in rates and FX.
u.tr: Cap, floor ve swaption fiyatlamak; kitap SABR'ı faiz ve FX'te piyasa standardı olarak niteler.
i: No drift term: the forward is the expected value under the right measure, so only its vol matters. β sets the backbone (how ATM vol moves with the forward), ρ the skew, ν the curvature.
i.tr: Drift terimi yok: forward doğru ölçü altında beklenen değerdir, yalnızca vol'ü önemlidir. β omurgayı (ATM vol'ün forward'la nasıl hareket ettiğini), ρ skew'i, ν eğriliği belirler.
h: Get the forward rate and Black vol for the expiry/tenor | Compute d1, d2 | Price, then multiply by the annuity (swaption) or notional × accrual (caplet)
h.tr: Vade/tenor için forward faizi ve Black vol'ü al | d1, d2'yi hesapla | Fiyatla, sonra annuity (swaption) ya da nominal × tahakkuk (caplet) ile çarp
e: Illustrative: forward 4%, strike 4%, Black vol 25%, 1-year expiry, discount 0.96 → \(0.96 \times 4\% \times [N(0.125) - N(-0.125)] = 0.383\%\) of notional per unit accrual.
e.tr: Örnek: forward %4, strike %4, Black vol %25, 1 yıllık vade, iskonto 0,96 → \(0,96 \times \%4 \times [N(0,125) - N(-0,125)] = \%0,383\) (birim tahakkuk başına nominalin).
r: Illustrative: a bank pricing a 2-year cap on its floating-rate loan book needs a vol for each caplet — read from a SABR-fitted cap vol surface.
r.tr: Örnek (temsili): değişken faizli kredi kitabı için 2 yıllık cap fiyatlayan bir banka, her caplet için bir vol'e ihtiyaç duyar — SABR ile uydurulmuş cap vol yüzeyinden okunur.
x: Lognormal Black breaks for very low or negative rates (normal-vol conventions are used then).
x.tr: Lognormal Black çok düşük ya da negatif faizlerde bozulur (o zaman normal vol konvansiyonları kullanılır).
calc: f=4 "Forward rate %|Forward faiz %"; K=4 "Strike %|Strike %"; v=25 "Black vol %|Black vol %"; t=1 "Expiry (y)|Vade (yıl)"; D=0.96 "Discount factor|İskonto faktörü" => "d1|d1" d1 = (ln(f/K)+0.5*(v/100)^2*t)/(v/100*sqrt(t)) ; "Call (payer/caplet) % per unit accrual|Call (payer/caplet), birim tahakkuk başına %" = D*(f*N(d1)-K*N(d1-v/100*sqrt(t))) ; "Put (receiver/floorlet) %|Put (receiver/floorlet) %" = D*(K*N(-(d1-v/100*sqrt(t)))-f*N(-d1))
also: pfe | 8 | 223–224 | c08-025
also: pfe | 21 | 628–630 | c21-024,c21-025

@ bou-commodity | bou | 17 | 275–276 | bou-17-015 | cmdty | fwd | exact
n: Commodity forward: storage cost and convenience yield
n.tr: Emtia forward'ı: depolama maliyeti ve kolaylık getirisi
f: F(T) = S(0)\,e^{(r + s - c)T}
v: s :: storage cost (as a rate) :: depolama maliyeti (oran olarak)
v: c :: convenience yield :: kolaylık getirisi
w: Forward = spot plus financing and storage, minus the premium users pay to have the commodity now.
w.tr: Forward = spot artı finansman ve depolama, eksi kullanıcıların emtiaya şimdi sahip olmak için ödediği prim.
u: Understanding contango (\(r + s > c\)) and backwardation (\(c > r + s\)); judging calendar spreads.
u.tr: Contango'yu (\(r + s > c\)) ve backwardation'ı (\(c > r + s\)) anlamak; takvim spread'lerini değerlendirmek.
i: When physical supply is scarce, holding the barrel today is worth a lot (high c), so far futures trade below spot. It cannot be arbitraged away because you cannot short a commodity you cannot borrow.
i.tr: Fiziksel arz kıtken bugün varil tutmak çok değerlidir (yüksek c), bu yüzden uzak vadeliler spotun altında işlem görür. Ödünç alınamayan bir emtiayı short'layamadığın için arbitrajla kapanmaz.
h: Get spot, rate and storage | Back out the implied convenience yield from the futures curve: \(c = r + s - \ln(F/S)/T\)
h.tr: Spotu, faizi ve depolamayı al | Vadeli eğrisinden ima edilen kolaylık getirisini çıkar: \(c = r + s - \ln(F/S)/T\)
e: Illustrative: spot 80, r 5%, storage 2%, 1-year future 78 → \(c = 7\% - \ln(78/80) = 9.5\%\): backwardation.
e.tr: Örnek: spot 80, r %5, depolama %2, 1 yıllık vadeli 78 → \(c = \%7 - \ln(78/80) = \%9,5\): backwardation.
r: Illustrative: in a supply squeeze, front-month oil trades above the 6-month — the book's explanation is a high convenience yield, not mispricing.
r.tr: Örnek (temsili): arz sıkışmasında ön ay petrol 6 aylığın üstünde işlem görür — kitabın açıklaması fiyatlama hatası değil, yüksek kolaylık getirisidir.
x: The convenience yield is not observed; it is whatever makes the formula fit. Storage and delivery logistics vary by commodity.
x.tr: Kolaylık getirisi gözlemlenmez; formülü tutturan neyse odur. Depolama ve teslimat lojistiği emtiaya göre değişir.
calc: S=80 "Spot|Spot"; r=5 "Rate %|Faiz %"; s=2 "Storage %|Depolama %"; F=78 "Futures price|Vadeli fiyat"; T=1 "Years|Yıl" => "Implied convenience yield %|İma edilen kolaylık getirisi %" = r+s-100*ln(F/S)/T ; "Full-carry forward (c = 0)|Tam taşıma forward'ı (c = 0)" = S*exp((r+s)/100*T)
also: pfe | 3 | 72–74 | c03-046,c03-048,c03-057

@ bou-gk | bou | 18 | 282–284 | bou-18-005,bou-18-006,bou-18-007 | fx | price | exact
n: Garman–Kohlhagen FX option and risk-reversal quotes
n.tr: Garman–Kohlhagen döviz opsiyonu ve risk reversal kotasyonu
f: \text{FX Call} = Se^{-r_fT}N(d_1) - Ke^{-r_dT}N(d_2), \qquad d_1 = \frac{\ln(S/K) + (r_d - r_f + \sigma^2/2)T}{\sigma\sqrt{T}}, \qquad \Delta_{\text{call}} - \Delta_{\text{put}} = e^{-r_fT}
w: Black-Scholes with the foreign rate as the "dividend". FX smiles are often more symmetric than equity skews; a risk reversal quote tells you which side is favoured.
w.tr: Yabancı faizin "temettü" olduğu Black-Scholes. FX smile'ları genelde hisse skew'lerinden daha simetriktir; risk reversal kotasyonu hangi tarafın tercih edildiğini söyler.
u: Pricing FX options; reading 25-delta risk reversals (the call minus put vol spread over ATM).
u.tr: Döviz opsiyonlarını fiyatlamak; 25 delta risk reversal'ları okumak (ATM üzerindeki call eksi put vol farkı).
i: Holding foreign currency earns \(r_f\) just like a stock pays a dividend. A positive RR means calls are dearer: the market fears a jump up in the pair.
i.tr: Yabancı para tutmak, hissenin temettü ödemesi gibi \(r_f\) kazandırır. Pozitif RR call'ların pahalı olduğu anlamına gelir: piyasa çiftte yukarı sıçrama korkusu taşır.
h: Use domestic-per-foreign spot | Plug \(r_d\) and \(r_f\) | For RR quotes "0.2/0.3 EUR calls over" add those spreads to the mid vol on the favoured side
h.tr: Yabancı başına yerli spot kullan | \(r_d\) ve \(r_f\)'yi yerleştir | "0,2/0,3 EUR call'lar üstte" RR kotasyonunda bu farkları tercih edilen taraftaki orta vol'e ekle
e: [book] 1-month 25-delta RR 0.2/0.3, EUR calls favoured, mid 10%: buy the EUR call at 10.2% / sell the EUR put at 10%; or sell the EUR call at 10.3% / buy the EUR put at 10%.
e.tr: [book] 1 aylık 25 delta RR 0,2/0,3, EUR call'lar tercihli, orta %10: EUR call'u %10,2'den al / EUR put'u %10'dan sat; ya da EUR call'u %10,3'ten sat / EUR put'u %10'dan al.
r: Illustrative: USDTRY risk reversals are usually strongly positive (USD calls dear) — the market pays up for protection against a sharp TRY depreciation.
r.tr: Örnek (temsili): USDTRY risk reversal'ları genelde belirgin pozitiftir (USD call'lar pahalı) — piyasa sert bir TL değer kaybına karşı korumaya fazla öder.
also: sot | 5 | 64 | sot-05-002
calc: S=40 "Spot|Spot"; K=42 "Strike|Strike"; rd=40 "Domestic rate %|Yerli faiz %"; rf=4 "Foreign rate %|Yabancı faiz %"; v=15 "Vol %|Vol %"; T=0.25 "Years|Yıl" => "d1|d1" d1 = (ln(S/K)+((rd-rf)/100+(v/100)^2/2)*T)/(v/100*sqrt(T)) ; "FX call|FX call" = S*exp(-rf/100*T)*N(d1)-K*exp(-rd/100*T)*N(d1-v/100*sqrt(T)) ; "FX put|FX put" = K*exp(-rd/100*T)*N(-(d1-v/100*sqrt(T)))-S*exp(-rf/100*T)*N(-d1) ; "Call delta|Call delta" = exp(-rf/100*T)*N(d1)

@ bou-fxcorr | bou | 18 | 287 | bou-18-010 | fx | rv | exact
n: Implied correlation from an FX triangle
n.tr: Döviz üçgeninden implied korelasyon
f: \rho_{12} = \frac{\sigma^2(R_1) + \sigma^2(R_2) - \sigma^2(R_3)}{2\,\sigma(R_1)\,\sigma(R_2)}, \qquad R_3 = R_1/R_2
w: Because a cross rate is the ratio of two rates, three option markets pin down the correlation between the two — no history needed.
w.tr: Çapraz kur iki kurun oranı olduğundan, üç opsiyon piyasası ikisi arasındaki korelasyonu belirler — geçmiş veri gerekmez.
u: Pricing FX baskets, quantos and correlation-dependent structures; turning correlation risk into vega that can be hedged.
u.tr: FX sepetlerini, quanto'ları ve korelasyona bağlı yapıları fiyatlamak; korelasyon riskini hedge edilebilir vega'ya çevirmek.
i: \(\ln R_3 = \ln R_1 - \ln R_2\), so the variance of the cross equals the two variances minus twice their covariance.
i.tr: \(\ln R_3 = \ln R_1 - \ln R_2\); çapraz kurun varyansı iki varyans eksi iki kat kovaryanslarıdır.
h: Take ATM implieds of the three pairs (same expiry) | Plug in | Check the result is between −1 and 1
h.tr: Üç çiftin ATM implied'larını al (aynı vade) | Yerleştir | Sonucun −1 ile 1 arasında olduğunu kontrol et
e: Illustrative: EURUSD 8%, USDJPY 10%, EURJPY 11% → with \(R_1\) = EURUSD and \(R_2\) = JPYUSD: \(\rho = (64 + 100 - 121)/(2 \times 8 \times 10) = 0.27\).
e.tr: Örnek: EURUSD %8, USDJPY %10, EURJPY %11 → \(R_1\) = EURUSD ve \(R_2\) = JPYUSD ile: \(\rho = (64 + 100 - 121)/(2 \times 8 \times 10) = 0,27\).
r: Illustrative: a desk pricing a EUR/USD/TRY basket option backs out the EURUSD–USDTRY correlation from EURTRY vol instead of trusting historical correlation.
r.tr: Örnek (temsili): EUR/USD/TRY sepet opsiyonu fiyatlayan bir masa, tarihsel korelasyona güvenmek yerine EURUSD–USDTRY korelasyonunu EURTRY vol'ünden çıkarır.
x: Watch quote directions: invert a pair if needed so that \(R_3 = R_1/R_2\) holds (the vol of an inverted pair is the same).
x.tr: Kotasyon yönlerine dikkat: \(R_3 = R_1/R_2\) tutsun diye gerekirse bir çifti ters çevir (ters çevrilmiş çiftin vol'ü aynıdır).
calc: s1=8 "Vol R1 %|Vol R1 %"; s2=10 "Vol R2 %|Vol R2 %"; s3=11 "Vol of cross R3 %|Çapraz R3 vol %" => "Implied correlation|Implied korelasyon" = (s1^2+s2^2-s3^2)/(2*s1*s2)
also: tal | 27 | 438–444 | tal-27-001,tal-27-002
also: tal | 29 | 455–457 | tal-29-002
also: tal | 29 | 457–458 | tal-29-003

@ bou-inflation | bou | 18 | 288–291, 301–308 | bou-18-012,bou-18-014,bou-19-011,bou-20-004 | rates | conv | dirty
n: Real rate ≈ nominal − inflation; inflation caplet; inverse floater
n.tr: Reel faiz ≈ nominal − enflasyon; enflasyon caplet'i; ters floater
f: r_{\text{real}} \approx r_{\text{nominal}} - \pi, \qquad \text{Caplet}_i = \max\left[\frac{I(t_i) - I(t_{i-1})}{I(t_{i-1})} - K, 0\right], \qquad \max[0, 5\% - 2L] = 2\max[0, 2.5\% - L]
fx: 1 + r_{\text{real}} = \frac{1 + r_{\text{nominal}}}{1 + \pi}
v: \pi :: inflation over the same period :: aynı dönemdeki enflasyon
v: I(t) :: inflation index (CPI) :: enflasyon endeksi (TÜFE)
v: L :: floating reference rate :: değişken referans faiz
w: Buying power after inflation; an option on the period inflation rate; and how a geared inverse floater is really a set of floorlets.
w.tr: Enflasyon sonrası satın alma gücü; dönem enflasyon oranı üzerine bir opsiyon; ve kaldıraçlı bir ters floater'ın aslında bir floorlet dizisi olduğu.
u: Comparing nominal and inflation-linked bonds; pricing inflation caps; decomposing hybrid notes.
u.tr: Nominal ve enflasyona endeksli tahvilleri karşılaştırmak; enflasyon cap'lerini fiyatlamak; hibrit notları ayrıştırmak.
i: Subtracting inflation is the first-order version of dividing growth factors. Factor 2 out of \(5\% - 2L\) to see a floor at 2.5% with double notional.
i.tr: Enflasyonu çıkarmak, büyüme çarpanlarını bölmenin birinci derece versiyonudur. \(5\% - 2L\)'den 2'yi dışarı alınca çift nominalli %2,5'lik bir floor görünür.
h: Real rate: subtract (or divide factors when rates are high) | Caplet: period inflation from the index, minus strike, floored at 0 | Inverse floater: factor the gearing out to get floorlets
h.tr: Reel faiz: çıkar (faizler yüksekse çarpanları böl) | Caplet: endeksten dönem enflasyonu, eksi strike, 0'la tabanlı | Ters floater: kaldıracı dışarı alıp floorlet'leri bul
e: [book] Nominal 4%, inflation 1.5% → real ≈ 2.5%. Inverse floater \(\max[0, 5\% - 2 \times L]\) = 2 floorlets struck at 2.5%.
e.tr: [book] Nominal %4, enflasyon %1,5 → reel ≈ %2,5. Ters floater \(\max[0, \%5 - 2 \times L]\) = %2,5 strike'lı 2 floorlet.
r: Illustrative: at high inflation the subtraction misleads: nominal 50% and inflation 40% give a real rate of \(1.5/1.4 - 1 = 7.1\%\), not 10% — use the exact form.
r.tr: Örnek (temsili): yüksek enflasyonda çıkarma yanıltır: nominal %50 ve enflasyon %40, %10 değil \(1,5/1,4 - 1 = \%7,1\) reel faiz verir — tam formu kullan.
x: The subtraction is only accurate for low rates and inflation.
x.tr: Çıkarma yalnızca düşük faiz ve enflasyonda doğrudur.
calc: i=50 "Nominal rate %|Nominal faiz %"; p=40 "Inflation %|Enflasyon %" => "Real rate ≈ (subtract) %|Reel faiz ≈ (çıkarma) %" = i-p ; "Real rate exact %|Reel faiz tam %" = 100*((1+i/100)/(1+p/100)-1)
cmp: p ;; 0 ;; 80 ;; 1 ;; 2 ;; Exact = Fisher: (1 + i)/(1 + π) − 1 | Tam = Fisher: (1 + i)/(1 + π) − 1

@ bou-copula | bou | 20 | 313–319 | bou-20-010,bou-20-011,bou-20-012,bou-20-013,bou-20-014,bou-19-007 | multi | price | exact
n: Gaussian copula and the double-digital price
n.tr: Gauss kopulası ve çift dijital fiyatı
f: C(u,v) = \mathcal{N}_2\left(\mathcal{N}^{-1}(u), \mathcal{N}^{-1}(v); \rho\right), \qquad \frac{\text{Price}(S_1 \ge K_1, S_2 \ge K_2)}{B(T)} = C\left(\frac{P_1}{B(T)}, \frac{P_2}{B(T)}\right)
v: P_1, P_2 :: prices of the two single digitals (from call spreads, so skew is included) :: iki tekil dijitalin fiyatları (call spread'lerden, skew dahil)
v: B(T) :: zero-coupon bond price :: sıfır kuponlu tahvil fiyatı
w: A copula joins two market-implied marginal distributions with a chosen dependence; the joint digital's price follows directly.
w.tr: Kopula, piyasadan ima edilen iki marjinal dağılımı seçilen bir bağımlılıkla birleştirir; ortak dijitalin fiyatı doğrudan çıkar.
u: Pricing hybrid double digitals (e.g. equity up and oil up) and correlation products across asset classes.
u.tr: Hibrit çift dijitalleri (ör. hisse yukarı ve petrol yukarı) ve varlık sınıfları arası korelasyon ürünlerini fiyatlamak.
i: Marginals come from each market (including skew); the copula only adds how they move together. The Gaussian copula's one parameter is ρ; it has no tail dependence.
i.tr: Marjinaller her piyasadan gelir (skew dahil); kopula yalnızca birlikte nasıl hareket ettiklerini ekler. Gauss kopulasının tek parametresi ρ'dur; kuyruk bağımlılığı yoktur.
h: Price each single digital | Divide by B(T) for probabilities | Evaluate the bivariate normal at their inverse normals with ρ | Multiply back by B(T) and the payout
h.tr: Her tekil dijitali fiyatla | Olasılıklar için B(T)'ye böl | Ters normallerinde ρ ile iki değişkenli normali hesapla | B(T) ve ödemeyle geri çarp
e: Illustrative: each digital worth 0.5 × B(T) and ρ = 0 → joint probability 0.25; with ρ = 0.5 the Gaussian copula gives 1/3.
e.tr: Örnek: her dijital 0,5 × B(T) değerinde ve ρ = 0 → ortak olasılık 0,25; ρ = 0,5 ile Gauss kopulası 1/3 verir.
r: Illustrative: a note paying 8% if both the S&P 500 and oil end higher — the seller is short correlation, since higher ρ makes the joint event more likely.
r.tr: Örnek (temsili): hem S&P 500 hem petrol yükselişle biterse %8 ödeyen bir not — yüksek ρ ortak olayı olası kıldığından satıcı short korelasyondadır.
x: Gaussian copula understates joint crashes (no tail dependence); simulation uses Box–Muller normals and Cholesky for correlation.
x.tr: Gauss kopulası ortak çöküşleri olduğundan az gösterir (kuyruk bağımlılığı yok); simülasyon Box–Muller normalleri ve korelasyon için Cholesky kullanır.

@ bou-capm | bou | 21 | 321–328 | bou-21-002,bou-21-005,bou-21-006,bou-21-007 | eq | risk | exact
n: CAPM, beta and the capital market line
n.tr: CAPM, beta ve sermaye piyasası doğrusu
f: E[R_i] = R_f + \beta_i(E[R_m] - R_f), \qquad \beta_i = \frac{\sigma_{i,m}}{\sigma_m^2} = \rho_{i,m}\frac{\sigma_i}{\sigma_m}, \qquad SR = \frac{E[R - R_f]}{\sigma}
w: Expected return as a linear function of market risk (beta); mixing the market with cash gives \(\sigma_p = w_m\sigma_m\) (the CML).
w.tr: Beklenen getiri piyasa riskinin (beta) doğrusal bir fonksiyonu olarak; piyasayı nakitle karıştırmak \(\sigma_p = w_m\sigma_m\) verir (SPD).
u: Hedge ratios to an index, cost of equity, performance attribution, Sharpe ratio.
u.tr: Bir endekse hedge oranları, özsermaye maliyeti, performans ayrıştırması, Sharpe oranı.
i: Only market risk is rewarded; diversifiable risk is not. Beta is correlation times relative vol.
i.tr: Yalnızca piyasa riski ödüllendirilir; çeşitlendirilebilir risk ödüllendirilmez. Beta, korelasyon çarpı göreli vol'dür.
h: Estimate β from returns | Expected return = Rf + β × premium | Hedge with β × position value in index
h.tr: Getirilerden β'yı tahmin et | Beklenen getiri = Rf + β × prim | Pozisyon değeri × β kadar endeksle hedge et
e: [book] A stock with beta 1.7 when the S&P returns 20% historically returned \(1.7 \times 20\% = 34\%\).
e.tr: [book] Beta'sı 1,7 olan bir hisse, S&P %20 getirdiğinde tarihsel olarak \(1,7 \times \%20 = \%34\) getirmiştir.
r: Illustrative: correlation 0.8 to XU100, vol 40% vs index 25% → β = 1.28; a 10m position is hedged with about 12.8m of index futures.
r.tr: Örnek (temsili): XU100'e 0,8 korelasyon, vol %40, endeks %25 → β = 1,28; 10 milyonluk pozisyon yaklaşık 12,8 milyon endeks vadelisiyle hedge edilir.
also: sot | 13 | 240–241 | sot-13-020
calc: rho=0.8 "Correlation to market|Piyasayla korelasyon"; si=40 "Stock vol %|Hisse vol %"; sm=25 "Market vol %|Piyasa vol %"; rf=3 "Risk-free %|Risksiz %"; rm=8 "Market return %|Piyasa getirisi %" => "Beta|Beta" b = rho*si/sm ; "CAPM expected return %|CAPM beklenen getiri %" = rf+b*(rm-rf)
also: tal | 6 | 89 | tal-06-002
also: pfe | 22 | 641–642 | c22-007

@ bou-models | bou | 22 | 341–347 | bou-22-001,bou-22-002,bou-22-004,bou-22-005,bou-22-006,bou-22-008,bou-22-009,bou-04-007 | vol | model | exact
n: Model zoo: BS, local vol (Dupire), Heston, Merton jumps, Hull–White
n.tr: Model hayvanat bahçesi: BS, yerel vol (Dupire), Heston, Merton sıçramaları, Hull–White
f: dS = rS\,dt + \sigma(S,t)\,dW, \quad dv = \kappa(\theta - v)dt + \sigma\sqrt{v}\,dZ, \quad \frac{dS}{S} = (\alpha - \lambda k)dt + \sigma dW + dq, \quad dr = (\theta(t) - \kappa r)dt + \sigma dW
v: \sigma(S,t) :: local volatility (Dupire) :: yerel volatilite (Dupire)
v: \kappa, \theta :: speed and level of mean reversion :: ortalamaya dönüş hızı ve seviyesi
v: \lambda, k :: jump intensity and mean jump size :: sıçrama yoğunluğu ve ortalama sıçrama büyüklüğü
w: The main dynamics used to price exotics and hybrids: what each adds to Black-Scholes and which smile feature it explains.
w.tr: Egzotik ve hibritleri fiyatlamak için kullanılan başlıca dinamikler: her birinin Black-Scholes'a ne eklediği ve smile'ın hangi özelliğini açıkladığı.
u: Choosing a model for a payoff: local vol fits today's surface exactly; Heston gives dynamics of vol (forward skew, vol-of-vol); jumps explain short-dated skew; Hull–White fits today's yield curve.
u.tr: Bir ödeme için model seçmek: yerel vol bugünkü yüzeye tam oturur; Heston vol dinamiği verir (forward skew, vol-of-vol); sıçramalar kısa vadeli skew'i açıklar; Hull–White bugünkü getiri eğrisine oturur.
i: Under Heston the variance swap strike is \(\theta + (v_0 - \theta)\frac{1 - e^{-\kappa T}}{\kappa T}\): today's variance decaying toward the long-run level.
i.tr: Heston altında varyans swap strike'ı \(\theta + (v_0 - \theta)\frac{1 - e^{-\kappa T}}{\kappa T}\): bugünkü varyansın uzun dönem seviyesine sönümlenmesi.
h: Match the model to the risk the payoff carries | Calibrate (minimise RMSE between market and model prices, possibly weighted) | Check the hedge instruments are in the calibration set
h.tr: Modeli ödemenin taşıdığı riske eşle | Kalibre et (piyasa ve model fiyatları arasındaki RMSE'yi en aza indir, gerekirse ağırlıklı) | Hedge araçlarının kalibrasyon setinde olduğunu kontrol et
e: Illustrative: Heston with \(v_0 = 0.09\) (30% vol), \(\theta = 0.04\) (20%), κ = 2, T = 1 → fair variance \(0.04 + 0.05 \times 0.432 = 0.0616\) → strike ≈ 24.8.
e.tr: Örnek: Heston, \(v_0 = 0,09\) (%30 vol), \(\theta = 0,04\) (%20), κ = 2, T = 1 → adil varyans \(0,04 + 0,05 \times 0,432 = 0,0616\) → strike ≈ 24,8.
r: Illustrative: a cliquet priced with local vol looks cheap because local vol flattens forward skew — a stochastic-vol model shows the real cost.
r.tr: Örnek (temsili): yerel vol ile fiyatlanan bir cliquet ucuz görünür çünkü yerel vol forward skew'i düzleştirir — stokastik vol modeli gerçek maliyeti gösterir.
calc: v0=0.09 "Initial variance v0|Başlangıç varyansı v0"; th=0.04 "Long-run variance θ|Uzun dönem varyansı θ"; k=2 "Mean reversion κ|Ortalamaya dönüş κ"; T=1 "Years|Yıl" => "Fair variance|Adil varyans" fv = (1-exp(-k*T))/(k*T)*(v0-th)+th ; "Variance swap strike (vol pts)|Varyans swap strike'ı (vol puanı)" = 100*sqrt(fv)
also: pfe | 15 | 467–469 | c15-027,c15-028
