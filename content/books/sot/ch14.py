CHAPTER = {"no": 14, "pages": "253–262", "short": "A",
           "label": {"tr": "Ek A", "en": "Appendix A"},
           "title": {"tr": "Ek A: Dağılımlar", "en": "Appendix A: Distributions"}}

def C(id, t, src, q, a, d, ex=None, img=None):
    out = dict(id=id, t=t, src=src, q=q, a=a, d=d)
    if ex: out["ex"] = ex
    if img: out["img"] = img
    return out

def dd(tr, en):
    return {"tr": tr, "en": en}

CARDS = [
    C("sot-14-001", "formul", "253–254 (Şekil A.1)",
      ("Olasılık yoğunluk fonksiyonu ile kümülatif dağılım fonksiyonu nedir? Normal dağılımın yoğunluğunu yaz; parametreleri nedir ve standart sapma aralıklarında ne kadar sonuç bulunur?",
       "What are the probability density function and the cumulative distribution function? Write the normal density; what are its parameters, and how many outcomes fall within standard-deviation bands?"),
      ("Bir değişkenin dağılımı, belirli sayıda denemede her sonucun göreli sıklığını verir. Belirli bir değerin olasılığını veren fonksiyon <b>olasılık yoğunluk fonksiyonu</b>; tamamen eşdeğer bir tanım, belirli bir değerin ya da daha küçüğünün olasılığı: <b>kümülatif dağılım fonksiyonu</b> (bazen sadece dağılım fonksiyonu). "
       "En faydalı dağılımlardan biri <b>normal</b> (Gauss, çan eğrisi): birçok durumu tanımlayan, matematiksel olarak işlenebilir sürekli bir dağılım: \\[n(x) = \\frac{1}{\\sigma\\sqrt{2\\pi}}\\exp\\left(-\\frac{(x - \\mu)^2}{2\\sigma^2}\\right)\\] İki parametre: konum \\(\\mu\\), ölçek \\(\\sigma\\). "
       "Kitaba göre sonuçların yaklaşık %68'i bir, %95'i iki, %99'u üç standart sapma içinde. Diğer dağılımların çoğu tam tanım için daha fazla parametre ister.",
       "A variable's distribution gives the relative frequency of each outcome over trials. The function giving the probability of a value is the <b>probability density function</b>; an equivalent characterization, the probability of a value or anything smaller, is the <b>cumulative distribution function</b> (sometimes just the distribution function). "
       "One of the most useful is the <b>normal</b> (Gaussian, bell curve): a continuous, tractable distribution describing many situations: \\[n(x) = \\frac{1}{\\sigma\\sqrt{2\\pi}}\\exp\\left(-\\frac{(x - \\mu)^2}{2\\sigma^2}\\right)\\] Two parameters: location \\(\\mu\\), scale \\(\\sigma\\). "
       "Per the book, about 68% of outcomes lie within one, 95% within two, 99% within three standard deviations. Most other distributions need more parameters."),
      ex=("Kesin değerler: \\(\\pm 1\\sigma\\) %68,27, \\(\\pm 2\\sigma\\) %95,45, \\(\\pm 3\\sigma\\) <b>%99,73</b>; kitaptaki '%99' yuvarlanmış (alt sınır olarak doğru).",
          "Exact values: \\(\\pm 1\\sigma\\) 68.27%, \\(\\pm 2\\sigma\\) 95.45%, \\(\\pm 3\\sigma\\) <b>99.73%</b>; the book's '99%' is rounded (true as a lower bound)."),
      d=dd({"intu": "Normal dağılım iki sayıyla (merkez ve genişlik) tamamen tanımlanır.", "simple": "68–95–99,7 kuralı.",
            "sym": [["\\mu", "konum (ortalama)"], ["\\sigma", "ölçek (standart sapma)"], ["n(x)", "normal yoğunluk"]],
            "use": "Günlük getiri hareketlerini σ birimleriyle düşünüp 'olağan dışı' hareketi tanımlamak için.", "hook": "'68–95–99,7.'"},
           {"intu": "The normal distribution is fully described by two numbers (center and width).", "simple": "The 68–95–99.7 rule.",
            "sym": [["\\mu", "location (mean)"], ["\\sigma", "scale (std dev)"], ["n(x)", "normal density"]],
            "use": "To think of daily moves in σ units and define an 'unusual' move.", "hook": "'68–95–99.7.'"})),
    C("sot-14-002", "varyasyon", "254–256 (Tablo A.1, Şekil A.2)",
      ("Ortalama, medyan ve mod nedir? '%50 insan ortalamanın üstündedir' neden yanlış? 11 profesyonel sporcunun boyu örneği ne gösterir ve bahsin türü hangi istatistiğin önemli olduğunu nasıl belirler?",
       "What are the mean, median and mode? Why is '50% of people are above average' wrong? What does the 11-athlete height example show, and how does the bet type determine which statistic matters?"),
      ("Ortalama dağılımın merkezini anlatmaya çalışır (yanlış biçimde 'tipik değer nedir?' sorusunu cevaplar): \\(\\bar{x} = \\frac{1}{N}\\sum_{i=1}^{N} x_i\\). <b>Medyan</b>: sonuçların %50'si üstünde, %50'si altında olan değer; <b>mod</b>: en sık değer. İnsanlar bunların yaklaşık eşdeğer olduğunu varsayınca başı belaya girer: doğru ifade '%50 insan <b>medyanın</b> üstündedir'. "
       "Örnek: 11 sporcu (10'u 2009 Belmont Stakes jokeyi, biri basketbolcu Yao Ming, 7'6\"): ortalama 5'6,3\", medyan 5'4\", mod 5'3\"; ortalamanın üstünde sadece bir kişi var, ortalama verinin anlamlı bir özeti değil. Verini temelden anlamalı ve en uygun istatistiği kullanmalısın. "
       "Rastgele bir kişinin boyuna eşit paralı bahis (doğruysan 1$ kazan, yanlışsan 1$ kaybet) → adil değer <b>medyan</b>. Tahminden sapan her inç için 1$ ödeyen doğrusal bahiste tüm dağılım önemli: medyanın en fazla 2 inç altında (−2$) ama 26 inç üstünde (+26$) olabilirsin.",
       "The mean tries to describe the center (inaccurately answering 'what is typical?'): \\(\\bar{x} = \\frac{1}{N}\\sum_{i=1}^{N} x_i\\). The <b>median</b> has 50% of outcomes above and below; the <b>mode</b> is the most common value. Trouble comes from assuming they're roughly equivalent: the correct statement is '50% of people are above the <b>median</b>'. "
       "Example: 11 athletes (10 jockeys from the 2009 Belmont Stakes, plus basketball player Yao Ming, 7'6\"): mean 5'6.3\", median 5'4\", mode 5'3\"; only one person is above average and the mean summarizes nothing sensibly. Understand your data and use the most appropriate statistic. "
       "An even-money bet on a random person's height ($1 win/lose) → fair value is the <b>median</b>. A linear bet paying $1 per inch of deviation needs the whole distribution: at most 2 inches below the median (−$2) but 26 above (+$26)."),
      ex=("Python ile kontrol (inç): ortalama 66,27 = 5'6,3\", medyan 64 = 5'4\", mod 63 = 5'3\"; en küçük 62 (medyanın 2 altı), en büyük 90 (26 üstü).",
          "Checked in Python (inches): mean 66.27 = 5'6.3\", median 64 = 5'4\", mode 63 = 5'3\"; min 62 (2 below median), max 90 (26 above)."),
      d=dd({"intu": "Tek bir uç değer ortalamayı sürükler, medyanı sürüklemez.", "simple": "Eşit paralı bahis → medyan; doğrusal ödemeli bahis → tüm dağılım.",
            "sym": [["\\bar{x}", "örneklem ortalaması"], ["N", "eleman sayısı"]],
            "use": "Opsiyon payoff'unun doğrusal mı ikili mi olduğuna göre doğru 'merkez' istatistiğini seçmek için.", "hook": "'Jokeyler ve Yao Ming.'"},
           {"intu": "One outlier drags the mean but not the median.", "simple": "Even-money bet → median; linear-payoff bet → the whole distribution.",
            "sym": [["\\bar{x}", "sample mean"], ["N", "number of elements"]],
            "use": "To pick the right 'center' statistic depending on whether a payoff is linear or binary.", "hook": "'Jockeys and Yao Ming.'"})),
    C("sot-14-003", "formul", "256",
      ("Çarpıklık (skewness) nedir ve örneklem için nasıl tanımlanır? Neden standart sapmanın küpüne bölünür? Sporcu boyları örneğinde değeri nedir?",
       "What is skewness and how is it defined for a sample? Why is it divided by the cube of the standard deviation? What is its value in the athlete example?"),
      ("Bir uç değerin sonuçları çarpıtması; çarpıklık normalize edilmiş <b>üçüncü moment</b> (ikinci momenti atlamak mantıksız görünebilir ama tek momentler asimetrik özellikleri ölçer): \\[\\gamma_1 = \\frac{N}{(N - 1)(N - 2)}\\sum_{i=1}^{N}\\frac{(x_i - \\bar{x})^3}{\\sigma^3}\\] "
       "Üçüncü moment standart sapmanın küpüne bölünerek normalize edilir ki varyanstan bağımsız olsun; böylece dağılımlardaki daha yüksek mertebe farklar izole edilir. Çarpıklık ortalama etrafındaki asimetriyi ölçer; pozitif çarpık dağılımlarda daha çok aşırı büyük değer var. Sporcu boyları dağılımının çarpıklığı <b>3,2</b>.",
       "An extreme outlier skews results; skewness is the normalized <b>third moment</b> (skipping the second may seem odd, but odd moments measure asymmetric features): \\[\\gamma_1 = \\frac{N}{(N - 1)(N - 2)}\\sum_{i=1}^{N}\\frac{(x_i - \\bar{x})^3}{\\sigma^3}\\] "
       "Dividing by the cube of the standard deviation makes it independent of variance, isolating higher-order differences. Skewness measures asymmetry about the mean; positively skewed distributions have more extreme large values. The athletes' heights have skewness <b>3.2</b>."),
      ex=("Python ile kontrol (A.3 formülü, örneklem standart sapmasıyla): 3,18 ≈ 3,2 ✓.",
          "Checked in Python (formula A.3, with the sample standard deviation): 3.18 ≈ 3.2 ✓."),
      d=dd({"intu": "Küpü almak işareti korur: sağdaki uç değerler pozitif, soldakiler negatif çarpıklık yaratır.", "simple": "Çarpıklık = normalize 3. moment; pozitif = sağ kuyruk uzun.",
            "sym": [["\\gamma_1", "örneklem çarpıklığı"], ["\\sigma^3", "standart sapmanın küpü"]],
            "use": "Opsiyon stratejisi K/Z dağılımlarının asimetrisini (ör. market maker'ın negatif çarpıklığı) sayısallaştırmak için.", "hook": "'Tek moment = asimetri.'"},
           {"intu": "Cubing keeps the sign: right-side outliers give positive skew, left-side negative.", "simple": "Skewness = normalized 3rd moment; positive = long right tail.",
            "sym": [["\\gamma_1", "sample skewness"], ["\\sigma^3", "cube of the std dev"]],
            "use": "To quantify asymmetry of strategy P/L distributions (e.g. a market maker's negative skew).", "hook": "'Odd moments = asymmetry.'"})),
    C("sot-14-004", "formul", "256–258",
      ("Dağılımın genişliği hangi iki soruyla ilgilidir? Varyans, standart sapma, ortalama mutlak sapma, medyan mutlak sapma, aralık ve çeyrekler arası aralığı tanımla; her birinin kuyruklara duyarlılığı nedir?",
       "What two questions does a distribution's width involve? Define variance, standard deviation, mean absolute deviation, median absolute deviation, range and interquartile range; how sensitive is each to the tails?"),
      ("Ortalama gibi genişlik ölçüleri de bazı yönlere kördür. İki soru: değerler <b>merkeze yakın</b> ne kadar yayılmış? <b>Kuyruklar</b> ne kadar yayılmış? Farklı istatistikler bunlara farklı ağırlık verir. "
       "<b>Varyans</b> \\[s^2 = \\frac{1}{N - 1}\\sum_{i=1}^{N}(x_i - \\bar{x})^2\\] ortalamadan karesel uzaklıkların ortalaması; kare alma uç değerlere daha çok ağırlık verir (1 birim uzak nokta toplama 1, 5 birim uzak nokta 25 ekler) → kuyruk elemanlarına çok duyarlı ve tanım gereği az oldukları için ciddi örnekleme sorunları. <b>Standart sapma</b> karekökü, orijinal veriyle aynı birimde olduğu için daha kolay kavranır. "
       "<b>Ortalama mutlak sapma</b> \\[MD = \\frac{1}{N}\\sum_{i=1}^{N}|x_i - \\bar{x}|\\] uç değerlere daha az ağırlık, ama mutlak değer analitik hesabı zorlaştırır. <b>Medyan mutlak sapma</b> \\[MAD = \\text{medyan}(|x_i - x_{medyan}|)\\] kuyruklardan daha da az etkilenir. "
       "<b>Aralık</b>: en büyük eksi en küçük; sadece iki uç değere dayanır, merkezin değişkenliğini hiç ölçmez. <b>Çeyrekler arası aralık</b>: 75. eksi 25. yüzdelik; merkezin değişkenliğini ölçer, kuyruklar hakkında bilgi vermez.",
       "Like the mean, width measures are blind to some aspects. Two questions: how spread are values <b>near the center</b>? How spread are the <b>tails</b>? Statistics weight these differently. "
       "<b>Variance</b> \\[s^2 = \\frac{1}{N - 1}\\sum_{i=1}^{N}(x_i - \\bar{x})^2\\] the average squared distance from the mean; squaring weights extremes more (a point 1 unit away adds 1, 5 units adds 25) → very tail-sensitive, with severe sampling issues since tail events are few. The <b>standard deviation</b>, its square root, is easier to grasp in the data's units. "
       "<b>Mean absolute deviation</b> \\[MD = \\frac{1}{N}\\sum_{i=1}^{N}|x_i - \\bar{x}|\\] less weight on extremes, but the absolute value hampers analytics. <b>Median absolute deviation</b> \\[MAD = \\text{median}(|x_i - x_{median}|)\\] even less affected by tails. "
       "<b>Range</b>: largest minus smallest; based on two extremes, measuring nothing of the center. <b>Interquartile range</b>: 75th minus 25th percentile; measures the center, says nothing of tails."),
      dd({"intu": "Her yayılım ölçüsü dağılımın farklı bir bölgesine bakan bir mercek.", "simple": "Varyans kuyruğa duyarlı; MAD ve IQR merkeze odaklı; aralık sadece uçlar.",
          "sym": [["s^2", "örneklem varyansı"], ["MD", "ortalama mutlak sapma"], ["MAD", "medyan mutlak sapma"], ["IQR", "çeyrekler arası aralık"]],
          "use": "Kalın kuyruklu getirilerde vol tahmini için standart sapmanın yanında MAD'i de izlemek için.", "hook": "'Kare uçları büyütür.'"},
         {"intu": "Each spread measure is a lens on a different region of the distribution.", "simple": "Variance tail-sensitive; MAD and IQR center-focused; range only extremes.",
          "sym": [["s^2", "sample variance"], ["MD", "mean absolute deviation"], ["MAD", "median absolute deviation"], ["IQR", "interquartile range"]],
          "use": "To track MAD alongside standard deviation when estimating vol on fat-tailed returns.", "hook": "'Squaring magnifies extremes.'"})),
    C("sot-14-005", "varyasyon", "258–259 (Şekil A.3–A.5)",
      ("Normal, Cauchy ve düzgün dağılımlardan 10.000'er rastgele sayı: standart sapma, medyan mutlak sapma ve aralık değerleri nedir ve her biri hangi yayılım ölçüsünün uygun olduğunu nasıl gösterir?",
       "10,000 random numbers each from normal, Cauchy and uniform distributions: what are the standard deviation, median absolute deviation and range, and what does each show about which spread measure fits?"),
      ("<b>Normal</b>: sd 1,003, MAD 0,6746, aralık 7,80. Simetrik, iyi davranışlı kuyruklar, merkezde tek tepe; MAD kuyruklara az ağırlık verdiği için sd'den biraz küçük; ~8'lik aralık uç değerlerin ortalamadan ~4 sd içinde olduğunu gösterir. Veri normale iyi yaklaşıyorsa sd makul yayılım tahmincisi. "
       "<b>Cauchy</b>: sd 393,79, MAD 0,986, aralık 54.206. Simetrik ama kalın kuyruklu ve belirgin tepeli; daha çok veri toplamak ortalama ya da sd için daha doğru tahmin vermez → <b>sd yayılım ölçüsü olarak işe yaramaz</b>. Histograma bakınca verinin neredeyse tamamı −5 ile 5 arasında; birkaç aşırı değer sd ve aralığı devasa yapar. MAD normaldekinden sadece biraz büyük ve açıkça daha iyi ölçü. "
       "<b>Düzgün</b>: sd 1,148, MAD 0,994, aralık 3,999. Sınırlı aralık, kesik kuyruklar; sd ve MAD normal ve Cauchy'dekinden daha yakın.",
       "<b>Normal</b>: sd 1.003, MAD 0.6746, range 7.80. Symmetric, well-behaved tails, single central peak; MAD a bit below sd since it weights tails less; a range near 8 puts extremes within ~4 sd. If data are near normal, sd is a sensible spread estimator. "
       "<b>Cauchy</b>: sd 393.79, MAD 0.986, range 54,206. Symmetric but heavy-tailed and sharply peaked; more data doesn't give better estimates of the mean or sd → <b>sd is useless as a spread measure</b>. The histogram shows almost all data between −5 and 5; a few extremes make sd and range enormous. MAD is only slightly larger than for the normal and clearly the better measure. "
       "<b>Uniform</b>: sd 1.148, MAD 0.994, range 3.999. Limited range, truncated tails; sd and MAD closer than for normal or Cauchy."),
      ex=("Teorik değerlerle tutarlı: standart normalin MAD'i \\(\\approx 0{,}6745\\); standart Cauchy'nin MAD'i 1; \\([-2, 2]\\) düzgün dağılımında sd \\(4/\\sqrt{12} \\approx 1{,}155\\), MAD 1 (aralık ~4'ten bu dağılım çıkarılır).",
          "Consistent with theory: the standard normal's MAD \\(\\approx 0.6745\\); the standard Cauchy's MAD is 1; for uniform on \\([-2, 2]\\), sd \\(4/\\sqrt{12} \\approx 1.155\\) and MAD 1 (inferred from the ~4 range)."),
      d=dd({"intu": "Kalın kuyrukta standart sapma birkaç uç değerin esiri olur; medyan bazlı ölçüler sakin kalır.", "simple": "Normal: sd iyi; Cauchy: sd işe yaramaz, MAD iyi; düzgün: ikisi yakın.",
            "use": "Getiri serinin kuyruk kalınlığına göre sd mi MAD mi kullanacağına karar vermek için.", "hook": "'Cauchy'de sd yalan söyler.'"},
           {"intu": "With fat tails the standard deviation is hostage to a few extremes; median-based measures stay calm.", "simple": "Normal: sd fine; Cauchy: sd useless, MAD good; uniform: both close.",
            "use": "To choose sd or MAD depending on your return series' tail weight.", "hook": "'In Cauchy, sd lies.'"})),
    C("sot-14-006", "atom", "259–260",
      ("İstatistikçilerin iki tür sağlamlığı nedir? Standart sapma, medyan mutlak sapma ve çeyrekler arası aralık bunlar açısından nasıl değerlendirilir? Pratikte hangisi seçilmeli?",
       "What are the statisticians' two types of robustness? How do the standard deviation, median absolute deviation and interquartile range fare? Which should be chosen in practice?"),
      ("Cevap 'duruma bağlı' ve en önemlisi altta yatan dağılımın ne olduğunu düşündüğümüze bağlı; onu bilmiyoruz, veriden çıkarmaya çalışıyoruz. Genel olarak sağlamlık, normal olmamanın etkilerine duyarsızlık. "
       "<b>Geçerlilik sağlamlığı</b>: bir değişkenlik ölçüsünün güven aralıklarının, gerçek dağılım ne olursa olsun gerçek değeri %95 ihtimalle kapsaması. <b>Etkinlik sağlamlığı</b>: kalın kuyruklarla uğraşırken yüksek etkinlik: güven aralıkları gerçek şekli bilseydik yapabileceğimizin en iyisi kadar dar. "
       "Standart sapma dağılım normalse yapabileceğimizin en iyisi, ama geçerlilik sağlamlığı yok: dağılım normal değilse güven aralıkları hassasiyetini kaybeder. MAD ve IQR geçerlilik sağlamlığına sahip ama etkinlik sağlamlığında özellikle güçlü değiller. Veri normale makul yaklaşıyorsa sd, değilse alternatif ölçülerden biri daha iyi.",
       "The answer is 'it depends', above all on what we think the true distribution is; we don't know it, we're inferring it from data. Generally, robustness is insensitivity to nonnormality. "
       "<b>Robustness of validity</b>: confidence intervals for a variability measure cover the true value 95% of the time whatever the true distribution. <b>Robustness of efficiency</b>: high effectiveness with fat tails: intervals nearly as narrow as the best possible if we knew the true shape. "
       "The standard deviation is the best we can do if the distribution is normal, but lacks robustness of validity: intervals lose precision if not normal. MAD and IQR have robustness of validity but aren't particularly strong on efficiency. Near-normal data → sd; otherwise an alternative is better."),
      dd({"intu": "Normalde en iyi olan ölçü, normal dışında en kırılgan olabilir.", "simple": "sd: normalde optimal, kırılgan; MAD/IQR: sağlam ama daha az etkin.",
          "use": "Risk modellerinde dağılım varsayımına göre yayılım ölçüsünü seçmek için.", "hook": "'Optimal ama kırılgan.'"},
         {"intu": "The measure that's best under normality can be the most fragile outside it.", "simple": "sd: optimal under normality, fragile; MAD/IQR: robust but less efficient.",
          "use": "To pick a spread measure in risk models according to the distributional assumption.", "hook": "'Optimal but fragile.'"})),
    C("sot-14-007", "zorlayici", "260–262 (Şekil A.6–A.7)",
      ("Basıklık (kurtosis) nedir, örneklem formülü nedir ve 'fazla basıklık' ne demek? A = (−4, −3, 0, 3, 4) ve B = (−5, 0, 0, 0, 5) dağılımları kurtosis'in gerçekte neyi ölçtüğünü nasıl gösterir?",
       "What is kurtosis, what is its sample formula, and what is 'excess kurtosis'? How do distributions A = (−4, −3, 0, 3, 4) and B = (−5, 0, 0, 0, 5) show what kurtosis really measures?"),
      ("Kuyruklardaki kütle miktarının standardize dördüncü moment, <b>basıklık</b>, ile ölçüldüğü sık söylenir: \\[\\gamma_2 = \\frac{(N + 1)N}{(N - 1)(N - 2)(N - 3)}\\sum_{i=1}^{N}\\frac{(x_i - \\bar{x})^4}{\\sigma^4}\\] Normalin basıklığı 3; 3 çıkarılınca <b>fazla basıklık</b>: normale göre kalın kuyruk miktarı (bazıları fazla basıklığa da basıklık der, kontrol etmek gerekir). "
       "Basıklık 'kalın kuyruk' ya da 'sivrilik' ölçer, ama daha incelikli: A ve B ikisi de sıfır ortalamalı, sıfır çarpık, standart sapması 3,54; ama çok farklı görünür. Kitaba göre A'nın basıklığı 0,392, B'nin 5. Basıklık dağılım tam <b>iki tepeli</b> iken minimumdur; artan basıklık dağılımın iki tepelilikten ne kadar uzaklaştığının ölçüsü. "
       "Daha az iki tepeli yapmak için kütle hem ortaya hem kanatlara kaydırılmalı → B hem daha sivri hem daha kalın kuyruklu (<b>kalın kuyruklar ince omuzlar</b> demek). Trader için önemli: dağılımlar en çok fiyatlama modelleri ve sonuç takibinde önemli.",
       "It's often said tail mass is measured by the standardized fourth moment, <b>kurtosis</b>: \\[\\gamma_2 = \\frac{(N + 1)N}{(N - 1)(N - 2)(N - 3)}\\sum_{i=1}^{N}\\frac{(x_i - \\bar{x})^4}{\\sigma^4}\\] The normal has kurtosis 3; subtracting 3 gives <b>excess kurtosis</b>, fat tails relative to normal (some call excess kurtosis kurtosis, so check). "
       "Kurtosis measures 'fat tails' or 'peakedness', but more subtly: A and B both have zero mean, zero skew, standard deviation 3.54, yet look very different. Per the book, A's kurtosis is 0.392 and B's 5. Kurtosis is minimal for a perfectly <b>bimodal</b> distribution; rising kurtosis measures departure from bimodality. "
       "To make a distribution less bimodal, mass must shift both to the middle and to the wings → B is both more peaked and more tail-heavy (<b>fat tails imply thin shoulders</b>). For traders, distributions matter most in pricing models and tracking results."),
      ex=("Python ile kontrol: her ikisinin örneklem standart sapması \\(\\sqrt{50/4} = 3{,}536\\) ✓. Basıklık değerleri tanıma göre değişir: A.7 formülü aynen uygulanınca A 5,392, B 10,0; standart sapma düzeltmeli fazla basıklık (Excel KURT) A −2,61, B 2,00; popülasyon basıklığı A 1,35, B 2,50. Kitaptaki 0,392 ve 5 değerleri bunların hiçbiriyle tam eşleşmiyor (A.7 değerlerinden 5 çıkarılmış gibi). Hangi tanımla olursa olsun B'nin basıklığı A'dan büyük; ana fikir değişmez.",
          "Checked in Python: both have sample sd \\(\\sqrt{50/4} = 3.536\\) ✓. Kurtosis values depend on the definition: applying A.7 as printed gives A 5.392, B 10.0; bias-corrected excess kurtosis (Excel KURT) A −2.61, B 2.00; population kurtosis A 1.35, B 2.50. The book's 0.392 and 5 match none exactly (they look like A.7 minus 5). Under any definition B's kurtosis exceeds A's; the main point stands."),
      d=dd({"intu": "Basıklık 'kuyruk kalınlığı' değil, kütlenin omuzlardan hem merkeze hem kuyruklara kaçmasıdır.", "simple": "Min basıklık = iki tepeli; yüksek basıklık = sivri + kalın kuyruk + ince omuz.",
            "sym": [["\\gamma_2", "örneklem basıklığı"], ["\\gamma_2 - 3", "fazla basıklık"], ["\\sigma^4", "standart sapmanın 4. kuvveti"]],
            "steps": ["A: \\(\\sum(x - \\bar{x})^4 = 674\\), \\(\\sigma^4 = 156{,}25\\).", "B: \\(\\sum = 1.250\\).", "Her tanımda B > A."],
            "use": "Getiri dağılımının kurtosis'ini yorumlarken 'ince omuz' etkisini (orta büyüklükte hareketlerin azlığı) hatırlamak için.", "hook": "'Kalın kuyruk, ince omuz.'"},
           {"intu": "Kurtosis isn't 'tail thickness' but mass fleeing the shoulders to both center and tails.", "simple": "Min kurtosis = bimodal; high kurtosis = peaked + fat tails + thin shoulders.",
            "sym": [["\\gamma_2", "sample kurtosis"], ["\\gamma_2 - 3", "excess kurtosis"], ["\\sigma^4", "fourth power of the std dev"]],
            "steps": ["A: \\(\\sum(x - \\bar{x})^4 = 674\\), \\(\\sigma^4 = 156.25\\).", "B: \\(\\sum = 1{,}250\\).", "Under every definition B > A."],
            "use": "To remember the 'thin shoulders' effect (few medium-sized moves) when reading a return distribution's kurtosis.", "hook": "'Fat tails, thin shoulders.'"})),
]
