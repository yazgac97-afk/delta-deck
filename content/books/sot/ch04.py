CHAPTER = {"no": 4, "pages": "41–61",
           "title": {"tr": "Fiyatlama modelleri: binom ağacı ve Black-Scholes-Merton", "en": "Pricing models: the binomial tree and Black-Scholes-Merton"}}

def C(id, t, src, q, a, d, ex=None, img=None):
    out = dict(id=id, t=t, src=src, q=q, a=a, d=d)
    if ex: out["ex"] = ex
    if img: out["img"] = img
    return out

CARDS = [
    C("sot-04-001", "atom", "41–42",
      ("Sinclair'e göre model nedir? Bir opsiyon fiyatlama modeli trader'a ne sağlar?",
       "According to Sinclair, what is a model? What does an option pricing model give a trader?"),
      ("Model bir <b>haritadır</b>: dünyayı sadeleştirir, gereken detayı tutar, gerisini atar; mükemmel olması için dünyayla aynı boyutta olması gerekir, o zaman hiçbir şey kazanılmaz. "
       "Akıllıca kullanılan model: hızlı değişen opsiyon fiyatlarını <b>yavaş değişen parametrelerin</b> fonksiyonu olarak ifade eder; farklı strike, vade ve dayanaktaki opsiyonları tek çerçevede karşılaştırmayı sağlar. "
       "Model dünya hakkında gerçek bir şey söylemek zorunda değil: opsiyonlar hakkında düşünmek için bir <b>dil</b>, bilimsel teori değil. Para kazandıran model bilgisi değil, <b>opsiyon bilgisi</b>. (Box: 'tüm modeller yanlıştır, bazıları faydalıdır.')",
       "A model is a <b>map</b>: it simplifies the world, keeping the detail we need and excluding the rest; a perfect map would be the size of the world and gain nothing. "
       "Used intelligently, a model expresses fast-moving option prices as functions of <b>slowly evolving parameters</b> and lets us compare options of different strikes, maturities and underlyings in one framework. "
       "It need not say anything real about the world: it is a <b>language</b> for thinking about options, not a scientific theory. It is knowledge of <b>options</b>, not of pricing models, that makes money. (Box: 'all models are wrong, but some are useful.')"),
      {"tr": {"intu": "Fiyatlar saniyede değişir, implied vol dakikada: model hızlıyı yavaşla ifade eder.",
              "simple": "Model = opsiyonları konuşmak için ortak dil.",
              "use": "Yüzlerce opsiyonu tek bir vol yüzeyiyle yönetmek için.",
              "hook": "'Harita dünya değildir.'"},
       "en": {"intu": "Prices change every second, implied vol every minute: the model expresses the fast through the slow.",
              "simple": "Model = a shared language for options.",
              "use": "To manage hundreds of options through one vol surface.",
              "hook": "'The map is not the territory.'"}}),
    C("sot-04-002", "atom", "42",
      ("BSM ve binom modelleri gerçeği iyi temsil etmiyorsa neden bu kadar faydalı? Trader modelin varsayımları hakkında neyi bilmeli?",
       "If BSM and the binomial model represent reality poorly, why are they so useful? What must a trader know about a model's assumptions?"),
      ("Gerçeğin doğru tasviri oldukları için değil: sınır koşulları arasında (derin ITM opsiyon = dayanak pozisyonu, çok OTM = değersiz) <b>kullanışlı, arbitrajsız bir enterpolasyon</b> yapar ve "
       "tüm belirsizliği <b>tek bir parametreye</b> (volatilite) toplarlar. Varsayımları bilmek yetmez; <b>varsayım kusurlarının fiyatları nasıl etkilediğini</b> bilmek gerekir. BSM'nin dayanağın açığa satılıp gelirin belirli faizle "
       "yatırılabileceğini varsaydığını hatırlamak bir şey, bu doğru olmadığında put fiyatına ne olduğunu bilmek başka bir şey.",
       "Not because they depict reality accurately: they are <b>convenient, arbitrage-free interpolations</b> between boundary conditions (deep ITM = an underlying position, far OTM = worthless) that "
       "pack all uncertainty into <b>a single parameter</b> (volatility). Knowing the assumptions is not enough; you must know <b>how their imperfections affect prices</b>. Recalling that BSM assumes you can short and invest the proceeds at a given rate is one thing; "
       "knowing what happens to a put's price when you can't is another."),
      {"tr": {"intu": "Model iki bilinen uç arasında düzgün bir köprü kurar; köprünün eğimi volatilite.",
              "simple": "Varsayımı bil + varsayım bozulunca fiyatın hangi yöne kayacağını bil.",
              "use": "Açığa satış yasağı, borç alma maliyeti gibi durumlarda model fiyatını elle düzeltmek için.",
              "hook": "'Varsayımı bilmek yetmez, sonucunu bil.'"},
       "en": {"intu": "The model builds a smooth bridge between two known extremes; the bridge's slope is volatility.",
              "simple": "Know the assumption + know which way the price moves when it breaks.",
              "use": "To adjust model prices by hand under short-sale bans or borrow costs.",
              "hook": "'Knowing the assumption isn't enough; know its consequence.'"}}),
    C("sot-04-003", "atom", "42–43",
      ("Bu iki model pratik fiyatlama aracı olarak neden sunulmuyor? Trader modellerle ilgili hangi seviyede olmalı?",
       "Why aren't these two models presented as practical pricing tools? At what level should a trader understand models?"),
      ("BSM kısmi diferansiyel denkleminin kapalı formu sadece <b>Avrupa</b> opsiyonlar için var ve bunlar trade edilebilir opsiyonların küçük bir alt kümesi. Binom pratik algoritmaya temel olabilir ama hızlı ve düzgün yakınsaması için yeniden formüle edilmeli. "
       "Modeller <b>anlamayı</b> kolaylaştırmak için anlatılıyor; artık çok az trader kendi modelini yazıyor ama herkes varsayımları anlamalı. Trader quant değildir; model kurması beklenmez ama "
       "<b>eksiklerini gösterip iyileştirme önerebilmeli</b> (yarış pilotunun mühendislere geri bildirimi gibi). Üç soru: doğru matematik/istatistik yöntemi mi? Değişkenler anlamlı mı? Sonuçları nasıl yorumlamalı?",
       "The BSM PDE has a closed form only for <b>European</b> options, a small subset of tradable options. The binomial can underpin a practical algorithm but must be reformulated to converge quickly and smoothly. "
       "The models are presented to aid <b>understanding</b>; few traders program their own models now, but all should understand the assumptions. Traders are not quants; they are not expected to build models but "
       "must be able to <b>point out failings and suggest improvements</b> (like a race-car driver giving feedback to engineers). Three questions: the right maths/statistics? Sensible variables? How to interpret results?"),
      {"tr": {"intu": "Pilot motoru yapmaz ama motor tekliyorsa bunu ilk o hisseder ve tarif eder.",
              "simple": "Trader = modelin bilinçli kullanıcısı ve eleştirmeni.",
              "use": "Quant ekibiyle model sorunlarını konuşurken doğru soruları sormak için.",
              "hook": "'Pilot motoru yapmaz, ama tekleyişi duyar.'"},
       "en": {"intu": "A driver doesn't build the engine, but he is first to feel and describe a misfire.",
              "simple": "Trader = an informed user and critic of the model.",
              "use": "To ask the right questions when discussing model problems with quants.",
              "hook": "'The driver doesn't build the engine but hears it misfire.'"}}),
    C("sot-04-004", "atom", "43",
      ("Model kurarken araç seçiminde yaygın hata nedir? Opsiyon fiyatlamada problemin doğası hangi yöntemlere götürür?",
       "What is the common mistake in choosing modelling tools? Which methods does the nature of option pricing lead to?"),
      ("Yöntemi probleme uygun olduğu için değil, modelleyici o yöntemde uzman olduğu için uygulamak (örnekler: BSM'yi kuantum alan teorisiyle yeniden türetmek, basketbol maçlarını kuantum mekaniğinin yol integraliyle tahmin etmek). "
       "Çözüm problemi temelden anlamak: opsiyon değeri dayanağın değerine bağlı → ya dayanağı <b>simüle et</b> (→ Monte Carlo ve ağaç yöntemleri) ya da <b>fiyat dağılımına</b> bak (→ BSM dünyası).",
       "Applying a technique because the modeller is an expert in it rather than because it suits the problem (examples: rederiving BSM with quantum field theory, predicting basketball games with the path-integral approach). "
       "The cure is a fundamental understanding of the problem: option value depends on the underlying → either <b>simulate</b> the underlying (→ Monte Carlo and tree methods) or look at its <b>price distribution</b> (→ the BSM world)."),
      {"tr": {"intu": "Elinde çekiç olan her şeyi çivi görür.",
              "simple": "Problemden yönteme git, yöntemden probleme değil.",
              "use": "Bir modelin karmaşıklığının gerçekten gerekli olup olmadığını sorgulamak için.",
              "hook": "'Simüle et ya da dağılıma bak.'"},
       "en": {"intu": "To a man with a hammer, everything looks like a nail.",
              "simple": "Go from problem to method, not method to problem.",
              "use": "To question whether a model's complexity is really needed.",
              "hook": "'Simulate it or look at its distribution.'"}}),
    C("sot-04-005", "atom", "43–44",
      ("NBA regresyonu örneği neyi gösterir? \\(\\text{wins} = 82 \\times \\text{win\\%} + 0 \\times FG\\% + 0 \\times FT\\%\\) sonucundaki hata nedir? Finansta benzer sorun nerede?",
       "What does the NBA regression example show? What is wrong with \\(\\text{wins} = 82 \\times \\text{win\\%} + 0 \\times FG\\% + 0 \\times FT\\%\\)? Where does a similar problem arise in finance?"),
      ("Modele göre isabet oranlarının galibiyete hiç etkisi yok; saçma. Sebep <b>çoklu doğrusal bağlantı (multicollinearity)</b>: galibiyet yüzdesi zaten iki isabet oranının fonksiyonu. Değişkenler mümkün olduğunca birbirinden <b>bağımsız</b> olmalı. "
       "Finansta: faiz hem nakit akışlarını iskonto etmek için gerekli hem de dayanak fiyatının belirleyicisi sayılır → iki değişken bağımsız değil. İkisi de gerektiği için kaçınılamaz; faizin dayanağa etkisi daha güçlü olsaydı ciddi sorun çıkarırdı.",
       "The model says shooting has no effect on results: absurd. The cause is <b>multicollinearity</b>: winning percentage is itself a function of the two shooting percentages. Variables should be as <b>independent</b> as possible. "
       "In finance: interest rates are needed to discount cash flows and also drive the underlying price → not independent. Both are needed so it can't be avoided; if rates affected the underlying more strongly it could cause real problems."),
      {"tr": {"intu": "Sonucu içeren bir değişkeni açıklayıcı olarak koyarsan diğer her şeyi siler.",
              "simple": "Açıklayıcılar birbirinin fonksiyonu olmamalı.",
              "use": "Sinyal/faktör modellerinde birbiriyle aynı bilgiyi taşıyan değişkenleri ayıklamak için.",
              "hook": "'82 × galibiyet%: şut önemsiz(!)'"},
       "en": {"intu": "Put in a regressor that contains the outcome and it wipes out everything else.",
              "simple": "Explanatory variables shouldn't be functions of each other.",
              "use": "To weed out variables carrying the same information in signal/factor models.",
              "hook": "'82 × win%: shooting doesn't matter(!)'"}}),
    C("sot-04-006", "atom", "44",
      ("İlgili değişkenleri seçmek için Sinclair'in üç kılavuzu nedir? Sonuçların yorumlanmasında trader'dan ne beklenir?",
       "What are Sinclair's three guidelines for choosing relevant variables? What is expected of a trader in interpreting results?"),
      ("(1) Değişkenler arası olası <b>ortak bağımlılığı</b> düşün. (2) Eldeki verinin eklemek istediğin etkinin <b>makul bir ölçüsü</b> olup olmadığını sor (ör. 'trend'i ölçmenin birçok yolu var; seçimin mantıklı mı, daha iyisi var mı?). "
       "(3) Önemli bir şeyi <b>dışarıda bırakıp bırakmadığına</b> karar ver; hep bir şey eksik kalır, ama sonuçları işe yaramaz kılacak kadar önemli mi? (ör. hisselerde haftanın günü etkisi var; eklenecek kadar güçlü mü?) "
       "Yorum: matematiksel çözümü sezgisel bir şeye çevirebilmek (BSM'de genelde grafiklerle); denklemi çözmek gerekmez ama sonucu anlamak gerekir. Model içgörü kazandırmıyorsa sadece matematik oyunu oynamışızdır.",
       "(1) Think about possible <b>codependence</b> between variables. (2) Ask whether the available data is a <b>sensible measure</b> of the effect (e.g. there are many ways to measure 'trendiness'; is yours sensible, is there a better one?). "
       "(3) Decide whether you've <b>left anything important out</b>; something is always missing, but does it make the results useless? (e.g. stocks show a day-of-week effect; strong enough to include?) "
       "Interpretation: translate the mathematical solution into something intuitive (for BSM, usually graphically); you needn't solve the equation but must understand the result. If the model gives no insight, we have just played mathematical games."),
      {"tr": {"intu": "İyi değişken: bağımsız, doğru ölçülmüş, eksiksiz.",
              "simple": "Bağımlılık – ölçüm – eksik değişken; sonra sezgisel yorum.",
              "use": "Kendi kurduğun bir trading modelini gözden geçirirken kontrol listesi.",
              "hook": "'Bağımsız, ölçülebilir, eksiksiz.'"},
       "en": {"intu": "Good variables: independent, well measured, complete.",
              "simple": "Dependence – measurement – omissions; then intuitive interpretation.",
              "use": "A checklist when reviewing a trading model you built.",
              "hook": "'Independent, measurable, complete.'"}}),
    C("sot-04-007", "formul", "45–46",
      ("Call ve put değerleri dayanak fiyatına ve strike'a göre nasıl değişir? Neden?",
       "How do call and put values depend on the underlying price and on the strike? Why?"),
      ("\\[\\frac{\\partial C}{\\partial S} > 0, \\quad \\frac{\\partial P}{\\partial S} < 0, \\quad \\frac{\\partial C}{\\partial X} < 0, \\quad \\frac{\\partial P}{\\partial X} > 0\\] "
       "Call payoff'u \\(\\max(0, S - X)\\): strike'ın üstünde doğrusal öder; hisse yükselince ödeme olasılığı artar. Put'lar tersi. Payoff'taki argüman S değil \\(S - X\\), bu yüzden strike'a bağımlılık dayanağa bağımlılığın <b>tersidir</b>. "
       "(Dayanağa göre değişim arbitraj temeli olamaz, çünkü her opsiyon sınıfı için tek bir dayanak var; vadeler arası ilişki olabilir.)",
       "\\[\\frac{\\partial C}{\\partial S} > 0, \\quad \\frac{\\partial P}{\\partial S} < 0, \\quad \\frac{\\partial C}{\\partial X} < 0, \\quad \\frac{\\partial P}{\\partial X} > 0\\] "
       "The call pays \\(\\max(0, S - X)\\), linear above the strike; when the stock rises the chance of paying off rises. Puts are the reverse. The payoff's argument is \\(S - X\\), not S, so the dependence on strike is <b>opposite</b> to that on the underlying. "
       "(Dependence on the underlying can't be an arbitrage basis, since each option class has one underlying; relations across expiries can.)"),
      {"tr": {"intu": "Strike'ı düşürmek dayanağı yükseltmekle aynı etkiyi yapar.",
              "simple": "Call: S↑ iyi, X↑ kötü. Put: tersi.",
              "sym": [["\\partial C/\\partial S", "call'un dayanağa duyarlılığı (delta)"], ["\\partial C/\\partial X", "call'un strike'a duyarlılığı"]],
              "use": "Greek işaretlerini ezberlemeden payoff'tan çıkarmak için.",
              "hook": "'S − X: S'yi artır = X'i azalt.'"},
       "en": {"intu": "Lowering the strike has the same effect as raising the underlying.",
              "simple": "Call: S↑ good, X↑ bad. Put: the reverse.",
              "sym": [["\\partial C/\\partial S", "call sensitivity to the underlying (delta)"], ["\\partial C/\\partial X", "call sensitivity to the strike"]],
              "use": "To derive greek signs from the payoff instead of memorizing them.",
              "hook": "'S − X: raising S = lowering X.'"}}),
    C("sot-04-008", "formul", "46–47",
      ("Faiz artışı hisse call ve put'larını nasıl etkiler (diğer her şey sabitken)? Futures opsiyonlarında neden farklı? Faiz etkisi neden genelde küçüktür?",
       "How does a rate rise affect equity calls and puts (all else equal)? Why is it different for futures options? Why is the rate effect usually small?"),
      ("\\(\\partial C/\\partial r > 0\\): call sahibi kullanımda nakit <b>öder</b>; faiz artınca o nakdin bugünkü değeri düşer → call değerlenir. \\(\\partial P/\\partial r < 0\\): put sahibi nakit <b>alır</b>; faiz artınca alacağı nakdin bugünkü değeri düşer → put değer kaybeder. "
       "Futures opsiyonunda dayanağı 'almak' için nakit gerekmez; faiz etkisi tamamen primin taşıma maliyetidir ve <b>her zaman negatiftir</b>. "
       "Faiz etkisi küçük: faizler daha istikrarlı ve faiz değişimleri dayanaktaki değişimlerle korele, baskın olan ikinci etki (tahvil/faiz vadelilerinde neredeyse tam, hisselerde güçlü, emtiada karmaşık korelasyon).",
       "\\(\\partial C/\\partial r > 0\\): the call holder <b>pays</b> cash on exercise; higher rates lower that cash's present value → the call is worth more. \\(\\partial P/\\partial r < 0\\): the put holder <b>receives</b> cash; higher rates lower its present value → the put is worth less. "
       "For futures options no cash is needed to 'buy' the underlying; the rate effect is entirely the carry cost of the premium and is <b>always negative</b>. "
       "The effect is small: rates are more stable, and rate changes correlate with underlying moves, which dominate (nearly perfect for bonds/rate futures, strong for equities, complex for commodities)."),
      ex=("Kitap put için 'aldığımız nakdin bugünkü değeri düşer, bu yüzden put daha değerli olur' der; doğrusu 'daha değersiz' (eşitsizlik \\(\\partial P/\\partial r < 0\\) ile tutarlı olan budur).",
          "The book says for puts 'the present value of the cash we receive decreases, so the put is worth more'; it should be 'less' (that is what matches \\(\\partial P/\\partial r < 0\\))."),
      d={"tr": {"intu": "Call: ileride ödeyeceğin parayı bugün faize yatırırsın. Put: ileride alacağın paranın faizini kaçırırsın.",
                "simple": "Faiz↑: call↑, put↓; futures opsiyonu: ikisi de hafif↓.",
                "use": "Yüksek faizli TL ortamında call/put fiyat asimetrisini ve rho riskini anlamak için.",
                "hook": "'Öde: faiz dost. Al: faiz düşman.'"},
         "en": {"intu": "Call: you invest the money you'll pay later. Put: you miss interest on the money you'll receive later.",
                "simple": "Rates↑: call↑, put↓; futures options: both slightly↓.",
                "use": "To understand call/put asymmetry and rho risk in a high-rate environment.",
                "hook": "'Paying: rates are your friend. Receiving: your enemy.'"}}),
    C("sot-04-009", "atom", "47",
      ("Opsiyon fiyatları volatiliteye ve zamana nasıl bağlıdır? Zaman neden iki yerde girer?",
       "How do option prices depend on volatility and on time? Why does time enter in two places?"),
      ("Dayanak tamamen tahmin edilebilir olsaydı, sadece bazı dünya durumlarında değeri olan bir ürüne para ödenmezdi; opsiyonların değeri <b>belirsizlikten</b> gelir ve belirsizlik arttıkça değer artar: "
       "\\(\\partial C/\\partial \\sigma > 0,\\; \\partial P/\\partial \\sigma > 0\\). Zaman: (1) volatilite gibi etki eder, volatilite ancak zaman varsa risk yaratır → uzun vade daha yüksek fiyat; "
       "(2) faizle birlikte <b>iskonto</b> faktörü olarak girer → uzun vade fiyatı düşürme eğiliminde. İki zıt etki birlikte düşünülmeli.",
       "If the underlying were perfectly predictable no one would pay for a product valuable only in some states; options are worth something only because of <b>uncertainty</b>, and more uncertainty means more value: "
       "\\(\\partial C/\\partial \\sigma > 0,\\; \\partial P/\\partial \\sigma > 0\\). Time: (1) acts like volatility, which creates risk only given time → longer expiry, higher price; "
       "(2) enters with rates as a <b>discount</b> factor → longer expiry tends to lower prices. Both opposing effects must be considered."),
      {"tr": {"intu": "Belirsizlik opsiyonun hammaddesi; zaman o hammaddenin miktarı.",
              "simple": "Vol↑ → her opsiyon↑. Zaman: vol etkisi (+) ve iskonto etkisi (−).",
              "use": "Derin ITM Avrupa put'ta neden zaman değerinin negatif olabildiğini (iskonto baskın) anlamak için.",
              "hook": "'Belirsizlik yoksa opsiyon yok.'"},
       "en": {"intu": "Uncertainty is an option's raw material; time is the quantity of it.",
              "simple": "Vol↑ → every option↑. Time: a vol effect (+) and a discount effect (−).",
              "use": "To see why a deep ITM European put can have negative time value (discounting dominates).",
              "hook": "'No uncertainty, no option.'"}}),
    C("sot-04-010", "atom", "47–48",
      ("Temettü opsiyon fiyatlarını nasıl etkiler? Fiyatlama değişkenleri listesine başka bir şey eklemek gerekir mi?",
       "How do dividends affect option prices? Do we need to add anything else to the list of pricing variables?"),
      ("Temettü (hissede kesikli, endekste sürekli getiri yaklaşımı) <b>efektif dayanak fiyatını düşürür</b>: opsiyon sahibi temettüyü almaz, fiyat eksi temettüyle ilgilenir → büyük temettü call'u düşürür, put'u yükseltir: "
       "\\(\\partial C/\\partial div < 0,\\; \\partial P/\\partial div > 0\\). Değişkenler: <b>dayanak, strike, faiz, temettü, zaman, volatilite</b>. Strike ve dayanak payoff'ta; faiz, temettü ve zaman iskonto ve taşıma farkı için "
       "(depolama, kolaylık getirisi dahil genel taşıma maliyeti). Kazanç, mevsimsellik, hammadde ve kur gibi etkenler dayanak getirisinin dağılım şekline katkıdır, <b>ayrıca modellenmeleri gerekmez</b>.",
       "Dividends (discrete for stocks, approximated as a continuous yield for indices) <b>lower the effective underlying price</b>: the option holder doesn't get the dividend → larger dividends lower calls and raise puts: "
       "\\(\\partial C/\\partial div < 0,\\; \\partial P/\\partial div > 0\\). Variables: <b>underlying, strike, rate, dividends, time, volatility</b>. Strike and underlying are in the payoff; rates, dividends and time for discounting and carry differences "
       "(general carry incl. storage, convenience yield). Earnings, seasonality, raw materials and currencies contribute to the shape of the return distribution and <b>need not be modelled separately</b>."),
      {"tr": {"intu": "Temettü günü hisse temettü kadar düşer; opsiyon sahibi bu düşüşü yer ama temettüyü almaz.",
              "simple": "Altı girdi: S, X, r, q, t, σ.",
              "use": "Temettü beklentisindeki değişikliğin VİOP pay opsiyonlarına etkisini öngörmek için.",
              "hook": "'Temettü call'dan çalar, put'a verir.'"},
       "en": {"intu": "On the ex-date the stock drops by the dividend; the option holder takes the drop but not the dividend.",
              "simple": "Six inputs: S, X, r, q, t, σ.",
              "use": "To anticipate how changes in expected dividends affect stock options.",
              "hook": "'Dividends rob calls and pay puts.'"}}),
    C("sot-04-011", "formul", "48–50",
      ("Oyuncak binom modeli: hisse 100$, ±1$ hareket eder. 100 strike call'u h adet hisse açığa satarak hedge et. h ve call değeri nedir? (r'yi yok say.)",
       "Toy binomial: a $100 stock moves ±$1. Hedge the 100-strike call by shorting h shares. What are h and the call value? (Ignore r.)"),
      ("Yukarı: \\(\\max(101 - 100, 0) - 101h\\); aşağı: \\(\\max(99 - 100, 0) - 99h\\). Eşitle: \\(1 - 101h = -99h\\) → \\(h = 0{,}5\\). Portföy her iki durumda \\(-49{,}5\\) eder; risksiz olduğu için bugün de öyle: "
       "\\(C - 0{,}5 \\times 100 = -49{,}5\\) → \\(C = 0{,}5\\). İki önemli şey: (1) <b>hedge</b> fikri: risksiz portföyü değerlemek çok daha kolay; (2) yukarı hareketin <b>gerçek olasılığı p hiç girmedi</b>: opsiyon fiyatlamadaki büyük atılım.",
       "Up: \\(\\max(101 - 100, 0) - 101h\\); down: \\(\\max(99 - 100, 0) - 99h\\). Equate: \\(1 - 101h = -99h\\) → \\(h = 0.5\\). The portfolio is worth \\(-49.5\\) in both states; being riskless it is worth that today: "
       "\\(C - 0.5 \\times 100 = -49.5\\) → \\(C = 0.5\\). Two key points: (1) <b>hedging</b>: a riskless portfolio is much easier to value; (2) the <b>true probability p of an up move never entered</b>: the major breakthrough in option pricing."),
      ex=("Kitap son portföy değerini '48,5' ve denklemi '\\(C - 0{,}5 \\times 100 = 49{,}5\\)' diye yazar; işaretler tutarsız. Doğrusu her iki durumda \\(-49{,}5\\) (short hisse) ve \\(C - 50 = -49{,}5\\); sonuç \\(C = 0{,}5\\) doğru.",
          "The book gives the final value as '48.5' and the equation as '\\(C - 0.5 \\times 100 = 49.5\\)'; the signs are inconsistent. Correctly the value is \\(-49.5\\) in both states (short stock) and \\(C - 50 = -49.5\\); the result \\(C = 0.5\\) is right."),
      d={"tr": {"intu": "Yarım hisse açığa satınca call'un yukarıdaki 1$ kazancı ile hissenin kaybı her durumda dengelenir; geriye kesin bir sayı kalır.",
                "simple": "h = payoff farkı / fiyat farkı = 1/2.",
                "sym": [["h", "hedge oranı (açığa satılan hisse)"], ["p", "gerçek yukarı olasılığı (kullanılmaz)"]],
                "steps": ["Yukarı: \\(1 - 101h\\).", "Aşağı: \\(0 - 99h\\).", "Eşitle → \\(2h = 1\\), \\(h = 0{,}5\\).", "Değer \\(-49{,}5\\) → \\(C = 50 - 49{,}5 = 0{,}5\\)."],
                "use": "Delta hedge ve risk-nötr fiyatlamanın özünü tek satırda göstermek için.",
                "hook": "'Yarım hisse sat, olasılığı unut.'"},
         "en": {"intu": "Shorting half a share makes the call's $1 upside and the stock's loss offset in both states; a certain number remains.",
                "simple": "h = payoff difference / price difference = 1/2.",
                "sym": [["h", "hedge ratio (shares shorted)"], ["p", "true up probability (unused)"]],
                "steps": ["Up: \\(1 - 101h\\).", "Down: \\(0 - 99h\\).", "Equate → \\(2h = 1\\), \\(h = 0.5\\).", "Value \\(-49.5\\) → \\(C = 50 - 49.5 = 0.5\\)."],
                "use": "To show the essence of delta hedging and risk-neutral pricing in one line.",
                "hook": "'Short half a share, forget the probability.'"}}),
    C("sot-04-012", "formul", "50–51",
      ("Genel tek adımlı binom: \\(S_u = S_0u\\), \\(S_d = S_0d\\). Hedge oranını ve call fiyatını türet; risk-nötr p nedir?",
       "General one-step binomial: \\(S_u = S_0u\\), \\(S_d = S_0d\\). Derive the hedge ratio and call price; what is the risk-neutral p?"),
      ("Long call/short h hisse: yukarı \\(C_u - hS_u\\), aşağı \\(C_d - hS_d\\). Eşitle: \\[h = \\frac{C_u - C_d}{S_u - S_d}\\] Portföy risksiz → bugünkü değeri \\((C_u - hS_u)e^{-rT}\\) = \\(C - hS\\) → \\(C = hS + e^{-rT}(C_u - hS_u)\\). "
       "\\[p = \\frac{e^{rT} - d}{u - d}, \\qquad C = e^{-rT}\\left[pC_u + (1 - p)C_d\\right]\\] p olasılığa benzer ama sadece hareket büyüklüklerine bağlı; gerçek yukarı olasılığı ve dayanağın gerçek getirisi <b>önemsiz</b>, çünkü drift opsiyonu ve hisseyi eşit etkiler ve hedge edilir.",
       "Long call/short h shares: up \\(C_u - hS_u\\), down \\(C_d - hS_d\\). Equate: \\[h = \\frac{C_u - C_d}{S_u - S_d}\\] Riskless → present value \\((C_u - hS_u)e^{-rT}\\) = \\(C - hS\\) → \\(C = hS + e^{-rT}(C_u - hS_u)\\). "
       "\\[p = \\frac{e^{rT} - d}{u - d}, \\qquad C = e^{-rT}\\left[pC_u + (1 - p)C_d\\right]\\] p looks like a probability but depends only on the move sizes; the true up probability and the underlying's true return are <b>irrelevant</b>, since drift affects option and stock equally and is hedged away."),
      ex=("Kitapta 4.11 '\\(C = hS - e^{-rT}(\\ldots)\\)' ve 4.13 '\\(pC_u - (1 - p)C_d\\)' diye eksiyle yazılmış; doğrusu artı (yukarıdaki gibi).",
          "The book writes 4.11 as '\\(C = hS - e^{-rT}(\\ldots)\\)' and 4.13 as '\\(pC_u - (1 - p)C_d\\)' with minus signs; both should be plus (as above)."),
      d={"tr": {"intu": "Opsiyon = h hisse + biraz tahvil; replike eden portföyün maliyeti opsiyonun fiyatıdır.",
                "simple": "h = ΔC/ΔS; C = iskontolu risk-nötr ortalama.",
                "sym": [["u, d", "yukarı/aşağı çarpanları"], ["C_u, C_d", "yukarı/aşağı durumlarda call değeri"], ["p", "risk-nötr olasılık"], ["h", "hedge oranı = delta"]],
                "steps": ["\\(h\\)'yi iki durumu eşitleyerek bul.", "Risksiz portföy \\(r\\) ile büyür.", "\\(C - hS = e^{-rT}(C_u - hS_u)\\).", "Düzenle → \\(C = e^{-rT}[pC_u + (1 - p)C_d]\\)."],
                "use": "Ağaçta fiyatlamanın her düğümünde uygulanan tek formül.",
                "hook": "'h = ΔC/ΔS, p = (e^{rT} − d)/(u − d).'"},
         "en": {"intu": "Option = h shares + some bonds; the replicating portfolio's cost is the option price.",
                "simple": "h = ΔC/ΔS; C = discounted risk-neutral average.",
                "sym": [["u, d", "up/down factors"], ["C_u, C_d", "call value in up/down states"], ["p", "risk-neutral probability"], ["h", "hedge ratio = delta"]],
                "steps": ["Find \\(h\\) by equating the two states.", "The riskless portfolio grows at \\(r\\).", "\\(C - hS = e^{-rT}(C_u - hS_u)\\).", "Rearrange → \\(C = e^{-rT}[pC_u + (1 - p)C_d]\\)."],
                "use": "The one formula applied at every node of a tree.",
                "hook": "'h = ΔC/ΔS, p = (e^{rT} − d)/(u − d).'"}}),
    C("sot-04-013", "zorlayici", "51",
      ("p'yi gerçekten yukarı olasılığı sayarsak hissenin beklenen değeri ne olur? Risk-nötr değerleme nedir ve neye dikkat etmek gerekir?",
       "If we treat p as the true up probability, what is the stock's expected value? What is risk-neutral valuation and what must we be careful about?"),
      ("\\(pS_u + (1 - p)S_d = Se^{rT}\\): p'yi olasılık saymak hissenin <b>risksiz faizle büyüdüğünü</b> varsaymakla aynı. Risk-nötr değerleme: hedge'li bir portföy kurduğumuzda dayanağın risksiz faizle büyüdüğünü <b>her zaman varsayabiliriz</b>. "
       "Faydalı bir hile, çünkü hisse getirileri ölçmesi çok zor ve tahmini neredeyse imkânsız. Ama tüm cevaplar <b>risk-nötr dünyada</b> doğru ve gerçek dünyada geçerli olmayabilir; özellikle sonuçlara olasılık yorumu yüklerken önemli.",
       "\\(pS_u + (1 - p)S_d = Se^{rT}\\): treating p as a probability is equivalent to assuming the stock <b>grows at the risk-free rate</b>. Risk-neutral valuation: with a hedged portfolio we can <b>always assume</b> the underlying grows at the risk-free rate. "
       "A useful trick, since stock returns are very hard to measure and nearly impossible to predict. But all answers are true in the <b>risk-neutral world</b> and may not apply in the real world; this matters especially when attaching probabilistic interpretations."),
      ex=("Kitapta 4.14 '\\(pS_u - (1 - p)S_d\\)' diye eksiyle yazılmış; doğrusu artı.",
          "The book writes 4.14 as '\\(pS_u - (1 - p)S_d\\)' with a minus; it should be plus."),
      d={"tr": {"intu": "Risk-nötr olasılıklar fiyatlama için bir hesap makinesi, piyasanın tahmini değil.",
                "simple": "Risk-nötr: herkes risksiz faiz kazanıyormuş gibi hesapla, sonra iskonto et.",
                "use": "Opsiyon fiyatından 'piyasa %X olasılık veriyor' türü çıkarımların sınırını bilmek için.",
                "hook": "'Risk-nötr olasılık bir hesap aracıdır, kehanet değil.'"},
         "en": {"intu": "Risk-neutral probabilities are a pricing calculator, not the market's forecast.",
                "simple": "Risk-neutral: compute as if everything earns the risk-free rate, then discount.",
                "use": "To know the limits of 'the market prices an X% chance' claims drawn from option prices.",
                "hook": "'Risk-neutral probability is a tool, not a prophecy.'"}}),
    C("sot-04-014", "formul", "52",
      ("Çok adımlı ağaçta u ve d volatiliteye nasıl bağlanır? Bu seçim neden 'temel' değildir?",
       "In a multi-step tree, how are u and d tied to volatility? Why is this choice not 'fundamental'?"),
      ("Risk-nötrlükte ortalama r alınabilir; sadece ikinci moment (varyans) eşlenir: \\(\\text{var}(r) = E(r^2) - (E(r))^2 = pu^2 + (1 - p)d^2 - (pu + (1 - p)d)^2\\). Bunu \\(\\sigma^2 T\\)'ye eşitleyip p'yi koyunca "
       "\\(\\sigma^2 T = e^{rT}(u + d) - ud - e^{2rT}\\); T'de birinci mertebeden çözüm: \\[u = e^{\\sigma\\sqrt{t}}, \\qquad d = e^{-\\sigma\\sqrt{t}}\\] "
       "Seçilecek üç parametre (u, d, p) ama eşlenecek iki moment var → sonsuz seçim mümkün. Bu seçim u ve d'ye göre <b>simetrik</b> olduğu için 'hoş', ama sayısal çözümde ne temel ne en iyi seçim. Daha yüksek momentler şimdilik yok sayılır.",
       "Under risk neutrality the mean can be r; only the second moment (variance) is matched: \\(\\text{var}(r) = E(r^2) - (E(r))^2 = pu^2 + (1 - p)d^2 - (pu + (1 - p)d)^2\\). Setting it to \\(\\sigma^2 T\\) and substituting p gives "
       "\\(\\sigma^2 T = e^{rT}(u + d) - ud - e^{2rT}\\); to first order in T: \\[u = e^{\\sigma\\sqrt{t}}, \\qquad d = e^{-\\sigma\\sqrt{t}}\\] "
       "Three parameters (u, d, p) but two moments → infinitely many choices. This one is 'nice' because it is <b>symmetric</b> in u and d, but it is neither fundamental nor the best for numerical work. Higher moments are ignored for now."),
      {"tr": {"intu": "Ağaç, dağılımın sadece ortalamasını ve genişliğini taklit eder; şeklinin geri kalanı dışarıda.",
              "simple": "\\(u = e^{\\sigma\\sqrt{\\Delta t}}\\), \\(d = 1/u\\).",
              "sym": [["\\sigma", "yıllık volatilite"], ["t", "adım uzunluğu (yıl)"], ["u, d", "yukarı/aşağı çarpanları"]],
              "use": "Bir ağaç kurarken parametreleri volatiliteden üretmek için (Cox-Ross-Rubinstein seçimi).",
              "hook": "'u = e^{σ√Δt}, d = 1/u.'"},
       "en": {"intu": "The tree mimics only the mean and width of the distribution; the rest of its shape is left out.",
              "simple": "\\(u = e^{\\sigma\\sqrt{\\Delta t}}\\), \\(d = 1/u\\).",
              "sym": [["\\sigma", "annual volatility"], ["t", "step length (years)"], ["u, d", "up/down factors"]],
              "use": "To generate tree parameters from volatility (the Cox-Ross-Rubinstein choice).",
              "hook": "'u = e^{σ√Δt}, d = 1/u.'"}}),
    C("sot-04-015", "varyasyon", "52–55 (Şekil 4.2–4.4)",
      ("Üç adımlı ağaç: S = 100, T = 1 yıl (adım 1/3), σ = 0,3, r = 0,05, ATM Avrupa call (X = 100). u, d, p ve call değeri nedir? En üst düğümdeki hesap nasıl?",
       "Three-step tree: S = 100, T = 1 year (step 1/3), σ = 0.3, r = 0.05, ATM European call (X = 100). What are u, d, p and the call value? What is the calculation at the top node?"),
      ("\\(u = e^{0{,}3\\sqrt{1/3}} = 1{,}19\\), \\(d = e^{-0{,}3\\sqrt{1/3}} = 0{,}84\\), \\(p = 0{,}505\\). Son düğümler: 168,13; 118,91; 84,10; 59,48 → call içsel değerleri 68,133; 18,911; 0; 0. "
       "En üst düğüm (S = 141,14): \\(e^{-0{,}05/3}[0{,}505 \\times 68{,}133 + 0{,}495 \\times 18{,}911] = 43{,}05\\). Geriye doğru devam → <b>C = 15,165</b>. Ağaç sadece olası seviyeleri gösterir, düğümlere ulaşma olasılıklarını değil.",
       "\\(u = e^{0.3\\sqrt{1/3}} = 1.19\\), \\(d = e^{-0.3\\sqrt{1/3}} = 0.84\\), \\(p = 0.505\\). Terminal nodes: 168.13; 118.91; 84.10; 59.48 → call intrinsic values 68.133; 18.911; 0; 0. "
       "Top node (S = 141.14): \\(e^{-0.05/3}[0.505 \\times 68.133 + 0.495 \\times 18.911] = 43.05\\). Continue backward → <b>C = 15.165</b>. The tree shows only possible levels, not the probabilities of reaching them."),
      ex=("Python kontrolü: ağaç değeri 15,165 (kitapla aynı); aynı girdilerle BSM kapalı formu 14,23. Üç adım kaba bir yaklaşık; adım sayısı arttıkça ağaç BSM'ye yakınsar.",
          "Python check: tree value 15.165 (matches the book); BSM closed form with the same inputs is 14.23. Three steps is coarse; the tree converges to BSM as steps increase."),
      d={"tr": {"intu": "Sağdan sola yürü: her düğümde iki çocuğun risk-nötr ortalamasını al ve bir adım iskonto et.",
                "simple": "Uçlarda içsel değer, geriye doğru iskontolu ortalama.",
                "steps": ["Fiyat ağacını u ve d ile kur.", "Uçlarda \\(\\max(S - X, 0)\\).", "Her düğüm: \\(e^{-r\\Delta t}[pC_{up} + (1 - p)C_{down}]\\).", "Köke kadar → 15,165."],
                "use": "Ağaç mantığını elle bir kez yapıp her türlü payoff'a genelleyebilmek için.",
                "hook": "'Uçta içsel, geriye ortalama.'"},
         "en": {"intu": "Walk right to left: at each node take the risk-neutral average of the two children and discount one step.",
                "simple": "Intrinsic at the ends, discounted averages backward.",
                "steps": ["Build the price tree with u and d.", "At the ends \\(\\max(S - X, 0)\\).", "Each node: \\(e^{-r\\Delta t}[pC_{up} + (1 - p)C_{down}]\\).", "Back to the root → 15.165."],
                "use": "To do the tree once by hand and then generalize to any payoff.",
                "hook": "'Intrinsic at the end, averages backward.'"}}),
    C("sot-04-016", "atom", "54–55",
      ("Binom ağacında put, başka payoff'lar ve Amerikan kullanım nasıl eklenir? Ağaç BSM'ye ne zaman yakınsar?",
       "In a binomial tree, how are puts, other payoffs and American exercise added? When does the tree converge to BSM?"),
      ("Put: son düğümde \\(P = \\max(X - S, 0)\\); başka payoff'lar da benzer kolaylıkla. Amerikan: her düğümde opsiyonun en az içsel değer ettiğini kontrol et: "
       "\\[C = \\max\\left(e^{-rt}[pC_{up} + (1 - p)C_{down}],\\; S - X\\right)\\] Diferansiyel denklem yöntemlerinde yola bağlılık çok zor; ağaçta kolay. Zorluk asıl fiyat ağacını kurmakta. "
       "Sonsuz adım limitinde ağaç <b>BSM sonucuna yakınsar</b> (çok çekilişte binom dağılım normale benzer). Yakınsama genelde Avrupa opsiyonlarla test edilir çünkü onların BSM kapalı formu bilinir.",
       "Puts: terminal \\(P = \\max(X - S, 0)\\); other payoffs similarly easy. American: at every node check the option is worth at least intrinsic: "
       "\\[C = \\max\\left(e^{-rt}[pC_{up} + (1 - p)C_{down}],\\; S - X\\right)\\] Path dependency is very hard in differential-equation methods but easy in trees. The difficulty lies in building the price tree. "
       "In the limit of infinite steps the tree <b>converges to BSM</b> (with many draws a binomial looks normal). Convergence is usually tested on European options because their BSM closed form is known."),
      {"tr": {"intu": "Amerikan opsiyonda her düğümde 'şimdi kullansam mı, beklesem mi?' sorusu sorulur; ağaç bunu doğal olarak yapar.",
              "simple": "Amerikan = her düğümde max(beklemenin değeri, kullanmanın değeri).",
              "use": "Erken kullanım içeren VİOP dışı (Amerikan) opsiyonları ya da gömülü opsiyonları fiyatlamak için.",
              "hook": "'Her düğümde: bekle ya da kullan.'"},
       "en": {"intu": "With an American option each node asks 'exercise now or wait?'; the tree does this naturally.",
              "simple": "American = at each node max(value of waiting, value of exercising).",
              "use": "To price American or embedded options with early exercise.",
              "hook": "'At every node: wait or exercise.'"}}),
    C("sot-04-017", "atom", "55–56",
      ("Binom yöntemi zaten varken BSM'yi neden türetiriz?", "Why derive BSM when we already have the binomial method?"),
      ("Ağaç basit, oldukça sezgisel ve pratik sayısal algoritma temeli; BSM bunu daha az iyi yapar (denklemi türetmek işin yarısı, sonra çözmek gerekir). Ama BSM yaklaşımı <b>greek'lerin anlamlarını ve aralarındaki ilişkileri</b> çok daha net gösterir. "
       "Modeller dil gibidir: her şey her dilde söylenebilir ama bazı şeyler bazı dillerde çok daha kolay söylenir. Hedefimiz her zaman yanlış fiyatlanmış opsiyonları bulup kâr etmek.",
       "The tree is simple, fairly intuitive and a practical numerical basis; BSM does that less well (deriving the equation is half the job, then you must solve it). But BSM shows <b>the meanings and interrelationships of the greeks</b> far more clearly. "
       "Models are languages: anything can be said in any language, but some things are far easier in some. Our goal is always to identify and profit from mispriced options."),
      {"tr": {"intu": "Ağaç hesaplar, BSM açıklar.",
              "simple": "Binom: hesap aracı. BSM: greek'lerin dili.",
              "use": "Hangi aracı ne için kullanacağını seçmek için.",
              "hook": "'Ağaç sayar, BSM konuşur.'"},
       "en": {"intu": "The tree computes; BSM explains.",
              "simple": "Binomial: a calculator. BSM: the language of the greeks.",
              "use": "To choose which tool to use for what.",
              "hook": "'Trees count, BSM talks.'"}}),
    C("sot-04-018", "formul", "56–58",
      ("Delta-hedge'li portföyden (\\(C - \\Delta S_t\\)) başlayarak BSM denklemini trader yoluyla türet. Kâr ifadesinin üç bileşeni nedir?",
       "Starting from a delta-hedged portfolio (\\(C - \\Delta S_t\\)), derive the BSM equation the trader's way. What are the three components of the P/L expression?"),
      ("Bir adımda değişim: opsiyon \\(C(S_{t+1}) - C(S_t)\\), hedge \\(-\\Delta(S_{t+1} - S_t)\\), finansman \\(-r(C - \\Delta S_t)\\) (opsiyonu borçla aldık, açığa satıştan \\(r\\Delta S_t\\) kazanırız). "
       "Opsiyon değişimini fiyatta ikinci mertebeden Taylor ile, zamanda birinci mertebeden (θ) açınca delta terimleri birbirini götürür: \\[\\tfrac{1}{2}(S_{t+1} - S_t)^2\\,\\Gamma + \\theta - r(C - \\Delta S_t)\\] "
       "Bileşenler: (1) <b>gamma</b> etkisi: getiri fiyat değişiminin karesinin yarısıyla orantılı; (2) <b>theta</b>: zaman geçtikçe opsiyon sahibi kaybeder; (3) <b>finansman</b>: hedge'li long opsiyon borç vermeye denktir.",
       "Over one step: option \\(C(S_{t+1}) - C(S_t)\\), hedge \\(-\\Delta(S_{t+1} - S_t)\\), financing \\(-r(C - \\Delta S_t)\\) (we borrowed for the option and earn \\(r\\Delta S_t\\) on the short sale). "
       "Expanding the option change to second order in price (Taylor) and first order in time (θ), the delta terms cancel: \\[\\tfrac{1}{2}(S_{t+1} - S_t)^2\\,\\Gamma + \\theta - r(C - \\Delta S_t)\\] "
       "Components: (1) <b>gamma</b>: return proportional to half the squared price change; (2) <b>theta</b>: the holder loses as time passes; (3) <b>financing</b>: a hedged long option is equivalent to lending."),
      {"tr": {"intu": "Delta'yı hedge edince geriye 'hareketin karesinden kazanç' ile 'zamanın faturası' kalır.",
              "simple": "Hedge'li opsiyon K/Z = ½Γ(ΔS)² + θ − finansman.",
              "sym": [["\\Delta", "hedge için açığa satılan hisse (∂C/∂S)"], ["\\Gamma", "∂²C/∂S²"], ["\\theta", "zamanla değer kaybı"], ["r(C - \\Delta S)", "net finansman maliyeti"]],
              "steps": ["\\(dC \\approx \\Delta\\,dS + \\tfrac12\\Gamma\\,dS^2 + \\theta\\,dt\\).", "Hedge: \\(-\\Delta\\,dS\\) → delta terimi gider.", "Finansman: \\(-r(C - \\Delta S)\\,dt\\).", "Toplam: \\(\\tfrac12\\Gamma\\,dS^2 + \\theta\\,dt - r(C - \\Delta S)\\,dt\\)."],
              "use": "Bir opsiyon pozisyonunun günlük K/Z'sini gamma, theta ve finansmana ayırmak (P/L attribution) için.",
              "hook": "'Kare kazanır, zaman faturalar.'"},
       "en": {"intu": "Once delta is hedged, what remains is 'profit from the square of the move' and 'the bill for time'.",
              "simple": "Hedged option P/L = ½Γ(ΔS)² + θ − financing.",
              "sym": [["\\Delta", "shares shorted to hedge (∂C/∂S)"], ["\\Gamma", "∂²C/∂S²"], ["\\theta", "time decay"], ["r(C - \\Delta S)", "net financing cost"]],
              "steps": ["\\(dC \\approx \\Delta\\,dS + \\tfrac12\\Gamma\\,dS^2 + \\theta\\,dt\\).", "Hedge: \\(-\\Delta\\,dS\\) → the delta term cancels.", "Financing: \\(-r(C - \\Delta S)\\,dt\\).", "Total: \\(\\tfrac12\\Gamma\\,dS^2 + \\theta\\,dt - r(C - \\Delta S)\\,dt\\)."],
              "use": "To split an option position's daily P/L into gamma, theta and financing (P/L attribution).",
              "hook": "'The square earns; time sends the bill.'"}}),
    C("sot-04-019", "zorlayici", "57",
      ("Türetmede fiyata göre neden ikinci, zamana göre neden birinci türev alınır? 'Opsiyon satıp sonra ucuzlayınca geri alırım' fikri neden kötü bir trading kararıdır?",
       "Why does the derivation take second derivatives in price but only first in time? Why is 'sell options now and buy them back later when cheaper' a bad trading idea?"),
      ("Fiyat hareketleri <b>risk</b> kaynağıdır, rastgeledir (burada öyle varsayılır); zamanın etkisi bir <b>maliyettir</b>, öngörülebilirdir. Opsiyonları sırf 'sonra daha ucuz olacak' diye satmak en kötü kararlardan biri: "
       "zamanın geçtiğini fark eden tek kişi sen değilsin. Trading kararında hem <b>haklı</b> hem <b>farklı</b> olmalısın; piyasanın geri kalanı zamanın geçtiğini çok iyi biliyor. <b>Edge'in nerede?</b> "
       "(Fiyat değişimi ile theta arasındaki ilişki bu karışıklığı çözer; sonra ele alınır.)",
       "Price moves are a source of <b>risk</b>, random (as assumed here); time is a <b>cost</b>, predictable. Selling options just because 'they will be cheaper later' is one of the worst decisions: "
       "you are not the only one who realizes time passes. In a trading decision you must be <b>right</b> and also <b>different</b>; the rest of the market knows time passes. <b>Where is your edge?</b> "
       "(The relationship between price changes and theta resolves this confusion; revisited later.)"),
      {"tr": {"intu": "Herkesin bildiği şey fiyatın içindedir; theta, gamma için ödenen bedeldir.",
              "simple": "Theta bedava para değil; gamma kaybının karşılığı.",
              "use": "Opsiyon satma stratejilerini 'theta topluyorum' diye değil, 'implied > gerçekleşen vol' görüşüyle gerekçelendirmek için.",
              "hook": "'Haklı ol ve farklı ol.'"},
       "en": {"intu": "What everyone knows is in the price; theta is the price paid for gamma.",
              "simple": "Theta isn't free money; it pays for gamma losses.",
              "use": "To justify option selling by 'implied > realized vol', not by 'I collect theta'.",
              "hook": "'Be right and be different.'"}}),
    C("sot-04-020", "formul", "57–58",
      ("Ortalamada \\((S_{t+1} - S_t)^2 \\approx \\sigma^2 S^2\\) kullanarak BSM denklemini yaz. Neden sıfıra eşitlenir?",
       "Using \\((S_{t+1} - S_t)^2 \\approx \\sigma^2 S^2\\) on average, write the BSM equation. Why is it set to zero?"),
      ("Kâr ifadesi \\(\\tfrac12\\sigma^2S^2\\Gamma + \\theta - r(C - \\Delta S_t)\\) olur. Pozisyon risksiz ve borçla finanse edildiği için <b>anormal kâr getirmemeli</b> → sıfıra eşitle: "
       "\\[\\tfrac{1}{2}\\sigma^2 S^2\\,\\Gamma + \\theta - r(C - \\Delta S_t) = 0\\] Bu ünlü <b>Black-Scholes-Merton diferansiyel denklemi</b>. Uygun son koşullarla Avrupa ve Amerikan, call ve put ve birçok egzotik için geçerli; "
       "herhangi bir standart KDD yöntemiyle çözülebilir.",
       "The P/L becomes \\(\\tfrac12\\sigma^2S^2\\Gamma + \\theta - r(C - \\Delta S_t)\\). The position is riskless and financed with borrowed money, so it <b>should earn no abnormal profit</b> → set to zero: "
       "\\[\\tfrac{1}{2}\\sigma^2 S^2\\,\\Gamma + \\theta - r(C - \\Delta S_t) = 0\\] This is the famous <b>Black-Scholes-Merton differential equation</b>. With appropriate final conditions it holds for European and American, calls and puts and many exotics, "
       "and can be solved with any standard PDE method."),
      {"tr": {"intu": "Hedge'li opsiyonda gamma'dan beklenen kazanç, theta ve finansman maliyetini tam karşılamalı; fazlası arbitraj olurdu.",
              "simple": "Gamma kazancı + theta + finansman = 0.",
              "sym": [["\\sigma", "dayanak getirisinin standart sapması (volatilite)"], ["\\tfrac12\\sigma^2S^2\\Gamma", "beklenen gamma kazancı"]],
              "steps": ["Kâr: \\(\\tfrac12\\Gamma(\\Delta S)^2 + \\theta - r(C - \\Delta S)\\).", "\\((\\Delta S)^2 \\to \\sigma^2S^2\\).", "Risksiz + borçlu → beklenen kâr 0.", "Standart form: \\(\\theta + \\tfrac12\\sigma^2S^2\\Gamma + rS\\Delta - rC = 0\\)."],
              "use": "Breakeven volatilitesini ve theta-gamma takasını anlamak için temel denklem.",
              "hook": "'½σ²S²Γ + θ = r(C − ΔS).'"},
       "en": {"intu": "In a hedged option the expected gamma gain must exactly cover theta and financing; any excess would be arbitrage.",
              "simple": "Gamma gain + theta + financing = 0.",
              "sym": [["\\sigma", "std. dev. of the underlying's returns (volatility)"], ["\\tfrac12\\sigma^2S^2\\Gamma", "expected gamma gain"]],
              "steps": ["P/L: \\(\\tfrac12\\Gamma(\\Delta S)^2 + \\theta - r(C - \\Delta S)\\).", "\\((\\Delta S)^2 \\to \\sigma^2S^2\\).", "Riskless + borrowed → expected P/L 0.", "Standard form: \\(\\theta + \\tfrac12\\sigma^2S^2\\Gamma + rS\\Delta - rC = 0\\)."],
              "use": "The core equation for breakeven volatility and the theta-gamma trade-off.",
              "hook": "'½σ²S²Γ + θ = r(C − ΔS).'"}}),
    C("sot-04-021", "zorlayici", "58",
      ("BSM türetmesinin gizli üç varsayımı nedir? Hangi şey hakkında hiçbir varsayım yapılmadı ve bu neden dikkat çekici?",
       "What three assumptions does the informal BSM derivation hide? What was not assumed at all, and why is that remarkable?"),
      ("(1) <b>Trade edilebilir dayanak</b> var; açığa satılabilir ve her büyüklükte işlem maliyetsiz yapılabilir. (2) Açığa satış geliri, call alımını finanse ettiğimiz <b>aynı faizle</b> yatırılabilir ve bu faiz <b>sabit</b>. "
       "(3) Dayanak değişimleri <b>sürekli ve düzgün</b>. Varsayılmayan: dayanağın <b>drift'i (getirisi)</b>. Dayanak yükselince değerlenen bir aracın drift'e çok bağlı olacağı sanılır, ama drift doğru oranda hisseyle nötrlenir; "
       "hedge edilebildiği için opsiyon sahibi drift için <b>ödüllendirilmez</b>. Ama fiyat değişiminin <b>karesi</b> denklemde: hareketin büyüklüğü delta-hedge'li kâr için merkezi (varyans sonlu olduğu sürece).",
       "(1) A <b>tradable underlying</b> exists, shortable, tradable in any size without costs. (2) Short-sale proceeds can be invested at <b>the same rate</b> as we borrow to buy the call, and that rate is <b>constant</b>. "
       "(3) Underlying changes are <b>continuous and smooth</b>. Not assumed: the underlying's <b>drift (return)</b>. One might think an instrument that rises with the underlying depends heavily on drift, but drift is neutralized with the right amount of stock; "
       "since it can be hedged, the holder is <b>not compensated</b> for it. But the <b>square</b> of the price change is in the equation: the magnitude of moves is central to delta-hedged P/L (as long as variance is finite)."),
      {"tr": {"intu": "Yön satın alınamaz değil, hedge edilebilir; oynaklık hedge edilemez, o yüzden fiyatın kalbi o.",
              "simple": "Varsayımlar: trade edilebilir dayanak, tek sabit faiz, sürekli fiyat. Drift yok.",
              "use": "BSM fiyatının neden beklenen getiriye bağlı olmadığını bir müşteriye açıklamak için.",
              "hook": "'Yön hedge edilir, büyüklük edilmez.'"},
       "en": {"intu": "Direction can be hedged; movement can't, so movement is the heart of the price.",
              "simple": "Assumptions: tradable underlying, one constant rate, continuous prices. No drift.",
              "use": "To explain to a client why the BSM price doesn't depend on expected return.",
              "hook": "'Direction is hedged; magnitude isn't.'"}}),
    C("sot-04-022", "atom", "59",
      ("'Trade edilebilir dayanak' ve 'tek, sabit faiz' varsayımları pratikte ne kadar kısıtlayıcı?",
       "How restrictive in practice are the 'tradable underlying' and 'single, constant rate' assumptions?"),
      ("Trade edilebilir dayanak: hisse ve futures opsiyonları için kısıtlayıcı değil (reel opsiyonlarda genişletmeler var). Ama birçok dayanakta <b>likidite</b> sorun; 'trade edilebilir' net değil. Dinamik hedge için gereken büyüklükte likidite her zaman olmalı. "
       "Tek faiz: aslında 'bir faiz' yok, faizin alış-satış farkı var; geliri borçlandığın faizle yatıramazsın. Modellenebilir ama denklemler çözülemez hale gelir. Faizler sabit de değil (faiz vadelisi ve tahvil opsiyonları aktif). "
       "Genelde önemsiz: kısa vadeli opsiyonlarda faiz riski (<b>rho</b>) diğer risklere göre küçük ve faiz vadelileri ya da <b>box</b>larla hedge edilebilir.",
       "Tradable underlying: not restrictive for equity and futures options (extensions exist for real options). But on many underlyings <b>liquidity</b> is an issue; 'tradable' isn't clear-cut. Dynamic hedging needs liquidity in the necessary size at all times. "
       "Single rate: there is no such thing as 'an interest rate'; rates have a bid-ask spread and you can't invest proceeds at your borrowing rate. It can be modelled but the equations become intractable. Rates aren't constant either (rate futures and bond options are active). "
       "Usually it doesn't matter: for short-dated options rate risk (<b>rho</b>) is small next to other risks and can be hedged with rate futures or <b>boxes</b>."),
      {"tr": {"intu": "Modelin varsayımı bozulduğunda soru 'ne kadar para eder?': rho kısa vadede küçük, likidite büyük.",
              "simple": "Likidite önemli; faiz farkı ve faiz değişkenliği genelde ikincil.",
              "use": "Düşük likiditeli VİOP pay opsiyonlarında model fiyatına likidite primi eklemeyi düşünmek için.",
              "hook": "'Faiz küçük, likidite büyük.'"},
       "en": {"intu": "When an assumption breaks, ask 'how much money is it worth?': rho is small short-term, liquidity is big.",
              "simple": "Liquidity matters; rate spreads and rate volatility are usually secondary.",
              "use": "To consider a liquidity premium on model prices for illiquid single-stock options.",
              "hook": "'Rates small, liquidity big.'"}}),
    C("sot-04-023", "atom", "59–60",
      ("Temettü, borç alma ücreti ve depolama maliyeti BSM'ye nasıl eklenir? Kesikli temettü nasıl ele alınır?",
       "How are dividends, stock-borrow fees and storage costs added to BSM? How is a discrete dividend handled?"),
      ("4.27'de r hem call primi hem hedge değeri S ile ilişkilendirildi; ikinci terime başka bir oran bağlanabilir: temettü getirisi q → <b>r − q</b>; açığa satıcı geliri tam alamaz, hisse ödünç ücreti → <b>ek bir sentetik temettü getirisi q</b>; "
       "fiziki emtia depolama q* → <b>r + q*</b>. Kesikli temettü (tek hisse için daha mantıklı): dayanağı temettünün iskontolu değeri düşülmüş hali ile değiştir: \\[S \\to S - De^{-rt_d}\\] Denklemler karmaşıklaşır ama argümanın ruhu değişmez.",
       "In 4.27, r was attached to both the call premium and the hedge value S; another rate can go with the second term: dividend yield q → <b>r − q</b>; a short seller rarely gets full proceeds because of borrow fees → <b>an extra synthetic dividend yield q</b>; "
       "physical storage q* → <b>r + q*</b>. A discrete dividend (more sensible for a single stock): replace the underlying by itself minus the discounted dividend: \\[S \\to S - De^{-rt_d}\\] The equations get messier but the spirit is unchanged."),
      {"tr": {"intu": "Dayanağı tutmanın net taşıma maliyeti ne ise, hedge bacağına o oran uygulanır.",
              "simple": "Temettü: r − q; ödünç ücreti: ek q; depolama: r + q*.",
              "sym": [["q", "temettü getirisi ya da ödünç ücreti"], ["q^*", "depolama maliyeti oranı"], ["D, t_d", "kesikli temettü ve ödeme zamanı"]],
              "use": "Açığa satışı pahalı (hard-to-borrow) hisselerde put'ların neden pahalı göründüğünü açıklamak için.",
              "hook": "'Hedge bacağına net taşıma oranını koy.'"},
       "en": {"intu": "Whatever the net carry of holding the underlying is, that rate goes on the hedge leg.",
              "simple": "Dividends: r − q; borrow fee: extra q; storage: r + q*.",
              "sym": [["q", "dividend yield or borrow fee"], ["q^*", "storage cost rate"], ["D, t_d", "discrete dividend and its payment time"]],
              "use": "To explain why puts on hard-to-borrow stocks look expensive.",
              "hook": "'Put the net carry rate on the hedge leg.'"}}),
    C("sot-04-024", "atom", "60",
      ("Açığa satış ve sabit volatilite varsayımları ne kadar sorunlu?", "How problematic are the short-selling and constant-volatility assumptions?"),
      ("Açığa satış: dayanak futures ise sorun yok, hisse ise genelde daha zor; 2008 krizinde çok sayıda hissede açığa satış <b>yasaklandı</b>, bu replikasyon argümanını <b>tamamen bozar</b>. "
       "Sabit volatilite: ne zamanın ne fiyatın fonksiyonu; doğru değil ve zaten bu değişimleri <b>trade etmeye</b> çalışacağız. Volatilite değişimini modelleyen modeller var, ama kısıtı kabul edip BSM'yi yine kullanmayı seçeriz: model bir düşünme çerçevesi, gerçeğin doğru tasviri değil.",
       "Shorting: no problem when the underlying is a futures, often harder for stocks; in the 2008 crisis large numbers of stocks were <b>illegal to short</b>, which <b>completely breaks</b> the replication argument. "
       "Constant volatility: neither a function of time nor price; untrue, and we will actively try to <b>trade</b> these changes. Models with changing volatility exist, but we accept the limitation and use BSM anyway: the model is a framework for thinking, not an accurate depiction."),
      {"tr": {"intu": "Açığa satamıyorsan put'u hisseyle kopyalayamazsın; put'un fiyatı modelden kopar.",
              "simple": "Açığa satış yasağı → replikasyon çöker. Sabit vol yanlış ama kullanışlı.",
              "use": "Açığa satış kısıtı dönemlerinde put fiyatlarının ve parity ilişkisinin bozulmasını beklemek için.",
              "hook": "'Açığa satamıyorsan replike edemezsin.'"},
       "en": {"intu": "If you can't short, you can't replicate a put with stock; the put's price breaks from the model.",
              "simple": "Short-sale ban → replication collapses. Constant vol is wrong but useful.",
              "use": "To expect put prices and parity to break during short-sale restrictions.",
              "hook": "'Can't short, can't replicate.'"}}),
    C("sot-04-025", "zorlayici", "60–61",
      ("Getiri dağılımına dair varsayımlar (sürekli fiyat, normal getiri, sonlu varyans) neden BSM'nin en büyük zaafı sayılır? Atlamalara nasıl karşı konur?",
       "Why are the return-distribution assumptions (continuous prices, normal returns, finite variance) called BSM's biggest failing? How are jumps dealt with?"),
      ("Fiyatlar sürekli değil; bazen devasa <b>atlamalar</b> olur (bir biyoteknoloji hissesinin bir günde %70–80 sıçraması sıradan). Atlamalı modeller var ama asıl mesele: atlamalar <b>hedge edilemez</b>, replikasyon tamamen çöker; "
       "bu risk <b>başka opsiyonlarla</b> hedge edilmeli: <b>yarı-statik (semistatic) hedge</b>. Ayrıca dağılımı sadece volatilitenin belirlediği varsayılır (ortalama hedge edilir, yüksek momentler yok sayılır) = normal getiri/lognormal fiyat; yanlış ve "
       "çoğu zaman BSM'nin en büyük zaafı. Kısmen her opsiyon için farklı <b>implied volatilite</b> ile telafi edilir (Bölüm 8). Türetme için getiri varyansı sonlu olmalı; bazı makul dağılımlarda (Cauchy'nin hiç momenti yok) değil (Ek A).",
       "Prices aren't continuous; sometimes there are vast <b>jumps</b> (a biotech jumping 70–80% in a day is not uncommon). Jump models exist, but the point is jumps <b>cannot be hedged</b> and replication fails utterly; "
       "the risk must be hedged with <b>other options</b>: <b>semistatic hedging</b>. Also volatility alone is assumed to specify the distribution (the mean is hedged, higher moments ignored) = normal returns/lognormal prices; this is incorrect and "
       "often cited as BSM's biggest failing. Partly compensated by a different <b>implied volatility</b> for each option (Ch. 8). The derivation needs finite return variance; some sensible-looking distributions lack it (the Cauchy has no moments at all) (App. A)."),
      {"tr": {"intu": "Delta hedge küçük adımlarla yürür; uçurum (atlama) gelince adım atamazsın, sadece önceden alınmış opsiyon seni korur.",
              "simple": "Atlama → hedge edilemez → opsiyonla hedge. Normal dağılım yanlış → smile.",
              "use": "Bilanço/haber günlerinde delta hedge'e güvenmeyip opsiyonla koruma almak için.",
              "hook": "'Atlamayı hisse değil, opsiyon hedge eder.'"},
       "en": {"intu": "Delta hedging walks in small steps; at a cliff (a jump) you can't step, only a pre-bought option protects you.",
              "simple": "Jumps → unhedgeable → hedge with options. Normality wrong → smile.",
              "use": "To protect with options rather than rely on delta hedging around earnings/news.",
              "hook": "'Jumps are hedged with options, not stock.'"}}),
    C("sot-04-026", "zorlayici", "61",
      ("BSM tutarsızlıklarına rağmen neden opsiyon değerlemesinde yeterli, ama risk yönetiminde felaket? MSFT 30 ve 35 call örneği neyi gösterir?",
       "Despite its inconsistencies, why is BSM good enough for valuation but disastrous for risk management? What does the MSFT 30 and 35 call example show?"),
      ("Pratikte popülasyonla değil <b>örneklemle</b> çalışırız ve her örneklemin varyansı tanımlıdır: eldeki veriden opsiyon değeri tahmin etmek için yeterli; iki opsiyonun <b>göreli değeri</b> için kesinlikle yeterli. "
       "1 aylık MSFT 35 call tahminimizde hatalar olabilir, ama aynı hatalar 30 call'u da benzer etkiler → <b>spread değeri çok daha sağlam</b>. Ama bu tahmin türünü risk yönetiminde kullanmak felaket: "
       "<b>uç hareketlerin olasılıkları hakkında konuşacak kadar dağılımı bildiğini asla düşünme</b>. Tutarsız, ama kabullenmek gerek.",
       "In practice we deal with <b>samples</b>, not populations, and every sample has a defined variance: good enough to estimate an option's value from our data, and certainly good enough for the <b>relative value</b> of two options. "
       "Our estimate of the one-month MSFT 35 call may be off, but the same errors affect the 30 call similarly → <b>the spread value is much more robust</b>. But using this kind of estimate for risk management is disastrous: "
       "<b>never think you know the distribution well enough to state probabilities of extreme moves</b>. Inconsistent, but you must get over it."),
      {"tr": {"intu": "Ortak hatalar spread'de birbirini götürür; kuyruk riskinde ise tek başına kalır.",
              "simple": "BSM: göreli değerde iyi, kuyruk riskinde kötü.",
              "use": "Model fiyatlarını göreli değer için kullanıp, limitleri model dışı stres senaryolarıyla koymak için.",
              "hook": "'Spread'e güven, kuyruğa güvenme.'"},
       "en": {"intu": "Common errors cancel in a spread; in tail risk they stand alone.",
              "simple": "BSM: good for relative value, bad for tail risk.",
              "use": "To use model prices for relative value but set limits with model-free stress scenarios.",
              "hook": "'Trust the spread, not the tail.'"}}),
    C("sot-04-027", "zorlayici", "61",
      ("Bölüm 4'ü altı maddede özetle.", "Summarize Chapter 4 in six points."),
      ("(1) Model dünyayı sadeleştiren bir çerçevedir; bazı şeyleri dışarıda bırakmak içindir. (2) Modelin varsayımları her zaman akılda tutulmalı. (3) Opsiyon fiyatlama modelleri dayanağın <b>yön riskinin hedge edilebileceği</b> fikrine dayanır. "
       "(4) Dayanak hareketlerinin <b>büyüklüğü hedge edilemez</b> ve opsiyon trader'ı için en önemlisidir. (5) Modeller en çok <b>göreli fiyat farklarını</b> bulmada etkilidir. (6) En az etkili oldukları alan <b>risk yönetimi</b>.",
       "(1) A model is a framework for simplifying the world; it is meant to leave things out. (2) The model's assumptions must be remembered at all times. (3) Option pricing models rest on the idea that the underlying's <b>directional risk can be hedged</b>. "
       "(4) The <b>magnitude</b> of underlying moves <b>cannot be hedged</b> and matters most to an option trader. (5) Models are most effective at identifying <b>relative price discrepancies</b>. (6) They are least effective as <b>risk-management</b> tools."),
      {"tr": {"intu": "Yönü hedge et, büyüklüğü trade et, göreli değerde modele güven, riskte güvenme.",
              "simple": "Harita, varsayım, yön hedge'i, büyüklük, göreli değer, risk yönetimi değil.",
              "use": "Bölümü tek cümleye indirmek için.",
              "hook": "'Yön hedge, büyüklük trade, model göreli.'"},
       "en": {"intu": "Hedge direction, trade magnitude, trust the model for relative value, not for risk.",
              "simple": "Map, assumptions, directional hedge, magnitude, relative value, not risk management.",
              "use": "To compress the chapter into one sentence.",
              "hook": "'Hedge direction, trade magnitude, model relative.'"}}),
    C("sot-04-028", "uygulama", "41–61",
      ("Haftalık uygulama: Bir VİOP pay opsiyonu için (dayanak, strike, vade ve bugünkü TL faizi resmi kaynaktan) üç adımlı binom ağacını elle (ya da tabloda) kur ve BSM ile karşılaştır. "
       "Sonra adım sayısını 50'ye çıkar. Açığa satış ve ödünç maliyetinin (q) put fiyatını nasıl değiştirdiğini r − q ile dene.",
       "Weekly exercise: for a VİOP single-stock option (underlying, strike, expiry and today's TRY rate from official sources) build a three-step binomial tree by hand (or in a sheet) and compare with BSM. "
       "Then raise the steps to 50. Try how short-sale/borrow cost (q) changes the put price via r − q."),
      ("Açık uçlu. Not et: girdiler ve kaynakları (tarihli), 3 adımlı ve 50 adımlı ağaç değerleri, BSM değeri, piyasa fiyatı. Sorular: Ağaç ne kadar hızlı yakınsıyor? Piyasa fiyatı hangi implied volatiliteye karşılık geliyor? "
       "Hisse ödünç alma maliyeti yüksekse put ve call implied vol'leri arasında ne fark görürsün?",
       "Open-ended. Note: inputs and sources (dated), 3-step and 50-step tree values, BSM value, market price. Questions: how fast does the tree converge? What implied volatility does the market price imply? "
       "If stock borrow is expensive, what gap do you see between put and call implied vols?"),
      {"tr": {"intu": "Ağacı bir kez elle kurmak, modelin ne yaptığını sonsuza kadar netleştirir.",
              "simple": "Elle 3 adım, sonra 50 adım, sonra BSM.",
              "use": "Model sezgisini kendi piyasanın sayılarıyla oturtmak için.",
              "hook": "'Bir kez elle, sonsuza kadar sezgi.'"},
       "en": {"intu": "Building the tree by hand once makes clear forever what the model does.",
              "simple": "3 steps by hand, then 50, then BSM.",
              "use": "To ground model intuition in your own market's numbers.",
              "hook": "'Once by hand, intuition forever.'"}}),
]
