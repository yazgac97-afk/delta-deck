# Purpose guides: one deep explanation per asset class × purpose, plus an overview per asset class ("asset._").
# [[id]] links to a formula. Only statements supported by the linked entries (and their book sources).

## eq._
en: Equity formulas in these books fall into three jobs: getting the forward right (everything else is priced off it), turning single-stock exposure into something hedgeable, and measuring risk and return. Start with the forward — spot minus what you will not receive (dividends, lending fees) plus financing — because option deltas, futures and swaps all hang on it.
tr: Bu kitaplardaki hisse formülleri üç işe ayrılır: forward'ı doğru kurmak (diğer her şey ondan fiyatlanır), tek hisse pozisyonunu hedge edilebilir bir şeye çevirmek ve risk ile getiriyi ölçmek. Forward'la başla — spot eksi alamayacağın (temettü, ödünç ücreti) artı finansman — çünkü opsiyon deltaları, vadeliler ve swap'lar hep ona bağlıdır.

## eq.fwd
en: Three versions of the same no-arbitrage idea: discrete dividends ([[sot-forward]]), a continuous yield with a mark-to-market for an existing contract ([[edx-fwdvalue]]), and the full cost of carry including repo/stock lending ([[bou-fwdrepo]]). The short-seller's side of the same carry is the short rebate ([[ben-shortrebate]]); dividend swaps ([[edx-divswap]]) let you trade the dividend part on its own. Workflow: forecast dividends → choose the financing and lending rates you actually face → compute the forward → compare with futures. A gap larger than costs is a cash-and-carry, but only if you can really borrow the stock.
tr: Aynı arbitrajsızlık fikrinin üç versiyonu: kesikli temettü ([[sot-forward]]), mevcut kontratın piyasa değeriyle birlikte sürekli verim ([[edx-fwdvalue]]) ve repo/ödünç dahil tam taşıma maliyeti ([[bou-fwdrepo]]). Aynı carry'nin açığa satış tarafı short rebate'tir ([[ben-shortrebate]]); temettü swap'ları ([[edx-divswap]]) temettü kısmını tek başına işlemeyi sağlar. İş akışı: temettüleri tahmin et → gerçekten karşılaştığın finansman ve ödünç oranlarını seç → forward'ı hesapla → vadeliyle karşılaştır. Maliyetlerden büyük bir fark cash-and-carry'dir, ama ancak hisseyi gerçekten ödünç alabiliyorsan.

## eq.hedge
en: Single-stock option books are often hedged in index units. [[sot-indexdelta]] converts a stock delta into index units through beta and the price ratio, and gamma through beta squared. The residual (idiosyncratic) risk stays; beta is an estimate, so check the hedge P/L against the stock P/L.
tr: Tek hisse opsiyon kitapları çoğunlukla endeks birimleriyle hedge edilir. [[sot-indexdelta]] hisse deltasını beta ve fiyat oranı üzerinden endeks birimine, gamma'yı ise beta karesiyle çevirir. Hisseye özgü risk kalır; beta bir tahmindir, hedge K/Z'sini hisse K/Z'siyle karşılaştır.

## eq.pnl
en: Two P/L mechanics that surprise people: an equity swap's net payment is performance minus financing on a schedule ([[edx-eqswap]]), and daily-rebalanced leveraged products lose to volatility even when the index ends flat ([[sot-letf]]) — the same volatility drag as Itô's \(-\tfrac12\sigma^2\) ([[nefm-ito]]).
tr: İnsanları şaşırtan iki K/Z mekaniği: hisse swap'ının net ödemesi, takvime bağlı performans eksi finansmandır ([[edx-eqswap]]); günlük yeniden dengelenen kaldıraçlı ürünler endeks yatay bitse bile volatiliteye kaybeder ([[sot-letf]]) — Itô'nun \(-\tfrac12\sigma^2\) terimiyle aynı volatilite sürüklenmesi ([[nefm-ito]]).

## eq.price
en: Neftci treats equity valuation like fixed income with fewer luxuries: discounted earnings at a CAPM rate ([[pfe-ddm]]) is the analyst's formula, highly sensitive to growth and premium. A convertible is priced by parts — bond plus n calls — which is why its yield sits below the coupon ([[pfe-convertible]]).
tr: Neftci hisse değerlemesini daha az lüksle sabit getiri gibi ele alır: CAPM faiziyle iskontolanmış kazançlar ([[pfe-ddm]]) analistin formülüdür ve büyüme ile prime çok duyarlıdır. Dönüştürülebilir parçalarıyla fiyatlanır — tahvil artı n call — getirisinin kuponun altında olmasının sebebi budur ([[pfe-convertible]]).

## eq.risk
en: Return per unit of risk depends on what you call risk. CAPM rewards only market risk ([[bou-capm]]); Sortino counts only downside ([[ben-sortino]]), better for skewed option strategies. Leverage changes the scale of everything: a futures position's return on margin ([[edx-futlev]]) is many times the cash return, in both directions.
tr: Risk birimi başına getiri, neye risk dediğine bağlıdır. CAPM yalnızca piyasa riskini ödüllendirir ([[bou-capm]]); Sortino yalnızca aşağı yönü sayar ([[ben-sortino]]), çarpık opsiyon stratejileri için daha iyidir. Kaldıraç her şeyin ölçeğini değiştirir: vadeli pozisyonun teminat getirisi ([[edx-futlev]]) nakit getirinin katlarıdır, iki yönde de.

## eq.volest
en: Earnings days break the "constant vol" picture. [[ben-jumpvol]] uses additive variance to separate the one-day jump from normal days and converts it into the expected move the options imply — the number to compare with the stock's historical reaction.
tr: Bilanço günleri "sabit vol" resmini bozar. [[ben-jumpvol]] toplanabilir varyansı kullanarak bir günlük sıçramayı normal günlerden ayırır ve opsiyonların ima ettiği beklenen harekete çevirir — hissenin tarihsel tepkisiyle karşılaştırılacak sayı.

## vol._
en: This is where most of the "dirty" formulas live. Learn them in pairs: the shortcut and the exact formula it approximates (rule of 16 ↔ √252, 0.4σ√T ↔ Black-Scholes). Every vol trade reduces to three questions: what does implied say (pricing), what is realised doing (measurement), and how does the hedged P/L turn the gap into money (P/L and risk).
tr: "Kirli" formüllerin çoğu burada yaşar. Onları çiftler halinde öğren: kısayol ve yaklaştırdığı tam formül (16 kuralı ↔ √252, 0,4σ√T ↔ Black-Scholes). Her vol işlemi üç soruya iner: implied ne söylüyor (fiyatlama), gerçekleşen ne yapıyor (ölçüm) ve hedge'li K/Z farkı nasıl paraya çeviriyor (K/Z ve risk).

## vol.price
en: Start with Black-Scholes ([[ben-bsm]]) and its carry-general form ([[sot-gbsm]]); in your head use 0.4σ√T ([[ben-atm04]]). Variance products: vol swaps sit below variance swaps by a convexity gap ([[ben-volconvexity]]); a variance strike can be estimated from ATM and skew ([[bou-varstrike]]); options on variance break even closer to the strike than options on vol ([[ben-varopt]]). Digitals are call-spread limits with a skew correction ([[bou-digital]]); a touch digital has a static upper bound ([[bou-amdigital]]). Practical frictions: early exercise ([[sot-earlyex]]), transaction costs raising break-even vol ([[tal-leland]]), and a directional view changing what an option is worth to you ([[spot-boness]]).
tr: Black-Scholes ([[ben-bsm]]) ve carry'de genel formuyla ([[sot-gbsm]]) başla; kafadan 0,4σ√T kullan ([[ben-atm04]]). Varyans ürünleri: vol swap'lar varyans swap'ların bir konveksite farkı kadar altındadır ([[ben-volconvexity]]); varyans strike'ı ATM ve skew'den tahmin edilir ([[bou-varstrike]]); varyans opsiyonları vol opsiyonlarından strike'a daha yakın başabaş olur ([[ben-varopt]]). Dijitaller skew düzeltmeli call-spread limitleridir ([[bou-digital]]); touch dijitalin statik üst sınırı vardır ([[bou-amdigital]]). Pratik sürtünmeler: erken kullanım ([[sot-earlyex]]), başabaş vol'ü yükselten işlem maliyetleri ([[tal-leland]]) ve yönlü görüşün opsiyonun senin için değerini değiştirmesi ([[spot-boness]]).

## vol.greeks
en: Two layers. Exact: peaks of gamma/theta/vega ([[sot-peaks]]), the gamma–theta–vega identities and the breakeven move ([[sot-gammatheta]]), second-order Greeks ([[sot-secondorder]]), gamma in tradeable units ([[ben-cashgamma]]), zero-delta straddle strike ([[ben-zerodelta]]), gamma rent ([[tal-alpha]]). Dirty: the whole ATM Greek sheet from σ√T ([[bou-atmmental]], [[sot-atmdelta]]) and theta's misbehaviour near expiry ([[sot-thetaexpiry]]). The trader's correction to all of them is shadow gamma ([[tal-shadowgamma]]): recompute with the vol you expect after the move.
tr: İki katman. Tam: gamma/theta/vega zirveleri ([[sot-peaks]]), gamma–theta–vega özdeşlikleri ve başabaş hareket ([[sot-gammatheta]]), ikinci derece Greek'ler ([[sot-secondorder]]), işlem yapılabilir birimde gamma ([[ben-cashgamma]]), sıfır deltalı straddle strike'ı ([[ben-zerodelta]]), gamma kirası ([[tal-alpha]]). Kirli: σ√T'den tüm ATM Greek tablosu ([[bou-atmmental]], [[sot-atmdelta]]) ve vadeye yakın theta'nın sapması ([[sot-thetaexpiry]]). Hepsine trader düzeltmesi gölge gamma'dır ([[tal-shadowgamma]]): hareketten sonra beklediğin vol ile yeniden hesapla.

## vol.hedge
en: Hedging quantities ([[bou-hedgeqty]]), when to rehedge given costs ([[sot-ww]]), and static equivalences: puts ↔ calls with forwards ([[tal-mirror]]), barriers ↔ risk reversals by symmetry ([[tal-symmetry]]), and variance ↔ a 1/K² strip of options ([[bou-varrep]]). The static ones are cheaper to run but rest on assumptions (no skew, no drift) — check them before relying on them.
tr: Hedge miktarları ([[bou-hedgeqty]]), maliyetler varken ne zaman yeniden hedge edileceği ([[sot-ww]]) ve statik eşdeğerlikler: forward'larla put ↔ call ([[tal-mirror]]), simetriyle bariyer ↔ risk reversal ([[tal-symmetry]]) ve varyans ↔ 1/K² ağırlıklı opsiyon dizisi ([[bou-varrep]]). Statik olanlar daha ucuz işler ama varsayımlara (skew yok, drift yok) dayanır — güvenmeden önce kontrol et.

## vol.pnl
en: The engine of vol trading: hedged P/L = ½Γ(move² − σ²dt) ([[ben-hedgedpnl]]), roughly vega × (implied − realised) over the life ([[sot-vegapnl]], [[ben-carry-diff]]). The daily explain ([[edx-pnlexplain]]) splits the day into theta, gamma, vega and delta. Skew trades make money from realised skew ([[ben-realskew]]) or from vol changes on each leg ([[spot-rrskew]]); plain strategies have simple breakevens ([[edx-strategies]]).
tr: Vol trading'in motoru: hedge'li K/Z = ½Γ(hareket² − σ²dt) ([[ben-hedgedpnl]]), ömür boyunca kabaca vega × (implied − gerçekleşen) ([[sot-vegapnl]], [[ben-carry-diff]]). Günlük açıklama ([[edx-pnlexplain]]) günü theta, gamma, vega ve delta'ya ayırır. Skew işlemleri gerçekleşen skew'den ([[ben-realskew]]) ya da her bacaktaki vol değişiminden ([[spot-rrskew]]) kazanır; düz stratejilerin basit başabaşları vardır ([[edx-strategies]]).

## vol.volest
en: Measuring realised vol well is half the trade. Shortcuts: rule of 16 ([[ben-rule16]]), vol ≈ 1.25 × average move ([[ben-mad]]) and its rule-of-20 form ([[sot-rule20]]). Estimators: close-to-close ([[ben-ccvol]]), swap-style zero-mean realised vol ([[ben-realvol]]) with additive variance ([[ben-addvar]]), range-based ([[ben-range]], [[tal-parkinsonratio]]), EWMA ([[ben-ewma]]) and GARCH ([[spot-garch]]). Always ask how noisy the number is ([[sot-volsampling]]) and correct rolling windows ([[sot-hodges]]). Skew is measured separately ([[ben-skewindex]], [[bou-skewmeasure]]).
tr: Gerçekleşen vol'ü iyi ölçmek işlemin yarısıdır. Kısayollar: 16 kuralı ([[ben-rule16]]), vol ≈ 1,25 × ortalama hareket ([[ben-mad]]) ve 20 kuralı formu ([[sot-rule20]]). Tahmin ediciler: kapanıştan kapanışa ([[ben-ccvol]]), swap tipi sıfır ortalamalı gerçekleşen vol ([[ben-realvol]]) ve toplanabilir varyans ([[ben-addvar]]), aralık tabanlı ([[ben-range]], [[tal-parkinsonratio]]), EWMA ([[ben-ewma]]) ve GARCH ([[spot-garch]]). Sayının ne kadar gürültülü olduğunu her zaman sor ([[sot-volsampling]]) ve kayan pencereleri düzelt ([[sot-hodges]]). Skew ayrıca ölçülür ([[ben-skewindex]], [[bou-skewmeasure]]).

## vol.arb
en: Model-free checks any price set must pass: lower bounds ([[sot-bounds]]), put-call parity ([[sot-pcp]]), butterfly convexity ([[sot-butterfly]]) and the full grid conditions ([[bou-surfacearb]]); across expiries total variance must grow ([[sot-minfwd]]); across strikes skew is capped by put-spread costs ([[ben-skewbound]]). Run them on every fitted surface before trading off it.
tr: Her fiyat setinin geçmesi gereken modelden bağımsız kontroller: alt sınırlar ([[sot-bounds]]), put-call paritesi ([[sot-pcp]]), kelebek konveksitesi ([[sot-butterfly]]) ve tam ızgara koşulları ([[bou-surfacearb]]); vadeler arası toplam varyans artmalı ([[sot-minfwd]]); strike'lar arası skew put-spread maliyetleriyle sınırlı ([[ben-skewbound]]). Üzerinden işlem yapmadan önce her uydurulmuş yüzeyde çalıştır.

## vol.conv
en: Unit conversions that matter daily: vega notional ↔ variance notional ([[ben-varswap]]), calendar days ↔ business days when pricing across weekends ([[tal-rule157]]), and strikes in standard deviations so short and long expiries compare ([[tal-scaledstrike]]).
tr: Günlük önemli birim dönüşümleri: vega nominali ↔ varyans nominali ([[ben-varswap]]), hafta sonları boyunca fiyatlarken takvim günü ↔ iş günü ([[tal-rule157]]) ve kısa ile uzun vadeler karşılaştırılsın diye standart sapma cinsinden strike'lar ([[tal-scaledstrike]]).

## vol.fwd
en: Forward vol comes from additive variance ([[ben-fwdvol]]); it prices forward-starting options and variance and shows where the term structure is rich or cheap. If the formula gives an imaginary number, the curve has a calendar arbitrage ([[sot-minfwd]]).
tr: Forward vol toplanabilir varyanstan gelir ([[ben-fwdvol]]); forward başlangıçlı opsiyon ve varyansı fiyatlar, vade yapısının nerede pahalı/ucuz olduğunu gösterir. Formül sanal sayı veriyorsa eğride takvim arbitrajı vardır ([[sot-minfwd]]).

## vol.model
en: Why surfaces look the way they do: shocks decay with √T across maturities ([[ben-sqrtT]]); uncertainty about vol alone creates fat tails and a smile ([[spot-mixkurt]]); option prices imply a full distribution ([[tal-density]]); and each model — local vol, Heston, jumps, Hull–White — explains a different feature ([[bou-models]]).
tr: Yüzeylerin neden öyle göründüğü: şoklar vadeler boyunca √T ile söner ([[ben-sqrtT]]); yalnızca vol hakkındaki belirsizlik kalın kuyruk ve smile yaratır ([[spot-mixkurt]]); opsiyon fiyatları tam bir dağılım ima eder ([[tal-density]]); ve her model — yerel vol, Heston, sıçramalar, Hull–White — farklı bir özelliği açıklar ([[bou-models]]).

## vol.risk
en: Risk numbers for option books: the noise of discrete hedging ([[ben-dischedge]]), how much to trust a short-vol hedge's maximum loss ([[spot-hedgeshort]]), vega weighting by maturity ([[sot-volbeta]]) and its matrix generalisation ([[tal-multivega]]), the weakness of delta-gamma VaR ([[tal-varequiv]]), and how long capital is tied up ([[tal-arbduration]]).
tr: Opsiyon kitapları için risk sayıları: kesikli hedge gürültüsü ([[ben-dischedge]]), short vol hedge'inin maksimum zararı ([[spot-hedgeshort]]), vadeye göre vega ağırlıklandırma ([[sot-volbeta]]) ve matris genellemesi ([[tal-multivega]]), delta-gamma VaR'ın zayıflığı ([[tal-varequiv]]) ve sermayenin ne kadar süre bağlı kaldığı ([[tal-arbduration]]).

## rates._
en: Fixed income is built from one object — the discount factor. Forwards, swap rates, FRAs, caps and swaptions are all ratios or weighted sums of discount factors, plus an option model where there is optionality. Conventions (compounding, day count) cause more real errors than models do.
tr: Sabit getiri tek bir nesneden kurulur — iskonto faktörü. Forward'lar, swap faizleri, FRA'lar, cap'ler ve swaption'lar iskonto faktörlerinin oranları ya da ağırlıklı toplamlarıdır; opsiyonellik varsa üstüne bir opsiyon modeli eklenir. Konvansiyonlar (bileşik, gün sayımı) modellerden daha çok gerçek hataya yol açar.

## rates.conv
en: Before any formula, make the rates comparable: yield conventions for the same price ([[pfe-yieldconv]]), discrete vs continuous compounding and doubling time ([[edx-tvm]]), annual vs semiannual equivalents and all-in cost ([[pfe-allin]]), simple money-market rates and forwards from discount factors ([[bou-zcforward]]), continuous forwards and yields ([[nefm-fwdcurve]]), and real vs nominal ([[bou-inflation]]).
tr: Herhangi bir formülden önce faizleri karşılaştırılabilir yap: aynı fiyat için getiri konvansiyonları ([[pfe-yieldconv]]), kesikli ve sürekli bileşik ile ikiye katlanma süresi ([[edx-tvm]]), yıllık ve yarı yıllık eşdeğerler ile toplam maliyet ([[pfe-allin]]), basit para piyasası faizleri ve iskonto faktörlerinden forward'lar ([[bou-zcforward]]), sürekli forward ve getiriler ([[nefm-fwdcurve]]) ve reel ile nominal ([[bou-inflation]]).

## rates.fwd
en: Locking future rates: forward rates from two deposits or bonds ([[pfe-fwdrate]]), repo as secured funding and its implied rate ([[pfe-repo]]), and box spreads as an option-market loan ([[sot-box]]).
tr: Gelecekteki faizleri kilitlemek: iki mevduat ya da tahvilden forward faizler ([[pfe-fwdrate]]), teminatlı fonlama olarak repo ve ima edilen faizi ([[pfe-repo]]) ve opsiyon piyasasından kredi olarak box spread'ler ([[sot-box]]).

## rates.price
en: Pricing ladder: bonds from discount factors ([[bou-bond]]); FRA settlement ([[bou-fra]]); swap rate as par yield and weighted forwards ([[pfe-swaprate]]); options on rates with Black ([[bou-black76]]) and swaptions with the annuity ([[pfe-swaption]]); a caplet as a bond put ([[nefm-caplet]]); payments at the "wrong" time need a convexity adjustment ([[pfe-inarrears]]); leveraged CMS notes ([[pfe-cmsspread]]).
tr: Fiyatlama merdiveni: iskonto faktörlerinden tahviller ([[bou-bond]]); FRA ödemesi ([[bou-fra]]); par getiri ve ağırlıklı forward olarak swap faizi ([[pfe-swaprate]]); Black ile faiz opsiyonları ([[bou-black76]]) ve annuite ile swaption'lar ([[pfe-swaption]]); tahvil put'u olarak caplet ([[nefm-caplet]]); "yanlış" zamanda ödemeler konveksite düzeltmesi ister ([[pfe-inarrears]]); kaldıraçlı CMS notları ([[pfe-cmsspread]]).

## rates.greeks
en: Rate sensitivity: duration plus convexity for bonds ([[bou-duration]]), PV01/DV01 for swaps and bond hedging ([[pfe-pv01]]).
tr: Faiz duyarlılığı: tahviller için durasyon artı konveksite ([[bou-duration]]), swap'lar ve tahvil hedge'i için PV01/DV01 ([[pfe-pv01]]).

## rates.hedge
en: Hedging tools: short-rate futures with constant DV01 ([[pfe-edfutures]]), duration-matching with two bonds ([[pfe-immunize]]), and tailing futures against forwards ([[tal-tailing]]).
tr: Hedge araçları: sabit DV01'li kısa faiz vadelileri ([[pfe-edfutures]]), iki tahville durasyon eşleme ([[pfe-immunize]]) ve vadelileri forward'lara karşı tailing ([[tal-tailing]]).

## rates.model
en: Short-rate models produce whole curves: Vasicek/CIR closed forms ([[pfe-vasicek]]) and the BDT tree calibrated to bonds and cap vols ([[pfe-bdt]]). The market price of risk ties them together ([[nefm-bondmpr]]).
tr: Kısa faiz modelleri tüm eğrileri üretir: Vasicek/CIR kapalı formları ([[pfe-vasicek]]) ve tahvillere ve cap vol'lerine kalibre edilen BDT ağacı ([[pfe-bdt]]). Riskin piyasa fiyatı hepsini birbirine bağlar ([[nefm-bondmpr]]).

## rates.arb
en: One market price of risk for every bond: two bonds hit by the same shock can be made riskless, which pins the excess return per unit of risk ([[nefm-bondmpr]]).
tr: Her tahvil için tek risk piyasa fiyatı: aynı şokla vurulan iki tahvil risksiz hale getirilebilir, bu da risk birimi başına fazla getiriyi sabitler ([[nefm-bondmpr]]).

## rates.pnl
en: Carry is not the whole story: convergence adds the roll-down along the curve ([[tal-convergence]]).
tr: Carry tüm hikâye değildir: yakınsama, eğri boyunca aşağı kaymayı ekler ([[tal-convergence]]).

## fx._
en: A currency behaves like a stock paying its own interest rate as a dividend. That single idea gives the forward, the option formula, the delta conventions and the quanto adjustments. Watch quote direction (domestic per foreign) and money-market conventions.
tr: Bir para birimi, kendi faizini temettü olarak ödeyen bir hisse gibi davranır. Bu tek fikir forward'ı, opsiyon formülünü, delta konvansiyonlarını ve quanto düzeltmelerini verir. Kotasyon yönüne (yabancı başına yerli) ve para piyasası konvansiyonlarına dikkat et.

## fx.fwd
en: Covered interest parity in continuous form ([[bou-fxfwd]]) and in the market's simple-rate form ([[tal-fxfwdmm]]). Mixing day bases is a classic few-pip error.
tr: Sürekli formda ([[bou-fxfwd]]) ve piyasanın basit faiz formunda ([[tal-fxfwdmm]]) karşılanmış faiz paritesi. Gün bazlarını karıştırmak klasik birkaç pip'lik hatadır.

## fx.price
en: Garman–Kohlhagen ([[bou-gk]]); quanto and composite adjustments for cross-currency payoffs ([[ben-composite]], [[pfe-quanto]]); and early exercise when one currency yields much more ([[tal-earlyex]]).
tr: Garman–Kohlhagen ([[bou-gk]]); çapraz para birimi ödemeleri için quanto ve composite düzeltmeleri ([[ben-composite]], [[pfe-quanto]]); ve bir para birimi çok daha fazla getirdiğinde erken kullanım ([[tal-earlyex]]).

## fx.greeks
en: Spot, forward and futures deltas differ by carry factors; hedge in the instrument you actually trade ([[tal-delta]]).
tr: Spot, forward ve vadeli deltaları carry çarpanlarıyla farklılaşır; gerçekte işlem yaptığın araçla hedge et ([[tal-delta]]).

## fx.conv
en: Smile quotes: ATM, risk reversal and butterfly convert to wing vols ([[pfe-rrbf]]) — check whether the butterfly is quoted full or half.
tr: Smile kotasyonları: ATM, risk reversal ve butterfly kanat vol'lerine çevrilir ([[pfe-rrbf]]) — butterfly'ın tam mı yarım mı kote edildiğini kontrol et.

## fx.rv
en: Three FX vols imply a correlation for free ([[bou-fxcorr]]), turning correlation risk into hedgeable vega.
tr: Üç FX vol'ü bedavaya bir korelasyon ima eder ([[bou-fxcorr]]); korelasyon riskini hedge edilebilir vega'ya çevirir.

## credit._
en: Credit formulas answer one question from different angles: how much is default risk worth? The spread over swaps, the CDS premium and the default probability are linked by the credit triangle; tranches and correlation spread that risk unevenly.
tr: Kredi formülleri tek bir soruyu farklı açılardan yanıtlar: temerrüt riski ne kadar eder? Swap üzerindeki spread, CDS primi ve temerrüt olasılığı kredi üçgeniyle bağlıdır; tranşlar ve korelasyon bu riski eşitsiz dağıtır.

## credit.price
en: Strip the risk-free part with a swap to see the credit spread, asset swap spread and Z-spread ([[pfe-assetswap]]); convert spreads to default probabilities and mark CDS ([[pfe-credittriangle]]).
tr: Kredi spread'ini, asset swap spread'ini ve Z-spread'i görmek için risksiz kısmı bir swap'la çıkar ([[pfe-assetswap]]); spread'leri temerrüt olasılıklarına çevir ve CDS'i değerle ([[pfe-credittriangle]]).

## credit.hedge
en: When CDS is illiquid, deep OTM puts can stand in for jump-to-default protection ([[ben-putcds]]).
tr: CDS likit değilken derin OTM put'lar temerrüde sıçrama korumasının yerini tutabilir ([[ben-putcds]]).

## credit.rv
en: Capital structure and correlation: equity vol as levered asset vol ([[ben-merton]]); tranche spreads and default correlation ([[pfe-tranche]]).
tr: Sermaye yapısı ve korelasyon: kaldıraçlı varlık vol'ü olarak hisse vol'ü ([[ben-merton]]); tranş spread'leri ve temerrüt korelasyonu ([[pfe-tranche]]).

## cmdty._
en: Commodity forwards add storage and the convenience yield to financing; backwardation is not mispricing when the physical cannot be borrowed.
tr: Emtia forward'ları finansmana depolama ve kolaylık getirisini ekler; fiziksel ödünç alınamıyorsa backwardation fiyatlama hatası değildir.

## cmdty.fwd
en: Cost of carry with storage, insurance and convenience yield ([[bou-commodity]], [[nefm-fwdstorage]]); back out the implied convenience yield from the futures curve.
tr: Depolama, sigorta ve kolaylık getirisiyle taşıma maliyeti ([[bou-commodity]], [[nefm-fwdstorage]]); vadeli eğrisinden ima edilen kolaylık getirisini çıkar.

## multi._
en: Multi-asset and structured payoffs are built from vanillas plus correlation. Ask two questions of every structure: what option is the investor selling to fund the coupon, and which way does correlation (or dispersion) move its value?
tr: Çok varlıklı ve yapılandırılmış ödemeler vanillalar artı korelasyondan kurulur. Her yapıya iki soru sor: yatırımcı kuponu finanse etmek için hangi opsiyonu satıyor ve korelasyon (ya da dispersiyon) değerini hangi yöne oynatıyor?

## multi.price
en: Protected notes (zero-coupon + call, [[edx-note]]) and yield enhancement (bond + sold put, [[bou-revcon]]); autocallables ([[bou-autocall]]), cliquets ([[bou-cliquet]]), range accruals ([[bou-rangeaccrual]]); barriers ([[bou-barrierparity]], [[pfe-doc]]); choosers ([[pfe-chooser]]), Asians ([[edx-asian]]), contingent premium ([[ben-contingent]]); spread options ([[ben-margrabe]]) and copula-priced hybrids ([[bou-copula]]).
tr: Korumalı notlar (sıfır kupon + call, [[edx-note]]) ve getiri artırma (tahvil + satılmış put, [[bou-revcon]]); autocallable'lar ([[bou-autocall]]), cliquet'ler ([[bou-cliquet]]), range accrual'lar ([[bou-rangeaccrual]]); bariyerler ([[bou-barrierparity]], [[pfe-doc]]); chooser'lar ([[pfe-chooser]]), Asya tipleri ([[edx-asian]]), koşullu prim ([[ben-contingent]]); spread opsiyonları ([[ben-margrabe]]) ve kopulayla fiyatlanan hibritler ([[bou-copula]]).

## multi.rv
en: Correlation as a tradeable: implied correlation from index and member vols ([[ben-impcorr]]), correlation swaps and dispersion P/L ([[ben-corrswap]]), and the basket variance underneath ([[bou-portvar]]).
tr: İşlem yapılabilir bir şey olarak korelasyon: endeks ve bileşen vol'lerinden implied korelasyon ([[ben-impcorr]]), korelasyon swap'ları ve dispersiyon K/Z'si ([[ben-corrswap]]) ve alttaki sepet varyansı ([[bou-portvar]]).

## multi.arb
en: max + min = sum: best-of and worst-of options are tied to the vanillas by parity ([[bou-worstbest]]).
tr: max + min = toplam: best-of ve worst-of opsiyonlar pariteyle vanillalara bağlıdır ([[bou-worstbest]]).

## multi.risk
en: Dynamic protection without options: CPPI's floor, cushion and multiplier, and the gap risk of a jump ([[pfe-cppi]]).
tr: Opsiyonsuz dinamik koruma: CPPI'nin tabanı, yastığı ve çarpanı ve bir sıçramanın boşluk riski ([[pfe-cppi]]).

## quant._
en: The toolkit behind all the other sections: how prices are expectations under a measure, how to compute them (trees, Monte Carlo, PDE grids), and how to size bets when the edge is uncertain.
tr: Diğer tüm bölümlerin arkasındaki araç kutusu: fiyatların bir ölçü altında beklenen değer olması, nasıl hesaplanacakları (ağaçlar, Monte Carlo, kısmi diferansiyel denklem ızgaraları) ve avantaj belirsizken bahis büyüklüğünün nasıl belirleneceği.

## quant.price
en: From state prices ([[nefm-statecall]], [[pfe-stateprices]]) to trees ([[sot-binomial]]), simulation ([[pfe-montecarlo]]), PDE grids ([[nefm-fdm]]) and optimal stopping for American features ([[nefm-stopping]]).
tr: Durum fiyatlarından ([[nefm-statecall]], [[pfe-stateprices]]) ağaçlara ([[sot-binomial]]), simülasyona ([[pfe-montecarlo]]), kısmi diferansiyel denklem ızgaralarına ([[nefm-fdm]]) ve Amerikan özellikleri için optimal durmaya ([[nefm-stopping]]).

## quant.model
en: The calculus: Itô ([[nefm-ito]], [[tal-ito]]), geometric Brownian motion ([[nefm-gbm]]), change of measure ([[nefm-girsanov]]), the expectation–PDE bridge ([[nefm-feynmankac]]) and Bayesian updating for market making ([[sot-bayes]]).
tr: Hesap: Itô ([[nefm-ito]], [[tal-ito]]), geometrik Brown hareketi ([[nefm-gbm]]), ölçü değişimi ([[nefm-girsanov]]), beklenen değer–denklem köprüsü ([[nefm-feynmankac]]) ve piyasa yapıcılık için Bayes güncellemesi ([[sot-bayes]]).

## quant.risk
en: Sizing and judging: Kelly in discrete ([[sot-kelly]]) and continuous form with its estimation error ([[spot-kellycont]]), fractional Kelly and stop/target odds ([[spot-fractional]]), skew-aware Sharpe ([[spot-gsr]]); quick statistical rules ([[spot-pert]], [[spot-rule3]]); rare events ([[nefm-poisson]]); and luck in P/L ([[tal-arcsine]]).
tr: Büyüklük ve değerlendirme: kesikli ([[sot-kelly]]) ve tahmin hatasıyla sürekli formda Kelly ([[spot-kellycont]]), kesirli Kelly ve stop/hedef olasılıkları ([[spot-fractional]]), çarpıklığı dikkate alan Sharpe ([[spot-gsr]]); hızlı istatistik kuralları ([[spot-pert]], [[spot-rule3]]); nadir olaylar ([[nefm-poisson]]); ve K/Z'de şans ([[tal-arcsine]]).

## quant.volest
en: Shape of distributions beyond vol ([[sot-moments]]) and a five-sample confidence trick for medians ([[spot-rule5]]).
tr: Vol'ün ötesinde dağılım şekli ([[sot-moments]]) ve medyan için beş örnekli güven hilesi ([[spot-rule5]]).

## quant.rv
en: Correlation and R² — and why you should always plot the data ([[sot-correl]]).
tr: Korelasyon ve R² — ve veriyi neden her zaman çizmen gerektiği ([[sot-correl]]).
