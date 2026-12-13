# Salih N. Neftci — Principles of Financial Engineering, 2nd ed. (2008). Source: the book's own text via the Delta Deck cards in each header.

@ pfe-yieldconv | pfe | 2 | 31–36 | c02-029,c02-032,c02-041 | rates | conv | exact
n: Three yield conventions for the same zero-coupon price
n.tr: Aynı sıfır kupon fiyatı için üç getiri konvansiyonu
f: B = \frac{100}{(1+R)^{\tau}}, \qquad B = \frac{100}{1 + R\,\tau}, \qquad B = 100 - R\,\tau\,100, \qquad B = 100\,e^{-r\tau}, \qquad \tau = \frac{T-t}{365}
v: R :: compounded / money-market / discount yield (each a different number for the same B) :: bileşik / para piyasası / iskonto getirisi (aynı B için her biri farklı sayı)
v: \tau :: year fraction :: yıl kesri
w: One price, several "yields": compounded (bond-equivalent), simple money-market, discount rate and continuous. They are not interchangeable.
w.tr: Tek fiyat, birkaç "getiri": bileşik (tahvil eşdeğeri), basit para piyasası, iskonto oranı ve sürekli. Birbirinin yerine kullanılamazlar.
u: Converting quotes between bills, deposits and bonds; money-market interest = notional × rate × days/360.
u.tr: Bono, mevduat ve tahvil kotasyonları arasında dönüşüm; para piyasası faizi = nominal × faiz × gün/360.
i: Each convention spreads the same discount over time differently; for the same price the discount rate is the lowest number and the compounded yield the highest.
i.tr: Her konvansiyon aynı iskontoyu zamana farklı yayar; aynı fiyat için en düşük sayı iskonto oranı, en yüksek bileşik getiridir.
h: Get the price and days | Solve each formula for R | Always state the convention and day basis with a yield
h.tr: Fiyatı ve günleri al | Her formülü R için çöz | Bir getiriyi her zaman konvansiyonu ve gün bazıyla birlikte söyle
e: [book] Eurodollar deposit 100,000 at 4.789% for 30 days: interest \(100{,}000 \times 0.04789 \times 30/360 = 399.08\).
e.tr: [book] 100.000'lik Eurodolar mevduat, %4,789'dan 30 gün: faiz \(100.000 \times 0,04789 \times 30/360 = 399,08\).
r: Illustrative: a 180-day TRY bill at 95 shows three different "yields" depending on the screen's convention — compare like with like before calling one cheap.
r.tr: Örnek (temsili): 95'ten 180 günlük bir TL bono, ekranın konvansiyonuna göre üç farklı "getiri" gösterir — birini ucuz demeden önce aynı cinsleri karşılaştır.
calc: B=95 "Price (per 100)|Fiyat (100 başına)"; d=180 "Days|Gün" => "Compounded yield %|Bileşik getiri %" = 100*((100/B)^(365/d)-1) ; "Money-market yield %|Para piyasası getirisi %" = 100*(100/B-1)*365/d ; "Discount rate %|İskonto oranı %" = 100*(1-B/100)*365/d ; "Continuous %|Sürekli %" = 100*ln(100/B)*365/d

@ pfe-fwdrate | pfe | 4 | 85–108 | c04-007,c04-010,c04-033,c04-037,c04-039,c04-041,c04-042,c04-044 | rates | fwd | exact
n: Forward rate from two deposits or two discount bonds
n.tr: İki mevduattan ya da iki iskontolu tahvilden forward faiz
f: 1 + F(t_0,t_1,t_2)\,\delta = \frac{B(t_0,t_1)}{B(t_0,t_2)} = \frac{1 + L^2\delta_2}{1 + L^1\delta_1}, \qquad B(t_0,t_n) = \prod_{i}\frac{1}{1 + F_i\delta}
v: \delta, \delta_1, \delta_2 :: ACT/360 fractions of the forward period and of the two deposits :: forward dönemin ve iki mevduatın ACT/360 kesirleri
w: The rate you can lock today for borrowing between \(t_1\) and \(t_2\) — the FRA rate — and how a curve is built by chaining forwards.
w.tr: \(t_1\) ile \(t_2\) arasında borçlanmak için bugün kilitleyebileceğin faiz — FRA faizi — ve forward'ları zincirleyerek eğrinin nasıl kurulduğu.
u: Pricing FRAs, hedging maturity mismatches, building synthetic fixed loans from a strip.
u.tr: FRA fiyatlamak, vade uyumsuzluklarını hedge etmek, bir diziden sentetik sabit kredi kurmak.
i: Borrow long, lend short (or the reverse): the cash flows at \(t_1\) and \(t_2\) are exactly a forward loan. Any other rate is an arbitrage.
i.tr: Uzun borçlan, kısa borç ver (ya da tersi): \(t_1\) ve \(t_2\)'deki nakit akışları tam bir forward kredidir. Başka her faiz arbitrajdır.
h: Compute the two growth factors with their own day fractions | Divide | Subtract 1 and divide by the forward period's fraction
h.tr: İki büyüme çarpanını kendi gün kesirleriyle hesapla | Böl | 1 çıkar ve forward dönemin kesrine böl
e: [book] 3-month 4% (90 days), 6-month 5% (180 days): \(1 + F/4 = 1.025/1.01\) → F ≈ 5.94%. 9-month synthetic from 3.2% (92d), 3×6 3.4%, 6×9 3.7%: growth factor 1.02615.
e.tr: [book] 3 aylık %4 (90 gün), 6 aylık %5 (180 gün): \(1 + F/4 = 1,025/1,01\) → F ≈ %5,94. %3,2 (92g), 3×6 %3,4, 6×9 %3,7'den 9 aylık sentetik: büyüme çarpanı 1,02615.
r: The book's weekly exercise: take two tenors of the TL curve (e.g. TLREF futures or repo/deposit rates) and compute the implied forward between them.
r.tr: Kitabın haftalık egzersizi: TL eğrisinden iki vade al (ör. TLREF vadelileri ya da repo/mevduat faizleri) ve aradaki ima edilen forward'ı hesapla.
calc: L1=4 "Short rate %|Kısa faiz %"; d1=90 "Short days|Kısa gün"; L2=5 "Long rate %|Uzun faiz %"; d2=180 "Long days|Uzun gün"; B=360 "Day basis|Gün bazı" => "Forward rate %|Forward faiz %" = 100*((1+L2/100*d2/B)/(1+L1/100*d1/B)-1)*B/(d2-d1)

@ pfe-edfutures | pfe | 4 | 96–100 | c04-021,c04-022,c04-023,c04-025,c04-029 | rates | hedge | exact
n: Eurodollar (short-rate) futures: price, implied rate, constant DV01
n.tr: Eurodolar (kısa faiz) vadelisi: fiyat, ima edilen faiz, sabit DV01
f: Q = 100(1 - \tilde F), \qquad D = 100(1 - \tilde F\delta) \;\Rightarrow\; \frac{\partial D}{\partial\tilde F} = -100\,\delta = -25\ (\delta = \tfrac14)
w: A short-rate future is linear in the rate: its value per basis point never changes (USD 25 per bp on a USD 1m contract), unlike an FRA.
w.tr: Kısa faiz vadelisi faizde doğrusaldır: baz puan başına değeri hiç değişmez (1 milyon USD kontratta bp başına 25 USD), FRA'nın aksine.
u: Hedging FRAs and swaps with futures; reading the implied forward from the price.
u.tr: FRA ve swap'ları vadelilerle hedge etmek; fiyattan ima edilen forward'ı okumak.
i: An FRA is discounted (\(1/(1+F\delta)\)), the future is not, and the future is marked daily — so the two forward rates differ (the futures rate is slightly higher: convexity).
i.tr: FRA iskontolanır (\(1/(1+F\delta)\)), vadeli iskontolanmaz ve günlük değerlenir — bu yüzden iki forward faiz farklıdır (vadeli faizi biraz daha yüksektir: konveksite).
h: Implied rate = (100 − price)/100 | Number of contracts ≈ FRA notional × (FRA days/90) / 1m, adjusted for discounting and fixing dates
h.tr: İma edilen faiz = (100 − fiyat)/100 | Kontrat sayısı ≈ FRA nominali × (FRA günü/90) / 1 milyon, iskonto ve fixing tarihlerine göre ayarlanarak
e: [book] Bought at 94.67 (5.33%), settles 95.60 (4.40%): "delivery" amounts \(100(1 - 0.0533/4) = 98.67\) vs 98.90 → gain 0.23 per 100, i.e. 93 bp × 25 = USD 2,325 per contract.
e.tr: [book] 94,67'den alındı (%5,33), 95,60'tan kapandı (%4,40): "teslim" tutarları \(100(1 - 0,0533/4) = 98,67\) ve 98,90 → 100 başına 0,23 kazanç, yani 93 bp × 25 = kontrat başına 2.325 USD.
r: Illustrative: a bank that sold a 100m 3×6 FRA buys about 100 short-rate futures (adjusted for day count) and fine-tunes for convexity.
r.tr: Örnek (temsili): 100 milyonluk 3×6 FRA satan bir banka yaklaşık 100 kısa faiz vadelisi alır (gün sayımına göre ayarlanmış) ve konveksite için ince ayar yapar.
calc: Q0=94.67 "Entry price|Giriş fiyatı"; Q1=95.6 "Exit price|Çıkış fiyatı"; N=1000000 "Contract notional|Kontrat nominali"; dl=0.25 "Period fraction|Dönem kesri" => "Implied rate at entry %|Girişte ima edilen faiz %" = 100-Q0 ; "P/L per contract (long)|Kontrat başına K/Z (long)" = (Q1-Q0)/100*N*dl ; "Value per bp|bp başına değer" = N*dl/10000

@ pfe-swaprate | pfe | 5 | 133–137, 377–384, 411–413 | c05-030,c05-033,c05-053,c05-054,c13-006,c13-007,c13-009,c13-013,c13-040 | rates | price | exact
n: Swap rate = weighted average of forwards = par yield
n.tr: Swap faizi = forward'ların ağırlıklı ortalaması = par getiri
f: s_{t_0} = \frac{\sum_{i} B(t_0,t_i)\,F(t_0,t_{i-1})}{\sum_i B(t_0,t_i)} = \frac{1 - B(t_0,t_n)}{\delta\sum_i B(t_0,t_i)}, \qquad \omega_i = \frac{B(t_0,t_i)}{\sum_j B(t_0,t_j)}
w: The fixed rate that makes a swap worth zero: a discount-factor-weighted average of the FRA rates, equivalently the coupon of a par bond on the swap curve.
w.tr: Bir swap'ı sıfır değerli yapan sabit faiz: FRA faizlerinin iskonto faktörüyle ağırlıklandırılmış ortalaması, eşdeğer olarak swap eğrisindeki par tahvilin kuponu.
u: Pricing swaps from FRAs or discount factors; checking that swap, FRA and bond markets agree (given two, the third follows).
u.tr: Swap'ları FRA'lardan ya da iskonto faktörlerinden fiyatlamak; swap, FRA ve tahvil piyasalarının tutarlı olduğunu kontrol etmek (ikisi verilince üçüncüsü çıkar).
i: A payer swap = short a par bond with coupon s + long an FRN worth par on reset dates. So s must be the par coupon.
i.tr: Payer swap = s kuponlu par tahvil short + yenileme tarihlerinde par değerli FRN long. Bu yüzden s par kupon olmalıdır.
h: Build discount factors | s = (1 − last DF) / (δ × sum of DFs) | Or weight each FRA by its DF share
h.tr: İskonto faktörlerini kur | s = (1 − son DF) / (δ × DF'ler toplamı) | Ya da her FRA'yı DF payıyla ağırlıklandır
e: [book] Semiannual FRAs 4.07/4.17/4.34/4.54 (ask), weights 0.341/0.333/0.326 on the last three → \(s^{ask} = 0.341(4.17) + 0.333(4.34) + 0.326(4.54) = 4.34\%\); bid 4.32%.
e.tr: [book] Yarı yıllık FRA'lar 4,07/4,17/4,34/4,54 (satış), son üçe ağırlıklar 0,341/0,333/0,326 → \(s^{ask} = 0,341(4,17) + 0,333(4,34) + 0,326(4,54) = \%4,34\); alış %4,32.
r: Illustrative: from TL zero rates a treasurer computes the fair 2-year fixed rate to compare with a bank's swap quote.
r.tr: Örnek (temsili): TL sıfır faizlerinden bir hazine yöneticisi, bankanın swap kotasyonuyla karşılaştırmak için adil 2 yıllık sabit faizi hesaplar.
calc: B1=0.96 "DF year 1|1. yıl DF"; B2=0.91 "DF year 2|2. yıl DF"; B3=0.87 "DF year 3|3. yıl DF"; dl=1 "Period fraction|Dönem kesri" => "3-year swap / par rate %|3 yıllık swap / par faiz %" = 100*(1-B3)/(dl*(B1+B2+B3)) ; "3-year zero yield %|3 yıllık sıfır getiri %" = 100*(B3^(-1/3)-1)

@ pfe-allin | pfe | 5 | 143–148 | c05-043,c05-044,c05-045 | rates | conv | exact
n: All-in cost of an issue and annual ↔ semiannual conversion
n.tr: İhracın toplam maliyeti ve yıllık ↔ yarı yıllık dönüşüm
f: \text{Net proceeds} = N(\text{price} - \text{fees}) - \text{expenses}, \quad \text{Net proceeds} = \sum\frac{CF_i}{(1+y)^i}, \qquad 1 + r_{\text{annual}} = \left(1 + \frac{r_{\text{semi}}}{2}\right)^2
w: The true cost of borrowing includes reoffer price, fees and expenses (IRR of the net cash flows); rates quoted with different frequencies must be converted before comparing.
w.tr: Borçlanmanın gerçek maliyeti yeniden satış fiyatını, ücretleri ve masrafları içerir (net nakit akışlarının iç verim oranı); farklı sıklıkla kote edilen faizler karşılaştırılmadan önce dönüştürülmelidir.
u: Comparing funding options; swapping a fixed issue to floating and finding the resulting spread over Libor.
u.tr: Fonlama seçeneklerini karşılaştırmak; sabit bir ihracı değişkene swap'layıp Libor üzerine çıkan spread'i bulmak.
i: You pay coupons on the full face but receive less than face; the IRR captures that. A semiannual 3.341% earns more than 3.341% a year because of compounding.
i.tr: Kuponları tam nominal üzerinden ödersin ama nominalden az alırsın; iç verim bunu yakalar. Yarı yıllık %3,341 bileşik etkisiyle yılda %3,341'den fazla kazandırır.
h: Net proceeds = face × (reoffer − fee) − expenses | Solve for the IRR | Convert swap rates to the bond's compounding before netting
h.tr: Net gelir = nominal × (yeniden satış − ücret) − masraf | İç verimi çöz | Netleştirmeden önce swap faizlerini tahvilin bileşik sıklığına çevir
e: [book] Shinhan: 200m, reoffer 99.659, fee 20 bp, expenses 75,000 → net 198,843,000. Swap 3.341% semiannual → \((1 + 0.03341/2)^2 - 1 = 3.369\%\) annual → 6,738,000 vs coupon 8m: shortfall 1,262,000.
e.tr: [book] Shinhan: 200 milyon, yeniden satış 99,659, ücret 20 bp, masraf 75.000 → net 198.843.000. Swap yarı yıllık %3,341 → \((1 + 0,03341/2)^2 - 1 = \%3,369\) yıllık → 6.738.000, kupon 8 milyon: açık 1.262.000.
r: Illustrative: a Turkish corporate comparing a Eurobond with a syndicated loan converts both to all-in annual cost before deciding.
r.tr: Örnek (temsili): Eurobond ile sendikasyon kredisini karşılaştıran bir Türk şirketi, karar vermeden önce ikisini de toplam yıllık maliyete çevirir.
calc: N=200000000 "Face|Nominal"; P=99.659 "Reoffer %|Yeniden satış %"; f=0.2 "Fee %|Ücret %"; X=75000 "Expenses|Masraf"; s=3.341 "Semiannual rate %|Yarı yıllık faiz %" => "Net proceeds|Net gelir" = N*(P-f)/100-X ; "Annual equivalent of semiannual rate %|Yarı yıllık faizin yıllık eşdeğeri %" = 100*((1+s/200)^2-1)

@ pfe-pv01 | pfe | 5 | 150–151 | c05-051 | rates | greeks | exact
n: PV01 and DV01
n.tr: PV01 ve DV01
f: PV01 = \sum_{i=1}^{n}\frac{0.01\,\delta}{\prod_{j=1}^{i}(1 + L_{t_j}\delta)}, \qquad DV01 = m\times\text{(dirty price)}\times 0.01
v: m :: modified duration :: modifiye durasyon
w: The money value of a one-basis-point move: PV01 is an annuity of 1 bp on the swap curve; DV01 uses the bond's modified duration.
w.tr: Bir baz puanlık hareketin para değeri: PV01 swap eğrisinde 1 bp'lik bir annuitedir; DV01 tahvilin modifiye durasyonunu kullanır.
u: Sizing swap and bond hedges; comparing rate risk across instruments.
u.tr: Swap ve tahvil hedge'lerini boyutlandırmak; enstrümanlar arası faiz riskini karşılaştırmak.
i: A swap's sensitivity to its fixed rate is the PV of all the fixed-leg accrual fractions — the annuity.
i.tr: Bir swap'ın sabit faizine duyarlılığı, tüm sabit bacak tahakkuk kesirlerinin BD'sidir — annuite.
h: Sum discounted accrual fractions (× notional × 0.0001) | For bonds: modified duration × dirty price × 0.0001 per unit
h.tr: İskontolu tahakkuk kesirlerini topla (× nominal × 0,0001) | Tahviller için: modifiye durasyon × kirli fiyat × birim başına 0,0001
e: Illustrative: 3-year annual swap, DFs 0.96, 0.91, 0.87 → annuity 2.74 → PV01 on 10m = \(2.74 \times 10\text{m} \times 0.0001 = 2{,}740\) per bp.
e.tr: Örnek: 3 yıllık yıllık swap, DF'ler 0,96, 0,91, 0,87 → annuite 2,74 → 10 milyonda PV01 = \(2,74 \times 10\text{m} \times 0,0001 = 2.740\) bp başına.
r: Illustrative: a desk with +50k PV01 in 2-year TL swaps offsets it with bond futures sized by their DV01.
r.tr: Örnek (temsili): 2 yıllık TL swap'larında +50 bin PV01 taşıyan bir masa, bunu DV01'lerine göre boyutlandırılmış tahvil vadelileriyle dengeler.
calc: B1=0.96 "DF 1|DF 1"; B2=0.91 "DF 2|DF 2"; B3=0.87 "DF 3|DF 3"; dl=1 "Accrual fraction|Tahakkuk kesri"; N=10000000 "Notional|Nominal" => "PV01 per bp|bp başına PV01" = (B1+B2+B3)*dl*N*0.0001

@ pfe-repo | pfe | 6 | 160–174 | c06-011,c06-024,c06-027,c06-033,c06-034 | rates | fwd | exact
n: Repo cash flows, haircut and implied repo rate
n.tr: Repo nakit akışları, haircut ve ima edilen repo faizi
f: \text{End amount} = \text{Cash}\left(1 + R\frac{d}{360}\right), \qquad \text{Cash} = \text{Collateral value}\times(1 - h), \qquad R_{\text{implied}} = \left[\frac{P_{\text{fwd}}}{B(t_0, T+30)} - 1\right]\frac{360}{30}
v: h :: haircut :: haircut (teminat indirimi)
v: P_{\text{fwd}} :: forward (or futures-implied) price of the bond :: tahvilin forward (ya da vadeliden çıkan) fiyatı
w: A repo is a collateralised loan; a forward bond purchase = buy the bond today + repo it out, so the forward price implies a repo rate.
w.tr: Repo teminatlı bir kredidir; forward tahvil alımı = bugün tahvili al + repo ile ver; bu yüzden forward fiyat bir repo faizi ima eder.
u: Funding bond positions; cash-and-carry against futures; spotting "special" bonds (low repo → richer futures).
u.tr: Tahvil pozisyonlarını fonlamak; vadeliye karşı cash-and-carry; "special" tahvilleri fark etmek (düşük repo → pahalı vadeli).
i: Owning a bond via repo costs the repo rate and earns the bond's coupon accrual; the forward price is spot grown at that net carry.
i.tr: Repo ile tahvil sahibi olmak repo faizine mal olur ve tahvilin kupon tahakkukunu kazandırır; forward fiyat bu net carry ile büyütülmüş spottur.
h: Collateral value = dirty price × nominal | Cash lent = collateral × (1 − haircut) | Interest = cash × rate × days/360
h.tr: Teminat değeri = kirli fiyat × nominal | Verilen nakit = teminat × (1 − haircut) | Faiz = nakit × faiz × gün/360
e: [book] 10m T-bill at 2% discount, 90 days → price 9.95m; 5% haircut → cash 9,452,500; repo 2.5% for 7 days → interest ≈ 4,595.
e.tr: [book] %2 iskontoyla 10 milyonluk T-bill, 90 gün → fiyat 9,95 milyon; %5 haircut → nakit 9.452.500; 7 gün %2,5 repo → faiz ≈ 4.595.
r: The book's weekly exercise: buy a DİBS, fund it in TL repo, and swap it — the repo-funded asset swap.
r.tr: Kitabın haftalık egzersizi: bir DİBS al, TL repoda fonla ve swap'la — repo fonlamalı asset swap.
calc: C=9950000 "Collateral value|Teminat değeri"; h=5 "Haircut %|Haircut %"; R=2.5 "Repo rate %|Repo faizi %"; d=7 "Days|Gün" => "Cash received|Alınan nakit" c = C*(1-h/100) ; "Interest|Faiz" = c*R/100*d/360 ; "Repayment|Geri ödeme" = c*(1+R/100*d/360)

@ pfe-immunize | pfe | 7 | 183–186 | c07-008,c07-009,c07-010 | rates | hedge | exact
n: Immunisation: matching value and duration with two bonds
n.tr: Bağışıklama: iki tahville değer ve durasyon eşleme
f: \theta_1 B_1 + \theta_2 B_2 = B_{\text{target}}, \qquad \theta_1\frac{\partial B_1}{\partial y} + \theta_2\frac{\partial B_2}{\partial y} = \frac{\partial B_{\text{target}}}{\partial y}
w: Two equations, two unknowns: hold amounts of two bonds so the package has the same value and the same rate sensitivity as the target.
w.tr: İki denklem, iki bilinmeyen: paket hedefle aynı değer ve aynı faiz duyarlılığına sahip olsun diye iki tahvilden tutulacak miktarlar.
u: Funding or hedging a bond with others; an "ad hoc" synthetic.
u.tr: Bir tahvili başkalarıyla fonlamak ya da hedge etmek; "ad hoc" bir sentetik.
i: First-order match only: works for small parallel shifts, so it is an approximate synthetic — curvature and non-parallel moves leak.
i.tr: Yalnızca birinci derece eşleme: küçük paralel kaymalarda çalışır, yaklaşık bir sentetiktir — eğrilik ve paralel olmayan hareketler sızar.
h: Compute prices and derivatives | Solve the 2×2 system | Rebalance as rates move
h.tr: Fiyatları ve türevleri hesapla | 2×2 sistemi çöz | Faizler hareket ettikçe yeniden dengele
e: [book] Flat 8%: fund the 2-year (85.73, slope −158.77) with the 3-year (79.38, −220.51) and 6-month (96.23, −44.55): \(\theta_1 \approx 0.65\), \(\theta_2 \approx 0.36\).
e.tr: [book] Düz %8: 2 yıllığı (85,73, eğim −158,77), 3 yıllık (79,38, −220,51) ve 6 aylık (96,23, −44,55) ile fonla: \(\theta_1 \approx 0,65\), \(\theta_2 \approx 0,36\).
r: Illustrative: a pension fund matching a liability with a barbell of short and long bonds — duration-matched but exposed to curve twists.
r.tr: Örnek (temsili): bir yükümlülüğü kısa ve uzun tahvillerden oluşan bir halterle eşleyen emeklilik fonu — durasyonu eşli ama eğri bükülmelerine açık.
calc: B1=79.38 "Bond 1 price|Tahvil 1 fiyatı"; D1=-220.51 "Bond 1 dB/dy|Tahvil 1 dB/dy"; B2=96.23 "Bond 2 price|Tahvil 2 fiyatı"; D2=-44.55 "Bond 2 dB/dy|Tahvil 2 dB/dy"; T=85.73 "Target price|Hedef fiyat"; DT=-158.77 "Target dB/dy|Hedef dB/dy" => "θ1|θ1" = (T*D2-DT*B2)/(B1*D2-D1*B2) ; "θ2|θ2" = (B1*DT-D1*T)/(B1*D2-D1*B2)

@ pfe-chooser | pfe | 8 | 224–225 | c08-026 | multi | price | exact
n: Chooser option = call + shorter put
n.tr: Seçici (chooser) opsiyon = call + daha kısa put
f: Ch(T_0) = \max[C, P] = C(S_{T_0}, T_0) + \max\left[Ke^{-r(T-T_0)} - S_{T_0}, 0\right]
w: The right to decide at \(T_0\) whether you hold a call or a put is a call to T plus a put to \(T_0\) struck at the discounted strike.
w.tr: \(T_0\)'da call mu put mu tutacağına karar verme hakkı, T'ye bir call artı \(T_0\)'a iskontolu strike'lı bir put'tur.
u: Pricing choosers with vanilla formulas; event trades where you expect a big move but not its direction.
u.tr: Chooser'ları vanilla formüllerle fiyatlamak; büyük hareket beklenip yönü bilinmeyen olay işlemleri.
i: Put–call parity at \(T_0\): P = C − (S − discounted K). Choosing the max adds a put on the forward gap.
i.tr: \(T_0\)'da put–call paritesi: P = C − (S − iskontolu K). Maksimumu seçmek forward farkı üzerine bir put ekler.
h: Price a call (K, T) | Price a put (strike \(Ke^{-r(T-T_0)}\), expiry \(T_0\)) | Add
h.tr: Bir call (K, T) fiyatla | Bir put (strike \(Ke^{-r(T-T_0)}\), vade \(T_0\)) fiyatla | Topla
e: Illustrative: S = K = 100, r = 0, σ = 20%, T = 1, choose at 0.5 → call 7.97 + 6-month ATM put 5.64 = 13.61, less than a 1-year straddle (15.93).
e.tr: Örnek: S = K = 100, r = 0, σ = %20, T = 1, 0,5'te seç → call 7,97 + 6 aylık ATM put 5,64 = 13,61; 1 yıllık straddle'dan (15,93) ucuz.
r: Illustrative: ahead of an election a client wants exposure to a large index move either way but only decides direction after results — a chooser fits.
r.tr: Örnek (temsili): bir seçim öncesi müşteri endekste her iki yönde büyük harekete pozisyon istiyor ama yönü ancak sonuçtan sonra seçecek — chooser uyar.
calc: S=100 "Spot|Spot"; K=100 "Strike|Strike"; r=0 "Rate %|Faiz %"; v=20 "Vol %|Vol %"; T=1 "Expiry (y)|Vade (yıl)"; T0=0.5 "Choice date (y)|Seçim tarihi (yıl)" => "Call (K, T)|Call (K, T)" c = S*N((ln(S/K)+(r/100+(v/100)^2/2)*T)/(v/100*sqrt(T)))-K*exp(-r/100*T)*N((ln(S/K)+(r/100-(v/100)^2/2)*T)/(v/100*sqrt(T))) ; "Put (K e^{-r(T−T0)}, T0)|Put (K e^{-r(T−T0)}, T0)" p = K*exp(-r/100*T)*N(-(ln(S/(K*exp(-r/100*(T-T0))))+(r/100-(v/100)^2/2)*T0)/(v/100*sqrt(T0)))-S*N(-(ln(S/(K*exp(-r/100*(T-T0))))+(r/100+(v/100)^2/2)*T0)/(v/100*sqrt(T0))) ; "Chooser|Chooser" = c+p
also: nefm | 15 | 366–367 | nefm-15-009

@ pfe-doc | pfe | 8 | 225–226, 302–305, 471–473 | c08-027,c10-025,c10-026,c15-033,c15-035 | multi | price | exact
n: Down-and-out call: vanilla minus the knock-out discount
n.tr: Down-and-out call: vanilla eksi knock-out indirimi
f: C^{DO} = C - J, \quad J = S\left(\tfrac{H}{S}\right)^{\frac{2(r - \sigma^2/2)}{\sigma^2} + 2}N(c_1) - Ke^{-r\tau}\left(\tfrac{H}{S}\right)^{\frac{2(r - \sigma^2/2)}{\sigma^2}}N(c_2), \quad c_{1,2} = \frac{\ln\frac{H^2}{SK} + (r \pm \frac12\sigma^2)\tau}{\sigma\sqrt{\tau}}
v: H :: knock-out barrier below spot (H ≤ K) :: spotun altındaki knock-out bariyeri (H ≤ K)
w: Closed-form price of a continuously monitored down-and-out call; the down-and-in is J itself (vanilla = in + out).
w.tr: Sürekli izlenen bir down-and-out call'un kapalı form fiyatı; down-and-in J'nin kendisidir (vanilla = in + out).
u: Pricing barrier options and checking a pricer; showing why the knock-in gets cheaper as spot moves away above the barrier.
u.tr: Bariyer opsiyonlarını fiyatlamak ve bir pricer'ı kontrol etmek; spot bariyerin üstünde uzaklaştıkça knock-in'in neden ucuzladığını göstermek.
i: J is the value of the paths that touch H: by reflection, it is a call on the "mirror" spot \(H^2/S\), scaled by a power of \(H/S\).
i.tr: J, H'ye dokunan yolların değeridir: yansımayla, \(H/S\)'nin bir kuvvetiyle ölçeklenmiş "ayna" spot \(H^2/S\) üzerine bir call'dur.
h: Price the vanilla | Compute J with the reflected terms | DO = vanilla − J; DI = J
h.tr: Vanillayı fiyatla | Yansıyan terimlerle J'yi hesapla | DO = vanilla − J; DI = J
e: Illustrative: S = K = 100, H = 90, r = 0, σ = 20%, T = 1 → vanilla 7.97, J ≈ 1.50, DO ≈ 6.47.
e.tr: Örnek: S = K = 100, H = 90, r = 0, σ = %20, T = 1 → vanilla 7,97, J ≈ 1,50, DO ≈ 6,47.
r: Illustrative: an investor who is sure the index will not fall 10% buys a down-and-out call for a small discount to the vanilla — the discount is the price of that conviction.
r.tr: Örnek (temsili): endeksin %10 düşmeyeceğinden emin olan yatırımcı vanillaya göre küçük bir indirimle down-and-out call alır — indirim o inancın fiyatıdır.
x: With a smile no single σ may fix this formula (the book's point in Chapter 15); discrete monitoring needs a barrier shift.
x.tr: Smile varken tek bir σ bu formülü düzeltmeyebilir (kitabın 15. bölümdeki noktası); kesikli izleme bariyer kaydırması gerektirir.
also: bou | 10 | 151–153 | bou-10-006,bou-10-007
calc: S=100 "Spot|Spot"; K=100 "Strike|Strike"; H=90 "Barrier (≤ K)|Bariyer (≤ K)"; r=0 "Rate %|Faiz %"; v=20 "Vol %|Vol %"; T=1 "Years|Yıl" => "Vanilla call|Vanilla call" c = S*N((ln(S/K)+(r/100+(v/100)^2/2)*T)/(v/100*sqrt(T)))-K*exp(-r/100*T)*N((ln(S/K)+(r/100-(v/100)^2/2)*T)/(v/100*sqrt(T))) ; "J (= down-and-in)|J (= down-and-in)" j = S*(H/S)^(2*(r/100-(v/100)^2/2)/(v/100)^2+2)*N((ln(H^2/(S*K))+(r/100+(v/100)^2/2)*T)/(v/100*sqrt(T)))-K*exp(-r/100*T)*(H/S)^(2*(r/100-(v/100)^2/2)/(v/100)^2)*N((ln(H^2/(S*K))+(r/100-(v/100)^2/2)*T)/(v/100*sqrt(T))) ; "Down-and-out call|Down-and-out call" = c-j

@ pfe-vasicek | pfe | 9 | 258–261 | c09-008,c09-009,c09-011,c09-012,c09-013 | rates | model | exact
n: Vasicek and CIR zero-coupon bond prices
n.tr: Vasicek ve CIR sıfır kuponlu tahvil fiyatları
f: B(t,T) = A(t,T)\,e^{-C(t,T)r_t}, \quad C = \frac{1 - e^{-\alpha(T-t)}}{\alpha}, \quad A = \exp\left[\frac{(C - (T-t))(\alpha^2\kappa - \frac12\sigma^2)}{\alpha^2} - \frac{\sigma^2C^2}{4\alpha}\right]
v: \alpha, \kappa :: speed and level of mean reversion (risk-adjusted) :: ortalamaya dönüş hızı ve seviyesi (risk ayarlı)
v: \sigma :: absolute vol of the short rate (Vasicek); CIR uses \(\sigma\sqrt{r}\) :: kısa faizin mutlak vol'ü (Vasicek); CIR \(\sigma\sqrt{r}\) kullanır
w: Closed-form discount factors when the short rate mean-reverts — a whole yield curve from three parameters and today's short rate.
w.tr: Kısa faiz ortalamaya döndüğünde kapalı form iskonto faktörleri — üç parametre ve bugünkü kısa faizden tüm getiri eğrisi.
u: Understanding curve shapes (upward, flat, inverted depending on r vs κ); pricing bond options in a one-factor model.
u.tr: Eğri şekillerini anlamak (r ile κ'ya göre yukarı, düz, ters); tek faktörlü modelde tahvil opsiyonu fiyatlamak.
i: The bond PDE is the option PDE with r as the underlying; \(B = E[e^{-\int r}]\). Vol enters through convexity (the \(\sigma^2\) terms lower long yields).
i.tr: Tahvil kısmi diferansiyel denklemi, dayanağın r olduğu opsiyon denklemidir; \(B = E[e^{-\int r}]\). Vol konveksite yoluyla girer (\(\sigma^2\) terimleri uzun getirileri düşürür).
h: Set α, κ, σ (risk-adjusted) and today's r | Compute C and A for each maturity | Yield = −ln B / T
h.tr: α, κ, σ'yı (risk ayarlı) ve bugünkü r'yi belirle | Her vade için C ve A'yı hesapla | Getiri = −ln B / T
e: Illustrative: α = 0.25, κ = 5%, σ = 1.5%, r = 15%, T = 10 → yield ≈ 8.6%: a short rate far above κ gives a downward-sloping curve.
e.tr: Örnek: α = 0,25, κ = %5, σ = %1,5, r = %15, T = 10 → getiri ≈ %8,6: κ'nın çok üstündeki kısa faiz aşağı eğimli bir eğri verir.
r: Illustrative: with TRY policy rates far above a plausible long-run level, a mean-reverting model naturally produces an inverted TL curve.
r.tr: Örnek (temsili): TL politika faizi makul uzun dönem seviyesinin çok üstündeyken ortalamaya dönen bir model doğal olarak ters bir TL eğrisi üretir.
x: Vasicek allows negative rates; CIR does not. Parameters are under the risk-adjusted measure and may differ greatly from real-world dynamics.
x.tr: Vasicek negatif faize izin verir; CIR vermez. Parametreler risk ayarlı ölçü altındadır ve gerçek dünya dinamiklerinden çok farklı olabilir.
calc: a=0.25 "α|α"; k=5 "κ %|κ %"; s=1.5 "σ % (absolute)|σ % (mutlak)"; r=15 "Short rate %|Kısa faiz %"; T=10 "Maturity (y)|Vade (yıl)" => "C(T)|C(T)" C = (1-exp(-a*T))/a ; "Bond price|Tahvil fiyatı" B = exp((C-T)*(a^2*k/100-0.5*(s/100)^2)/a^2-(s/100)^2*C^2/(4*a))*exp(-C*r/100) ; "Continuously compounded yield %|Sürekli bileşik getiri %" = -100*ln(B)/T
also: nefm | 20 | 460–465 | nefm-20-004,nefm-20-005

@ pfe-quanto | pfe | 9 | 269–271, 363–369 | c09-025,c09-026,c09-027,c12-024,c12-025,c12-027,c12-029 | fx | price | exact
n: Quanto forward and quanto call
n.tr: Quanto forward ve quanto call
f: F_{t_0} \cong \left[1 + (r^* - \rho\sigma_x\sigma_s)(T - t_0)\right]S^*_{t_0}, \qquad C = x_t\left[S^*e^{(r^* - r - \rho\sigma_x\sigma_s)\tau}N(b_1) - K^*e^{-r\tau}N(b_2)\right]
v: S^* :: foreign asset price in foreign currency :: yabancı varlığın yabancı para fiyatı
v: x_t :: fixed conversion rate :: sabit çevrim kuru
v: \rho :: correlation between the FX rate and the foreign asset :: kur ile yabancı varlık arasındaki korelasyon
w: Under the domestic measure the foreign stock drifts at \(r^* - \rho\sigma_x\sigma_s\); the quanto forward and call follow by plugging that drift into the usual formulas.
w.tr: Yerli ölçü altında yabancı hisse \(r^* - \rho\sigma_x\sigma_s\) ile drift eder; quanto forward ve call bu drift'i olağan formüllere koyarak çıkar.
u: Giving a domestic investor foreign equity exposure without FX risk; pricing quanto notes.
u.tr: Yerli yatırımcıya kur riski olmadan yabancı hisse pozisyonu vermek; quanto notları fiyatlamak.
i: The covariance between the stock and the currency shifts the expected value when you measure the payoff at a fixed rate: \(E[S^*] = (E[S^*x] - \text{Cov})/E[x]\).
i.tr: Ödemeyi sabit kurdan ölçtüğünde hisse ile kur arasındaki kovaryans beklenen değeri kaydırır: \(E[S^*] = (E[S^*x] - \text{Kov})/E[x]\).
h: Estimate ρ, σ_x, σ_s | Adjust the foreign carry by \(-\rho\sigma_x\sigma_s\) | Price with Black-Scholes using the domestic discount rate
h.tr: ρ, σ_x, σ_s'yi tahmin et | Yabancı carry'yi \(-\rho\sigma_x\sigma_s\) kadar düzelt | Yerli iskonto faiziyle Black-Scholes ile fiyatla
e: [book] Three-state example (S* 100 → 115/100/90; FX 0.98 → 1.05/0.98/0.90; r 5%, r* 3%): quanto forward \(1.05 \times 96.41 = 101.23\).
e.tr: [book] Üç durumlu örnek (S* 100 → 115/100/90; kur 0,98 → 1,05/0,98/0,90; r %5, r* %3): quanto forward \(1,05 \times 96,41 = 101,23\).
r: Illustrative: a TRY investor wants S&P 500 upside paid in TRY at a fixed rate; the quanto adjustment (sign of ρ between USDTRY and the index) changes the price materially.
r.tr: Örnek (temsili): TL yatırımcısı S&P 500 yükselişini sabit kurdan TL olarak almak istiyor; quanto düzeltmesi (USDTRY ile endeks arasındaki ρ'nun işareti) fiyatı önemli ölçüde değiştirir.
also: ben | 5 | 150–151 | ben-05-011
also: bou | 7 | 116–117 | bou-07-008
calc: S=100 "Foreign asset|Yabancı varlık"; rs=3 "Foreign rate %|Yabancı faiz %"; rho=0.3 "Correlation|Korelasyon"; sx=10 "FX vol %|Kur vol %"; ss=20 "Asset vol %|Varlık vol %"; T=1 "Years|Yıl" => "Quanto forward (simple)|Quanto forward (basit)" = (1+(rs/100-rho*sx/100*ss/100)*T)*S ; "Plain forward (simple)|Düz forward (basit)" = (1+rs/100*T)*S

@ pfe-stateprices | pfe | 11 | 315–343 | c11-007,c11-012,c11-013,c11-014,c11-015,c11-017,c11-019,c11-022 | quant | price | exact
n: State prices and risk-neutral probabilities
n.tr: Durum fiyatları ve risk-nötr olasılıklar
f: S_{t_0} = \sum_i z^i Q_i, \qquad \sum_i Q_i = \frac{1}{1+r}, \qquad \tilde p_i = (1+r)Q_i, \qquad S_{t_0} = \frac{1}{1+r}E^{\tilde P}[S_T]
v: Q_i :: price today of 1 paid only in state i :: yalnızca i durumunda 1 ödeyen varlığın bugünkü fiyatı
v: z^i :: payoff of the asset in state i :: varlığın i durumundaki ödemesi
w: Every price is a sum of payoffs times state prices; normalised state prices behave like probabilities (risk-neutral), under which every asset earns the risk-free rate.
w.tr: Her fiyat, ödemelerin durum fiyatlarıyla çarpımlarının toplamıdır; normalize edilmiş durum fiyatları olasılık gibi davranır (risk-nötr) ve bu ölçü altında her varlık risksiz faizi kazanır.
u: Pricing any payoff from traded prices; the foundation for trees, Monte Carlo and changes of measure (T-forward, swap measure).
u.tr: İşlem gören fiyatlardan herhangi bir ödemeyi fiyatlamak; ağaçların, Monte Carlo'nun ve ölçü değişimlerinin (T-forward, swap ölçüsü) temeli.
i: No arbitrage ⇔ positive state prices exist. Risk-neutral probabilities absorb the risk premium, so they price but cannot forecast.
i.tr: Arbitraj yok ⇔ pozitif durum fiyatları vardır. Risk-nötr olasılıklar risk primini içine alır; fiyatlarlar ama tahmin edemezler.
h: Solve the payoff matrix for Q from traded assets | Price new payoffs as Σ z·Q | Probabilities = (1+r)Q
h.tr: İşlem gören varlıklardan ödeme matrisini Q için çöz | Yeni ödemeleri Σ z·Q olarak fiyatla | Olasılıklar = (1+r)Q
e: [book] r = 5%: Q = (0.1, 0.3, 0.07, 0.482) → \(\tilde p = 1.05Q = (0.105, 0.315, 0.0735, 0.5065)\). Payoffs 10, 1, 14, 16 at prices 0.3, 0.2, 0.4, 0.07 → \(3 + 0.2 + 5.6 + 1.12 = 9.92\).
e.tr: [book] r = %5: Q = (0,1, 0,3, 0,07, 0,482) → \(\tilde p = 1,05Q = (0,105, 0,315, 0,0735, 0,5065)\). 10, 1, 14, 16 ödemeleri 0,3, 0,2, 0,4, 0,07 fiyatlarla → \(3 + 0,2 + 5,6 + 1,12 = 9,92\).
r: Illustrative: from a strip of index option prices a desk extracts state prices (butterflies) and prices a bespoke payoff off them.
r.tr: Örnek (temsili): bir endeks opsiyon fiyat dizisinden masa durum fiyatlarını (kelebekler) çıkarır ve özel bir ödemeyi onlardan fiyatlar.
calc: z1=10 "Payoff state 1|1. durum ödemesi"; z2=1 "Payoff state 2|2. durum ödemesi"; z3=14 "Payoff state 3|3. durum ödemesi"; z4=16 "Payoff state 4|4. durum ödemesi"; q1=0.3 "Q1|Q1"; q2=0.2 "Q2|Q2"; q3=0.4 "Q3|Q3"; q4=0.07 "Q4|Q4" => "Price|Fiyat" = z1*q1+z2*q2+z3*q3+z4*q4 ; "Implied one-period rate %|İma edilen tek dönem faiz %" = 100*(1/(q1+q2+q3+q4)-1)

@ pfe-montecarlo | pfe | 12 | 345–354 | c12-004,c12-005,c12-006,c12-007,c12-008,c12-009,c12-012 | quant | price | exact
n: Monte Carlo pricing (with exact lognormal steps)
n.tr: Monte Carlo fiyatlama (tam lognormal adımlarla)
f: C = e^{-r\tau}\frac{1}{N}\sum_{j=1}^{N}\text{payoff}(S^j_T), \qquad S_T = S_0\,e^{(r - q - \frac12\sigma^2)\tau + \sigma\sqrt{\tau}\,Z}
v: q :: dividend yield, or the foreign rate \(r_f\) for FX :: temettü verimi; FX için yabancı faiz \(r_f\)
w: The price is the discounted average payoff over simulated risk-neutral paths; for FX the drift is \(r - r_f\).
w.tr: Fiyat, simüle edilmiş risk-nötr yollar üzerindeki iskontolu ortalama ödemedir; FX için drift \(r - r_f\)'dir.
u: Path-dependent and multi-asset payoffs without closed forms; digitals: \(e^{-r\tau}R \times m/N\).
u.tr: Kapalı formu olmayan yola bağımlı ve çok varlıklı ödemeler; dijitaller: \(e^{-r\tau}R \times m/N\).
i: Law of large numbers: the sample mean converges to the expectation; the error falls like \(1/\sqrt{N}\). Using the exact exponential step avoids discretisation bias.
i.tr: Büyük sayılar yasası: örnek ortalama beklenen değere yakınsar; hata \(1/\sqrt{N}\) gibi azalır. Tam üstel adım kullanmak ayrıklaştırma yanlılığını önler.
h: Draw Z | Build \(S_T\) (or the full path) | Compute payoffs, average, discount at r
h.tr: Z çek | \(S_T\)'yi (ya da tüm yolu) kur | Ödemeleri hesapla, ortala, r ile iskonto et
e: [book] EUR/USD call K = 1.095, S = 1.09, σ = 10%, r = 2%, r_f = 3%, 5 days, 3 paths, one pays 0.011: \(C = e^{-0.02 \times 5/365}\cdot\tfrac13(0.011) = 0.0037\) — three paths are far too few in practice.
e.tr: [book] EUR/USD call K = 1,095, S = 1,09, σ = %10, r = %2, r_f = %3, 5 gün, 3 yol, biri 0,011 öder: \(C = e^{-0,02 \times 5/365}\cdot\tfrac13(0,011) = 0,0037\) — pratikte üç yol çok azdır.
r: The book's weekly exercise: a 10,000-path USDTRY Monte Carlo with drift \(r_{TRY} - r_{USD}\), discounting at the TRY rate.
r.tr: Kitabın haftalık egzersizi: drift'i \(r_{TRY} - r_{USD}\) olan, TL faiziyle iskontolanan 10.000 yollu USDTRY Monte Carlo.
calc: S=1.09 "Spot|Spot"; r=2 "Domestic rate %|Yerli faiz %"; q=3 "Foreign rate / yield %|Yabancı faiz / verim %"; v=10 "Vol %|Vol %"; d=5 "Days|Gün"; z=1.2 "Normal draw Z|Normal çekiliş Z" => "Simulated S_T for this Z|Bu Z için simüle S_T" = S*exp((r/100-q/100-0.5*(v/100)^2)*d/365+v/100*sqrt(d/365)*z) ; "Std. error factor for N = 10,000|N = 10.000 için standart hata çarpanı" = 1/sqrt(10000)

@ pfe-bdt | pfe | 12 | 355–362 | c12-015,c12-016,c12-017,c12-018,c12-021 | rates | model | exact
n: BDT tree: Libor volatility from nodes
n.tr: BDT ağacı: düğümlerden Libor volatilitesi
f: \sigma^u_i = \tfrac12\ln\frac{L^{uu}_i}{L^{ud}_i}, \qquad L^{uu}L^{dd} = (L^{ud})^2, \qquad B(t_0,t_3) = E^{\tilde P}\left[\frac{1}{(1+L_0)(1+L_1)(1+L_2)}\right]
w: In a p = ½ tree, the percentage vol of Libor is half the log-ratio of neighbouring nodes; the tree is calibrated to discount bonds and cap vols.
w.tr: p = ½ ağaçta Libor'un yüzde vol'ü komşu düğümlerin log oranının yarısıdır; ağaç iskontolu tahvillere ve cap vol'lerine kalibre edilir.
u: Pricing caps, floors and callable bonds on a recombining rate tree.
u.tr: Birleşen bir faiz ağacında cap, floor ve geri çağrılabilir tahvil fiyatlamak.
i: Percentage vol is used because the cap market quotes it that way. Discount factors are random along paths, so they cannot be pulled out of the expectation.
i.tr: Yüzde vol kullanılır çünkü cap piyasası öyle kote eder. İskonto faktörleri yollar boyunca rastgeledir, beklenen değerin dışına çıkarılamaz.
h: Fit each period's rates so tree prices match B(t0, ti) | Impose the vol condition between nodes | Price caplets by discounting along each path
h.tr: Ağaç fiyatları B(t0, ti)'ye uysun diye her dönemin faizlerini ayarla | Düğümler arasına vol koşulunu koy | Caplet'leri her yol boyunca iskonto ederek fiyatla
e: [book] B = 0.95, 0.90, 0.83 with σ1 = 15%, σ2 = 20%: \(L_0 = 1/0.95 - 1 = 5.26\%\); a 1m caplet struck at 6.5% comes out around 16.4–16.6 thousand.
e.tr: [book] B = 0,95, 0,90, 0,83, σ1 = %15, σ2 = %20: \(L_0 = 1/0,95 - 1 = \%5,26\); %6,5 strike'lı 1 milyonluk caplet yaklaşık 16,4–16,6 bin çıkar.
r: Illustrative: a bank values the cap embedded in a floating-rate TRY loan with a small BDT tree fitted to today's curve.
r.tr: Örnek (temsili): bir banka değişken faizli TL kredisine gömülü cap'i bugünkü eğriye oturtulmuş küçük bir BDT ağacıyla değerler.
calc: Lu=8 "Upper node rate %|Üst düğüm faiz %"; Ld=5.93 "Lower node rate %|Alt düğüm faiz %" => "Implied percentage vol %|İma edilen yüzde vol %" = 100*0.5*ln(Lu/Ld)

@ pfe-swaption | pfe | 21 | 618–630 | c21-012,c21-014,c21-017,c21-018,c21-019,c21-023,c21-024,c21-025,c21-031 | rates | price | exact
n: Swaption via the swap measure (Black with the annuity)
n.tr: Swap ölçüsüyle swaption (annuite ile Black)
f: Sw_{t_0} = A_{t_0}\left[f_{t_0}N(d_1) - \kappa N(d_2)\right], \qquad A_{t_0} = \sum_i B(t_0,t_i)\delta, \qquad d_{1,2} = \frac{\ln(f/\kappa) \pm \frac12\sigma^2 T}{\sigma\sqrt{T}}
v: f :: forward swap rate (a martingale under the swap measure) :: forward swap faizi (swap ölçüsü altında martingale)
v: A :: annuity of the underlying swap :: dayanak swap'ın annuitesi
w: A payer swaption is a call on the forward swap rate paid on the annuity; payer − receiver = forward payer swap.
w.tr: Payer swaption, annuite üzerinden ödenen forward swap faizi üzerine bir call'dur; payer − receiver = forward payer swap.
u: Pricing European swaptions and callable features; caps use the same logic per caplet with the T-forward measure.
u.tr: Avrupa tipi swaption'ları ve geri çağırma özelliklerini fiyatlamak; cap'ler her caplet için T-forward ölçüsüyle aynı mantığı kullanır.
i: Using the annuity as numeraire makes the forward swap rate driftless, so Black's formula applies exactly to it.
i.tr: Annuiteyi numeraire olarak kullanmak forward swap faizini driftsiz yapar; Black formülü ona tam olarak uygulanır.
h: Compute the forward swap rate and the annuity | Apply Black with swaption vol | Receiver = annuity × [κN(−d2) − fN(−d1)]
h.tr: Forward swap faizini ve annuiteyi hesapla | Swaption vol'üyle Black'i uygula | Receiver = annuite × [κN(−d2) − fN(−d1)]
e: [book] f = κ = 5%, σ = 20%, 1 year, annuity 1.8: \(d_1 = 0.1\), \(N(0.1) - N(-0.1) \approx 0.0797\) → \(1.8 \times 0.05 \times 0.0797 \approx 0.0072\); payer = receiver at the money.
e.tr: [book] f = κ = %5, σ = %20, 1 yıl, annuite 1,8: \(d_1 = 0,1\), \(N(0,1) - N(-0,1) \approx 0,0797\) → \(1,8 \times 0,05 \times 0,0797 \approx 0,0072\); ATM'de payer = receiver.
r: Illustrative: a borrower who may need a fixed-rate loan in a year buys a payer swaption instead of locking the forward swap today.
r.tr: Örnek (temsili): bir yıl sonra sabit faizli krediye ihtiyaç duyabilecek bir borçlu, forward swap'ı bugün kilitlemek yerine payer swaption alır.
also: bou | 17 | 268–269 | bou-17-008
calc: f=5 "Forward swap rate %|Forward swap faizi %"; k=5 "Strike %|Strike %"; v=20 "Vol %|Vol %"; T=1 "Expiry (y)|Vade (yıl)"; A=1.8 "Annuity|Annuite" => "d1|d1" d1 = (ln(f/k)+0.5*(v/100)^2*T)/(v/100*sqrt(T)) ; "Payer (per unit notional)|Payer (birim nominal)" = A*(f/100*N(d1)-k/100*N(d1-v/100*sqrt(T))) ; "Receiver|Receiver" = A*(k/100*N(-(d1-v/100*sqrt(T)))-f/100*N(-d1))

@ pfe-inarrears | pfe | 13 | 400–407 | c13-030,c13-032,c13-034,c09-020,c17-021 | rates | price | dirty
n: Libor-in-arrears / CMS convexity adjustment
n.tr: Libor-in-arrears / CMS konveksite düzeltmesi
f: \text{Float}_{\text{arrears}} = \sum B(t_0,t_{i+1})F_i\delta N + \sum B(t_0,t_{i+1})\,\delta F_i^2 e^{\sigma_i^2\tau_i}\,\delta N, \qquad cms_t = s^f_t + \epsilon_t
v: \sigma_i :: caplet vol of the forward :: forward'ın caplet vol'ü
v: \tau_i :: time to the fixing :: fixing'e kadar süre
w: When a rate is paid at the wrong time (in arrears, or a 10-year swap rate paid every 6 months), its expected value under the payment measure exceeds the forward: a positive convexity adjustment.
w.tr: Bir faiz yanlış zamanda ödendiğinde (in-arrears ya da her 6 ayda ödenen 10 yıllık swap faizi), ödeme ölçüsü altındaki beklenen değeri forward'ı aşar: pozitif bir konveksite düzeltmesi.
u: Pricing in-arrears swaps, CMS swaps and notes linked to swap rates.
u.tr: In-arrears swap'larını, CMS swap'larını ve swap faizlerine bağlı notları fiyatlamak.
i: Paying at fixing removes the natural discount \(1/(1+\delta L)\); high rates are now worth relatively more, so the fair rate goes up by roughly \(\delta F^2(e^{\sigma^2\tau} - 1)/(1 + \delta F)\).
i.tr: Fixing'de ödemek doğal iskontoyu \(1/(1+\delta L)\) kaldırır; yüksek faizler artık görece daha değerlidir, adil faiz kabaca \(\delta F^2(e^{\sigma^2\tau} - 1)/(1 + \delta F)\) kadar yükselir.
h: Get forward F, caplet vol and time to fixing | Add the adjustment | For CMS, the market adds a spread ε estimated with a model
h.tr: Forward F'yi, caplet vol'ünü ve fixing'e süreyi al | Düzeltmeyi ekle | CMS için piyasa modelle tahmin edilen bir ε spread'i ekler
e: Illustrative: F = 5%, δ = 0.5, σ = 20%, τ = 5 → adjustment ≈ \(0.5 \times 0.0025 \times (e^{0.2} - 1)/1.025 = 0.027\%\) (2.7 bp).
e.tr: Örnek: F = %5, δ = 0,5, σ = %20, τ = 5 → düzeltme ≈ \(0,5 \times 0,0025 \times (e^{0,2} - 1)/1,025 = \%0,027\) (2,7 bp).
r: Illustrative: a structured note paying the 10-year TL swap rate each quarter must be priced above the forward swap rate — ignoring convexity overpays the investor.
r.tr: Örnek (temsili): her çeyrek 10 yıllık TL swap faizini ödeyen yapılandırılmış bir not, forward swap faizinin üstünde fiyatlanmalıdır — konveksiteyi yok saymak yatırımcıya fazla öder.
x: Lognormal forward assumption; depends on caplet (not swaption) vols; CMS needs a full model or replication.
x.tr: Lognormal forward varsayımı; swaption değil caplet vol'lerine bağlıdır; CMS tam bir model ya da replikasyon gerektirir.
calc: F=5 "Forward %|Forward %"; dl=0.5 "Accrual fraction|Tahakkuk kesri"; v=20 "Caplet vol %|Caplet vol %"; t=5 "Years to fixing|Fixing'e yıl" => "Adjustment (bp)|Düzeltme (bp)" = 10000*dl*(F/100)^2*(exp((v/100)^2*t)-1)/(1+dl*F/100)

@ pfe-rrbf | pfe | 15 | 460–462 | c15-019,c15-020,c15-039 | fx | conv | exact
n: 25-delta risk reversal and butterfly → wing vols
n.tr: 25 delta risk reversal ve butterfly → kanat vol'leri
f: \sigma_{RR} = \sigma_{25\Delta P} - \sigma_{25\Delta C}, \quad \sigma_{BF} = \sigma_{25\Delta P} + \sigma_{25\Delta C} - 2\sigma_{ATM}, \quad \sigma_{25\Delta P} = \sigma_{ATM} + \tfrac12 RR + \tfrac12 BF
w: The two quoted numbers that describe a smile's tilt (risk reversal) and curvature (butterfly), and how to recover the wing vols.
w.tr: Smile'ın eğikliğini (risk reversal) ve eğriliğini (butterfly) tanımlayan iki kote edilen sayı ve kanat vol'lerinin nasıl geri bulunacağı.
u: Reading FX and equity vol quotes; building a smile from three numbers.
u.tr: FX ve hisse vol kotasyonlarını okumak; üç sayıdan smile kurmak.
i: RR measures the bias between puts and calls; BF measures how much both wings sit above ATM. (The book's BF is the full sum; some markets quote half — check.)
i.tr: RR put ve call'lar arasındaki eğilimi ölçer; BF iki kanadın ATM'nin ne kadar üstünde olduğunu ölçer. (Kitabın BF'si tam toplamdır; bazı piyasalar yarısını kote eder — kontrol et.)
h: Take ATM, RR, BF | Put wing = ATM + RR/2 + BF/2 | Call wing = ATM − RR/2 + BF/2
h.tr: ATM, RR, BF'yi al | Put kanadı = ATM + RR/2 + BF/2 | Call kanadı = ATM − RR/2 + BF/2
e: [book] ATM 10%, RR +0.6 (puts over), BF 1.4 → 25Δ put \(10 + 0.3 + 0.7 = 11.0\%\), 25Δ call \(10 - 0.3 + 0.7 = 10.4\%\).
e.tr: [book] ATM %10, RR +0,6 (put'lar üstte), BF 1,4 → 25Δ put \(10 + 0,3 + 0,7 = \%11,0\), 25Δ call \(10 - 0,3 + 0,7 = \%10,4\).
r: Illustrative: a USDTRY quote "ATM 15, 25RR 4 USD calls, 25BF 1" gives USD-call wing 17.5 and USD-put wing 13.5 (using the half-BF convention: wings = ATM ± RR/2 + BF).
r.tr: Örnek (temsili): "ATM 15, 25RR 4 USD call'lar üstte, 25BF 1" USDTRY kotasyonu USD-call kanadını 17,5, USD-put kanadını 13,5 verir (yarım BF konvansiyonuyla: kanatlar = ATM ± RR/2 + BF).
also: bou | 18 | 283–284 | bou-18-007
calc: a=10 "ATM vol %|ATM vol %"; rr=0.6 "RR (put − call)|RR (put − call)"; bf=1.4 "BF (book: put + call − 2 ATM)|BF (kitap: put + call − 2 ATM)" => "25Δ put vol %|25Δ put vol %" = a+rr/2+bf/2 ; "25Δ call vol %|25Δ call vol %" = a-rr/2+bf/2

@ pfe-assetswap | pfe | 16 | 484–492 | c01-014,c05-010,c16-006,c16-007,c16-008,c16-011,c16-012 | credit | price | exact
n: Credit spread, asset swap spread and Z-spread
n.tr: Kredi spread'i, asset swap spread'i ve Z-spread
f: cds_{t_0} \approx c_{t_0} = Co_{t_0} - s_{t_0}, \qquad \tilde P - P = \tilde a\sum_i B(t_0,t_i)\delta, \qquad P = \sum_i\frac{cf_i}{(1 + (s^i + z)\delta)^i}
v: Co :: coupon (yield) of the defaultable par bond :: temerrüt riskli par tahvilin kuponu (getirisi)
v: s :: par swap rate of the same maturity :: aynı vadeli par swap faizi
v: \tilde a, z :: asset swap spread and Z-spread :: asset swap spread'i ve Z-spread
w: A risky bond = receiver swap + deposit + sold CDS, so the credit spread is the bond yield over the swap rate; the asset swap spread spreads the price gap over the annuity; the Z-spread shifts the whole zero curve.
w.tr: Riskli tahvil = receiver swap + mevduat + satılmış CDS; bu yüzden kredi spread'i tahvil getirisinin swap faizi üzerindeki kısmıdır; asset swap spread'i fiyat farkını annuiteye yayar; Z-spread tüm sıfır eğrisini kaydırır.
u: Comparing bonds with CDS; hedging a sold CDS by buying the bond and paying fixed.
u.tr: Tahvilleri CDS ile karşılaştırmak; satılmış bir CDS'i tahvil alıp sabit ödeyerek hedge etmek.
i: Strip out the risk-free rate (with a swap) and what's left is pay for default risk. The market quotes asset swaps because par swaps are liquid; the Z-spread is the "cleaner" risky discount.
i.tr: Risksiz faizi (bir swap ile) çıkar; kalan temerrüt riskinin bedelidir. Piyasa par swap'lar likit olduğu için asset swap kote eder; Z-spread daha "temiz" bir riskli iskontodur.
h: Price the bond's cash flows on the swap curve (risk-free price) | Gap to market price ÷ annuity = asset swap spread | Solve for z for the Z-spread
h.tr: Tahvilin nakit akışlarını swap eğrisinde fiyatla (risksiz fiyat) | Piyasa fiyatına fark ÷ annuite = asset swap spread'i | Z-spread için z'yi çöz
e: Illustrative: risk-free price 104, market 101, annuity 4.4 → asset swap spread \(3/4.4 = 68\) bp.
e.tr: Örnek: risksiz fiyat 104, piyasa 101, annuite 4,4 → asset swap spread'i \(3/4,4 = 68\) bp.
r: Illustrative: a Turkish bank Eurobond's asset swap spread versus the same bank's CDS — a gap is the "basis" traders watch.
r.tr: Örnek (temsili): bir Türk bankası Eurobond'unun asset swap spread'i ile aynı bankanın CDS'i arasındaki fark — trader'ların izlediği "baz".
calc: Pt=104 "Risk-free price|Risksiz fiyat"; P=101 "Market price|Piyasa fiyatı"; A=4.4 "Annuity|Annuite"; Co=6 "Bond coupon / yield %|Tahvil kupon / getiri %"; s=4.5 "Swap rate %|Swap faizi %" => "Asset swap spread (bp)|Asset swap spread'i (bp)" = 10000*(Pt-P)/100/A ; "Simple credit spread (bp)|Basit kredi spread'i (bp)" = 100*(Co-s)

@ pfe-credittriangle | pfe | 16 | 495–499 | c16-016,c16-017,c16-018,c16-020,c16-030,c16-031 | credit | price | dirty
n: Credit triangle and CDS mark-to-market
n.tr: Kredi üçgeni ve CDS piyasa değeri
f: c \approx (1 - R)\,p, \qquad P(\tau < T) = 1 - e^{-\lambda T} \approx \lambda T, \qquad MTM \approx (c_{\text{new}} - c_{\text{old}})\times N\times\tilde A, \quad \tilde A = \sum B(t_0,t_i)(1-p)^i\delta_i
v: c :: CDS spread :: CDS spread'i
v: R :: recovery rate :: geri kazanım oranı
v: p, \lambda :: annual default probability / intensity :: yıllık temerrüt olasılığı / yoğunluğu
w: The spread pays for expected loss: probability times loss given default. An existing CDS is worth the spread change times the risky annuity.
w.tr: Spread beklenen kaybı öder: olasılık çarpı temerrüt halinde kayıp. Mevcut bir CDS, spread değişimi çarpı riskli annuite eder.
u: Turning spreads into default probabilities and back; marking CDS positions.
u.tr: Spread'leri temerrüt olasılıklarına ve geri çevirmek; CDS pozisyonlarını değerlemek.
i: Premium leg (paid while alive) balances protection leg (paid on default); with flat hazard and the payments roughly cancelling, c ≈ (1 − R)p.
i.tr: Prim bacağı (yaşarken ödenir) koruma bacağını (temerrütte ödenir) dengeler; düz tehlike oranıyla c ≈ (1 − R)p.
h: p = c/(1 − R) | Survival to year i = (1 − p)^i | MTM = Δspread × notional × Σ DF × survival × δ
h.tr: p = c/(1 − R) | i. yıla kadar hayatta kalma = (1 − p)^i | Piyasa değeri = Δspread × nominal × Σ DF × hayatta kalma × δ
e: [book] Bought 3-year protection at 122 bp on 100m; spread moves to 140 bp: 180,000 a year; p = 0.0142/0.6 ≈ 2.3%; MTM ≈ \((0.899 + 0.821 + 0.737) \times 180\text{k} \approx 442\text{k}\). CDS 200 bp, R 40% → p ≈ 3.3%; five-year default ≈ 15.4%.
e.tr: [book] 100 milyonda 3 yıllık korumayı 122 bp'den aldı; spread 140 bp'ye çıktı: yılda 180.000; p = 0,0142/0,6 ≈ %2,3; piyasa değeri ≈ \((0,899 + 0,821 + 0,737) \times 180\text{bin} \approx 442\text{ bin}\). CDS 200 bp, R %40 → p ≈ %3,3; beş yıllık temerrüt ≈ %15,4.
r: Illustrative: Türkiye 5-year CDS at 300 bp with 40% recovery implies roughly a 5% annual risk-neutral default probability — a useful sanity check for sovereign-linked pricing.
r.tr: Örnek (temsili): %40 geri kazanımla 300 bp'lik Türkiye 5 yıllık CDS'i kabaca yıllık %5 risk-nötr temerrüt olasılığı ima eder — devlet bağlantılı fiyatlama için kullanışlı bir kontrol.
x: Risk-neutral, not real-world probabilities; ignores accrued-premium details and term structure of hazard rates; recovery is an assumption.
x.tr: Gerçek dünya değil risk-nötr olasılıklardır; tahakkuk eden prim ayrıntılarını ve tehlike oranı vade yapısını yok sayar; geri kazanım bir varsayımdır.
calc: c=200 "CDS spread (bp)|CDS spread'i (bp)"; R=40 "Recovery %|Geri kazanım %"; T=5 "Horizon (y)|Ufuk (yıl)"; dc=18 "Spread change (bp)|Spread değişimi (bp)"; Nn=100000000 "Notional|Nominal"; A=2.457 "Risky annuity|Riskli annuite" => "Annual default prob. %|Yıllık temerrüt olasılığı %" p = c/100/(1-R/100) ; "Default within horizon %|Ufuk içinde temerrüt %" = 100*(1-exp(-p/100*T)) ; "MTM of protection bought|Alınan korumanın piyasa değeri" = dc/10000*Nn*A ; "Annual default prob., exact constant hazard %|Yıllık temerrüt olasılığı, sabit hazard tam %" = 100*(1-exp(-p/100))
cmp: c ;; 50 ;; 3000 ;; 1 ;; 4 ;; The triangle gives the hazard rate λ; the probability of default within a year is 1 − e^(−λ) | Üçgen hazard oranı λ'yı verir; bir yıl içinde temerrüt olasılığı 1 − e^(−λ)

@ pfe-tranche | pfe | 18 | 556–581 | c18-011,c18-013,c18-023,c19-003,c19-004,c19-006,c19-019,c19-022,c19-023 | credit | rv | exact
n: Tranche loss, tranche spreads and default correlation
n.tr: Tranş kaybı, tranş spread'leri ve temerrüt korelasyonu
f: \text{Tranche loss} = \min(\max(L - a, 0), d - a), \quad c^e = (1-R)P(D \ge 1), \quad \rho_{AB} = \frac{p_{11} - p_Ap_B}{\sqrt{p_A(1-p_A)p_B(1-p_B)}}, \quad p(F) = \Phi\left(\frac{\Phi^{-1}(p) - \rho F}{\sqrt{1-\rho^2}}\right)
v: a, d :: attachment and detachment points :: bağlanma ve ayrılma noktaları
v: D :: number of defaults :: temerrüt sayısı
v: F :: common factor in the one-factor Gaussian copula :: tek faktörlü Gauss kopulasındaki ortak faktör
w: A tranche is a call spread on portfolio loss; each tranche's spread mirrors a single-name CDS with its own payout probability; correlation moves risk between equity and senior.
w.tr: Tranş, portföy kaybı üzerine bir call spread'dir; her tranşın spread'i kendi ödeme olasılığıyla tek isim CDS'ini yansıtır; korelasyon riski equity ile senior arasında taşır.
u: Pricing and hedging index tranches; seeing why equity is long correlation and senior is short.
u.tr: Endeks tranşlarını fiyatlamak ve hedge etmek; equity'nin neden long, senior'ın neden short korelasyon olduğunu görmek.
i: Low correlation spreads defaults out — the first loss (equity) is likely hit. High correlation makes it all-or-nothing — fewer equity hits, more senior hits.
i.tr: Düşük korelasyon temerrütleri dağıtır — ilk kayıp (equity) büyük ihtimalle vurulur. Yüksek korelasyon her şeyi ya hep ya hiç yapar — equity daha az, senior daha çok vurulur.
h: Get the distribution of defaults (binomial if independent, copula otherwise) | Tranche spread = (1 − R) × P(tranche hit) | Conditional default probability given F with the copula formula
h.tr: Temerrüt sayısının dağılımını al (bağımsızsa binom, değilse kopula) | Tranş spread'i = (1 − R) × P(tranş vurulur) | Kopula formülüyle F verildiğinde koşullu temerrüt olasılığı
e: [book] 3 names, p = 5%, R 40%, independent: \(P(D \ge 1) = 0.1426\) → \(c^e \approx 0.6 \times 0.1426 = 8.56\%\). Two names with \(p_A = 3\%\), \(p_B = 5\%\), joint 2% → ρ ≈ 0.50.
e.tr: [book] 3 isim, p = %5, R %40, bağımsız: \(P(D \ge 1) = 0,1426\) → \(c^e \approx 0,6 \times 0,1426 = \%8,56\). \(p_A = \%3\), \(p_B = \%5\), ortak %2 olan iki isim → ρ ≈ 0,50.
r: The book's May 2005 case: equity spreads widened while mezzanine tightened — the opposite of what desks running "long equity / short mezz" hedges expected.
r.tr: Kitabın Mayıs 2005 vakası: equity spread'leri açılırken mezzanine daraldı — "long equity / short mezz" hedge'i yapan masaların beklediğinin tersi.
calc: p=5 "Default prob. %|Temerrüt olasılığı %"; R=40 "Recovery %|Geri kazanım %"; rho=0.5 "Factor loading ρ|Faktör yüklemesi ρ"; F=-2 "Common factor F|Ortak faktör F" => "P(D ≥ 1), 3 independent names|P(D ≥ 1), 3 bağımsız isim" e = 1-(1-p/100)^3 ; "Equity spread %|Equity spread'i %" = 100*(1-R/100)*e ; "P(D ≥ 2)|P(D ≥ 2)" = 3*(p/100)^2*(1-p/100)+(p/100)^3 ; "Conditional default prob. given F %|F verildiğinde koşullu temerrüt %" = 100*N((Ninv(p/100)-rho*F)/sqrt(1-rho^2))

@ pfe-cppi | pfe | 20 | 596–604 | c20-002,c20-005,c20-007,c20-008,c20-018 | multi | risk | exact
n: CPPI: floor, cushion, multiplier
n.tr: CPPI: taban, yastık, çarpan
f: F_{t_0} = \frac{N}{(1+r)^T}, \qquad Cu = V - F, \qquad R = \lambda(V - F), \qquad D = V - R
v: \lambda :: multiplier (leverage on the cushion) :: çarpan (yastık üzerindeki kaldıraç)
v: R, D :: amount in the risky asset and in cash :: riskli varlıktaki ve nakitteki tutar
w: A dynamic principal-protection rule: keep the floor that grows to N at maturity, and invest λ times the cushion in the risky asset.
w.tr: Dinamik anapara koruma kuralı: vadede N'ye büyüyen tabanı koru ve yastığın λ katını riskli varlığa yatır.
u: Building protected products without buying options; managing gap risk (a jump through the floor).
u.tr: Opsiyon almadan korumalı ürün kurmak; boşluk riskini yönetmek (tabanın altına sıçrama).
i: Gains raise the cushion and therefore the risky allocation; losses cut it. A fall of more than 1/λ in one jump goes through the floor before you can rebalance.
i.tr: Kazançlar yastığı ve dolayısıyla riskli payı artırır; kayıplar azaltır. Tek bir sıçramada 1/λ'dan büyük bir düşüş yeniden dengelemeden tabanı deler.
h: Compute the floor (PV of N) | Cushion = V − floor | Risky = λ × cushion, rest in cash | Rebalance; if V hits the floor, go all cash
h.tr: Tabanı hesapla (N'nin BD'si) | Yastık = V − taban | Riskli = λ × yastık, kalan nakit | Yeniden dengele; V tabana değerse tamamen nakde geç
e: [book] λ = 3, r = 3%, 5 years, N = 100: floor \(100/1.03^5 = 86.26\), cushion 13.74, risky ≈ 41.2. Classic protection: \(100 - 100/1.02^5 \approx 9.4\) of option budget at 2%.
e.tr: [book] λ = 3, r = %3, 5 yıl, N = 100: taban \(100/1,03^5 = 86,26\), yastık 13,74, riskli ≈ 41,2. Klasik koruma: %2'de \(100 - 100/1,02^5 \approx 9,4\) opsiyon bütçesi.
r: The book's weekly exercise: simulate a 3-year TL CPPI on BIST100 (λ = 3, daily rebalancing) and add a historical crash path to see gap risk.
r.tr: Kitabın haftalık egzersizi: BIST100 üzerinde 3 yıllık TL CPPI simüle et (λ = 3, günlük yeniden dengeleme) ve boşluk riskini görmek için tarihsel bir çöküş yolu ekle.
calc: N=100 "Protected amount|Korunan tutar"; V=100 "Portfolio value|Portföy değeri"; r=3 "Rate %|Faiz %"; T=5 "Years|Yıl"; L=3 "Multiplier λ|Çarpan λ" => "Floor|Taban" f = N/(1+r/100)^T ; "Cushion|Yastık" = V-f ; "Risky allocation|Riskli tutar" = L*(V-f) ; "Max one-day fall before gap risk %|Boşluk riskinden önce maks. tek gün düşüş %" = 100/L

@ pfe-cmsspread | pfe | 17 | 537–541 | c17-027,c17-028,c17-032 | rates | price | exact
n: Participation in a CMS spread note
n.tr: CMS spread notunda katılım oranı
f: \lambda\left(sp^{10,5} - sp^{2,5}\right) = s^5_{t_0} \;\Rightarrow\; \lambda = \frac{s^5}{sp^{10,5} - sp^{2,5}}, \qquad c_{t_i} = \max\left[\lambda(cms^{m} - cms^{h}) + \alpha, 0\right]
w: Why steepener notes have huge leverage: the swap rate earned on the principal is redistributed onto a small spread between two CMS rates.
w.tr: Dikleştirici notların neden büyük kaldıraç taşıdığı: anapara üzerinde kazanılan swap faizi, iki CMS faizi arasındaki küçük bir farka dağıtılır.
u: Understanding and pricing curve-steepener notes; why the issuer keeps a call.
u.tr: Eğri dikleştirici notları anlamak ve fiyatlamak; ihraççının neden geri çağırma hakkı tuttuğu.
i: If the forward spread difference is 30 bp and the swap rate is 450 bp, the coupon can pay 15× the spread and still be fair at inception.
i.tr: Forward spread farkı 30 bp ve swap faizi 450 bp ise kupon spread'in 15 katını ödeyebilir ve başlangıçta yine adil olur.
h: Get the 5-year swap rate and forward CMS spreads | λ = swap rate / spread difference | Coupon = max(λ × spread + α, 0)
h.tr: 5 yıllık swap faizini ve forward CMS spread'lerini al | λ = swap faizi / spread farkı | Kupon = max(λ × spread + α, 0)
e: [book] \(sp^{10,5} = 50\) bp, \(sp^{2,5} = 20\) bp, 5-year swap 4.5% → λ = 450/30 = 15. If the swap falls to 3% and the difference to 20 bp: λ = 15 again (300/20).
e.tr: [book] \(sp^{10,5} = 50\) bp, \(sp^{2,5} = 20\) bp, 5 yıllık swap %4,5 → λ = 450/30 = 15. Swap %3'e, fark 20 bp'ye düşerse: yine λ = 15 (300/20).
r: Illustrative: a 10× leveraged steepener sold to private-banking clients pays nothing once the curve flattens — the formula shows how quickly the coupon disappears.
r.tr: Örnek (temsili): özel bankacılık müşterilerine satılan 10× kaldıraçlı bir dikleştirici, eğri yassılaşınca hiçbir şey ödemez — formül kuponun ne kadar hızlı kaybolduğunu gösterir.
calc: s=450 "5-year swap rate (bp)|5 yıllık swap faizi (bp)"; a=50 "10y−5y CMS spread (bp)|10y−5y CMS spread (bp)"; b=20 "2y−5y CMS spread (bp)|2y−5y CMS spread (bp)"; sp=10 "Realised 30y−10y (or chosen) spread (bp)|Gerçekleşen spread (bp)"; al=0 "α (bp)|α (bp)" => "Participation λ|Katılım λ" L = s/(a-b) ; "Coupon (bp)|Kupon (bp)" = max(L*sp+al,0)

@ pfe-convertible | pfe | 22 | 637–651 | c22-012,c22-013,c22-015,c22-016,c22-029 | eq | price | exact
n: Convertible bond = bond + calls (yield below coupon)
n.tr: Dönüştürülebilir tahvil = tahvil + call'lar (getiri kuponun altında)
f: 100 + nC(t_0) = \sum_{i=1}^{T}\frac{c}{(1+y)^i} + \frac{100}{(1+y)^T}, \qquad nK = 100 \;\Rightarrow\; \text{maturity value} = \max(100, nS_T)
v: n :: conversion ratio (shares per bond) :: dönüşüm oranı (tahvil başına hisse)
v: C :: price of one call struck at K = 100/n :: K = 100/n strike'lı bir call'un fiyatı
w: A default-free convertible is a straight bond plus n calls; the investor pays for the calls, so the yield on the bond part falls below the coupon.
w.tr: Temerrütsüz bir dönüştürülebilir, düz bir tahvil artı n call'dur; yatırımcı call'ların bedelini öder, bu yüzden tahvil kısmının getirisi kuponun altına düşer.
u: Valuing convertibles by parts; a risky convertible adds a sold CDS (receiver swap + FRN + CDS + calls).
u.tr: Dönüştürülebilirleri parçalarıyla değerlemek; riskli bir dönüştürülebilir satılmış bir CDS ekler (receiver swap + FRN + CDS + call'lar).
i: Price = bond + options. If the calls are worth a lot, the "bond" was bought above par and yields less.
i.tr: Fiyat = tahvil + opsiyonlar. Call'lar çok değerliyse "tahvil" pardan yüksek alınmış olur ve daha az getirir.
h: Price n calls at K = 100/n | Add to 100 for the purchase price | Solve the yield on the coupons at that price
h.tr: K = 100/n'de n call'u fiyatla | Alış fiyatı için 100'e ekle | O fiyatta kuponların getirisini çöz
e: [book] c = 3%, n = 1.25 (K = 80), call worth 6 per share → price \(100 + 1.25 \times 6 = 107.5\); solving \(107.5 = 3/(1+y) + 3/(1+y)^2 + 103/(1+y)^3\) gives y ≈ 0.48% (computed here; well below the 3% coupon).
e.tr: [book] c = %3, n = 1,25 (K = 80), call hisse başına 6 → fiyat \(100 + 1,25 \times 6 = 107,5\); \(107,5 = 3/(1+y) + 3/(1+y)^2 + 103/(1+y)^3\) çözümü y ≈ %0,48 verir (burada hesaplandı; %3 kuponun epey altında).
r: Illustrative: a BIST company issuing a convertible at a 2% coupon when its straight debt yields 30% — the gap is the value of the embedded calls (and the credit leg).
r.tr: Örnek (temsili): düz borcu %30 getirirken %2 kuponla dönüştürülebilir ihraç eden bir BİST şirketi — fark gömülü call'ların (ve kredi bacağının) değeridir.
calc: c=3 "Coupon %|Kupon %"; n=1.25 "Conversion ratio|Dönüşüm oranı"; C=6 "Call price per share|Hisse başına call fiyatı"; y=0.48 "Trial yield %|Deneme getirisi %" => "Purchase price|Alış fiyatı" = 100+n*C ; "Bond PV at trial yield|Deneme getirisinde tahvil BD'si" = c/(1+y/100)+c/(1+y/100)^2+(c+100)/(1+y/100)^3

@ pfe-ddm | pfe | 22 | 640–643 | c22-006,c22-007,c22-009,c22-028 | eq | price | exact
n: Equity value as discounted earnings with a CAPM rate
n.tr: CAPM faiziyle iskontolanmış kazançlar olarak hisse değeri
f: S_t = \sum_{i=1}^{n}\frac{e_t(1+g)^i}{\prod_{j=1}^{i}\left[1 + r + \beta(R^m - r)\right]}, \qquad \sigma_m = \beta\sigma
v: e_t, g :: current earnings and their growth rate :: güncel kazanç ve büyüme oranı
v: \beta :: market beta; \(R^m\) expected market return :: piyasa betası; \(R^m\) beklenen piyasa getirisi
w: The analyst's operational formula: future earnings discounted at the CAPM rate — the equity counterpart of pricing a bond off FRAs, with far stronger assumptions.
w.tr: Analistin operasyonel formülü: gelecekteki kazançlar CAPM faiziyle iskontolanır — bir tahvili FRA'lardan fiyatlamanın hisse karşılığı, çok daha güçlü varsayımlarla.
u: Fundamental valuation and sensitivity to growth and discount assumptions.
u.tr: Temel değerleme ve büyüme ile iskonto varsayımlarına duyarlılık.
i: Only market risk earns a premium (diversifiable risk does not), so the discount rate is r + β × premium. Small changes in g or β move the value a lot.
i.tr: Yalnızca piyasa riski prim kazanır (çeşitlendirilebilir risk kazanmaz); iskonto oranı r + β × primdir. g ya da β'daki küçük değişiklikler değeri çok oynatır.
h: Estimate e, g, β, r and the market premium | Discount each year's earnings | Truncate at a large n
h.tr: e, g, β, r ve piyasa primini tahmin et | Her yılın kazancını iskonto et | Büyük bir n'de kes
e: Illustrative: e = 10, g = 5%, r = 4%, β = 1.2, premium 6% → k = 11.2%; 30 years of earnings are worth about 140.
e.tr: Örnek: e = 10, g = %5, r = %4, β = 1,2, prim %6 → k = %11,2; 30 yıllık kazanç yaklaşık 140 eder.
r: Illustrative: a BIST analyst's target price moves 20% when the assumed equity risk premium changes by 1 point — the formula's sensitivity in action.
r.tr: Örnek (temsili): bir BİST analistinin hedef fiyatı, varsayılan hisse risk primi 1 puan değişince %20 oynar — formülün duyarlılığı iş başında.
x: The book stresses equity lacks fixed income's "luxuries": unknown cash flows, no maturity, and many more assumptions.
x.tr: Kitap hissenin sabit getirinin "lükslerinden" yoksun olduğunu vurgular: bilinmeyen nakit akışları, vade yok ve çok daha fazla varsayım.
calc: e=10 "Earnings now|Güncel kazanç"; g=5 "Growth %|Büyüme %"; r=4 "Risk-free %|Risksiz %"; b=1.2 "Beta|Beta"; mp=6 "Market premium %|Piyasa primi %"; n=30 "Years|Yıl" => "Discount rate %|İskonto oranı %" k = r+b*mp ; "Value|Değer" = e*(1+g/100)/(1+k/100)*(1-((1+g/100)/(1+k/100))^n)/(1-(1+g/100)/(1+k/100))
