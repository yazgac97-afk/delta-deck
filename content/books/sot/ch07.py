CHAPTER = {"no": 7, "pages": "117–136",
           "title": {"tr": "Volatilite tahmini: ölçme ve öngörme", "en": "Volatility estimation: measuring and forecasting"}}

def C(id, t, src, q, a, d, ex=None, img=None):
    out = dict(id=id, t=t, src=src, q=q, a=a, d=d)
    if ex: out["ex"] = ex
    if img: out["img"] = img
    return out

def dd(tr, en):
    return {"tr": tr, "en": en}

CARDS = [
    C("sot-07-001", "atom", "117–118",
      ("Sinclair etkin piyasa teorisini neden 'küresel dünya teorisine' benzetir? İyi trader bu teoriyle nasıl ilişki kurar?",
       "Why does Sinclair liken the efficient market theory to the 'spherical earth theory'? How does a good trader relate to it?"),
      ("Dünya tam küre değil ama yeterince uzaktan küre gibi görünür; düz dünya teorisinden çok daha iyi ve dünya etrafında uçmak gibi işlere yaradı. Ama teoriye körü körüne inanan pilot bizi tehlikeye atar: teorisinde dağlar gibi 'anomalilere' yer yok. "
       "Etkin piyasa da öyle: başlangıç noktası olarak arbitrajsızlıkla vadeli ve opsiyon fiyatlamayı sağladı. İyi trader piyasaların tamamen etkin olmadığını tartışmakla uğraşmadan, teoriden <b>küçük sapmaları istismar ederek</b> para kazanır. (Akademisyenlere göre getiriler öngörülemez; tartışmalar ateist-köktendinci kavgasına dönebilir.)",
       "The earth isn't a perfect sphere but looks spherical from far enough; it beats the flat-earth theory and lets us do useful things like flying around the world. But a pilot who blindly believed it would endanger us: the theory has no room for 'anomalies' like mountains. "
       "Efficient markets likewise: as a starting point it gave us no-arbitrage pricing of futures and options. A good trader makes money <b>exploiting small deviations</b> from it, without arguing that markets are totally inefficient. (Academics hold returns are unpredictable; the debates can resemble atheists vs fundamentalists.)"),
      dd({"intu": "Teori haritadır; para, haritada olmayan tepelerde kazanılır.", "simple": "Etkin piyasa ≈ doğru; kâr küçük sapmalarda.",
          "use": "Bir stratejinin dayandığı 'anomaliyi' net tanımlamak için.", "hook": "'Dünya küre, ama dağlar var.'"},
         {"intu": "Theory is a map; money is made on the hills the map leaves out.", "simple": "Efficient markets ≈ right; profit is in small deviations.",
          "use": "To define clearly which 'anomaly' a strategy relies on.", "hook": "'The earth is round, but mountains exist.'"})),
    C("sot-07-002", "zorlayici", "118",
      ("Getiriler neden neredeyse tamamen öngörülemez? Aynı argüman volatilite tahmini için neden daha zayıftır?",
       "Why are returns almost perfectly unpredictable? Why is the same argument weaker for volatility prediction?"),
      ("Sömürülebilir desen olsaydı akıllı trader'lar kullanır ve anomali yok olurdu: 100$'daki hissenin 105$'a çıkacağını bilenler 105$'a kadar alır; tahminleri gerçekleşir ve tahmin değersizleşir. Kâr güdüsü öngörülebilirliği yok eder. "
       "Volatilitede doğru tahmin ile kârlılık arasındaki bağ <b>çok daha zayıf</b>: gerçekleşen volatiliteyi doğru tahmin edip opsiyon trading'inde ciddi para kaybetmek mümkün → akıllı trader argümanı daha az ikna edici. "
       "Varyans swapları piyasayı daha etkin yapmalı ama kitap döneminde likit değil ve bankalar arası (orta büyüklükte hedge fonlar bile işlem/takas etmekte zorlanır). VIX futures işe yaramaz: implied vol üzerine, gerçekleşen vol üzerine değil.",
       "If there were exploitable patterns, smart traders would trade them away: those who know a $100 stock will reach $105 buy until it's at $105; their prediction comes true and becomes worthless. The profit motive eliminates predictability. "
       "For volatility the link between a correct prediction and profit is <b>far weaker</b>: you can predict realized vol correctly and still lose a lot trading options → the smart-trader argument is less persuasive. "
       "Variance swaps should make the market more efficient but in the book era were illiquid and interbank (even moderately large hedge funds struggled to trade/clear them). VIX futures don't help: they are on implied vol, not future realized vol."),
      dd({"intu": "Doğru tahmini kâra çevirmek zorsa, tahmin fırsatı uzun yaşar.", "simple": "Getiri: arbitraj edilmiş. Vol: tahmin-kâr bağı zayıf → fırsat kalır.",
          "use": "Vol tahminine neden emek harcamaya değdiğini savunmak için.", "hook": "'Doğru vol tahmini bile kaybettirebilir; bu yüzden fırsat yaşar.'"},
         {"intu": "If turning a right forecast into profit is hard, the forecasting opportunity lives longer.", "simple": "Returns: arbitraged away. Vol: weak forecast-profit link → opportunity remains.",
          "use": "To justify investing effort in vol forecasting.", "hook": "'Even a right vol call can lose; that's why the edge survives.'"})),
    C("sot-07-003", "atom", "118–119",
      ("Volatilite neden doğrudan gözlenemez? Bu, volatilite tahminini neden kârlı yapabilir? En basit kaba tahminler nedir?",
       "Why is volatility not directly observable? Why can that make volatility prediction profitable? What are the simplest rough forecasts?"),
      ("Fiyat gözlenir (alış, satış, son fiyat; eski, geniş ya da küçük olabilir ama gerçek). Volatilite bir ortalamadan ortalama sapma olarak tanımlanır; ortalama dönemi belirtmek gerekir; '<b>tek bir volatilite</b>' yok. "
       "Birçok tahmin yöntemi var (farklı dönemlerin kapanışları, günlük aralıklar, açılış/kapanış/yüksek/düşük kombinasyonları) ama hepsi tahmin; anlık volatilite gözlenemez, kendini göstermek için zaman ister. Vol tahmin sanatının büyük kısmı dikkatli ölçüm; getiri tahmininde böyle bir sorun yok. "
       "Zor bir problem olduğu için kârlı olabilir. Kaba tahminler şaşırtıcı derecede kolay: yarınki volatilite bugünküyle aynı; çok uzun vadeli volatilite her zaman neyse o; arası enterpolasyon.",
       "Price is observable (bid, ask, last; possibly stale, wide or small, but real). Volatility is defined as an average deviation from another average; you must specify the averaging period; there is <b>no such thing as 'the' volatility</b>. "
       "There are many estimators (closes over different periods, daily ranges, combinations of open/close/high/low), all just estimates; instantaneous volatility is unobservable and needs time to manifest. Much of the art is careful measurement; return prediction has no such issue. "
       "Being a hard problem is why it can be profitable. Rough forecasts are surprisingly easy: tomorrow's vol = today's; very long-term vol = what it always has been; in between, interpolate."),
      dd({"intu": "Ölçemediğin şeyi tahmin edemezsin; vol'de iş ölçümle başlar.", "simple": "Vol = tahmin edilen, gözlenmeyen büyüklük.",
          "use": "Bir vol sayısını görünce 'hangi tahminci, hangi pencere?' diye sormak için.", "hook": "'Tek bir volatilite yoktur.'"},
         {"intu": "You can't forecast what you can't measure; with vol the work starts with measurement.", "simple": "Vol = an estimated, unobserved quantity.",
          "use": "To ask 'which estimator, which window?' whenever you see a vol number.", "hook": "'There is no such thing as THE volatility.'"})),
    C("sot-07-004", "formul", "119",
      ("Volatilitenin standart tanımı nedir? Varyans ve log getiri formüllerini yaz.",
       "What is the standard definition of volatility? Write the variance and log-return formulas."),
      ("Volatilite = varyansın karekökü. \\[s^2 = \\frac{1}{N}\\sum_{i=1}^{N}(x_i - \\bar{x})^2, \\qquad x_i = \\ln\\frac{S_i}{S_{i-1}}, \\qquad \\bar{x} = \\frac{1}{N}\\sum_{i=1}^{N}x_i\\]",
       "Volatility = the square root of the variance. \\[s^2 = \\frac{1}{N}\\sum_{i=1}^{N}(x_i - \\bar{x})^2, \\qquad x_i = \\ln\\frac{S_i}{S_{i-1}}, \\qquad \\bar{x} = \\frac{1}{N}\\sum_{i=1}^{N}x_i\\]"),
      dd({"intu": "Volatilite, getirilerin ortalamalarından tipik uzaklığı.", "simple": "Log getiri al, ortalamadan sapmaların karesinin ortalaması, karekök.",
          "sym": [["x_i", "i. dönemin log getirisi"], ["\\bar{x}", "ortalama log getiri"], ["N", "örneklem büyüklüğü"]],
          "use": "Kendi tarihsel vol hesabını doğru kurmak için.", "hook": "'Log getiri → sapma² → ortalama → kök.'"},
         {"intu": "Volatility is the typical distance of returns from their average.", "simple": "Take log returns, average the squared deviations, square root.",
          "sym": [["x_i", "log return of period i"], ["\\bar{x}", "mean log return"], ["N", "sample size"]],
          "use": "To set up your own historical vol calculation correctly.", "hook": "'Log return → deviation² → average → root.'"})),
    C("sot-07-005", "varyasyon", "119–120",
      ("Neden log getiri kullanılır? Fiyat serisi 100; 99; 104,94; 115,43 için basit ortalama getiri, toplam getiri ve log getiri toplamını karşılaştır.",
       "Why use log returns? For the price series 100; 99; 104.94; 115.43 compare the simple mean return, total return and the sum of log returns."),
      ("100 → 99 değişimi: basit −1$, yüzde −%1, log \\(\\ln(99/100) = -0{,}0100503\\). Günlük getiriler −%1, %6, %10 → ortalama %5; ama üç günde 115,43 → toplam getiri <b>%15,43</b> (\\(\\prod(1 + r_i) - 1\\)). "
       "Log getiriler −0,0100503; 0,0582689; 0,0953101 → toplam 0,1435287 → \\(100e^{0{,}1435287} = 115{,}43\\). Log getirilerde N dönemlik getiri <b>sadece toplanarak</b> bulunur; küçük getirilerde loglar yüzdelere yakın ama çok daha düzgün bileşir.",
       "100 → 99: simple −$1, percentage −1%, log \\(\\ln(99/100) = -0.0100503\\). Daily returns −1%, 6%, 10% → mean 5%; yet after three days we have 115.43 → total return <b>15.43%</b> (\\(\\prod(1 + r_i) - 1\\)). "
       "Log returns −0.0100503; 0.0582689; 0.0953101 → sum 0.1435287 → \\(100e^{0.1435287} = 115.43\\). With logs the N-period return is <b>simply the sum</b>; for small returns logs ≈ percentages but compound far more nicely."),
      dd({"intu": "Log getiriler toplanır, yüzde getiriler çarpılır.", "simple": "Toplam log getiri = ln(son/ilk).",
          "steps": ["\\(\\ln(99/100) = -0{,}01005\\).", "\\(\\ln(104{,}94/99) = 0{,}05827\\).", "\\(\\ln(115{,}43/104{,}94) = 0{,}09531\\).", "Toplam 0,14353 → \\(e^{0{,}14353} = 1{,}1543\\)."],
          "use": "Çok dönemli getiri ve vol ölçeklemesini (√T) tutarlı yapmak için.", "hook": "'Log toplanır, yüzde çarpılır.'"},
         {"intu": "Log returns add; percentage returns multiply.", "simple": "Total log return = ln(last/first).",
          "steps": ["\\(\\ln(99/100) = -0.01005\\).", "\\(\\ln(104.94/99) = 0.05827\\).", "\\(\\ln(115.43/104.94) = 0.09531\\).", "Sum 0.14353 → \\(e^{0.14353} = 1.1543\\)."],
          "use": "To keep multi-period returns and vol scaling (√T) consistent.", "hook": "'Logs add, percentages multiply.'"})),
    C("sot-07-006", "formul", "120–122 (Tablo 7.1)",
      ("Ekim 2008 MSFT kapanışlarından (22 log getiri) günlük volatilite nasıl hesaplanır? Ortalamayı sıfır almak ve N−1 düzeltmesi sonucu nasıl değiştirir? Yıllıklandırılmış volatilite nedir?",
       "From MSFT's October 2008 closes (22 log returns), how is daily volatility computed? How do a zero mean and the N−1 correction change it? What is the annualized vol?"),
      ("Ortalamadan sapmaların karelerinin toplamı 0,071336 → \\(\\sqrt{0{,}071336/22} = 0{,}0569\\). Finansal serilerde ortalama getiriyi (drift) varyanstan ayırmak çok zor ve küçük örneklemde gürültülü → <b>ortalama sıfır alınır</b> (sıfır drift iddiası değil, gürültüyü azaltmak): \\[s^2 = \\frac{1}{N}\\sum x_i^2\\] → 0,0575. "
       "Popülasyon varyansı için \\(\\sigma^2 = \\frac{N}{N - 1}s^2\\) → 0,0588. Yıllık: \\(0{,}0588 \\times \\sqrt{252} = 0{,}933\\) (%93,3). Bazı kaynaklar örneklem varyansını doğrudan \\(N - 1\\) ile tanımlar (Excel VAR); hangisi olduğunu her zaman kontrol et.",
       "The sum of squared deviations from the mean is 0.071336 → \\(\\sqrt{0.071336/22} = 0.0569\\). In financial series the mean return (drift) is very hard to separate from variance and noisy in small samples → <b>set the mean to zero</b> (not a zero-drift claim, just less noise): \\[s^2 = \\frac{1}{N}\\sum x_i^2\\] → 0.0575. "
       "For the population variance \\(\\sigma^2 = \\frac{N}{N - 1}s^2\\) → 0.0588. Annualized: \\(0.0588 \\times \\sqrt{252} = 0.933\\) (93.3%). Some define the sample variance directly with \\(N - 1\\) (Excel VAR); always check which."),
      ex=("Python kontrolü: tablodaki 22 getiriden \\(0{,}05694\\), \\(0{,}05747\\), \\(0{,}05882\\) ve yıllık 0,9337 (kitapla aynı).",
          "Python check: from the table's 22 returns \\(0.05694\\), \\(0.05747\\), \\(0.05882\\) and annual 0.9337 (matches the book)."),
      d=dd({"intu": "Kısa örneklemde ortalamayı tahmin etmek, varyans tahminine gürültü ekler; sıfır almak daha temiz.", "simple": "Sıfır ortalama, N−1 düzeltmesi, ×√252.",
            "sym": [["\\sqrt{252}", "işlem günü yıllıklandırma çarpanı"], ["N/(N - 1)", "örneklem → popülasyon düzeltmesi"]],
            "steps": ["\\(\\sum x_i^2 / 22\\) → 0,0575 günlük.", "\\(\\times \\sqrt{22/21}\\) → 0,0588.", "\\(\\times \\sqrt{252}\\) → 0,933."],
            "use": "VİOP dayanaklarının tarihsel vol'ünü kendi tablonda doğru hesaplamak için.", "hook": "'Ortalama sıfır, N−1, kök 252.'"},
           {"intu": "Estimating the mean in a short sample adds noise to the variance estimate; zero is cleaner.", "simple": "Zero mean, N−1 correction, ×√252.",
            "sym": [["\\sqrt{252}", "trading-day annualization factor"], ["N/(N - 1)", "sample → population correction"]],
            "steps": ["\\(\\sum x_i^2 / 22\\) → 0.0575 daily.", "\\(\\times \\sqrt{22/21}\\) → 0.0588.", "\\(\\times \\sqrt{252}\\) → 0.933."],
            "use": "To compute historical vol of your underlyings correctly in your own sheet.", "hook": "'Zero mean, N−1, root 252.'"})),
    C("sot-07-007", "atom", "122",
      ("Volatilite nasıl yıllıklandırılır? Günlük ve haftalık volatilite için çarpanlar nedir?",
       "How is volatility annualized? What are the factors for daily and weekly volatility?"),
      ("Tahmin edilen volatilite, yıldaki dönem sayısının karekökü ile çarpılır. ABD hisseleri genelde yılda <b>252 gün</b> işlem görür (her yıl tam bu değil; örneğin bir başkanın ölümü piyasayı bir gün kapatır) → günlük vol × \\(\\sqrt{252}\\). Haftalık vol × \\(\\sqrt{52}\\).",
       "Multiply the estimated volatility by the square root of the number of periods in a year. US equities generally trade <b>252 days</b> a year (not exactly every year; e.g. a president's death closes markets for a day) → daily vol × \\(\\sqrt{252}\\). Weekly vol × \\(\\sqrt{52}\\)."),
      dd({"intu": "Varyans zamanla doğrusal büyür, volatilite karekökle.", "simple": "Yıllık vol = dönem vol × √(yıldaki dönem sayısı).",
          "use": "Günlük hareketi yıllık vol'e (ve tersine) çevirmek için: %1 günlük ≈ %16 yıllık.", "hook": "'Kök 252, kök 52.'"},
         {"intu": "Variance grows linearly with time, volatility with the square root.", "simple": "Annual vol = period vol × √(periods per year).",
          "use": "To convert daily moves to annual vol and back: 1% daily ≈ 16% annual.", "hook": "'Root 252, root 52.'"})),
    C("sot-07-008", "formul", "122–123",
      ("Fiyat serisinde temettü ya da bölünme varsa neden düzeltme gerekir? %3'lük temettü düşüşü yıllık bazda neye benzer? İki düzeltme yöntemi nedir?",
       "Why must a price series be adjusted for dividends or splits? What does a 3% ex-dividend drop look like annualized? What are the two adjustment methods?"),
      ("Temettü kesimi volatilite yokken varmış gibi gösterir: fiyat temettü kadar düşer ama hissedarın serveti değişmez. Düzeltilmezse tahmin ciddi yanlış olabilir: %3 düşüş yıllık bazda \\(0{,}03\\sqrt{252} \\approx\\) <b>%48</b>'lik hareket gibi görünür. "
       "(1) Temettüyü kesim öncesi fiyatlardan <b>çıkar</b>: kesim öncesi mutlak değişimler aynı kalır ama çok temettülü serilerde negatif 'fiyat' çıkabilir. (2) Daha iyisi: yüzde değişimleri koruyan bir <b>çarpan</b>: \\(1 - \\text{temettü}/\\text{fiyat}\\); kesim öncesi fiyatlar bununla çarpılır ('geriye düzeltme'). İleriye düzeltme de mümkün: o zaman güncel fiyat düzeltilmiş fiyatla aynı olmaz.",
       "An ex-dividend drop looks like volatility where there was none: the price falls by the dividend but the holder's wealth is unchanged. Unadjusted, the estimate can be badly wrong: a 3% drop looks like a \\(0.03\\sqrt{252} \\approx\\) <b>48%</b> annualized move. "
       "(1) <b>Subtract</b> the dividend from pre-ex prices: absolute changes before the ex-date stay the same, but with many dividends you can get negative 'prices'. (2) Better: a <b>factor</b> that preserves percentage changes: \\(1 - \\text{dividend}/\\text{price}\\), multiplying pre-ex prices ('backward adjustment'). Forward adjustment is possible too, but then the current price won't equal the adjusted price."),
      dd({"intu": "Temettü bir fiyat 'hareketi' değil, cepten cebe transfer.", "simple": "Çarpanla geriye düzelt: yüzde getiriler korunur.",
          "sym": [["1 - D/S", "geriye düzeltme çarpanı"]],
          "use": "BİST hisselerinde temettü/bedelsiz sonrası tarihsel vol'ün şişmesini önlemek için.", "hook": "'%3 temettü = sahte %48 vol.'"},
         {"intu": "A dividend isn't a price 'move' but a transfer from one pocket to another.", "simple": "Backward-adjust with a factor: percentage returns are preserved.",
          "sym": [["1 - D/S", "backward adjustment factor"]],
          "use": "To stop historical vol inflating after dividends/bonus issues on equities.", "hook": "'3% dividend = fake 48% vol.'"})),
    C("sot-07-009", "atom", "123",
      ("İstatistikte 'yanlılık' (bias) ve 'etkinlik' (efficiency) nedir? Yansız bir tahminci neden kötü olabilir?",
       "What are 'bias' and 'efficiency' in statistics? Why can an unbiased estimator still be poor?"),
      ("<b>Yanlılık</b>: tahmincinin beklenen değeri ile gerçek parametre arasındaki fark; sürekli fazla ya da eksik tahmin eden yanlıdır (çoğu mekanik saat biraz ileri gider → süre için yanlı tahminci). İstatistikte yanlı olmak eleştiri sayılmayabilir. "
       "Yansız bir tahminci kesin değil: bazen çok yüksek, bazen çok düşük çıkıp ortalamada doğru olabilir, yine de kötü. Sistematik olarak çok küçük fazla tahmin yapan hafif yanlı bir tahminci çok daha faydalı olabilir. "
       "<b>Etkinlik</b>: tahmincinin örneklemden örnekleme ne kadar istikrarlı olduğu (örnekleme hatasına ne kadar az eğilimli); daha etkin = daha kesin, aynı kesinlik için daha az veri.",
       "<b>Bias</b>: the difference between an estimator's expected value and the true parameter; one that consistently over- or underestimates is biased (most mechanical watches run a little fast → biased estimators of duration). Being biased isn't necessarily a criticism in statistics. "
       "An unbiased estimator isn't necessarily accurate: sometimes far too high, sometimes far too low, right on average, yet poor. A slightly biased one that systematically overestimates by very little can be far more useful. "
       "<b>Efficiency</b>: how stable an estimator is from sample to sample (how little sampling error); more efficient = more precise, needing fewer data points for the same precision."),
      dd({"intu": "Hafif ileri giden ama hep aynı oranda giden saat, rastgele ileri-geri giden saatten iyidir.", "simple": "Yanlılık: ortalamada sapma. Etkinlik: dağınıklığın azlığı.",
          "use": "Vol tahmincisi seçerken yanlılığı düzeltilebilir, dağınıklığı az olanı tercih etmek için.", "hook": "'Bilinen yanlılık düzeltilir, dağınıklık düzeltilmez.'"},
         {"intu": "A watch that runs consistently a little fast beats one that randomly runs fast and slow.", "simple": "Bias: average error. Efficiency: low scatter.",
          "use": "To prefer vol estimators with correctable bias and low scatter.", "hook": "'Known bias can be fixed; scatter can't.'"})),
    C("sot-07-010", "formul", "123–125",
      ("Örnekleme hatası ölçüm hatasından nasıl farklıdır (beyzbol örneği)? Örneklem standart sapmasının varyansı için yaklaşık formül nedir? 30 günlük vol neden kabul edilemez derecede gürültülüdür?",
       "How does sampling error differ from measurement error (the baseball example)? What is the approximation for the variance of the sample standard deviation? Why is 30-day vol unacceptably noisy?"),
      ("Hisse fiyatı (alış-satış farkı yok sayılırsa) kesin bir sayı → tarihsel vol kesin, ölçüm belirsizliği yok; belirsizlik ölçülen sayının gerçeği temsil edip etmediğinde. Beyzbolda 5'te 5 vuran oyuncu o gün 1.000 vurdu, tartışmasız; ama kimse onu gerçekten 1.000'lik oyuncu saymaz. "
       "\\[\\text{var}(s) \\approx \\frac{\\sigma^2}{2N}\\] Gerçek vol %30, N = 30: \\(0{,}3^2/60 = 0{,}0015\\) → standart sapma ≈ 0,039 → %95 güven aralığı (2 sd) ±0,078, ölçülen büyüklüğün <b>~%26</b>'sı. Çoğu trader bunun sorun olduğunun farkında değil; yaygın sistemler 20 ya da 30 gözlemle hesaplıyor. "
       "Daha çok veri hatayı azaltır ama finansal piyasalar değişir: çok veri artık geçerli olmayan bilgiyi içerir → denge bir sanat, piyasa koşullarına bağlı.",
       "A stock price (ignoring bid-ask) is exact → historical vol is exact with no measurement uncertainty; the uncertainty is whether the number represents the underlying reality. A hitter going five for five did hit 1.000, beyond dispute; no one thinks he's truly a 1.000 hitter. "
       "\\[\\text{var}(s) \\approx \\frac{\\sigma^2}{2N}\\] True vol 30%, N = 30: \\(0.3^2/60 = 0.0015\\) → std. dev. ≈ 0.039 → 95% interval (2 sd) ±0.078, <b>~26%</b> of the quantity measured. Most traders don't know this is a problem, and common systems use 20 or 30 observations. "
       "More data cuts the error, but markets change: too much data includes no-longer-relevant information → the compromise is an art that depends on conditions."),
      dd({"intu": "Kısa pencere 'son haftanın istatistiği' gibidir: spikerin söylediği, anlamsıza yakın.", "simple": "sd(s) ≈ σ/√(2N); 30 günde ±%26.",
          "sym": [["\\text{var}(s)", "örneklem vol'ünün varyansı"], ["N", "gözlem sayısı"]],
          "steps": ["\\(\\text{var}(s) = 0{,}09/60 = 0{,}0015\\).", "\\(\\sqrt{0{,}0015} = 0{,}0387\\).", "\\(2 \\times 0{,}0387 = 0{,}077\\) → %30'un %26'sı."],
          "use": "Implied ile 30 günlük tarihsel vol arasındaki küçük farklara anlam yüklememek için.", "hook": "'30 gün: ±%26 gürültü.'"},
         {"intu": "A short window is like 'last week's stats' from a commentator: close to meaningless.", "simple": "sd(s) ≈ σ/√(2N); ±26% at 30 days.",
          "sym": [["\\text{var}(s)", "variance of the sample vol"], ["N", "number of observations"]],
          "steps": ["\\(\\text{var}(s) = 0.09/60 = 0.0015\\).", "\\(\\sqrt{0.0015} = 0.0387\\).", "\\(2 \\times 0.0387 = 0.077\\) → 26% of 30%."],
          "use": "Not to read meaning into small gaps between implied and 30-day historical vol.", "hook": "'30 days: ±26% noise.'"})),
    C("sot-07-011", "formul", "125–126",
      ("'Hızlı ve kirli' (quick and dirty) volatilite tahmincisi nedir? '20 kuralı' nereden gelir? MSFT 31 Ekim 2008 örneğinde ne çıkar?",
       "What is the 'quick and dirty' volatility estimator? Where does the 'rule of 20' come from? What does the MSFT 31 October 2008 example give?"),
      ("Kapanıştan kapanışa tahmincisini tipik hisse hareketi cinsinden yaz: \\[\\sigma = \\sqrt{126\\pi}\\,\\frac{1}{N}\\sum|R_t|\\] çünkü \\(E|R_t| = \\sigma\\sqrt{2/\\pi}\\) → \\[\\text{ortalama hareket} = \\frac{\\sigma S}{\\sqrt{126\\pi}} \\approx \\frac{\\sigma S}{20}\\] "
       "Günlük getiriyi 20 ile çarpmak yıllık vol için faydalı kaba tahmin. Örnek: MSFT düşük 22,12, yüksek 22,91, açılış 22,53 → aralık %3,51 → kitap yıllık vol'ü <b>%70</b> tahmin eder.",
       "Write the close-to-close estimator in terms of typical moves: \\[\\sigma = \\sqrt{126\\pi}\\,\\frac{1}{N}\\sum|R_t|\\] because \\(E|R_t| = \\sigma\\sqrt{2/\\pi}\\) → \\[\\text{average move} = \\frac{\\sigma S}{\\sqrt{126\\pi}} \\approx \\frac{\\sigma S}{20}\\] "
       "Multiplying the daily return by 20 gives a useful rough annual vol. Example: MSFT low 22.12, high 22.91, open 22.53 → range 3.51% → the book estimates annual vol at <b>70%</b>."),
      ex=("\\(\\sqrt{126\\pi} = 19{,}9\\) doğru. Ancak \\(E|R| = \\sigma\\sqrt{2/\\pi}\\) ilişkisi kapanıştan kapanışa <b>mutlak getiri</b> için geçerli; kitap \\(R_t\\)'yi yüksek-düşük aralığı diye tanımlar ve örnekte aralığı kullanır. "
          "Yüksek-düşük aralığının beklenen değeri ≈ \\(\\sqrt{8/\\pi}\\,\\sigma \\approx 1{,}6\\sigma\\) (Python simülasyonuyla kontrol: 1,58–1,60); yani 'aralık × 20' volatiliteyi ~1,6 kat abartır. 20 kuralını günlük mutlak getiriye uygula; aralık için ≈ ×12,5.",
          "\\(\\sqrt{126\\pi} = 19.9\\) is right. But \\(E|R| = \\sigma\\sqrt{2/\\pi}\\) holds for the close-to-close <b>absolute return</b>; the book defines \\(R_t\\) as the high-low range and uses the range in the example. "
          "The expected high-low range is ≈ \\(\\sqrt{8/\\pi}\\,\\sigma \\approx 1.6\\sigma\\) (checked by Python simulation: 1.58–1.60), so 'range × 20' overstates vol by ~1.6×. Apply the rule of 20 to the daily absolute return; for the range use ≈ ×12.5."),
      d=dd({"intu": "Günlük %1 hareket ≈ %20 yıllık vol (√252 ≈ 16 ve √(2/π) ≈ 0,8 birleşimi).", "simple": "Yıllık vol ≈ 20 × ortalama mutlak günlük getiri.",
            "sym": [["\\sqrt{126\\pi}", "≈ 20 = \\(\\sqrt{252}/\\sqrt{2/\\pi}\\)"], ["E|R|", "beklenen mutlak günlük getiri"]],
            "use": "Ekrana bakarken 'bugünkü hareket hangi vol'e denk?' sorusunu kafadan cevaplamak için.", "hook": "'Mutlak günlük getiri × 20 = yıllık vol.'"},
           {"intu": "A 1% daily move ≈ 20% annual vol (√252 ≈ 16 combined with √(2/π) ≈ 0.8).", "simple": "Annual vol ≈ 20 × average absolute daily return.",
            "sym": [["\\sqrt{126\\pi}", "≈ 20 = \\(\\sqrt{252}/\\sqrt{2/\\pi}\\)"], ["E|R|", "expected absolute daily return"]],
            "use": "To answer 'what vol is today's move?' in your head at the screen.", "hook": "'Absolute daily return × 20 = annual vol.'"})),
    C("sot-07-012", "formul", "126–127 (Tablo 7.2)",
      ("Büyük örnekleme hatasıyla başa çıkmanın iki yolu nedir? Parkinson tahmincisi nedir, ne kadar etkin ve neden aşağı yanlıdır? 100 günlük Parkinson vol 0,46 ise gerçek vol nedir?",
       "What are two ways to address large sampling error? What is the Parkinson estimator, how efficient is it, and why is it biased low? If 100-day Parkinson vol is 0.46, what is the true vol?"),
      ("(1) Daha yüksek frekanslı veriyle kapanıştan kapanışa: eski veri katmadan daha çok gözlem. (2) Kapanış dışındaki fiyatları atmayan başka bir tahminci (daha genel uygulanır; yüksek frekansa da uygulanabilir). "
       "\\[\\sigma = \\sqrt{\\frac{1}{4N\\ln 2}\\sum_{i=1}^{N}\\left(\\ln\\frac{h_i}{l_i}\\right)^2}\\] (yıllıklandırılmalı). Dönem başına iki fiyat kullandığı için kapanıştan kapanışa göre yaklaşık <b>5 kat etkin</b>. "
       "Ama ciddi <b>aşağı yanlı</b>: fiyatlar kesikli örneklenir (kesikli birimler ve özellikle piyasa günün sadece bir kısmında açık) → gözlenemeyen 'gerçek fiyat' ölçebildiğimiz anda yüksek/düşük yapmayabilir → vol sistematik düşük tahmin edilir. Tablo 7.2 düzeltmesi (örneklem 100 → 0,86): \\(0{,}46/0{,}86 = 0{,}535\\).",
       "(1) Close-to-close with higher-frequency data: more points without old data. (2) An estimator that doesn't discard everything but closes (more generally applicable; can also be used on high-frequency data). "
       "\\[\\sigma = \\sqrt{\\frac{1}{4N\\ln 2}\\sum_{i=1}^{N}\\left(\\ln\\frac{h_i}{l_i}\\right)^2}\\] (then annualize). Using two prices per period it is about <b>5 times more efficient</b> than close-to-close. "
       "But it is significantly <b>biased low</b>: prices are sampled discretely (discrete units and, above all, markets open only part of the day) → the unobservable 'true price' may not make its high/low when we can measure → vol is systematically underestimated. Table 7.2 correction (sample 100 → 0.86): \\(0.46/0.86 = 0.535\\)."),
      dd({"intu": "Günlük aralık, kapanışın göremediği gün içi oynaklığı yakalar; ama gece ve kapalı saatleri göremez.", "simple": "Parkinson: aralık bazlı, 5× etkin, aşağı yanlı.",
          "sym": [["h_i, l_i", "dönemin en yüksek ve en düşük fiyatı"], ["4\\ln 2", "aralığı varyansa çeviren sabit"]],
          "steps": ["Her gün \\((\\ln(h/l))^2\\).", "Ortala, \\(4\\ln 2\\)'ye böl, karekök al.", "×√252.", "Tablo 7.2 ile yanlılığı düzelt (100 gün: /0,86)."],
          "use": "Kısa pencerede daha kesin vol ölçmek ve kapanış vol'üyle karşılaştırmak için.", "hook": "'Parkinson: iki fiyat, beş kat bilgi, biraz eksik.'"},
         {"intu": "The daily range catches intraday movement closes miss, but not overnight or closed hours.", "simple": "Parkinson: range-based, 5× efficient, biased low.",
          "sym": [["h_i, l_i", "period high and low"], ["4\\ln 2", "constant converting range to variance"]],
          "steps": ["Each day \\((\\ln(h/l))^2\\).", "Average, divide by \\(4\\ln 2\\), square root.", "×√252.", "Correct the bias with Table 7.2 (100 days: /0.86)."],
          "use": "To measure vol more precisely over short windows and compare with close-to-close.", "hook": "'Parkinson: two prices, five times the info, a bit low.'"})),
    C("sot-07-013", "zorlayici", "127–128",
      ("Yaygın yanılgı: 'Parkinson yukarı yanlıdır çünkü gün içi uç fiyatlardan işlem yapamam.' Sinclair neden bu argümanı reddeder?",
       "A common misconception: 'Parkinson is biased high because I can't trade at the intraday extremes.' Why does Sinclair reject this?"),
      ("Uçlarda sistematik işlem yapamamak doğru ama <b>ilgisiz</b>. Parkinson uçlarda işlem yapılabileceğini iddia etmez, sadece aralığın volatiliteyle ilişkili olduğunu söyler: <b>volatilitenin tahmincisidir, işlem yapılabilirliğin değil</b>. Kesikli örnekleme yüzünden yanlılık aslında aşağı yönlü.",
       "Not being able to trade systematically at the extremes is true but <b>irrelevant</b>. Parkinson makes no claim about trading at the extremes, only that the range relates to volatility: <b>it is an estimator of volatility, not of tradability</b>. Because of discrete sampling the bias is actually downward."),
      dd({"intu": "Termometre sıcaklığı ölçer, o sıcaklıkta yüzebileceğini söylemez.", "simple": "Tahminci ≠ işlem stratejisi.",
          "use": "Ölçüm ile işlem edilebilirlik kavramlarını karıştırmamak için.", "hook": "'Volatilite tahmincisi, işlem tahmincisi değil.'"},
         {"intu": "A thermometer measures temperature; it doesn't say you can swim in it.", "simple": "Estimator ≠ trading strategy.",
          "use": "Not to confuse measurement with tradability.", "hook": "'An estimator of vol, not of tradability.'"})),
    C("sot-07-014", "zorlayici", "128–129",
      ("Neden 'en iyi' tahminci yok? Parkinson %40, kapanış vol'ü %20 ise ne çıkarırsın? İki tahmincinin güçlü ve zayıf yanları nedir, neden birlikte daha iyidirler?",
       "Why is there no 'best' estimator? If Parkinson is 40% and close-to-close 20%, what do you conclude? What are the two estimators' strengths and weaknesses, and why are they better together?"),
      ("Hepsinin zayıflıkları ve biraz farklı güçleri var; matematik karar veremediği için tahmincilerin <b>ne söylediğine</b> bakılmalı. Parkinson %40, kapanış %20: gerçek volatilitenin büyük kısmı geniş gün içi aralıklardan geliyor, kapanışlar süreci eksik temsil ediyor → hedge kararı için faydalı (en azından geçmişte; ileriye ne kadar faydalı ayrı konu). "
       "ADR'ler ya da yabancı hisse bazlı ETF'ler gibi, yeni bilginin çoğu işlem görmedikleri saatlerde açıklanan sınıflarda Parkinson/kapanış oranı kısmen öngörülebilir olabilir. Kapanış vol'ü endüstri standardı ('tarihsel vol' denince odur); ciddi yanlış tahmin ediyorsa <b>trading fırsatı</b>. "
       "Kapanış: iyi bilinen örnekleme özellikleri, yanlılığı düzeltmesi kolay, 'tipik günlük hareket'e çevrilir; ama veriyi verimsiz kullanır, çok yavaş yakınsar. Parkinson: aralık mantıklı ve zaman bazlı örneklemeden <b>tamamen ayrı bilgi</b>; ama sadece geometrik Brown hareketi için uygun (trend ve sıçramaları işleyemez) ve sistematik düşük tahmin eder. Birlikte çok daha iyi: tamamen farklı bilgi kullanırlar.",
       "All have weaknesses and slightly different strengths; maths can't decide, so look at <b>what each tells you</b>. Parkinson 40%, close 20%: much of the true vol comes from large intraday ranges and closes underrepresent the process → useful for hedging decisions (at least historically; how useful going forward is another matter). "
       "For classes like ADRs or ETFs on foreign stocks, where much news arrives when they aren't trading, Parkinson/close ratios may be somewhat predictable. Close-to-close is the industry standard ('historical vol' means it); if it badly misestimates true vol, that's a <b>trading opportunity</b>. "
       "Close: well-understood sampling properties, easy bias correction, converts to 'typical daily moves'; but inefficient, converges very slowly. Parkinson: the range is sensible and gives <b>completely separate information</b> from time sampling; but only right for geometric Brownian motion (can't handle trends and jumps) and systematically underestimates. Together far better: they use completely different information."),
      dd({"intu": "İki farklı termometre iki farklı yeri ölçer: gün içi ve gün arası oynaklık.", "simple": "Parkinson/kapanış oranı gün içi ve gece oynaklığının dengesini gösterir.",
          "use": "Gün içi hedge sıklığına karar vermek ve 'tarihsel vol'ü yanlış ölçen piyasadan yararlanmak için.", "hook": "'Gün içi Parkinson, gün arası kapanış.'"},
         {"intu": "Two different thermometers measure two different places: intraday and close-to-close movement.", "simple": "The Parkinson/close ratio shows the balance of intraday vs overnight movement.",
          "use": "To decide intraday hedging frequency and exploit a market mismeasuring 'historical vol'.", "hook": "'Intraday: Parkinson; day to day: close.'"})),
    C("sot-07-015", "atom", "129–130 (Şekil 7.2)",
      ("Volatilite tahmini neden bilimden çok sanattır? S&P 500'ün 50 günlük volatilitesi (1990–2009) hangi üç özelliği gösterir?",
       "Why is volatility forecasting an art more than a science? What three features does the S&P 500's 50-day volatility (1990–2009) show?"),
      ("Tahminler en iyi ihtimalle spekülatif; tahmine duyulan <b>güven derecesi</b> tahminin kendisi kadar önemli. Tanımadığın bir yolculuğun süresini tahmin ederken istatistik yanında arkadaş tavsiyesi, yayınlar, deneyim ve sezgi kullanırsın; finansal tahmin de öyle, matematiğe o kadar bağlanma ki bunu unut. "
       "Özellikler: (1) Volatilitenin volatilitesi seviyeyle <b>pozitif ilişkili</b>: yüksek seviyede daha çok oynar. (2) Aşağıdan çok <b>yukarı büyük hareket</b>: vol sıçrar, yavaşça gevşer (dayanakta ise genelde düşüş sert, yükseliş kademeli). (3) <b>Ortalamaya dönüş</b>: ortalamadan uzaklaştıkça geri çekilme olasılığı artar.",
       "Forecasts are speculative at best; the <b>degree of confidence</b> matters as much as the forecast. Estimating an unfamiliar journey you'd use stats plus friends' advice, publications, experience and intuition; financial forecasting too, so don't get so attached to maths that you forget it. "
       "Features: (1) vol of vol is <b>positively related to the level</b>: vol moves more when high. (2) More <b>large moves up</b> than down: vol spikes, then slowly relaxes (the opposite of the underlying, where falls are usually sharp and rises gradual). (3) <b>Mean reversion</b>: the further from the mean, the likelier the pull back."),
      dd({"intu": "Vol bir yay gibi: sert yukarı çekilir, yavaşça eski yerine döner.", "simple": "Seviyeyle artan vol-of-vol, yukarı sıçrama, ortalamaya dönüş.",
          "use": "Vol satarken spike riskini, alırken ortalamaya dönüşü hesaba katmak için.", "hook": "'Vol sıçrar, sürünerek iner.'"},
         {"intu": "Vol is a spring: yanked up sharply, slowly returning.", "simple": "Level-dependent vol of vol, upward spikes, mean reversion.",
          "use": "To account for spike risk when selling vol and mean reversion when buying.", "hook": "'Vol spikes up, crawls down.'"})),
    C("sot-07-016", "formul", "130–131 (Şekil 7.3)",
      ("Hareketli pencere (moving window) tahmininin sorunu nedir (TRLG örneği)? EWMA modeli nedir ve λ nasıl seçilir?",
       "What is the problem with the moving-window forecast (the TRLG example)? What is the EWMA model and how is λ chosen?"),
      ("En basit tahmin: sonraki N gün son N gün gibi (çoğu trader'ın varsayılanı). Sorun: bilanço gibi büyük bir sıçrama tahminde N gün kalır sonra <b>aniden düşer</b>; prosedürün yapay sonucu. Sıçrama sonrası tahmin %100 olmamalı: olay oldu ve atipik; tahmini yanlı yapar (geçmiş 30 günün ölçümü ise doğru, gerçekten %100'dü). "
       "Standart çözüm EWMA: \\[\\sigma_t^2 = \\lambda\\,\\sigma_{t-1}^2 + (1 - \\lambda)\\,r^2\\] varyansı son karesel getiri ile önceki varyansın ağırlıklı ortalaması olarak modeller. Düşük λ → uzak geçmişe daha az, son gözleme daha çok ağırlık. Genelde λ = 0,9–0,99.",
       "The simplest forecast: the next N days will be like the last N (most traders' default). Problem: a big jump (e.g. on earnings) stays in the estimate for N days then <b>drops out abruptly</b>; an artifact of the procedure. The post-jump forecast shouldn't be 100%: the event happened and is atypical; it biases the forecast (the measurement of the past 30 days is right, it really was 100%). "
       "The standard fix is EWMA: \\[\\sigma_t^2 = \\lambda\\,\\sigma_{t-1}^2 + (1 - \\lambda)\\,r^2\\] variance as a weighted average of the latest squared return and the previous variance. Lower λ → less weight on the distant past, more on the latest observation. Typically λ = 0.9–0.99."),
      dd({"intu": "EWMA geçmişi yavaşça unutur; pencere ise bir gün her şeyi birden unutur.", "simple": "σ²_t = λσ²_{t−1} + (1 − λ)r².",
          "sym": [["\\lambda", "hafıza parametresi (0,9–0,99)"], ["r^2", "son günün karesel getirisi"]],
          "use": "Tarihsel vol eğrisindeki pencere 'uçurumlarını' yumuşatmak için.", "hook": "'Pencere bir günde unutur, EWMA yavaş unutur.'"},
         {"intu": "EWMA forgets the past gradually; a window forgets everything at once on one day.", "simple": "σ²_t = λσ²_{t−1} + (1 − λ)r².",
          "sym": [["\\lambda", "memory parameter (0.9–0.99)"], ["r^2", "latest squared return"]],
          "use": "To smooth the 'cliffs' in a windowed historical vol series.", "hook": "'A window forgets in a day, EWMA slowly.'"})),
    C("sot-07-017", "zorlayici", "131–132 (Şekil 7.4)",
      ("Sinclair EWMA'yı tek seferlik büyük olaylarla başa çıkmak için neden 'aptalca' bulur? Bilanço sıçraması için ne önerir?",
       "Why does Sinclair call EWMA a 'stupid' way to deal with large one-off events? What does he suggest for an earnings jump?"),
      ("EWMA basit ve anlaşılır, normal zamanlarda tahmini yumuşatmak için faydalı. Ama olay gerçekten aykırıysa tahminden <b>tamamen çıkarılmalı</b>; üstel ağırlık sıçramayı sadece görüntü güzel olsun diye yumuşatır. Daha iyisi: trader olayın aykırı olup olmadığına karar verip ya çıkarır ya da tekrar olabilecek özel bir durum olarak uygun ağırlıklandırır; etkisinin üstel söndüğünü varsaymak sorudan kaçmaktır. "
       "Bilanço tek bir olay: ertesi gün daha küçük bir bilanço, bir sonraki gün daha da küçüğü olmaz. İyi uygulama: gelecek tahminlerden <b>çıkar</b> (gelecek bilanço tarihlerini içermiyorlarsa). TRLG'de bilanço günü çıkarılmış basit pencere EWMA'dan daha iyi.",
       "EWMA is simple and understandable, good for smoothing in normal times. But if the event truly was an outlier it should be <b>excluded</b> from the forecast; exponential weighting smooths the jump purely to look pretty. Better: the trader decides whether it was an outlier and excludes it, or treats it as a special case that could recur and weights it accordingly; assuming it decays exponentially dodges the issue. "
       "Earnings are one event: there isn't a lesser announcement the next day and an even smaller one after. Good practice: <b>exclude</b> it from future forecasts (unless they include future earnings dates). For TRLG a simple window with the earnings day excluded beats EWMA."),
      dd({"intu": "Olayın doğasına göre davran: tekrar etmeyecekse sil, tekrar edecekse takvimine koy.", "simple": "Bilanço günü: tahminden çıkar, gelecek bilanço tarihine ayrıca ekle.",
          "use": "Bilanço/temettü/karar günlerini vol tahmininde ayrı ele almak için (olay vol'ü + taban vol).", "hook": "'Sıçramayı sönümleme, ya sil ya takvime koy.'"},
         {"intu": "Treat an event by its nature: delete it if it won't recur, calendar it if it will.", "simple": "Earnings day: drop from the forecast, add separately at the next earnings date.",
          "use": "To handle earnings/dividend/decision days separately in vol forecasts (event vol + base vol).", "hook": "'Don't decay the jump; delete it or calendar it.'"})),
    C("sot-07-018", "atom", "132",
      ("Hareketli pencere ve EWMA'nın ortak eksiği nedir? GARCH ailesi bunu nasıl giderir?",
       "What is the common shortcoming of the moving window and EWMA? How does the GARCH family address it?"),
      ("Son ölçümün <b>bağlamını</b> hesaba katmazlar; trader için bağlam her şeydir: aynı ölçüm farklı zamanlarda çok farklı şey ifade eder. Volatilite ortalamaya döner (yüksek vol'ü düşük dönem izler, tersi de), EWMA bunu yok sayar: yarının tahmini varyansı, sonraki günler ve sonrakilerin hepsi için aynı. "
       "GARCH (Generalized Auto-Regressive Conditional Heteroskedasticity) uzun vadeli bir <b>ortalama varyans</b> ekler: varyans şimdi yüksekse kısa vadede yüksek kalabilir (EWMA gibi) ama sonunda normale döner. Kapsamlı çalışılmış ama kitabın kapsamı dışında.",
       "They ignore the <b>context</b> of the latest measurement, and context is everything to traders: the same measurement can mean very different things at different times. Vol mean-reverts (high vol is followed by lower and vice versa), which EWMA ignores: tomorrow's forecast variance is the same for the day after and all days after. "
       "GARCH (Generalized Auto-Regressive Conditional Heteroskedasticity) adds a long-term <b>average variance</b> to revert to: if variance is high now it may stay high near-term (as in EWMA) but eventually reverts to normal. Extensively studied but beyond the book's scope."),
      dd({"intu": "EWMA düz bir vade yapısı tahmin eder; GARCH eğimli bir yapı: kısa vade şimdiki seviyeye, uzun vade ortalamaya yakın.", "simple": "GARCH = EWMA + ortalamaya dönüş.",
          "use": "Farklı vadeler için farklı vol tahmini üretmek (vol vade yapısı) için.", "hook": "'EWMA düz, GARCH eve döner.'"},
         {"intu": "EWMA forecasts a flat term structure; GARCH a sloped one: near-term close to now, long-term close to the mean.", "simple": "GARCH = EWMA + mean reversion.",
          "use": "To produce different vol forecasts for different horizons (a vol term structure).", "hook": "'EWMA is flat, GARCH goes home.'"})),
    C("sot-07-019", "atom", "132–133 (Tablo 7.3)",
      ("Trader neden sadece vol tahminine değil, tahminin bağlamına ihtiyaç duyar? Volatilite konisi nedir ve nasıl kurulur (MSFT örneği)?",
       "Why does a trader need the context of a vol forecast, not just the forecast? What is a volatility cone and how is it built (the MSFT example)?"),
      ("Vol tahmini üzerine Nobel (2003) verildi ama trader'a pek faydalı değil: trader'a volatilite <b>dağılımının</b> tahmini lazım. Tahmin %12 iken 1 aylık implied vol'ü %15'ten satmak iyi görünür; son iki yılda 1 aylık gerçekleşen vol %11–%35 aralığındaysa aralığın dibine çok yakın vol satıyorsun demektir. "
       "Volatilite konisi (Burghardt ve Lane): 'farklı işlem ufukları için volatilite deneyim aralıklarını göstermek'. MSFT, iki yıl: (örtüşmeyen) 20, 40, 60, 120 işlem günlük dönemlerin kapanış vol'ü (≈1, 2, 3, 6 ay); maksimum, %75, medyan, %25, minimum. "
       "Örn. 20 gün: maks 0,969, medyan 0,271, min 0,123; 120 gün: maks 0,620, medyan 0,309, min 0,178.",
       "A Nobel (2003) was given for vol forecasting work, but it's of limited use to traders: they need a forecast of the vol <b>distribution</b>. Selling one-month implied at 15% looks good against a 12% forecast; less so if one-month realized ranged 11%–35% over two years, so you're selling near the bottom of the range. "
       "The volatility cone (Burghardt and Lane): 'to illustrate the ranges of volatility experience for different trading horizons'. MSFT, two years: close-to-close vol over (non-overlapping) 20, 40, 60, 120 trading days (≈1, 2, 3, 6 months); max, 75%, median, 25%, min. "
       "E.g. 20 days: max 0.969, median 0.271, min 0.123; 120 days: max 0.620, median 0.309, min 0.178."),
      dd({"intu": "Bir sayının yüksek mi düşük mü olduğunu ancak geçmiş dağılımına göre söyleyebilirsin.", "simple": "Koni = her vade için tarihsel vol yüzdelikleri.",
          "use": "Bugünkü implied/gerçekleşen vol'ün geçmiş aralığın neresinde olduğunu görmek için.", "hook": "'Tahmin yetmez, aralığı bil.'"},
         {"intu": "You can only say a number is high or low relative to its history.", "simple": "Cone = historical vol percentiles per horizon.",
          "use": "To see where today's implied/realized vol sits in its historical range.", "hook": "'A forecast isn't enough; know the range.'"})),
    C("sot-07-020", "formul", "133–134",
      ("Volatilite konisi neden 'koni' şeklindedir? Örtüşen veri kullanmanın sorunu nedir ve Hodges-Tompkins düzeltmesi nedir?",
       "Why is the volatility cone cone-shaped? What is the problem with overlapping data, and what is the Hodges-Tompkins correction?"),
      ("Kısa vadeli volatiliteler uzun vadelilerden daha geniş dalgalanır: kısa vadeli tahminlerde örnekleme hatası büyük ve uzun vadede büyük hareketler ortalamada kaybolur. "
       "En çok bilgi için örtüşen veri gerekir; ama bu yapay korelasyon yaratır ve sonucu yanlı yapar (30 günlük pencereyi bir gün kaydırınca 29 ortak gözlem). Hodges ve Tompkins: örtüşen serilerden ölçülen varyans \\[m = \\frac{1}{1 - \\dfrac{h}{n} + \\dfrac{h^2 - 1}{3n^2}}\\] ile çarpılmalı; h alt seri uzunluğu, \\(n = T - h + 1\\) farklı alt seri sayısı. Böylece kayan pencere kullanılabilir.",
       "Short-term vols fluctuate more widely than long-term: more sampling error in short estimates, and big moves average away over longer horizons. "
       "Overlapping data extracts the most information but induces artificial correlation and bias (rolling a 30-day window by one day shares 29 points). Hodges and Tompkins: multiply variance from overlapping series by \\[m = \\frac{1}{1 - \\dfrac{h}{n} + \\dfrac{h^2 - 1}{3n^2}}\\] where h is the subseries length and \\(n = T - h + 1\\) the number of distinct subseries. Then rolling windows can be used."),
      dd({"intu": "Kısa pencere hem gürültülü hem uç olaylara daha açık: ağzı geniş koni.", "simple": "Kısa vade geniş, uzun vade dar; örtüşmeye m düzeltmesi.",
          "sym": [["h", "alt seri (pencere) uzunluğu"], ["n = T - h + 1", "farklı alt seri sayısı"], ["m", "varyans düzeltme çarpanı"]],
          "use": "Sınırlı veriyle (ör. birkaç yıllık VİOP verisi) güvenilir koni kurmak için.", "hook": "'Kısa vade geniş ağız.'"},
         {"intu": "A short window is both noisier and more exposed to extremes: a wide-mouthed cone.", "simple": "Short horizons wide, long horizons narrow; m-correct overlapping data.",
          "sym": [["h", "subseries (window) length"], ["n = T - h + 1", "number of distinct subseries"], ["m", "variance correction factor"]],
          "use": "To build a reliable cone from limited data (e.g. a few years of local data).", "hook": "'Short horizon, wide mouth.'"})),
    C("sot-07-021", "zorlayici", "134–135",
      ("Volatilite koniler market maker'lar için neden çoğu zaman faydalı değildir? Endeks neden bir kıyas noktası olmalı (MSFT %100/%80 vs S&P %60/%50)?",
       "Why are vol cones often not helpful to market makers? Why should the index be a benchmark (MSFT 100%/80% vs S&P 60%/50%)?"),
      ("Koni implied vol'ün tarihsel olarak yüksek olduğunu söylediğinde bu trader'lar zaten short'tur: yükseliş boyunca satmışlardır ve zarardadırlar; en azından implied'ın zirvede olduğunu ve kapatmak için en iyi zaman olmayabileceğini bilirler. "
       "Koni hisse bilgisini tarihsel bağlama koyar ama <b>genel piyasa bağlamına</b> koymaz. MSFT implied %100/gerçekleşen %80 ile S&P implied %60/gerçekleşen %50'yi karşılaştır: yüzde olarak tek hisseden endekse göre çok daha fazla edge almıyorsun (%25 vs %20). "
       "Endeksin implied/gerçekleşen farkını tüm işlemlerinde aradığın edge'in <b>kıyas noktası</b> olarak kullan.",
       "When the cone says implied is historically high, these traders are already short: they've been selling all the way up and sit on losses; at least they know implied is at a high and now may not be the time to cover. "
       "The cone puts stock information in historical context but not in the <b>current overall market</b> context. Compare MSFT implied 100%/realized 80% with S&P implied 60%/realized 50%: in percentage terms you get little more edge for the single stock than the index (25% vs 20%). "
       "Use the index implied/realized spread as the <b>benchmark</b> for the edge you seek in all your trades."),
      dd({"intu": "Tek hisse vol'ü pahalıysa önce 'piyasa genelinde de pahalı mı?' diye sor.", "simple": "Edge'i yüzde olarak ve endekse göre ölç.",
          "sym": [["\\sigma_{imp}/\\sigma_{real} - 1", "yüzde edge (MSFT %25, S&P %20)"]],
          "use": "Tek hisse vol satarken idiosyncratic risk için gerçekten ek prim alıp almadığını görmek için.", "hook": "'Endeks edge'in cetvelidir.'"},
         {"intu": "If a single stock's vol looks rich, first ask 'is the whole market rich?'.", "simple": "Measure edge in percent and against the index.",
          "sym": [["\\sigma_{imp}/\\sigma_{real} - 1", "percentage edge (MSFT 25%, S&P 20%)"]],
          "use": "To check you're really paid extra for idiosyncratic risk when selling single-stock vol.", "hook": "'The index is the ruler for edge.'"})),
    C("sot-07-022", "zorlayici", "135",
      ("Implied vol neden genelde vol tahminimize eşit ya da ondan belirgin yüksektir (tersi neredeyse hiç görülmez)? Üç sebep.",
       "Why is implied vol usually equal to or well above our vol forecast (the converse almost never)? Three reasons."),
      ("Tahminlerin implied'dan %30 düşük çıkması nadir değil, tersi neredeyse hiç yok. (1) Implied vol satmak <b>sigorta satmak</b> → bir risk primi var. (2) Piyasa mikroyapısı implied'ı yukarı yanlı yapar: market maker'lar parayı alış-satış farkından kazanır ve işlerini korumak için kotasyonlarını biraz yüksek tutar; aslında sigorta alırlar (biraz long vol olmak isterler), her ihtiyatlı işletme sahibi gibi. "
       "(3) Hiç olmamış makul şeyler olabilir; sadece geçmiş veriye dayanan tahmin bunları hesaba katmaz.",
       "Forecasts 30% below implied aren't uncommon; the converse is practically never seen. (1) Selling implied vol is <b>selling insurance</b> → there's a risk premium. (2) Microstructure biases implied high: market makers earn the bid-ask and shade quotes a little high to protect their business; in essence they buy insurance (they want to be slightly long vol), as any prudent business owner would. "
       "(3) Perfectly reasonable things that never happened before can happen; forecasts based only on past data won't include them."),
      dd({"intu": "Implied = beklenen gerçekleşen vol + sigorta primi + market maker güvenlik payı + bilinmeyen olaylar.", "simple": "Implied > tahmin normaldir; vol risk primi.",
          "use": "Implied − gerçekleşen farkının ne kadarının 'gerçek edge', ne kadarının 'hak edilmiş prim' olduğunu ayırmak için.", "hook": "'Implied pahalıdır çünkü sigortadır.'"},
         {"intu": "Implied = expected realized vol + insurance premium + market-maker safety margin + unknown events.", "simple": "Implied > forecast is normal; the vol risk premium.",
          "use": "To separate how much of implied − realized is 'real edge' vs 'earned premium'.", "hook": "'Implied is rich because it's insurance.'"})),
    C("sot-07-023", "atom", "135–136",
      ("'Kötü şeyler olur': 8 Eylül 2008 United Airlines (UAUA) olayında ne oldu? Bundan hangi ders çıkar?",
       "'Bad things happen': what happened with United Airlines (UAUA) on September 8, 2008? What lesson follows?"),
      ("09:54 CT'de UAUA'nın Chapter 11 iflası başvurusu yaptığı haberi düştü; ~11,80$'daki hisse 4 dakikada 3,00$'a indi, 7 dakikada 7,99$'a döndü, sonra işlem durduruldu; Eylül 12,5 straddle'ının implied vol'ü %135'ten <b>%600'ün üstüne</b> çıktı. "
       "Sebep: South Florida Sun Sentinel sitesi Chicago Tribune'ün altı yıllık bir haberini tarihi değiştirilmiş olarak yayınlamış; bir yatırım danışmanlığı çalışanı Bloomberg'e e-postayla göndermiş. United'ın yalanlaması ve durdurma zaman aldı; 11:30'da hisse 11,3$'dan açıldı. Karmaşada American, Continental, Northwest ve Delta piyasa değerinin %20'sini kaybetti, S&P 500 %1'den fazla düştü. "
       "Kötü haberle düşüş değil, saygın bir kaynaktan normal yolla gelen 'kötü' bir haber hikâyesi. Ders: ne kadar deneyimli ve dikkatli olursan ol, <b>hiç öngörmediğin</b>, belki kimsenin öngöremeyeceği bir olay olacak; implied vol'ün yukarı yanlı görünmesinin sebeplerinden biri bu.",
       "At 9:54 CT a story said UAUA had filed for Chapter 11; the ~$11.80 stock fell to $3.00 in four minutes, rallied to $7.99 in seven more, then was halted; the September 12.5 straddle's implied vol went from 135% to <b>over 600%</b>. "
       "Cause: the South Florida Sun Sentinel site posted a six-year-old Chicago Tribune story with the date changed; an investment-advisory staffer e-mailed it to Bloomberg. United's denial and the halt took time; at 11:30 the stock reopened at $11.3. In the confusion American, Continental, Northwest and Delta lost 20% of market cap and the S&P 500 fell over 1%. "
       "Not a drop on bad news, but a 'bad' news story delivered by a reputable source in the normal way. Lesson: however experienced and careful you are, an event you <b>never anticipated</b>, perhaps no one could, will occur; one reason implied vol looks biased high."),
      dd({"intu": "Kuyruk riski modelde değil takvimde değil, haber akışında saklanır.", "simple": "Öngörülemeyen olay her zaman olacak → boyutu sınırla.",
          "use": "Short vol pozisyonlarında 'imkânsız' senaryolara karşı boyut ve koruma kararları için.", "hook": "'Altı yıllık haber, %600 vol.'"},
         {"intu": "Tail risk hides not in the model or the calendar but in the news flow.", "simple": "Unforeseeable events will always happen → cap the size.",
          "use": "For sizing and protection decisions on short-vol positions against 'impossible' scenarios.", "hook": "'A six-year-old story, 600% vol.'"})),
    C("sot-07-024", "kullanim", "136",
      ("Pozisyon trader'ı (market maker'ın aksine) volatilite konilerini nasıl kullanır?",
       "How does a position trader (unlike a market maker) use volatility cones?"),
      ("Bağlama göre ayarlı koniler pozisyon trader'ı için çok faydalı: sürekli kotasyon vermeden volatiliteyi izleyebilir ve pozisyon kurmak için vol'ün uçlara ulaşmasını <b>bekleyebilir</b> (o noktada market maker'lar pozisyon hafifletmeye isteklidir). Pozisyon trader'ı seçici olabilmesinin avantajını kullanmalı: fırsat çıkana kadar <b>beklemek zorunda</b>.",
       "Context-adjusted cones are very useful to position traders: they can watch vol without making markets continuously and <b>wait</b> to establish a position as vol reaches the extremes (when market makers are eager to lighten up). Position traders must exploit being selective: they can, indeed must, wait until an opportunity appears."),
      dd({"intu": "Market maker her fiyata kotasyon vermek zorunda; pozisyon trader'ının gücü 'hayır' diyebilmek.", "simple": "Uçları bekle, market maker'ın kapatma ihtiyacına karşı taraf ol.",
          "use": "Vol pozisyonlarını koni uçlarında ve likidite sağlayıcıların sıkıştığı anlarda açmak için.", "hook": "'Sabır pozisyon trader'ının edge'idir.'"},
         {"intu": "A market maker must quote at every price; a position trader's power is saying no.", "simple": "Wait for the extremes; take the other side of market makers' need to cover.",
          "use": "To open vol positions at cone extremes, when liquidity providers are squeezed.", "hook": "'Patience is the position trader's edge.'"})),
    C("sot-07-025", "zorlayici", "136",
      ("Bölüm 7'yi beş maddede özetle.", "Summarize Chapter 7 in five points."),
      ("(1) Volatiliteyi her birinin güçlü/zayıf yanlarını bilerek <b>birden çok yöntemle</b> tahmin et. (2) Artık geçerli olmayan dönemleri katmak ile örnekleme hatasının baskın olacağı kadar az veri arasında <b>dengeli örneklem uzunluğu</b> seç. "
       "(3) Tahmini <b>volatilite konisiyle</b> bağlama koy. (4) İncelenen implied vol'ün uç bir seviye mi yoksa geniş piyasanın durumuna göre uygun bir seviye mi olduğunu anlamak için <b>tüm piyasanın</b> durumunu düşün. (5) <b>Seçici ol</b>: net, ölçülebilir ve anlaşılır bir edge bekle.",
       "(1) Estimate vol with <b>several methods</b>, aware of each one's strengths and weaknesses. (2) Choose a <b>sample length</b> balancing no-longer-relevant data against so little data that sampling error dominates. "
       "(3) Put the forecast in context with a <b>volatility cone</b>. (4) Consider the <b>whole market</b> to judge whether the implied vol in question is extreme or appropriate given the broad market. (5) <b>Be selective</b>: wait for an edge that is clear, measurable and understandable."),
      dd({"intu": "Ölç (birden çok yolla), tahmin et (dengeli pencereyle), bağlama koy (koni + piyasa), bekle.", "simple": "Çok tahminci, doğru pencere, koni, piyasa bağlamı, seçicilik.",
          "use": "Bölümü vol trade öncesi kontrol listesine çevirmek için.", "hook": "'Ölç – pencere – koni – piyasa – bekle.'"},
         {"intu": "Measure (several ways), forecast (balanced window), contextualize (cone + market), wait.", "simple": "Several estimators, right window, cone, market context, selectivity.",
          "use": "To turn the chapter into a pre-trade vol checklist.", "hook": "'Measure – window – cone – market – wait.'"})),
    C("sot-07-026", "uygulama", "117–136",
      ("Haftalık uygulama: Bir BİST 30 hissesi ve XU030 için son iki yılın günlük açılış/yüksek/düşük/kapanış verisiyle (temettü/bölünme düzeltmeli): 20 günlük kapanış vol'ü, Parkinson vol'ü (yanlılık düzeltmeli) ve EWMA (λ = 0,94) hesapla; "
       "20/40/60/120 günlük volatilite konisini çiz. Bugünkü ATM implied vol'ü konide işaretle ve hissenin implied/gerçekleşen farkını endeksinkiyle kıyasla.",
       "Weekly exercise: for a BIST 30 stock and XU030, using two years of daily OHLC data (dividend/split adjusted): compute 20-day close-to-close vol, Parkinson vol (bias corrected) and EWMA (λ = 0.94); "
       "draw the 20/40/60/120-day volatility cone. Mark today's ATM implied vol on the cone and compare the stock's implied/realized spread with the index's."),
      ("Açık uçlu. Kaynak: veri terminali ya da Borsa İstanbul veri ürünleri; düzeltme için şirket KAP duyuruları. Not et: Parkinson/kapanış oranı (gece haberleri mi, gün içi oynaklık mı baskın?), son bilanço gününü çıkarınca vol ne kadar değişiyor, implied koninin hangi yüzdeliğinde. "
       "Karar: hisse vol'ü endekse göre gerçekten 'ek edge' sunuyor mu?",
       "Open-ended. Sources: a data terminal or Borsa İstanbul data products; corporate disclosures (KAP) for adjustments. Note: the Parkinson/close ratio (overnight news or intraday movement dominant?), how much vol changes when the last earnings day is excluded, which percentile of the cone implied sits at. "
       "Decision: does the stock's vol really offer 'extra edge' over the index?"),
      dd({"intu": "Bölümün tüm araçları tek bir tabloda birleşince vol hakkında 'his' oluşur.", "simple": "Kapanış + Parkinson + EWMA + koni + endeks kıyası.",
          "use": "VİOP pay opsiyonlarında vol satma/alma kararlarına veri temelli zemin kurmak için.", "hook": "'Bir tablo, beş araç, bir karar.'"},
         {"intu": "Once all the chapter's tools sit in one sheet, you develop a feel for vol.", "simple": "Close + Parkinson + EWMA + cone + index comparison.",
          "use": "To ground vol buy/sell decisions on single-stock options in data.", "hook": "'One sheet, five tools, one decision.'"})),
]
