CHAPTER = {"no": 2, "pages": "7–20",
           "title": {"tr": "Opsiyonlara giriş", "en": "Introduction to options"}}

DIAGRAMS = {
    "protput": ("payoff", {"title": "Long stock + long put (protective put)",
        "xlabel": "Stock price at expiry", "ylabel": "P/L",
        "lines": [([10, 20, 30], [-2.32, -2.32, 7.68], "stock + put"),
                  ([10, 30], [-12, 8], "stock alone", "dashed")],
        "marks": [(20, "K = 20"), (22, "S = 22")]}),
    "lev_etf": ("payoff", {"title": "2x daily ETF: up 10% then back down",
        "xlabel": "Day", "ylabel": "Price", "hline0": False, "ticks": True,
        "lines": [([0, 1, 2], [100, 110, 100], "X (1x)"), ([0, 1, 2], [100, 120, 98.18], "Y (2x daily)", "dashed")]}),
}

CARDS = [
    dict(id="sot-02-001", t="atom", src="7–8 (Tablo 2.1)",
         q=("Ultra-short ETF'ler ne yapmak için tasarlanmıştır? Ekim–Kasım 2008'de FXI ve FXP (−2× günlük) örneğinde ne oldu?",
            "What are ultra-short ETFs designed to do? What happened with FXI and FXP (−2× daily) in October–November 2008?"),
         a=("Bir endeksin <b>günlük</b> getirisinin negatif bir katını vermek için. FXP günlük bazda FXI'nın ortalama −1,75 katını verdi (−2 değil; esas olarak geniş alış-satış farkının "
            "kapanış fiyatlarını bozması). Ama tüm dönemde FXI +%9,0, FXP <b>−%49,2</b> getiri sağladı: −2 × %9'a hiç yakın değil. Sebep fon yöneticisinin hilesi değil, tamamen <b>bileşik getiri</b> etkisi.",
            "To deliver a negative multiple of an index's <b>daily</b> return. FXP averaged −1.75× FXI's daily return (not −2, mainly because the large bid-ask spread distorted closing prices). "
            "But over the full period FXI returned +9.0% and FXP <b>−49.2%</b>, nowhere near −2 × 9%. Not foul play by the manager: purely the effect of <b>compounding</b>."),
         ex=("Kontrol: Tablo 2.1'den günlük oranların ortalaması −1,748; toplam getiriler 21,02/19,29 − 1 = %9,0 ve 93,00/183,01 − 1 = −%49,2 (Python ile yeniden hesaplandı).",
             "Check: from Table 2.1 the mean daily ratio is −1.748; total returns 21.02/19.29 − 1 = 9.0% and 93.00/183.01 − 1 = −49.2% (recomputed in Python)."),
         d={"tr": {"intu": "Günlük kaldıraç her gün sıfırlanır; volatil, yönsüz bir piyasada bu sıfırlama sürekli değer yer.",
                   "simple": "Günlük −2× ≠ dönemlik −2×.",
                   "real": "Kitaptaki tablo: FXI 19,29 → 21,02 (+%9), FXP 183,01 → 93,00 (−%49).",
                   "use": "Kaldıraçlı/ters ETF'leri ya da günlük yeniden dengelenen her ürünü değerlendirirken getiri yolunu hesaba katmak için.",
                   "hook": "'FXI +9, FXP −49: bileşik faiz affetmez.'"},
            "en": {"intu": "Daily leverage resets every day; in a volatile, directionless market that reset keeps eating value.",
                   "simple": "Daily −2× ≠ period −2×.",
                   "real": "The book's table: FXI 19.29 → 21.02 (+9%), FXP 183.01 → 93.00 (−49%).",
                   "use": "When assessing leveraged/inverse ETFs or any daily-rebalanced product, account for the return path.",
                   "hook": "'FXI +9, FXP −49: compounding doesn't forgive.'"}}),
    dict(id="sot-02-002", t="varyasyon", src="8", img="lev_etf",
         q=("X ve Y ETF'leri 100$'da. Y, X'in günlük getirisinin 2 katını verir. X 1. gün %10 yükselir, 2. gün 100$'a geri döner. İki gün sonra Y kaç $? Bu etki neye bağlı?",
            "ETFs X and Y start at $100; Y delivers twice X's daily return. X rallies 10% on day 1 and falls back to $100 on day 2. Where is Y after two days? What does the effect depend on?"),
         a=("1. gün: X 110, Y +%20 → 120. 2. gün: X'in düşüşü \\(100/110 - 1 = -9{,}09\\%\\); Y \\(-18{,}18\\%\\) düşer → \\(120 \\times (1 - 0{,}1818) = 98{,}18\\). "
            "X değişmedi, Y <b>−%1,82</b>. Etki <b>yola bağlıdır</b> (path dependent) ve <b>yüksek volatiliteyle büyür</b>.",
            "Day 1: X 110, Y +20% → 120. Day 2: X falls \\(100/110 - 1 = -9.09\\%\\); Y falls \\(-18.18\\%\\) → \\(120 \\times (1 - 0.1818) = 98.18\\). "
            "X is unchanged, Y is <b>−1.82%</b>. The effect is <b>path dependent</b> and <b>exacerbated by high volatility</b>."),
         d={"tr": {"intu": "Yüzde düşüş, daha yüksek bir tabandan hesaplanır; kaldıraç bu asimetriyi büyütür.",
                   "simple": "Yukarı %20, aşağı %18,18 → başlangıca dönemezsin.",
                   "sym": [["\\(r_t\\)", "X'in t günündeki getirisi"], ["\\(2r_t\\)", "Y'nin hedeflediği günlük getiri"]],
                   "steps": ["Y'nin değeri \\(100\\prod_t (1 + 2r_t)\\).", "\\((1 + 2\\cdot 0{,}10)(1 - 2\\cdot 0{,}0909) = 1{,}2 \\times 0{,}8182 = 0{,}9818\\).", "X için \\((1{,}10)(0{,}9091) = 1\\): X düz, Y kayıpta."],
                   "use": "Kaldıraçlı ürünlerde 'volatilite sürüklenmesini' (volatility decay) hızlıca göstermek için.",
                   "hook": "'+20, −18,18 = 98,18.'"},
            "en": {"intu": "A percentage fall is taken from a higher base; leverage magnifies that asymmetry.",
                   "simple": "Up 20%, down 18.18% → you can't get back to start.",
                   "sym": [["\\(r_t\\)", "X's return on day t"], ["\\(2r_t\\)", "Y's target daily return"]],
                   "steps": ["Y's value is \\(100\\prod_t (1 + 2r_t)\\).", "\\((1 + 2\\cdot 0.10)(1 - 2\\cdot 0.0909) = 1.2 \\times 0.8182 = 0.9818\\).", "For X \\((1.10)(0.9091) = 1\\): X flat, Y down."],
                   "use": "To show 'volatility decay' in leveraged products quickly.",
                   "hook": "'+20, −18.18 = 98.18.'"}}),
    dict(id="sot-02-003", t="zorlayici", src="8",
         q=("Sinclair'e göre leveraged ETF müşterilerinin uğradığı zarar kimin suçudur ve bundan profesyoneller için hangi kural çıkar?",
            "According to Sinclair, whose fault were the leveraged-ETF customers' losses, and what rule follows for professionals?"),
         a=("Fonlar izahnamede söylediğini yaptı: kaldıraçlı <b>günlük</b> getiri. Uzun dönemde tutmaması fon yöneticisinin değil, ödevini yapmayan <b>müşterinin</b> suçu "
            "(forumlar cehaletleri için başkalarını suçlayanlarla doluydu). Kural: <b>bu bir profesyonelin başına asla gelemez; enstrümanının tüm şartlarını bilmek zorundasın.</b>",
            "The funds did what the prospectus says: leveraged <b>daily</b> returns. That it did not hold over longer periods is the <b>customers'</b> fault for not doing their homework, not the manager's "
            "(message boards were full of people blaming others for their ignorance). Rule: <b>this can never happen to a professional; you must know all details of your instrument's specifications.</b>"),
         d={"tr": {"intu": "Ürünün vaat ettiği şey ile senin varsaydığın şey aynı olmalı; aradaki fark senin riskin.",
                   "simple": "İzahnameyi oku.",
                   "use": "Her yeni enstrümanda işlem öncesi sözleşme şartlarını kontrol listesiyle doğrulamak için.",
                   "hook": "'Profesyonel izahnameyi okur.'"},
            "en": {"intu": "What the product promises and what you assume must match; the gap is your risk.",
                   "simple": "Read the prospectus.",
                   "use": "To verify contract terms against a checklist before trading any new instrument.",
                   "hook": "'Pros read the prospectus.'"}}),
    dict(id="sot-02-004", t="atom", src="9",
         q=("Türev ve opsiyon nedir? Prim nedir?", "What is a derivative and what is an option? What is the premium?"),
         a=("<b>Türev</b>: değeri başka bir varlığın, <b>dayanağın</b>, değerinden türetilen finansal araç. <b>Opsiyon</b>: sahibine dayanağı belirli bir fiyattan, belirli bir süre boyunca "
            "ya da belirli bir tarihte alma ya da satma <b>hakkını ama yükümlülüğünü değil</b> veren türev. Bu hak için sahibin satıcıya ödediği bedel <b>opsiyon primi</b>.",
            "<b>Derivative</b>: a financial instrument whose value is derived from the value of another asset, the <b>underlying</b>. <b>Option</b>: gives the owner the <b>right, but not the obligation</b>, "
            "to buy or sell the underlying at a specified price at any time during a period or on a specified date. The payment the owner makes to the seller for this right is the <b>option premium</b>."),
         d={"tr": {"intu": "Opsiyon, bugünden alınan bir 'belki' bileti.",
                   "simple": "Prim öde → hak al, zorunluluk yok.",
                   "use": "Tüm ileri kavramların (payoff, greek, fiyatlama) temel tanımı.",
                   "hook": "'Hak var, borç yok, bedeli prim.'"},
            "en": {"intu": "An option is a 'maybe' ticket bought today.",
                   "simple": "Pay a premium → get a right, no obligation.",
                   "use": "The base definition behind every later concept (payoff, greeks, pricing).",
                   "hook": "'A right, no duty, priced as premium.'"}}),
    dict(id="sot-02-005", t="atom", src="9",
         q=("Opsiyonun asimetrisi nedir? Satıcının durumu ne? Opsiyon piyasası neden 'cornerlanamaz'?",
            "What is the option's asymmetry? What is the seller's position? Why can an option market never be cornered?"),
         a=("Sahip hiçbir şey yapmak zorunda değil, opsiyonu değersiz sona ermeye bırakabilir: lehte harekette kazanır, aleyhte harekette (primin ötesinde) zarar görmez. "
            "<b>Satıcı</b> bu riskin karşı tarafını prim karşılığında alır; sahip kullanırsa sözleşmeyi yerine getirmek zorunda. Opsiyonlar <b>sözleşme</b> olduğu için sınırsız yaratılabilir "
            "(pratikte teminat gücüyle sınırlı); bu yüzden piyasa <b>cornerlanamaz</b> ve açığa satmak için kimseden opsiyon <b>ödünç almak gerekmez</b>.",
            "The owner is under no obligation and can let the option expire worthless: he benefits from a favorable move and does not suffer (beyond the premium) from an unfavorable one. "
            "The <b>seller</b> takes the opposite side of this risk for the premium and must fulfil the contract if exercised. Because options are <b>contracts</b> they can be created without limit "
            "(in practice limited by one's ability to collateralize), so an option market <b>can never be cornered</b> and a seller does <b>not need to borrow</b> an option to short it."),
         d={"tr": {"intu": "Hisse sayısı sabit, opsiyon sayısı değil: her yeni alıcı-satıcı çifti yeni bir kontrat yazar.",
                   "simple": "Alıcı: sınırlı kayıp. Satıcı: prim + yükümlülük. Arz: sınırsız.",
                   "use": "Açık pozisyon (open interest) kavramını ve short squeeze riskinin opsiyonda neden farklı olduğunu anlamak için.",
                   "hook": "'Opsiyon basılır, ödünç alınmaz.'"},
            "en": {"intu": "The number of shares is fixed, the number of options is not: every new buyer-seller pair writes a new contract.",
                   "simple": "Buyer: limited loss. Seller: premium + obligation. Supply: unlimited.",
                   "use": "To understand open interest and why short-squeeze risk differs for options.",
                   "hook": "'Options are written, not borrowed.'"}}),
    dict(id="sot-02-006", t="atom", src="9–10",
         q=("Bir opsiyon kontratını tanımlayan altı şart nedir? Call ve put'u tanımla.",
            "What six specifications define an option contract? Define a call and a put."),
         a=("<b>Opsiyon tipi, dayanak varlık, kullanım fiyatı (strike), vade tarihi, kullanım stili, kontrat birimi.</b> "
            "<b>Call</b>: dayanağı önceden belirlenmiş fiyattan, belirli bir tarihte ya da o tarihe kadar <b>alma</b> hakkı (yükümlülük değil). <b>Put</b>: aynı şekilde <b>satma</b> hakkı.",
            "<b>Option type, underlying asset, strike price, expiration date, exercise style and contract unit.</b> "
            "<b>Call</b>: the right, not the obligation, to <b>buy</b> the underlying at a predetermined price on or by a certain date. <b>Put</b>: the same right to <b>sell</b>."),
         d={"tr": {"intu": "Altı şart bir opsiyonun kimlik kartı; biri eksikse hangi opsiyondan bahsettiğin belli değil.",
                   "simple": "Tip–Dayanak–Strike–Vade–Stil–Birim.",
                   "use": "Emir girerken ya da bir teklif okurken eksik şart kalmadığını kontrol etmek için.",
                   "hook": "'TDSVSB: Tip, Dayanak, Strike, Vade, Stil, Birim.'"},
            "en": {"intu": "The six specs are an option's ID card; miss one and it is unclear which option you mean.",
                   "simple": "Type–Underlying–Strike–Expiry–Style–Unit.",
                   "use": "To check no spec is missing when entering an order or reading a quote.",
                   "hook": "'TUSESU: Type, Underlying, Strike, Expiry, Style, Unit.'"}}),
    dict(id="sot-02-007", t="atom", src="10",
         q=("Hisse, endeks ve futures opsiyonlarında dayanak varlık nedir? Strike ve vade tarihi nedir?",
            "What is the underlying asset for stock, index and futures options? What are the strike and the expiration date?"),
         a=("Hisse opsiyonu: belirli sayıda hisse. Endeks opsiyonu: endeks değerinin bir katı kadar <b>nakit</b> (nakit uzlaşmalı). Futures opsiyonu: bir <b>futures</b> kontratı. "
            "<b>Strike</b> (kullanım fiyatı): sahibin dayanağı alabileceği ya da satabileceği fiyat. <b>Vade tarihi</b>: opsiyonun var olduğu son gün.",
            "Stock option: a certain number of shares. Index option: <b>cash</b> equal to a multiple of the index value (cash settled). Futures option: a <b>futures</b> contract. "
            "<b>Strike</b> (exercise price): the price at which the owner can buy or sell the underlying. <b>Expiration date</b>: the last date on which the option exists."),
         d={"tr": {"intu": "Endeks fiziksel teslim edilemez, bu yüzden fark nakit ödenir.",
                   "simple": "Hisse → hisse, endeks → nakit, futures opsiyonu → futures.",
                   "use": "Kullanım/vade günü ne teslim alacağını ya da vereceğini bilmek için.",
                   "hook": "'Endeks nakit konuşur.'"},
            "en": {"intu": "An index cannot be delivered physically, so the difference is paid in cash.",
                   "simple": "Stock → shares, index → cash, futures option → a future.",
                   "use": "To know what you receive or deliver on exercise or expiry.",
                   "hook": "'Indices speak cash.'"}}),
    dict(id="sot-02-008", t="atom", src="10",
         q=("Amerikan, Avrupa ve Bermuda opsiyonlarının kullanım stilleri nasıl farklıdır? 'Asian, Russian' gibi coğrafi adlar neyi ifade eder?",
            "How do American, European and Bermudan exercise styles differ? What do geographic names like 'Asian, Russian' refer to?"),
         a=("<b>Amerikan</b>: vadeden önce herhangi bir zaman (pratikte her işlem günü belirli bir saatte) kullanılabilir. <b>Avrupa</b>: sadece vade tarihinde. "
            "<b>Bermuda</b>: ikisinin arasında, vadeden önce belirli sayıda günde. Asian, Russian, Israeli, Hawaiian, Parisian gibi adlar <b>kullanım stilini değil başka özellikleri</b> ifade eder.",
            "<b>American</b>: exercisable any time before expiry (practically at a given time on any trading day). <b>European</b>: only on the expiration date. "
            "<b>Bermudan</b>: in between, on a set number of days before expiry. Names like Asian, Russian, Israeli, Hawaiian, Parisian refer to <b>features other than exercise style</b>."),
         d={"tr": {"intu": "Bermuda, Amerika ile Avrupa arasındaki adadır; stil de ikisinin arasında.",
                   "simple": "Her zaman / sadece vadede / belirli günlerde.",
                   "use": "Erken kullanım hakkının değerini (Bölüm 3, 13) doğru değerlendirmek için önce stili bilmek.",
                   "hook": "'Bermuda okyanusun ortasında.'"},
            "en": {"intu": "Bermuda is the island between America and Europe; the style sits between them too.",
                   "simple": "Any time / only at expiry / on set days.",
                   "use": "Knowing the style first lets you value the early-exercise right properly (Ch. 3, 13).",
                   "hook": "'Bermuda sits mid-ocean.'"}}),
    dict(id="sot-02-009", t="atom", src="10",
         q=("Kontrat birimi nedir? ABD'de hisse, endeks ve futures opsiyonları için tipik birim nedir? 3,00$'dan işlem gören bir hisse opsiyonu kaç $ öder?",
            "What is the contract unit? What is the typical US unit for stock, index and futures options? What does one stock option trading at $3.00 cost?"),
         a=("Kullanımda alınabilecek ya da satılabilecek dayanak miktarı. ABD (kitap dönemi): hisse opsiyonu genelde <b>100 hisse</b>; endeks opsiyonu endeksin <b>100$ katı</b>; "
            "futures opsiyonu <b>bir futures kontratı</b>. 3,00$'lık opsiyon: \\(3 \\times 100 = 300\\$\\).",
            "The amount of underlying the owner can buy or sell on exercise. US (book era): stock options usually <b>100 shares</b>; index options <b>$100 times the index</b>; "
            "futures options <b>one futures contract</b>. A $3.00 option costs \\(3 \\times 100 = \\$300\\)."),
         d={"tr": {"intu": "Ekrandaki fiyat hisse başına; gerçek tutar çarpanla.",
                   "simple": "Fiyat × çarpan = ödenecek tutar.",
                   "use": "Pozisyon büyüklüğünü ve riski TL/USD olarak doğru hesaplamak için; çarpanı unutmak 100 kat hata demek.",
                   "hook": "'3,00 ekranda, 300 hesapta.'"},
            "en": {"intu": "The screen price is per share; the real amount uses the multiplier.",
                   "simple": "Price × multiplier = amount paid.",
                   "use": "To compute position size and risk correctly in money; forgetting the multiplier is a 100× error.",
                   "hook": "'3.00 on screen, 300 in the account.'"}}),
    dict(id="sot-02-010", t="formul", src="10–11",
         q=("Hisse bölünmesinde opsiyon kontratı nasıl düzeltilir? 2'ye 1 ve 3'e 2 bölünmeyi karşılaştır. Hangi büyüklük sabit kalır?",
            "How is an option contract adjusted for a stock split? Compare a 2-for-1 and a 3-for-2 split. Which quantity stays constant?"),
         a=("<b>Tam sayılı</b> bölünme (2'ye 1): açık kontrat sayısı bölünme oranıyla artar (iki katı), hisse fiyatı ve strike yarıya iner. "
            "<b>Tam sayı olmayan</b> bölünme (3'e 2): kontrat birimi artar (100 → <b>150 hisse</b>), açık kontrat sayısı değişmez, hisse fiyatı ve strike üçte ikisine iner. "
            "Her iki durumda <b>açık kontrat × kontrat birimi × strike</b> sabit kalır. Özel temettü, yeniden sermayelendirme, rüçhan hakkı benzer şekilde ele alınır.",
            "<b>Integer</b> split (2-for-1): open contracts increase by the split factor (double), stock and strike halve. "
            "<b>Non-integer</b> split (3-for-2): the contract unit increases (100 → <b>150 shares</b>), open contracts unchanged, stock and strike fall to two-thirds. "
            "In each case <b>open contracts × contract unit × strike</b> stays constant. Special dividends, recapitalizations and rights offerings are treated similarly."),
         d={"tr": {"intu": "Düzeltmenin amacı kimsenin kurumsal işlem yüzünden kazanıp kaybetmemesi: toplam ekonomik tutar korunur.",
                   "simple": "Kontrat × birim × strike = sabit.",
                   "sym": [["\\(N\\)", "açık kontrat sayısı"], ["\\(U\\)", "kontrat birimi (hisse)"], ["\\(K\\)", "strike"]],
                   "steps": ["Önce: \\(N \\cdot U \\cdot K\\).", "2'ye 1: \\(2N \\cdot U \\cdot K/2\\) → aynı.", "3'e 2: \\(N \\cdot 1{,}5U \\cdot (2/3)K\\) → aynı."],
                   "use": "Bölünme ya da bedelli/bedelsiz sermaye artırımı sonrası pozisyonunu ve hedge'ini doğru okumak için.",
                   "hook": "'N·U·K değişmez.'"},
            "en": {"intu": "The adjustment ensures no one gains or loses from the corporate action: the total economic amount is preserved.",
                   "simple": "Contracts × unit × strike = constant.",
                   "sym": [["\\(N\\)", "number of open contracts"], ["\\(U\\)", "contract unit (shares)"], ["\\(K\\)", "strike"]],
                   "steps": ["Before: \\(N \\cdot U \\cdot K\\).", "2-for-1: \\(2N \\cdot U \\cdot K/2\\) → same.", "3-for-2: \\(N \\cdot 1.5U \\cdot (2/3)K\\) → same."],
                   "use": "To read your position and hedge correctly after a split or a rights/bonus issue.",
                   "hook": "'N·U·K never changes.'"}}),
    dict(id="sot-02-011", t="atom", src="11",
         q=("Sinclair'e göre opsiyonlar neden 'gereksiz' (redundant) menkul kıymetler değildir? Hedge ile spekülasyon arasındaki fark nedir?",
            "According to Sinclair, why are options not redundant securities? What is the difference between hedging and speculation?"),
         a=("Opsiyonların payoff'u <b>doğrusal değildir</b>, bu da kişiye özel risk-getiri profilleri kurmayı sağlar. Teori, opsiyonun dayanakta <b>dinamik trading</b> ile kopyalanabileceğini söyler, "
            "ama bu pahalıdır, pratikte birçok sınırı vardır, sürekli izleme ve uzmanlık ister. Bu yüzden opsiyonlar trader'a <b>yeni şeyler yapma</b> imkânı verir. "
            "Hedge mevcut riski azaltmak, spekülasyon kâr yaratmak için; pratikte fark <b>türden değil dereceden</b>.",
            "Options have <b>nonlinear payoffs</b>, allowing tailored risk-reward profiles. Theory says an option can be replicated by <b>dynamic trading</b> in the underlying, "
            "but this is expensive, has many practical limitations and needs continuous monitoring and specialized knowledge. So options let traders <b>do new things</b>. "
            "Hedges mitigate current risks, speculation aims for profit; in practice the distinction is <b>one of degree rather than type</b>."),
         d={"tr": {"intu": "Teoride kopyalanabilir, pratikte kopyalamanın maliyeti ve kusurları opsiyonu ayrı bir ürün yapar.",
                   "simple": "Doğrusal olmayan payoff + pahalı replikasyon = opsiyon gerekli.",
                   "use": "Profesyonelin kâr alanını anlamak için: opsiyon ile replikasyonu arasındaki fark.",
                   "hook": "'Kopyası var ama pahalı.'"},
            "en": {"intu": "Replicable in theory; in practice, replication's cost and flaws make the option a separate product.",
                   "simple": "Nonlinear payoff + costly replication = options are needed.",
                   "use": "To understand where professionals make money: the gap between the option and its replication.",
                   "hook": "'A copy exists, but it's expensive.'"}}),
    dict(id="sot-02-012", t="diyagram", src="11", img="protput",
         q=("Çiz: 22$'dan 1.000 MSFT hissesi, üzerine 10 adet 1 ay vadeli 20$ strike put, her biri 0,32 (kontrat başına 32$). Vadede kâr/zarar şekli nedir? Bu neye benzer?",
            "Draw: 1,000 MSFT shares at $22 plus 10 one-month $20 puts at 0.32 each ($32 per contract). What is the P/L shape at expiry? What is it like?"),
         a=("10 put × 100 = 1.000 hisse için bir ay boyunca hisseleri <b>20$'dan satma hakkı</b>. Hisse başına kayıp en fazla \\(22 - 20 + 0{,}32 = 2{,}32\\$\\) ile sınırlı; yukarıda kazanç sınırsız "
            "(\\(0{,}32\\) prim kadar aşağı kaymış hisse çizgisi). Toplam maliyet 320$. Bu tam olarak <b>sigorta satın almak</b>.",
            "10 puts × 100 = the <b>right to sell all 1,000 shares at $20</b> for a month. Loss per share is capped at \\(22 - 20 + 0.32 = \\$2.32\\); upside unlimited "
            "(the stock line shifted down by the 0.32 premium). Total cost $320. This is exactly like <b>buying insurance</b>."),
         d={"tr": {"intu": "Ev sigortası: yanmasını beklemezsin ama yanarsa korunursun.",
                   "simple": "Hisse + put = altı sınırlı, üstü açık.",
                   "sym": [["\\(S\\)", "vadedeki hisse fiyatı"], ["\\(K = 20\\)", "put strike"], ["\\(P = 0{,}32\\)", "put primi"]],
                   "steps": ["Hisse K/Z: \\(S - 22\\).", "Put K/Z: \\(\\max(20 - S, 0) - 0{,}32\\).", "Toplam: \\(S < 20\\) iken \\(-2{,}32\\) sabit; \\(S > 20\\) iken \\(S - 22{,}32\\)."],
                   "use": "Satamadığın bir hisse pozisyonunu kısa vadeli düşüşe karşı korumak için.",
                   "hook": "'Put = hisse sigortası; prim = poliçe.'"},
            "en": {"intu": "House insurance: you don't expect a fire, but you are covered if it happens.",
                   "simple": "Stock + put = floor below, open above.",
                   "sym": [["\\(S\\)", "stock price at expiry"], ["\\(K = 20\\)", "put strike"], ["\\(P = 0.32\\)", "put premium"]],
                   "steps": ["Stock P/L: \\(S - 22\\).", "Put P/L: \\(\\max(20 - S, 0) - 0.32\\).", "Total: flat \\(-2.32\\) for \\(S < 20\\); \\(S - 22.32\\) for \\(S > 20\\)."],
                   "use": "To protect a stock position you cannot sell against a short-term fall.",
                   "hook": "'Put = stock insurance; premium = the policy.'"}}),
    dict(id="sot-02-013", t="kullanim", src="11–12",
         q=("Düşeceğini düşünen hissedar hisseyi neden satmayıp put alır? Bu, put/call açık pozisyonuyla yön tahmin etme yöntemleri hakkında ne söyler?",
            "Why would a holder who fears a fall buy a put instead of selling? What does this say about predicting direction from put/call open interest?"),
         a=("En basit cevap: <b>satamayabilir</b>. Evinin yanacağını düşünen neden satmayıp sigorta alır? Çünkü bir yerde yaşaması gerek ve yanmamasını umar. "
            "Dot-com döneminde hisse karşılığı satın almalarda eski sahipler alıcı şirketin hissesini <b>lock-up</b> süresi bitene kadar satamıyordu → put alıp hedge ettiler, putların değersiz bitmesini umarak. "
            "Sonuç: put sahibi olmak düşüş beklendiğini göstermez; opsiyon kullanmanın çok fazla yolu var → put/call sayısıyla yön tahmini bir <b>yanılgı</b>.",
            "The simplest answer: <b>he may not be able to</b>. Why insure a house you think will burn instead of selling? Because you need somewhere to live, and you hope it won't burn. "
            "In dot-com all-stock acquisitions, owners received acquirer stock they could not sell until a <b>lock-up</b> ended → they bought puts as a hedge, hoping they would expire worthless. "
            "Conclusion: owning puts does not imply expecting a fall; there are too many ways to use options → predicting direction from put/call counts is a <b>fallacy</b>."),
         d={"tr": {"intu": "Bir pozisyonu tek başına okuyamazsın; arkasındaki portföyü bilmiyorsun.",
                   "simple": "Put almak ≠ düşüş beklemek.",
                   "use": "Put/call oranı gibi sentiment göstergelerine fazla anlam yüklememek için.",
                   "hook": "'Sigorta alan yangın beklemiyor.'"},
            "en": {"intu": "You cannot read a position in isolation; you don't know the portfolio behind it.",
                   "simple": "Buying puts ≠ expecting a fall.",
                   "use": "To avoid over-reading sentiment indicators such as the put/call ratio.",
                   "hook": "'Buying insurance isn't expecting a fire.'"}}),
    dict(id="sot-02-014", t="atom", src="12",
         q=("Koruyucu put ile 20$'a stop emri arasındaki fark nedir? Profesyonel trader'lar parayı nerede kazanır?",
            "What is the difference between a protective put and a stop order at $20? Where do professional traders make money?"),
         a=("Stop, fiyat seviyeye ulaşırsa <b>her zaman</b> gerçekleşir. Put sahibi kullanmamayı seçebilir ve genelde strike'a ulaşıldığı anda kullanmaz. Opsiyon stop gibi davranabilir ama "
            "dayanaktaki stop emriyle <b>aynı değildir</b>. Fiyatlama teorisi dinamik replikasyona dayanır ama bu bir yaklaşıklıktır: <b>opsiyon davranışı ile replikasyon stratejisi arasındaki ince farklar</b> "
            "profesyonellerin para kazandığı yerdir. Put ayrıca korumanın en ucuz yolu olabilir.",
            "A stop will <b>always</b> execute if the price reaches the level. An option holder may choose not to exercise, and usually will not as soon as the strike is reached. Options can act as a stop "
            "but are <b>not the same</b> as a stop order in the underlying. Pricing theory rests on dynamic replication, but that is an approximation: <b>the subtle differences between option behavior and the replicating strategy</b> "
            "are where professionals make money. Puts may also be the cheapest protection."),
         d={"tr": {"intu": "Stop seni dışarı atar ve geri dönüşü kaçırırsın; put seni içeride tutar ve kararı sana bırakır.",
                   "simple": "Stop: zorunlu çıkış. Put: isteğe bağlı koruma.",
                   "real": "Kitapta yok ama mantığı: stop, gap ile seviyenin altında da dolabilir; put'un tabanı strike'ta sabit.",
                   "use": "Koruma aracı seçerken whipsaw (sert iniş-çıkış) riskini ve maliyeti karşılaştırmak için.",
                   "hook": "'Stop kapıyı kapatır, put kapıyı tutar.'"},
            "en": {"intu": "A stop throws you out and you miss the rebound; a put keeps you in and leaves the decision to you.",
                   "simple": "Stop: forced exit. Put: optional protection.",
                   "real": "Not in the book, but by the same logic: a stop can fill below its level on a gap; a put's floor stays at the strike.",
                   "use": "When choosing protection, compare whipsaw risk and cost.",
                   "hook": "'A stop shuts the door; a put holds it.'"}}),
    dict(id="sot-02-015", t="kullanim", src="12",
         q=("Yön spekülasyonu için put ya da call almanın avantajları nedir? OTM opsiyon neden daha fazla kaldıraç verir?",
            "What are the advantages of buying a put or call to speculate on direction? Why do OTM options give more leverage?"),
         a=("Büyük kâr olasılığı varken kayıp sadece <b>primle</b> sınırlı. <b>Out of the money</b> (bugünkü dayanak fiyatıyla kullanılırsa değersiz olacak) opsiyon almak, "
            "dayanağı doğrudan açığa satmaktan (ya da almaktan) <b>daha fazla kaldıraç</b> verir: düşük prim, hareket gelirse yüzdesel getiri çok büyük.",
            "The chance of a large profit with loss limited to the <b>premium</b>. Buying <b>out-of-the-money</b> options (worthless if exercised at today's price) gives <b>more leverage</b> "
            "than shorting (or buying) the underlying directly: small premium, and a huge percentage return if the move comes."),
         d={"tr": {"intu": "Ucuz bilet, küçük ihtimal, büyük ikramiye.",
                   "simple": "OTM = ucuz = yüksek kaldıraç, ama çoğu zaman sıfır.",
                   "use": "Yönlü görüşü sınırlı riskle ifade etmek için; ama kazanma olasılığının düştüğünü unutmadan.",
                   "hook": "'OTM: az para, çok kaldıraç, çok sıfır.'"},
            "en": {"intu": "A cheap ticket, small chance, big prize.",
                   "simple": "OTM = cheap = high leverage, but often zero.",
                   "use": "To express a directional view with limited risk, without forgetting the lower probability of winning.",
                   "hook": "'OTM: little money, big leverage, many zeros.'"}}),
    dict(id="sot-02-016", t="kullanim", src="12–13",
         q=("Bir mortgage kredi veren neden bond call'u alarak hedge eder?", "Why does a mortgage lender hedge by buying bond calls?"),
         a=("Sabit faizli mortgage borçlusu, faizler düşerse <b>yeniden finansman</b> (erken ödeme) hakkına sahip; yani kredi veren bu opsiyonda <b>short</b>. Riski faizlerin düşmesi = "
            "tahvil fiyatlarının yükselmesi. Faizler düşünce tahvil yükseldiği için <b>tahvil call'u</b> almak bu riski hedge eder. Risk her zaman fiyatın düşmesi değildir.",
            "A fixed-rate mortgage borrower can <b>refinance</b> (prepay) if rates fall, so the lender is <b>short</b> this option. His risk is rates falling = bond prices rising. "
            "Since bonds go up when rates go down, buying <b>bond calls</b> hedges it. Risk is not always a falling price."),
         d={"tr": {"intu": "Kimin hangi opsiyonda short olduğunu bul, hedge'i otomatik çıkar.",
                   "simple": "Borçlunun erken ödeme hakkı = kredi verenin short call'u → long bond call ile kapat.",
                   "use": "Bilançodaki gömülü opsiyonları (erken ödeme, vadesiz mevduat çekme hakkı) tespit edip hedge etmek için.",
                   "hook": "'Faiz düşer, borçlu kaçar, bond call yakalar.'"},
            "en": {"intu": "Find who is short which option and the hedge follows automatically.",
                   "simple": "The borrower's prepayment right = the lender's short call → offset with a long bond call.",
                   "use": "To spot and hedge embedded options on a balance sheet (prepayment, deposit withdrawal rights).",
                   "hook": "'Rates fall, borrowers flee, bond calls catch them.'"}}),
    dict(id="sot-02-017", t="denklem", src="13",
         q=("Anapara korumalı, hisseye bağlı not (equity-linked note) nasıl kurulur? Endeks 1.000, faiz geliri 1 yıllık 1.100 strike call'ları almaya yetiyor. Vadede not sahibi ne alır?",
            "How is a principal-protected equity-linked note built? The index is 1,000 and the interest income buys one-year 1,100-strike calls. What does the holder get at maturity?"),
         a=("<b>Not = anapara (faiziyle anaparaya büyüyen kısım) + anaparanın faiziyle alınan call'lar.</b> Yapılandırıcı (banka/fon) anaparanın faizini call almakta kullanır. "
            "Vadede endeks 1.100'ün altındaysa sahip <b>parasını geri alır</b>; üstündeyse piyasa yükseldikçe kazanır. Yatırımcı korku (kayıp) ve açgözlülük (rallyi kaçırma) arasında kalır; "
            "ürün bu psikolojiye göre biçilir. İhraççı, işlem maliyetinden büyük bir <b>yapılandırma ücreti</b> alır → <b>iki taraf da kazanır</b>.",
            "<b>Note = principal (the part that grows back to principal with interest) + calls bought with the interest.</b> The structurer (bank/fund) uses the interest on the principal to buy calls. "
            "At maturity, below 1,100 the holder <b>gets his money back</b>; above it he gains as the market rises. Investors are torn between fear (losses) and greed (missing rallies); "
            "the product is tailored to that psychology. The issuer earns a <b>structuring fee</b> larger than its transaction costs → <b>both parties benefit</b>."),
         d={"tr": {"intu": "Faizi riske at, anaparayı koru.",
                   "simple": "Sıfır kupon + call = korumalı katılım.",
                   "sym": [["\\(N\\)", "anapara"], ["\\(r\\)", "faiz"], ["\\(K = 1100\\)", "call strike"], ["\\(I_T\\)", "vadedeki endeks"]],
                   "steps": ["\\(N/(1+r)\\) ile sıfır kupon al → vadede \\(N\\).", "Kalan \\(N - N/(1+r)\\) ile 1.100 call al.", "Vadede ödeme: \\(N + \\text{call sayısı} \\times \\max(I_T - 1100, 0)\\)."],
                   "use": "Yapılandırılmış mevduat/not tekliflerini parçalarına ayırıp katılım oranının adil olup olmadığını kontrol etmek için.",
                   "hook": "'Anapara bonoda, umut call'da.'"},
            "en": {"intu": "Risk the interest, protect the principal.",
                   "simple": "Zero coupon + call = protected participation.",
                   "sym": [["\\(N\\)", "principal"], ["\\(r\\)", "interest rate"], ["\\(K = 1100\\)", "call strike"], ["\\(I_T\\)", "index at maturity"]],
                   "steps": ["Buy a zero for \\(N/(1+r)\\) → pays \\(N\\) at maturity.", "Use the remaining \\(N - N/(1+r)\\) to buy 1,100 calls.", "Payoff at maturity: \\(N + \\text{number of calls} \\times \\max(I_T - 1100, 0)\\)."],
                   "use": "To break structured deposit/note offers into parts and check whether the participation is fair.",
                   "hook": "'Principal in the bond, hope in the call.'"}}),
    dict(id="sot-02-018", t="atom", src="13",
         q=("Opsiyonlarla volatilite trading'i nedir ve hangi iki amaçla kullanılır?", "What is volatility trading with options, and for which two purposes is it used?"),
         a=("Opsiyonları alıp satıp dayanakla <b>dinamik hedge</b> ederek, sadece opsiyon piyasasının ima ettiği (<b>implied</b>) volatilite ile opsiyonun ömrü boyunca dayanakta <b>gerçekleşen</b> volatilite "
            "arasındaki farka bağlı bir pozisyon almak. (1) Tek başına bir strateji olarak, (2) bir market maker'ın pozisyon riskini yönetmek için.",
            "Trading options and <b>dynamically hedging</b> them with the underlying to take a position that depends only on the difference between the volatility <b>implied</b> by the option market "
            "and the volatility that actually <b>occurs</b> in the underlying over the option's life. Used (1) as a stand-alone strategy, (2) to manage a market maker's position risk."),
         d={"tr": {"intu": "Delta'yı sıfırla, geriye sadece 'piyasa ne kadar oynayacak?' sorusu kalır.",
                   "simple": "Implied vs gerçekleşen volatilite bahsi.",
                   "use": "Yön görüşü olmadan, volatilitenin ucuz ya da pahalı olduğu görüşünü trade etmek için (Bölüm 11).",
                   "hook": "'Yönü hedge et, oynaklığı trade et.'"},
            "en": {"intu": "Zero the delta and only the question 'how much will it move?' remains.",
                   "simple": "A bet on implied vs realized volatility.",
                   "use": "To trade a view that volatility is cheap or rich without a directional view (Ch. 11).",
                   "hook": "'Hedge the direction, trade the movement.'"}}),
    dict(id="sot-02-019", t="denklem", src="13–14",
         q=("Dönüştürülebilir tahvil nasıl kopyalanır ve 'yapılandırılmış ürün arbitrajı' nasıl yapılır?", "How is a convertible bond replicated, and how does 'structured product arbitrage' work?"),
         a=("Dönüştürülebilir tahvil: benzer düz tahvilden biraz <b>düşük kupon</b> öder ama sahibine tahvili sabit bir fiyattan ihraççının hissesine <b>çevirme hakkı</b> verir. "
            "<b>Dönüştürülebilir ≈ tahvil + call opsiyonu.</b> İki pozisyon aynı olduğu için aynı fiyatta olmalı; parçaların fiyatı dönüştürülebilirden yeterince saparsa pahalıyı sat, ucuz olanı (sentetik ya da gerçek) al. "
            "Mortgage'daki erken ödeme opsiyonu da opsiyon benzeri bir özelliktir.",
            "A convertible bond pays a slightly <b>lower coupon</b> than a similar straight bond but gives the right to <b>convert</b> into the issuer's stock at a fixed price. "
            "<b>Convertible ≈ bond + call option.</b> Same position, so same price; if the components diverge enough from the convertible, sell the expensive one and buy the cheap one (synthetic or real). "
            "The mortgage prepayment option is another option-like feature."),
         d={"tr": {"intu": "Paketin fiyatı parçalarının toplamından farklıysa, ya paketi ya parçaları sat.",
                   "simple": "CB = tahvil + call; fiyat farkı = arbitraj.",
                   "use": "Dönüştürülebilir tahvil (ör. bir hisseye çevrilebilen eurobond) tekliflerini değerlemek ve göreli değer fırsatı aramak için.",
                   "hook": "'CB = bond + call; ucuzu al, pahalıyı sat.'"},
            "en": {"intu": "If a package is priced differently from the sum of its parts, sell either the package or the parts.",
                   "simple": "CB = bond + call; a price gap = arbitrage.",
                   "use": "To value convertible bond offers and look for relative-value opportunities.",
                   "hook": "'CB = bond + call; buy cheap, sell rich.'"}}),
    dict(id="sot-02-020", t="atom", src="14–15",
         q=("ABD'de opsiyon hesabı açmak için hangi üç belge gerekir? Bir opsiyon emrinde hangi bilgiler belirtilir? Piyasa emri ile limit emir farkı nedir?",
            "Which three documents are needed to open a US option account? What must an option order specify? Market order vs limit order?"),
         a=("Belgeler: menkul kıymet hesap sözleşmesi, opsiyon hesap sözleşmesi, OCC risk bildirimi ('Characteristics and Risks of Standardized Options'). "
            "Emir: <b>al/sat, call/put, kontrat sayısı, dayanak hisse, strike, vade ayı, hesap numarası, piyasa/limit</b>. <b>Piyasa emri</b> borsaya ulaşır ulaşmaz gerçekleşir; "
            "<b>limit emir</b> sadece belirtilen fiyattan (ya da daha iyisinden) dolar, ek olarak geçerlilik süresi gibi kısıtlar taşıyabilir. Telefonda verirken broker'a emri tekrarlat.",
            "Documents: a securities account agreement, an options account agreement, the OCC risk disclosure ('Characteristics and Risks of Standardized Options'). "
            "Order: <b>buy/sell, call/put, number of contracts, underlying, strike, expiry month, account number, market/limit</b>. A <b>market order</b> executes as soon as it reaches the exchange; "
            "a <b>limit order</b> fills only at the specified price or better and may carry further limits such as duration. On the phone, have the broker repeat the order."),
         d={"tr": {"intu": "Opsiyon emri hisse emrinden daha çok alan ister; her eksik alan bir hata fırsatı.",
                   "simple": "8 alan: yön, tip, adet, dayanak, strike, vade, hesap, emir tipi.",
                   "use": "Emir girişinde yanlış strike/vade gibi pahalı hataları önlemek için kontrol listesi.",
                   "hook": "'Tekrarlat, sonra onayla.'"},
            "en": {"intu": "An option order has more fields than a stock order; every missing field is a chance for error.",
                   "simple": "8 fields: side, type, size, underlying, strike, expiry, account, order type.",
                   "use": "A checklist to avoid costly errors such as the wrong strike or expiry.",
                   "hook": "'Read it back, then confirm.'"}}),
    dict(id="sot-02-021", t="atom", src="15–16",
         q=("Açık artırma (open outcry) ile elektronik borsada emir nasıl gerçekleşir? ABD borsaları arasındaki bağlantı market maker'a ne yükler? Tick nedir?",
            "How is an order executed in open outcry vs on an electronic exchange? What does the link between US exchanges oblige a market maker to do? What is a tick?"),
         a=("Open outcry: emir ilgili hissenin opsiyon pitine bağırılır ('Microsoft Mart 20 call için market lazım!'); market maker'lar (alış-satış farkını toplayarak kazanan trader'lar) "
            "alış ve satış fiyatı verir; broker müşterinin büyüklüğünü ve yönünü söyler. Elektronik: her fiyat için sürekli kotasyon, müşteri doğrudan emir girer. "
            "Kitap döneminde altı ABD hisse opsiyonu borsası (BOX, CBOE, ISE, NASDAQ, NYSE Alternext, PHLX) gerçek zamanlı ağla bağlı: market maker başka borsanın fiyatını <b>eşlemek ya da emri en iyi fiyata yönlendirmek</b> zorunda. "
            "<b>Tick</b>: borsanın belirlediği minimum fiyat adımı; hisseye göre 0,05$ ya da 0,01$.",
            "Open outcry: the order is yelled into the pit ('I need a market for March 20 calls on Microsoft!'); market makers (traders who earn the bid-ask spread) respond with bid and ask; "
            "the broker shows size and direction. Electronic: continuously posted quotes; the customer enters orders directly. "
            "In the book era six US equity option exchanges (BOX, CBOE, ISE, NASDAQ, NYSE Alternext, PHLX) were linked in real time: a market maker must <b>match another exchange's price or route the order to the best price</b>. "
            "<b>Tick</b>: the exchange's minimum price increment, $0.05 or $0.01 depending on the stock."),
         d={"tr": {"intu": "Bağlantı ağı, aynı opsiyonun farklı borsalarda farklı fiyattan işlem görmesini engeller.",
                   "simple": "Pit: bağır; ekran: tıkla; ağ: en iyi fiyat.",
                   "use": "Piyasa yapısını kendi borsanda (tek borsa mı, çok borsa mı, tick büyüklüğü) kontrol etmek için çerçeve.",
                   "hook": "'Eşle ya da yönlendir.'"},
            "en": {"intu": "The linkage stops the same option trading at different prices on different exchanges.",
                   "simple": "Pit: shout; screen: click; network: best price.",
                   "use": "A frame for checking your own market's structure (single or multiple venues, tick size).",
                   "hook": "'Match or route.'"}}),
    dict(id="sot-02-022", t="atom", src="16",
         q=("Specialist sistemi nedir ve Sinclair ona neden şüpheyle bakar? 'Call-around' piyasası nedir?",
            "What is the specialist system and why is Sinclair sceptical of it? What is the 'call-around market'?"),
         a=("Specialist, aynı zamanda emir defteri görevlisi olan market maker'dır: dealer olarak envanter tutup kendi hesabına işlem yapar, broker olarak müşteri limit emirlerini kabul edip gerçekleştirir; "
            "CBOE'deki defter görevlisinin aksine limit emirleri diğer üyelere <b>göstermek zorunda değildir</b>. Avantaj o kadar büyük ki çoğu futures borsası broker'ların kendi hesabına işlem yapmasını yasaklar. "
            "Sinclair, specialist sisteminin üstünlüğünü gösteren tarafsız bir araştırma görmemiş; tek savunucuları specialist'lerin kendisi. "
            "<b>Call-around</b>: büyük emirlerde interdealer broker'lar birkaç market maker'ı arayıp fiyat alır, sonra kazananla borsada işlem yapar; çoğu borsa önceden ayarlanmış işlemi yasakladığı için hukuken biraz bulanık.",
            "A specialist is a market maker who is also the order book official: as dealer he holds inventory and trades for his own account, as broker he accepts and executes customer limit orders; "
            "unlike the CBOE book official he <b>need not show</b> limit orders to other members. The advantage is so great that most futures exchanges prohibit brokers from trading for their own account. "
            "Sinclair has seen no disinterested research showing the specialist system is superior; its only defenders are the specialists. "
            "<b>Call-around</b>: for large orders interdealer brokers call several market makers for a price, then trade with the winner on the exchange; slightly murky legally since most exchanges forbid prearranged trades."),
         d={"tr": {"intu": "Hem hakem hem oyuncu olmak: emir akışını gören taraf avantajlıdır.",
                   "simple": "Specialist = market maker + defter görevlisi, defteri gizleyebilir.",
                   "use": "Emir akışı bilgisinin değerini ve çıkar çatışmasını anlamak için (Bölüm 10).",
                   "hook": "'Hem hakem hem oyuncu.'"},
            "en": {"intu": "Being referee and player: whoever sees the order flow has the edge.",
                   "simple": "Specialist = market maker + book official who can hide the book.",
                   "use": "To understand the value of order-flow information and the conflict of interest (Ch. 10).",
                   "hook": "'Referee and player at once.'"}}),
    dict(id="sot-02-023", t="atom", src="16–17",
         q=("Takas merkezi (clearing house) ne yapar ve iki büyük avantajı nedir? ABD'de OCC sürecinde işlem nasıl takas edilir?",
            "What does a clearing house do and what are its two great advantages? How is a trade cleared through the OCC in the US?"),
         a=("Merkezi ortak karşı taraf: biri takas merkezine satar, diğeri ondan alır. Avantajlar: (1) Trader'lar birbirlerinin kredi değerliliğini dert etmez; takas merkezi tek tek trader'lardan çok daha kredi değerlidir. "
            "(2) Pozisyon kapatmak için belirli bir kişiyle işlem gerekmez → <b>likidite</b> çok artar. ABD'de borsaların ortaklaşa sahip olduğu tek takas merkezi <b>OCC</b>. "
            "İşlem OCC'ye raporlanır; takas üyesi broker doğrudan, üye olmayan bir takas üyesi aracılığıyla raporlar (takas üyeliği borsa üyeliği + daha yüksek sermaye ister). "
            "OCC iki tarafın anlaştığını doğrular, sonra satıcının alıcısı ve alıcının satıcısı olur; nakit transferi <b>ertesi iş günü</b>.",
            "A centralized common counterparty: one side sells to the clearing house, the other buys from it. Advantages: (1) traders no longer worry about each other's creditworthiness; the clearing house is far more creditworthy than any trader. "
            "(2) To close a trade you need not trade with any particular person → much more <b>liquidity</b>. The US equity option market has a single clearing house, the <b>OCC</b>, owned collectively by the exchanges. "
            "Trades are reported to the OCC; a clearing-member broker reports directly, a non-clearing member through a clearing member (clearing membership needs exchange membership plus higher capital). "
            "The OCC checks both sides agree, then becomes buyer to the seller and seller to the buyer; cash moves on the <b>next business day</b>."),
         d={"tr": {"intu": "Herkes tek bir güvenilir merkezle işlem yaptığında, karşı tarafı tanımak gerekmez.",
                   "simple": "Takas = merkezi karşı taraf: kredi riski ve kapatma sorunu çözülür.",
                   "use": "Borsa ile OTC arasındaki farkı ve teminat sistemlerinin varlık sebebini anlamak için.",
                   "hook": "'Takas merkezi: herkesin karşı tarafı.'"},
            "en": {"intu": "When everyone trades with one trusted center, you don't need to know your counterparty.",
                   "simple": "Clearing = central counterparty: credit risk and close-out problems solved.",
                   "use": "To understand the exchange vs OTC difference and why margin systems exist.",
                   "hook": "'The clearing house: everyone's counterparty.'"}}),
    dict(id="sot-02-024", t="atom", src="17",
         q=("OTC opsiyon piyasasının tek ana faydası, dezavantajları ve 'kamuya şüpheli faydaları' nelerdir?",
            "What is the one main benefit of the OTC option market, its disadvantages, and its 'dubious benefits to the public'?"),
         a=("Fayda: şartlar müşterinin riskini daha iyi hedge edecek şekilde <b>pazarlık</b> edilebilir (listede olmayan strike/vade, birden çok dayanak, standart dışı payoff, başka bir olayla tetiklenen <b>knock-in</b> opsiyonlar). "
            "Dezavantajlar: <b>kredi riski</b>; pozisyon aynı karşı tarafla kapatılmalı, dealer rekabeti olmadığı için iyi fiyat zor. "
            "Şüpheli faydalar: piyasa <b>şeffaf değil</b> → daha kötü fiyatlar (bankalar varyans swap ve CDS gibi ürünleri rekabetten korumak için kasten borsa dışında tuttu); "
            "evrensel teminat seviyesi yok → bankalar kaldırabileceğinden fazla risk alabilir. Subprime krizinin büyük kısmı ürünler borsada takas edilip düzgün teminatlandırılsaydı önlenebilirdi.",
            "Benefit: terms can be <b>negotiated</b> to hedge the customer's exposure more closely (non-listed strike/expiry, several underlyings, nonstandard payoff, <b>knock-in</b> options triggered by an event). "
            "Disadvantages: <b>credit risk</b>; the trade must be closed with the same counterparty, and without dealer competition a good price is unlikely. "
            "Dubious benefits: the market is <b>not transparent</b> → worse prices (banks deliberately kept products like variance swaps and CDS off exchanges to avoid competition); "
            "no universally enforced collateral → banks can take more risk than they can handle. Much of the subprime crisis could have been avoided had the instruments been exchange-cleared and properly collateralized."),
         d={"tr": {"intu": "Terzi işi takım elbise: tam oturur ama pahalıdır ve iade edemezsin.",
                   "simple": "OTC = esneklik karşılığı kredi riski, şeffafsızlık, kötü çıkış fiyatı.",
                   "use": "Bir yapılandırılmış ürün ya da OTC opsiyon teklifinde çıkış maliyetini ve karşı taraf riskini fiyata dahil etmek için.",
                   "hook": "'OTC: terzi işi, iade yok.'"},
            "en": {"intu": "A tailored suit: fits perfectly but is expensive and can't be returned.",
                   "simple": "OTC = flexibility in exchange for credit risk, opacity and poor exit prices.",
                   "use": "To price exit cost and counterparty risk into a structured product or OTC option quote.",
                   "hook": "'OTC: bespoke, no returns.'"}}),
    dict(id="sot-02-025", t="atom", src="18",
         q=("Kullanım ve atama (exercise and assignment) ABD'de nasıl işler? Vadede ITM opsiyonlara ne olur? Hisseler ne zaman teslim edilir?",
            "How do exercise and assignment work in the US? What happens to ITM options at expiry? When must shares be delivered?"),
         a=("Call kullanılırsa satıcı hisse teslim eder, put kullanılırsa strike'tan hisse alır; kullanan call'da strike'ı öder, put'ta hisseyi teslim eder. "
            "Kullanım talebi takas üyesi aracılığıyla OCC'ye; son işlem gününden önce 10:00–20:00 ET arası, vade günü 17:30 ET'ye kadar (kitap dönemi). "
            "Vade günü OCC, takas üyesi aksini söylemedikçe <b>parada (ITM) biten tüm opsiyonları otomatik kullanır</b>. OCC yükümlülüğü ilgili short pozisyonu olan bir takas üyesine <b>rastgele atar</b>, "
            "o da müşterilerinden birine atar. Hisseler kullanım bildiriminin kabulünden sonraki <b>3. iş günü 13:00 ET</b>'ye kadar teslim edilmeli.",
            "If a call is exercised the seller delivers shares; if a put, he buys shares at the strike; the exerciser pays the strike for a call or delivers shares for a put. "
            "Exercise requests go via a clearing member to the OCC, between 10 a.m. and 8 p.m. ET before the last trading day, and by 5:30 p.m. ET on expiry day (book era). "
            "On expiry the OCC <b>automatically exercises all options that expire in the money</b> unless the clearing member instructs otherwise. The OCC <b>randomly assigns</b> the obligation to a clearing member with a short position, "
            "who assigns it to a customer. Shares must be delivered by <b>1 p.m. ET on the third business day</b> after the OCC accepts the exercise notice."),
         d={"tr": {"intu": "Short opsiyon sahibi, atanmanın ne zaman ve kime geleceğini seçemez: rastgele.",
                   "simple": "Kullan → OCC → rastgele atama → T+3 teslim; ITM otomatik kullanılır.",
                   "use": "Vadede ve erken kullanımda beklenmedik hisse pozisyonuna (pin riski, Bölüm 12) hazırlıklı olmak için.",
                   "hook": "'ITM ise otomatik, atanma rastgele.'"},
            "en": {"intu": "A short option holder cannot choose when or whether assignment comes: it is random.",
                   "simple": "Exercise → OCC → random assignment → T+3 delivery; ITM is auto-exercised.",
                   "use": "To be ready for unexpected stock positions at expiry and on early exercise (pin risk, Ch. 12).",
                   "hook": "'ITM is automatic, assignment is random.'"}}),
    dict(id="sot-02-026", t="atom", src="18",
         q=("Opsiyon trading'inde maliyetler hangi noktalarda oluşur? 'Margin' kelimesi opsiyonda hisse piyasasındakinden nasıl farklıdır?",
            "Where do trading costs arise in options? How does 'margin' in options differ from its use in stocks?"),
         a=("Maliyetler: her alım-satımda broker <b>komisyonu</b>; kullanımda alınıp satılan hisse için komisyon; her emirde borsa ve takas kuruluşu <b>ücretleri</b>. "
            "Hissede 'marjinle almak' = nakdin en az %50'sini koyup kalanını broker'dan borç almak. Opsiyonda <b>margin</b> = sözleşme yükümlülüğünü yerine getirebileceğini garanti etmek için yatırılan "
            "<b>teminat</b> (nakit ya da menkul kıymet). Minimumları OCC belirler, broker'lar genelde daha fazlasını ister.",
            "Costs: a broker <b>commission</b> on every trade; commission on the stock bought or sold on exercise; exchange and clearing <b>fees</b> on each order. "
            "In stocks, 'buying on margin' = putting up at least 50% of the cash and borrowing the rest. In options, <b>margin</b> = <b>collateral</b> (cash or securities) posted to guarantee you can meet "
            "your contract obligations. The OCC sets minimums; brokers often charge more."),
         d={"tr": {"intu": "Hissede margin borç, opsiyonda margin güvence.",
                   "simple": "Opsiyon margini = teminat.",
                   "use": "Bir stratejinin getirisini, bağladığı teminata göre (getiri/teminat) ölçmek için.",
                   "hook": "'Hissede borç, opsiyonda rehin.'"},
            "en": {"intu": "In stocks margin is a loan; in options margin is a guarantee.",
                   "simple": "Option margin = collateral.",
                   "use": "To measure a strategy's return against the collateral it ties up (return on margin).",
                   "hook": "'Stocks: a loan. Options: a pledge.'"}}),
    dict(id="sot-02-027", t="formul", src="19",
         q=("Strategy-based margin: long ve short opsiyon için kural nedir? Örnek: dayanak 100'deyken 105 call 3,00'ten satılıyor. Margin ne?",
            "Strategy-based margin: what is the rule for long and short options? Example: sell the 105 call at 3.00 with the underlying at 100. What is the margin?"),
         a=("Long opsiyon: <b>tam ödenir</b>; satın almayı borçla finanse etmek yasaktır. Short call/put: şunların büyüğü: (a) satış geliri + dayanak değerinin %20'si − opsiyonun OTM miktarı; "
            "(b) satış geliri + dayanak değerinin %10'u. Satış geliri başlangıç marjinine sayılabilir. Örnek: "
            "\\(300 + 0{,}2 \\times 100 \\times 100 - 5 \\times 100 = 1800\\); \\(300 + 0{,}1 \\times 100 \\times 100 = 1300\\). Büyüğü 1.800$; satış geliri 300$ düşülünce <b>1.500$</b>.",
            "Long option: <b>paid in full</b>; borrowing to finance the purchase is illegal. Short call/put: the greater of (a) sale proceeds + 20% of the underlying value − the amount out of the money; "
            "(b) sale proceeds + 10% of the underlying value. Proceeds can be applied to the initial margin. Example: "
            "\\(300 + 0.2 \\times 100 \\times 100 - 5 \\times 100 = 1800\\); \\(300 + 0.1 \\times 100 \\times 100 = 1300\\). The greater is $1,800; minus the $300 proceeds = <b>$1,500</b>."),
         d={"tr": {"intu": "OTM miktarı düşülür çünkü opsiyonun zarara geçmesi için önce o kadar hareket gerekir; %10 tabanı derin OTM'de bile bir minimum koyar.",
                   "simple": "max(gelir + %20·S − OTM, gelir + %10·S) − gelir.",
                   "sym": [["\\(P\\)", "satış geliri (prim × 100)"], ["\\(S\\)", "dayanak değeri (fiyat × 100)"], ["OTM", "opsiyonun paranın dışında olduğu miktar × 100"]],
                   "steps": ["\\(P = 3 \\times 100 = 300\\).", "(a) \\(300 + 2000 - 500 = 1800\\).", "(b) \\(300 + 1000 = 1300\\).", "\\(\\max = 1800\\); \\(1800 - 300 = 1500\\) ek nakit."],
                   "use": "Short opsiyon stratejisinin teminat ihtiyacını ve teminat üzerinden getirisini hesaplamak için.",
                   "hook": "'%20 eksi OTM, en az %10.'"},
            "en": {"intu": "The OTM amount is subtracted because the option needs that much move before it loses; the 10% floor keeps a minimum even deep OTM.",
                   "simple": "max(proceeds + 20%·S − OTM, proceeds + 10%·S) − proceeds.",
                   "sym": [["\\(P\\)", "sale proceeds (premium × 100)"], ["\\(S\\)", "underlying value (price × 100)"], ["OTM", "amount out of the money × 100"]],
                   "steps": ["\\(P = 3 \\times 100 = 300\\).", "(a) \\(300 + 2000 - 500 = 1800\\).", "(b) \\(300 + 1000 = 1300\\).", "\\(\\max = 1800\\); \\(1800 - 300 = 1500\\) extra cash."],
                   "use": "To compute a short-option strategy's margin need and its return on margin.",
                   "hook": "'20% minus OTM, at least 10%.'"}}),
    dict(id="sot-02-028", t="atom", src="19",
         q=("Covered call (short call + long hisse) için strategy-based margin nedir ve neden call için ek margin gerekmez?",
            "What is the strategy-based margin for a covered call (short call + long stock), and why is no extra margin needed for the call?"),
         a=("Hisse değerinin <b>%50'si</b>; call satış geliri gerekli marjini azaltmak için kullanılabilir. Call için ek margin yok, çünkü opsiyondan doğacak her zarar <b>hissedeki artışla dengelenir</b>.",
            "<b>50%</b> of the equity value; the call proceeds can reduce the margin needed. No extra margin for the call, because any loss on the option is <b>offset by the rise in the stock</b>."),
         d={"tr": {"intu": "Call'un zararı ancak hisse yükselirse doğar ve o zaman hisse kazanır.",
                   "simple": "Covered call margini = hissenin %50'si − call geliri.",
                   "use": "Portföyde tutulan hisselere call yazarak getiri artırma stratejisinin teminat yükünü bilmek için.",
                   "hook": "'Hisse call'u örter.'"},
            "en": {"intu": "The call loses only if the stock rises, and then the stock gains.",
                   "simple": "Covered call margin = 50% of the stock − call proceeds.",
                   "use": "To know the margin load of writing calls on stock you hold for extra income.",
                   "hook": "'The stock covers the call.'"}}),
    dict(id="sot-02-029", t="atom", src="18–20",
         q=("Strategy-based margin ile portfolio margin farkı nedir? Portfolio margin hangi senaryolarla test eder ve hangi ayarlamaları içerir?",
            "How does strategy-based margin differ from portfolio margin? Which scenarios does portfolio margin test, and what adjustments does it include?"),
         a=("<b>Strategy-based</b>: her pozisyon tipi için en kötü senaryoya karşı broker'ı koruyan kurallar; daha muhafazakâr, müşteri hesaplarında. <b>Portfolio margin</b>: market maker hesaplarında standart; "
            "Nisan 2007'den beri bazı hisse sınıflarında tüm müşterilere açık. Bir fiyatlama modeliyle pozisyonun kaybı dayanağın farklı fiyatlarında hesaplanır, <b>en büyük kayıp = margin</b>. "
            "Aralıklar: hisse ±%15; küçük şirket geniş endeksleri ±%10; büyük şirket geniş endeksleri −%6/+%8. Aralık 8 eşit parçaya bölünür, 8 noktada ve iki uçta kayıp hesaplanır. "
            "Ayarlamalar: minimum 37,50$; 'benzer' sınıflar (SPX ve OEX) birbirini dengeler varsayılır; fiyat kaydırmasına ek olarak <b>volatilite kaydırması</b> da uygulanabilir.",
            "<b>Strategy-based</b>: rules insuring the broker against the worst case for each position type; more conservative, for customer accounts. <b>Portfolio margin</b>: standard for market makers; "
            "since April 2007 approved for all customers in some stock classes. A pricing model computes the loss at different underlying prices; the <b>largest loss = the margin</b>. "
            "Ranges: stocks ±15%; small-cap broad indices ±10%; large-cap broad indices −6%/+8%. The range is split into eight equal units and the loss computed at each point and the two extremes. "
            "Adjustments: minimum $37.50; 'similar' classes (SPX and OEX) assumed to offset; a <b>volatility shift</b> can be applied as well as the price shift."),
         d={"tr": {"intu": "Kural listesi yerine portföyün kendisini stres testine sokmak: hedge'li pozisyonlar daha az teminat bağlar.",
                   "simple": "Portfolio margin = senaryo ızgarasındaki en büyük kayıp.",
                   "use": "Hedge'li bir opsiyon kitabının teminatını ve riskini senaryo bazında düşünmek için; VİOP'taki risk temelli teminat (SPAN benzeri) mantığıyla karşılaştır.",
                   "hook": "'Izgarada en kötü nokta = teminat.'"},
            "en": {"intu": "Stress-test the portfolio itself instead of applying a rule list: hedged positions tie up less collateral.",
                   "simple": "Portfolio margin = the largest loss across the scenario grid.",
                   "use": "To think about a hedged option book's margin and risk by scenario; compare with risk-based (SPAN-like) margining on your exchange.",
                   "hook": "'Worst point on the grid = the margin.'"}}),
    dict(id="sot-02-030", t="zorlayici", src="20",
         q=("Bölüm 2'nin iki maddelik özeti nedir?", "What is Chapter 2's two-point summary?"),
         a=("(1) Sözleşme şartlarını <b>tam anlamadan asla işlem yapma</b>. (2) İşlem yaparken sözleşme detaylarını <b>fazla kontrol etme tarafında hata yap</b>.",
            "(1) <b>Never trade until you fully understand the contract specifications</b>. (2) When trading, <b>err on the side of overchecking</b> the contract details."),
         d={"tr": {"intu": "Sıkıcı olan kısım en pahalı hataların saklandığı yer.",
                   "simple": "Şartları bil, iki kez kontrol et.",
                   "use": "Bölümü bir kurala indirmek için.",
                   "hook": "'Sıkıcı iyidir.' (Squid)"},
            "en": {"intu": "The boring part is where the most expensive mistakes hide.",
                   "simple": "Know the specs, check twice.",
                   "use": "To compress the chapter into one rule.",
                   "hook": "'Boring is good.' (Squid)"}}),
    dict(id="sot-02-031", t="uygulama", src="9–20",
         q=("Haftalık uygulama: VİOP'ta işlem gören bir pay opsiyonu ve BIST 30 endeks opsiyonu için altı sözleşme şartını (tip, dayanak, strike aralığı, vade, stil, kontrat büyüklüğü), "
            "uzlaşma şeklini, fiyat adımını ve teminat yöntemini Borsa İstanbul ve Takasbank resmi kaynaklarından çıkar.",
            "Weekly exercise: from official Borsa İstanbul and Takasbank sources, write down the six specs (type, underlying, strike grid, expiry, style, contract size), "
            "settlement, tick size and margin method for a VİOP single-stock option and the BIST 30 index option."),
         a=("Açık uçlu. Kaynak: borsaistanbul.com sözleşme şartnameleri, Takasbank teminat (risk) yöntemi dokümanları. Not al ve tarihle: kontrat büyüklüğü (çarpan), Avrupa/Amerikan, nakit/fiziki uzlaşma, "
            "vade günü, son işlem saati, pay bölünmesi ve sermaye artırımında düzeltme yöntemi. Karşılaştır: Sinclair'in anlattığı OCC/ABD yapısından farklar neler?",
            "Open-ended. Sources: borsaistanbul.com contract specifications, Takasbank margin (risk) methodology documents. Note and date: contract size (multiplier), European/American, cash/physical settlement, "
            "expiry day, last trading time, adjustment method for splits and rights issues. Compare: how does it differ from the OCC/US structure Sinclair describes?"),
         d={"tr": {"intu": "Bölüm 2'nin dersi ('şartları bil') kendi piyasanda uygulanmadıkça teori kalır.",
                   "simple": "VİOP opsiyon şartnamesini oku ve özetle.",
                   "use": "İlk VİOP opsiyon işleminden önce kendi kontrol listeni oluşturmak için.",
                   "hook": "'Önce şartname, sonra emir.'"},
            "en": {"intu": "Chapter 2's lesson ('know the specs') stays theory until applied to your own market.",
                   "simple": "Read and summarize the VİOP option specifications.",
                   "use": "To build your own checklist before your first VİOP option trade.",
                   "hook": "'Spec sheet first, order second.'"}}),
]
