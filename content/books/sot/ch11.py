CHAPTER = {"no": 11, "pages": "191–213",
           "title": {"tr": "Volatilite trading", "en": "Volatility trading"}}

def C(id, t, src, q, a, d, ex=None, img=None):
    out = dict(id=id, t=t, src=src, q=q, a=a, d=d)
    if ex: out["ex"] = ex
    if img: out["img"] = img
    return out

def dd(tr, en):
    return {"tr": tr, "en": en}

_D = [0.033, 0.06, 0.099, 0.149, 0.209, 0.276, 0.348, 0.42, 0.492, 0.56, 0.623, 0.68, 0.731, 0.776, 0.814, 0.847, 0.875, 0.898, 0.918, 0.933, 0.946, 0.957, 0.966, 0.972]
_LO = [0.001, 0.017, 0.045, 0.086, 0.138, 0.199, 0.266, 0.338, 0.409, 0.479, 0.546, 0.607, 0.663, 0.713, 0.757, 0.795, 0.828, 0.856, 0.88, 0.9, 0.917, 0.931, 0.943, 0.953]
_HI = [0.065, 0.103, 0.153, 0.213, 0.281, 0.354, 0.429, 0.503, 0.574, 0.64, 0.7, 0.753, 0.799, 0.839, 0.872, 0.899, 0.922, 0.94, 0.955, 0.967, 0.976, 0.983, 0.988, 0.992]
_W = [-1, -0.5, 0, 0.5, 1, 1.5, 2, 2.5, 3]

DIAGRAMS = {
    "utility": ("payoff", {"title": "Exponential utility U(W) = −exp(−γW)", "xlabel": "Wealth", "ylabel": "Utility", "ticks": True, "hline0": False,
        "lines": [(_W, [-2.718, -1.649, -1.0, -0.607, -0.368, -0.223, -0.135, -0.082, -0.05], "γ = 1"),
                  (_W, [-1.221, -1.105, -1.0, -0.905, -0.819, -0.741, -0.67, -0.607, -0.549], "γ = 0.2", "dashed")]}),
    "wwband": ("payoff", {"title": "Whalley-Wilmott no-trade band (T=1, σ=0.3, λ=2%, γ=1)", "xlabel": "BSM call delta", "ylabel": "Hedge band", "ticks": True, "hline0": False,
        "lines": [(_D, _D, "BSM delta", "dotted"), (_D, _HI, "upper band"), (_D, _LO, "lower band", "dashed")]}),
}

CARDS = [
    C("sot-11-001", "denklem", "191–192",
      ("Volatilite trading (ya da yanlış adıyla 'volatilite arbitrajı') neyi yakalamayı hedefler? Hedge edilmiş bir opsiyonun anlık beklenen kârı ve implied vol değişiminden gelen kâr nedir?",
       "What does volatility trading (or the misnomer 'volatility arbitrage') aim to capture? What are the instantaneous expected profit of a hedged option and the profit from an implied vol change?"),
      ("Opsiyonun <b>implied volatilitesi</b> ile dayanağın <b>gerçekleşen volatilitesi</b> arasındaki farkı. Tek başına bir strateji olabilir ama her opsiyon pozisyonu kaçınılmaz olarak vol riski taşıdığı için kavramlar tüm opsiyon trader'ları için önemli. Opsiyon piyasası ileriye bakar: implied vol, opsiyon ömrü boyunca vol'ün piyasa tahmini; biz de tarihsel istatistikle tahmin yapabiliriz. Tahminimiz daha yüksekse opsiyonu alıp dayanakta hedge ederiz. "
       "Denklem 5.23'ten anlık kâr \\[\\frac{1}{2}\\Gamma S^2\\left(\\sigma^2 - \\sigma^2_{implied}\\right)\\] gamma-vega ilişkisiyle (5.32: \\(\\text{Vega} = \\sigma S^2 T\\Gamma\\)) kitap bunu \\(\\frac{\\text{Vega}}{\\sigma T}(\\sigma^2 - \\sigma^2_{implied})\\) diye yazar. "
       "İkinci kâr kaynağı implied vol'ün değişmesi: \\(\\sigma_{implied}\\)'dan alıp vol hemen \\(\\sigma\\)'ya çıkarsa kâr \\[\\text{Vega}\\,(\\sigma - \\sigma_{implied})\\] Gamma moneyness'e çok bağlı olduğu için hedge edilmiş opsiyonun kârı çok oynak ve <b>yola bağımlı</b>.",
       "The difference between an option's <b>implied volatility</b> and the underlying's <b>realized volatility</b>. It can be stand-alone, but every option position inescapably carries vol risk, so the concepts matter to all option traders. The option market is forward-looking: implied vol is its forecast of vol over the option's life; we can also forecast from historical statistics. If our forecast is higher, buy the option and hedge in the underlying. "
       "From equation 5.23 the instantaneous profit is \\[\\frac{1}{2}\\Gamma S^2\\left(\\sigma^2 - \\sigma^2_{implied}\\right)\\] and via gamma-vega (5.32: \\(\\text{Vega} = \\sigma S^2 T\\Gamma\\)) the book writes it as \\(\\frac{\\text{Vega}}{\\sigma T}(\\sigma^2 - \\sigma^2_{implied})\\). "
       "The second source is a change in implied: buying at \\(\\sigma_{implied}\\) and vol jumping to \\(\\sigma\\) gives \\[\\text{Vega}\\,(\\sigma - \\sigma_{implied})\\] Since gamma depends heavily on moneyness, a hedged option's profit is highly volatile and <b>path dependent</b>."),
      ex=("Kontrol: \\(\\text{Vega} = \\sigma S^2 T\\Gamma\\) ise \\(\\frac{1}{2}\\Gamma S^2 = \\frac{\\text{Vega}}{2\\sigma T}\\). Yani 11.2'de <b>1/2 çarpanı eksik</b>: doğrusu \\(\\frac{\\text{Vega}}{2\\sigma T}(\\sigma^2 - \\sigma^2_{implied})\\) (sayfa görüntüsünde de 1/2 yok). Bu, birim zaman başına kâr oranıdır.",
          "Check: if \\(\\text{Vega} = \\sigma S^2 T\\Gamma\\) then \\(\\frac{1}{2}\\Gamma S^2 = \\frac{\\text{Vega}}{2\\sigma T}\\). So 11.2 is <b>missing a factor of 1/2</b>: it should be \\(\\frac{\\text{Vega}}{2\\sigma T}(\\sigma^2 - \\sigma^2_{implied})\\) (the page image has no 1/2 either). It is a profit rate per unit time."),
      d=dd({"intu": "İki ayrı kâr kaynağı: gamma ile gerçekleşen vol'ü toplamak ve vega ile implied değişimini yakalamak.", "simple": "Gamma kârı ∝ σ² − σ²ᵢ; vega kârı ∝ σ − σᵢ.",
            "sym": [["\\Gamma", "gamma"], ["\\sigma", "gerçekleşen (ya da yeni) vol"], ["\\sigma_{implied}", "opsiyonun alındığı implied vol"], ["\\text{Vega}", "1 vol puanı başına değer değişimi"]],
            "use": "Bir vol pozisyonunun kârının hangi kanaldan (gamma mı vega mı) geleceğini ayırmak için.", "hook": "'Gamma gerçekleşeni, vega implied'ı trade eder.'"},
           {"intu": "Two separate profit sources: gamma harvests realized vol, vega captures implied changes.", "simple": "Gamma profit ∝ σ² − σ²ᵢ; vega profit ∝ σ − σᵢ.",
            "sym": [["\\Gamma", "gamma"], ["\\sigma", "realized (or new) vol"], ["\\sigma_{implied}", "implied vol paid"], ["\\text{Vega}", "value change per vol point"]],
            "use": "To separate which channel (gamma or vega) a vol position's profit comes from.", "hook": "'Gamma trades realized, vega trades implied.'"})),
    C("sot-11-002", "atom", "192–193",
      ("Hedge'in amacı nedir ve 'iyi hedge' nasıl tanımlanır? Hedge ile yön trade'i neden karıştırılmamalı?",
       "What is the aim of hedging, and how is 'good hedging' defined? Why shouldn't hedging and directional trading be mixed?"),
      ("Hedge, BSM çerçevesinin merkezinde: dayanağın getirisine maruziyeti kaldırıp vol maruziyetini izole etmek için gerekli. Bölüm 9'daki gibi hedge, istemediğimiz riskleri kaldırıp istediklerimize maruziyet bırakmak için tasarlanır; dayanağın yönünü trade edip para kazanma aracı değildir. "
       "Bir trader hem vol'ü hem yönü kârlı trade edebilse bile bunlar <b>iki ayrı strateji</b>; ayrıca en iyi yön trader'ının bile her zaman görüşü olmaz, oysa opsiyon trader'ının her zaman bir hedge planı olmalı. "
       "<b>Hedge'in amacı yön riskini azaltmak; iyi hedge, en az maliyetle en çok riski azaltmaktır.</b> Dayanağı istediğimiz büyüklükte ve maliyetsiz trade edebilseydik sürekli delta nötr kalırdık ve kârımız implied ile gerçekleşen vol farkının fonksiyonu olurdu.",
       "Hedging is central to BSM: needed to remove exposure to the underlying's return and isolate vol exposure. As in Chapter 9, a hedge removes the risks we don't want and keeps the ones we do; it's not a way to make money trading the underlying's direction. "
       "Even if a trader can profitably trade both vol and direction, these are <b>two separate strategies</b>; and even the best directional traders won't always have a view, while an option trader always needs a hedging plan. "
       "<b>The aim of hedging an option is to reduce directional risk; good hedging reduces the most risk for the least cost.</b> If we could trade any size costlessly, we'd stay continuously delta neutral and profit would depend on implied minus realized."),
      dd({"intu": "Hedge bir risk filtresidir, kâr motoru değil.", "simple": "En çok riski en ucuza kaldır.",
          "use": "Hedge kararlarını 'yön tahmini' ile karıştırmamak için kendine bir kural olarak.", "hook": "'Hedge yön tahmini değildir.'"},
         {"intu": "A hedge is a risk filter, not a profit engine.", "simple": "Remove the most risk for the least cost.",
          "use": "As a personal rule not to mix hedging decisions with directional views.", "hook": "'A hedge is not a directional bet.'"})),
    C("sot-11-003", "varyasyon", "193 (Tablo 11.1)",
      ("1.000$ vega ATM, 1 yıllık opsiyon short: hisse 100$, gerçek vol %40, %50'den satıldı, dayanakta spread 0,1$. Teorik kâr nedir ve farklı hedge sıklıklarında ortalama gerçekleşen kâr ne olur?",
       "Short $1,000 vega of one-year ATM options: stock $100, true vol 40%, sold at 50%, underlying spread $0.1. What is the theoretical profit, and what is the average realized profit at different hedge frequencies?"),
      ("Denklem 11.3'e göre vadeye kadar tutulursa maliyet öncesi \\(1.000 \\times (50 - 40) = 10.000\\$\\). Her hedge'te spread geçildiği için (10.000 Monte Carlo yolu ortalaması): <b>haftalık 9.791$, günlük 9.220$, günde iki kez 8.830$, günde beş kez 7.952$</b>. "
       "Hedge'i ucuz ve verimli yapmanın önemi abartılamaz: kusurlu hedge'ten gelen replikasyon riskleri beklenen kârı kolayca aşabilir. İşlem maliyetleri büyük olabilir ve kolay gözden kaçar: ömür boyunca yavaş yavaş birikir ve kısa vadeli sonuçlara odaklanan trader fark etmez.",
       "By equation 11.3, held to expiry and before costs, \\(1{,}000 \\times (50 - 40) = \\$10{,}000\\). Crossing the spread on each hedge (average of 10,000 Monte Carlo paths): <b>weekly $9,791, daily $9,220, twice daily $8,830, five times daily $7,952</b>. "
       "It's hard to overstate the importance of hedging cheaply and efficiently: replication risks from imperfect hedging can easily exceed the anticipated profit. Transaction costs can be large and easy to ignore: they accumulate gradually and traders focused on short-term results don't notice."),
      ex=("Tablo 11.1'de 'Twice faily' yazım hatası: 'Twice daily' (günde iki kez).",
          "Table 11.1's 'Twice faily' is a typo for 'Twice daily'."),
      d=dd({"intu": "Her hedge spread vergisi öder; çok sık hedge edersen edge'ini vergiye verirsin.", "simple": "10.000 teorik → 7.952 (günde 5 hedge).",
            "steps": ["Teorik: vega × vol farkı = 1.000 × 10.", "Hedge sayısı arttıkça spread maliyeti artar.", "Haftalık 9.791 → günde 5 kez 7.952."],
            "use": "VİOP'ta bir opsiyon pozisyonunun hedge sıklığını spread maliyetiyle birlikte planlamak için.", "hook": "'Sık hedge = yavaş kanama.'"},
           {"intu": "Every hedge pays a spread tax; hedge too often and your edge goes to tax.", "simple": "10,000 theoretical → 7,952 (5 hedges a day).",
            "steps": ["Theoretical: vega × vol difference = 1,000 × 10.", "More hedges, more spread cost.", "Weekly 9,791 → five times daily 7,952."],
            "use": "To plan hedge frequency together with spread cost.", "hook": "'Frequent hedging = slow bleeding.'"})),
    C("sot-11-004", "atom", "193–194",
      ("Pratikte kullanılan üç basit hedge yöntemi nedir ve ortak zayıflıkları nedir?",
       "What are the three simple hedging methods used in practice, and what is their common weakness?"),
      ("(1) <b>Düzenli zaman aralıklarında</b>: her dönem sonunda net deltayı sıfırla. Anlaşılması ve uygulanması basit ama aralık seçimi tamamen keyfi: sık hedge riski, seyrek hedge maliyeti azaltır; sezgiyi sabit, keyfi bir kuralla değiştirmek. "
       "(2) <b>Delta bandına</b>: tolere edilebilir sabit bir delta seç, aşılınca hedge et (market maker'larda ve az ürün trade edenlerde yaygın); bu da keyfi. "
       "(3) <b>Dayanak fiyat değişimine göre</b>: dayanak belirli bir miktar hareket edince delta'yı dengele; risk dayanak hareketinden geldiği için mantıklı, ama hangi değişimin seçileceğini söylemez; yüzde, dolar, teknik 'önemli' seviyeler ya da implied/tarihsel standart sapma bazında kalibrasyon ayrıca karar ister. Ortak zayıflık: hepsi <b>keyfi</b> bir parametreye dayanır.",
       "(1) <b>Regular time intervals</b>: zero the net delta at the end of each period. Simple to understand and implement, but the interval is totally arbitrary: more often reduces risk, less often reduces cost; it replaces intuition with a fixed, arbitrary rule. "
       "(2) <b>To a delta band</b>: choose a tolerable fixed delta and hedge when exceeded (common among market makers and traders in few products); also arbitrary. "
       "(3) <b>On underlying price changes</b>: rebalance after the underlying moves a set amount; sensible since risk comes from underlying moves, but it doesn't say which change to pick, and calibration (percent, dollar, technical levels, implied/historical standard deviations) needs a further decision. Common weakness: all rest on an <b>arbitrary</b> parameter."),
      dd({"intu": "Basit kurallar uygulanabilir ama neden o parametre? sorusuna cevap vermez.", "simple": "Zaman, delta bandı, fiyat hareketi: hepsi keyfi.",
          "use": "Kendi masandaki hedge kuralının parametresinin nereden geldiğini sorgulamak için.", "hook": "'Kural var, gerekçe yok.'"},
         {"intu": "Simple rules are workable but don't answer 'why that parameter?'", "simple": "Time, delta band, price move: all arbitrary.",
          "use": "To question where your desk's hedging-rule parameter comes from.", "hook": "'A rule, but no reason.'"})),
    C("sot-11-005", "formul", "194–195 (Şekil 11.1)",
      ("Hodges-Neuberger fayda bazlı hedge'in ana fikri nedir? Üstel fayda fonksiyonu nedir ve fayda teorisinin dört önemli özelliği nedir?",
       "What is the main idea of Hodges-Neuberger utility-based hedging? What is the exponential utility function, and the four key features of utility theory?"),
      ("Hedge, riski azaltmak ile maliyete katlanmak arasında bir takas; ekonomideki <b>fayda</b> kavramı risk kaçınmayı ölçmeyi sağlar. Stewart Hodges ve Anthony Neuberger, BSM aslında opsiyonu değil replikasyon stratejisini fiyatladığı için aynısını işlem maliyetlerini katarak yaptı. "
       "En önemli fikir: opsiyon trader'ının yanlış hedge edilmiş opsiyonun riskini taşımak ile hedge maliyeti arasında <b>kayıtsız</b> kaldığı bir nokta var; daha fazla risk taşırsak tekrar kayıtsız olana kadar hedge ederiz. Risk kaçınma düzeyimizi belirleyebilirsek bu strateji <b>optimaldir</b>. "
       "Üstel fayda (seçimin büyük ölçüde önemsiz olduğu sonradan gösterildi): \\[U(W) = -\\exp(-\\gamma W)\\] U fayda, W servet, \\(\\gamma\\) risk kaçınma parametresi. Özellikler: faydanın mutlak değeri önemli değil; fayda artar (çoğu aza tercih ederiz); <b>konkav</b> (riskten hoşlanmayız); daha yüksek risk kaçınma (\\(\\gamma\\)) daha konkav fayda.",
       "Hedging trades off reducing risk against incurring costs; economic <b>utility</b> quantifies risk aversion. Stewart Hodges and Anthony Neuberger saw that since BSM really prices the replication strategy rather than the option, they could do the same with transaction costs. "
       "The key idea: there's a point where the trader is <b>indifferent</b> between holding the mishedged option's risk and paying to hedge it; beyond it we rehedge until indifferent again. If we can specify our risk aversion, this is <b>optimal</b>. "
       "Exponential utility (later shown to be largely immaterial): \\[U(W) = -\\exp(-\\gamma W)\\] U utility, W wealth, \\(\\gamma\\) risk aversion. Features: the absolute value of utility doesn't matter; utility rises (more preferred to less); it's <b>concave</b> (we dislike risk); higher risk aversion (\\(\\gamma\\)) gives more concave utility."),
      dd({"intu": "Hedge'in 'ne zaman' sorusunu risk ile maliyetin eşit acı verdiği noktaya bağlar.", "simple": "Kayıtsızlık sınırını aşınca hedge et.",
          "sym": [["U(W)", "servetin faydası"], ["\\gamma", "risk kaçınma parametresi"], ["W", "servet"]],
          "use": "Hedge politikasını trader'ın risk tercihine bağlı tutarlı bir çerçeveye oturtmak için.", "hook": "'Risk acısı = maliyet acısı → hedge et.'"},
         {"intu": "It ties 'when to hedge' to the point where risk and cost hurt equally.", "simple": "Hedge when you cross the indifference boundary.",
          "sym": [["U(W)", "utility of wealth"], ["\\gamma", "risk-aversion parameter"], ["W", "wealth"]],
          "use": "To put hedging policy into a consistent framework tied to risk preference.", "hook": "'Risk pain = cost pain → hedge.'"}), img="utility"),
    C("sot-11-006", "zorlayici", "195–197 (Şekil 11.2)",
      ("HN optimal çözümünün pratik sorunu nedir? Long ve short call için optimal hedge bantlarından çıkan dört önemli özellik nedir? Banta nasıl hedge edilir?",
       "What is the practical problem with the optimal HN solution? What four key features come out of the optimal bands for long and short calls? How do you hedge to the band?"),
      ("Matematik karmaşık, ortaya çıkan değerleme denkleminin analitik çözümü yok, sayısal çözümü bile hesaplama açısından çok pahalı → gerçek zamanlı hedge rehberi olarak kullanılamaz. Ama optimal olduğu için özellikleri önemli (örnek: 1 yıllık, vol 0,3, işlem maliyeti %2, sıfır faiz, risk kaçınma 1; abartılı parametreler). Delta bant dışına çıkınca bandın <b>kenarına</b> kadar hedge edilir. "
       "(1) Long ve short farklı hedge edilmeli: <b>short'un bandı daha dar</b>; short'larda zaman lehimize, deltayla daha az şans alırız; long'larda 'deltaları koşturmak' gerekir (trader folkloruyla tam uyumlu). (2) Optimal bant <b>BSM deltasını kapsamayabilir</b>: BSM'de mükemmel hedge'li portföy maliyetler varken ayar gerektirebilir. "
       "(3) Bant genişliği <b>risk kaçınmaya</b> bağlı: yüksek kaçınma → dar bant, sık hedge; düşük → seyrek hedge; hiçbiri daha doğru değil, ama seçim yapılınca HN optimal dengeyi verir. (4) <b>Gamma büyüklüğüne</b> bağlı: daha çok gamma, daha çok delta taşımaya hazır olmak; 'flat delta' ne demek gamma miktarına bağlı.",
       "The maths is complex, the valuation equation has no analytic solution and even numerics are prohibitively time-consuming → unusable as a real-time hedging guide. But being optimal, its properties matter (example: one-year, vol 0.3, 2% costs, zero rates, risk aversion 1; exaggerated parameters). When delta leaves the band, hedge back to the band's <b>edge</b>. "
       "(1) Long and short should be hedged differently: <b>the short band is narrower</b>; with decay on our side we take less chance with delta; long positions need to 'let deltas run' (fully consistent with trader folklore). (2) The optimal band <b>needn't span the BSM delta</b>: a perfectly hedged BSM portfolio may need adjusting with costs. "
       "(3) Band width depends on <b>risk aversion</b>: high → tight bands, frequent hedging; low → less frequent; neither is more correct, but given the choice HN is the optimal balance. (4) It depends on <b>gamma magnitude</b>: more gamma means holding more deltas; what 'flat' means depends on gamma."),
      dd({"intu": "Optimal hedge: short gamma'yı sıkı, long gamma'yı gevşek tut; gamma büyüdükçe toleransı artır.", "simple": "Short dar bant, long geniş; bant ≠ BSM delta merkezli; risk kaçınma ve gamma'ya bağlı.",
          "use": "Kendi hedge bandını short/long gamma'ya göre asimetrik kurmak için.", "hook": "'Short'ta savun, long'da koştur.'"},
         {"intu": "Optimal hedging: keep short gamma tight, long gamma loose; widen tolerance as gamma grows.", "simple": "Short narrow, long wide; band not centered on BSM delta; depends on risk aversion and gamma.",
          "use": "To build your hedge band asymmetrically for short vs long gamma.", "hook": "'Defend when short, run when long.'"})),
    C("sot-11-007", "formul", "197",
      ("Risk kaçınma parametresi doğrudan yöntemle nasıl bulunur? Ortalama 20.000$, standart sapma 5.000$ olan servet dağılımı ile kesin 15.000$ arasında kayıtsız olan trader'ın \\(\\gamma\\)'sı nedir?",
       "How is the risk-aversion parameter found by the direct method? What is \\(\\gamma\\) for a trader indifferent between a wealth distribution with mean $20,000 and standard deviation $5,000 and a certain $15,000?"),
      ("İki yol var: trader'ın beyan ettiği risk tercihlerinden doğrudan tahmin ya da rahat ettiği delta riskinden geri çıkarma (vol tahminindeki zaman serisi vs implied ayrımına benzer). Doğrudan yöntem: \\[E[U] = E[-\\exp(-\\gamma W)] \\approx -\\exp\\left(-\\gamma\\left(\\mu - \\frac{1}{2}\\gamma\\sigma^2\\right)\\right)\\] "
       "Kesinlik eşdeğeri \\[W_0 = \\mu - \\frac{1}{2}\\gamma\\sigma^2\\] (belirsiz dağılım ile kayıtsız kalınacak kesin tutar); tersine çevrilince \\[\\gamma = \\frac{2(\\mu - W_0)}{\\sigma^2} = \\frac{2(20.000 - 15.000)}{5.000 \\cdot 5.000} = 0{,}0004\\]",
       "Two ways: estimate directly from the trader's stated risk preferences, or back it out from the delta risk he's comfortable with (like time-series vs implied in vol estimation). Direct method: \\[E[U] = E[-\\exp(-\\gamma W)] \\approx -\\exp\\left(-\\gamma\\left(\\mu - \\frac{1}{2}\\gamma\\sigma^2\\right)\\right)\\] "
       "Certainty equivalent \\[W_0 = \\mu - \\frac{1}{2}\\gamma\\sigma^2\\] (the sure amount making us indifferent to the uncertain distribution); inverted, \\[\\gamma = \\frac{2(\\mu - W_0)}{\\sigma^2} = \\frac{2(20{,}000 - 15{,}000)}{5{,}000 \\cdot 5{,}000} = 0.0004\\]"),
      ex=("Kitapta 'that is, W0 = $8,000' yazıyor; metin ve hesap kesin tutarın 15.000$ olduğunu gösteriyor → doğrusu \\(W_0 = 15.000\\$\\). Ayrıca 11.6'daki yaklaşım normal dağılım için tam eşitliktir.",
          "The book says 'that is, W0 = $8,000'; the text and calculation show the certain amount is $15,000 → it should be \\(W_0 = \\$15{,}000\\). Also, the approximation in 11.6 is exact for a normal distribution."),
      d=dd({"intu": "Ne kadar 'kesinlik indirimi' kabul ettiğin, ne kadar riskten kaçtığını söyler.", "simple": "γ = 2 × (ortalama − kesinlik eşdeğeri) / varyans.",
            "sym": [["\\mu", "beklenen servet"], ["\\sigma", "servetin standart sapması"], ["W_0", "kesinlik eşdeğeri"], ["\\gamma", "risk kaçınma"]],
            "steps": ["\\(\\mu - W_0 = 5.000\\).", "\\(\\sigma^2 = 25.000.000\\).", "\\(\\gamma = 10.000/25.000.000 = 0{,}0004\\)."],
            "use": "Hedge bandı modelini kendi risk tercihine kalibre etmek için.", "hook": "'İndirim / varyans = risk kaçınma.'"},
           {"intu": "How big a 'certainty discount' you accept tells how risk averse you are.", "simple": "γ = 2 × (mean − certainty equivalent) / variance.",
            "sym": [["\\mu", "expected wealth"], ["\\sigma", "std dev of wealth"], ["W_0", "certainty equivalent"], ["\\gamma", "risk aversion"]],
            "steps": ["\\(\\mu - W_0 = 5{,}000\\).", "\\(\\sigma^2 = 25{,}000{,}000\\).", "\\(\\gamma = 10{,}000/25{,}000{,}000 = 0.0004\\)."],
            "use": "To calibrate a hedge-band model to your own risk preference.", "hook": "'Discount / variance = risk aversion.'"})),
    C("sot-11-008", "atom", "198",
      ("Risk kaçınma parametresinde 'implied yöntem' nedir? Trader'ın mevcut yöntemini zaten taklit ediyorsak ne kazanırız? Sinclair finansal modelleri nasıl görür?",
       "What is the 'implied method' for the risk-aversion parameter? If we just replicate the trader's current method, what do we gain? How does Sinclair view financial models?"),
      ("Problemi bir dizi risk kaçınma değeri için çözüp ortaya çıkan bantları trader'ın belirli durumda yapacağıyla karşılaştırırız: 'MSFT'de 1.000 adet 1 yıllık ATM call long olsan kaç deltayı hedge etmeye uğraşmazsın?' Cevabı model değerleriyle eşleştirip karşılık gelen parametreyi buluruz. "
       "Kazanç: trader basit bir soruyu cevaplayabilir ama cevaplarını farklı durumlarda <b>tutarlı</b> tutmakta zorlanır (6 aylık opsiyonda kaç delta? Vol değişirse?). Hedge yöntemi fiyatlama modeli gibi tutarlı bir düşünme çerçevesi verir. Tüm finansal modeller <b>gerçekliğin temsili değil, çerçevelerdir</b>.",
       "Solve for a range of risk-aversion parameters and compare the bands with what the trader would do: 'If you were long 1,000 one-year ATM MSFT calls, how many deltas would you not bother to hedge?' Match his answer to the model values to find the parameter. "
       "The gain: a trader can answer a simple question but struggles to stay <b>consistent</b> across situations (a six-month option? If vol changes?). A hedging method, like a pricing model, gives a consistent framework. All financial models are <b>frameworks, not representations of reality</b>."),
      dd({"intu": "Model, trader'ın sezgisini alıp her duruma tutarlı biçimde genişletir.", "simple": "Bir cevaptan parametre çıkar, sonra her durumda aynı parametreyi kullan.",
          "use": "Masadaki sezgisel hedge alışkanlıklarını tek bir parametreye indirip sistemleştirmek için.", "hook": "'Model ayna değil, çerçeve.'"},
         {"intu": "The model takes the trader's intuition and extends it consistently to every situation.", "simple": "Back out a parameter from one answer, then use it everywhere.",
          "use": "To reduce a desk's intuitive hedging habits to one parameter and systematize them.", "hook": "'A model is a frame, not a mirror.'"})),
    C("sot-11-009", "formul", "198–199 (Şekil 11.3)",
      ("Whalley-Wilmott (WW) asimptotik çözümü işlem yapılmayan bölgenin sınırlarını nasıl verir? Olumlu ve olumsuz yanları nelerdir?",
       "How does the Whalley-Wilmott (WW) asymptotic solution give the no-transaction region's boundaries? What are its good and bad aspects?"),
      ("İşlem maliyetlerinin opsiyon değerine göre küçük olduğu varsayımıyla Elizabeth Whalley ve Paul Wilmott: \\[\\Delta = \\frac{\\partial V}{\\partial S} \\pm \\left(\\frac{3}{2}\\frac{\\exp(-r(T - t))\\lambda S\\Gamma^2}{\\gamma}\\right)^{1/3}\\] \\(\\lambda\\) orantılı işlem maliyeti: \\(tc = \\lambda |N| S\\), N toplam işlem gören hisse. "
       "Olumlu: maliyet azaldıkça bant daralır, maliyet sıfırda <b>BSM deltası geri gelir</b>; risk kaçınma arttıkça bant daralır (HN'deki gibi); farklı maliyet yapılarıyla çalışabilir. "
       "Olumsuz: HN'deki <b>long/short gamma asimetrisi kaybolur</b> (sadece gamma'nın büyüklüğü önemli); bant artık <b>BSM deltası merkezli</b>. Parametre tahmini zor olabilir; özellikle vol ile işlem maliyetini ayırt etmek.",
       "Assuming transaction costs are small relative to option value, Elizabeth Whalley and Paul Wilmott get: \\[\\Delta = \\frac{\\partial V}{\\partial S} \\pm \\left(\\frac{3}{2}\\frac{\\exp(-r(T - t))\\lambda S\\Gamma^2}{\\gamma}\\right)^{1/3}\\] \\(\\lambda\\) the proportional cost: \\(tc = \\lambda |N| S\\), N total shares traded. "
       "Good: lower costs narrow the band and at zero cost the <b>BSM delta is recovered</b>; higher risk aversion narrows it (as in HN); it handles other cost structures. "
       "Bad: the <b>long/short gamma asymmetry of HN is lost</b> (only gamma's magnitude matters); the band is now <b>centered on BSM delta</b>. Parameters can be hard to estimate, especially separating vol from transaction costs."),
      dd({"intu": "Bant genişliği maliyetin ve gamma'nın küp kökü gibi büyür: maliyet 8 katına çıksa bant sadece 2 katına çıkar.", "simple": "Bant ∝ (λ S Γ² / γ)^{1/3}.",
          "sym": [["\\lambda", "orantılı işlem maliyeti"], ["\\Gamma", "gamma"], ["\\gamma", "risk kaçınma"], ["tc = \\lambda|N|S", "N hisse işlem maliyeti"]],
          "steps": ["ATM, T=1, σ=0,3, S=100: \\(\\Gamma \\approx 0{,}0131\\).", "\\(\\lambda = 0{,}02\\), \\(\\gamma = 1\\): \\(1{,}5 \\times 0{,}02 \\times 100 \\times 0{,}0131^2 \\approx 0{,}00052\\).", "Küp kök ≈ 0,08 → delta ±0,08 bant."],
          "use": "Hedge bandını bir formülle her pozisyon için otomatik hesaplamak (çoğu ticari sistemde uygulanabilir).", "hook": "'Küp kök kuralı: Γ^{2/3}.'"},
         {"intu": "Band width grows like a cube root of cost and gamma: 8× the cost only doubles the band.", "simple": "Band ∝ (λ S Γ² / γ)^{1/3}.",
          "sym": [["\\lambda", "proportional transaction cost"], ["\\Gamma", "gamma"], ["\\gamma", "risk aversion"], ["tc = \\lambda|N|S", "cost of trading N shares"]],
          "steps": ["ATM, T=1, σ=0.3, S=100: \\(\\Gamma \\approx 0.0131\\).", "\\(\\lambda = 0.02\\), \\(\\gamma = 1\\): \\(1.5 \\times 0.02 \\times 100 \\times 0.0131^2 \\approx 0.00052\\).", "Cube root ≈ 0.08 → a ±0.08 delta band."],
          "use": "To compute a hedge band automatically per position (implementable in most commercial systems).", "hook": "'Cube-root rule: Γ^{2/3}.'"}), img="wwband"),
    C("sot-11-010", "zorlayici", "199–200",
      ("Trader'a vol artışı ve spread genişlemesi benzer görünür. HN/WW modellerinde etkileri neden zıt yöndedir?",
       "To a trader, rising vol and a widening spread look similar. Why do they have opposite effects in the HN/WW models?"),
      ("İkisi de dayanağı daha 'kırbaçlı' yapar ve hedge'i zorlaştırır. Ama ATM opsiyonda <b>vol artışı gamma'yı düşürür → daha dar bant</b>; <b>spread (orantılı maliyet) artışı → daha geniş bant</b>. Önemli bir fark! "
       "Sebep: modeller risk kaçınmayı açıkça içerir. Vol trade edilen bir büyüklük, hem risk hem ödül sunar: vol yüksekken modeller 'en kötüsünden kork, sık hedge et' der. Spread ise saf maliyet, hiçbir ödül yanı yok: genişse modeller çoklu 'testere zararından' kaçınmak için hedge'den kaçınmayı söyler. "
       "Trader piyasanın gerçekte hangi yönünün değiştiğini dikkatle düşünmeli: sürtünmesiz, mükemmel bir piyasada bile hareket nedeniyle vol vardır. İlk bakışta aynı görünseler de temelde farklıdırlar.",
       "Both make the underlying more 'whippy' and hedging harder. But for an ATM option <b>higher vol lowers gamma → tighter band</b>; <b>a wider spread (proportional cost) → wider band</b>. An important difference! "
       "Why: the models explicitly include risk aversion. Vol is traded and offers both risk and reward: when it's high the models say fear the worst and hedge often. The spread is purely a cost with no reward: when wide, the models say avoid hedging to avoid repeated 'whipsaw losses'. "
       "The trader must think carefully about what's really changing: even a perfect frictionless market has vol from its movement. They may look alike at first glance but are fundamentally different."),
      dd({"intu": "Vol risk + ödül, spread sadece maliyet: biri seni daha sık, diğeri daha seyrek hedge'e iter.", "simple": "Vol↑ → bant daralır; spread↑ → bant genişler.",
          "use": "Kırbaçlı bir günde 'vol mü arttı, likidite mi kurudu?' sorusunu sorup hedge sıklığını buna göre ayarlamak için.", "hook": "'Vol'den kork, spread'den kaç.'"},
         {"intu": "Vol is risk plus reward, spread is pure cost: one pushes you to hedge more, the other less.", "simple": "Vol↑ → band tightens; spread↑ → band widens.",
          "use": "On a whippy day, ask 'did vol rise or did liquidity dry up?' and set hedge frequency accordingly.", "hook": "'Fear vol, flee spread.'"})),
    C("sot-11-011", "formul", "200–201 (Şekil 11.4)",
      ("Zakamouline'ın çift asimptotik yöntemi nedir? Bant formu, değiştirilmiş vol, H0 ve H1 terimleri neyi yakalar? WW'ye göre üstünlüğü ve pratik zorluğu nedir?",
       "What is Zakamouline's double-asymptotic method? What do the band form, modified vol, and the H0 and H1 terms capture? What is its advantage over WW and its practical difficulty?"),
      ("WW pratik ama HN'nin cazip özelliklerinin bazılarını kaybeder ve simülasyonlarda HN'nin belirgin şekilde gerisinde kalabilir (aynı maliyet için daha çok varyans). Valeri Zakamouline, fayda bazlı stratejilerin stilize gerçeklerini koruyan bir fonksiyon formu önerip parametreleri sayısal olarak uydurdu: \\[\\frac{\\partial V(\\sigma_m)}{\\partial S} \\pm (H_1 + H_0), \\qquad \\sigma_m^2 = \\sigma^2(1 - K)\\] "
       "Merkez BSM deltası değil, <b>değiştirilmiş vol</b> \\(\\sigma_m\\)'de hesaplanan delta. \\(H_1\\) WW'deki gibi gamma'ya bağlı; \\(H_0\\) ise HN'nin tam çözümünde çok uzak OTM (neredeyse gammasız) opsiyonlarda bile bandın sıfıra gitmemesini yakalar: "
       "\\[H_0 = \\frac{\\lambda}{\\gamma S\\sigma^2 T}, \\quad H_1 = 1{,}12\\lambda^{0{,}31}T^{0{,}05}\\left(\\frac{e^{-rT}}{\\sigma}\\right)^{0{,}25}\\left(\\frac{|\\Gamma|}{\\gamma}\\right)^{0{,}5}, \\quad K_\\sigma = -4{,}76\\frac{\\lambda^{0{,}78}}{T^{0{,}02}}\\left(\\frac{e^{-rT}}{\\sigma}\\right)^{0{,}25}(\\gamma S^2|\\Gamma|)^{0{,}15}\\] "
       "Sonuçlar HN'ye WW'den çok daha yakın; bölge ortası BSM deltasına denk gelmez. Simülasyonlarda Zakamouline WW'ye <b>açıkça baskın</b>: verilen risk düzeyi için en az maliyet. Ama uygulaması daha zor: birçok hazır sistem deltanın vol'e göre değişimini hesaplamaz. Kolaylık: HN optimal ama kullanılamaz.",
       "WW is practical but loses some HN features and in simulations can significantly underperform HN (more variance for given costs). Valeri Zakamouline proposed a functional form preserving the stylized facts of utility-based strategies and fitted its parameters numerically: \\[\\frac{\\partial V(\\sigma_m)}{\\partial S} \\pm (H_1 + H_0), \\qquad \\sigma_m^2 = \\sigma^2(1 - K)\\] "
       "Centered not on the BSM delta but on delta at a <b>modified vol</b> \\(\\sigma_m\\). \\(H_1\\) is gamma-dependent like WW; \\(H_0\\) captures that in the exact HN solution the band doesn't go to zero even for very far OTM (nearly gammaless) options: "
       "\\[H_0 = \\frac{\\lambda}{\\gamma S\\sigma^2 T}, \\quad H_1 = 1.12\\lambda^{0.31}T^{0.05}\\left(\\frac{e^{-rT}}{\\sigma}\\right)^{0.25}\\left(\\frac{|\\Gamma|}{\\gamma}\\right)^{0.5}, \\quad K_\\sigma = -4.76\\frac{\\lambda^{0.78}}{T^{0.02}}\\left(\\frac{e^{-rT}}{\\sigma}\\right)^{0.25}(\\gamma S^2|\\Gamma|)^{0.15}\\] "
       "Results are much closer to HN than WW; the region's middle isn't the BSM delta. Simulations show Zakamouline <b>clearly dominates</b> WW: least cost for a given risk. But it's harder to implement: many off-the-shelf systems don't compute delta's change with vol. HN is optimal but unusable."),
      dd({"intu": "Zakamouline, HN'nin şeklini (kayık merkez, asgari bant) basit bir formülle taklit eder.", "simple": "Bant = Δ(σₘ) ± (H₁ + H₀); H₀ gamma sıfırken bile bant bırakır.",
          "sym": [["\\sigma_m", "değiştirilmiş hedge vol'ü"], ["K", "vol düzeltme katsayısı"], ["H_0", "gamma'dan bağımsız minimum bant"], ["H_1", "gamma'ya bağlı bant"]],
          "use": "Kendi hedge motorunda WW'den Zakamouline'a geçip aynı risk için maliyeti düşürmek için (vanna gerekli).", "hook": "'Merkez kayar, bant asla sıfırlanmaz.'"},
         {"intu": "Zakamouline mimics HN's shape (shifted center, minimum band) with a simple formula.", "simple": "Band = Δ(σₘ) ± (H₁ + H₀); H₀ leaves a band even at zero gamma.",
          "sym": [["\\sigma_m", "modified hedging vol"], ["K", "vol adjustment factor"], ["H_0", "gamma-independent minimum band"], ["H_1", "gamma-dependent band"]],
          "use": "To move your hedging engine from WW to Zakamouline and cut cost for the same risk (needs vanna).", "hook": "'The center shifts; the band never vanishes.'"})),
    C("sot-11-012", "varyasyon", "200",
      ("Sinclair'in örneği: 1.000 MSFT gamma long'sa 2.000 deltayı aşınca, 200 gamma long'sa 700 deltada hedge eder. Bu sayılar WW formülüyle tutarlı mı?",
       "Sinclair's example: long 1,000 MSFT gamma, hedge beyond 2,000 deltas; long 200 gamma, hedge at 700. Are these numbers consistent with the WW formula?"),
      ("WW'de bant \\(\\propto \\Gamma^{2/3}\\) (diğer her şey sabit). Gamma oranı \\(1.000/200 = 5\\) → bant oranı \\(5^{2/3} \\approx 2{,}92\\); kitaptaki oran \\(2.000/700 \\approx 2{,}86\\). Yani <b>tutarlı</b>. "
       "Kitabın noktası: WW bir trader'ın ilgilendiği durumlar için sonuçlarını ezberleyebileceği kadar basit; ama HN'nin bazı cazip yönlerini kaybeder ve simülasyonlarda tam stratejiye göre daha çok varyans üretebilir.",
       "In WW the band is \\(\\propto \\Gamma^{2/3}\\) (all else fixed). Gamma ratio \\(1{,}000/200 = 5\\) → band ratio \\(5^{2/3} \\approx 2.92\\); the book's ratio \\(2{,}000/700 \\approx 2.86\\). So <b>consistent</b>. "
       "The book's point: WW is simple enough for a trader to remember results for cases of interest; but it loses some HN features and can give more variance than the full strategy in simulations."),
      ex=("Bu tutarlılık kontrolü kitapta yok; sayıları WW formülünün gamma ölçeklemesiyle karşılaştıran kendi hesabımız (Python ile doğrulandı).",
          "This consistency check isn't in the book; it's our own comparison of the numbers with WW's gamma scaling (verified in Python)."),
      d=dd({"intu": "Gamma 5 katına çıkınca tolerans 5 kat değil, yaklaşık 3 kat artar.", "simple": "Bant ∝ Γ^{2/3}.",
            "steps": ["\\(\\Gamma_1/\\Gamma_2 = 5\\).", "\\(5^{2/3} = 2{,}92\\).", "Kitap: \\(2.000/700 = 2{,}86\\) ✓."],
            "use": "Farklı gamma büyüklüklerindeki pozisyonlar için hedge eşiklerini hızlıca ölçeklemek için.", "hook": "'Gamma ×5 → bant ×3.'"},
           {"intu": "Five times the gamma raises tolerance not fivefold but about threefold.", "simple": "Band ∝ Γ^{2/3}.",
            "steps": ["\\(\\Gamma_1/\\Gamma_2 = 5\\).", "\\(5^{2/3} = 2.92\\).", "Book: \\(2{,}000/700 = 2.86\\) ✓."],
            "use": "To scale hedge thresholds quickly across positions of different gamma.", "hook": "'Gamma ×5 → band ×3.'"})),
    C("sot-11-013", "kullanim", "201–202",
      ("Sıfır maliyetle girilmiş bir long butterfly'ı dayanakta dinamik hedge etmek neden kötü olabilir? Bu örnek hangi iki önemli dersi verir?",
       "Why can dynamically hedging a long butterfly entered at zero cost in the underlying be bad? What two important lessons does this example give?"),
      ("Opsiyon pozisyonunun gamma profili dayanak fiyatına göre işaret değiştirebilir; bazen dayanakta hedge etmemek daha iyidir. Sıfır maliyetle long butterfly: sadece kazandırabilir, çünkü butterfly asla negatif değerli olamaz. "
       "Ama dayanak kanat strike'ları arasında dalgalanırsa hep <b>short gamma</b>'yız; biriken deltaları hedge edersek pahalıya alıp ucuza satarız ve kolayca para kaybederiz. "
       "Dersler: (1) Dinamik hedge stratejisi <b>global gamma profilini</b> hesaba katmalı. (2) Başka opsiyonlarla ucuza <b>statik hedge</b> kurabiliyorsak bu dayanakla dinamik hedge'ten çok daha iyi. Pratikte mümkün olduğunca statik hedge eder, kalan riski dinamik hedge ederiz.",
       "A position's gamma profile can change sign with the underlying; sometimes we're better off not hedging in the underlying. A zero-cost long butterfly can only make money, since a butterfly can never be worth less than zero. "
       "But if the underlying oscillates between the wing strikes we're always <b>short gamma</b>; hedging the accumulated deltas means buying high and selling low and can easily lose money. "
       "Lessons: (1) Dynamic hedging must account for the <b>global gamma profile</b>. (2) If we can cheaply work into a <b>static hedge</b> with other options, it's vastly preferable to dynamic hedging. In practice, hedge statically as much as possible and dynamically hedge the residual."),
      dd({"intu": "Yerel gamma'ya bakıp hedge etmek, kârı garanti bir pozisyonu bile zarara sokabilir.", "simple": "Önce opsiyonla statik hedge, kalanı dayanakla.",
          "use": "Spread pozisyonlarında (butterfly, condor) delta hedge kararını global payoff'a bakarak vermek için.", "hook": "'Bedava butterfly'ı hedge'le batırma.'"},
         {"intu": "Hedging off local gamma can turn even a can't-lose position into a loser.", "simple": "Static hedge with options first, residual with the underlying.",
          "use": "To make delta-hedge decisions on spreads (butterflies, condors) by looking at the global payoff.", "hook": "'Don't hedge a free butterfly into a loss.'"})),
    C("sot-11-014", "zorlayici", "203",
      ("Hedge'in amacı market maker ile pozisyonel volatilite arbitrajcısı için nasıl farklıdır?",
       "How does the purpose of hedging differ for a market maker and a positional volatility arbitrageur?"),
      ("Yüzeysel amaç dayanağın yönüne maruziyeti kaldırmak; genel olarak istemediğimiz riskleri kaldırıp istediklerimizi tutmak. Opsiyonlarda <b>market making</b> yapıyorsak edge alış-satış farkından gelir: bunu korumak için vol maruziyetimizin mümkün olduğunca fazlasını başka opsiyonlarla hedge etmeliyiz (tercihen onlarda da spread toplayarak). "
       "<b>Pozisyonel vol arbitrajında</b> ise açıkça gerçekleşen ile implied arasındaki farka pozisyon alıyoruz; vol riskini kaldırmak istemeyiz, çünkü o 'risk' aslında <b>edge kaynağımız</b>.",
       "Superficially the aim is removing directional exposure; generally, removing risks we don't want and keeping those we do. If <b>market-making</b> options, our edge is the bid-ask spread: to keep it, hedge as much vol exposure as possible with other options (preferably collecting the spread on those too). "
       "In <b>positional vol arbitrage</b> we explicitly take a position on realized minus implied; we don't want to remove vol risk, because that 'risk' is our <b>source of edge</b>."),
      dd({"intu": "Hangi riski hedge edeceğin, edge'inin nereden geldiğine bağlı.", "simple": "MM: vol'ü de hedge et; vol arb: vol'ü tut.",
          "use": "Masada iki farklı stratejiyi aynı hedge kuralıyla yönetme hatasından kaçınmak için.", "hook": "'Edge'ini hedge etme.'"},
         {"intu": "Which risk you hedge depends on where your edge comes from.", "simple": "MM: hedge vol too; vol arb: keep vol.",
          "use": "To avoid running two different strategies with the same hedging rule.", "hook": "'Don't hedge away your edge.'"})),
    C("sot-11-015", "atom", "203–204 (Şekil 11.5)",
      ("Hedge edilmiş opsiyon pozisyonunun K/Z dağılımını bilmek neden önemli? Beklenen kâr nedir? 1 yıllık, %30 vol'lü opsiyonun günlük hedge'le replikasyon simülasyonu ne gösterir?",
       "Why is it important to know a hedged option position's P/L distribution? What is the expected profit? What does a daily-hedged replication simulation of a one-year, 30%-vol option show?"),
      ("(1) Kârın beklenen oynaklığını bilip <b>ne kadar kaldıraç</b> kullanabileceğimizi anlamak. (2) <b>'Normal'in neye benzediğini</b> bilmek: birçok trader tamamen beklenen bir drawdown'dayken kaybeden strateji izlediğini sanıp stratejisini değiştirir. "
       "Beklenen kâr \\[P/L = \\text{Vega}\\,(\\sigma_{implied} - \\sigma_{realized})\\] (satılan opsiyon için); sadece ortalamada doğru, etrafında geniş dalgalanmalar var. "
       "100 simülasyon (long call, günlük hedge): replikasyon portföyü yaklaşık 100 strike'lı short call payoff'una benzer, ama replikasyon mükemmel değil; gerçek değer etrafında ciddi dağılım var ve dağılım <b>en çok strike yakınında</b> vade sonuna gelindiğinde.",
       "(1) To know our profit's expected volatility and so <b>how much leverage</b> is safe. (2) To know <b>what 'normal' looks like</b>: many traders second-guess and change strategy thinking it's losing when they're in a perfectly expected drawdown. "
       "Expected profit \\[P/L = \\text{Vega}\\,(\\sigma_{implied} - \\sigma_{realized})\\] (for a sold option); true only on average, with wide fluctuations. "
       "100 simulations (long call, daily hedge): the replicating portfolio looks roughly like a short call struck at 100, but replication isn't perfect; there's significant dispersion, <b>largest when expiring near the strike</b>."),
      dd({"intu": "Doğru vol tahmini ortalamayı verir; dağılımı bilmek kaldıracı ve sabrı belirler.", "simple": "P/L = Vega × (σᵢ − σᵣ), ama sadece ortalamada.",
          "sym": [["\\sigma_{implied}", "satış implied vol'ü"], ["\\sigma_{realized}", "gerçekleşen vol"]],
          "use": "Vol pozisyonunda pozisyon büyüklüğünü ve drawdown toleransını belirlemek için.", "hook": "'Ortalama doğru, yol çalkantılı.'"},
         {"intu": "A correct vol forecast gives the average; knowing the dispersion sets leverage and patience.", "simple": "P/L = Vega × (σᵢ − σᵣ), but only on average.",
          "sym": [["\\sigma_{implied}", "implied vol sold"], ["\\sigma_{realized}", "realized vol"]],
          "use": "To set size and drawdown tolerance in a vol position.", "hook": "'Right on average, bumpy on the way.'"})),
    C("sot-11-016", "denklem", "204–205",
      ("Ayrık hedge neden yola bağımlılık yaratır? Tüm hareketin tek bir sıçramayla geldiği iki yol (1. gün vs vadeden hemen önce) için ATM call'da K/Z farkı nedir?",
       "Why does discrete hedging create path dependence? For two paths where all movement is one jump (day one vs right before expiry), what is the P/L difference on an ATM call?"),
      ("Aynı gerçekleşen vol'e sahip iki yol farklı K/Z üretebilir. Pozisyon K/Z'si call fiyatındaki değişim eksi hedge değerindeki değişim: \\[P/L = C(T) - C(0) - \\sum \\Delta(t) \\times (S(t) - S(t-1))\\] "
       "Bu özel durumda sadece sıçramadan hemen önceki delta önemli: ATM call için 1. durum (başta) \\(\\Delta > 0{,}5\\), 2. durum (vadede) \\(\\Delta = 0{,}5\\). Fark \\[\\Delta(P/L) = (\\Delta_1 - \\Delta_2) \\times (S(T) - S(0))\\] "
       "Call'da short isek ilk durumda daha iyiyiz çünkü hedge olarak daha çok hisse long'uz. Uç bir örnek ama ilke genel: <b>hareketin zamanlaması</b> opsiyonun kârlılığı için çok önemli.",
       "Two paths with the same realized vol can give different P/Ls. Position P/L is the change in the call price minus the change in the hedge: \\[P/L = C(T) - C(0) - \\sum \\Delta(t) \\times (S(t) - S(t-1))\\] "
       "Here only the delta just before the jump matters: for an ATM call case 1 (at the start) \\(\\Delta > 0.5\\), case 2 (at expiry) \\(\\Delta = 0.5\\). The difference \\[\\Delta(P/L) = (\\Delta_1 - \\Delta_2) \\times (S(T) - S(0))\\] "
       "Short the call, we do better in case one because we're long more stock as a hedge. Extreme, but the principle holds: <b>the timing of a move</b> matters greatly to an option's profitability."),
      ex=("Not: 'short call'da ilk durum daha iyi' sonucu sıçrama <b>yukarı</b> ise geçerli (S(T) > S(0)); aşağı sıçramada fazla hisse zarar yazar ve sonuç tersine döner. Başta \\(\\Delta > 0{,}5\\) çünkü ATM'de \\(d_1 = \\sigma\\sqrt{T}/2 > 0\\); vadede \\(d_1 \\to 0\\), \\(\\Delta \\to 0{,}5\\).",
          "Note: 'the short call does better in case one' holds for an <b>upward</b> jump (S(T) > S(0)); on a down jump the extra stock loses and the result reverses. At the start \\(\\Delta > 0.5\\) since ATM \\(d_1 = \\sigma\\sqrt{T}/2 > 0\\); at expiry \\(d_1 \\to 0\\), \\(\\Delta \\to 0.5\\)."),
      d=dd({"intu": "Hedge'in değeri hareket olduğunda elinde ne kadar delta olduğuna bağlı; o da zamana bağlı.", "simple": "Fark = (Δ₁ − Δ₂) × sıçrama.",
            "sym": [["\\Delta(t)", "t anındaki hedge oranı"], ["\\Delta_1, \\Delta_2", "iki yolda sıçrama öncesi delta"]],
            "use": "Aynı vol tahminiyle bile sonuçların neden farklı çıktığını açıklamak için.", "hook": "'Ne zaman, ne kadar kadar önemli.'"},
           {"intu": "A hedge's value depends on how much delta you hold when the move comes, and that depends on time.", "simple": "Difference = (Δ₁ − Δ₂) × jump.",
            "sym": [["\\Delta(t)", "hedge ratio at t"], ["\\Delta_1, \\Delta_2", "pre-jump delta on each path"]],
            "use": "To explain why results differ even with the same vol forecast.", "hook": "'When matters as much as how much.'"})),
    C("sot-11-017", "varyasyon", "205–207 (Tablo 11.2, Şekil 11.6–11.8)",
      ("Simülasyon: hisse 100$, faiz/temettü/drift sıfır, 1 yıllık call'lardan 1.000$ vega, %30 implied, gerçekleşen vol %30, GBM. Haftalık ve günlük hedge sonuçları nedir ve hangi üç sonuç çıkar?",
       "Simulation: stock $100, zero rates/dividends/drift, $1,000 vega of one-year calls at 30% implied, realized 30%, GBM. What are the weekly and daily hedging results, and what three conclusions follow?"),
      ("Hisse yolu \\[S(t + \\Delta t) = S(t)\\exp\\left(-\\frac{\\sigma^2}{2}\\Delta t + \\sigma\\sqrt{\\Delta t}\\,\\varepsilon\\right)\\] \\(\\varepsilon\\) standart normal. Tablo 11.2: <b>günlük</b> ortalama K/Z −107,19, \\(\\sigma_{P/L}\\) 2.615,2, basıklık 4,05, çarpıklık 0,25; <b>haftalık</b> −140,36, 5.714,6, 3,66, 0,16. "
       "Sonuçlar: (1) Ortalama K/Z yaklaşık sıfır. (2) Dağılım kabaca normal görünümlü. (3) Standart sapma hedge sıklığıyla ters orantılı; daha doğrusu \\(N^{-1/2}\\) ile orantılı (N hedge sayısı).",
       "Stock path \\[S(t + \\Delta t) = S(t)\\exp\\left(-\\frac{\\sigma^2}{2}\\Delta t + \\sigma\\sqrt{\\Delta t}\\,\\varepsilon\\right)\\] \\(\\varepsilon\\) standard normal. Table 11.2: <b>daily</b> mean P/L −107.19, \\(\\sigma_{P/L}\\) 2,615.2, kurtosis 4.05, skew 0.25; <b>weekly</b> −140.36, 5,714.6, 3.66, 0.16. "
       "Conclusions: (1) Average P/L roughly zero. (2) Distribution roughly normal-looking. (3) Standard deviation falls with hedge frequency; more specifically, proportional to \\(N^{-1/2}\\) (N the number of hedges)."),
      ex=("Kontrol: \\(5.714{,}6/2.615{,}2 = 2{,}19\\) ve \\(\\sqrt{252/52} = 2{,}20\\) → \\(N^{-1/2}\\) ölçeklemesi tutuyor. Kitabın 'hedge sıklığıyla ters orantılı' ifadesi gevşek; kendi verdiği daha kesin ifade \\(N^{-1/2}\\) (karekökle ters orantı).",
          "Check: \\(5{,}714.6/2{,}615.2 = 2.19\\) and \\(\\sqrt{252/52} = 2.20\\) → the \\(N^{-1/2}\\) scaling holds. The book's 'inversely proportional to hedging frequency' is loose; its own more precise statement is \\(N^{-1/2}\\) (inverse square root)."),
      d=dd({"intu": "Vol'ü doğru bilsen bile seyrek hedge sonucu bir zar atışına çevirir.", "simple": "σ_P/L: günlük 2.615, haftalık 5.715; ∝ 1/√N.",
            "sym": [["\\varepsilon", "standart normal şok"], ["N", "hedge sayısı"], ["\\sigma_{P/L}", "K/Z standart sapması"]],
            "use": "Hedge sıklığını K/Z oynaklığı hedefine göre seçmek için (4 kat sık hedge = yarı oynaklık).", "hook": "'4 kat hedge, yarı gürültü.'"},
           {"intu": "Even knowing vol exactly, infrequent hedging turns the outcome into a dice roll.", "simple": "σ_P/L: daily 2,615, weekly 5,715; ∝ 1/√N.",
            "sym": [["\\varepsilon", "standard normal shock"], ["N", "number of hedges"], ["\\sigma_{P/L}", "P/L standard deviation"]],
            "use": "To choose hedge frequency for a target P/L volatility (4× the hedges = half the noise).", "hook": "'4× the hedges, half the noise.'"})),
    C("sot-11-018", "formul", "207–208",
      ("Hedge sıklığına bağlı K/Z oynaklığı formülü nedir? Örnekleme hatası argümanı ne verir, doğru ilişki nedir? Bundan çıkan en önemli ders ve sınırı nedir?",
       "What is the formula for P/L volatility as a function of hedge frequency? What does the sampling-error argument give, and what is the correct relation? What is the key lesson and its limit?"),
      ("Süreç gerçekten %30 vol'lü, ama ayrık aralıklarla gözlemlediğimiz için örnekleme hatası var (denklem 7.7): \\(\\sigma_{measured} \\approx \\sigma \\pm \\frac{\\sigma}{\\sqrt{2N}}\\) → sezgisel olarak \\(\\sigma_{P/L} \\approx \\text{Vega}\\frac{\\sigma}{\\sqrt{2N}}\\). Çekici ama gerçekte doğru değil; asıl ilişki \\[\\sigma_{P/L} \\approx \\sqrt{\\frac{\\pi}{4}}\\,\\text{Vega}\\frac{\\sigma}{\\sqrt{N}}\\] "
       "Ders: trader gerçekleşen vol değerlendirmesinde <b>haklı olup yine de para kaybedebilir</b>; sonsuz sıklıkta hedge edip sonsuz maliyete katlanmamanın bedeli. Daha sık hedge ile azaltılabilir, ama bu difüzyon süreci için; <b>sıçramalar</b> varsa daha sık hedge işe yaramaz; bazı riskler hedge edilemez.",
       "The process really has 30% vol, but observing at discrete intervals adds sampling error (equation 7.7): \\(\\sigma_{measured} \\approx \\sigma \\pm \\frac{\\sigma}{\\sqrt{2N}}\\) → intuitively \\(\\sigma_{P/L} \\approx \\text{Vega}\\frac{\\sigma}{\\sqrt{2N}}\\). Appealing but not really correct; the actual relation is \\[\\sigma_{P/L} \\approx \\sqrt{\\frac{\\pi}{4}}\\,\\text{Vega}\\frac{\\sigma}{\\sqrt{N}}\\] "
       "Lesson: a trader can be <b>right about realized vol and still lose money</b>; the price of not hedging infinitely often at infinite cost. More frequent hedging reduces it, but only for a diffusive process; with <b>jumps</b> hedging more doesn't help; some risks can't be hedged away."),
      ex=("Kontrol (vega 1.000$/puan, σ = 30 puan): 11.22 günlükte (N = 252) ≈ 1.675$, haftalıkta (N = 52) ≈ 3.687$ verir; Tablo 11.2'deki simülasyon değerleri 2.615 ve 5.715. Oran (√N ölçeklemesi) tutuyor ama seviye simülasyondan ~1,5 kat düşük. Kitap bu farkı açıklamıyor; muhtemelen formülün varsayımları (ör. vega'nın ömür boyu sabit sayılması) ile simülasyon farkından. Bilmiyorum, kesin sebebi kitapta yok.",
          "Check (vega $1,000/point, σ = 30 points): 11.22 gives ≈ $1,675 daily (N = 252) and ≈ $3,687 weekly (N = 52); Table 11.2's simulated values are 2,615 and 5,715. The ratio (√N scaling) holds but the level is ~1.5× below the simulation. The book doesn't explain the gap; possibly the formula's assumptions (e.g. constant vega over life) vs the simulation. I don't know; the book doesn't give the reason."),
      d=dd({"intu": "Ayrık hedge, gerçekleşen vol'ü örneklemle ölçmek gibidir: örneklem küçükse sonuç gürültülü.", "simple": "σ_P/L ≈ √(π/4) × Vega × σ/√N.",
            "sym": [["N", "hedge sayısı"], ["\\sigma", "vol (puan)"], ["\\sqrt{\\pi/4} \\approx 0{,}886", "düzeltme çarpanı"]],
            "steps": ["\\(\\sqrt{\\pi/(4 \\cdot 252)} \\approx 0{,}0558\\).", "\\(1.000 \\times 30 \\times 0{,}0558 \\approx 1.675\\).", "Haftalık: \\(\\sqrt{\\pi/208} \\approx 0{,}123\\) → ≈ 3.687."],
            "use": "Bir vol pozisyonunun beklenen K/Z gürültüsünü hızlıca tahmin etmek için.", "hook": "'Haklı ol, yine kaybet.'"},
           {"intu": "Discrete hedging is like measuring realized vol with a sample: small samples are noisy.", "simple": "σ_P/L ≈ √(π/4) × Vega × σ/√N.",
            "sym": [["N", "number of hedges"], ["\\sigma", "vol (points)"], ["\\sqrt{\\pi/4} \\approx 0.886", "correction factor"]],
            "steps": ["\\(\\sqrt{\\pi/(4 \\cdot 252)} \\approx 0.0558\\).", "\\(1{,}000 \\times 30 \\times 0.0558 \\approx 1{,}675\\).", "Weekly: \\(\\sqrt{\\pi/208} \\approx 0.123\\) → ≈ 3,687."],
            "use": "To estimate a vol position's expected P/L noise quickly.", "hook": "'Be right, still lose.'"})),
    C("sot-11-019", "zorlayici", "208–209 (Şekil 11.9, Tablo 11.3)",
      ("Hedge vol'ü seçimi: aynı yıllık vol'e (%23,44) sahip trendli ve trendsiz iki yol için long gamma'da ne yaparsın? Tablo 11.3'ün dört satırı nedir?",
       "Choosing a hedging vol: for a trending and a trendless path with the same annual vol (23.44%), what do you do when long gamma? What are the four rows of Table 11.3?"),
      ("Gerçek vol bilinmediği için bir hedge vol'ü seçmek gerekir; iki aday \\(\\sigma_{forecast}\\) ve \\(\\sigma_{implied}\\); sonuçlar yine yola bağımlı. Dayanak trendliyse ve long gamma'ysak hedge'ler kaybettirir (yükselen piyasaya satarız) → daha seyrek hedge isteriz: daha <b>yüksek</b> vol daha düşük gamma gösterir, daha az hedge ederiz. "
       "Dalgalı, trendsiz piyasada hedge'ler kazandırır → daha sık hedge isteriz: daha <b>düşük</b> vol ile daha çok gamma 'kazanırız'. Short'ta tersi. Trader dilinde trendli piyasada long'ken 'deltaları koşturmak', short gamma'yken 'savunmacı hedge'. "
       "Tablo 11.3 (hedge vol eğilimi): short gamma + trend → <b>düşük</b>; short gamma + yatay → <b>yüksek</b>; long gamma + trend → <b>yüksek</b>; long gamma + yatay → <b>düşük</b>. Ama piyasanın trendli olduğunu genelde sonradan biliriz; Bölüm 7'deki gibi vol yönden çok daha tahmin edilebilir, opsiyon trading'i kazançlı yapan da bu.",
       "True vol is unknown, so we choose a hedging vol; two candidates \\(\\sigma_{forecast}\\) and \\(\\sigma_{implied}\\); results are again path dependent. If the underlying trends and we're long gamma, hedges lose (selling into a rising market) → hedge less: a <b>higher</b> vol shows lower gamma, so we hedge less. "
       "In a choppy, trendless market hedges win → hedge more: a <b>lower</b> vol 'gains' gamma. Opposite when short. Traders call it 'letting deltas run' when long in a trend, 'hedging defensively' when short gamma in a trend. "
       "Table 11.3 (hedging vol bias): short gamma + trending → <b>low</b>; short gamma + range bound → <b>high</b>; long gamma + trending → <b>high</b>; long gamma + range bound → <b>low</b>. But we usually know a market trended only after the fact; as in Chapter 7, vol is far more predictable than direction, which is why options can be so lucrative."),
      dd({"intu": "Hedge vol'ü bir düğme: yüksek vol = daha az hedge, düşük vol = daha çok hedge.", "simple": "Trendde long: yüksek vol; yatayda long: düşük vol; short'ta tersi.",
          "use": "Piyasa rejimi hakkında görüşün varsa hedge vol'ünü ona göre kaydırmak için.", "hook": "'Trendde long'sa koştur, short'sa savun.'"},
         {"intu": "Hedging vol is a knob: high vol = hedge less, low vol = hedge more.", "simple": "Long in trend: high vol; long in range: low vol; reverse when short.",
          "use": "To shift your hedging vol if you have a view on the market regime.", "hook": "'Long in a trend: run; short: defend.'"})),
    C("sot-11-020", "denklem", "209–211 (Şekil 11.10)",
      ("Gerçekleşen vol'de hedge: opsiyon \\(\\sigma_i\\)'de değerlenip delta \\(\\sigma_r\\)'de alınırsa tek adımlık piyasa değeri kârı nedir? Bu ifadeler neyi söyler? K/Z yolları neden 'piyasa aleyhimize değerliyor' gibi görünür?",
       "Hedging at realized vol: if the option is marked at \\(\\sigma_i\\) and delta taken at \\(\\sigma_r\\), what is the one-step mark-to-market profit? What do these expressions say? Why do P/L paths look like 'the market marking against us'?"),
      ("Opsiyon \\(\\sigma_i\\)'den satıldı, \\(\\sigma_r\\)'de hedge ediliyor. Opsiyon piyasa değeri için \\(\\sigma_i\\)'de, delta hedge yöntemimiz olduğu için \\(\\sigma_r\\)'de değerlenir: \\[C(S_{t+1}, \\sigma_i) - C(S_t, \\sigma_i) - \\Delta(\\sigma_r)(S_{t+1} - S_t) - r(C(\\sigma_i) - \\Delta(\\sigma_r)S_t)\\] "
       "\\(\\sigma_r\\)'de değerlenen portföy 'doğru' değerlendiği için sıfır getirir (11.24); fark alınınca tek adım kârı \\[dC(\\sigma_i) - dC(\\sigma_r) + r(C(\\sigma_r) - \\Delta(\\sigma_r)S)dt - r(C(\\sigma_i) - \\Delta(\\sigma_r)S)dt\\] BSM ile \\[\\frac{1}{2}(\\sigma_i^2 - \\sigma_r^2)S^2\\Gamma(\\sigma_i)dt + (\\Delta(\\sigma_i) - \\Delta(\\sigma_r))((\\mu - r)S\\,dt + \\sigma S\\,dX)\\] "
       "Anlamı: \\(\\sigma_i > \\sigma_r\\) ise para kazanırız (ayrık hedge hariç); ama kâr <b>düzgün gelmez</b> (rastgele terim var) ve gerçekleşme biçimi drift'e (\\(\\mu\\)) bağlı. Örnek: 1.000 vega 1 yıllık ATM call, %40'tan short, %30'da hedge: beş yol çok dalgalı. Sebep komplo değil: opsiyonları yanlış fiyatlı oldukları için trade ettik, hâlâ öyleler; piyasaya göre yanlış miktarda hisse taşıyoruz: kafamızda hedge'liyiz, piyasaya göre değil.",
       "The option was sold at \\(\\sigma_i\\), hedged at \\(\\sigma_r\\). It's marked at \\(\\sigma_i\\) for mark-to-market and delta at \\(\\sigma_r\\) as our hedging choice: \\[C(S_{t+1}, \\sigma_i) - C(S_t, \\sigma_i) - \\Delta(\\sigma_r)(S_{t+1} - S_t) - r(C(\\sigma_i) - \\Delta(\\sigma_r)S_t)\\] "
       "Valued at \\(\\sigma_r\\) the portfolio is 'correct' and returns zero (11.24); differencing gives the one-step profit \\[dC(\\sigma_i) - dC(\\sigma_r) + r(C(\\sigma_r) - \\Delta(\\sigma_r)S)dt - r(C(\\sigma_i) - \\Delta(\\sigma_r)S)dt\\] and via BSM \\[\\frac{1}{2}(\\sigma_i^2 - \\sigma_r^2)S^2\\Gamma(\\sigma_i)dt + (\\Delta(\\sigma_i) - \\Delta(\\sigma_r))((\\mu - r)S\\,dt + \\sigma S\\,dX)\\] "
       "Meaning: if \\(\\sigma_i > \\sigma_r\\) we make money (aside from discrete rebalancing); but profit <b>doesn't arrive smoothly</b> (a random term) and how it's realized depends on drift \\(\\mu\\). Example: 1,000 vega of one-year ATM calls short at 40%, hedged at 30%: five very noisy paths. Not a conspiracy: we traded the options because they were mispriced and still are; we carry the wrong stock amount by the market's lights: hedged in our minds but not according to the market."),
      ex=("İşaret notu: 11.23–11.26 uzun opsiyon portföyü (C − ΔS) gibi yazılmış, ama 'σᵢ > σᵣ ise kâr' sonucu metnin anlattığı <b>short</b> pozisyon için geçerli. Uzun opsiyon için işaretler ters olur (kâr σᵣ > σᵢ iken).",
          "Sign note: 11.23–11.26 are written like a long option portfolio (C − ΔS), but 'profit if σᵢ > σᵣ' holds for the <b>short</b> position the text describes. For a long option the signs flip (profit when σᵣ > σᵢ)."),
      d=dd({"intu": "Gerçekleşen vol'de hedge = nihai kârı kilitle, ama yol boyunca piyasanın fiyatlamasıyla kavga et.", "simple": "Son sonuç kesin, yol gürültülü.",
            "sym": [["\\sigma_i", "implied (satış) vol'ü"], ["\\sigma_r", "gerçekleşen (hedge) vol'ü"], ["\\mu", "dayanağın drift'i"], ["dX", "Brown hareketi artışı"]],
            "use": "Vol tahminine çok güveniyorsan ve ara K/Z oynaklığına dayanabiliyorsan tercih edilecek hedge yöntemi.", "hook": "'Kafanda hedge'li, piyasada değil.'"},
           {"intu": "Hedging at realized = lock the final profit, but fight the market's marks along the way.", "simple": "Final result certain, path noisy.",
            "sym": [["\\sigma_i", "implied (sold) vol"], ["\\sigma_r", "realized (hedging) vol"], ["\\mu", "underlying drift"], ["dX", "Brownian increment"]],
            "use": "The method to choose if you trust your vol forecast and can stomach interim P/L swings.", "hook": "'Hedged in your mind, not in the market.'"})),
    C("sot-11-021", "denklem", "211–212",
      ("Implied vol'de hedge: tek adımlık piyasa değeri kârı ve toplam K/Z nedir? Bu yöntemin üç özelliği nedir?",
       "Hedging at implied vol: what are the one-step mark-to-market profit and the total P/L? What are this method's three features?"),
      ("Tüm değişkenler implied vol'de değerlenir: \\[dC(\\sigma_i) - \\Delta(\\sigma_i)dS + r(C(\\sigma_i) - \\Delta(\\sigma_i)S)dt = \\frac{1}{2}(\\sigma_i^2 - \\sigma_r^2)S^2\\Gamma(\\sigma_i)dt\\] Bugünkü değerle tüm adımlar toplanınca toplam K/Z \\[\\int \\frac{1}{2}(\\sigma_i^2 - \\sigma_r^2)e^{-rt}S^2\\Gamma(\\sigma_i)\\,dt\\] "
       "(1) Rastgele terim yok: kâr <b>deterministik</b> gelir. (2) Opsiyonların 'aleyhimize değerlenmesi' sorunu yok: nereden değerlenirse ona göre hedge ederiz. (3) Vol'ü iyi tahmin edemesek bile uygulanabilir: tek görüşümüz implied'ın çok yüksek olduğuysa bile satıp para kazanabiliriz.",
       "Everything is evaluated at implied vol: \\[dC(\\sigma_i) - \\Delta(\\sigma_i)dS + r(C(\\sigma_i) - \\Delta(\\sigma_i)S)dt = \\frac{1}{2}(\\sigma_i^2 - \\sigma_r^2)S^2\\Gamma(\\sigma_i)dt\\] Summing present values over all steps gives the total \\[\\int \\frac{1}{2}(\\sigma_i^2 - \\sigma_r^2)e^{-rt}S^2\\Gamma(\\sigma_i)\\,dt\\] "
       "(1) No stochastic term: profit arrives <b>deterministically</b>. (2) No issue with options 'marked against us': whatever the mark, we hedge accordingly. (3) Viable even if we can't forecast vol well: if our only view is that implied is too high, we can still sell and make money."),
      ex=("İşaret notu: sol taraf (C − ΔS, uzun opsiyon) için BSM'den doğru sonuç \\(dC - \\Delta dS - r(C - \\Delta S)dt = \\frac{1}{2}(\\sigma_r^2 - \\sigma_i^2)S^2\\Gamma dt\\); yani r teriminin işareti eksi ve sağ taraf σᵣ² − σᵢ² olmalı. Kitabın sağ tarafı (σᵢ² − σᵣ²) metnin anlattığı <b>short</b> opsiyonun kârı; sonuç ve yorumlar short pozisyon için doğru.",
          "Sign note: for the left side (C − ΔS, a long option) BSM gives \\(dC - \\Delta dS - r(C - \\Delta S)dt = \\frac{1}{2}(\\sigma_r^2 - \\sigma_i^2)S^2\\Gamma dt\\); the r term should be minus and the right side σᵣ² − σᵢ². The book's right side (σᵢ² − σᵣ²) is the profit of the <b>short</b> option the text describes; conclusions hold for the short."),
      d=dd({"intu": "Implied'da hedge = her gün küçük ve öngörülebilir bir kâr; ama toplamı yolun gamma'ya göre nereden geçtiğine bağlı.", "simple": "Günlük kâr = ½(σᵢ² − σᵣ²)S²Γ dt (short).",
            "sym": [["\\Gamma(\\sigma_i)", "implied vol'de gamma"], ["e^{-rt}", "iskonto"]],
            "steps": ["Her gün: \\(\\frac{1}{2}(\\sigma_i^2 - \\sigma_r^2)S^2\\Gamma\\,dt\\).", "Bugüne iskonto et.", "Tüm adımlar boyunca topla (integral)."],
            "use": "Sadece 'implied pahalı' görüşüyle vol satarken düzgün bir K/Z eğrisi için.", "hook": "'Düzgün yol, belirsiz son.'"},
           {"intu": "Hedging at implied = small, predictable daily profit; but the total depends on where the path goes relative to gamma.", "simple": "Daily profit = ½(σᵢ² − σᵣ²)S²Γ dt (short).",
            "sym": [["\\Gamma(\\sigma_i)", "gamma at implied vol"], ["e^{-rt}", "discounting"]],
            "steps": ["Each day: \\(\\frac{1}{2}(\\sigma_i^2 - \\sigma_r^2)S^2\\Gamma\\,dt\\).", "Discount to today.", "Sum over all steps (integral)."],
            "use": "For a smooth P/L curve when selling vol on a pure 'implied is rich' view.", "hook": "'Smooth path, uncertain end.'"})),
    C("sot-11-022", "zorlayici", "212–213",
      ("Toplam K/Z formülü yola bağımlılığı nasıl açıklar? Trader'lar neden vadede strike yakınında olmak ister? Bu neden straddle yerine strangle/strip, ve neden farklı strike'ların farklı implied vol'de işlem görmesi için bir argümandır?",
       "How does the total P/L formula explain path dependence? Why do traders want to end near the strike? Why is this an argument for strangles/strips over straddles, and for different strikes trading at different implied vols?"),
      ("Opsiyon başta ATM olsa bile dayanağın drift'i onu gamma'sı küçük olana kadar uzaklaştırabilir → potansiyel kâr (11.28) küçük. Mantıklı: bir vol bahsi yapıyoruz; sadece vol riski üstlenirsek ödenir; ATM'den yeterince uzaksa vol maruziyeti kalmaz. "
       "Bu yüzden trader'lar vadede <b>strike yakınında</b> olmak ister: gamma o zaman ve yerde en büyük; vol değerlendirmen doğruysa en çok orada kazanırsın. Bu ayrıca straddle yerine <b>strangle ya da strip</b> trade etmek için bir argüman: dayanağın yeterince geniş bir aralığında vol pozisyonu isteriz. "
       "Yola bağımlılık farklı strike'ların gerçekten <b>farklı implied vol'lerde</b> işlem görmesi için de bir neden: yol, gamma profilleri çok farklı olan strike'ları farklı etkiler; 11.28'e göre adil implied vol (K/Z'yi sıfırlayan vol) <b>gamma'ya bağlı</b>.",
       "Even if struck ATM, drift can carry the option away until its gamma is small → small potential profit (11.28). Sensible: it's a vol bet; we're paid only if we take vol risk; far enough from ATM there's no vol exposure left. "
       "So traders want to end <b>near the strike</b> at expiration: gamma is largest there in time and space; if your vol assessment is right, you make most there. It's also an argument for <b>strangles or strips</b> over straddles: we want a vol position over a wide enough range. "
       "Path dependence is also why different strikes should indeed trade at <b>different implied vols</b>: the path affects strikes with very different gamma profiles differently; by 11.28 the fair implied vol (making P/L zero) is <b>gamma dependent</b>."),
      dd({"intu": "Kâr gamma ağırlıklı bir vol farkıdır: gamma'nın olmadığı yerde vol farkı para etmez.", "simple": "Strike yakını = en çok gamma = en çok kâr.",
          "use": "Vol pozisyonunu tek strike'a değil bir aralığa yayarak (strangle/strip) yol riskini azaltmak için.", "hook": "'Gamma yoksa vol bahsi de yok.'"},
         {"intu": "Profit is a gamma-weighted vol difference: where there's no gamma, a vol edge earns nothing.", "simple": "Near the strike = most gamma = most profit.",
          "use": "To spread a vol position over a range (strangles/strips) rather than one strike and reduce path risk.", "hook": "'No gamma, no vol bet.'"})),
    C("sot-11-023", "zorlayici", "213 (Şekil 11.11)",
      ("Implied'da ve gerçekleşen'de hedge'in K/Z yollarını karşılaştır. Trader'lar hangisini daha kolay bulur? Diğer iki gözlem nedir?",
       "Compare P/L paths when hedging at implied vs realized. Which do traders find easier? What are the two other observations?"),
      ("Aynı örnek (1.000 vega 1 yıllık ATM call, %40'tan short), implied'da hedge: K/Z daha <b>'düzgün'</b>, ama nihai sonuç gerçekleşen'de hedge'e göre <b>çok daha değişken</b>. Çoğu trader bunu çok daha kolay katlanılır bulur. "
       "Diğer gözlemler: <b>OTM opsiyon pozisyonları ATM'lerden çok daha fazla varyans</b> taşır; hedge vol'ü seçerken <b>yüksek tarafta hata yaparsak</b> varyans daha az olur.",
       "Same example (1,000 vega of one-year ATM calls short at 40%), hedged at implied: the P/L is <b>'smoother'</b>, but the final result is <b>far more variable</b> than hedging at realized. Most traders find this much easier to deal with. "
       "Other observations: <b>OTM option positions have far more variance than ATM</b>; we have less variance if we <b>err on the high side</b> when choosing a hedging vol."),
      dd({"intu": "Seçim: gürültülü yol + kesin son (gerçekleşen) ya da düzgün yol + belirsiz son (implied).", "simple": "Implied = düzgün ama belirsiz; gerçekleşen = kesin ama gürültülü.",
          "use": "Risk komitesine ve kendi psikolojine uygun hedge vol'ünü seçmek için.", "hook": "'Huzur mu kesinlik mi?'"},
         {"intu": "The choice: noisy path + certain end (realized) or smooth path + uncertain end (implied).", "simple": "Implied = smooth but uncertain; realized = certain but noisy.",
          "use": "To pick a hedging vol that suits your risk committee and your own psychology.", "hook": "'Peace of mind or certainty?'"})),
    C("sot-11-024", "zorlayici", "213",
      ("Bölüm 11'i dokuz maddede özetle.", "Summarize Chapter 11 in nine points."),
      ("(1) Başarılı hedge en az maliyetle en çok riski kaldırır. (2) Hodges-Neuberger bunu teoride çözer ama pratikte çok hantal. (3) Zakamouline yaklaşımı HN'nin istenen özelliklerinin çoğunu koruyan çok iyi bir çalışma çözümü. (4) Whalley-Wilmott birçok ticari fiyatlama yazılımında uygulanabilen iyi bir kaba yaklaşım. "
       "(5) Dinamik hedge'e güvenilmemeli; diğer opsiyonlarla statik hedge ile birleştirilmeli, sıçrama risklerini ancak bu dengeler. (6) Hedge'li opsiyon pozisyonları çok yola bağımlı. (7) Gerçekleşen vol'ü doğru tahmin etmek kârın garantisi değil. (8) Daha sık hedge K/Z varyansını azaltabilir. (9) Gerçekleşen'de hedge nihai K/Z'yi daha kesin ama çok gürültülü yapar; implied'da hedge K/Z'yi düzleştirir ama nihai tutarı daha belirsiz kılar.",
       "(1) Successful hedging removes the most risk for the least cost. (2) Hodges-Neuberger solves it in theory but is too cumbersome in practice. (3) Zakamouline's approximation is a very good working solution keeping most HN features. (4) Whalley-Wilmott is a good rough approximation implementable in much commercial pricing software. "
       "(5) Don't rely on dynamic hedging; combine it with static hedging using other options, the only way to offset jump risk. (6) Hedged option positions are very path dependent. (7) Correctly predicting realized vol doesn't guarantee profit. (8) Hedging more often reduces P/L variance. (9) Hedging at realized makes final P/L more certain but very noisy; hedging at implied smooths P/L but makes the final amount more uncertain."),
      dd({"intu": "Vol trading = doğru tahmin + akıllı, ucuz hedge + yol riskine sabır.", "simple": "HN ideal, Zakamouline pratik, WW kaba; statik hedge şart.",
          "use": "Bir vol masası için hedge politikası dokümanının iskeleti olarak.", "hook": "'Ucuz hedge, statik önce, yola sabır.'"},
         {"intu": "Vol trading = right forecast + smart, cheap hedging + patience with path risk.", "simple": "HN ideal, Zakamouline practical, WW rough; static hedging essential.",
          "use": "As the skeleton of a vol desk's hedging-policy document.", "hook": "'Cheap hedges, static first, patience with paths.'"})),
    C("sot-11-025", "uygulama", "191–213",
      ("Haftalık uygulama: VİOP'ta bir opsiyon pozisyonu varsay (ör. XU030 endeks opsiyonu ya da hisse opsiyonu, ATM, 1 aylık). Dayanak vadelinin gerçek spread'i ve tick büyüklüğüyle Whalley-Wilmott bandını hesapla. "
       "Aynı pozisyonu günlük kapanış verisiyle (a) sabit günlük hedge, (b) WW bandı ile backtest et; toplam işlem maliyeti ve K/Z oynaklığını karşılaştır. Hedge vol'ü olarak implied ve tahmin edilen vol ile ayrı ayrı dene.",
       "Weekly exercise: assume a VİOP option position (e.g. an XU030 index or single-stock option, ATM, one month). Compute the Whalley-Wilmott band using the underlying future's real spread and tick size. "
       "Backtest it on daily closes with (a) fixed daily hedging and (b) the WW band; compare total transaction cost and P/L volatility. Try implied and forecast vol separately as the hedging vol."),
      ("Açık uçlu. Kaynaklar: Borsa İstanbul VİOP sözleşme şartları (çarpan, tick, vade) ve veri terminali (spread, implied vol). Not et: \\(\\lambda\\) (yarım spread / fiyat), seçtiğin \\(\\gamma\\) (doğrudan yöntemle), ortalama bant genişliği, hedge sayısı. "
       "Sorular: WW bandı günlük hedge'e göre maliyeti ne kadar düşürdü, K/Z standart sapması ne kadar arttı? Sonuç Sinclair'in \\(1/\\sqrt{N}\\) ve gerçekleşen/implied hedge vol'ü gözlemleriyle tutarlı mı?",
       "Open-ended. Sources: Borsa İstanbul VİOP contract specs (multiplier, tick, expiry) and a data terminal (spread, implied vol). Note: \\(\\lambda\\) (half spread / price), your \\(\\gamma\\) (direct method), average band width, number of hedges. "
       "Questions: how much did the WW band cut cost vs daily hedging, and how much did P/L standard deviation rise? Are results consistent with Sinclair's \\(1/\\sqrt{N}\\) and realized/implied hedging-vol observations?"),
      dd({"intu": "Hedge politikasını kendi piyasanın maliyet yapısıyla test etmeden seçme.", "simple": "WW bandı vs sabit hedge: maliyet ve gürültüyü ölç.",
          "use": "VİOP opsiyon pozisyonları için veri temelli bir hedge kuralı oluşturmak için.", "hook": "'Bandı kendi spread'inle kur.'"},
         {"intu": "Don't pick a hedging policy without testing it against your market's cost structure.", "simple": "WW band vs fixed hedging: measure cost and noise.",
          "use": "To build a data-driven hedging rule for VİOP option positions.", "hook": "'Build the band with your own spread.'"})),
]
