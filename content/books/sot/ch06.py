CHAPTER = {"no": 6, "pages": "89–116",
           "title": {"tr": "Opsiyon stratejileri", "en": "Option strategies"}}

NOTE = "illustrative premiums: BSM, 100 days, σ = 30%, r = 0"
DIAGRAMS = {
    "ex1": ("payoff", {"title": "Example 1: long 95 call (6.6), short 100 call (3.1)", "xlabel": "S at expiry", "ylabel": "P/L", "ticks": True,
        "lines": [([90, 95, 100, 110], [-3.5, -3.5, 1.5, 1.5], "P/L")], "marks": [(95, "95"), (100, "100")]}),
    "ex2": ("payoff", {"title": "Example 2: 2×95P, −100P, −100C, 3×110C, +stock", "xlabel": "S at expiry", "ylabel": "P/L", "ticks": True,
        "lines": [([70, 95, 100, 110, 130], [-8.7, -8.7, 1.3, 1.3, 61.3], "P/L")], "marks": [(95, "95"), (100, "100"), (110, "110")]}),
    "longcall": ("payoff", {"title": "Long 100 call (" + NOTE + ")", "xlabel": "S at expiry", "ylabel": "P/L",
        "lines": [([80, 100, 120], [-6.26, -6.26, 13.74], "long call")], "marks": [(100, "X"), (106.26, "X + C")]}),
    "shortput": ("payoff", {"title": "Short 100 put", "xlabel": "S at expiry", "ylabel": "P/L",
        "lines": [([80, 100, 120], [-13.74, 6.26, 6.26], "short put")], "marks": [(93.74, "X − P"), (100, "X")]}),
    "straddle": ("payoff", {"title": "Long 100 straddle", "xlabel": "S at expiry", "ylabel": "P/L",
        "lines": [([70, 100, 130], [17.48, -12.52, 17.48], "straddle")], "marks": [(87.48, "X − (C+P)"), (112.52, "X + (C+P)")]}),
    "strangle": ("payoff", {"title": "Long 95/105 strangle", "xlabel": "S at expiry", "ylabel": "P/L",
        "lines": [([70, 95, 105, 130], [16.86, -8.14, -8.14, 16.86], "strangle")], "marks": [(95, "X1"), (105, "X2")]}),
    "fly": ("payoff", {"title": "Long 95/100/105 call butterfly", "xlabel": "S at expiry", "ylabel": "P/L",
        "lines": [([90, 95, 100, 105, 110], [-0.62, -0.62, 4.38, -0.62, -0.62], "butterfly")], "marks": [(95, "X1"), (100, "X2"), (105, "X3")]}),
    "rr": ("payoff", {"title": "95/105 risk reversal: long put, short call", "xlabel": "S at expiry", "ylabel": "P/L",
        "lines": [([70, 95, 105, 130], [25.3, 0.3, 0.3, -24.7], "risk reversal")], "marks": [(95, "X1"), (105, "X2")]}),
    "condor": ("payoff", {"title": "Long 94/98/102/106 call condor", "xlabel": "S at expiry", "ylabel": "P/L",
        "lines": [([90, 94, 98, 102, 106, 110], [-0.79, -0.79, 3.21, 3.21, -0.79, -0.79], "condor")], "marks": [(94, "X1"), (98, "X2"), (102, "X3"), (106, "X4")]}),
    "ratio": ("payoff", {"title": "1×2 call spread: long 100C, short 2×105C", "xlabel": "S at expiry", "ylabel": "P/L",
        "lines": [([80, 100, 105, 130], [2.18, 2.18, 7.18, -17.82], "1×2")], "marks": [(100, "X1"), (105, "X2")]}),
    "ladder": ("payoff", {"title": "100/105/110 call ladder", "xlabel": "S at expiry", "ylabel": "P/L",
        "lines": [([80, 100, 105, 110, 130], [0.7, 0.7, 5.7, 5.7, -14.3], "ladder")], "marks": [(100, "X1"), (105, "X2"), (110, "X3")]}),
}

def C(id, t, src, q, a, d, ex=None, img=None):
    out = dict(id=id, t=t, src=src, q=q, a=a, d=d)
    if ex: out["ex"] = ex
    if img: out["img"] = img
    return out

def dd(tr, en):
    return {"tr": tr, "en": en}

CARDS = [
    C("sot-06-001", "atom", "89–91",
      ("Bir opsiyon stratejisi seçerken üç ana husus nedir? Yön görüşleri hangi delta işaretine karşılık gelir?",
       "What are the three main considerations when choosing an option strategy? Which delta sign matches each directional view?"),
      ("(1) Dayanağın <b>yönü</b> tahmini, (2) dayanağın <b>volatilitesi</b> tahmini, (3) alınmak istenen <b>risk miktarı</b>. Faiz ve temettü de önemli ama genelde çok daha az; en son hesaba katılır. "
       "Yükseliş → <b>long delta</b>; düşüş → <b>short delta</b>; nötr → dar bant beklentisi ya da yön görüşü yok: ya bantta kazanan pozisyon ya da opsiyon başka amaçla (vol trading, başka bir riskin hedge'i, arbitraj).",
       "(1) A forecast of the underlying's <b>direction</b>, (2) a forecast of its <b>volatility</b>, (3) the <b>amount of risk</b> we accept. Rates and dividends matter too but much less; consider them last. "
       "Bullish → <b>long delta</b>; bearish → <b>short delta</b>; neutral → expecting a tight range or no view: either a range-bound position or options used for another purpose (vol trading, hedging another exposure, arbitrage)."),
      dd({"intu": "Strateji = yön görüşü + vol görüşü + risk bütçesi.", "simple": "Yön → delta işareti.",
          "use": "Bir müşteri talebini (görüşünü) doğru opsiyon yapısına çevirmek için ilk adım.", "hook": "'Yön, vol, risk: bu sırayla.'"},
         {"intu": "Strategy = direction view + vol view + risk budget.", "simple": "Direction → delta sign.",
          "use": "The first step in turning a client view into the right option structure.", "hook": "'Direction, vol, risk: in that order.'"})),
    C("sot-06-002", "zorlayici", "90–91",
      ("Gerçekleşen volatilite tahmini ile implied volatilite tahmini nasıl farklı ifade edilir? Dört vol görüşünü ve nötr görüşü greek'lere eşle.",
       "How are a realized-volatility forecast and an implied-volatility forecast expressed differently? Map the four vol views and the neutral view to greeks."),
      ("Gerçekleşen vol tahmini, dayanağın nasıl davranacağına dair → <b>gamma</b> pozisyonuyla ifade edilir. Implied vol tahmini, trade edilen opsiyonların <b>değerine</b> dair → <b>vega</b> pozisyonuyla. "
       "Gerçekleşen vol artacak (ya da opsiyon piyasasının öngördüğünden fazla olacak) → <b>long gamma</b>; implied vol artacak → <b>long vega</b>; gerçekleşen azalacak → <b>short gamma</b>; implied azalacak → <b>short vega</b>; görüş yok ya da değişmeyecek → <b>gamma ve vega nötr</b>. "
       "Basit pozisyonlarda gamma ve vega genelde aynı işaretli ama her zaman değil; implied ile gerçekleşen arasındaki fark <b>asla göz ardı edilmemeli</b>.",
       "A realized-vol forecast is about how the underlying will behave → expressed through <b>gamma</b>. An implied-vol forecast is about the <b>value</b> of the options → expressed through <b>vega</b>. "
       "Realized vol to rise (or exceed what options price) → <b>long gamma</b>; implied to rise → <b>long vega</b>; realized to fall → <b>short gamma</b>; implied to fall → <b>short vega</b>; no view or unchanged → <b>gamma- and vega-neutral</b>. "
       "Simple positions usually have the same sign in gamma and vega, but not always; the difference between implied and realized must <b>never be ignored</b>."),
      dd({"intu": "Gamma 'piyasa ne kadar oynayacak', vega 'piyasa oynaklığa ne fiyat biçecek' sorusuna bahistir.", "simple": "Gerçekleşen → gamma; implied → vega.",
          "use": "Takvim spread'i gibi gamma ve vega'nın zıt işaretli olabildiği yapıları doğru kurmak için.", "hook": "'Gerçekleşen gamma'yla, implied vega'yla oynanır.'"},
         {"intu": "Gamma bets on 'how much will it move', vega on 'what will the market charge for movement'.", "simple": "Realized → gamma; implied → vega.",
          "use": "To build structures like calendars, where gamma and vega can have opposite signs, correctly.", "hook": "'Realized via gamma, implied via vega.'"})),
    C("sot-06-003", "atom", "91–92",
      ("Opsiyon strateji isimlendirmesi hakkında Sinclair ne uyarır? 'Put antelope' şakası neyi anlatır?",
       "What does Sinclair warn about option strategy nomenclature? What does the 'put antelope' joke illustrate?"),
      ("Temel greek'ler ve stratejiler dışında <b>standart isimlendirme yok</b>; isimler ülke, borsa, hatta firma arasında değişir. Aynı strateji (put alıp farklı strike'lı call satmak) <b>risk reversal, combo ya da tunnel</b> diye anılabilir; "
       "aynı isim (combo, roll) farklı yerlerde farklı şeyler demek olabilir → <b>her zaman kontrol et</b>, karşı tarafın ne kastettiğini bildiğini asla varsayma. Sakin anlarda trader'lar broker'ları şaşırtmak için strateji uydurur: 'put antelope' fiyatı istemek, hele broker birini bulursa, daha da eğlenceli.",
       "Beyond the basic greeks and strategies there is <b>no standard nomenclature</b>; names vary by country, exchange and even firm. The same strategy (buy puts, sell calls at another strike) may be a <b>risk reversal, combo or tunnel</b>; "
       "the same name (combo, roll) may mean different things → <b>always check</b>, never assume the other side knows what you mean. In slow moments traders invent strategies to confuse brokers: asking for a 'put antelope' price is amusing, more so if the broker finds one."),
      dd({"intu": "Para ve risk büyükken kelimeye değil, bacaklara güven.", "simple": "İsmi değil, bacakları teyit et.",
          "use": "Telefonda/IM'de strateji fiyatlarken her bacağı (strike, vade, al/sat, adet) tek tek okumak için.", "hook": "'Put antelope yok; bacakları say.'"},
         {"intu": "With money and risk at stake, trust the legs, not the words.", "simple": "Confirm the legs, not the name.",
          "use": "To read back every leg (strike, expiry, side, size) when pricing strategies by phone/IM.", "hook": "'No such thing as a put antelope; count the legs.'"})),
    C("sot-06-004", "zorlayici", "91–92",
      ("Sinclair neden bir strateji seçim matrisi vermez ve bölümü neye benzetir? Bölüm boyunca okurdan neyi bilmesi beklenir?",
       "Why doesn't Sinclair give a strategy-selection matrix, and what does he liken the chapter to? What is the reader expected to know throughout?"),
      ("Yön/vol ızgarası bazen açık (yön ve vol'de yükselişçiysen call al), ama risk toleransı, volatilite-dayanak korelasyonu ve volatilitenin vade yapısı gibi faktörler basit sınıflandırmayı alay konusu yapar. "
       "Biyoloji evrimden önce hayvanları sınıflandırarak iyi iş çıkardı; bu bölüm de düzenleyici bir fikir değil, bir <b>ornitoloğun kuş listesi</b> gibi: dağınık ama gerçekçi. "
       "Okur: long ve short arasındaki fark önemsizse ikisi ayrı anlatılmaz; short opsiyon içeren her stratejide <b>erken kullanım riski</b> var (spread bir gecede düz pozisyona dönebilir); put-call parity'nin sonuçları bilinmeli (her call pozisyonu put'larla kopyalanabilir).",
       "The direction/vol grid is sometimes obvious (bullish direction and vol → buy a call), but risk tolerance, the vol-underlying correlation and the vol term structure make a mockery of simple classification. "
       "Biology did good classifying work before evolution; this chapter has no organizing idea either: like an <b>ornithologist's list of birds</b>, messy but realistic. "
       "The reader: where long vs short is trivial, only one is covered; any strategy with short options carries <b>early-exercise risk</b> (a spread can become an outright position overnight); know put-call parity's implications (any call position can be replicated with puts)."),
      dd({"intu": "Strateji adları birer kalıp; asıl iş her kalıbın greek profilini bilmek.", "simple": "Matris yok; kuş kataloğu var.",
          "use": "Bir yapıya ismine göre değil, greek'lerine göre karar vermek için.", "hook": "'Ornitolog gibi listele, greek'le seç.'"},
         {"intu": "Strategy names are templates; the real work is knowing each template's greek profile.", "simple": "No matrix; a bird catalogue.",
          "use": "To judge a structure by its greeks, not its name.", "hook": "'List like an ornithologist, choose by greeks.'"})),
    C("sot-06-005", "atom", "92–93",
      ("Put stratejisi call'larla sentetik olarak kopyalanabiliyorsa neden put kullanılır? Market maker'lar stratejilere nasıl bakar ve herkes neden stratejileri bilmeli?",
       "If a put strategy can be replicated with calls, why use puts at all? How do market makers view strategies, and why must everyone know them?"),
      ("(1) <b>OTM strike'lar genelde daha likit</b>, işlem maliyeti daha düşük. (2) Parity sadece Avrupa'da tam tutar; Amerikan'da aynı strike'ın put ve call'u farklı zamanlarda/fiyatlarda erken kullanılır → yön ve vol stratejilerinde OTM strike'lar tercih edilir, kullanım daha az sorun. "
       "Market maker'lar ve profesyoneller stratejinin yönünden çok <b>volatilite özellikleriyle</b> (gamma, theta, vega) ilgilenir. Yine de herkes bilmeli: (a) stratejiler ortak dilin parçası; 'butterfly'ı bilmeyen trader 'aort'u bilmeyen doktor gibi kenara itilir; "
       "(b) market maker'lar tek tek put/call değil <b>tüm strateji</b> için fiyat vermek zorunda; strateji fiyatlama teknolojisi hâlâ emekleme döneminde, broker'lar telefon/IM ile sorar.",
       "(1) <b>OTM strikes are typically more liquid</b> with lower costs. (2) Parity holds strictly only for European options; for American, the put and call of a strike are exercised at different times/prices → OTM strikes are favoured for directional and vol strategies since exercise is less of an issue. "
       "Market makers and professionals care more about a strategy's <b>volatility characteristics</b> (gamma, theta, vega) than direction. Still, everyone must know them: (a) they are the common language; a trader not knowing 'butterfly' is like a doctor not knowing 'aorta'; "
       "(b) market makers must quote <b>whole strategies</b>, not just puts and calls; strategy-pricing technology is still in its infancy, so brokers ask by phone/IM."),
      dd({"intu": "Teoride eşdeğer, pratikte likidite ve erken kullanım farkı yaratır.", "simple": "OTM tercih edilir: likit ve erken kullanımı az.",
          "use": "Aynı riski en ucuz ve en likit bacaklarla kurmak için.", "hook": "'Eşdeğer ama eşit değil: OTM'i kullan.'"},
         {"intu": "Equivalent in theory; in practice liquidity and early exercise make a difference.", "simple": "OTM preferred: liquid, less exercise risk.",
          "use": "To build the same risk with the cheapest, most liquid legs.", "hook": "'Equivalent, not equal: use OTM.'"})),
    C("sot-06-006", "atom", "93–94",
      ("Kâr/zarar (K/Z) grafiği nasıl çizilir? Kurallar nedir? 'Payoff diyagramı' ondan nasıl farklıdır?",
       "How do you draw a profit-and-loss (P/L) graph? What are the rules? How does a 'payoff diagram' differ?"),
      ("Kurallar: (1) Grafik strike'lar arasında <b>düz çizgilerden</b> oluşur. (2) Pozisyonun net maliyetini hesapla (opsiyon aldıysan negatif, prim sattıysan pozitif). (3) Strike'ların ayırdığı her bölgede vadedeki K/Z'yi hesapla. "
       "(4) Dayanak sıfırda ve sonsuzda K/Z'yi hesapla. (5) Her bölgede K/Z = vadedeki değer + başlangıç net maliyet (primi iskonto etmek gerekir ama yok sayılır). (6) Noktaları birleştir. Köşelerde süreksizlik olmamalı (kontrol). "
       "<b>Payoff diyagramı</b> aynı şekil ama başlangıç primi dahil değil; neye baktığından her zaman emin ol. Bu grafik ikinci doğa olmalı: greek'lerin zamanla nasıl evrileceğini, dayanağın nereye gitmesini istediğini, hedge'te nerede zorlanacağını gösterir.",
       "Rules: (1) The graph is <b>straight lines</b> between strikes. (2) Compute the net outlay (negative if you paid for options, positive if you sold premium). (3) Compute expiry P/L in each region between strikes. "
       "(4) Compute P/L at zero and at infinity. (5) In each region P/L = expiry value + initial net outlay (premium should be discounted but is ignored). (6) Connect the points. There should be no discontinuities at the vertices (a check). "
       "A <b>payoff diagram</b> has the same shape without the initial premium; always know which you're looking at. This graph must be second nature: it shows how the greeks evolve, where you want the underlying to go, and where hedging may be hard."),
      dd({"intu": "Vadede opsiyonlar parçalı doğrusal; her strike bir kırılma noktası.", "simple": "Bölge bölge değer hesapla, primi ekle, birleştir.",
          "steps": ["Strike'ları sırala → bölgeler.", "Her bölgede her bacağın içsel değeri.", "Topla + net prim.", "0 ve ∞'da kontrol, köşelerde süreklilik."],
          "use": "Herhangi bir çok bacaklı pozisyonun vade profilini kâğıtta hızla çizmek için.", "hook": "'Strike'lar arası düz çizgi.'"},
         {"intu": "At expiry options are piecewise linear; each strike is a kink.", "simple": "Value region by region, add premium, connect.",
          "steps": ["Sort strikes → regions.", "Intrinsic value of each leg in each region.", "Sum + net premium.", "Check at 0 and ∞, continuity at kinks."],
          "use": "To sketch the expiry profile of any multi-leg position on paper quickly.", "hook": "'Straight lines between strikes.'"})),
    C("sot-06-007", "diyagram", "94–95 (Şekil 6.1)",
      ("Çiz: 95 call 6,6'dan alındı, 100 call 3,1'den satıldı. Her bölgedeki K/Z nedir?",
       "Draw: buy the 95 call at 6.6, sell the 100 call at 3.1. What is the P/L in each region?"),
      ("Net maliyet −3,5. S < 95: iki call da 0 → K/Z <b>−3,5</b>. 95 < S < 100: değer \\(S - 95\\) → K/Z \\(S - 98{,}5\\). S > 100: değer \\((S - 95) - (S - 100) = 5\\) → K/Z <b>+1,5</b>. Başabaş 98,5; köşelerde süreklilik var.",
       "Net outlay −3.5. S < 95: both calls 0 → P/L <b>−3.5</b>. 95 < S < 100: value \\(S - 95\\) → P/L \\(S - 98.5\\). S > 100: value \\((S - 95) - (S - 100) = 5\\) → P/L <b>+1.5</b>. Breakeven 98.5; continuous at the kinks."),
      dd({"intu": "Call spread'in değeri 0 ile strike farkı (5) arasında; K/Z bunun 3,5 aşağı kaydırılmışı.", "simple": "−3,5 → +1,5, başabaş 98,5.",
          "steps": ["Net: \\(-6{,}6 + 3{,}1 = -3{,}5\\).", "S < 95: \\(-3{,}5\\).", "Arada: \\(S - 95 - 3{,}5\\).", "S > 100: \\(5 - 3{,}5 = 1{,}5\\)."],
          "use": "K/Z grafiği kurallarını en basit spread'de uygulamak için.", "hook": "'5 genişlik, 3,5 maliyet, 1,5 kâr.'"},
         {"intu": "A call spread is worth between 0 and the strike gap (5); P/L is that shifted down by 3.5.", "simple": "−3.5 → +1.5, breakeven 98.5.",
          "steps": ["Net: \\(-6.6 + 3.1 = -3.5\\).", "S < 95: \\(-3.5\\).", "Between: \\(S - 95 - 3.5\\).", "S > 100: \\(5 - 3.5 = 1.5\\)."],
          "use": "To apply the P/L-graph rules on the simplest spread.", "hook": "'5 wide, 3.5 cost, 1.5 profit.'"}), img="ex1"),
    C("sot-06-008", "varyasyon", "94–96 (Şekil 6.2)",
      ("Çiz: 2 adet 95 put long (2,1), 100 put short (4,4), 100 call short (4,5), 3 adet 110 call long (0,8), 1 hisse long (100). Net prim ve her bölgedeki K/Z nedir?",
       "Draw: long two 95 puts (2.1), short a 100 put (4.4), short a 100 call (4.5), long three 110 calls (0.8), long one share (100). What are the net premium and the P/L in each region?"),
      ("Net: \\(-2 \\times 2{,}1 + 4{,}4 + 4{,}5 - 3 \\times 0{,}8 - 100 = -98{,}7\\). S < 95: değer \\(2(95 - S) - (100 - S) + S = 90\\) → K/Z <b>−8,7</b>. 95–100: değer \\(-100 + 2S\\) → K/Z \\(2S - 198{,}7\\). "
       "100–110: değer \\(-(S - 100) + S = 100\\) → K/Z <b>+1,3</b>. S > 110: değer \\(-S + 100 + 3S - 330 + S = 3S - 230\\) → K/Z \\(3S - 328{,}7\\). Köşelerde (95: −8,7; 100 ve 110: 1,3) süreklilik var.",
       "Net: \\(-2 \\times 2.1 + 4.4 + 4.5 - 3 \\times 0.8 - 100 = -98.7\\). S < 95: value \\(2(95 - S) - (100 - S) + S = 90\\) → P/L <b>−8.7</b>. 95–100: value \\(-100 + 2S\\) → P/L \\(2S - 198.7\\). "
       "100–110: value \\(-(S - 100) + S = 100\\) → P/L <b>+1.3</b>. S > 110: value \\(-S + 100 + 3S - 330 + S = 3S - 230\\) → P/L \\(3S - 328.7\\). Continuous at the kinks (95: −8.7; 100 and 110: 1.3)."),
      dd({"intu": "Her bölgede sadece ITM bacaklar ve hisse sayılır; eğim = o bölgedeki net delta.", "simple": "Bölge eğimleri: 0, 2, 0, 3.",
          "steps": ["S < 95: put'lar ve hisse dengelenir → sabit 90.", "95–100: short put + hisse → eğim 2.", "100–110: short call + hisse → sabit 100.", "S > 110: 3 call + hisse − call → eğim 3."],
          "use": "Karmaşık bir kitabın vade profilini bölge eğimlerinden okumak için.", "hook": "'Eğim = bölgedeki net delta.'"},
         {"intu": "In each region only ITM legs and the stock count; the slope is that region's net delta.", "simple": "Region slopes: 0, 2, 0, 3.",
          "steps": ["S < 95: puts and stock offset → flat 90.", "95–100: short put + stock → slope 2.", "100–110: short call + stock → flat 100.", "S > 110: 3 calls + stock − call → slope 3."],
          "use": "To read a complex book's expiry profile from region slopes.", "hook": "'Slope = net delta in the region.'"}), img="ex2"),
    C("sot-06-009", "diyagram", "96–98 (Şekil 6.3–6.4)",
      ("Long call: maksimum kâr, maksimum zarar, başabaş ve vadedeki K/Z nedir? Zaman ve volatilite pozisyonu nasıl etkiler?",
       "Long call: maximum profit, maximum loss, breakeven and expiry P/L? How do time and volatility affect it?"),
      ("Maks kâr <b>sınırsız</b>; maks zarar <b>prim C</b>; başabaş \\(X + C\\). Vadede: \\(S < X\\) ise \\(-C\\), \\(S > X\\) ise \\(S - X - C\\). <b>Negatif theta</b>: vade yaklaştıkça değer vadedeki değerine 'çöker'. "
       "<b>Pozitif vega</b>: implied vol artınca değerlenir. Gerçekleşen vol artışı da iyidir: daha derin ITM şansı artar, OTM tarafındaki kayıp sınırlı → long call'a artan volatilite <b>sadece yardım eder</b>. (Şekildeki örnek: strike 100, prim 6,25 = σ %30, faiz 0, 100 gün.)",
       "Max profit <b>unlimited</b>; max loss <b>the premium C</b>; breakeven \\(X + C\\). At expiry: \\(-C\\) if \\(S < X\\), \\(S - X - C\\) if \\(S > X\\). <b>Negative theta</b>: the value 'collapses' towards its terminal value near expiry. "
       "<b>Positive vega</b>: gains as implied vol rises. Higher realized vol helps too: more chance of going deep ITM, while the OTM loss is capped → increased volatility <b>can only help</b> a long call. (Figure example: strike 100, premium 6.25 = σ 30%, zero rates, 100 days.)"),
      dd({"intu": "Sınırlı kayıp, açık kazanç: volatilite her zaman dost.", "simple": "Kayıp ≤ C, başabaş X + C.",
          "use": "Yükseliş görüşünü sınırlı riskle ifade etmek için temel yapı.", "hook": "'Long call: vol dost, zaman düşman.'"},
         {"intu": "Limited loss, open gain: volatility is always a friend.", "simple": "Loss ≤ C, breakeven X + C.",
          "use": "The base structure for a bullish view with limited risk.", "hook": "'Long call: vol is a friend, time an enemy.'"}), img="longcall"),
    C("sot-06-010", "zorlayici", "98",
      ("Long call ITM bittiğinde dayanağa göre ne kadar geride kalır? Strike seçimi bu geri kalmayı, riski ve deltayı nasıl etkiler? Kaldıraç neden 'baştan çıkarıcı bir tuzak'tır?",
       "When a long call expires ITM, by how much does it underperform the underlying? How does strike choice affect that, the risk and the delta? Why is leverage a 'seductive trap'?"),
      ("\\(S > X\\) ise long call dayanağın \\(X - S_0 + C\\) kadar gerisinde kalır: kaybın sınırlı olmasının cezası. Düşük strike → geri kalma azalır ama prim (risk) artar ve pozisyon dayanağa benzer, daha yükselişçi olur (delta artar). "
       "Strike ve başlangıç fiyatı sadece birbirine göre anlam taşır: düşük strike seçmek dayanağın yükselmesiyle aynı durum. Long call = long put + long hisse (parity). Düşük volatilite ortamında uzun vadeli call'lar hisse ikamesi olarak etkili: fiyat artışı + sonradan vol artışı. "
       "Kaldıraç strike'ın azalan fonksiyonu değil, artan: en çok kaldıraç için en OTM opsiyonu al; ama değersiz bitme riski artar → <b>baştan çıkarıcı tuzak</b>. 'Sınırlı kayıp' batmanın imkânsız olduğu anlamına gelmez: tüm yatırımı kaybedebilirsin; portfolio margin'le long opsiyon tutan market maker'lar implied vol ters giderse batabilir.",
       "If \\(S > X\\), a long call underperforms the underlying by \\(X - S_0 + C\\): the penalty for limited losses. A lower strike reduces the underperformance but raises the premium (risk) and makes the position more like the underlying, more bullish (higher delta). "
       "Strike and initial price only matter relative to each other: choosing a lower strike is like the underlying rising. Long call = long put + long stock (parity). In low-vol environments long-dated calls work well as stock substitutes: price gains plus any later vol rise. "
       "Leverage falls as the strike falls, so maximum leverage means the furthest OTM option, but that raises the chance of expiring worthless → a <b>seductive trap</b>. 'Limited losses' doesn't mean you can't go broke: you can lose your whole investment; market makers long options on portfolio margin can be bankrupted if implied vol moves far enough against them."),
      dd({"intu": "Kaldıraç kazanma olasılığını satın alarak değil, satarak elde edilir.", "simple": "Düşük strike: az geri kalma, çok prim. Yüksek strike: çok kaldıraç, çok sıfır.",
          "sym": [["X - S_0 + C", "ITM bitişte dayanağa göre geri kalma"]],
          "use": "Call ile hisse ikamesi yaparken doğru strike'ı ve büyüklüğü seçmek için.", "hook": "'Sınırlı kayıp ≠ batmaz.'"},
         {"intu": "Leverage is bought by selling away your probability of winning.", "simple": "Low strike: little lag, big premium. High strike: big leverage, many zeros.",
          "sym": [["X - S_0 + C", "underperformance vs the underlying if ITM"]],
          "use": "To pick the right strike and size when using calls as a stock substitute.", "hook": "'Limited loss ≠ can't go broke.'"})),
    C("sot-06-011", "kullanim", "98–100",
      ("Short call: K/Z özellikleri nedir? Call satmanın en iyi sebebi nedir ve ne zaman hisseyi açığa satmaktan daha az risklidir?",
       "Short call: what are its P/L characteristics? What is the best reason to sell a call, and when is it less risky than shorting the stock?"),
      ("Maks kâr prim C; maks zarar sınırsız; başabaş \\(X + C\\); vadede \\(S < X\\): C, \\(S > X\\): \\(X - S + C\\); negatif vega. İlginç olan ne yaptığı değil, neden yapıldığı. "
       "En iyi sebep: dayanakta short pozisyon almak isterken <b>implied volatilitenin yüksek</b> olması → yüklü prim. Implied genelde bir sebeple yüksektir; gerçekleşen vol de yüksekse short opsiyon hızla büyük zarara döner. "
       "Ama bilanço ya da önemli haber öncesi implied vol, gerçekleşen vol oynamadan ciddi yükselebilir: burada call satmak hisseyi açığa satmaktan <b>daha az riskli</b> olabilir; alınan prim hata payı verir (haberden sonra implied düşerse, dayanak yükselse bile kayıp azalır ya da biraz kâr kalır).",
       "Max profit C; max loss unlimited; breakeven \\(X + C\\); at expiry \\(S < X\\): C, \\(S > X\\): \\(X - S + C\\); negative vega. The interest is not what it does but why we'd do it. "
       "The best reason: <b>implied volatility is high</b> when we also want a short position → a significant premium. Implied is usually high for a reason; if realized vol is high too, a short option can quickly become a big loser. "
       "But before earnings or important news implied vol can rise sharply while realized does not move: then selling the call can be <b>less risky</b> than shorting stock, since the premium gives a margin of error (if implied drops after the news, even a higher underlying may leave a smaller loss or a small profit)."),
      dd({"intu": "Short call = yön görüşü + pahalı volatiliteyi satma; ikisi aynı anda haklı olmalı.", "simple": "Yüksek implied + düşüş görüşü → call sat.",
          "use": "Bilanço öncesi şişmiş implied vol'den yararlanarak yön pozisyonu kurmak için.", "hook": "'Pahalı vol'ü sat, yönü al.'"},
         {"intu": "A short call = a directional view + selling rich vol; both must be right together.", "simple": "High implied + bearish view → sell calls.",
          "use": "To build a directional position that harvests pre-earnings inflated implied vol.", "hook": "'Sell the rich vol, take the direction.'"}), img="shortput" if False else None),
    C("sot-06-012", "zorlayici", "100",
      ("Covered call (hisse long + call short) stratejisinde Sinclair'e göre neyin yanlış olduğunu üç maddede say.",
       "List Sinclair's three objections to the covered call (long stock + short call)."),
      ("Mantık: hisse strike'ı geçip elden giderse o seviyeden satmaya zaten razıyım; geçmezse primi toplarım ('temettü akışı yaratmak'). Sorunlar: (1) Short call + long dayanak = sentetik <b>short put</b>: bir araçla yapılabilecek işi iki araç ve iki işlem maliyetiyle yapıyorsun. "
       "(2) Fiyat strike'ı geçtiğinde hâlâ satmaya razı olacağını nereden biliyorsun? Karar ralliden önce verildi; ralliye yeni bilgi sebep olmuş olabilir ve bu bilgi kararını değiştirebilirdi. "
       "(3) <b>Temettü yaratmadın</b>: şirket temettüyü faaliyet nakdinden öder; bu ona hiç benzemez. Aslında put satmak istiyor olabilirsin; en azından bunu bilecek kadar akıllı, kabul edecek kadar dürüst ol.",
       "The logic: if the stock rallies through the strike and is called away I'd be happy to sell there; if not, I collect the premium ('creating a dividend stream'). Problems: (1) Short call + long underlying = a synthetic <b>short put</b>: two instruments and two sets of costs for what one could do. "
       "(2) How do you know you'll still want to sell when the price rises through the strike? The decision was made before the rally, which may have been caused by new information that would change it. "
       "(3) <b>You haven't created a dividend</b>: a company pays dividends from operating cash; this is nothing like it. You may actually want to sell a put; at least be smart enough to know it and honest enough to admit it."),
      dd({"intu": "Ambalajı değiştirmek riski değiştirmez: covered call bir short put'tur.", "simple": "Covered call = short put (+ ekstra maliyet).",
          "use": "Bir 'getiri artırıcı' ürünün gerçek risk profilini (short put) görmek için.", "hook": "'Covered call kılık değiştirmiş short put'tur.'"},
         {"intu": "Changing the wrapper doesn't change the risk: a covered call is a short put.", "simple": "Covered call = short put (+ extra costs).",
          "use": "To see the real risk (a short put) of a 'yield-enhancing' product.", "hook": "'A covered call is a short put in disguise.'"})),
    C("sot-06-013", "diyagram", "100–101 (Şekil 6.6)",
      ("Short put: K/Z özellikleri nedir? Zamanla nasıl evrilir? Strike yükseldikçe ne olur? Neden sigorta satmaya benzer?",
       "Short put: P/L characteristics? How does it evolve with time? What happens as the strike rises? Why is it like selling insurance?"),
      ("Maks kâr prim P; maks zarar \\(X - P\\) (dayanak sıfıra giderse); başabaş \\(X - P\\); vadede \\(S > X\\): P, \\(S < X\\): \\(S - X + P\\). <b>Pozitif theta</b> (değer içsel değere bu kez alttan yaklaşır), <b>negatif vega</b>. "
       "ITM bitişte dayanağa sahip olmaktan \\(S_0 - X + P\\) kadar iyi; dezavantajı S > X'te kârın P ile sınırlı olması. X arttıkça put ITM'e kayar: maks kâr artar, strateji daha yükselişçi (delta artar) ve daha riskli. "
       "Sigorta şirketi gibi önce para alır, sonra ödememeyi umarsın; bazen kayıp primi çok aşar. Birçok piyasada aşağı hareketler yukarıdakinden çok daha hızlıdır → dikkatli uygula; yine de her işlem için razı olacağın bir fiyat olmalı.",
       "Max profit P; max loss \\(X - P\\) (if the underlying goes to zero); breakeven \\(X - P\\); at expiry \\(S > X\\): P, \\(S < X\\): \\(S - X + P\\). <b>Positive theta</b> (the value approaches intrinsic from below this time), <b>negative vega</b>. "
       "If ITM it beats owning the underlying by \\(S_0 - X + P\\); the downside is profits capped at P above X. As X rises the put moves ITM: max profit rises, the strategy gets more bullish (higher delta) and riskier. "
       "Like an insurer you take money first and hope not to pay; sometimes losses greatly exceed the premium. In many markets moves down are much faster than up → use with caution; still, there should always be a price at which you'd trade."),
      dd({"intu": "Küçük ve sık kazanç, nadir ve büyük kayıp: sigortacının iş modeli.", "simple": "Kâr ≤ P, kayıp X − P'ye kadar.",
          "use": "Çöküş riskini fiyatlayarak put satmak; prim yeterince yüksekse.", "hook": "'Put satan sigortacıdır.'"},
         {"intu": "Small, frequent gains and rare, large losses: the insurer's business model.", "simple": "Profit ≤ P, loss up to X − P.",
          "use": "To sell puts when the premium adequately pays for crash risk.", "hook": "'Selling puts is being the insurer.'"}), img="shortput"),
    C("sot-06-014", "kullanim", "101–102",
      ("ABC hissesi 100$, sen en fazla 92$ vermeye razısın. 95 put'u 3,50'den satarsan ne olur? Bu stratejinin iki riski nedir?",
       "ABC stock is at $100 and you'd pay at most $92. What happens if you sell the 95 put for 3.50? What are the two risks of this strategy?"),
      ("Vadede hisse 95'in altındaysa 95$ ödersin ama primi zaten aldın → efektif alış \\(95 - 3{,}5 = 91{,}5\\$\\), analizine göre kelepir. 95'in üstündeyse yine 3,50 prim kalır. Hisseyi gerçekten almak istediğinde short put düşük riskli bir işlem olabilir. "
       "Riskler: (1) Hisseyi strike'ın altına düşüren haber temel görüşünü de değiştirebilir, artık almak istemezsin ama <b>yeniden değerlendirme hakkını sattın</b>. (2) <b>Fazla haklı</b> çıkabilirsin: hisse 200$'a giderse sadece 3,50 alırsın; başlangıç değerlemen 8$ düşük diye %100'lük artışı kaçırmak zayıf bir teselli.",
       "If the stock is below 95 at expiry you pay $95, but you already have the premium → effective purchase \\(95 - 3.5 = \\$91.5\\), a bargain by your analysis. Above 95 you still keep the 3.50. When you actually want to buy the stock, a short put can be low risk. "
       "Risks: (1) The news that drops the stock below the strike may also change your fundamental view, so you no longer want it, but you've <b>sold your right to reevaluate</b>. (2) You may be <b>too right</b>: if the stock goes to $200 you collect only 3.50; missing a 100% rise because your valuation was $8 too low is scant consolation."),
      dd({"intu": "Put satmak, istediğin fiyattan limit emir koyup bunun için para almak gibi; ama emri geri çekemezsin.", "simple": "Efektif alış = strike − prim = 91,5.",
          "steps": ["Prim al: +3,5.", "S < 95: hisseyi 95'ten al → net 91,5.", "S > 95: hisse yok, +3,5."],
          "use": "Hedef fiyattan hisse biriktirmek için put satma stratejisini doğru boyutlandırmak için.", "hook": "'Ücretli limit emir, geri alınamaz.'"},
         {"intu": "Selling a put is like placing a paid limit order at your target price, except you can't cancel it.", "simple": "Effective buy = strike − premium = 91.5.",
          "steps": ["Collect premium: +3.5.", "S < 95: buy at 95 → net 91.5.", "S > 95: no stock, +3.5."],
          "use": "To size a put-selling plan for accumulating stock at a target price.", "hook": "'A paid limit order you can't cancel.'"})),
    C("sot-06-015", "atom", "102–103 (Şekil 6.7)",
      ("Long put: K/Z özellikleri nedir? Neden sigorta almaya benzer? Strike seçimi neyi değiştirir?",
       "Long put: P/L characteristics? Why is it like buying insurance? What does strike choice change?"),
      ("Maks kâr \\(X - P\\); maks zarar prim P; başabaş \\(X - P\\); vadede \\(S > X\\): \\(-P\\), \\(S < X\\): \\(X - S - P\\). Negatif theta, pozitif vega. "
       "Sigorta almaya denk: strike ne kadar OTM ise prim o kadar düşük, ama sigortanın değer kazanması için dayanak hareketinin o kadar uç olması gerekir.",
       "Max profit \\(X - P\\); max loss the premium P; breakeven \\(X - P\\); at expiry \\(S > X\\): \\(-P\\), \\(S < X\\): \\(X - S - P\\). Negative theta, positive vega. "
       "Equivalent to buying insurance: the further OTM the strike, the lower the premium, and the more extreme the move must be for the insurance to pay."),
      dd({"intu": "Muafiyeti yüksek sigorta ucuzdur; OTM put yüksek muafiyetli poliçe.", "simple": "Kayıp ≤ P, başabaş X − P.",
          "use": "Portföy koruması için strike'ı 'ne kadar kaybı kendim taşırım' sorusuyla seçmek için.", "hook": "'OTM put = yüksek muafiyetli poliçe.'"},
         {"intu": "High-deductible insurance is cheap; an OTM put is a high-deductible policy.", "simple": "Loss ≤ P, breakeven X − P.",
          "use": "To choose a protective strike by asking 'how much loss do I carry myself?'.", "hook": "'OTM put = high-deductible policy.'"})),
    C("sot-06-016", "atom", "103–105 (Şekil 6.8–6.11)",
      ("Long call spread: K/Z formülleri nedir? Theta ve vegası neden işaret değiştirir? Ne zaman uygundur?",
       "Long call spread: what are the P/L formulas? Why do its theta and vega change sign? When is it appropriate?"),
      ("Call al, daha yüksek strike'lı call sat ('long' çünkü prim long). Maks kâr \\(X_2 - X_1 - C(X_1) + C(X_2)\\); maks zarar spread primi \\(C(X_1) - C(X_2)\\); başabaş \\(X_1 + C(X_1) - C(X_2)\\). "
       "Genelde iki OTM strike ya da ATM + OTM ile kurulur → vadeye yaklaştıkça değer kaybeder, long vega. Ama genelde theta <b>işaret değiştirir</b>: dayanak long strike yakınında negatif, short strike yakınında pozitif; arada sıfır → tek bir theta sayısı zaman bağımlılığını tam vermez. "
       "Spread vadedeki değerine dayanağın yerine göre farklı taraflardan yaklaşır. Vega da işaret değiştirir; vega profili dayanağa göre izlenmeli. Long call'un daha düşük riskli, daha düşük ödüllü versiyonu: dayanağın yükselmesini ama <b>çok fazla değil</b> beklerken ('çok' volatiliteye göre okunmalı).",
       "Buy a call, sell a higher-strike call ('long' because long premium). Max profit \\(X_2 - X_1 - C(X_1) + C(X_2)\\); max loss the spread premium \\(C(X_1) - C(X_2)\\); breakeven \\(X_1 + C(X_1) - C(X_2)\\). "
       "Usually built with two OTM strikes or ATM + OTM → loses value towards expiry, long vega. But in general theta <b>changes sign</b>: negative near the long strike, positive near the short strike, zero in between → a single theta number misses the time dependence. "
       "The spread approaches its terminal value from different sides depending on spot. Vega changes sign too; track vega as a function of spot. A lower-risk, lower-reward long call: for expecting a rally, but <b>not too much</b> ('much' relative to volatility)."),
      dd({"intu": "Spread, hangi strike'a yakınsan o opsiyon gibi davranır: long strike'ta long opsiyon, short strike'ta short opsiyon.", "simple": "Ucuzlatılmış call, sınırlı kâr; greek'ler spot'a göre işaret değiştirir.",
          "use": "Hedefli bir yükseliş görüşünü ucuza ifade etmek ve risk raporunda greek'leri spot senaryolarıyla izlemek için.", "hook": "'Long strike'ta theta öder, short strike'ta theta alır.'"},
         {"intu": "A spread behaves like whichever strike you're near: a long option at the long strike, a short option at the short strike.", "simple": "A cheapened call with capped profit; greeks flip sign with spot.",
          "use": "To express a targeted bullish view cheaply and monitor greeks by spot scenario.", "hook": "'Pays theta at the long strike, earns it at the short.'"})),
    C("sot-06-017", "atom", "106",
      ("Long put spread'in K/Z formülleri nedir? 'Long prim ama short dayanak/vol' durumu neden kafa karıştırır?",
       "What are the long put spread's P/L formulas? Why can 'long premium but short underlying/vol' be confusing?"),
      ("Put al, daha düşük strike'lı put sat. Maks kâr \\(X_2 - X_1 - P(X_2) + P(X_1)\\); maks zarar \\(P(X_2) - P(X_1)\\); başabaş \\(X_2 - P(X_2) + P(X_1)\\). Vadede: \\(S < X_1\\): maks kâr; \\(X_1 < S < X_2\\): \\(X_2 - S - P(X_2) + P(X_1)\\); \\(S > X_2\\): \\(-P(X_2) + P(X_1)\\). "
       "Opsiyon pozisyonlarına tipik: <b>prim long</b> olup dayanakta ve volatilitede short olmak mümkün; karışıklık için bir yer daha.",
       "Buy a put, sell a lower-strike put. Max profit \\(X_2 - X_1 - P(X_2) + P(X_1)\\); max loss \\(P(X_2) - P(X_1)\\); breakeven \\(X_2 - P(X_2) + P(X_1)\\). At expiry: \\(S < X_1\\): max profit; \\(X_1 < S < X_2\\): \\(X_2 - S - P(X_2) + P(X_1)\\); \\(S > X_2\\): \\(-P(X_2) + P(X_1)\\). "
       "Typical of options: you can be <b>long premium</b> yet short the underlying and vol; another place for confusion."),
      dd({"intu": "'Long' kelimesi primin yönünü söyler, riskin yönünü değil.", "simple": "Put spread = call spread'in aşağı yönlü aynası.",
          "use": "Ölçülü düşüş görüşü ya da ucuzlatılmış portföy koruması için.", "hook": "'Long prim ≠ long risk.'"},
         {"intu": "'Long' tells you the premium's direction, not the risk's.", "simple": "A put spread is the downside mirror of a call spread.",
          "use": "For a measured bearish view or cheaper portfolio protection.", "hook": "'Long premium ≠ long risk.'"})),
    C("sot-06-018", "diyagram", "106–108 (Şekil 6.13)",
      ("Risk reversal (put al, daha yüksek strike'lı call sat): K/Z özellikleri, greek'leri ve kullanımı nedir?",
       "Risk reversal (buy a put, sell a higher-strike call): P/L characteristics, greeks and uses?"),
      ("Maks kâr \\(X_1 - P(X_1) + C(X_2)\\); maks zarar sınırsız. Strike'lar arasında yatay ve genelde sıfır maliyetli seçildiği için tek başabaş yok. Vadede \\(S < X_1\\): \\(X_1 - S - P(X_1) + C(X_2)\\); arada \\(-P(X_1) + C(X_2)\\); \\(S > X_2\\): \\(X_2 - S - P(X_1) + C(X_2)\\). "
       "Dayanağa eşit uzaklıkta strike'larla theta ve vega ≈ 0; dayanak put'a düşerse negatif theta/pozitif vega (long put gibi), call'a çıkarsa pozitif theta/negatif vega (short call gibi). "
       "Hisse açığa satmaya benzer: büyük hareketlere katılır, küçüklere kayıtsız. Mevcut dayanak pozisyonunu hedge etmek için sık kullanılır: put almak yeterli ama call satmak maliyeti azaltır (yukarı katılımı sınırlama pahasına). <b>Sıfır maliyetli risk reversal</b>, çalışanlara verilen kısıtlı hisseyi hedge etmenin yaygın yolu.",
       "Max profit \\(X_1 - P(X_1) + C(X_2)\\); max loss unlimited. No single breakeven since the payoff is flat between strikes, often chosen for zero net cost. At expiry \\(S < X_1\\): \\(X_1 - S - P(X_1) + C(X_2)\\); between \\(-P(X_1) + C(X_2)\\); \\(S > X_2\\): \\(X_2 - S - P(X_1) + C(X_2)\\). "
       "With strikes equidistant from spot, theta and vega ≈ 0; if spot falls to the put, negative theta/positive vega (like a long put); if it rallies to the call, positive theta/negative vega (like a short call). "
       "Similar to being short stock: participates in big moves, indifferent to small ones. Often used to hedge an existing underlying position: buying a put works, but selling a call cuts the cost (at the expense of capping upside). A <b>zero-cost risk reversal</b> is a common way to hedge restricted employee stock."),
      dd({"intu": "Hisse + risk reversal = collar: aşağıda taban, yukarıda tavan, arada hisse.", "simple": "Long put + short call = sınırlı short hisse.",
          "use": "Satılamayan ya da satılmak istenmeyen hisse bloklarını sıfır maliyetle korumak için (collar).", "hook": "'Put al, call sat, maliyeti sıfırla.'"},
         {"intu": "Stock + risk reversal = a collar: a floor below, a cap above, stock in between.", "simple": "Long put + short call = bounded short stock.",
          "use": "To protect stock blocks that can't or shouldn't be sold, at zero cost (a collar).", "hook": "'Buy the put, sell the call, zero the cost.'"}), img="rr"),
    C("sot-06-019", "diyagram", "108–109 (Şekil 6.14–6.15)",
      ("Long straddle: K/Z özellikleri, başabaş noktaları, greek'leri nedir? Neden en basit vol stratejisidir ve bazı piyasalarda neden en önemli fiyattır?",
       "Long straddle: P/L characteristics, breakevens, greeks? Why is it the simplest vol strategy, and why is it the most important price in some markets?"),
      ("Aynı strike'tan put ve call al. Maks kâr sınırsız; maks zarar \\(C + P\\); başabaş \\(X - (C + P)\\) ve \\(X + (C + P)\\); vadede \\(|S - X| - (C + P)\\). Negatif theta (hareket gerekir, hareket zaman ister; zaman geçtikçe yeterli hareket şansı azalır), pozitif vega. "
       "Öncelikle volatilite oyunu olan en basit strateji: yön umursanmaz, sadece hareket. Genelde ATM strike ile kurulur. Faiz ve emtia ürünlerinin çoğunda straddle'ın güncel değeri market maker'ın bilmesi gereken <b>en önemli şey</b>: piyasanın volatilite vekili.",
       "Buy a put and a call at the same strike. Max profit unlimited; max loss \\(C + P\\); breakevens \\(X - (C + P)\\) and \\(X + (C + P)\\); at expiry \\(|S - X| - (C + P)\\). Negative theta (we need movement, which takes time; as time passes there's less chance of enough movement), positive vega. "
       "The simplest strategy that is primarily a volatility play: direction doesn't matter, only movement. Usually struck ATM. In many rate and commodity products the straddle's current value is the <b>most important thing</b> a market maker must know: the market's proxy for volatility."),
      dd({"intu": "Straddle fiyatı = piyasanın vadeye kadar beklediği mutlak hareket (≈ 0,8 σ√t S).", "simple": "Hareket et de nereye olursa olsun.",
          "sym": [["C + P", "straddle primi = başabaş için gereken hareket"]],
          "use": "Bilanço/karar öncesi 'piyasa ne kadar hareket fiyatlıyor?' sorusunu straddle fiyatından okumak için.", "hook": "'Straddle = fiyatlanmış hareket.'"},
         {"intu": "The straddle price = the absolute move the market expects to expiry (≈ 0.8 σ√t S).", "simple": "Move, anywhere.",
          "sym": [["C + P", "straddle premium = the move needed to break even"]],
          "use": "To read 'how big a move is priced?' from the straddle before earnings/decisions.", "hook": "'Straddle = the priced move.'"}), img="straddle"),
    C("sot-06-020", "diyagram", "109–110 (Şekil 6.16)",
      ("Long strangle ve 'guts' nedir? Strangle'ın straddle'dan farkı nedir?",
       "What are a long strangle and a 'guts'? How does a strangle differ from a straddle?"),
      ("Strangle: put ve daha yüksek strike'lı call al (genelde OTM put + OTM call). Maks kâr sınırsız; maks zarar \\(P(X_1) + C(X_2)\\); başabaş \\(X_1 - (C + P)\\) ve \\(X_2 + (C + P)\\); strike'lar arasında K/Z \\(-P(X_1) - C(X_2)\\). "
       "Zaman ve vol profili straddle gibi; fark: kâr için <b>daha büyük hareket</b> gerekir, karşılığında prim daha düşük. <b>Guts</b>: ITM call ve ITM put ile kurulan strangle; nadir kullanılır, ITM opsiyonlar daha az likit olduğundan işlem maliyeti yüksek.",
       "Strangle: buy a put and a higher-strike call (usually an OTM put + OTM call). Max profit unlimited; max loss \\(P(X_1) + C(X_2)\\); breakevens \\(X_1 - (C + P)\\) and \\(X_2 + (C + P)\\); between strikes P/L \\(-P(X_1) - C(X_2)\\). "
       "Time and vol profile like a straddle; the difference: a <b>bigger move</b> is needed, compensated by a smaller premium. <b>Guts</b>: a strangle with an ITM call and ITM put; rarely used, costlier to trade since ITM options are less liquid."),
      dd({"intu": "Strangle = ucuzlatılmış straddle; ucuzluk, ortada geniş bir ölü bölgeyle ödenir.", "simple": "Daha az prim, daha büyük hareket gerek.",
          "use": "Çok büyük hareket (kuyruk) beklentisini ucuza ifade etmek için.", "hook": "'Strangle: ucuz bilet, uzak hedef.'"},
         {"intu": "A strangle = a cheapened straddle; the discount is paid with a wide dead zone in the middle.", "simple": "Less premium, bigger move needed.",
          "use": "To express a very-big-move (tail) view cheaply.", "hook": "'Strangle: cheap ticket, distant target.'"}), img="strangle"),
    C("sot-06-021", "diyagram", "110–111 (Şekil 6.17)",
      ("Long call butterfly: nasıl kurulur, K/Z formülleri, greek'leri nedir? Short straddle'a göre avantaj ve dezavantajları?",
       "Long call butterfly: how is it built, what are its P/L formulas and greeks? Advantages and disadvantages vs a short straddle?"),
      ("Bir call al, daha yüksek strike'tan iki call sat, daha da yüksek strike'tan bir call al (put'la da kurulur); iki call spread'in farkı; strike'lar genelde eşit aralıklı. Prim \\(C(X_1) - 2C(X_2) + C(X_3)\\) = maks zarar; maks kâr \\(X_2 - X_1 - \\text{prim}\\); "
       "başabaş \\(X_1 + \\text{prim}\\) ve \\(X_3 - \\text{prim}\\); vadede \\(X_1 < S < X_2\\): \\(S - X_1 - \\text{prim}\\), \\(X_2 < S < X_3\\): \\(X_3 - S - \\text{prim}\\), dışında \\(-\\text{prim}\\). Theta ve vega işaret değiştirir: kanatlarda negatif theta/long vega, short strike'larda pozitif theta/short vega. "
       "Genelde short vol pozisyonu olarak kullanılır ama short straddle'ın aksine <b>aşağı riski sınırlı</b>. Dezavantajlar: potansiyel kâr düşük; uygun strike her zaman yok; daha çok opsiyon → işlem maliyeti yüksek.",
       "Buy a call, sell two higher-strike calls, buy one still-higher call (puts work too); the difference of two call spreads; strikes usually equally spaced. Premium \\(C(X_1) - 2C(X_2) + C(X_3)\\) = max loss; max profit \\(X_2 - X_1 - \\text{premium}\\); "
       "breakevens \\(X_1 + \\text{premium}\\) and \\(X_3 - \\text{premium}\\); at expiry \\(X_1 < S < X_2\\): \\(S - X_1 - \\text{premium}\\), \\(X_2 < S < X_3\\): \\(X_3 - S - \\text{premium}\\), outside \\(-\\text{premium}\\). Theta and vega flip sign: negative theta/long vega in the wings, positive theta/short vega at the short strikes. "
       "Typically used as a short-vol position but, unlike a short straddle, with <b>limited downside</b>. Disadvantages: lower potential profit; suitable strikes not always available; more options → higher costs."),
      ex=("Kitapta \\(X_2 < S < X_3\\) bölgesi '\\(S + X_3 - \\text{premium}\\)' diye yazılmış; doğrusu \\(X_3 - S - \\text{premium}\\) (Şekil 6.17 ile tutarlı olan bu).",
          "The book writes the \\(X_2 < S < X_3\\) region as '\\(S + X_3 - \\text{premium}\\)'; it should be \\(X_3 - S - \\text{premium}\\) (consistent with Figure 6.17)."),
      d=dd({"intu": "Butterfly = 'dayanak burada kalacak' bahsinin sigortalı hali: short straddle + kanatlarda koruma.", "simple": "Ortada çadır, kenarlarda küçük sabit kayıp.",
            "use": "Belirli bir seviyede sabitlenme (pin) beklentisini sınırlı riskle trade etmek için.", "hook": "'Kelebek: kanatlı short straddle.'"},
           {"intu": "A butterfly = an insured 'it'll stay here' bet: a short straddle with wing protection.", "simple": "A tent in the middle, a small fixed loss outside.",
            "use": "To trade an expected pin at a level with limited risk.", "hook": "'Butterfly: a short straddle with wings.'"}), img="fly"),
    C("sot-06-022", "denklem", "111–112",
      ("Iron butterfly nedir ve neden 'short iron butterfly' long butterfly ile aynı payoff'a sahiptir? Neden tercih edilebilir?",
       "What is an iron butterfly, and why does a 'short iron butterfly' have the same payoff as a long butterfly? Why might it be preferred?"),
      ("Butterfly payoff'u, ama <b>OTM opsiyonlarla</b>: long OTM put + short straddle + long OTM call (= long strangle + short straddle = call spread ile put spread'in farkı). Bu pozisyon prim short olduğu için '<b>short</b> iron butterfly' denir → "
       "short iron butterfly = long butterfly payoff'u (karışıklık için bir yer daha). Tercih sebebi: OTM opsiyonların likiditesi aynı strike'ın ITM opsiyonundan genelde yüksek → giriş işlem maliyeti düşük.",
       "A butterfly payoff built from <b>OTM options</b>: long OTM put + short straddle + long OTM call (= long strangle + short straddle = the difference of a call spread and a put spread). Being short premium it is a '<b>short</b> iron butterfly' → "
       "short iron butterfly = the long butterfly's payoff (more room for confusion). Preferred because OTM options are usually more liquid than the same-strike ITM option → lower entry costs."),
      dd({"intu": "Parity sayesinde aynı payoff farklı bacaklarla kurulur; likit olanı seç.", "simple": "Iron fly = strangle al + straddle sat.",
          "use": "Butterfly riskini en likit (OTM) strike'larla kurmak için.", "hook": "'Short iron fly = long fly.'"},
         {"intu": "Thanks to parity the same payoff can be built from different legs; pick the liquid ones.", "simple": "Iron fly = buy strangle + sell straddle.",
          "use": "To build butterfly risk with the most liquid (OTM) strikes.", "hook": "'Short iron fly = long fly.'"})),
    C("sot-06-023", "diyagram", "112–113 (Şekil 6.18)",
      ("Long call condor nedir, K/Z formülleri nedir? Butterfly ile ilişkisi ve iron condor nedir?",
       "What is a long call condor and its P/L formulas? How does it relate to the butterfly, and what is an iron condor?"),
      ("Call al, daha yüksek strike'tan call sat, daha yüksekten bir call daha sat, en yüksekten call al (eşit aralıklı). Prim \\(C(X_1) - C(X_2) - C(X_3) + C(X_4)\\) = maks zarar; maks kâr \\(X_2 - X_1 - \\text{prim}\\); başabaş \\(X_1 + \\text{prim}\\), \\(X_4 - \\text{prim}\\). "
       "Vadede \\(X_2 < S < X_3\\) düz maks kâr; \\(X_3 < S < X_4\\): \\(X_4 - S - \\text{prim}\\). Zaman/vol profili butterfly'a benzer: condor'un butterfly'a ilişkisi strangle'ın straddle'a ilişkisi gibi, aynı strateji daha çok strike'a yayılmış. "
       "<b>Iron condor</b> (OTM opsiyonlarla): long put, daha yüksek strike'tan short put, daha yüksekten short call, en yüksekten long call = short put spread + short call spread = long strangle + daha 'dar' short strangle.",
       "Buy a call, sell a higher-strike call, sell a still-higher call, buy the highest (equally spaced). Premium \\(C(X_1) - C(X_2) - C(X_3) + C(X_4)\\) = max loss; max profit \\(X_2 - X_1 - \\text{premium}\\); breakevens \\(X_1 + \\text{premium}\\), \\(X_4 - \\text{premium}\\). "
       "At expiry flat max profit for \\(X_2 < S < X_3\\); \\(X_3 < S < X_4\\): \\(X_4 - S - \\text{premium}\\). Time/vol profile like a butterfly: the condor relates to the butterfly as the strangle to the straddle, the same strategy stretched over more strikes. "
       "<b>Iron condor</b> (with OTM options): long put, short higher put, short higher call, long highest call = short put spread + short call spread = long strangle + a 'tighter' short strangle."),
      ex=("Kitapta \\(X_3 < S < X_4\\) bölgesi '\\(S + X_4 - \\text{premium}\\)' diye yazılmış; doğrusu \\(X_4 - S - \\text{premium}\\).",
          "The book writes the \\(X_3 < S < X_4\\) region as '\\(S + X_4 - \\text{premium}\\)'; it should be \\(X_4 - S - \\text{premium}\\)."),
      d=dd({"intu": "Condor = geniş tepeli kelebek: tek bir seviye değil, bir bant tahmini.", "simple": "Ortada düz plato, kenarlarda sınırlı kayıp.",
            "use": "Dayanağın bir bantta kalacağı görüşünü sınırlı riskle trade etmek için (iron condor).", "hook": "'Condor = bantlı kelebek.'"},
           {"intu": "A condor = a flat-topped butterfly: a range forecast, not a single level.", "simple": "A flat plateau in the middle, limited loss outside.",
            "use": "To trade a range-bound view with limited risk (iron condor).", "hook": "'Condor = butterfly with a range.'"}), img="condor"),
    C("sot-06-024", "diyagram", "113–114 (Şekil 6.19)",
      ("1'e 2 call ratio spread (bir call al, daha yüksek strike'tan iki call sat): K/Z özellikleri nedir? Neden 'alıp' short vega olunabilir ve bu nasıl istismar edilir?",
       "A 1-by-2 call ratio spread (buy one call, sell two higher): what are its P/L characteristics? Why can you 'buy' it and be short vega, and how is that exploited?"),
      ("Alınan ve satılan opsiyon sayısı eşit değil. Strike ve volatiliteye göre kredi ya da borçla kurulabilir → 'long/short' etiketi daha da karışık. Maks kâr \\(X_2 - X_1 - C(X_1) + 2C(X_2)\\); maks zarar <b>sınırsız</b>. "
       "Bir ya da iki başabaş: alt başabaş, pozisyon borçla girildiyse alt strike + maliyet (krediyle girildiyse yok); üst başabaş \\(2X_2 - X_1 - C(X_1) + 2C(X_2)\\). Vadede \\(S > X_2\\): \\(2X_2 - X_1 - S - C(X_1) + 2C(X_2)\\). "
       "Prim ödeyerek net <b>short opsiyon</b> olabilirsin → strateji 'alınıp' short vega olunur. Volatilite hızla yükselirken herkes ne bulursa almaya çalışır; dikkatsiz biri ratio spread alıp kendini short vol bulabilir (açık artırmada elektronikten çok daha olası). "
       "Strike'lara göre long ya da short vega/theta olabilir; en iyi <b>bir kanadı eksik butterfly</b> olarak düşünülür, call spread'den çok butterfly gibi davranır.",
       "Unequal numbers bought and sold. Depending on strikes and vol it can be a credit or a debit → 'long/short' labels get even more confusing. Max profit \\(X_2 - X_1 - C(X_1) + 2C(X_2)\\); max loss <b>unlimited</b>. "
       "One or two breakevens: the lower one, if entered for a debit, is the lower strike plus the cost (none if entered for a credit); the upper is \\(2X_2 - X_1 - C(X_1) + 2C(X_2)\\). At expiry \\(S > X_2\\): \\(2X_2 - X_1 - S - C(X_1) + 2C(X_2)\\). "
       "You can pay premium yet be net <b>short options</b> → you 'buy' it and are short vega. When vol is spiking everyone tries to buy anything; a careless trader can buy a ratio spread and find himself short vol (far likelier in open outcry than electronically). "
       "Depending on strikes it can be long or short vega/theta; best thought of as <b>a butterfly with a missing wing</b>, behaving more like a butterfly than a call spread."),
      ex=("Kitapta örnek şekil 'Şekil 7.20' diye anılır; kastedilen Şekil 6.19. \\(S > X_2\\) bölgesi '\\(S - X_1 + 2X_2 \\ldots\\)' diye yazılmış; doğrusu \\(2X_2 - X_1 - S + \\ldots\\) (iki short call yüzünden eğim −1).",
          "The book refers to 'Figure 7.20'; it means Figure 6.19. The \\(S > X_2\\) region is printed as '\\(S - X_1 + 2X_2 \\ldots\\)'; it should be \\(2X_2 - X_1 - S + \\ldots\\) (slope −1 from the two short calls)."),
      d=dd({"intu": "Opsiyon sayılarını say: net short opsiyon = short vol, primi kim öderse ödesin.", "simple": "1×2 = kanadı eksik butterfly; yukarıda sınırsız risk.",
            "use": "Ratio spread fiyatlarken ve alırken net vega işaretini kontrol etmek için.", "hook": "'Prim ödedin diye long vol değilsin.'"},
           {"intu": "Count the options: net short options = short vol, whoever pays the premium.", "simple": "1×2 = butterfly missing a wing; unlimited risk above.",
            "use": "To check the net vega sign when pricing or buying a ratio spread.", "hook": "'Paying premium doesn't make you long vol.'"}), img="ratio"),
    C("sot-06-025", "diyagram", "114–115 (Şekil 6.20)",
      ("Ladder nedir? Ratio spread ile ilişkisi nedir?", "What is a ladder? How does it relate to the ratio spread?"),
      ("Bir opsiyon al, daha OTM bir tane sat, daha da OTM bir tane daha sat (ör. 100/105/110 call ladder). Ratio spread kanadı eksik bir butterfly ise ladder <b>kanadı eksik bir condor</b>: ortada plato, yukarıda (call ladder'da) sınırsız risk.",
       "Buy an option, sell one further OTM and another even further OTM (e.g. the 100/105/110 call ladder). If the ratio spread is a butterfly missing a wing, the ladder is <b>a condor missing a wing</b>: a plateau in the middle, unlimited risk above (for a call ladder)."),
      dd({"intu": "Ladder, condor'un koruyucu dış kanadını satıp parayı cebe koymak.", "simple": "Ladder = kanatsız condor.",
          "use": "Ölçülü yükseliş beklentisinde ucuz yapı; ama sert ralli riskinin farkında olarak.", "hook": "'Ratio = kanatsız kelebek, ladder = kanatsız condor.'"},
         {"intu": "A ladder sells the condor's protective outer wing and pockets the money.", "simple": "Ladder = condor without a wing.",
          "use": "A cheap structure for a measured rally, aware of sharp-rally risk.", "hook": "'Ratio = wingless fly, ladder = wingless condor.'"}), img="ladder"),
    C("sot-06-026", "zorlayici", "115",
      ("Calendar spread nedir? Straddle calendar'ı neden kurulur? Sinclair calendar'ları neden tehlikeli bulur (üç sebep)?",
       "What is a calendar spread? Why put on a straddle calendar? Why does Sinclair find calendars dangerous (three reasons)?"),
      ("Bir ayda opsiyonlar ve başka bir ayda dengeleyici pozisyon. Örnek: ön ayda long straddle, sonraki ayda short straddle → kısa vadeli volatilitenin uzun vadeliden büyük olacağı beklentisi. Farklı vadeler yüzünden payoff diyagramı çizilemez; deneyimle her ayın davranışından çıkarılır. "
       "Tehlikeler: (1) Farklı vadeler için eşit geçerli vol tahmini yapmak zor; tek bir ayda farklı strike'lar arası ilişki, farklı aylar arasındakinden çok daha güçlü. (2) Farklı aylarda farklı şeyler olur (hasat, temettü, ekonomik veri, hava, bilanço) → farklı ayları spread'in parçası değil <b>farklı şeyler</b> olarak düşünmek daha güvenli. "
       "(3) Ön ay vadesi dolunca artık spread değil <b>düz pozisyon</b> kalır; bunu planla.",
       "Options in one month and an offsetting position in another. Example: long the front-month straddle, short a later-month straddle → expecting short-term vol above long-term vol. With different expiries no payoff diagram can be drawn; with experience you infer it from each month's behavior. "
       "Dangers: (1) It's hard to make a vol forecast equally valid for different expiries; the relation between strikes within one month is far stronger than between months. (2) Different things happen in different months (crops, dividends, data, weather, earnings) → safer to treat months as <b>different things</b>, not legs of a spread. "
       "(3) When the front month expires you have an <b>outright position</b>, not a spread; plan for it."),
      dd({"intu": "Calendar iki ayrı vol görüşünü tek bir 'spread' gibi göstermek; aslında iki ayrı risk.", "simple": "Farklı vadeler = farklı ürünler.",
          "use": "Vade yapısı trade'lerinde her vadeyi ayrı risk olarak yönetmek ve ön ay vadesini önceden planlamak için.", "hook": "'Calendar spread değil, iki pozisyon.'"},
         {"intu": "A calendar dresses two separate vol views up as one 'spread'; really it's two risks.", "simple": "Different expiries = different products.",
          "use": "To manage each expiry separately in term-structure trades and plan the front-month expiry ahead.", "hook": "'A calendar isn't a spread, it's two positions.'"})),
    C("sot-06-027", "denklem", "115",
      ("Conversion ve reversal nedir? Formüllerini yaz. Riskleri nedir ve neden kullanılır?",
       "What are a conversion and a reversal? Write them out. What is their risk and why are they used?"),
      ("<b>Conversion</b>: sentetik short + dayanakta dengeleyici long: \\(\\text{Conversion} = P - C + S\\). <b>Reversal</b>: sentetik long + dayanakta dengeleyici short: \\(\\text{Reversal} = C - P - S\\). "
       "Faiz riski dışında çok az riskleri var. Market maker'lar küçük arbitraj kârı ya da risk yönetimi için kurar. Diğer kullanım: hisse ödünç alınamıyorsa ve short gerekiyorsa trader opsiyonlarla sentetik short girmek zorunda kalabilir.",
       "<b>Conversion</b>: a synthetic short plus an offsetting long underlying: \\(\\text{Conversion} = P - C + S\\). <b>Reversal</b>: a synthetic long plus an offsetting short underlying: \\(\\text{Reversal} = C - P - S\\). "
       "Very little risk apart from interest-rate risk. Market makers use them for small arbitrage profits or risk management. Another use: if the stock is hard to borrow and you need to be short, you may have to go synthetic short through options."),
      dd({"intu": "Conversion = put-call parity'nin trade edilebilir hali: vadede kesin X öder.", "simple": "Conversion: S + P − C = risksiz X. Reversal: tersi.",
          "steps": ["Long hisse + long put + short call.", "Vadede her durumda X.", "Fiyatı \\(Xe^{-rT}\\)'den sapıyorsa arbitraj."],
          "use": "Parity sapmalarından kâr etmek ve açığa satılamayan hissede short pozisyon kurmak için.", "hook": "'Conversion = opsiyonlu mevduat.'"},
         {"intu": "A conversion is tradeable put-call parity: it pays exactly X at expiry.", "simple": "Conversion: S + P − C = risk-free X. Reversal: the opposite.",
          "steps": ["Long stock + long put + short call.", "Worth X at expiry in every state.", "If priced away from \\(Xe^{-rT}\\), arbitrage."],
          "use": "To profit from parity deviations and to get short a stock you can't borrow.", "hook": "'A conversion is a deposit made of options.'"})),
    C("sot-06-028", "zorlayici", "116",
      ("Bölüm 6'yı üç maddede özetle.", "Summarize Chapter 6 in three points."),
      ("(1) Stratejiler trader'ın dayanak <b>getirisi</b> ve <b>volatilitesi</b> tahminine göre seçilir. (2) Bir opsiyon stratejisinin özellikleri hem dayanak fiyatı hem zamanın fonksiyonu olarak <b>dramatik biçimde değişebilir</b>. "
       "(3) Bir strateji hem <b>prim long</b> hem (örneğin) <b>vega short</b> olabilir; kontrol etmekten asla utanma.",
       "(1) Strategies are selected from the trader's forecast of the underlying's <b>return</b> and <b>volatility</b>. (2) A strategy's characteristics can <b>change dramatically</b> with both spot and time. "
       "(3) A strategy can be both <b>long premium</b> and (for example) <b>short vega</b>; never feel embarrassed to check."),
      dd({"intu": "İsim değil profil; profil de sabit değil.", "simple": "Görüşe göre seç, profilin değişeceğini bil, işaretleri kontrol et.",
          "use": "Bölümü bir strateji seçim kontrol listesine çevirmek için.", "hook": "'Görüş – değişim – kontrol.'"},
         {"intu": "Profile, not name; and the profile isn't fixed.", "simple": "Choose by view, know the profile changes, check the signs.",
          "use": "To turn the chapter into a strategy-selection checklist.", "hook": "'View – change – check.'"})),
    C("sot-06-029", "uygulama", "89–116",
      ("Haftalık uygulama: VİOP BIST 30 endeks opsiyonlarında (resmi kaynaktan kapanış primleriyle) bir straddle, bir iron condor ve bir 1×2 call spread kur. "
       "Her biri için vade K/Z grafiğini çiz, başabaş noktalarını ve net vega işaretini bul. Straddle fiyatından piyasanın vadeye kadar beklediği hareketi (%) hesapla.",
       "Weekly exercise: on BIST 30 index options (closing premiums from official sources) build a straddle, an iron condor and a 1×2 call spread. "
       "Draw each expiry P/L, find breakevens and the net vega sign. From the straddle price compute the move (%) the market prices to expiry."),
      ("Açık uçlu. Not et: tarih, vade, strike'lar, primler, kontrat büyüklüğü. Sorular: Straddle'ın ima ettiği hareket son ayların gerçekleşen hareketiyle uyumlu mu? Iron condor'un maks kâr/maks zarar oranı nedir? "
       "1×2 spread kredi mi borç mu, net vega işareti ne? Likiditesi düşük strike'larda alış-satış farkı stratejinin maliyetini ne kadar artırıyor?",
       "Open-ended. Note: date, expiry, strikes, premiums, contract size. Questions: is the straddle-implied move consistent with recent realized moves? What is the iron condor's max-profit/max-loss ratio? "
       "Is the 1×2 a credit or debit, and what is its net vega sign? How much do bid-ask spreads at illiquid strikes add to each strategy's cost?"),
      dd({"intu": "Strateji kataloğunu kendi piyasanın gerçek primleriyle bir kez kurmak, ezberi beceriye çevirir.", "simple": "Üç yapı: çiz, başabaşı bul, vega işaretini kontrol et.",
          "use": "Müşteriye ya da yatırım komitesine opsiyon yapısı önermeden önceki hazırlık.", "hook": "'Kâğıtta çiz, ekranda fiyatla.'"},
         {"intu": "Building the catalogue once with your own market's real premiums turns memory into skill.", "simple": "Three structures: draw, find breakevens, check vega sign.",
          "use": "Preparation before proposing an option structure to a client or committee.", "hook": "'Draw on paper, price on screen.'"})),
]
