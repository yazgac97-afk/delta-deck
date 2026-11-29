CHAPTER = {"no": 8, "pages": "137–151",
           "title": {"tr": "Implied volatilite: eğri, yüzey ve dinamikler", "en": "Implied volatility: curve, surface and dynamics"}}

def C(id, t, src, q, a, d, ex=None, img=None):
    out = dict(id=id, t=t, src=src, q=q, a=a, d=d)
    if ex: out["ex"] = ex
    if img: out["img"] = img
    return out

def dd(tr, en):
    return {"tr": tr, "en": en}

DIAGRAMS = {
    "skew": ("payoff", {"title": "Typical implied vol curves (illustrative shapes)", "xlabel": "Strike", "ylabel": "Implied vol", "hline0": False,
        "lines": [([70, 80, 90, 100, 110, 120, 130], [0.42, 0.36, 0.31, 0.27, 0.245, 0.235, 0.235], "index: skew"),
                  ([70, 80, 90, 100, 110, 120, 130], [0.40, 0.34, 0.30, 0.285, 0.29, 0.305, 0.325], "stock: smile", "dashed")]}),
}

CARDS = [
    C("sot-08-001", "atom", "137",
      ("Gerçekleşen ve implied volatilite nedir? Beyzbol bahsi benzetmesi ikisinin ilişkisini nasıl açıklar?",
       "What are realized and implied volatility? How does the baseball-betting analogy explain their relationship?"),
      ("<b>Gerçekleşen</b>: opsiyonun ömrü boyunca dayanağın fiili volatilitesi. <b>Implied</b>: fiyatlama modeline konduğunda opsiyonun piyasa fiyatını veren volatilite girdisi. "
       "Analizle Cubs'ın Cardinals'ı yenme şansını %55 bulursun (senin tahminin ≈ gerçekleşen vol tahmini); bahisçiler Cubs'ı eşit oranda veriyor (100$ yatırana 100$) → %50 (piyasanın tahmini ≈ implied vol). "
       "İkisi tek başına ilginç değil; ilginç olan aralarındaki <b>ilişki</b>: görüşün piyasadan farklıysa işlem yapıp kâr etme şansın var.",
       "<b>Realized</b>: the actual volatility of the underlying over the option's life. <b>Implied</b>: the volatility input that makes the pricing model give the option's market price. "
       "Your analysis gives the Cubs a 55% chance against the Cardinals (your forecast ≈ a realized vol forecast); bookmakers have them at even money ($100 to win $100) → 50% (the market's forecast ≈ implied vol). "
       "Neither is interesting alone; what matters is the <b>relationship</b>: when your view differs from the market's, you can trade and profit."),
      dd({"intu": "Implied vol bir fiyattır, gerçekleşen vol bir sonuç; edge ikisinin farkında.", "simple": "Senin tahminin vs piyasanın oranı.",
          "use": "Her vol trade'ini 'benim gerçekleşen tahminim − piyasanın implied'ı' farkıyla gerekçelendirmek için.", "hook": "'%55'e karşı %50: edge farkta.'"},
         {"intu": "Implied vol is a price, realized vol an outcome; the edge is the gap.", "simple": "Your forecast vs the market's odds.",
          "use": "To justify every vol trade by 'my realized forecast − the market's implied'.", "hook": "'55% vs 50%: the edge is the gap.'"})),
    C("sot-08-002", "diyagram", "138 (Şekil 8.1)",
      ("Çiz: tipik bir endeks ve tipik bir hisse için implied volatilite eğrisi (strike'a göre). Eğrinin dört özelliği nedir? Avrupa call ve put aynı strike'ta neden aynı implied vol'e sahip olmalı?",
       "Draw: a typical implied vol curve (against strike) for an index and for a stock. What are its four features? Why must European calls and puts at the same strike share the same implied vol?"),
      ("Bir dayanak için <b>tek implied vol yok</b>: her strike ve vadenin kendi implied'ı var → volatilite yüzeyi. Özellikler: (1) düşük strike'lar yüksek strike'lardan yüksek implied; (2) eğri <b>dışbükey</b>; (3) en düşük noktası ATM ya da biraz üstü; "
       "(4) vadesi kısa opsiyonlarda eğri strike'a göre <b>daha dik ve daha dışbükey</b>. Endeks belirgin eğimli (skew), hisse daha simetrik gülümseme (smile). Put-call parity'nin tutması için aynı strike ve vadeli Avrupa call/put aynı implied vol'e sahip olmalı; Amerikan'da gerekmez ama pratikte genelde öyle.",
       "There is <b>no single implied vol</b> for an underlying: each strike and maturity has its own → the volatility surface. Features: (1) lower strikes have higher implied vols than higher strikes; (2) the curve is <b>convex</b>; (3) its lowest point is ATM or slightly above; "
       "(4) shorter expiries have <b>steeper and more convex</b> curves in strike. An index shows a pronounced slope (skew), a stock a more symmetric smile. For put-call parity, European calls/puts of the same strike and expiry must share an implied vol; not required for American but generally true in practice."),
      dd({"intu": "Eğri, BSM'nin 'tek vol' varsayımının piyasada nasıl büküldüğünü gösterir.", "simple": "Düşük strike pahalı, eğri dışbükey, kısa vade daha dik.",
          "use": "VİOP endeks opsiyonlarında OTM put'ların neden ATM'den yüksek implied ile işlem gördüğünü okumak için.", "hook": "'Endeks eğik, hisse gülümser.'"},
         {"intu": "The curve shows how the market bends BSM's 'one vol' assumption.", "simple": "Low strikes rich, curve convex, short expiries steeper.",
          "use": "To read why OTM index puts trade at higher implied than ATM.", "hook": "'Indices skew, stocks smile.'"}), img="skew"),
    C("sot-08-003", "zorlayici", "138–140",
      ("Model hatası (misspecification) implied volatilite eğrisini nasıl açıklar? Basıklık (kurtosis) neden 'gülümseme', çarpıklık neden eğim yaratır?",
       "How does model misspecification explain the implied vol curve? Why does kurtosis create a 'smile' and skewness a slope?"),
      ("BSM ve binom normal getiri ve sabit vol varsayar. Ama vol sabit değil ve dayanak seviyesine bağlı: hisse endekslerinde dayanak düşünce vol artar → ATM altındaki strike'lara yüksek implied verilir (ATM olurlarsa vol yüksek olacak). "
       "Getiriler normal de değil: çarpıklık ve aşırı basıklık var (Dow Jones 1979–2008: çarpıklık −1,74, basıklık 42). Büyük hareketler ölçülen standart sapmayı şişirir → verinin normal dağılıma göre daha büyük kısmı 1 standart sapma içinde kalır (sivrilik) ve uç değerler <b>şişman kuyruklar</b> oluşturur. "
       "Şişman kuyrukta çok OTM opsiyonlar normal dağılıma göre çok daha olası öder → daha değerli; basit model bunu ancak <b>daha yüksek implied vol</b> ile ifade eder → smile. Aşırı düşüşler için aynı argüman endeksteki eğimi verir. 'Implied vol, doğru opsiyon fiyatını vermek için yanlış modele konan yanlış sayıdır.'",
       "BSM and the binomial assume normal returns and constant vol. But vol isn't constant and depends on the level: in equity indices vol rises as the underlying falls → strikes below ATM get higher implied (if they become ATM, vol will be higher). "
       "Returns aren't normal either: skewness and excess kurtosis (Dow Jones 1979–2008: skewness −1.74, kurtosis 42). Large moves inflate the measured standard deviation → more data falls within one sd than under a normal (peakiness), and the outliers form <b>fat tails</b>. "
       "With fat tails, far-OTM options pay off much more often than under a normal → more valuable; the simple model can only show this through <b>higher implied vol</b> → the smile. The same argument for outsize down moves gives the index slope. 'Implied vol is the wrong number put into the wrong model to give the right price.'"),
      dd({"intu": "Model kuyrukları ince sanıyor; piyasa kalın biliyor; fark implied vol'ün yükselmesiyle kapatılıyor.", "simple": "Şişman kuyruk → OTM implied↑ (smile); negatif çarpıklık → put tarafı↑ (skew).",
          "use": "OTM opsiyonların 'pahalı' implied'ının ne kadarının kuyruk riski fiyatı olduğunu düşünmek için.", "hook": "'Yanlış sayı, yanlış model, doğru fiyat.'"},
         {"intu": "The model thinks tails are thin; the market knows they're fat; the gap is closed by raising implied vol.", "simple": "Fat tails → OTM implied↑ (smile); negative skew → puts↑ (skew).",
          "use": "To think how much of an OTM option's 'rich' implied is the price of tail risk.", "hook": "'Wrong number, wrong model, right price.'"})),
    C("sot-08-004", "atom", "140–141",
      ("Arz ve talep implied volatilite eğrisini nasıl şekillendirir? Statik ve dinamik sebepler nedir? Emtialarda eğim neden ters?",
       "How do supply and demand shape the implied vol curve? What are the static and dynamic causes? Why is the slope reversed in commodities?"),
      ("Fiyatlama modelleri arz-talepten hiç bahsetmez; strike başına farklı implied kullanabilmek bu etkiyi fiyata koymayı sağlar: talep gören opsiyonun göreli değeri yüksek. "
       "<b>Statik</b>: birçok üründe tipik son kullanıcı long'dur ve aşağı koruma alır (OTM put = sigorta) → put implied'ı yükselir; dayanak hiç işlem görmese bile var olurdu. Hissedarların call satması yüksek strike'ların implied'ını düşürür. "
       "<b>Dinamik</b>: gerçekleşen vol dayanağın hareketine bağlı; hisselerde düşüşte vol artar, yükselişte azalır → düşük strike'lar yüksek implied. Birçok emtiada (enerji, tarım ürünlerinin çoğu, metaller) panik ve yüksek vol <b>yüksek fiyatlarla</b> ilişkili → eğim ters.",
       "Pricing models never mention supply and demand; using a different implied per strike lets us price it in: options in demand get higher relative value. "
       "<b>Static</b>: in many products the typical end user is long and buys downside protection (OTM put = insurance) → put implied rises; this would exist even if the underlying didn't trade. Holders selling calls lowers implied above ATM. "
       "<b>Dynamic</b>: realized vol is tied to the underlying's movement; in equities vol rises on drops and falls on rallies → lower strikes higher implied. In many commodities (energy, most agricultural products, metals) panic and high vol go with <b>higher prices</b> → the slope is reversed."),
      dd({"intu": "Herkes aynı sigortayı (put) istiyorsa, sigortanın fiyatı (implied) yükselir.", "simple": "Put talebi + call arzı + düşüşte vol artışı = hisse skew'u.",
          "use": "Altın/petrol opsiyonlarında call tarafının neden pahalı olabildiğini anlamak için.", "hook": "'Hisse korkusu aşağıda, emtia korkusu yukarıda.'"},
         {"intu": "If everyone wants the same insurance (puts), its price (implied) rises.", "simple": "Put demand + call supply + vol rising on drops = equity skew.",
          "use": "To see why the call side of gold/oil options can be rich.", "hook": "'Equity fear is down there, commodity fear up there.'"})),
    C("sot-08-005", "atom", "140–141",
      ("Eğrinin dışbükeyliğini (OTM opsiyonlara ATM'ye göre fazla talep) ne yaratır? Eğri şekli aniden değişirse trader ne düşünmeli?",
       "What creates the curve's convexity (excess demand for OTM vs ATM options)? If the curve's shape changes suddenly, what should a trader think?"),
      ("(1) Çok OTM opsiyonlar vol yerine <b>tick/fiyat</b> cinsinden düşünülür (opsiyon pratiğinin geri kalanıyla tutarsız ama gerçek): birçok trader potansiyel ödeme devasa diye istatistiksel olarak kötü bahis olsa da birkaç cent ödemeye fazla isteklidir; daha çoğu bunları asla açığa satmaz → asimetrik arz-talep, implied yükselir. "
       "(2) Hisselerde yukarı strike'lar ima edilen <b>devralma</b> şansı yüzünden ATM'ye prim yapar. (3) Mortgage'lardaki erken ödeme opsiyonu: faiz düşerse krediler yeniden finanse edilir; ihraççılar hedge için tahvil call'u alır → implied'ları yükselir. "
       "Eğri şekli dramatik değişiyorsa genelde bu türden <b>yeni bir arz/talep kaynağı</b> vardır; trader hangi yapılandırılmış ürünlerin moda olduğunu takip etmeli.",
       "(1) Far-OTM options are thought of in <b>ticks/price</b> rather than vol (inconsistent with the rest of option practice, but real): many traders overpay a few cents because the potential payoff is vast, even when statistically poor; even more never short them → asymmetric supply-demand, implied rises. "
       "(2) In equities upside strikes trade at a premium to ATM because of an implied <b>takeover</b> chance. (3) The mortgage prepayment option: if rates drop loans refinance; issuers buy bond calls to hedge → raising their implied. "
       "If the curve's shape changes dramatically, there's usually a <b>new source of supply or demand</b> of this kind; stay aware of which structured products are fashionable."),
      dd({"intu": "Piyango bileti etkisi: küçük fiyat, büyük hayal → OTM'ler sistematik pahalı.", "simple": "Kanat talebi + devralma primi + hedge talebi = dışbükeylik.",
          "use": "Eğrideki ani değişimin arkasındaki yapılandırılmış ürün akışını aramak için.", "hook": "'Eğri değişiyorsa, birisi bir şey satıyor ya da alıyor.'"},
         {"intu": "The lottery-ticket effect: a small price, a big dream → OTM options are systematically rich.", "simple": "Wing demand + takeover premium + hedging demand = convexity.",
          "use": "To look for the structured-product flow behind a sudden change in the curve.", "hook": "'If the curve moves, someone is buying or selling something.'"})),
    C("sot-08-006", "zorlayici", "141",
      ("Market maker'ların dinamik hedge'i smile'ı neden 'kendi kendini gerçekleştiren bir kehanet' yapar?",
       "Why does market makers' dynamic hedging make the smile a 'self-fulfilling prophecy'?"),
      ("Müşteriler long put ve short call ise market maker'lar short put ve long call olur. Müşterilerin çoğu hedge etmez (opsiyon zaten onların hedge'i), market maker'lar eder ve bir kısmı dinamiktir. Piyasa short'larına doğru düşerse market maker'lar <b>short gamma</b> olur ve dayanağı <b>satmak zorunda</b> kalır → satış baskısı hareketi büyütür, vol'ü artırır. "
       "Long'larına doğru ralli olursa tersi. Böylece smile, volatilitenin dayanak seviyesine bağımlılığının kendini gerçekleştiren kehaneti olur.",
       "If customers are long puts and short calls, market makers are short puts and long calls. Most customers don't hedge (the options are their hedge); market makers do, partly dynamically. If the market drops towards their shorts they become <b>short gamma</b> and must <b>sell</b> the underlying → selling pressure exaggerates the move and raises vol. "
       "The opposite occurs in a rally towards their longs. So the smile is a self-fulfilling prophecy of vol's dependence on the level."),
      dd({"intu": "Short gamma hedge'i trend takipçisidir: düşüşte satar, yükselişte alır, hareketi büyütür.", "simple": "Düşüşte MM short gamma → satış → vol↑ → skew doğrulanır.",
          "use": "Piyasanın yoğun short gamma bölgelerinde hareketlerin neden sertleştiğini anlamak için.", "hook": "'Hedge eden satar, satış vol yaratır.'"},
         {"intu": "Short-gamma hedging is trend-following: sell into drops, buy into rallies, amplifying moves.", "simple": "On drops MMs are short gamma → they sell → vol↑ → skew confirmed.",
          "use": "To see why moves get sharper where the market is heavily short gamma.", "hook": "'Hedgers sell, selling makes vol.'"})),
    C("sot-08-007", "formul", "141–142",
      ("Endeks volatilitesi bileşenlerinin volatilitesine nasıl bağlıdır? Endeks skew'u neden tek hisselerinkinden daha belirgindir?",
       "How does index volatility relate to its components' volatilities? Why is index skew more pronounced than single-stock skew?"),
      ("\\[\\sigma^2 = \\sum_{i=1}^{N} w_i^2\\sigma_i^2 + 2\\sum_{i=1}^{N}\\sum_{j=i+1}^{N} w_i w_j \\rho_{ij}\\sigma_i\\sigma_j\\] Endeks vol'ü iki yolla artar: bileşen vol'leri artar ya da <b>korelasyon</b> artar. Formül hem gerçekleşen hem implied için geçerli → endeks implied vol'ü bir <b>implied korelasyon</b> etkisi içerir. "
       "Tüm bileşenlerin implied yüzeyi düz olsa bile, dayanak hareket ettikçe korelasyonun artması bekleniyorsa endeks smile gösterebilir; çöküşlerde ve sert düşüşlerde hisseler arası korelasyonun arttığı genel bir inanış.",
       "\\[\\sigma^2 = \\sum_{i=1}^{N} w_i^2\\sigma_i^2 + 2\\sum_{i=1}^{N}\\sum_{j=i+1}^{N} w_i w_j \\rho_{ij}\\sigma_i\\sigma_j\\] Index vol rises in two ways: component vols rise, or <b>correlation</b> rises. The formula holds for realized and implied alike → index implied vol contains an <b>implied correlation</b> effect. "
       "Even if all components had flat implied surfaces, the index could show a smile if correlation is expected to rise as the market moves; it's widely believed that stock correlations rise in crashes and sharp drops."),
      dd({"intu": "Düşüşte her şey birlikte düşer: korelasyon artar, endeks vol'ü bileşenlerden hızlı yükselir.", "simple": "Endeks varyansı = ağırlıklı bileşen varyansları + korelasyon terimi.",
          "sym": [["w_i", "bileşen ağırlığı"], ["\\rho_{ij}", "i ve j arasındaki korelasyon"], ["\\sigma_i", "bileşen volatilitesi"]],
          "use": "Dispersiyon trade'lerinde (endeks vol sat, bileşen vol al) implied korelasyonu düşünmek için.", "hook": "'Kriz anında korelasyon 1'e koşar.'"},
         {"intu": "In a sell-off everything falls together: correlation rises and index vol climbs faster than components.", "simple": "Index variance = weighted component variances + correlation term.",
          "sym": [["w_i", "component weight"], ["\\rho_{ij}", "correlation between i and j"], ["\\sigma_i", "component volatility"]],
          "use": "To think about implied correlation in dispersion trades (sell index vol, buy component vol).", "hook": "'In a crisis correlation runs to 1.'"})),
    C("sot-08-008", "atom", "142",
      ("Implied volatilite eğrisini karşılaştırma için neden parametrize etmek gerekir? Y ekseninde 'yüzde' ifadesi neden kafa karıştırır? X ekseni için strike ve yüzde neden kötü, delta neden iyi?",
       "Why parameterize the implied vol curve for comparison? Why is 'percent' confusing on the Y-axis? Why are strike and percentage bad X-axes, and delta good?"),
      ("Görsel inceleme için vol–strike grafiği yeter ama ürünler ve vadeler arası karşılaştırma aracı olarak başarısız. Y: implied vol ya da göreli implied (strike vol'ü / ATM vol). 'Bu strike ATM'den %10 yüksek' → 0,5'e karşı 0,4 mü, 0,44'e karşı 0,4 mü? Karışıklığı önlemek için Sinclair vol seviyelerini yüzde yerine '<b>vol</b>' biriminde söyler. "
       "X: strike anlamsız (20$'lık hissede 15–20 ilişkisi 100$'lıkta 95–100'den çok farklı); yüzde de kötü (%5 hareket %10 vol'lü dayanakta %100 vol'lüye göre çok farklı). En kolay mantıklı ölçü <b>delta</b>: strike ve vadenin fonksiyonu (vadeler tek değişkenle karşılaştırılır), risk-nötr ITM olasılığıyla ilişkili (mantıklı 'moneyness'), trader'lar zaten '10 delta put' der. Kötü yanı: delta volatilitenin fonksiyonu, X ekseni Y'den bağımsız değil.",
       "A vol–strike plot is fine to eyeball but fails as a comparison tool across products and expiries. Y: implied vol or relative implied (strike vol / ATM vol). 'This strike is 10 percent higher than ATM' → 0.5 vs 0.4, or 0.44 vs 0.4? To avoid confusion Sinclair speaks of levels in '<b>vols</b>' rather than percent. "
       "X: strike is meaningless (15–20 on a $20 stock differs greatly from 95–100 on a $100 stock); percentage is bad too (5% means very different things at 10% vs 100% vol). The easiest sensible measure is <b>delta</b>: a function of strike and expiry (expiries comparable on one variable), linked to the risk-neutral ITM probability (sensible 'moneyness'), and traders already say '10-delta put'. Downside: delta depends on vol, so X isn't independent of Y."),
      dd({"intu": "Delta, strike'ı volatilite ve vadeye göre normalize eder: 'kaç standart sapma uzakta?'", "simple": "Y: vol (göreli), X: delta.",
          "use": "Farklı vadelerin ve dayanakların skew'unu aynı grafikte karşılaştırmak için.", "hook": "'Yüzde deme, vol de; strike deme, delta de.'"},
         {"intu": "Delta normalizes the strike by vol and time: 'how many standard deviations away?'", "simple": "Y: (relative) vol, X: delta.",
          "use": "To compare skews across expiries and underlyings on one chart.", "hook": "'Say vols, not percent; say delta, not strike.'"})),
    C("sot-08-009", "atom", "143 (Tablo 8.1)",
      ("Market maker'ların 'delta + ATM'ye bölme' hilesi nedir? QQQQ örneğinde (Eylül 2007) ne görülür? Delta ekseninde neye dikkat etmek gerekir?",
       "What is the market makers' 'delta + divide by ATM' trick? What does the QQQQ example (September 2007) show? What must you watch on the delta axis?"),
      ("Smile'ı delta ile parametrize et, sonra her aydaki volatiliteleri o ayın ATM vol'üne böl → vadeler arasında <b>dikkat çekici derecede sabit</b> bir eğri. Uzun süredir kullanılan bir hile; geçerliliğinin tek sebebi belki de bu: yine kendini gerçekleştiren bir kehanet. "
       "QQQQ: ham vol'ler Ekim'den Mart'a farklı (10 delta put 35,8 → 32), ölçekli değerler neredeyse aynı (1,47; 1,47; 1,46; 1,44); strike cinsinden kısa vadeler çok daha dik olsa da delta cinsinden eğriler zamanla sabit. "
       "Dikkat: tüm eğri boyunca ya call ya put deltası kullan; OTM opsiyonları kullanırsan ATM civarında 50 delta call ile 50 delta put aynı strike olmaz → aynı noktaya iki implied vol düşer.",
       "Parameterize the smile by delta, then divide each month's vols by that month's ATM vol → a curve <b>remarkably constant</b> across expirations. A long-used trick; possibly its only validity: another self-fulfilling prophecy. "
       "QQQQ: raw vols differ from October to March (10-delta put 35.8 → 32), scaled values are nearly identical (1.47; 1.47; 1.46; 1.44); in strike terms short expiries are much steeper, yet in delta terms the curves are stable over time. "
       "Watch: use call delta or put delta across the whole curve; with OTM options the 50-delta call and 50-delta put won't share a strike near ATM → two implied vols for one point."),
      dd({"intu": "Ölçeklenmiş skew bir 'şekil', ATM vol ise 'seviye': şekil sabit, seviye oynar.", "simple": "Göreli vol (vol/ATM) delta'ya karşı: vadeler arası neredeyse aynı.",
          "use": "Yeni bir vade ya da likit olmayan strike için implied vol'ü komşu vadenin ölçekli eğrisinden türetmek için.", "hook": "'Şekil sabit, seviye oynak.'"},
         {"intu": "Scaled skew is the 'shape', ATM vol the 'level': the shape is stable, the level moves.", "simple": "Relative vol (vol/ATM) vs delta: nearly the same across expiries.",
          "use": "To derive implied vol for a new expiry or illiquid strike from a neighbouring expiry's scaled curve.", "hook": "'Shape stable, level moves.'"})),
    C("sot-08-010", "formul", "143–144",
      ("Call spread'lerin negatif olamaması implied vol eğimine hangi üst sınırı koyar? Put tarafındaki alt sınır nedir? 'Shadow delta' nedir?",
       "What upper bound does the non-negativity of call spreads put on the implied vol slope? What is the lower bound from puts? What is 'shadow delta'?"),
      ("Strike farkı küçükken \\(\\partial C/\\partial X \\le 0\\); vol strike'ın fonksiyonuysa \\(\\partial C/\\partial X + (\\partial C/\\partial\\sigma)(\\partial\\sigma/\\partial X) \\le 0\\) (kitap bu vol eğrisini hesaba katan formu 'shadow delta' diye adlandırır, vol eğrisi varken doğru hedge oranı). "
       "\\(\\partial C/\\partial\\sigma = Xe^{-rT}\\sqrt{T}\\,n(d_2)\\) ve \\(\\partial C/\\partial X = -e^{-rT}N(d_2)\\) kullanınca \\[\\frac{\\partial\\sigma}{\\partial X} \\le \\frac{N(d_2)}{X\\sqrt{T}\\,n(d_2)}\\] "
       "\\(\\partial P/\\partial X \\ge 0\\) koşulundan \\[\\frac{\\partial\\sigma}{\\partial X} \\ge -\\frac{N(-d_2)}{X\\sqrt{T}\\,n(d_2)}\\]",
       "For small strike gaps \\(\\partial C/\\partial X \\le 0\\); with vol a function of strike, \\(\\partial C/\\partial X + (\\partial C/\\partial\\sigma)(\\partial\\sigma/\\partial X) \\le 0\\) (the book calls this curve-aware form 'shadow delta', the correct hedge ratio when a vol curve is present). "
       "Using \\(\\partial C/\\partial\\sigma = Xe^{-rT}\\sqrt{T}\\,n(d_2)\\) and \\(\\partial C/\\partial X = -e^{-rT}N(d_2)\\): \\[\\frac{\\partial\\sigma}{\\partial X} \\le \\frac{N(d_2)}{X\\sqrt{T}\\,n(d_2)}\\] "
       "From \\(\\partial P/\\partial X \\ge 0\\): \\[\\frac{\\partial\\sigma}{\\partial X} \\ge -\\frac{N(-d_2)}{X\\sqrt{T}\\,n(d_2)}\\]"),
      dd({"intu": "Skew ne kadar dik olursa olsun, yüksek strike call'u düşük strike call'dan pahalı yapacak kadar dik olamaz.", "simple": "Eğim sınırları = call ve put spread'lerinin pozitifliği.",
          "sym": [["\\partial\\sigma/\\partial X", "implied vol'ün strike'a göre eğimi"], ["n(d_2)", "normal yoğunluk"], ["N(d_2)", "risk-nötr ITM olasılığı"]],
          "use": "Kendi kurduğun vol eğrisinde arbitraj olup olmadığını kontrol etmek için (otomatik kotasyon güvenlik kontrolü).", "hook": "'Skew'un da hız limiti var.'"},
         {"intu": "However steep the skew, it can't make a higher-strike call dearer than a lower-strike call.", "simple": "Slope bounds = positivity of call and put spreads.",
          "sym": [["\\partial\\sigma/\\partial X", "slope of implied vol in strike"], ["n(d_2)", "normal density"], ["N(d_2)", "risk-neutral ITM probability"]],
          "use": "To check your fitted vol curve for arbitrage (a safety check for automated quoting).", "hook": "'Skew has a speed limit too.'"})),
    C("sot-08-011", "formul", "144–145",
      ("Kelebek arbitrajsızlık koşulu volatilite cinsinden neye dönüşür? Bu sınırlara ne zaman yaklaşılır (Niederhoffer örneği)? Pratikte neye yarar?",
       "What does the butterfly no-arbitrage condition become in vol terms? When are these limits approached (the Niederhoffer example)? What is it useful for in practice?"),
      ("Eğriliğe (dışbükeylik) sınır: \\[\\frac{\\partial^2\\sigma}{\\partial X^2} \\ge -\\frac{1}{X^2\\sigma\\,T} - \\frac{2d_1}{X\\sigma\\sqrt{T}}\\frac{\\partial\\sigma}{\\partial X} - \\frac{d_1 d_2}{\\sigma}\\left(\\frac{\\partial\\sigma}{\\partial X}\\right)^2\\] "
       "Nadir ama duyulmamış değil; genelde aşırı panikte. Örnek: 27 Ekim 1997'de Victor Niederhoffer'ın S&P 500 opsiyon pozisyonları takas firması tarafından likide edildi; market maker'lar put spread'leri için <b>negatif para ödeyebildi</b>. "
       "Trader'lar bu arbitrajı genelde vol'lerden değil opsiyon fiyatlarından fark eder; vol formu otomatik vol trading ve market making sistemleri için <b>güvenlik koşulu</b> olarak faydalı.",
       "A bound on curvature (convexity): \\[\\frac{\\partial^2\\sigma}{\\partial X^2} \\ge -\\frac{1}{X^2\\sigma\\,T} - \\frac{2d_1}{X\\sigma\\sqrt{T}}\\frac{\\partial\\sigma}{\\partial X} - \\frac{d_1 d_2}{\\sigma}\\left(\\frac{\\partial\\sigma}{\\partial X}\\right)^2\\] "
       "Rare but not unheard of; generally in extreme panic. Example: on October 27, 1997, Victor Niederhoffer's S&P 500 option positions were liquidated by his clearing firm; market makers could <b>pay negative amounts</b> for put spreads. "
       "Traders usually notice the arbitrage from prices rather than vols, but the vol form is a useful <b>safety condition</b> for automated vol trading and market-making systems."),
      ex=("Kitap (s. 144) birinci terimi \\(-1/(X^2\\sigma)\\) diye yazar. Kelebek koşulunu açıkça türetince (\\(\\partial^2 C/\\partial X^2 \\ge 0\\), \\(C_{XX} = n(d_2)/(X\\sigma\\sqrt{T})\\), \\(C_\\sigma = X\\sqrt{T}\\,n(d_2)\\)) terim \\(-1/(X^2\\sigma T)\\) çıkar; diğer iki terim kitapla aynı. Kartta düzeltilmiş hali var.",
          "The book (p. 144) writes the first term as \\(-1/(X^2\\sigma)\\). Deriving the butterfly condition explicitly (\\(\\partial^2 C/\\partial X^2 \\ge 0\\), \\(C_{XX} = n(d_2)/(X\\sigma\\sqrt{T})\\), \\(C_\\sigma = X\\sqrt{T}\\,n(d_2)\\)) gives \\(-1/(X^2\\sigma T)\\); the other two terms match the book. The card shows the corrected form."),
      d=dd({"intu": "Zorunlu satışlar arbitraj sınırlarını delebilir; o anlarda 'imkânsız' fiyatlar görülür.", "simple": "Eğrilik sınırı = kelebek ≥ 0.",
            "use": "Otomatik kotasyon sisteminde vol eğrisinin arbitraj sınırlarını ihlal etmesini engellemek için.", "hook": "'1997: negatif fiyatlı put spread.'"},
           {"intu": "Forced liquidations can break arbitrage bounds; 'impossible' prices appear then.", "simple": "Curvature bound = butterfly ≥ 0.",
            "use": "To stop an automated quoting system's vol curve from breaching arbitrage bounds.", "hook": "'1997: put spreads at negative prices.'"})),
    C("sot-08-012", "formul", "145",
      ("Vadeler arası ATM vol ilişkisi neden smile şeklinden daha az tutarlı? İki vade arasındaki forward volatilite formülü nedir? Örnek: 6 ay %30, 3 ay %15. İkinci vadenin minimum vol'ü?",
       "Why is the relation between ATM vols across expiries less consistent than the smile's shape? What is the forward vol between two expiries? Example: 6 months 30%, 3 months 15%. The second expiry's minimum vol?"),
      ("Vadeler arası spread'e arbitraj kısıtları strike'lar arasındakinden çok daha gevşek. \\[\\sigma_{12} = \\sqrt{\\frac{\\sigma_2^2 T_2 - \\sigma_1^2 T_1}{T_2 - T_1}}\\] Örnek: \\(\\sqrt{(0{,}09 \\times 0{,}5 - 0{,}0225 \\times 0{,}25)/0{,}25} = \\%39{,}69\\). "
       "Karekökün içi negatif olamaz → ikinci ayın vol'üne alt sınır: \\[\\sigma_{2,min} = \\sigma_1\\sqrt{\\frac{T_1}{T_2}}\\] Burada %10,61. Ayrıca farklı aylar farklı dayanaklara sahip olabilir (emtiada farklı hasat, henüz çıkarılmamış petrol; hissede belirsiz bir temettüyü içeren sonraki aylar). "
       "Eğrinin ön kısmı dayanağın kısa vadeli dalgalanmalarıyla, arka kısmı daha istikrarlı uzun vadeli vol'e yakın kalır → ön kısım çok daha oynak.",
       "Arbitrage constraints across expiries are far looser than across strikes. \\[\\sigma_{12} = \\sqrt{\\frac{\\sigma_2^2 T_2 - \\sigma_1^2 T_1}{T_2 - T_1}}\\] Example: \\(\\sqrt{(0.09 \\times 0.5 - 0.0225 \\times 0.25)/0.25} = 39.69\\%\\). "
       "The square root's argument can't be negative → a lower bound on the second month's vol: \\[\\sigma_{2,min} = \\sigma_1\\sqrt{\\frac{T_1}{T_2}}\\] Here 10.61%. Also different months can have different underlyings (another crop, oil not yet extracted; for stocks, later months include an uncertain dividend). "
       "The front of the curve is driven by short-term fluctuations, the back stays near the more stable long-term vol → the front is much more volatile."),
      ex=("Kitapta ön vadeye de '\\(T_2 = 0{,}25\\)' yazılmış; doğrusu \\(T_1 = 0{,}25\\). Hesap: forward vol 0,3969, minimum 0,1061 (Python ile kontrol).",
          "The book also labels the front expiry '\\(T_2 = 0.25\\)'; it should be \\(T_1 = 0.25\\). Computation: forward vol 0.3969, minimum 0.1061 (checked in Python)."),
      d=dd({"intu": "Varyans zamanla toplanır: uzun vadenin toplam varyansı = kısa vade + aradaki forward dönem.", "simple": "σ²₂T₂ = σ²₁T₁ + σ²₁₂(T₂ − T₁).",
            "sym": [["\\sigma_{12}", "T1 ile T2 arası forward volatilite"], ["\\sigma_{2,min}", "ikinci vadenin arbitrajsız minimum vol'ü"]],
            "steps": ["\\(\\sigma_2^2T_2 = 0{,}045\\).", "\\(\\sigma_1^2T_1 = 0{,}005625\\).", "Fark / 0,25 = 0,1575 → \\(\\sqrt{} = 0{,}3969\\).", "Minimum: \\(0{,}15\\sqrt{0{,}5} = 0{,}1061\\)."],
            "use": "Takvim spread'lerinde ima edilen forward vol'ü görmek ve vade yapısındaki tutarsızlıkları yakalamak için.", "hook": "'Varyans toplanır, vol toplanmaz.'"},
           {"intu": "Variance adds over time: long-dated total variance = short-dated + the forward period in between.", "simple": "σ²₂T₂ = σ²₁T₁ + σ²₁₂(T₂ − T₁).",
            "sym": [["\\sigma_{12}", "forward vol between T1 and T2"], ["\\sigma_{2,min}", "arbitrage-free minimum vol for expiry 2"]],
            "steps": ["\\(\\sigma_2^2T_2 = 0.045\\).", "\\(\\sigma_1^2T_1 = 0.005625\\).", "Difference / 0.25 = 0.1575 → \\(\\sqrt{} = 0.3969\\).", "Minimum: \\(0.15\\sqrt{0.5} = 0.1061\\)."],
            "use": "To see the forward vol implied by calendars and catch term-structure inconsistencies.", "hook": "'Variance adds, vol doesn't.'"})),
    C("sot-08-013", "atom", "146–147 (Şekil 8.2–8.4)",
      ("Implied volatilite eğrisi nasıl hareket eder? Değişimlerin yüzde kaçı kayma (shift), bükülme (twist) ve dışbükeylik değişimidir? Bu oranlar neden trader'ları şaşırtır?",
       "How does the implied vol curve move? What share of changes are shifts, twists and convexity changes? Why do these shares surprise traders?"),
      ("Hareketin çoğu eğri seviyesinin basit <b>kayması</b>. Çalışmalara göre vol değişimlerinin ~<b>%75</b>'i kayma, ~<b>%15</b>'i bükülme, kalanı dışbükeylik değişimi ve yüksek mertebe etkiler. "
       "Trader'ları şaşırtır çünkü doğrusal olmayan kaymaların etkisi büyüklüğü küçük olsa da onlar için oldukça önemli. Yine de incelenecek en önemli şey <b>genel implied vol seviyesinin dinamiği</b>.",
       "Most movement is a simple <b>shift</b> of the curve's level. Studies show ~<b>75%</b> of vol changes are a shift, ~<b>15%</b> a twist, the rest convexity changes and higher-order effects. "
       "This surprises traders because nonlinear shifts matter quite a lot to them even when small. Still, the most important thing to study is <b>the dynamics of the overall implied vol level</b>."),
      dd({"intu": "Önce seviye, sonra eğim, en son eğrilik: risk de aynı sırayla yönetilmeli.", "simple": "%75 kayma, %15 bükülme, %10 diğer.",
          "use": "Vega riskini önce paralel kaymaya, sonra skew/eğrilik riskine ayırmak için.", "hook": "'Seviye, eğim, eğrilik: 75–15–10.'"},
         {"intu": "Level first, then slope, curvature last: manage risk in that order.", "simple": "75% shift, 15% twist, 10% other.",
          "use": "To split vega risk into a parallel shift first, then skew/curvature risk.", "hook": "'Level, slope, curvature: 75–15–10.'"})),
    C("sot-08-014", "atom", "147–148 (Şekil 8.5–8.6)",
      ("VIX nedir? 1990–2009 VIX serisi hangi iki özelliği gösterir? 'Vol yükseldikçe vol-of-vol artar' inancı ne kadar doğru?",
       "What is the VIX? What two features does the 1990–2009 VIX series show? How true is the belief that 'vol of vol rises with vol'?"),
      ("VIX, CBOE'nin S&P 500 için yayımladığı <b>modelden bağımsız</b> implied vol endeksi; sadece ATM değil tüm opsiyonları kullanır ama seviyesi ATM implied ile güçlü korele. Özellikler: (1) aşağıdan çok yukarı büyük hareket: vol aniden sıçrar, uzun sürede gevşer; (2) ortalamaya dönüyor gibi. "
       "Vol-of-vol'ün seviyeyle arttığı doğru ama ilişki sanıldığından <b>çok daha zayıf</b>: VIX'in 30 günlük kayan volatilitesiyle seviyesi arasındaki korelasyon pozitif ama ~%45, güçlü sayılmaz. Başka bir şey olmasa yüksek vol daha oynak olur, ama neredeyse her zaman başka bir şey oluyordur; vol'ü zaten o yükseltmiştir.",
       "The VIX is the CBOE's <b>model-free</b> implied vol index for the S&P 500; it uses all options, not only ATM, but its level correlates strongly with ATM implied. Features: (1) more large moves up than down: vol spikes abruptly and relaxes slowly; (2) it looks mean-reverting. "
       "Vol of vol does rise with the level, but the link is <b>far weaker</b> than many believe: the correlation between the VIX's rolling 30-day vol and its level is positive but ~45%, not strong. All else equal higher vol is more volatile, but there's almost always something else happening; that's why vol rose in the first place."),
      dd({"intu": "Vol'ün kendi davranışı: sıçrar, yavaş iner, ortalamaya döner; oynaklığı seviyeyle zayıf bağlı.", "simple": "VIX = S&P 500 implied vol endeksi; spike + ortalamaya dönüş.",
          "use": "Vol satma/alma zamanlamasında ortalamaya dönüş ve spike asimetrisini kullanmak için.", "hook": "'Vol asansörle çıkar, merdivenle iner.'"},
         {"intu": "Vol's own behavior: spikes, slow decay, mean reversion; its volatility only weakly tied to level.", "simple": "VIX = S&P 500 implied vol index; spikes + mean reversion.",
          "use": "To use mean reversion and spike asymmetry in timing vol buys/sells.", "hook": "'Vol takes the elevator up, the stairs down.'"})),
    C("sot-08-015", "formul", "148–149",
      ("Teorik 'volatilite betası' nedir ve nasıl türetilir? Varsayımları nedir? 1 aylık bir opsiyonun 4 aylık referansa göre betası?",
       "What is the theoretical 'volatility beta' and how is it derived? What are its assumptions? What is a one-month option's beta to a four-month reference?"),
      ("T₁ vadesinin referans vadeye vol betası: \\(\\beta = \\rho_{1,ref}\\,\\Sigma_1/\\Sigma_{ref}\\) (Σ'lar implied vol'lerin standart sapmaları). Mükemmel korelasyon → \\(\\beta = \\Sigma_1/\\Sigma_{ref}\\). Vol-of-vol vekili olarak \\(\\text{var}(s) \\approx \\sigma^2/2N\\) ve örneklem büyüklüğü = vade: "
       "\\[\\beta = \\sqrt{\\frac{\\sigma^2/2T_1}{\\sigma^2/2T_{ref}}} = \\sqrt{\\frac{T_{ref}}{T_1}}\\] Varsayımlar: gerçek (gözlenemeyen) vol tüm aylarda aynı; implied değişimleri sadece gerçekleşen vol değişimlerinden; implied'lar mükemmel korele. Tutmazsa tarihsel beta kullanılabilir (örnekleme hatası, veri ve geçmişin geleceği temsil etmemesi sorunlarıyla). "
       "1 ay vs 4 ay: \\(\\sqrt{4} = 2\\): kısa vade iki kat oynar (Bölüm 5'teki vega ağırlığının gerekçesi).",
       "The vol beta of expiry T₁ to the reference: \\(\\beta = \\rho_{1,ref}\\,\\Sigma_1/\\Sigma_{ref}\\) (Σ = std. dev. of implied vols). With perfect correlation \\(\\beta = \\Sigma_1/\\Sigma_{ref}\\). Using \\(\\text{var}(s) \\approx \\sigma^2/2N\\) as vol-of-vol proxy and sample size = time to expiry: "
       "\\[\\beta = \\sqrt{\\frac{\\sigma^2/2T_1}{\\sigma^2/2T_{ref}}} = \\sqrt{\\frac{T_{ref}}{T_1}}\\] Assumptions: the true unobservable vol is the same in all months; implied changes come only from realized vol changes; implieds are perfectly correlated. If not, use a historical beta (with sampling error, data and past-vs-future problems). "
       "One month vs four months: \\(\\sqrt{4} = 2\\): the short expiry moves twice as much (the justification for Chapter 5's vega weighting)."),
      dd({"intu": "Kısa vadeli vol 'az veriyle' belirlenir, bu yüzden daha oynaktır: √(T_ref/T) kat.", "simple": "β = √(T_ref/T₁).",
          "sym": [["\\Sigma", "implied vol'ün standart sapması"], ["T_{ref}", "referans vade"]],
          "use": "Farklı vadelerin vega'sını tek bir 'referans vega'ya çevirmek için.", "hook": "'Dört kat kısa, iki kat oynak.'"},
         {"intu": "Short-dated vol is pinned by 'little data', so it's more volatile: by √(T_ref/T).", "simple": "β = √(T_ref/T₁).",
          "sym": [["\\Sigma", "std. dev. of implied vol"], ["T_{ref}", "reference expiry"]],
          "use": "To convert vegas across expiries into one 'reference vega'.", "hook": "'Four times shorter, twice as jumpy.'"})),
    C("sot-08-016", "zorlayici", "149–151",
      ("Dayanak hareket ettiğinde implied vol eğrisine ne olur? 'Sabit strike' ve 'sabit delta (yüzen)' modellerinin güçlü/zayıf yanları nedir? 'Patika üzerinde yüzdürme' nedir?",
       "What happens to the implied vol curve when the underlying moves? What are the strengths/weaknesses of the 'fixed strike' and 'fixed delta (floating)' models? What is 'floating on a path'?"),
      ("S&P ve VIX birlikte çizilince: dayanak düşerken implied vol yüksek, tersi de (abartmamak gerek, ama büyük düşüşler genelde implied'ı yükseltir). İki ana görüş: (1) <b>Sabit strike</b>: eğri strike uzayında sabit, belirli strike'ın vol'ü değişmez. (2) <b>Sabit delta</b>: eğri 'yüzer', ATM vol güncel dayanak fiyatına çapalı. "
       "Uzun süredir yaşayan iki zıt görüşte olduğu gibi hiçbiri doğru değil: bazen yüzer, bazen sabit kalır; eğri belirli bir opsiyon piyasasının konsensüs görüşü, katılımcılar görüş değiştirdikçe değişir. "
       "Sabit eğri: dayanak düşünce ATM straddle daha yüksek vol'den fiyatlanır (gerçeğe uygun) ama risk reversal'ı doğru yansıtmaz (kırılmada OTM put'lar ucuzlamış görünür). Yüzen model eğrinin şeklini (risk reversal) iyi yansıtır ama straddle fiyatlarını yansıtmaz. "
       "Birleştirme: eğriyi ATM vol ile dayanak fiyatı arasındaki ilişkiyi veren bir <b>patika</b> üzerinde yüzdürmek. Eğimini tahmin etmek zor (seviye-hareket ilişkisi istatistiksel olarak zor ölçülür); birçok trader implied eğrinin <b>ATM teğetine eşit</b> bir eğim kullanır, birçok piyasaya makul uyar.",
       "Plotting the S&P with the VIX: when the underlying drops implied vol is high and vice versa (don't overstate it, but big drops generally lift implied). Two schools: (1) <b>Fixed strike</b>: the curve stays fixed in strike space, a given strike's vol is constant. (2) <b>Fixed delta</b>: the curve 'floats', ATM vol anchored to the current price. "
       "As usual with two long-lived opposing views, neither is correct: sometimes markets float, sometimes they stay fixed; the curve is a particular market's consensus and changes as participants change views. "
       "A fixed curve prices the ATM straddle at higher vol after a drop (realistic) but misprices risk reversals (OTM puts look cheap on a break). A floating model fits the curve's shape (risk reversals) but misprices straddles. "
       "Combine them by floating the curve along a <b>path</b>: a line relating ATM vol to the underlying price. Its slope is hard to estimate (the level-move relation is hard to measure); many traders use a slope <b>equal to the ATM tangent</b> of the implied curve, which fits many markets reasonably."),
      dd({"intu": "Spot düşünce eğri hem kayar hem yükselir; ikisinin bileşimi gerçek davranış.", "simple": "Sabit strike vs sabit delta → ikisinin karışımı: ATM skew eğimiyle patika.",
          "use": "Delta hesaplarken (shadow/skew delta) ve senaryo analizinde eğrinin nasıl hareket edeceğine karar vermek için.", "hook": "'Ne sabit ne yüzen: patikada yüzen.'"},
         {"intu": "When spot falls the curve both slides and lifts; real behavior is a blend.", "simple": "Fixed strike vs fixed delta → a blend: a path with the ATM skew slope.",
          "use": "To decide how the curve moves when computing deltas (shadow/skew delta) and in scenario analysis.", "hook": "'Neither fixed nor floating: floating on a path.'"})),
    C("sot-08-017", "zorlayici", "151",
      ("Bölüm 8'i üç maddede özetle.", "Summarize Chapter 8 in three points."),
      ("(1) Trader için en önemli implied vol <b>ATM seviyesi</b>; implied hareketin çoğu seviye kayması; eğrinin eğimi ve eğriliği giderek azalan oynaklıkta (ve önemde). (2) Implied vol <b>ortalamaya döner</b>. "
       "(3) Implied vol eğrisinin şekli belirli bir üründe görece <b>istikrarlı</b>, ama smile'ın sebebi ürünler arasında dramatik biçimde değişebilir.",
       "(1) The most important implied vol for a trader is the <b>ATM level</b>; most implied movement is a level shift; slope and curvature have diminishing variability (and importance). (2) Implied vol is <b>mean-reverting</b>. "
       "(3) The curve's shape is relatively <b>stable</b> within a product, though the reason for the smile can vary dramatically between products."),
      dd({"intu": "Seviyeyi yönet, şekle güven ama sebebini bil.", "simple": "ATM seviye önemli; ortalamaya dönüş; şekil istikrarlı.",
          "use": "Bölümü vol yüzeyi yönetiminin üç kuralına indirmek için.", "hook": "'Seviye – dönüş – şekil.'"},
         {"intu": "Manage the level, trust the shape, but know its cause.", "simple": "ATM level matters; mean reversion; stable shape.",
          "use": "To reduce the chapter to three rules for managing a vol surface.", "hook": "'Level – reversion – shape.'"})),
    C("sot-08-018", "uygulama", "137–151",
      ("Haftalık uygulama: BIST 30 endeks opsiyonlarının (resmi kaynaktan) en yakın iki vadesi için strike'lara göre implied vol eğrisini çıkar; delta'ya göre ve ATM'ye bölünmüş (göreli) halini çiz. "
       "İki vade arasındaki forward vol'ü hesapla. Endeks %2 düşerse eğrinin sabit strike, sabit delta ve 'ATM eğim patikası' modellerinde nasıl hareket edeceğini tahmin et.",
       "Weekly exercise: for the two nearest BIST 30 index option expiries (official sources) extract the implied vol curve by strike; plot it against delta and divided by ATM (relative). "
       "Compute the forward vol between the expiries. Predict how the curve moves under fixed-strike, fixed-delta and 'ATM-slope path' models if the index drops 2%."),
      ("Açık uçlu. Not et: tarih, vadeler, strike–prim–implied tablosu, ATM vol'ler, forward vol. Sorular: Göreli eğriler iki vadede benzer mi (QQQQ hilesi burada çalışıyor mu)? Skew yönü (put tarafı mı pahalı)? Likit olmayan kanatlarda arbitraj sınırları (call/put spread, kelebek) ihlal ediliyor mu? "
       "Ertesi hafta gerçek hareketi kaydedip hangi modelin daha iyi tuttuğunu karşılaştır.",
       "Open-ended. Note: date, expiries, strike–premium–implied table, ATM vols, forward vol. Questions: are the relative curves similar across the two expiries (does the QQQQ trick work here)? Skew direction (puts rich)? Are arbitrage bounds (call/put spreads, butterflies) breached in illiquid wings? "
       "Record the actual move the next week and compare which model fit better."),
      dd({"intu": "Kendi piyasanın vol yüzeyini bir kez elle kurmak, ekrandaki sayılara anlam verir.", "simple": "Strike → delta → göreli vol → forward vol → senaryo.",
          "use": "VİOP opsiyonlarında skew trade'leri ve hedge için bir başlangıç yüzeyi oluşturmak için.", "hook": "'Yüzeyi çiz, sonra hareketini izle.'"},
         {"intu": "Building your market's vol surface by hand once gives the screen numbers meaning.", "simple": "Strike → delta → relative vol → forward vol → scenario.",
          "use": "To create a starting surface for skew trades and hedging.", "hook": "'Draw the surface, then watch it move.'"})),
]
