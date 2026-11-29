CHAPTER = {"no": 0, "pages": "xi–xviii", "short": "Ö",
           "label": {"tr": "Önsöz", "en": "Preface"},
           "title": {"tr": "Önsöz: profesyonel trading, matematiğin rolü, kitabın yapısı",
                     "en": "Preface: professional trading, the role of mathematics, structure of the book"}}

CARDS = [
    dict(id="sot-00-001", t="atom", src="xi",
         q=("Sinclair'e göre bir trader neden fiyatlama modeli (BSM) bilmeli, opsiyonları modelsiz de trade edebiliyorken?",
            "According to Sinclair, why should a trader know a pricing model (BSM) when options can be traded without one?"),
         a=("Modelsiz trade eden için her şey <b>özel durumdur</b>: her nüansı tek tek, düzenleyici bir ilke olmadan öğrenmek zorundadır. "
            "BSM, kimyadaki periyodik tablo gibi <b>sadeleştirici bir çerçeve</b> verir; bağlantısız gerçekleri ezberlemeye daha az enerji harcanır. "
            "Diğer her şey eşitken daha çok bilen trader daha çok kazanır ve yeni piyasalara daha kolay uyum sağlar.",
            "Without a model, everything is a <b>special situation</b>: every nuance must be learned individually with no organizing principle. "
            "BSM gives a <b>simplifying framework</b>, like the periodic table in chemistry, so less energy goes into remembering unconnected facts. "
            "All else equal, the trader with more knowledge makes more money and adapts more easily to new markets."),
         d={"tr": {"intu": "Model bir harita: her sokağı ezberlemek yerine şehrin planını bilirsin.",
                   "simple": "Model = bilgiyi bir arada tutan iskelet.",
                   "use": "Yeni bir ürün ya da piyasa gördüğünde onu bildiğin çerçeveye oturtmak için.",
                   "hook": "'BSM opsiyonların periyodik tablosu.'"},
            "en": {"intu": "A model is a map: instead of memorizing every street, you know the city plan.",
                   "simple": "Model = the skeleton that holds the knowledge together.",
                   "use": "To fit a new product or market into a framework you already know.",
                   "hook": "'BSM is the periodic table of options.'"}}),
    dict(id="sot-00-002", t="atom", src="xii",
         q=("Sinclair bu kitabın hedefini nasıl tanımlar?",
            "How does Sinclair define the goal of this book?"),
         a=("Zeki ve çalışkan birinin opsiyonlar hakkında hiçbir şey bilmezken, <b>meşru bir trading kurumunda</b> (banka, hedge fon, market making firması) "
            "profesyonel olarak trade edebilecek hale gelmesi için ihtiyaç duyacağı <b>tek kitap</b> olmak. Kolay okunsun diye sadeleştirilmemiştir; "
            "'ortalama kişi' trader olarak başarılı olamayacağı için hedef kitle o değildir.",
            "To be the <b>only book</b> an intelligent, diligent person would need to go from knowing nothing about options to trading professionally "
            "at a <b>legitimate trading operation</b> (a bank, a hedge fund or a market-making firm). It is deliberately not simplified, because the "
            "'average person' will not succeed as a trader."),
         d={"tr": {"intu": "Bir giriş kitabı değil, bir meslek el kitabı.",
                   "simple": "Sıfırdan profesyonel masaya kadar tek kaynak.",
                   "use": "Kitabı nasıl okuyacağını belirler: zor kısımlar atlanacak süs değil, mesleğin kendisi.",
                   "hook": "'Sıfırdan masaya, tek kitap.'"},
            "en": {"intu": "Not an introduction but a professional manual.",
                   "simple": "One source from zero to a professional desk.",
                   "use": "It sets how to read the book: the hard parts are the job itself, not decoration.",
                   "hook": "'Zero to desk, one book.'"}}),
    dict(id="sot-00-003", t="atom", src="xii",
         q=("Trader'ların yaklaşık %90'ının para kaybettiği iddiası neden doğrulanması zor bir sayıdır?",
            "Why is the claim that about 90% of traders lose money hard to verify?"),
         a=("(1) Veriye sahip olanlar (aracı kurumlar, takas üyeleri) müşterilerinin büyük çoğunluğunun battığını duyurmakta çıkar görmez. "
            "(2) Trader'larla röportaj yapmak işe yaramaz: <b>survivorship bias</b> (kendini trader diye tanıtanlar sadece batmamış olanlardır) ve "
            "herkes başarısını büyütüp kaybını küçültür. Sayı abartılı olsa bile sonuç aynı: çoğu insan trading'de başarısız olur.",
            "(1) Those holding the data (brokerages, clearing firms) have no interest in publicizing that most of their customers fail. "
            "(2) Interviewing traders does not help: <b>survivorship bias</b> (only those who have not gone bankrupt identify as traders) and "
            "everyone exaggerates successes and minimizes losses. Even if the figure is exaggerated, the implication stands: most people fail at trading."),
         d={"tr": {"intu": "Mezarlıktakiler röportaj vermez; sadece hayatta kalanları duyarsın.",
                   "simple": "Kaybedenler görünmez, kazananlar abartır.",
                   "use": "Bir stratejinin geçmiş başarısını değerlendirirken kimlerin örneklemden düştüğünü sormak için.",
                   "hook": "'Batanlar anket doldurmaz.'"},
            "en": {"intu": "The dead do not give interviews; you only hear the survivors.",
                   "simple": "Losers are invisible, winners exaggerate.",
                   "use": "When judging a strategy's track record, ask who dropped out of the sample.",
                   "hook": "'Bankrupt traders don't fill in surveys.'"}}),
    dict(id="sot-00-004", t="zorlayici", src="xii",
         q=("Trader'ların başarısızlığı için verilen iki standart bahane nedir ve Sinclair ikincisini neden 'gülünç' bulur?",
            "What are the two standard excuses for traders' failure, and why does Sinclair call the second one 'laughable'?"),
         a=("(1) Trader'lar <b>doğru tekniği</b> bilmiyor ('doğru' = uzmanın sattığı şey). (2) Planlarına sadık kalacak <b>psikolojik disiplinleri</b> yok. "
            "İkincisi gülünç, çünkü başka hiçbir alanda beceri eksikliği rutin olarak psikolojiye bağlanmaz: NBA'de olmamanın ana sebebinin disiplin ve istek eksikliği "
            "olduğunu söyleyen bir koçu dinlemezsin. <b>Psikolojik koçluk bir kazanana yardım eder ama kazanan yaratmaz.</b>",
            "(1) Traders do not know the <b>correct technique</b> ('correct' = whatever the expert is selling). (2) They lack the <b>psychological discipline</b> "
            "to stick to their plan. The second is laughable because no other field routinely blames failure to perform a skill on psychology: you would not "
            "listen to a coach who said your lack of discipline is the main reason you are not in the NBA. <b>Psychological coaching can help a winner, but it will not make a winner.</b>"),
         d={"tr": {"intu": "İrade, olmayan bir avantajı yaratmaz; sadece var olanı korur.",
                   "simple": "Önce edge, sonra disiplin.",
                   "use": "Kaybeden bir stratejiyi 'psikolojime' bağlamadan önce gerçekten pozitif beklenen değeri var mı diye sormak için.",
                   "hook": "'Disiplin smaç yaptırmaz.'"},
            "en": {"intu": "Willpower does not create an edge that is not there; it only protects one you have.",
                   "simple": "Edge first, discipline second.",
                   "use": "Before blaming a losing strategy on 'psychology', check whether it really has positive expected value.",
                   "hook": "'Discipline won't make you dunk.'"}}),
    dict(id="sot-00-005", t="atom", src="xiii",
         q=("Profesyoneller amatörlerin yapamadığını neden sürekli yapabiliyor? Türev trader'ları hangi bilgiye ihtiyaç duyar?",
            "Why can professionals consistently do what amateurs cannot? What knowledge do derivatives traders need?"),
         a=("Profesyonellerin daha fazla bilgisi, becerisi ya da psikolojik ustalığı yoktur; <b>bambaşka bir oyun oynarlar</b>. "
            "Türev trader'ı için önemli olan teknik ya da temel analiz değil, <b>piyasa yapısı ve arbitraj ilişkileri</b> bilgisidir. "
            "Sürekli kazanç <b>arbitraj</b> ve onun zayıf akrabalarından gelir: <b>quasi-arbitraj, istatistiksel arbitraj ve yapısal arbitraj</b>. "
            "Bir floor trader'a piyasa yorumu sormak Tiger Woods'tan tenis dersi almak gibidir.",
            "Professionals do not generally have more knowledge, skill or psychological mastery; they are <b>playing a totally different game</b>. "
            "For derivatives traders what matters is not technical or fundamental analysis but <b>market structure and arbitrage relationships</b>. "
            "Consistent profits come from <b>arbitrage</b> and its weaker relatives: <b>quasi-arbitrage, statistical arbitrage and structural arbitrage</b>. "
            "Asking a floor trader for his market view is like asking Tiger Woods for tennis lessons."),
         d={"tr": {"intu": "Kumarhane rulette şans tahmin etmez; masanın yapısından kazanır.",
                   "simple": "Yön tahmini değil, yapıdan ve fiyat ilişkilerinden kazanç.",
                   "real": "Banka prop masaları 2008 kargaşasında bile kârlı kaldı (kitap dönemi bilgisi).",
                   "use": "Kendi masanın hangi 'oyunu' oynadığını netleştirmek için: yön mü, yapı mı?",
                   "hook": "'Profesyonel daha iyi oynamaz, başka oyun oynar.'"},
            "en": {"intu": "A casino does not forecast roulette; it profits from the structure of the table.",
                   "simple": "Profit from structure and price relationships, not from calling direction.",
                   "real": "Bank prop desks stayed profitable even in the 2008 carnage (book-era fact).",
                   "use": "To be clear about which game your desk plays: direction or structure?",
                   "hook": "'Pros don't play better; they play a different game.'"}}),
    dict(id="sot-00-006", t="atom", src="xiii–xiv",
         q=("Sinclair başarılı trader'ın mizacını nasıl tarif eder ve meslekte kalanları ne ayırır?",
            "How does Sinclair describe a successful trader's temperament, and what distinguishes those who survive?"),
         a=("Kaybettiğini kabul etmek ilk adımdır: kaybediyorsan kaybedensin, değişmek için önce bunu kabul et. Kazananlar kasten kötü olmasa da "
            "<b>aşırı rekabetçi, takıntılı</b>, trade ederken çoğu zaman huysuzdur; doğaüstü sakinlik bir mittir. <b>Edge'ler o kadar küçüktür ki</b> her detaya takıntılı, kontrol manyağı olmak gerekir. "
            "Tanıdığı insanların %50'den fazlası hâlâ sektörde; onları ayıran özel zekâ değil, kendilerine <b>edge veren piyasa nişlerine yerleşmeleri</b>. "
            "Bu, verdikleri en önemli trading kararıdır.",
            "Accepting that you lose is the first step: if you lose money you are a loser, and to change that you must first accept it. Winners, while not deliberately unpleasant, "
            "are <b>fiercely competitive, obsessive</b> and often cranky while trading; preternatural calm is a myth. <b>Edges are so small</b> that you must obsess over every detail. "
            "Over 50% of the people he has known in the industry are still in it; what distinguishes them is not special intelligence but placing themselves in <b>market niches that give them an edge</b>. "
            "That is the most important trading decision they make."),
         d={"tr": {"intu": "Doğru nişi seçmek, o nişte ne kadar iyi oynadığından daha belirleyici.",
                   "simple": "Niş seç, detaya takıl, kaybı kabul et.",
                   "use": "Kariyer ya da masa stratejisinde ilk soruyu 'nerede edge'im var?' yapmak için.",
                   "hook": "'Zekâ değil niş.'"},
            "en": {"intu": "Choosing the right niche matters more than how well you play inside it.",
                   "simple": "Pick a niche, obsess over detail, accept losses.",
                   "use": "To make 'where is my edge?' the first question in a career or desk strategy.",
                   "hook": "'Niche, not genius.'"}}),
    dict(id="sot-00-007", t="atom", src="xiv",
         q=("Sinclair'e göre sadece para için trader olmak neden kötü bir sebep? Neden trade etmeli?",
            "According to Sinclair, why is money alone a poor reason to become a trader? Why trade, then?"),
         a=("Başarısızlık oranı devasa; 'başaranların' çoğu da büyük servet yapmaz, başka bir işte benzer geliri kazanabilirlerdi. "
            "Klasik meslekteki gibi bir kariyer basamağı yoktur: 20 yıllık avukat ortak ya da hâkim olur, trader ise başladığı işte kalır. "
            "Trade etmenin sebebi herhangi bir mesleği seçme sebebiyle aynı: <b>yaptığın şey ve olduğun kişi bu olduğu için</b>. "
            "(G. H. Hardy, <i>A Mathematician's Apology</i>: yetenek varsa onu sonuna kadar geliştirmek için neredeyse her fedakârlık göze alınmalı.)",
            "The failure rate is colossal, and many who 'succeed' do not make great fortunes; they could have earned about the same in another job. "
            "There is no standard career path: a lawyer with 20 years' experience may be a partner or a judge, while a trader stays in the same job. "
            "The reason to trade is the same as for any career: <b>because that is what you do and who you are</b>. "
            "(G. H. Hardy, <i>A Mathematician's Apology</i>: with genuine talent, be ready to make almost any sacrifice to cultivate it to the full.)"),
         d={"tr": {"intu": "Para sonuçtur, motor değil; motor işin kendisi.",
                   "simple": "Trading'i sevdiğin için yap, zengin olmak için değil.",
                   "use": "Uzun kayıp dönemlerinde devam edip etmeme kararını dürüstçe vermek için.",
                   "hook": "'Hardy kuralı: yeteneğini besle.'"},
            "en": {"intu": "Money is the result, not the engine; the engine is the work itself.",
                   "simple": "Trade because you love it, not to get rich.",
                   "use": "To decide honestly whether to keep going through long losing periods.",
                   "hook": "'Hardy's rule: feed your talent.'"}}),
    dict(id="sot-00-008", t="atom", src="xiv–xv",
         q=("Sinclair matematiğe güvenmeyen trader'lara ne cevap verir? İyi bir model ne yapar?",
            "How does Sinclair answer traders who distrust mathematics? What does a good model do?"),
         a=("Yılda bir milyon kazanan trader'ın bir milyon kaybedenden iyi olduğu bile ancak matematikle (A > B mi?) karar verilebilir; daha karmaşık durumlar "
            "<b>daha çok</b> matematik ister. İyi bir model karmaşık bir durumu sadeleştirip <b>sebep ve sonucu</b> ayırt etmeyi sağlar; "
            "'Tarım dışı istihdam beklentinin altında gelirse piyasa yükselir' de denklem yazılmamış bir modeldir. Farklı sadeleştirmeler sorun değil, öğreticidir. "
            "Model <b>doğru girdi seçimine</b> dayanmalı: beyzbol skorunu tahmin ederken takımın şehir nüfusunu eklemek modeli çürük temele oturtur.",
            "Even whether a trader who makes a million a year beats one who loses a million is decided only with mathematics (is A > B?); less clear-cut situations need "
            "<b>more</b> mathematics. A good model simplifies a complex situation so that a <b>cause and an effect</b> can be identified; 'if nonfarm payrolls come in under "
            "expectations the market will rally' is a model without an equation. Different simplifications are fine and instructive. A model must rest on the "
            "<b>appropriate selection of inputs</b>: adding each team's home-city population to a baseball score model puts it on an unstable foundation."),
         d={"tr": {"intu": "Herkes model kullanır; fark, modelini açıkça yazıp test edip etmemendir.",
                   "simple": "Model = sebep-sonuç sadeleştirmesi + doğru girdiler.",
                   "use": "Bir sinyal ya da gösterge eklerken 'bunun sonuçla mantıklı bir bağı var mı?' diye sormak için.",
                   "hook": "'Şehir nüfusu skora girmez.'"},
            "en": {"intu": "Everyone uses models; the difference is whether you write yours down and test it.",
                   "simple": "Model = cause-effect simplification + the right inputs.",
                   "use": "When adding a signal or indicator, ask whether it has a sensible link to the outcome.",
                   "hook": "'City population doesn't score runs.'"}}),
    dict(id="sot-00-009", t="atom", src="xv–xvi",
         q=("Kitap hangi matematik seviyesini varsayar ve istatistik için neden istisna yapar?",
            "What level of mathematics does the book assume, and why does it make an exception for statistics?"),
         a=("İyi bir lise matematiği: cebir, logaritma, üs alma ve temel kalkülüs. BSM'yi doğru yapmak daha ileri matematik ister; kitap bunu "
            "<b>'yanlış yaparak'</b>, yani gayri resmi bir türetmeyle aşar. İstatistikte çok daha az bilgi varsayar (dağılımlar, betimsel istatistik, çıkarım, örnekleme). "
            "Sebepler: (1) matematik/fizik kökenlilerin kalkülüsü güçlü ama istatistiği zayıf; (2) birçok başarılı trader stokastik kalkülüsü bilmez ve bu çoğu zaman sorun değil, "
            "ama <b>istatistik ve olasılığı yanlış anlamak felaket kararlara yol açar</b>.",
            "Good high-school mathematics: algebra, logarithms, exponentiation and basic calculus. Doing BSM properly needs more; the book avoids this by "
            "<b>'doing it improperly'</b>, with an informal derivation. For statistics it assumes far less (distributions, descriptive statistics, inference, sampling). "
            "Reasons: (1) people from maths/physics find calculus easy but are weak in statistics; (2) many successful traders do not know stochastic calculus and that is usually fine, "
            "but <b>misunderstanding statistics and probability leads to disastrous decisions</b>."),
         d={"tr": {"intu": "Kalkülüs fiyatlamayı anlatır, istatistik hayatta kalmayı.",
                   "simple": "Türetmeyi takip edebil, istatistiği iyi bil.",
                   "use": "Öğrenme zamanını dağıtırken istatistiğe öncelik vermek için.",
                   "hook": "'Stokastik kalkülüs bilmeden yaşanır, istatistik bilmeden batılır.'"},
            "en": {"intu": "Calculus explains pricing; statistics explains survival.",
                   "simple": "Follow the derivation, know statistics well.",
                   "use": "To prioritize statistics when allocating study time.",
                   "hook": "'You can live without stochastic calculus; you go broke without statistics.'"}}),
    dict(id="sot-00-010", t="atom", src="xvi–xviii",
         q=("Kitap hangi üç kısma ayrılır ve bölümler bu kısımlara nasıl dağılır?",
            "Into which three parts is the book divided, and how do the chapters map onto them?"),
         a=("(1) <b>Giriş</b>: tarih (Bl. 1) ve opsiyonlar/piyasalar (Bl. 2; sıkıcı ama kitabın belki en önemli bölümü). "
            "(2) <b>Fiyatlama</b>: arbitraj sınırları (Bl. 3), binom ve BSM (Bl. 4), BSM çözümü ve greek'ler (Bl. 5). "
            "(3) <b>Trading</b> (en büyük kısım): stratejiler (Bl. 6), volatilite tahmini (Bl. 7), implied volatilite (Bl. 8), trading ve hedge ilkeleri, beklenen değer, trade büyüklüğü (Bl. 9), "
            "market making (Bl. 10), volatilite trading'i (Bl. 11), vade trading'i (Bl. 12), risk yönetimi (Bl. 13). Ekler: dağılımlar, korelasyon.",
            "(1) <b>Introduction</b>: history (Ch. 1) and options/markets (Ch. 2; boring but probably the most important chapter). "
            "(2) <b>Pricing</b>: arbitrage bounds (Ch. 3), binomial and BSM (Ch. 4), BSM solution and greeks (Ch. 5). "
            "(3) <b>Trading</b> (the largest part): strategies (Ch. 6), volatility estimation (Ch. 7), implied volatility (Ch. 8), trading and hedging principles, expected value, sizing (Ch. 9), "
            "market making (Ch. 10), volatility trading (Ch. 11), expiration trading (Ch. 12), risk management (Ch. 13). Appendices: distributions, correlation."),
         d={"tr": {"intu": "Ne olduğu → nasıl fiyatlandığı → nasıl trade edildiği.",
                   "simple": "Tanı, fiyatla, trade et.",
                   "use": "Bir konuda takılınca hangi bölüme döneceğini bilmek için.",
                   "hook": "'Tanı–Fiyatla–Trade et.'"},
            "en": {"intu": "What it is → how it is priced → how it is traded.",
                   "simple": "Know it, price it, trade it.",
                   "use": "To know which chapter to go back to when stuck on a topic.",
                   "hook": "'Know–Price–Trade.'"}}),
    dict(id="sot-00-011", t="zorlayici", src="xvii–xviii",
         q=("Sinclair'e göre greek'ler neden BSM'den daha temeldir ve risk yönetiminde hangi 'tutarsızlık'la yaşamak gerekir?",
            "According to Sinclair, why are the greeks more fundamental than BSM, and which 'inconsistency' must a trader live with in risk management?"),
         a=("Greek'lerin formülleri BSM'ye bağlı ama davranışları değil: opsiyonlar bu bağımlılıklara <b>hangi model kullanılırsa kullanılsın</b> sahiptir. "
            "Amaç opsiyon fiyatlama modellerini değil, <b>opsiyonları</b> tanımak. Risk yönetiminde: trade öncesi olayların <b>olasılığını</b> tahmin etmeye çok zaman harcarız, "
            "ama aynı zamanda ne kadar olasılık dışı olursa olsun <b>hiçbir dünya durumunda</b> trade'in bizi batıramayacağından emin olmalıyız; burada olasılıktan çok <b>sonuç</b> düşünülür.",
            "The greeks' formulas are tied to BSM but their behavior is not: options have these dependencies <b>irrespective of the pricing model</b>. "
            "The aim is to know <b>options</b>, not option pricing models. In risk management: we spend much time estimating the <b>probability</b> of events before a trade, "
            "but we must also make sure that in <b>no state of the world</b>, however unlikely, can the trade make us go broke; here we think about <b>consequences</b> rather than probability."),
         d={"tr": {"intu": "Trade seçerken olasılıkçı ol, boyut seçerken felaketçi ol.",
                   "simple": "Beklenen değer trade'i seçer, en kötü senaryo boyutu sınırlar.",
                   "use": "Pozisyon limitlerini 'olası' değil 'mümkün' senaryolara göre koymak için.",
                   "hook": "'Olasılıkla gir, sonuçla sınırla.'"},
            "en": {"intu": "Be probabilistic when choosing a trade and catastrophic when choosing its size.",
                   "simple": "Expected value picks the trade; the worst case caps the size.",
                   "use": "To set position limits by what is possible, not by what is likely.",
                   "hook": "'Enter on probability, cap on consequence.'"}}),
]
