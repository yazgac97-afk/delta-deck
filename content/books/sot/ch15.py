CHAPTER = {"no": 15, "pages": "263–270", "short": "B",
           "label": {"tr": "Ek B", "en": "Appendix B"},
           "title": {"tr": "Ek B: Korelasyon", "en": "Appendix B: Correlation"}}

def C(id, t, src, q, a, d, ex=None, img=None):
    out = dict(id=id, t=t, src=src, q=q, a=a, d=d)
    if ex: out["ex"] = ex
    if img: out["img"] = img
    return out

def dd(tr, en):
    return {"tr": tr, "en": en}

CARDS = [
    C("sot-15-001", "formul", "263–264 (Şekil B.1–B.2)",
      ("Korelasyon neyi ölçer? Popülasyon ve örneklem korelasyonunu yaz. Regresyon doğrusunun üç özelliğinden hangileriyle ilgilidir? Finansta 'yüksek', 'orta', 'düşük' korelasyon eşikleri nedir?",
       "What does correlation measure? Write the population and sample correlation. Which of the regression line's three properties is it related to? What are finance's 'high', 'moderate', 'low' correlation thresholds?"),
      ("Normal dağılan iki değişken arasındaki <b>doğrusal bağımlılığın</b> derecesini: \\[\\rho_{xy} = \\frac{E\\left[(x - \\mu_x)(y - \\mu_y)\\right]}{\\sigma_x\\sigma_y}, \\qquad r_{xy} = \\frac{\\sum_{i=1}^{N}(x_i - \\bar{x})(y_i - \\bar{y})}{(N - 1)s_x s_y}\\] İkisi de −1 ile 1 arasında. "
       "Regresyon doğrusunun üç özelliği: kesişim, eğim, uyum 'iyiliği'; korelasyon son ikisiyle ilgili. Pozitif eğim: biri artınca diğeri de artar (pozitif korelasyon); negatif eğim: biri artınca diğeri azalır. Veri bir doğruyla iyi tanımlanıyorsa korelasyonun büyüklüğü yüksek (Şekil B.1: 0,9686). "
       "Bağlama çok bağlı: korele araçlarla hedge yapılan finansta 'yüksek korele' büyüklüğü <b>0,9'dan büyük</b>, 'orta' <b>0,7–0,9</b>, 0,7'den küçükse 'düşük'.",
       "The degree of <b>linear dependence</b> between two normally distributed variables: \\[\\rho_{xy} = \\frac{E\\left[(x - \\mu_x)(y - \\mu_y)\\right]}{\\sigma_x\\sigma_y}, \\qquad r_{xy} = \\frac{\\sum_{i=1}^{N}(x_i - \\bar{x})(y_i - \\bar{y})}{(N - 1)s_x s_y}\\] Both lie between −1 and 1. "
       "A regression line has intercept, slope and goodness of fit; correlation relates to the last two. A positive slope means both rise together (positive correlation); negative, one rises as the other falls. Data well described by a line give a high magnitude (Figure B.1: 0.9686). "
       "Context-dependent: in finance, hedging with correlated instruments, 'highly correlated' means magnitude <b>above 0.9</b>, 'moderate' <b>0.7–0.9</b>, below 0.7 'low'."),
      dd({"intu": "Korelasyon, noktaların bir doğruya ne kadar sıkı dizildiğini ve doğrunun yönünü söyler.", "simple": "ρ = kovaryans / (σx σy); finansta > 0,9 yüksek.",
          "sym": [["\\rho_{xy}", "popülasyon korelasyonu"], ["r_{xy}", "örneklem korelasyonu"], ["s_x, s_y", "örneklem standart sapmaları"]],
          "use": "Bir hedge aracının yeterince korele olup olmadığını (ör. hisse vs XU030 vadelisi) değerlendirmek için.", "hook": "'0,9 altı hedge değil.'"},
         {"intu": "Correlation tells how tightly points line up and which way the line runs.", "simple": "ρ = covariance / (σx σy); in finance > 0.9 is high.",
          "sym": [["\\rho_{xy}", "population correlation"], ["r_{xy}", "sample correlation"], ["s_x, s_y", "sample standard deviations"]],
          "use": "To judge whether a hedge instrument is correlated enough.", "hook": "'Below 0.9 isn't a hedge.'"})),
    C("sot-15-002", "formul", "265",
      ("Belirlilik katsayısı (\\(r^2\\)) nedir ve nasıl tanımlanır? 'Hisse getirisi piyasa getirisinin 0,6 r-kare ile fonksiyonu' nasıl yorumlanır?",
       "What is the coefficient of determination (\\(r^2\\)) and how is it defined? How is 'a stock's return is a function of the market with an r-square of 0.6' interpreted?"),
      ("Korelasyonun karesi, daha sezgisel: \\(y_i\\)'deki varyansın \\(x_i\\)'nin doğrusal uyumuyla açıklanan oranı: \\[r_{xy}^2 = 1 - \\frac{s_{x|y}^2}{s_y^2}, \\qquad s_{x|y}^2 = \\frac{1}{N - 1}\\sum_{i=1}^{N}(y_i - a - bx_i)^2\\] \\(s_{x|y}^2\\) doğrusal regresyonun karesel hatası. "
       "Yorum: hisse getirisindeki değişimin <b>%60</b>'ı piyasanın değişimiyle açıklanabilir, kalan <b>%40</b> başka bir şeyin fonksiyonu olmalı.",
       "The square of correlation, more intuitive: the proportion of variance in \\(y_i\\) explained by a linear fit on \\(x_i\\): \\[r_{xy}^2 = 1 - \\frac{s_{x|y}^2}{s_y^2}, \\qquad s_{x|y}^2 = \\frac{1}{N - 1}\\sum_{i=1}^{N}(y_i - a - bx_i)^2\\] \\(s_{x|y}^2\\) is the regression's squared error. "
       "Interpretation: <b>60%</b> of the stock's return variation is explained by the market's, the remaining <b>40%</b> must depend on something else."),
      ex=("Notasyon notu: kitap \\(s_{x|y}^2\\)'yi 'x'in y üzerine regresyonu' diye tanımlıyor ama B.4'teki ifade \\((y_i - a - bx_i)\\) aslında <b>y'nin x üzerine</b> regresyonunun hatası; \\(r^2\\) her iki yönde aynıdır.",
          "Notation note: the book calls \\(s_{x|y}^2\\) the 'regression of x on y', but B.4's \\((y_i - a - bx_i)\\) is actually the error of regressing <b>y on x</b>; \\(r^2\\) is the same either way."),
      d=dd({"intu": "r² = açıklanan varyans payı; r = 0,77 sadece %60 açıklar.", "simple": "r² = 1 − hata varyansı / toplam varyans.",
            "sym": [["r_{xy}^2", "belirlilik katsayısı"], ["s_{x|y}^2", "regresyon hata varyansı"], ["a, b", "kesişim, eğim"]],
            "use": "Beta hedge'inin riskin ne kadarını kapattığını (r²) ve ne kadarının idiosenkratik kaldığını görmek için.", "hook": "'r = 0,77 → yarısından biraz fazlası.'"},
           {"intu": "r² = share of variance explained; r = 0.77 explains only 60%.", "simple": "r² = 1 − error variance / total variance.",
            "sym": [["r_{xy}^2", "coefficient of determination"], ["s_{x|y}^2", "regression error variance"], ["a, b", "intercept, slope"]],
            "use": "To see how much risk a beta hedge removes (r²) and how much stays idiosyncratic.", "hook": "'r = 0.77 → just over half.'"})),
    C("sot-15-003", "atom", "265",
      ("'Korelasyon nedensellik değildir' gerçekte ne demektir? 'Super Bowl göstergesi' nedir ve neden ona güvenmemeliyiz?",
       "What does 'correlation is not causation' really mean? What is the 'Super Bowl Indicator' and why shouldn't we trust it?"),
      ("Sık söylenir, aynı sıklıkla yanlış anlaşılır. İki değişken arasındaki korelasyonun nedensel bağa <b>kanıt olarak</b> yorumlanamayacağı anlamına gelmez; sadece korelasyonun varlığının <b>tek başına</b> böyle bir bağı kanıtlamadığı anlamına gelir; ardından araştırma yapıp değişkenleri bağlayan makul bir mekanizma bulmak gerekir. "
       "Sahte korelasyon örneği: Super Bowl'u AFC takımı kazanırsa borsa kötü, NFC takımı kazanırsa iyi bir yıl geçirir (orijinal teori eski AFL ve NFL'e dayanıyordu). Kitaba göre 1967–2008 arasında piyasa yönünü (Dow Jones ile) 42'de 34 kez doğru tahmin etti. "
       "Güçlü tarihsel korelasyonun gelecek performansı öngördüğüne inanmamalıyız: bir futbol maçının sonucunun borsanın yıllık getirisini etkilemesi için hiçbir sebep yok. Bir korelasyona güvenmeden önce ilişkinin sürmesi için <b>temel bir sebebe</b> inanmalısın.",
       "Often stated, equally often misunderstood. It doesn't mean correlation can't be <b>evidence</b> of a causal link; only that its presence doesn't <b>on its own</b> prove one; further research must identify a plausible mechanism. "
       "A spurious example: if an AFC team wins the Super Bowl the market has a bad year, if NFC a good one (the original theory used the old AFL and NFL). Per the book, from 1967 to 2008 it called the market's direction (via the Dow) 34 out of 42 times. "
       "We shouldn't believe this strong history predicts the future: there's no reason a football game should affect the market's yearly return. Before trusting a correlation, believe in a <b>fundamental reason</b> for it to hold."),
      dd({"intu": "Mekanizması olmayan korelasyon, yeterince veri taranınca bulunan bir tesadüftür.", "simple": "Korelasyon kanıt olabilir ama ispat değildir; mekanizma ara.",
          "use": "Backtest'te bulunan bir sinyale para bağlamadan önce ekonomik gerekçe aramak için.", "hook": "'Super Bowl borsayı yönetmez.'"},
         {"intu": "A correlation with no mechanism is a coincidence found by mining enough data.", "simple": "Correlation can be evidence, not proof; look for a mechanism.",
          "use": "To demand an economic rationale before funding a backtested signal.", "hook": "'The Super Bowl doesn't run the market.'"})),
    C("sot-15-004", "atom", "266–267 (Şekil B.3–B.5)",
      ("Korelasyonun 'doğrusal' olmasının sonucu nedir? Yüksek korelasyonlu getiriler fiyatların birlikte hareket ettiği anlamına gelir mi? Getiri korelasyonu ile volatilite korelasyonu arasındaki fark nedir?",
       "What is the consequence of correlation being 'linear'? Do highly correlated returns mean prices move together? What's the difference between return correlation and volatility correlation?"),
      ("(1) Korelasyon <b>doğrusal</b> ilişkinin derecesini ölçer: değişkenler düşük korelasyonlu olup çok açık ve güçlü bir ilişkiye sahip olabilir (Şekil B.3: korelasyon sadece −0,258 ama ilişki apaçık). "
       "(2) Korelasyon 'şeyler birlikte hareket ediyor' demez; özellikle dalgalanmaların bir ilişkisi olduğunu söyler; değişkenler yine de birbirinden uzaklaşabilir: Şekil B.4'teki iki 'fiyat' serisinin getirileri çok yüksek korelasyonlu (0,9994) ama açıkça <b>zıt yönlere</b> gidiyor. "
       "(3) Yüksek korelasyonlu getiri serileri volatilitelerin yüksek korelasyonlu olduğunu gerektirmez; neredeyse tam korelasyonlu getiriler ve tamamen bağımsız volatiliteler olabilir (çoğu çok varlıklı opsiyon fiyatlama formülünün merkezi varsayımı). Getiri korelasyonu dalgalanmaların <b>yönünün</b>, vol korelasyonu <b>büyüklüğünün</b> bağımlılığı hakkında bir şey söyler. Şekil B.5: getiriler pozitif korele (0,4), ama biri sakinken diğeri gürültülü olduğu için volatiliteler negatif korele.",
       "(1) Correlation measures <b>linear</b> association: variables can have low correlation yet a very clear, strong relationship (Figure B.3: correlation only −0.258 but the relationship is obvious). "
       "(2) Correlation doesn't say 'things move together'; it says fluctuations are related; variables may still drift apart: Figure B.4's two 'price' series have returns correlated at 0.9994 yet move in <b>opposite directions</b>. "
       "(3) Highly correlated returns needn't mean highly correlated volatilities; near-perfectly correlated returns can have fully independent vols (a central assumption of most multi-asset option pricing formulas). Return correlation speaks to the codependence of the <b>direction</b> of fluctuations, vol correlation to their <b>size</b>. Figure B.5: returns correlated positively (0.4) but vols negatively, as one is quiet when the other is noisy."),
      dd({"intu": "Getiri korelasyonu günlük adımların yönünü ölçer, fiyat seviyelerinin yolunu değil.", "simple": "Doğrusal değilse kaçırır; getiri ≠ seviye; yön ≠ büyüklük.",
          "use": "Pair trade ve spread hedge'lerinde getiri korelasyonunun seviye yakınsamasını garanti etmediğini hatırlamak için.", "hook": "'0,9994 korele, zıt yönde.'"},
         {"intu": "Return correlation measures the direction of daily steps, not the path of price levels.", "simple": "Misses nonlinearity; returns ≠ levels; direction ≠ size.",
          "use": "To remember in pairs trades and spread hedges that return correlation doesn't guarantee level convergence.", "hook": "'Correlated 0.9994, moving apart.'"})),
    C("sot-15-005", "atom", "269",
      ("Korelasyon hesaplarken neden eşzamanlı gözlemler kullanılmalı? DAX–S&P 500 örneği ne gösterir?",
       "Why must synchronous observations be used when computing correlations? What does the DAX–S&P 500 example show?"),
      ("Alman DAX endeksi ile S&P 500 arasındaki korelasyon her endeksin <b>kapanış</b> fiyatıyla hesaplanırsa yaklaşık <b>0,58</b> çıkar; <b>eşzamanlı</b> veriyle yaklaşık <b>0,9</b>. İkincisi piyasaların gerçek bağımlılığının çok daha iyi göstergesi. Farklı saatlerde kapanan piyasaların kapanışları farklı bilgi setlerini yansıtır ve korelasyonu yapay olarak düşürür.",
       "Computing the German DAX–S&P 500 correlation from each index's <b>closing</b> price gives about <b>0.58</b>; with <b>synchronous</b> data about <b>0.9</b>. The latter is far more indicative of true interdependence. Closes at different times reflect different information sets and artificially depress correlation."),
      dd({"intu": "Farklı saatlerde alınan fotoğraflar aynı anı göstermez.", "simple": "Kapanışla 0,58, eşzamanlı 0,9.",
          "use": "BİST ile ABD/Avrupa piyasaları arasında korelasyon ve hedge oranı hesaplarken eşzamanlı (aynı saat) fiyat kullanmak için.", "hook": "'Aynı saat, gerçek korelasyon.'"},
         {"intu": "Photos taken at different times don't show the same moment.", "simple": "Closes give 0.58, synchronous data 0.9.",
          "use": "To use same-time prices when computing correlations and hedge ratios across time zones.", "hook": "'Same clock, true correlation.'"})),
    C("sot-15-006", "varyasyon", "267–269 (Tablo B.1, Şekil B.6)",
      ("Anscombe dörtlüsü nedir? Dört veri setinin ortak istatistikleri nelerdir ve grafikler neyi ortaya çıkarır? Ders nedir?",
       "What is Anscombe's Quartet? What statistics do the four data sets share, and what do the plots reveal? What's the lesson?"),
      ("Korelasyon tek başına değişkenler arasındaki ilişki hakkında pek bir şey söylemez. Her x değişkeninin ortalaması 9,0 ve varyansı 10,0; her y'nin ortalaması 7,5 ve varyansı 3,75; her x–y çiftinin korelasyonu <b>0,816</b> ve doğrusal regresyon doğrusu aynı: \\(y = 3 + 0{,}5x\\). "
       "Grafikler: (1) normal dağılmış görünüyor, regresyon için iyi aday; (2) güçlü ama çok doğrusal olmayan ilişki; (3) çok iyi doğrusal ilişki ama tek bir aykırı değer; (4) yine tek aykırı değer, ama y değerleri x'lerle tamamen ilgisiz görünüyor. "
       "Bağımlılığı korelasyonla tanımlayan model iyi olabilir ama sadece veri iki değişkenli doğrusal ise; çoğu zaman çok daha fazlası oluyor. Herhangi bir veriyle ilk yapılacak şey: <b>ona bakmak!</b>",
       "Correlation alone says little about a relationship. Each x has mean 9.0 and variance 10.0; each y mean 7.5 and variance 3.75; each x–y correlation is <b>0.816</b> and the regression line is identical: \\(y = 3 + 0.5x\\). "
       "Plots: (1) looks normally distributed, a good regression candidate; (2) a strong but highly nonlinear relationship; (3) a very good linear relationship with one outlier; (4) one outlier too, but y seems unrelated to x. "
       "A model characterizing co-association by correlation may be good, but only for bivariate linear data; often much more is going on. The first thing to do with any data is <b>look at it!</b>"),
      ex=("Python ile kontrol: dört sette x ortalaması 9,0, y ortalaması 7,50, korelasyon 0,816, regresyon \\(y \\approx 3{,}00 + 0{,}500x\\) ✓. Kitaptaki varyanslar <b>popülasyon</b> varyansı (N'ye bölünmüş): x 10,0, y ≈ 3,75; örneklem varyansı (N − 1) ile x 11,0, y ≈ 4,12 olur.",
          "Checked in Python: in all four sets x mean 9.0, y mean 7.50, correlation 0.816, regression \\(y \\approx 3.00 + 0.500x\\) ✓. The book's variances are <b>population</b> variances (divided by N): x 10.0, y ≈ 3.75; sample variances (N − 1) give x 11.0, y ≈ 4.12."),
      d=dd({"intu": "Aynı özet istatistikler bambaşka veri şekillerini gizleyebilir.", "simple": "Dört set, aynı ortalama/varyans/korelasyon/regresyon; dört farklı hikâye.",
            "use": "Bir korelasyona dayanan hedge ya da stratejiden önce mutlaka saçılım grafiği çizmek için.", "hook": "'Önce grafiğe bak.'"},
           {"intu": "Identical summary statistics can hide wildly different data shapes.", "simple": "Four sets, same mean/variance/correlation/regression; four different stories.",
            "use": "To always plot a scatter before trusting a correlation-based hedge or strategy.", "hook": "'Plot it first.'"})),
    C("sot-15-007", "zorlayici", "270 (Şekil B.7)",
      ("Simpson paradoksu nedir? Kitaptaki örnekte alt grupların ve tüm verinin korelasyonu nedir? Trader için anlamı nedir?",
       "What is Simpson's paradox? In the book's example, what are the subgroup and overall correlations? What does it mean for a trader?"),
      ("Ayrı veri gruplarının birleştirilmesinden sonuç çıkarırken dikkatli ol: iki alt kümenin pozitif korelasyonu olup tüm kümenin <b>negatif</b> korelasyon göstermesi mümkün; bu Simpson paradoksunun bir örneği. Şekil B.7: verinin her iki yarısının korelasyonu <b>1</b>, ama tüm veri setinin korelasyonu <b>−0,4739</b>. "
       "Trader için: farklı rejimlerden (ör. yüksek ve düşük vol dönemleri ya da farklı piyasa koşulları) gelen veriyi birleştirip tek bir korelasyon ya da hedge oranı hesaplamak, her rejimdeki gerçek ilişkinin tersini gösterebilir.",
       "Be careful drawing conclusions from combined groups: two subsets can each be positively correlated while the whole set is <b>negatively</b> correlated; an example of Simpson's paradox. Figure B.7: both halves have correlation <b>1</b>, but the whole set <b>−0.4739</b>. "
       "For traders: pooling data from different regimes (e.g. high- and low-vol periods or different market conditions) into one correlation or hedge ratio can show the opposite of the true relationship within each regime."),
      dd({"intu": "Gruplar arası fark, grup içi ilişkiyi tersine çevirecek kadar büyük olabilir.", "simple": "Alt gruplar +1, toplam −0,47.",
          "use": "Korelasyon ve beta tahmininde rejimleri ayırarak hesaplamak için.", "hook": "'Parçalar +1, bütün −0,47.'"},
         {"intu": "Between-group differences can be large enough to reverse the within-group relationship.", "simple": "Subgroups +1, total −0.47.",
          "use": "To estimate correlations and betas separately by regime.", "hook": "'Parts +1, whole −0.47.'"})),
]
