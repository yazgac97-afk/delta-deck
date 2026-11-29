CHAPTER = {"no": 12, "pages": "215–226",
           "title": {"tr": "Vade sonu trading", "en": "Expiration trading"}}

def C(id, t, src, q, a, d, ex=None, img=None):
    out = dict(id=id, t=t, src=src, q=q, a=a, d=d)
    if ex: out["ex"] = ex
    if img: out["img"] = img
    return out

def dd(tr, en):
    return {"tr": tr, "en": en}

_T = [5, 4, 3, 2, 1, 0.5, 0.25]
DIAGRAMS = {
    "theta": ("payoff", {"title": "ATM call (S=K=100, σ=50%): value vs daily theta", "xlabel": "Days to expiry", "ylabel": "$", "ticks": True, "hline0": True,
        "lines": [(_T, [2.334, 2.088, 1.808, 1.476, 1.044, 0.738, 0.522], "option value"),
                  (_T, [-0.233, -0.261, -0.301, -0.369, -0.522, -0.738, -1.044], "theta per day", "dashed")],
        "marks": [(0.5, "0.5 d")]}),
}

CARDS = [
    C("sot-12-001", "atom", "215",
      ("Vade sonunun opsiyon trader'ı için iki yönü nedir? BSM'nin vade civarında 'çöktüğü' iddiasına Sinclair ne der?",
       "What are the two sides of expiration for an option trader? What does Sinclair say to the claim that BSM 'breaks down' near expiration?"),
      ("Vade sonuna özgü riskler var; iyi haber, vade sonu kârlı işlemler için yeni fırsatlar da yaratır. Bazı trader'lar yanlışlıkla BSM'nin vade civarında 'çöktüğüne' inanır: model ancak bir zamanlar 'çalıştıysa' çökebilir. "
       "Modelin düşünceleri organize eden bir <b>çerçeve</b> olduğu bakış açısı vade civarında da geçerli; ama varsayımların sınırlarını anlamak her zamankinden önemli, çünkü bazıları burada daha az geçerli.",
       "There are risks unique to expiration; the good news is it also creates new opportunities for profitable trades. Some traders mistakenly believe BSM 'breaks down' near expiration: a model can only 'break' if it ever 'worked'. "
       "The view of the model as a <b>framework</b> for organizing thoughts still applies; but understanding the limits of its assumptions matters more than ever, as some are less applicable here."),
      dd({"intu": "Model bozulmaz; sadece varsayımları vade civarında daha çok zorlanır.", "simple": "Vade = özel riskler + özel fırsatlar.",
          "use": "Vade haftasında modelin hangi varsayımlarının (sürekli hedge, sabit vol) zayıfladığını bilerek pozisyon yönetmek için.", "hook": "'Hiç çalışmayan model çökmez.'"},
         {"intu": "The model doesn't break; its assumptions just get stressed more near expiry.", "simple": "Expiry = special risks + special opportunities.",
          "use": "To manage positions in expiry week knowing which assumptions (continuous hedging, constant vol) weaken.", "hook": "'A model that never worked can't break.'"})),
    C("sot-12-002", "formul", "215–216 (Tablo 12.1)",
      ("'Pinning' nedir? Strike'lar 5$ aralıklıysa rastgele bir fiyat bir strike'ın 10 cent yakınında ne sıklıkla kapanmalı? Sinclair'in Dow ve NASDAQ 100 çalışması ne buldu?",
       "What is 'pinning'? With strikes $5 apart, how often should a random price close within 10 cents of a strike? What did Sinclair's Dow and NASDAQ 100 study find?"),
      ("Dayanak vade sonunda bir strike'ta ya da çok yakınında kapanırsa <b>pinlenmiş</b> denir; fiyat hareketi rastgele ve strike'lar özel olmasaydı beklenenden çok daha sık olur. 10 cent mesafe, 20 cent'lik bir pencere: \\(0{,}2/5 = 0{,}04\\). "
       "Çalışma: Dow 30 ve NASDAQ 100 hisseleri, Ocak 2002–Haziran 2009 (başlangıç tüm hisselerin ondalık fiyatlandığı dönem). <b>Dow</b>: 10 cent %5,65 (beklenen %4, t = 3,62), 20 cent %9,97 (beklenen %8, t = 3,50). <b>NASDAQ</b>: 10 cent %5,35 (t = 4,26), 20 cent %9,48 (t = 3,22). "
       "Pinning gerçek bir etki; t değerleri %5 düzeyinde istatistiksel olarak anlamlı.",
       "If the underlying settles at or very near a strike at expiration it's <b>pinned</b>; it happens far more than expected if price action were random and strikes nothing special. Within 10 cents is a 20-cent window: \\(0.2/5 = 0.04\\). "
       "Study: Dow 30 and NASDAQ 100 stocks, January 2002–June 2009 (start chosen so all stocks traded in decimals). <b>Dow</b>: 10 cents 5.65% (expected 4%, t = 3.62), 20 cents 9.97% (expected 8%, t = 3.50). <b>NASDAQ</b>: 10 cents 5.35% (t = 4.26), 20 cents 9.48% (t = 3.22). "
       "Pinning is real; the t-scores are significant at the 5% level."),
      dd({"intu": "Vade günü strike'lar mıknatıs gibi davranır.", "simple": "Beklenen %4, gözlenen ~%5,5.",
          "sym": [["0{,}2/5", "20 cent'lik pencere / strike aralığı"], ["t", "t istatistiği (> 2 anlamlı)"]],
          "steps": ["Pencere = 2 × 10 cent = 0,20$.", "Strike aralığı 5$ → \\(0{,}2/5 = %4\\).", "Gözlenen %5,65 → t = 3,62."],
          "use": "VİOP/BİST'te vade günlerinde dayanakların strike yakınında kapanma sıklığını kendi verinle test etmek için.", "hook": "'Strike mıknatıstır.'"},
         {"intu": "On expiry day strikes act like magnets.", "simple": "Expected 4%, observed ~5.5%.",
          "sym": [["0.2/5", "20-cent window / strike spacing"], ["t", "t-statistic (> 2 significant)"]],
          "steps": ["Window = 2 × 10 cents = $0.20.", "Spacing $5 → \\(0.2/5 = 4\\%\\).", "Observed 5.65% → t = 3.62."],
          "use": "To test with your own data how often underlyings close near strikes on expiry days.", "hook": "'Strikes are magnets.'"})),
    C("sot-12-003", "atom", "216–217 (Tablo 12.2)",
      ("Aynı çalışma vade dışı günlerde ne gösterir? Opsiyonu olmayan hisseler için diğer çalışmalar ne buldu? Bundan ne sonuç çıkar?",
       "What does the same study show on non-expiration days? What did other studies find for stocks without listed options? What follows?"),
      ("Vade dışı günler: Dow 10 cent %4,2 (t = 1,57), 20 cent %8,08 (t = 0,41); NASDAQ %4,06 (t = 0,83), %8,03 (t = 0,22). t değerleri pozitif ama <b>2'den küçük</b>: strike'lara yakın kapanma eğilimi olabilir ama normalde anlamlı sayılacak kadar kanıt yok; her durumda vade günündekinden az. "
       "Diğer çalışmalar: <b>opsiyonu olmayan hisselerde</b> böyle bir pinning yok. Sonuç: pinning vade gününe özgü ve bir şekilde opsiyon piyasasından etkileniyor; o gün hisseleri strike'lara doğru 'çeken' bir şey oluyor.",
       "Non-expiration days: Dow 10 cents 4.2% (t = 1.57), 20 cents 8.08% (t = 0.41); NASDAQ 4.06% (t = 0.83), 8.03% (t = 0.22). The t-scores are positive but <b>below two</b>: maybe a tendency to settle near strikes, but less evidence than normally considered significant; certainly less than on expiry days. "
       "Other studies: no such pinning in <b>stocks with no listed options</b>. So pinning is unique to expiration and somehow driven by the option market; something 'pulls' stocks to strikes that day."),
      dd({"intu": "Kontrol grubu (vade dışı günler, opsiyonsuz hisseler) etkinin opsiyonlardan geldiğini gösterir.", "simple": "Vade dışı: t < 2; opsiyonsuz: pinning yok.",
          "use": "Bir piyasa anomalisini test ederken doğru kontrol grubunu kurmanın örneği olarak.", "hook": "'Opsiyon yoksa pin de yok.'"},
         {"intu": "The control groups (non-expiry days, optionless stocks) show the effect comes from options.", "simple": "Non-expiry: t < 2; no options: no pinning.",
          "use": "As an example of building the right control group when testing an anomaly.", "hook": "'No options, no pin.'"})),
    C("sot-12-004", "zorlayici", "217",
      ("Pinning market maker'ların short opsiyonlarını değersiz bitirmek için işbirliği yapmasının sonucu mu? Neden?",
       "Is pinning the result of market makers colluding to make their short options expire worthless? Why?"),
      ("Hayır. Dayanak fiyatlarının kasıtlı manipülasyonu gerçekten olur ve vade civarında da yapıldı; ama <b>pahalıdır</b>, çok hisse trade etmek gerekir, bu da genelde market maker'ların mali gücünün ötesinde. Ayrıca kasıtlı manipülasyonla pinleme <b>likit olmayan</b> menkullerde daha kolay olurdu; oysa pinning'in çoğu orada olmuyor. "
       "Pinning gerçekten market maker'ların faaliyetinden kaynaklanıyor ama daha karmaşık bir şekilde, ve dikkatli olmazlarsa kolayca <b>aleyhlerine</b> işler.",
       "No. Deliberate manipulation does occur, including around expiration; but it's <b>costly</b>, needing a lot of stock traded, generally beyond market makers' means. Also, pinning by manipulation would be easier in <b>illiquid</b> securities; that's not where most pinning occurs. "
       "Pinning is indeed due to market makers' activities, but in a more complex way, and unless careful it can easily be to their <b>detriment</b>."),
      dd({"intu": "Etki bir komplo değil, hedge mekaniğinin yan ürünü.", "simple": "Manipülasyon pahalı ve likit olmayan yerde olurdu; pin likit hisselerde.",
          "use": "Vade günü fiyat hareketlerini komplo teorisi yerine akış mekaniğiyle açıklamak için.", "hook": "'Komplo değil, hedge.'"},
         {"intu": "The effect is not a conspiracy but a by-product of hedging mechanics.", "simple": "Manipulation is costly and would favor illiquid names; pinning is in liquid ones.",
          "use": "To explain expiry-day moves through flow mechanics rather than conspiracy.", "hook": "'Not collusion, hedging.'"})),
    C("sot-12-005", "atom", "217",
      ("Basitleştirilmiş modelde (bir müşteri, bir market maker) pinning mekanizması nasıl işler?",
       "In the simplified model (one customer, one market maker), how does the pinning mechanism work?"),
      ("Müşteri market maker'a bir opsiyon satar. Birçok müşteri opsiyonları yön maruziyeti için trade eder, hedge etmez ya da aktif delta hedge yapan market maker'dan daha seyrek eder. Market maker opsiyonda long → long gamma: dayanak strike'ın <b>altındaysa alıcı</b>, <b>üstündeyse satıcı</b>. "
       "Vadeye yaklaştıkça strike yakınındaysak market maker'ın gamma'sı büyür, hedge'leri büyür → fiyatı strike'a doğru çeken bir baskı; etki vadeye kalan süre azaldıkça güçlenir.",
       "The customer sells an option to the market maker. Many customers trade options for directional exposure, so they don't hedge or hedge less than the actively delta-hedging market maker. The market maker is long the option → long gamma: <b>a buyer below</b> the strike, <b>a seller above</b> it. "
       "Near a strike as expiry approaches, his gamma grows and his hedges grow → pressure pulling the price to the strike, stronger as time to expiry shrinks."),
      dd({"intu": "Long gamma hedge'i ucuzu alıp pahalıyı satar: bu da fiyatı strike'a sabitler.", "simple": "Altta al, üstte sat → strike'a çekim.",
          "use": "Yüksek açık pozisyonlu strike'lar etrafında vade günü fiyat davranışını öngörmek için.", "hook": "'Long gamma hedge'i fiyatı strike'a çivi gibi çakar.'"},
         {"intu": "Long gamma hedging buys low and sells high, and that pins the price to the strike.", "simple": "Buy below, sell above → pull to the strike.",
          "use": "To anticipate expiry-day price behavior around high open-interest strikes.", "hook": "'Long gamma hedging nails the price to the strike.'"})),
    C("sot-12-006", "varyasyon", "217",
      ("Sadece zamanın delta üzerindeki etkisi bile fiyatı strike'a nasıl çeker? 100 strike call long, implied %50: dayanak 96 ve 104'te 5 günden 3 güne deltalar ve gereken hedge işlemleri nedir?",
       "How does the effect of time on delta alone pull the price to the strike? Long a 100-strike call, implied 50%: at 96 and 104, what are the deltas from five days to three days and the required hedge trades?"),
      ("<b>96'da</b>: 5 günde delta 0,25 → 25 hisse short hedge; 3 günde 0,19 → başka hiçbir şey olmasa bile <b>6 hisse almak</b> gerekir: strike'a doğru itme. <b>104'te</b>: 5 günde 0,76 → 76 hisse short; 3 günde 0,81 → <b>5 hisse daha satmak</b> gerekir: yine strike'a doğru baskı. "
       "Long put'larda da benzer analiz aynı sonucu verir: zamanın geçmesi hedge'leri fiyatı strike'a doğru hareket ettirecek şekilde ayarlatır.",
       "<b>At 96</b>: delta 0.25 at five days → short 25 shares; 0.19 at three days → even with nothing else happening, <b>buy 6 shares</b>: a push to the strike. <b>At 104</b>: 0.76 → short 76; 0.81 at three days → <b>sell 5 more</b>: again pressure to the strike. "
       "A similar analysis holds for long puts: the passage of time makes us adjust hedges in a way that moves the price toward the strike."),
      ex=("Python ile kontrol (BSM, r = 0, yıllık 365 gün): 96'da 5 gün 0,252, 3 gün 0,190; 104'te 5 gün 0,758, 3 gün 0,813. Kitaptaki değerlerle aynı.",
          "Checked in Python (BSM, r = 0, 365-day year): at 96, five days 0.252, three days 0.190; at 104, five days 0.758, three days 0.813. Matches the book."),
      d=dd({"intu": "OTM call'ın deltası zamanla erir, ITM'inki 1'e gider: iki durumda da hedge strike yönüne işlem yapar.", "simple": "96: +6 al; 104: −5 sat.",
            "sym": [["\\Delta", "call deltası"], ["\\partial\\Delta/\\partial t", "charm: deltanın zamanla değişimi"]],
            "steps": ["96: 0,25 → 0,19: hedge −25 → −19, 6 al.", "104: 0,76 → 0,81: hedge −76 → −81, 5 sat.", "İki durumda da işlem fiyatı 100'e iter."],
            "use": "Vade haftasında charm kaynaklı hedge akışlarını öngörmek için.", "hook": "'Zaman da hedge ettirir.'"},
           {"intu": "An OTM call's delta decays with time, an ITM call's goes to 1: either way the hedge trades toward the strike.", "simple": "96: buy 6; 104: sell 5.",
            "sym": [["\\Delta", "call delta"], ["\\partial\\Delta/\\partial t", "charm: delta's change with time"]],
            "steps": ["96: 0.25 → 0.19: hedge −25 → −19, buy 6.", "104: 0.76 → 0.81: hedge −76 → −81, sell 5.", "Both push the price to 100."],
            "use": "To anticipate charm-driven hedge flows in expiry week.", "hook": "'Time makes you hedge too.'"})),
    C("sot-12-007", "atom", "218 (Şekil 12.1–12.2)",
      ("Trader'lar hangi strike'a yerleşileceğini sezmeye başlayınca ne olur? Google 16 Ekim 2009 örneği neyi gösterir?",
       "What happens as traders sense which strike we'll settle near? What does the Google October 16, 2009 example show?"),
      ("Trader'lar o strike'ın opsiyonlarını agresif şekilde satar → implied vol çöker ve opsiyon sahipleri <b>daha da çok gamma</b> kazanır (pinning'i güçlendirir). Google'da 550 strike'ın implied vol'ü vade günü çöktü; fiyat 550'ye pinlendi: dayanağın 550 yakınında biteceği belli olunca vol çöktü. "
       "Pinning'e opsiyon sahiplerinin dinamik hedge'i yol açtığı için gerekenler: dayanak fiyatına yakın strike'larda <b>büyük açık pozisyon</b> ve <b>ödünç alması zor olmayan</b> hisseler (opsiyon sahibi hem hedge etmek ister hem edebilir).",
       "Traders aggressively sell that strike's options → implied vol collapses and option holders gain <b>even more gamma</b> (reinforcing the pin). For Google, the 550 strike's implied collapsed on expiry day; the price was pinned to 550: once it was obvious it would expire near 550, vol collapsed. "
       "Since option holders' dynamic hedging causes pinning, we need <b>large open interest</b> in strikes near the price and stocks <b>not hard to borrow</b> (holders want to hedge and can)."),
      dd({"intu": "Pin belirginleşince vol çöker, gamma artar, pin daha da güçlenir: kendini besleyen döngü.", "simple": "Pin → vol çöküşü → daha çok gamma → daha güçlü pin.",
          "use": "Vade günü öğleden sonra implied vol çöküşünü pin sinyali olarak okumak için.", "hook": "'Vol çökerse pin yakın.'"},
         {"intu": "As the pin becomes clear, vol collapses, gamma rises, the pin strengthens: a self-reinforcing loop.", "simple": "Pin → vol collapse → more gamma → stronger pin.",
          "use": "To read an afternoon implied-vol collapse on expiry day as a pin signal.", "hook": "'Vol collapses, pin is near.'"})),
    C("sot-12-008", "atom", "219",
      ("Pinning'e yol açan dört koşul nedir? Market maker diğer market maker'ların pozisyonunu nasıl tahmin eder? Vade günü getirileri hakkında hangi kanıt var?",
       "What are the four conditions that lead to pinning? How does a market maker guess other market makers' positions? What evidence is there about expiry-day returns?"),
      ("(1) Opsiyonlarda <b>büyük açık pozisyon</b>. (2) Delta hedge yapan katılımcıların <b>ATM opsiyonlarda long</b> olması: en kolay yol, kendi pozisyonunun kendi türündeki tüm trader'ları yansıttığını varsaymak; aktif bir market maker'ın diğer market maker'ların tersine pozisyonda olması neredeyse imkânsız. "
       "(3) <b>Ödünç alması zor olmayan</b> dayanak. (4) <b>Yön spekülasyonu için popüler</b> bir hisse. Ayrıca hisselerin vade gününde orantısız miktarda küçük getiri gösterdiğine dair bazı kanıtlar var: birçok hisse Perşembe akşamı kapandığı strike'a pinlenebilir.",
       "(1) <b>Large open interest</b> in options. (2) Delta-hedging participants are <b>long ATM options</b>: the easiest way to decide is to assume your position reflects all traders of your type; an active market maker can hardly be opposite the others. "
       "(3) An underlying <b>not hard to borrow</b>. (4) A stock <b>popular for directional speculation</b>. There's also some evidence of disproportionately many small returns on expiration day: many stocks would end pinned to the strike they closed near on Thursday evening."),
      dd({"intu": "Pin için gamma'nın doğru ellerde (hedge eden long'larda) ve hedge'in mümkün olması gerekir.", "simple": "Açık pozisyon, MM long ATM, kolay ödünç, spekülatif ilgi.",
          "use": "Vade öncesi hangi dayanakların pinlenme adayı olduğunu taramak için bir kontrol listesi.", "hook": "'Kendi pozisyonun, sürünün pozisyonudur.'"},
         {"intu": "A pin needs gamma in the right hands (long hedgers) and hedging to be possible.", "simple": "Open interest, MMs long ATM, easy borrow, speculative interest.",
          "use": "A checklist to screen pinning candidates before expiry.", "hook": "'Your position is the herd's position.'"})),
    C("sot-12-009", "kullanim", "219",
      ("Google neden aktif vade sonu trading'i için mükemmel bir aday? Pin belirginleşince hangi pozisyonlar kurulur?",
       "Why is Google an excellent candidate for active expiration trading? Once a pin is apparent, what positions are built?"),
      ("Pinning tek etken değil: Google kazançlarını vadeden önceki akşam açıklar → fiyat hareket eder ve hisseler kazanç verisine anında uyum sağlamaz (<b>kazanç sonrası drift</b>), yani gün içinde ciddi hareket edebilir ve açılıştaki strike yerleştiği strike olmayabilir. Ama kazanç açıklaması pinning için harika bir katalizör: çok sayıda ön ay opsiyonu yön spekülasyonu için alınmış olur. "
       "Google sık pinlenir (zamanın yaklaşık <b>%12</b>'sinde bir strike'ın 10 cent yakınında biter), ama pin strike'ını seçmek açılıştan epey sonra yapılmalı; nihai strike genelde son birkaç saatte belirginleşir. Çoğu hisse için bu geç, ama Google'ın fiyatı çok yüksek (25 Eylül 2009'da 492,48$) olduğu için opsiyonlarda son saatlerde bile ciddi prim kalır. "
       "Pin belirginleşince iyi risk/ödüllü pozisyon kurmak kolay: genelde tek pratik seçenek <b>short straddle</b>, ama ideali zararı <b>butterfly</b> ya da <b>ratio spread</b> ile sınırlamak.",
       "Pinning isn't the only thing happening: Google reports earnings the night before expiration → the price moves, and stocks don't adjust instantly (<b>post-earnings announcement drift</b>), so it may move a lot intraday and the opening strike may not be the settling one. But earnings are a great pinning catalyst: lots of front-month options get bought for directional speculation. "
       "Google is often pinned (within 10 cents of a strike about <b>12%</b> of the time), but picking the strike must be done well after the open; the final strike usually emerges with a few hours left. Too late for most stocks, but Google's high price ($492.48 on Sept 25, 2009) leaves significant premium even with hours left. "
       "Once a pin is apparent, a good risk-reward position is easy: a <b>short straddle</b> is often the only practical choice, but ideally cap losses with a <b>butterfly</b> or a <b>ratio spread</b>."),
      dd({"intu": "Yüksek fiyatlı, spekülatif ilgi gören hisse = son saatlerde bile trade edilecek prim.", "simple": "Pin belli olunca: short straddle, tercihen butterfly/ratio.",
          "use": "Vade günü öğleden sonra pinlenen dayanakta sınırlı riskli prim toplamak için.", "hook": "'Pin belli → kanatlı short vol.'"},
         {"intu": "High-priced, speculative names = premium to trade even in the last hours.", "simple": "Once pinned: short straddle, preferably butterfly/ratio.",
          "use": "To collect premium with capped risk in a pinned underlying on expiry afternoon.", "hook": "'Pin clear → winged short vol.'"})),
    C("sot-12-010", "atom", "219–220",
      ("'Pin riski' nedir ve kim maruz kalır? 100 call short'ken hisse 99,98'de kapanırsa neden hâlâ risk var?",
       "What is 'pin risk' and who is exposed? Short the 100 calls with the stock settling at 99.98, why is there still risk?"),
      ("Dayanak vade sonunda opsiyonun strike'ına yakın kapandığında oluşur; bu opsiyonlarda <b>short</b> olan herkes maruz kalır. Risk: opsiyonun kullanılıp kullanılmayacağını öngörmek imkânsız. "
       "Örnek: 100 call short, hisse 99,98 → teorik olarak 2 cent OTM, kullanım adayı değil; delta sıfır, standart modele göre hedge'siz. Ama artık atanma şansımızı olasılıksal değerlendirmeliyiz: haber var mı? 99,98$'lık bir şeye neden 100$ ödesin? Aslında çok sebep var: call sahibi hissenin yükseleceğini ve sonraki açılışta daha yüksek olacağını düşünebilir; ayrıca kullanarak 100$ alış fiyatını garantiler ve <b>slippage</b> hesaplamak zorunda kalmaz.",
       "It arises when the underlying settles close to an option's strike at expiration; anyone <b>short</b> these options is exposed. The risk: it's impossible to predict whether the option will be exercised. "
       "Example: short the 100 calls, stock 99.98 → theoretically two cents OTM, not an exercise candidate; delta zero, unhedged by a standard model. But now we need a purely probabilistic assessment of assignment: any news? Why pay $100 for something worth $99.98? Plenty of reasons: the holder may think it'll be higher at the next open; and exercising guarantees a $100 purchase price without <b>slippage</b>."),
      dd({"intu": "Strike'ta biten short opsiyon, hafta sonu boyunca bilinmeyen büyüklükte bir pozisyon demektir.", "simple": "Pin riski = kullanılır mı kullanılmaz mı belirsizliği.",
          "use": "Vade günü strike yakınındaki short opsiyonları kapatma kararı için.", "hook": "'2 cent OTM, %0 değil.'"},
         {"intu": "A short option finishing at the strike means a position of unknown size over the weekend.", "simple": "Pin risk = uncertainty over exercise.",
          "use": "To decide on closing near-strike short options on expiry day.", "hook": "'Two cents OTM isn't zero percent.'"})),
    C("sot-12-011", "zorlayici", "220",
      ("Tahvil opsiyonu hikâyesi pin riski hakkında ne öğretir? 20 ATM call long, 10 ATM put short olan net long opsiyon trader'ı neden yine de pin riskine maruz?",
       "What does the bond option story teach about pin risk? Why is a trader net long options (long 20 ATM calls, short 10 ATM puts) still exposed to pin risk?"),
      ("Büyük bir müşteri vade günü hafif OTM tahvil opsiyonu put'larını almaya başladı: binlercesine bir tick ödedi; tahvil opsiyon trader'ları satabildiklerini sattıktan sonra diğer pitlerden trader'lar daha fazla satmak için yalvarıyordu. Put'lar OTM bitti, sonra müşteri <b>kullandı</b>. Market maker'lar futures'ın sahibi oldu: OTM oldukları için piyasanın biraz altından; sorun o kadar çok sahip olmalarıydı ki toplu satış baskıları fiyatı düşürecekti. "
       "Müşteri put'ları pozisyonu likide etmenin piyasa etkisi maliyetinden ucuza alabileceğini hesaplamıştı. Bir şey gerçek olamayacak kadar iyi görünüyorsa muhtemelen öyledir. "
       "Strike'ı dayanağa yakın <b>herhangi bir</b> short opsiyonla maruzuz: 20 call long, 10 put short olsak bile short put'lar yüzünden riskteyiz. <b>Put-call paritesi pin riskinden kurtarmaz</b>.",
       "A large customer started buying slightly OTM bond option puts on expiry day: a tick for many thousands; after the bond option traders sold all they could, traders from other pits begged to sell more. The puts expired OTM, then the holder <b>exercised</b>. Market makers owned the futures, slightly below the market since OTM; the problem was they owned so many that their collective selling would drive the price lower. "
       "The customer had worked out he could buy the puts for less than the market-impact cost of liquidating. If something looks too good to be true, it probably is. "
       "We're exposed with <b>any</b> short option struck near the price: long 20 calls and short 10 puts, the short puts still expose us. <b>Put-call parity can't save us from pin risk</b>."),
      dd({"intu": "Net pozisyon önemli değil: atanma kararı karşı tarafın elinde olan her short opsiyon bir risk.", "simple": "Bedava prim tuzak olabilir; parite pin'i hedge etmez.",
          "use": "Vade günü 'neredeyse değersiz' opsiyon satışlarında likidite etkisini hesaba katmak için.", "hook": "'Bir tick'lik prim, bir dağlık pozisyon.'"},
         {"intu": "Net position doesn't matter: every short option whose exercise decision is the counterparty's is a risk.", "simple": "Free premium may be a trap; parity doesn't hedge the pin.",
          "use": "To account for liquidation impact when selling 'nearly worthless' options on expiry day.", "hook": "'One tick of premium, a mountain of position.'"})),
    C("sot-12-012", "kullanim", "220–221",
      ("Pin riskinin büyüklüğü için hangi iki şey ölçülür? Akıllı trader'lar ne yapar? Hangi piyasa sinyali dikkat ister? Nakdi uzlaşmalı opsiyonlarda pin riski var mı?",
       "Which two things measure pin risk's magnitude? What do sensible traders do? Which market signal needs care? Is there pin risk in cash-settled options?"),
      ("(1) Bir kapanıştan sonraki açılışa <b>ortalama hareket</b>: verilen pozisyonun aleyhimize gidebileceği miktar (lehimize de gidebilir, ama risk/belirsizlikten söz ettiğimiz için ortalama büyüklüğe bakarız). (2) Atanma nedeniyle pozisyonu olanların bunu çözmesinin olası <b>piyasa etkisi</b>: her zaman aleyhimize. "
       "Maliyetler ciddi olabilir; akıllı trader'lar vadeden önceki günlerde para ödeyip pozisyonları likide ederek pin riskini ortadan kaldırmaya çalışır. Ön ay <b>conversion'ları (ya da reversal'ları) saçma görünen fiyatlardan</b> işlem görmeye başlarsa dikkat: genelde pin riskinden kaçanlardan. "
       "Pin riski, trader'ın likide etmesi gereken plansız bir dayanak pozisyonu alma ihtimalinden doğduğu için <b>nakdi uzlaşmalı</b> opsiyonlarda yok: içsel değer nakit olarak gelir, nakit piyasa açılınca çözülmek zorunda değil. Ama nakdi opsiyonların kendi vade sorunu var.",
       "(1) The <b>average move</b> from one close to the next open: how far our assigned position could go against us (it could go in our favor, but for risk we use the average magnitude). (2) The likely <b>market impact</b> of those unwinding assigned positions: always against us. "
       "These costs can be significant; sensible traders often pay to liquidate positions in the days before expiry. Be wary if front-month <b>conversions (or reversals) trade at silly-looking prices</b>: usually people avoiding pin risk. "
       "Since pin risk comes from receiving an unplanned underlying position to liquidate, it's not an issue with <b>cash-settled</b> options: intrinsic value comes as cash, which needn't be unwound. But cash-settled options have their own expiration wrinkle."),
      dd({"intu": "Pin riski = gece boşluğu + zorunlu çözülmenin piyasa etkisi.", "simple": "Ölç: kapanış-açılış hareketi + likidasyon etkisi; önceden kapat.",
          "use": "Vade öncesi kapatma maliyetini pin riskinin beklenen maliyetiyle karşılaştırmak için.", "hook": "'Saçma conversion fiyatı = pin kaçışı.'"},
         {"intu": "Pin risk = overnight gap + market impact of forced unwinding.", "simple": "Measure: close-to-open move + liquidation impact; close early.",
          "use": "To compare pre-expiry closing costs with pin risk's expected cost.", "hook": "'Silly conversion prices = pin flight.'"})),
    C("sot-12-013", "kullanim", "221",
      ("'Forward riski' nedir? 100 adet derin ITM Nisan Eurostoxx (ESX) call long, Haziran vadeli ile hedge'liyken Nisan vadesinde ne olur ve ne yapılmalı? Pin riskinden farkı nedir?",
       "What is 'forward risk'? Long 100 deep ITM April Eurostoxx (ESX) calls, hedged with the June future, what happens at April expiry and what should be done? How does it differ from pin risk?"),
      ("Çoğu opsiyonda ITM biten opsiyon karşılığı dayanak pozisyonu verir (long call → long, long put → short, short call → short, short put → long); hedge olarak dengeleyici bir dayanak pozisyonu tuttuğumuz için vade sonrası net pozisyonumuz kalmaz. Nakdi uzlaşmalılarda öyle değil: genelde bir vadeli ya da başka bir varlıkla hedge ederiz ama vadede <b>nakit</b> alırız → vade pozisyonu hedge'i dengelemez; yön pozisyonu istemiyorsak vadesi gelen aydaki opsiyon deltalarımızı düzleştirmeliyiz. "
       "Örnek: en iyi hedge Haziran vadelisi, 100 short. Nisan vadesinde call'lar nakde döner ve <b>100 short futures</b> ile kalırız. Önlemek için aktif olarak call satıp futures alarak ya da bir broker aracılığıyla ters pozisyonu olup çözülmek isteyen bir karşı taraf bularak pozisyondan çıkarız. "
       "Pin riskinin aksine forward riski <b>tüm ITM opsiyonlar</b> için geçerli, sadece strike yakınında bitince değil.",
       "With most options an ITM expiry delivers the underlying (long call → long, long put → short, short call → short, short put → long); holding an offsetting hedge, we end flat. Not so with cash-settled options: we usually hedge with a future or other asset but receive <b>cash</b> at expiry → the expiry doesn't offset the hedge; to avoid a directional position, flatten option deltas in the expiring month. "
       "Example: the best hedge is the June future, short 100. At April expiry the calls become cash and we're left <b>short 100 futures</b>. To avoid this, actively sell calls and buy futures, or use a broker to find a counterparty with the opposite position looking to unwind. "
       "Unlike pin risk, forward risk applies to <b>any ITM options</b>, not just near a strike."),
      dd({"intu": "Opsiyon nakde dönünce hedge yetim kalır.", "simple": "Nakdi ITM vade + farklı vadeli hedge = açık yön pozisyonu.",
          "use": "Nakdi uzlaşmalı endeks opsiyonlarını farklı vadeli futures ile hedge ederken vade öncesi çözülme planı için.", "hook": "'Opsiyon nakde, hedge ortada.'"},
         {"intu": "When the option turns to cash, the hedge is orphaned.", "simple": "Cash-settled ITM expiry + different-month hedge = open directional position.",
          "use": "To plan pre-expiry unwinds when hedging cash-settled index options with other-month futures.", "hook": "'Option to cash, hedge left hanging.'"})),
    C("sot-12-014", "atom", "221–223",
      ("Yanlış opsiyonları kullanmanın üç örneği nedir (DAX, FTSE, Lorillard)? Sinclair bu hatalardan risk yönetimi için ne sonuç çıkarır?",
       "What are the three examples of exercising the wrong options (DAX, FTSE, Lorillard)? What risk-management conclusion does Sinclair draw?"),
      ("Opsiyonları kullanmamak para kaybettirir; kullanılmaması gerekenleri kullanmak çok daha fazla kaybettirebilir. (1) <b>DAX</b> opsiyonları ITM bitince her zaman otomatik kullanılmıyordu; büyük ve saygın bir Amerikan market making firmasından bir trader sadece ITM olanları değil <b>tüm</b> opsiyonlarını kullandı. DAX ~2.000, strike'lar 600–3.000, tick 10 DM → kullanılan her 3.000 call ~10.000 DM; market maker'ların bu OTM opsiyonlarda büyük pozisyonları olur (çoğu spread parçası): <b>milyonlarca dolarlık</b> hata. "
       "(2) <b>FTSE</b> opsiyonları da elle kullanılıyordu; nakdi endeks opsiyonu için alışılmadık şekilde hem Amerikan hem Avrupa tipi listeliydi. Bir trader vadesi gelen ITM'lerle birlikte <b>ikinci ay</b> opsiyonlarını da kullandı: bir aylık vol değerini kaybetti, yüz binlerce sterlinlik hata. "
       "(3) <b>Lorillard</b> (18 Eylül 2009): hisse ~73,6$; kapanıştan dakikalar önce 1,5 milyon hisselik alış emri fiyatı 75,3$'a itti; 75 call'lar ITM oldu ve otomatik kullanılacaktı. Sahiplerin ~%67'si kullandı (daha doğrusu 'kullanmamayı' başaramadı). Delta neredeyse sıfır olduğu için kimse hedge taşımıyordu; atanan short'lar hisse short oldu; Pazartesi 74,66$'dan açıldı ve <b>beklenmedik kâr</b>la kapattılar. "
       "Hatayı muhtemelen trader değil, kıdemsiz bir asistan yaptı (Cuma akşamları trader'lar defter tutmak için ofiste kalmaz); ama aynı asistanın bu kadar kaybettirebilecek işlem yapmasına izin verilir miydi? Risk yönetimi heyecanlı değil, çoğu sıkıcı ve basit işler; ama bu önemsiz olduğu anlamına gelmez.",
       "Failing to exercise loses money; exercising what shouldn't be can lose a lot more. (1) <b>DAX</b> options didn't always auto-exercise ITM; a trader from a large, respected American market-making firm exercised <b>all</b> his options. DAX ~2,000, strikes 600–3,000, tick 10 DM → each 3,000 call exercised cost ~10,000 DM; market makers hold large positions in such OTM options (often in spreads): a <b>multimillion-dollar</b> error. "
       "(2) <b>FTSE</b> options were manually exercised too; unusually for cash-settled index options, both American and European styles were listed. A trader exercised the <b>second-month</b> options along with expiring ITM ones: losing a month of vol value, several hundred thousand pounds. "
       "(3) <b>Lorillard</b> (Sept 18, 2009): stock ~$73.6; minutes before the close a 1.5-million-share buy order pushed it to $75.3; the 75 calls went ITM and would auto-exercise. ~67% of holders exercised (or failed to not exercise). With delta near zero nobody carried a hedge; assigned shorts were short stock; Monday it opened at $74.66 and they covered for a <b>windfall</b>. "
       "Probably not the trader but a junior assistant (traders don't stay Friday evenings for bookkeeping); but would the firm let that assistant make trades that could lose this much? Risk management isn't exciting; much is boring and menial; that doesn't make it unimportant."),
      ex=("Kontrol: DAX'ta 3.000 call, endeks 2.000 iken kullanılırsa \\((3.000 - 2.000) \\times 10\\) DM = 10.000 DM kayıp (kitapla aynı). Lorillard: 75'ten short olup 74,66'dan kapatan hisse başına 0,34$ kazanır.",
          "Check: exercising a 3,000 DAX call with the index at 2,000 loses \\((3{,}000 - 2{,}000) \\times 10\\) DM = 10,000 DM (matches the book). Lorillard: short at 75, covering at 74.66, makes $0.34 a share."),
      d=dd({"intu": "Vade operasyonu sıkıcıdır; tek bir yanlış tık milyonlara mal olabilir.", "simple": "Hepsini kullanma, ikinci ayı kullanma, kapanış sıçramasında körü körüne kullanma.",
            "use": "Vade sonu kullanım/atanma süreçleri için kontrol listesi ve yetki sınırları koymak için.", "hook": "'Sıkıcı ama hayati.'"},
           {"intu": "Expiry operations are boring; one wrong click can cost millions.", "simple": "Don't exercise everything, don't exercise month two, don't blindly exercise on a closing spike.",
            "use": "To set checklists and authority limits for exercise/assignment processes.", "hook": "'Boring but vital.'"})),
    C("sot-12-015", "atom", "223",
      ("Vade yaklaşırken Greek'lerin risk ölçüsü olarak kullanışlılığı neden azalır? Vade anında gamma nedir? Trader delta hedge'i nasıl değiştirmeli?",
       "Why do the Greeks lose usefulness as risk measures near expiration? What is gamma at expiry? How should the trader change delta hedging?"),
      ("<b>Vega ve rho</b> vadeye süre sıfıra giderken sıfıra gittiği için önemsizleşir. Daha önemlisi <b>gamma ve theta</b> oldukça yanıltıcı olur. Vade anında opsiyon ATM ise gamma <b>sonsuz</b>, başka yerde sıfır: tam opsiyonun bir dayanak pozisyonuna denk olmaktan değersiz olmaya geçtiği noktadayız; dayanak strike'ı geçerken delta 1 ile 0 arasında gidip gelir. "
       "Devasa hedge maliyetlerinden kaçınmak için trader sürekli delta hedge düşünmeyi bırakmalı, opsiyon deltasının vade değerine ulaştığından makul ölçüde emin olana kadar bekleyip <b>sonra</b> hedge etmeli. Muhtemelen bir dolardan az bir hareket söz konusu olduğu için göründüğü kadar endişe verici değil.",
       "<b>Vega and rho</b> become irrelevant as they go to zero with time to expiry. More crucially, <b>gamma and theta</b> become quite misleading. At expiry gamma is <b>infinite</b> if ATM and zero elsewhere: we're exactly where the option switches from equivalent to an underlying position to worthless; delta flips between one and zero as the price crosses the strike. "
       "To avoid enormous hedging costs, stop thinking in continuous delta hedging and wait until reasonably sure the delta has reached its expiring value, <b>then</b> hedge. Not as alarming as it sounds: probably a move of less than a dollar."),
      dd({"intu": "Vadede delta bir anahtar gibi açılıp kapanır; ona her anında hedge'le uymak spread'i yakar.", "simple": "Vega/rho → 0; gamma → ∞ (ATM); bekle, sonra hedge et.",
          "use": "Vade günü strike etrafında gidip gelen pozisyonu her geçişte hedge'lememek için.", "hook": "'Anahtar oturunca hedge et.'"},
         {"intu": "At expiry delta flips like a switch; chasing it on every flip burns the spread.", "simple": "Vega/rho → 0; gamma → ∞ (ATM); wait, then hedge.",
          "use": "Not to hedge every cross of the strike on expiry day.", "hook": "'Hedge once the switch settles.'"})),
    C("sot-12-016", "formul", "223–224 (Şekil 12.3–12.4)",
      ("Theta vade yakınında neden yanıltıcıdır? S = K = 100, implied %50, faiz sıfır olan call örneğinde kitap neyi gösterir?",
       "Why is theta misleading near expiry? What does the book show in the call example with S = K = 100, implied 50%, zero rates?"),
      ("Theta'nın önemi gamma'dan önce azalmaya başlar, vadeden birkaç gün önce bile tuhaf sayılar üretir. Sebep: theta bir günlük değer kaybını gösterecek şekilde <b>normalize</b> edilir; normalde doğrudan anlamlı bir sayı verir, ama vadeye yakın theta bir gün içinde çok hızlı değiştiği için anlamsızlaşır. "
       "Kitap: 'bir gün kala theta −1,17, ama opsiyonun tüm değeri 0,466'; çürüme açıkça opsiyon değerinden fazla olamaz. Theta, zamanın fonksiyonu olarak opsiyon değerinin <b>eğimi</b> ama genelde bir günlük değişim olarak ifade edilir. Sayısal yöntemle fiyatlıyorsan sorun olmaz: theta için kullandığın zaman adımı (theta'yı hangi periyotla ifade edersen et) istediğin kadar küçük yapılabilir. "
       "ATM'de değer \\(\\approx 0{,}4\\,S\\sigma\\sqrt{\\tau}\\), günlük theta \\(\\approx -\\frac{S\\sigma\\varphi(0)}{2\\sqrt{\\tau}}\\cdot\\frac{1}{365}\\): değer \\(\\sqrt{\\tau}\\) ile küçülürken theta \\(1/\\sqrt{\\tau}\\) ile büyür.",
       "Theta's relevance fades earlier than gamma's, often giving bizarre numbers several days out. Why: theta is <b>normalized</b> to a day's decay; normally useful, but near expiry theta changes too fast within a day to make sense. "
       "Book: 'with one day left theta is −1.17, but the whole option is worth only 0.466'; decay can't exceed the option's value. Theta is the <b>slope</b> of value against time but is usually quoted as a one-day change. With numerical pricing it's no problem: the time step for theta can be made arbitrarily small (whatever period you express it in). "
       "ATM, value \\(\\approx 0.4\\,S\\sigma\\sqrt{\\tau}\\) and daily theta \\(\\approx -\\frac{S\\sigma\\varphi(0)}{2\\sqrt{\\tau}}\\cdot\\frac{1}{365}\\): value shrinks like \\(\\sqrt{\\tau}\\) while theta grows like \\(1/\\sqrt{\\tau}\\)."),
      ex=("Python ile kontrol (BSM, 365 gün): <b>tam 1 gün</b> kala değer 1,044, günlük theta −0,522 (paradoks yok). Kitaptaki 0,466 ve −1,17 değerleri yaklaşık <b>0,2 gün</b> (~5 saat) kala çıkıyor: değer 0,467, theta −1,167. Yani '1 gün kala' etiketi yanlış; ana fikir doğru: günlük theta yaklaşık <b>yarım gün</b> kaldıktan sonra opsiyon değerini aşar.",
          "Checked in Python (BSM, 365 days): with <b>exactly one day</b> left the value is 1.044 and daily theta −0.522 (no paradox). The book's 0.466 and −1.17 correspond to about <b>0.2 days</b> (~5 hours) left: value 0.467, theta −1.167. So the 'one day left' label is wrong; the point stands: daily theta exceeds the option's value once about <b>half a day</b> remains."),
      d=dd({"intu": "Bir günlük theta, bir günden az ömrü kalan opsiyon için anlamsız bir birim.", "simple": "Değer ∝ √τ, theta ∝ 1/√τ → bir noktada |theta| > değer.",
            "sym": [["\\tau", "vadeye kalan süre (yıl)"], ["\\varphi(0) \\approx 0{,}399", "standart normal yoğunluk"], ["0{,}4\\,S\\sigma\\sqrt{\\tau}", "ATM değer yaklaşımı"]],
            "steps": ["1 gün: değer 1,044, theta −0,522.", "0,5 gün: değer 0,738 = |theta| 0,738.", "0,2 gün: değer 0,467, theta −1,167."],
            "use": "Vade günü risk raporundaki theta rakamlarını mutlak değil eğim olarak okumak için.", "hook": "'Theta günlük, ömür saatlik.'"},
           {"intu": "A one-day theta is a meaningless unit for an option with less than a day to live.", "simple": "Value ∝ √τ, theta ∝ 1/√τ → eventually |theta| > value.",
            "sym": [["\\tau", "time to expiry (years)"], ["\\varphi(0) \\approx 0.399", "standard normal density"], ["0.4\\,S\\sigma\\sqrt{\\tau}", "ATM value approximation"]],
            "steps": ["1 day: value 1.044, theta −0.522.", "0.5 day: value 0.738 = |theta| 0.738.", "0.2 day: value 0.467, theta −1.167."],
            "use": "To read expiry-day theta in risk reports as a slope, not an amount.", "hook": "'Theta per day, life in hours.'"}), img="theta"),
    C("sot-12-017", "zorlayici", "224–225",
      ("Trader'lar neden short strike'ta vadeye girmeyi (ve 'long'lardan short'lara geçmeyi) ideal görür? Teoride neden yanılıyorlar, pratikte neden haklılar? Altı maddelik özet nedir?",
       "Why do traders consider expiring at a short strike (and 'moving through longs to shorts') ideal? Why are they wrong in theory and right in practice? What is the six-point summary?"),
      ("En safça ifade: short strike'ta bitince tüm prim alınır çünkü opsiyon değersiz biter. Doğru, ama long opsiyonlardayken dayanak savrulursa da para kazanırız. Bölüm 11'in sonucu: strike'ta bitmek K/Z oynaklığını çok artırır ama implied long ve gerçekleşen yüksekse ya da implied short ve gerçekleşen düşükse kazanırız; kural vadede de her zaman da aynı. "
       "Gerçek dünya daha karmaşık: long opsiyonlardaysak delta hedge'imizin piyasa etkisiyle gerçekleşen vol'ü <b>bastırırız</b>; strike'ta olup gerçekleşen vol'ün yüksek olması nadir, varlığımız bunu sağlar. Short strike'ta olup yavaşça oraya yerleşirsek implied gerçekleşenden yüksek olmuştur: neredeyse tanım gereği lehte sonuç; hedge etmek de çok daha basit: <b>bekle ve um</b>. "
       "Özet: vadeye yakın hedge'in pratiği piyasaya hâkim; strike'ı geçen long pozisyonu hedge etmek vol'ü bastırır; hızla strike'ı geçen short'u hedge etmek vol'ü artırır; yavaşça strike'a yerleşen short'u hedge etmek piyasayı etkilemez (sadece bekle); hiç hedge gerekmeyen konumda olmak isteriz; bu ideal <b>long'lardan short'lara geçerek</b> sağlanır.",
       "Most naively: expiring at a short strike collects the whole premium as the option expires worthless. True, but if the underlying whips around while we're long we make money too. Chapter 11's result: expiring at a strike greatly raises P/L volatility, but we profit if long implied and realized is higher, or short implied and realized lower; at expiry as at any time. "
       "The real world is more complicated: long options, our delta hedging's market impact <b>dampens</b> realized vol; being at a strike with high realized vol is rare, our presence ensures it. Gently settling at a short strike means implied was above realized: almost by definition favorable; and much simpler to hedge: <b>wait and hope</b>. "
       "Summary: near expiry hedging practicalities dominate; hedging a long position crossing a strike dampens vol; hedging a short rapidly crossing a strike increases vol; hedging a short slowly settling to a strike doesn't impact the market (just wait); we want a position needing no hedging; this ideal is reached <b>through longs to shorts</b>."),
      dd({"intu": "Long gamma'nın hedge'i kendi kârını (vol'ü) bastırır; short strike'a sakin yerleşmek hedge'siz kazanç.", "simple": "Teoride fark yok; pratikte hedge etkisi short strike'ı ödüllendirir.",
          "use": "Vade haftasında pozisyonu long'lardan short'lara kaydıracak şekilde yapılandırmak için.", "hook": "'Long'lardan geç, short'ta uyu.'"},
         {"intu": "Long gamma's hedging dampens its own profit (vol); settling quietly at a short strike earns without hedging.", "simple": "No difference in theory; in practice hedging impact rewards the short strike.",
          "use": "To structure expiry-week positions to move through longs to shorts.", "hook": "'Through the longs, sleep at the shorts.'"})),
    C("sot-12-018", "atom", "225",
      ("Deneyimli trader'ların söyledikleri ile gerekçeleri arasındaki ilişki hakkında Sinclair ne der? Bushman ve jeolog benzetmesi nedir?",
       "What does Sinclair say about the relation between what experienced traders say and their reasons? What is the Bushman-geologist analogy?"),
      ("Deneyimli trader'ların aktaracak önemli bilgileri olur; söyledikleri doğru olabilir ama verdikleri <b>gerekçeler yanlış</b> olabilir. Bu bir sorun ama sebat etmekten başka seçenek yok. "
       "Çölde su arıyorsan, suyun tanrıların gözyaşı olduğunu düşünen bir Bushman'ı mı yoksa başka bir ülkedeki üniversitede çalışan bir jeoloğu mu dinlersin? Pratik bilgi, yanlış teoriyle paketlenmiş olsa bile değerlidir.",
       "Experienced traders often have important information; what they say may be true but their <b>reasons can be incorrect</b>. A problem, but we must persevere. "
       "Searching for water in a desert, would you listen to a Bushman who thinks water is the tears of the gods, or a geologist at a university in another country? Practical knowledge is valuable even wrapped in a wrong theory."),
      dd({"intu": "Sonucu doğru kural, açıklaması yanlış olsa bile kullanışlıdır.", "simple": "Ne söylediklerini al, neden'ini ayrıca kontrol et.",
          "use": "Masadaki 'eski usul' kuralları reddetmeden önce sonuçlarını test etmek için.", "hook": "'Bushman suyu bulur.'"},
         {"intu": "A rule with the right outcome is useful even if its explanation is wrong.", "simple": "Take what they say, check the why separately.",
          "use": "To test desk folklore's outcomes before dismissing it.", "hook": "'The Bushman finds the water.'"})),
    C("sot-12-019", "zorlayici", "225",
      ("Bölüm 12'yi dört maddede özetle.", "Summarize Chapter 12 in four points."),
      ("(1) Vade sonunda opsiyon trader'ının hedge faaliyeti dayanağın dinamiğini <b>dramatik biçimde değiştirebilir</b>. (2) Genelde bu, <b>dinamik hedge edene zarar verecek</b> şekilde olur. (3) <b>Pinning gerçek</b> bir etki. "
       "(4) Opsiyonun dayanağının ne olduğunu ve opsiyonların neyle hedge edildiğini unutma; aynı değillerse mümkün olduğunca çok <b>forward'ı çözmeye</b> çalış.",
       "(1) At expiration an option trader's hedging can <b>dramatically alter</b> the underlying's dynamics. (2) Generally in a way that <b>hurts the dynamic hedger</b>. (3) <b>Pinning is real</b>. "
       "(4) Remember what the option's underlying is and what the options are hedged with; if not the same, work to <b>unwind as many forwards</b> as possible."),
      dd({"intu": "Vade günü sen piyasayı etkilersin, piyasa da seni: hedge'in kendisi bir risk faktörü olur.", "simple": "Hedge piyasayı değiştirir, pin gerçek, forward'ları çöz.",
          "use": "Vade günü kontrol listesinin özeti olarak.", "hook": "'Vade günü hedge'in de pozisyon.'"},
         {"intu": "On expiry day you move the market and it moves you: the hedge itself becomes a risk factor.", "simple": "Hedging changes the market, pinning is real, unwind forwards.",
          "use": "As a summary of an expiry-day checklist.", "hook": "'On expiry day your hedge is a position too.'"})),
    C("sot-12-020", "uygulama", "215–226",
      ("Haftalık uygulama: VİOP pay ve endeks opsiyonlarının uzlaşma şeklini (fiziki teslimat mı nakdi mi) ve vade sonu kullanım kuralını (otomatik mi, talep üzerine mi) Borsa İstanbul'un resmî sözleşme şartlarından kontrol et. "
       "Son 12 vadede XU030 vadelisinin ya da likit bir dayanak hissenin vade günü kapanışının en yakın strike'a uzaklığını hesapla; strike aralığına göre rastgele beklentiyle karşılaştır.",
       "Weekly exercise: check from Borsa İstanbul's official contract specifications how VİOP stock and index options settle (physical or cash) and the expiry exercise rule (automatic or on request). "
       "For the last 12 expiries, compute the distance of the XU030 future's or a liquid underlying's expiry-day close to the nearest strike; compare with the random expectation given the strike spacing."),
      ("Açık uçlu. Kaynak: Borsa İstanbul VİOP sözleşme şartları (resmî site) ve veri terminali. Not et: uzlaşma tipi, kullanım tipi, strike aralığı, \\(2 \\times \\text{mesafe}/\\text{strike aralığı}\\) rastgele beklentisi, gözlenen oran. "
       "Sorular: Nakdi uzlaşmalıysa senin için asıl risk pin riski mi forward riski mi? Kendi hedge aracınla opsiyonun dayanağı aynı mı? Örneklem küçük olduğu için sonucu t testiyle yorumla.",
       "Open-ended. Source: Borsa İstanbul VİOP contract specs (official site) and a data terminal. Note: settlement type, exercise type, strike spacing, the random expectation \\(2 \\times \\text{distance}/\\text{spacing}\\), the observed rate. "
       "Questions: if cash-settled, is your real risk pin risk or forward risk? Is your hedge instrument the same as the option's underlying? With a small sample, interpret via a t-test."),
      dd({"intu": "Vade sonu risklerinin hangisinin seni ilgilendirdiği, kontratın uzlaşma şekline bağlı.", "simple": "Uzlaşma tipini öğren, pin'i kendi verinle test et.",
          "use": "VİOP'ta vade haftası risk yönetimi kurallarını belirlemek için.", "hook": "'Önce kontratı oku.'"},
         {"intu": "Which expiry risks concern you depends on how the contract settles.", "simple": "Learn the settlement type, test pinning with your own data.",
          "use": "To set expiry-week risk rules for VİOP positions.", "hook": "'Read the contract first.'"})),
]
