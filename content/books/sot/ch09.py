CHAPTER = {"no": 9, "pages": "153–164",
           "title": {"tr": "Trading ve hedge'in genel ilkeleri: edge, hedge, büyüklük", "en": "General principles of trading and hedging: edge, hedging, sizing"}}

def C(id, t, src, q, a, d, ex=None, img=None):
    out = dict(id=id, t=t, src=src, q=q, a=a, d=d)
    if ex: out["ex"] = ex
    if img: out["img"] = img
    return out

def dd(tr, en):
    return {"tr": tr, "en": en}

DIAGRAMS = {
    "ruin": ("payoff", {"title": "All-in betting, p = 0.55: P(bankrupt) = 1 − p^N", "xlabel": "Number of trials N", "ylabel": "P(bankrupt)", "ticks": True, "hline0": False,
        "lines": [([1, 2, 3, 4, 5, 6, 8, 10, 12, 14, 16], [0.45, 0.6975, 0.8336, 0.9085, 0.9497, 0.9723, 0.9916, 0.9975, 0.9992, 0.9998, 0.9999], "P(bankrupt)")]}),
    "kelly": ("payoff", {"title": "Growth per bet g(f), p = 0.55, W = L = 1", "xlabel": "Fraction bet f", "ylabel": "log growth", "ticks": True,
        "lines": [([0, 0.025, 0.05, 0.075, 0.1, 0.125, 0.15, 0.175, 0.2, 0.225], [0, 0.00219, 0.00375, 0.00469, 0.00501, 0.00469, 0.00374, 0.00213, -0.00014, -0.00308], "E[log growth]")],
        "marks": [(0.1, "Kelly f* = 0.1"), (0.2, "2 f*")]}),
}

CARDS = [
    C("sot-09-001", "atom", "153–154",
      ("Sinclair'e göre iyi opsiyon trader'ı olmanın ön koşulu nedir? Bölüm sezgisel trader'lara nasıl bakar?",
       "According to Sinclair, what is the prerequisite for being a good option trader? How does the chapter view intuitive traders?"),
      ("İyi opsiyon trader'ı olmak için önce <b>iyi trader</b> olmak gerekir: ucuza alıp pahalıya satabileceğin durumlara kendini koymalısın. İyi trading pratiği konusunda uzlaşı yok (başarılı trading anomalileri yok eder), ama tüm başarılı trade'lerin temel özellikleri söylenebilir; tamamen yeni bir şey aramaktan başkalarının başarılı bulduğu yöntemi geliştirmek daha iyi. "
       "Bölüm doğuştan gelen trading becerisini (Sinclair var olduğuna inanır) tamamlamak için: iyi trader'lar desenleri ve fiyatları istatistiğin hâlâ zorlandığı şekilde okur, hangi değişkenlerin şu an önemli olduğunu sezer. Bazı sezgisel trader'lar durumu çok kapsamlı analiz eder; öznel olması veriyi hızla birleştirip bağlama koymanın en iyi ya da tek yolu olduğu için. Bu beceriye sahip olduğunu düşünen, gerçekten sahip olandan çok daha fazla.",
       "To be a good option trader you must first be a <b>good trader</b>: put yourself where you can buy low and sell high. There's no consensus on good trading practice (successful trading destroys the anomalies), but the essential features of all successful trades can be stated; improving a method others found successful beats searching for something completely new. "
       "The chapter complements innate trading skill (which Sinclair believes exists): good traders read patterns and prices in ways statistics still finds hard and sense which variables matter now. Some intuitive traders analyze situations very thoroughly; it's subjective because that's the best or only way to amalgamate data quickly and in context. Many more traders think they have this skill than actually do."),
      dd({"intu": "Opsiyon bilgisi bir araç; trading becerisi o aracı kullanan el.", "simple": "Önce trader, sonra opsiyon trader'ı.",
          "use": "Opsiyonun karmaşıklığında temel 'ucuz al, pahalı sat' ilkesini kaybetmemek için.", "hook": "'İyi opsiyoncu önce iyi trader'dır.'"},
         {"intu": "Option knowledge is a tool; trading skill is the hand that wields it.", "simple": "Trader first, option trader second.",
          "use": "Not to lose the basic 'buy low, sell high' amid option complexity.", "hook": "'A good option trader is first a good trader.'"})),
    C("sot-09-002", "zorlayici", "154",
      ("Edge nedir? Bir şeyin edge kaynağı olması için hangi iki koşul gerekir? Sinclair neden kârlı trade 'tarifi' veremez?",
       "What is edge? What two conditions make something a source of edge? Why can't Sinclair give a recipe for profitable trades?"),
      ("Edge: trade'lerine <b>pozitif beklenen değer</b> veren şey. Kabaca, edge kaynağı (1) <b>doğru</b> ve (2) <b>yaygın bilinmeyen</b> olmalı; ikinci şart sık unutulur: sadece başkalarının bildiğini biliyorsan değersiz, zaten fiyatta. Bu yüzden tarif verilemez: tarifin yayımlanması ondan çıkan trade'leri neredeyse anında işe yaramaz kılar.",
       "Edge: something that gives your trades <b>positive expected value</b>. Loosely, a source of edge must be (1) <b>correct</b> and (2) <b>not widely known</b>; the second part is often forgotten: if you know only what others know, it's worthless, already priced in. That's why no recipe can be given: publishing it would make the resulting trades almost immediately useless."),
      dd({"intu": "Herkesin bildiği gerçek, fiyatın içindedir; edge, fiyatın henüz içermediği doğrudur.", "simple": "Edge = doğru + az bilinen.",
          "use": "Bir trade fikrini 'bunu başkası neden bilmiyor ya da yapamıyor?' sorusuyla test etmek için.", "hook": "'Doğru ama gizli.'"},
         {"intu": "A truth everyone knows is in the price; edge is a truth the price doesn't yet contain.", "simple": "Edge = correct + not widely known.",
          "use": "To test a trade idea with 'why doesn't anyone else know or do this?'.", "hook": "'Correct, but not common.'"})),
    C("sot-09-003", "zorlayici", "154–155",
      ("'Kaybettiğinden sık kazanman yeter', 'opsiyonların %90'ı OTM biter, alma' (Jim Rogers) ve 'kârını koştur, zararını kes' sözleri neden yanlış?",
       "Why are 'you only have to win more often than you lose', 'most options expire OTM, don't buy them' (Jim Rogers) and 'let profits run, cut losses short' wrong?"),
      ("Pozitif beklenen değer aramak sadece kazanacağını beklediğin trade'leri yapmak değil. Kazanma yüzdesi bir trader'ın başarılı olup olmadığını (olacağını hiç değil) söylemeye yetmez. "
       "Jim Rogers (Market Wizards): opsiyon almak yoksulluğa hızlı yol; bir SEC çalışmasına göre opsiyonların %90'ı zararla biter, yani short pozisyonların %90'ı kazanır. Sinclair: %90 doğru olabilir ama <b>ilgisiz</b>; önemli olan kârlılık: kazanan %10 o kadar çok kazanmış olabilir ki kaybeden %90'ın kaybından fazla para kazandırır. "
       "'Kârını koştur, zararını kes' de kazananlar büyükse her şeyin iyi olacağını varsayar; kayıpların sayısı kazananlardan yeterince fazlaysa doğru değil. Önemli ölçü <b>beklenen değer</b>.",
       "Seeking positive expected value isn't the same as only making trades you expect to win. Win rate alone can't tell whether a trader has been, let alone will be, successful. "
       "Jim Rogers (Market Wizards): buying options is a fast way to the poorhouse; an SEC study found 90% of options expire as losses, so 90% of short positions make money. Sinclair: the 90% may be true but is <b>irrelevant</b>; profitability matters: the winning 10% may have won more than the losing 90% lost. "
       "'Let profits run, cut losses short' also assumes all is well if winners are bigger; not if losses sufficiently outnumber winners. The key metric is <b>expected value</b>."),
      dd({"intu": "Ne sıklıkla değil, ne kadarla kazandığın önemli: olasılık × büyüklük.", "simple": "Kazanma oranı ≠ kârlılık.",
          "use": "Bir stratejiyi değerlendirirken isabet oranı yerine beklenen değere bakmak için.", "hook": "'%90 kayıp, yine de kâr mümkün.'"},
         {"intu": "It's not how often but how much you win: probability × size.", "simple": "Win rate ≠ profitability.",
          "use": "To judge a strategy by expected value, not hit rate.", "hook": "'90% losers, still possibly profitable.'"})),
    C("sot-09-004", "formul", "155",
      ("Beklenen değer nedir? İki sonuçlu trade için formülü yaz. Yazı-tura: kazanırsan 1,10$, kaybedersen 1,00$. Beklenen değer nedir ve ne anlama gelir?",
       "What is expected value? Write it for a two-outcome trade. Coin toss: win $1.10, lose $1.00. What is the expected value and what does it mean?"),
      ("Tüm olası sonuçlar üzerinden olasılık ağırlıklı ödemelerin toplamı: \\[EV = \\Pr(\\text{kazanç}) \\times \\text{ödeme(kazanç)} + \\Pr(\\text{kayıp}) \\times \\text{ödeme(kayıp)}\\] "
       "\\(0{,}5 \\times 1{,}1 - 0{,}5 \\times 1 = 0{,}05\\): ortalamada oyun başına 5 cent; sıfırdan büyük → iyi trade. Ama hiçbir oyunda 5 cent kazanmazsın: ya 1,10 kazanır ya 1 kaybedersin; EV bir <b>ortalama</b>.",
       "The probability-weighted sum of payoffs over all outcomes: \\[EV = \\Pr(\\text{win}) \\times \\text{payoff(win)} + \\Pr(\\text{loss}) \\times \\text{payoff(loss)}\\] "
       "\\(0.5 \\times 1.1 - 0.5 \\times 1 = 0.05\\): 5 cents per play on average; above zero → a good trade. But you never win 5 cents in a single play: you win $1.10 or lose $1; EV is an <b>average</b>."),
      dd({"intu": "Beklenen değer tek seferde değil, çok tekrarda ortaya çıkar.", "simple": "EV = Σ olasılık × ödeme.",
          "sym": [["\\Pr", "olasılık"], ["EV", "beklenen değer"]],
          "use": "Her trade kararının temel ölçütü.", "hook": "'1,10'a 1: oyun başı 5 cent.'"},
         {"intu": "Expected value shows up over many repetitions, not in one play.", "simple": "EV = Σ probability × payoff.",
          "sym": [["\\Pr", "probability"], ["EV", "expected value"]],
          "use": "The core criterion for every trade decision.", "hook": "'1.10 vs 1: 5 cents a play.'"})),
    C("sot-09-005", "zorlayici", "155",
      ("Sinclair'e göre iyi trading'in özü nedir ve haber, makro, teknik analiz, psikoloji gibi şeyler nerede durur? Volatilitenin artacağını düşünen trader opsiyon satmalı mı?",
       "According to Sinclair, what is the essence of good trading, and where do news, macro, technical analysis and psychology fit? Should a trader who thinks vol will rise ever sell options?"),
      ("Öz: <b>pozitif beklentili trade'leri bulmak, yapmak ve yönetmek</b>. Diğer her şey (haber, iş koşulları, makro, teknik analiz, psikoloji) bu kavrama tabi olmalı; iyi trade = pozitif beklenen değerli trade. İyi trader fiyat yeterince iyiyse <b>her trade'i yapmaya</b> hazır olmalı: volatilitenin artacağını düşünse bile yeterli edge alırsa opsiyon satmalı. Trade'lerin pozitif beklentiliyse başarırsın, değilse başaramazsın.",
       "The essence: <b>finding, making and managing trades with positive expectancy</b>. Everything else (news, business conditions, macro, technical analysis, psychology) must be subservient to it; a good trade = a positive-EV trade. A good trader should be prepared to put on <b>any trade if the price is good enough</b>: even expecting vol to rise, sell options if the edge is big enough. If your trades have positive expectancy you'll succeed; if not, you won't."),
      dd({"intu": "Görüş bir fiyat seviyesidir; fiyat görüşünü yeterince aşarsa ters yönde işlem yapılır.", "simple": "Her şeyin fiyatı var; EV her şeyin üstünde.",
          "use": "'Görüşüme ters' diye kârlı bir kotasyonu reddetmemek için.", "hook": "'Her trade'in bir fiyatı var.'"},
         {"intu": "A view is a price level; if price exceeds it enough, you trade the other way.", "simple": "Everything has a price; EV rules everything.",
          "use": "Not to reject a profitable quote because it's 'against my view'.", "hook": "'Every trade has a price.'"})),
    C("sot-09-006", "atom", "155–156",
      ("Bir trade'in neden pozitif beklentili olduğunu bilmek neden şart? Backtest neden yetmez? Market making örneğinde edge nereden gelir ve SPY tick değişikliği ne anlama geldi?",
       "Why must you know why a trade has positive expectancy? Why isn't a backtest enough? Where does market making's edge come from, and what did the SPY tick change mean?"),
      ("Backtest geçmişte işe yaradığını gösterir, ama sonsuz sayıda fikir-parametre-ürün kombinasyonu var; bazıları elbette geçmişte başarılı olmuştur. Gelecekte neden işe yarayacağını bilmek <b>güven</b> verir ve <b>ne zaman bırakacağını</b> söyler: neden işe yaradığını bilmeden bozulmuş bir trade'i geçici kötü seriden ayırmak çok zor ve pahalı (her trade kötü dönemlerden geçer). "
       "Market making'i backtest etmek çok zor (her trade'in cazibesi pozisyona bağlı; alışta almak istemen alabileceğin anlamına gelmez), ama kâr etmesinin net teorik sebebi var: likit opsiyonun orta fiyatı 10, alış 9 ise alıştan almak piyasanın değer bildiğinin altından almaktır; her trade'in net tanımlı değeri orta fiyat. "
       "SPY opsiyonlarının minimum tick'i 0,05$'dan 0,01$'a inince bu market maker'lar için temel edge kaynağının <b>değiştiğinin, belki yok olduğunun</b> net işaretiydi. Çoğu durum bu kadar net değil: güven backtest, trade'in sebebi ve gerçekleşen kârların birleşimiyle kazanılır.",
       "A backtest shows something worked, but with infinite combinations of ideas, parameters and products some will have worked by chance. Knowing why it will work gives <b>confidence</b> and tells you <b>when to stop</b>: without knowing why it worked, telling a broken trade from a bad run is hard and expensive (all trades have bad stretches). "
       "Market making is very hard to backtest (each trade's appeal depends on position; wanting to buy at the bid doesn't mean you can), but has a clear theoretical reason to work: if a liquid option's mid is 10 and the bid 9, buying at the bid is buying below the market's value; every trade has a clearly identifiable value, the mid. "
       "When SPY options' minimum tick fell from $0.05 to $0.01, it was a clear sign that market makers' fundamental edge had <b>changed, possibly disappeared</b>. Most situations aren't so clear: confidence comes from combining backtesting, the reason for the trade and realized profits."),
      dd({"intu": "Sebebi bilinen edge'in bittiğini de bilirsin; sebebi bilinmeyenin bittiğini ancak para kaybederek öğrenirsin.", "simple": "Backtest + mantıklı sebep + gerçekleşen sonuçlar.",
          "use": "Bir stratejiyi kapatma kriterini önceden 'edge'in sebebi ortadan kalkarsa' diye tanımlamak için.", "hook": "'Neden'i bil ki 'ne zaman dur'u bil.'"},
         {"intu": "If you know why an edge exists, you'll know when it ends; otherwise you learn it by losing money.", "simple": "Backtest + a sensible reason + realized results.",
          "use": "To define a strategy's kill criterion upfront as 'if the reason for the edge disappears'.", "hook": "'Know why, to know when to stop.'"})),
    C("sot-09-007", "atom", "156–158",
      ("Hedge nedir? İdeal olarak hangi riskler hedge edilir ve pratikte neden mümkün olmaz? Hedge'i her zaman düşünmen gereken dört durum nedir?",
       "What is a hedge? Ideally which risks are hedged, and why is that rarely possible? What are the four situations where you should always consider hedging?"),
      ("Mevcut bir pozisyonu bir şekilde dengelemek için girilen trade (ör. implied vol'ü ucuz diye 100 call al, sentetik long dayanak olur; yön riskini azaltmak için dayanak açığa sat). İdeal: <b>açıkça istediğin riskler dışında</b> her şeyi hedge et. Pratikte: arbitraj sayılanların çoğunda bile sözleşme şartlarında küçük farklar var; hedge aracı olsa bile faydasını yeni bir aracın işlem ve yönetim maliyetiyle tartmak gerekir. "
       "Dört durum: (1) Birden çok risk kaynağı olan bir trade'de sadece birinde pozitif beklenti varsa (vol riskini izole etmek için opsiyonu yön hedge'i). (2) Pozisyon <b>çok büyüdüyse</b> (başka yerdeki kayıplar ya da beklenmedik iyi performans yüzünden; hedeflenen risk payını ciddi aşınca yeniden dengele). "
       "(3) Hedge <b>bedavaysa</b>: piyasa kargaşasında uzak OTM put/call spread'leri sıfır maliyetle ya da kredili alınabilmiş; düşük olasılık ama bedava piyango bileti (eskisinden seyrek, pit ürünlerinde hâlâ). (4) Hedge <b>orijinal planın parçasıysa</b>: 1997'de bir müşteri Londra saatiyle 11 civarı yüzlük paketlerle binlerce 20 delta DAX put alıyordu; desen fark edilince her sabah birkaç saat alıştan put toplanıp hedge'in sonra geleceği biliniyordu.",
       "A trade entered to offset an existing position (e.g. buy the 100 call because implied is cheap, which makes you synthetically long; short some underlying to cut directional exposure). Ideally hedge <b>everything except the risks you explicitly want</b>. In practice even most 'arbitrages' have minor contract differences, and when a hedge exists its benefit must be weighed against executing and managing another instrument. "
       "Four situations: (1) A trade with several risk sources and positive expectation in only one (delta-hedging an option to isolate vol). (2) Exposure has <b>grown too big</b> (losses elsewhere or unexpectedly good performance; rebalance when it well exceeds its intended risk share). "
       "(3) The hedge is <b>free</b>: in turmoil, far-OTM put/call spreads sometimes cost zero or a credit; low probability but free lottery tickets (rarer now, still in pit products). (4) The hedge was <b>part of the plan</b>: in 1997 a customer bought thousands of 20-delta DAX puts in clips of 100 around 11 a.m. London; once noticed, market makers spent the morning buying puts on the bid, knowing the hedge would come."),
      dd({"intu": "Hedge, istemediğin riski satmak; istediğin risk yalnız kalsın diye.", "simple": "Çoklu risk, aşırı büyüme, bedava hedge, planlı hedge.",
          "use": "Bir pozisyonun hangi riskinin 'istenen', hangisinin 'istenmeyen' olduğunu açıkça yazmak için.", "hook": "'İstediğin riski tut, gerisini sat.'"},
         {"intu": "A hedge sells the risk you don't want so the risk you do want stands alone.", "simple": "Multiple risks, oversizing, free hedges, planned hedges.",
          "use": "To write down explicitly which risks of a position are wanted and which aren't.", "hook": "'Keep the risk you want, sell the rest.'"})),
    C("sot-09-008", "zorlayici", "157–158",
      ("Hedge kararlarında kişisel tercih neden önemlidir? 'Kötü pozisyon' ve 'aşırı karmaşıklaştırma' tuzakları nedir? Her trade için neyin net olması gerekir?",
       "Why do personal preferences matter in hedging decisions? What are the 'bad position' and 'overcomplication' traps? What must be clear for every trade?"),
      ("Tüm hedge kararları risk-getiri takası; risk girince kişisel tercih önem kazanır: bir trader'ın istemediği risk diğerinin istediği olabilir. Market maker için <b>envanter</b> para ödeyip kurtulacağı bir risk, pozisyon trader'ı için para kazanmanın şartı. "
       "Bazen sadece kötü bir pozisyonun vardır; bunu fark edip ne zaman baştan başlayacağını bilmek trading sanatının parçası (bazı trading türlerinde pozisyon yönetimi sadece kâr alma ve stop'tan ibaret). Opsiyonlar birden çok risk sunar ve esneklikleri (ör. dayanak yavaş yükselecek, implied ve gerçekleşen vol düşecek, faiz sabit, özel temettü açıklanacak görüşü) kişiyi aşırı karmaşık durumlara sokabilir; işleri mümkün olduğunca <b>basit</b> tut. "
       "Görüşün ne olursa olsun: <b>neyi başarmaya çalıştığın, ne zaman yanıldığını kabul edeceğin ve koşullar değiştikçe pozisyonu nasıl ayarlayacağın</b> kesinlikle net olmalı; öngörülemeyen öngörülemez ama bir miktar olasılık planlaması her zaman mümkün ve yapıldıkça etkinleşir.",
       "All hedging decisions are risk-reward trade-offs; once risk enters, personal preferences matter: one trader's unwanted risk is another's welcome one. For a market maker <b>inventory</b> is a risk he pays to remove; for a position trader it's needed to make money. "
       "Sometimes you just have a bad position; recognizing it and knowing when to start again is part of the art (in some trading, position management is only taking profits and stopping out). Options present multiple risks, and their flexibility (e.g. a view that the underlying rallies slowly, implied and realized vol fall, rates stay stable and a special dividend is declared) can lead to overly complex situations; keep things as <b>simple</b> as possible. "
       "Whatever your views: be absolutely clear <b>what you're trying to achieve, when you'll admit you're wrong, and how you'll adjust as circumstances change</b>; the unforeseen can't be predicted, but some contingency planning is always possible and gets better the more it's done."),
      dd({"intu": "Opsiyon her görüşe bir yapı sunar; her görüşü yapıya dökmek riski görünmez kılar.", "simple": "Amaç – yanılma kriteri – ayarlama planı; basit tut.",
          "use": "Her pozisyon için tek sayfalık 'trade planı' (amaç, stop koşulu, ayarlama) yazmak için.", "hook": "'Amaç, yanılma, ayar: üçünü yaz.'"},
         {"intu": "Options offer a structure for every view; encoding every view makes risk invisible.", "simple": "Goal – wrong-criterion – adjustment plan; keep it simple.",
          "use": "To write a one-page trade plan (goal, stop condition, adjustment) for each position.", "hook": "'Goal, wrong, adjust: write all three.'"})),
    C("sot-09-009", "atom", "158",
      ("K/Z volatilitesi neden kötüdür? 'Kumarbazın iflası' (Gambler's Ruin) nedir?",
       "Why is P/L volatility bad? What is 'Gambler's Ruin'?"),
      ("(1) Yüksek volatilite sonuçlara daha çok rastlantı katar → gerçek edge'ini bilmek zorlaşır. (2) Daha büyük <b>drawdown</b>'lara yol açar → güvenle kullanılabilecek kaldıraca sınır koyar. Pozitif beklenen getirinin sonunda volatiliteyi ezeceği düşünülebilir, ama tam tersi doğru: volatilite tehlikeli; etkisi doğru hesaba katılmazsa uzun vadeli beklenti ne olursa olsun <b>tüm sermayeyi kaybedersin</b> → Gambler's Ruin.",
       "(1) High volatility adds randomness to results → harder to know your real edge. (2) It causes larger <b>drawdowns</b> → limiting the leverage you can safely use. One might think positive expected return eventually overwhelms volatility, but the opposite is true: volatility is dangerous; ignore it and you'll <b>lose your whole bankroll</b> regardless of long-term expectation → Gambler's Ruin."),
      dd({"intu": "Ortalamada kazanmak için önce hayatta kalmak gerekir.", "simple": "Edge + aşırı oynaklık = iflas.",
          "use": "Pozitif beklentili bir stratejide bile kaldıraç ve pozisyon büyüklüğünü sınırlamak için.", "hook": "'Ölü trader ortalamayı göremez.'"},
         {"intu": "To win on average you must first survive.", "simple": "Edge + excessive volatility = ruin.",
          "use": "To cap leverage and position size even in a positive-EV strategy.", "hook": "'A dead trader never sees the average.'"})),
    C("sot-09-010", "formul", "158–159 (Şekil 9.1)",
      ("Kazanma olasılığı p = 0,55 olan ±1$'lık oyunda beklenen değer nedir? Her seferinde tüm sermayeyi oynarsan N denemede iflas olasılığı nedir?",
       "In a ±$1 game with win probability p = 0.55, what is the expected value? If you bet your whole bankroll each time, what is the probability of bankruptcy in N trials?"),
      ("\\(EV = p \\times 1 - (1 - p) \\times 1 = 0{,}10\\$\\): her dolar için 10 cent. Tüm sermayeyle oynarsan tek kayıpta batarsın: \\[P(\\text{iflas}) = 1 - p^N\\] "
       "Pozitif beklenen değere rağmen herhangi bir oyunu kaybedebildiğin için sonunda kaybedersin: <b>volatilite edge'i yendi</b>. Çok küçük oynarsan da hiç para kazanmazsın → en iyi oran arada bir yerde.",
       "\\(EV = p \\times 1 - (1 - p) \\times 1 = \\$0.10\\): 10 cents per dollar. Betting everything, one loss ruins you: \\[P(\\text{bankrupt}) = 1 - p^N\\] "
       "Despite positive EV, since you can lose any single game, you eventually lose: <b>volatility beat the edge</b>. Bet very small and you make nothing → the best fraction lies in between."),
      dd({"intu": "Hepsini her seferinde ortaya koymak, tek bir kötü yazıyla oyunu bitirmek demek.", "simple": "1 − p^N → N büyüdükçe 1'e gider.",
          "steps": ["N = 1: 0,45.", "N = 5: \\(1 - 0{,}55^5 = 0{,}95\\).", "N = 10: 0,9975.", "Sonuç: kesin iflas."],
          "use": "'Bu trade kesin kazandırır, hepsini koyayım' tuzağına karşı.", "hook": "'%55 şans, %100 iflas.'"},
         {"intu": "Going all-in every time means one bad toss ends the game.", "simple": "1 − p^N → tends to 1 as N grows.",
          "steps": ["N = 1: 0.45.", "N = 5: \\(1 - 0.55^5 = 0.95\\).", "N = 10: 0.9975.", "Result: certain ruin."],
          "use": "Against the 'this trade is a sure thing, go all in' trap.", "hook": "'55% chance, 100% ruin.'"}), img="ruin"),
    C("sot-09-011", "zorlayici", "159–160",
      ("Sermayenin f oranıyla oynanınca beklenen değer nedir? Beklenen değer neden servetin beklenen büyümesiyle aynı şey değildir? 0,10$ beklenen değerli iki oyun örneği neyi gösterir?",
       "Betting a fraction f, what is the expected value? Why is expected value not the same as the expected growth of wealth? What do the two games with $0.10 EV show?"),
      ("Kazançta sermaye %W artar, kayıpta %L azalır: \\(EV = fpW - f(1 - p)L\\): f ile artar, yani ne kadar çok oynarsan EV o kadar yüksek; ama riski hesaba katmaz. EV tek bir bahsin cazibesi için iyi ölçü, servetin nasıl büyüyeceğini söylemez; asıl ilgilendiğimiz <b>sermayenin büyümesi</b>. "
       "EV sonuçların göreli olasılığını yok sayar: (a) %55 1$ kazan / %45 1$ kaybet: EV 10 cent. (b) %0,00000011 ihtimalle 999.999.999$ kazan / %99,99999989 ihtimalle 1$ kaybet: EV yine 10 cent. Kimse ikisine kayıtsız değil: ikincisinde beklenen sonuç her oyunda sermayenin 1$ küçülmesi; 100$'la 100 kez oynarsan EV 10$ olsa da muhtemelen batarsın.",
       "You gain W% on a win and lose L% on a loss: \\(EV = fpW - f(1 - p)L\\): rising with f, so the more you bet the higher the EV; but it ignores risk. EV is good for judging a single bet, not for how wealth grows; what we care about is <b>bankroll growth</b>. "
       "EV ignores the relative likelihood of outcomes: (a) 55% win $1 / 45% lose $1: EV 10 cents. (b) 0.00000011% win $999,999,999 / 99.99999989% lose $1: EV also 10 cents. Nobody is indifferent: in (b) the expected outcome is to lose $1 each play; with $100 played 100 times you'd likely be broke despite an EV of $10."),
      dd({"intu": "Ortalama ile tipik sonuç farklı olabilir; servet tipik sonuca göre yaşar.", "simple": "EV tek bahis için; büyüme tekrarlı bahis için.",
          "use": "Piyango benzeri (nadir dev kazançlı) stratejilerin cazip EV'sine aldanmamak için.", "hook": "'Aynı EV, bambaşka hayat.'"},
         {"intu": "The average and the typical outcome can differ; wealth lives by the typical outcome.", "simple": "EV for one bet; growth for repeated bets.",
          "use": "Not to be seduced by lottery-like strategies' attractive EV.", "hook": "'Same EV, totally different life.'"})),
    C("sot-09-012", "atom", "160–161",
      ("St. Petersburg paradoksu nedir? Beklenen değeri neden sonsuzdur ve bu neden beklenen değer ilkesine meydan okur?",
       "What is the St. Petersburg paradox? Why is its expected value infinite, and why does that challenge the expected-value principle?"),
      ("Adil bir para tura gelene kadar atılır; N. atışta gelirse \\(2^N\\)$ kazanırsın. \\[E[B] = \\tfrac12 \\cdot 2 + \\tfrac14 \\cdot 4 + \\tfrac18 \\cdot 8 + \\cdots = 1 + 1 + 1 + \\cdots = \\infty\\] "
       "Ama gerçekte kimse yaklaşık yarı zamanda 2$ ödeyen bir oyun için sonsuz para ödemez; değerin çoğu son derece olasılık dışı, devasa ödemeli senaryolardan gelir. Paradoks, insanların riskli önerileri beklenen değerle değerlendirdiği fikrine meydan okur. Sinclair bunun yerine tekrarlı oyunda <b>sermaye büyümesini</b> esas alır (Bernoulli'nin fayda çözümüne denk; büyümeyi maksimize eden fayda fonksiyonunu seçmek) → Kelly kriteri.",
       "A fair coin is tossed until heads; heads on toss N pays \\(2^N\\) dollars. \\[E[B] = \\tfrac12 \\cdot 2 + \\tfrac14 \\cdot 4 + \\tfrac18 \\cdot 8 + \\cdots = 1 + 1 + 1 + \\cdots = \\infty\\] "
       "Yet no one would pay an infinite amount for a game paying $2 about half the time; most of the value comes from exceedingly unlikely, enormous payoffs. The paradox challenges the idea that people evaluate risky propositions by expected value. Sinclair instead considers <b>bankroll growth</b> over repeated play (equivalent to Bernoulli's utility solution with a growth-maximizing utility) → the Kelly criterion."),
      ex=("Kitap Daniel Bernoulli'yi Nicolaus'un 'kardeşi' diye anar; Stanford Encyclopedia of Philosophy'ye göre Daniel, problemi 1713'te Montmort'a yazan <b>kuzeni</b> Nicolaus I'den öğrendi; Daniel'in makalesi 1738, Cramér'in benzer fikri 1728 (plato.stanford.edu/entries/paradox-stpetersburg).",
          "The book calls Daniel Bernoulli Nicolaus's 'brother'; per the Stanford Encyclopedia of Philosophy, Daniel learned of the problem from his <b>cousin</b> Nicolaus I, who posed it to Montmort in 1713; Daniel's paper is from 1738, Cramér's similar idea from 1728 (plato.stanford.edu/entries/paradox-stpetersburg)."),
      d=dd({"intu": "Sonsuz beklenen değer, neredeyse hiç gerçekleşmeyecek kuyruklardan gelir; serveti büyüten kuyruk değil tipik yol.", "simple": "E = ∞ ama kimse çok ödemez.",
            "use": "Uç kuyruk ödemeli ürünlerin (çok OTM opsiyon) beklenen değer cazibesini sorgulamak için.", "hook": "'Sonsuz değer, birkaç dolar fiyat.'"},
           {"intu": "Infinite expected value comes from tails that almost never happen; wealth grows on the typical path, not the tail.", "simple": "E = ∞, yet nobody pays much.",
            "use": "To question the EV appeal of extreme-tail payoffs (far-OTM options).", "hook": "'Infinite value, a few dollars' price.'"})),
    C("sot-09-013", "formul", "161–162 (Şekil 9.2)",
      ("Kelly kriterini türet: kazançta %W, kayıpta %L, kazanma olasılığı p. İşlem başına büyüme faktörü nedir ve onu maksimize eden f nedir? Kelly'nin üstünde oynamak ne yapar?",
       "Derive the Kelly criterion: win W%, lose L%, win probability p. What is the per-trade growth factor and which f maximizes it? What does betting above Kelly do?"),
      ("Kazançta sermaye \\(B_0(1 + fW)\\), kayıpta \\(B_0(1 - fL)\\); n kazanç m kayıp için \\(G(f) = (1 + fW)^n(1 - fL)^m\\). İşlem başına (geometrik ortalama): \\[g(f) = (1 + fW)^p(1 - fL)^q,\\quad p = \\frac{n}{n + m},\\; q = \\frac{m}{n + m}, \\qquad B = B_0\\,g^{\\,n + m}\\] "
       "Türev sıfır: \\(0 = pW(1 - fL) - qL(1 + fW)\\) → \\[f^* = \\frac{pW - qL}{WL}\\] Sermayeyi en çok ve en hızlı büyüten oran (logaritmik kazancın ortalamasını maksimize etmekle aynı sonuç). Daha fazlası beklenen sermayeyi azaltır; <b>Kelly'nin iki katından fazlasında büyüme negatife döner</b>.",
       "After a win \\(B_0(1 + fW)\\), after a loss \\(B_0(1 - fL)\\); for n wins and m losses \\(G(f) = (1 + fW)^n(1 - fL)^m\\). Per trade (geometric mean): \\[g(f) = (1 + fW)^p(1 - fL)^q,\\quad p = \\frac{n}{n + m},\\; q = \\frac{m}{n + m}, \\qquad B = B_0\\,g^{\\,n + m}\\] "
       "Setting the derivative to zero: \\(0 = pW(1 - fL) - qL(1 + fW)\\) → \\[f^* = \\frac{pW - qL}{WL}\\] The fraction that grows wealth most and fastest (the same as maximizing the mean log gain). More than this reduces expected bankroll; <b>above twice Kelly growth turns negative</b>."),
      dd({"intu": "Kelly, büyüme eğrisinin tepesi; tepeden sonra fazla risk büyümeyi yer.", "simple": "f* = (pW − qL)/(WL).",
          "sym": [["f", "sermayenin bahis oranı"], ["W, L", "kazanç ve kayıp yüzdesi"], ["p, q", "kazanma ve kaybetme olasılığı"], ["g(f)", "işlem başına geometrik büyüme"]],
          "steps": ["\\(\\ln g = p\\ln(1 + fW) + q\\ln(1 - fL)\\).", "\\(\\frac{d}{df}: \\frac{pW}{1 + fW} - \\frac{qL}{1 - fL} = 0\\).", "\\(pW(1 - fL) = qL(1 + fW)\\).", "\\(f^* = (pW - qL)/(WL)\\)."],
          "use": "Bir stratejiye ayrılacak risk sermayesinin üst sınırını belirlemek için; pratikte genelde Kelly'nin altında (yarım Kelly) kalınır.", "hook": "'Kelly tepe, 2× Kelly sıfır.'"},
         {"intu": "Kelly is the top of the growth curve; past it, extra risk eats growth.", "simple": "f* = (pW − qL)/(WL).",
          "sym": [["f", "fraction of bankroll bet"], ["W, L", "win and loss percentages"], ["p, q", "win and loss probabilities"], ["g(f)", "geometric growth per trade"]],
          "steps": ["\\(\\ln g = p\\ln(1 + fW) + q\\ln(1 - fL)\\).", "\\(\\frac{d}{df}: \\frac{pW}{1 + fW} - \\frac{qL}{1 - fL} = 0\\).", "\\(pW(1 - fL) = qL(1 + fW)\\).", "\\(f^* = (pW - qL)/(WL)\\)."],
          "use": "To set the ceiling on risk capital for a strategy; in practice people often stay below Kelly (half Kelly).", "hook": "'Kelly is the peak, 2× Kelly is zero.'"}), img="kelly"),
    C("sot-09-014", "varyasyon", "162",
      ("Kelly'yi iki 0,10$ EV'li oyuna uygula: (a) %55 / %45, ±1; (b) %0,00000011 ihtimalle 999.999.999 kazan, aksi halde 1 kaybet.",
       "Apply Kelly to the two $0.10-EV games: (a) 55% / 45%, ±1; (b) win 999,999,999 with 0.00000011% probability, otherwise lose 1."),
      ("(a) \\(f = (0{,}55 \\times 1 - 0{,}45 \\times 1)/(1 \\times 1) = 0{,}1\\): sermayenin %10'u. (b) \\(f = (0{,}0000000011 \\times 999999999 - 0{,}9999999989 \\times 1)/(999999999 \\times 1) \\approx 1 \\times 10^{-10}\\). "
       "Beklenen değer iki bahsi ayıramıyor, Kelly ayırıyor: portföyün beklenen büyümesi çok farklı. (Kazanç ve kayıp mutlak dolar cinsinden ifade edilirse Kelly'nin biraz farklı bir formu var.)",
       "(a) \\(f = (0.55 \\times 1 - 0.45 \\times 1)/(1 \\times 1) = 0.1\\): 10% of the bankroll. (b) \\(f = (0.0000000011 \\times 999999999 - 0.9999999989 \\times 1)/(999999999 \\times 1) \\approx 1 \\times 10^{-10}\\). "
       "EV can't tell the bets apart; Kelly can: expected portfolio growth is very different. (There's a slightly different Kelly form when gains and losses are in absolute dollars.)"),
      ex=("Kitapta ikinci hesap 'eşitlik 10.13' diye anılır; kastedilen 9.13. Sayılar Python ile kontrol edildi.",
          "The book cites 'equation 10.13' for the second case; it means 9.13. Numbers checked in Python."),
      d=dd({"intu": "Piyango benzeri bahiste Kelly sana 'neredeyse hiç koyma' der.", "simple": "(a) %10, (b) 10⁻¹⁰.",
            "steps": ["(a) pay: 0,55 − 0,45 = 0,10; payda 1 → 0,1.", "(b) pay ≈ 1,1 − 1 = 0,1; payda ≈ 10⁹ → 10⁻¹⁰."],
            "use": "Aynı EV'li iki stratejiye farklı boyut vermenin gerekçesi.", "hook": "'Aynı EV, %10'a karşı 10⁻¹⁰.'"},
           {"intu": "On a lottery-like bet Kelly tells you 'put almost nothing in'.", "simple": "(a) 10%, (b) 10⁻¹⁰.",
            "steps": ["(a) numerator 0.55 − 0.45 = 0.10; denominator 1 → 0.1.", "(b) numerator ≈ 1.1 − 1 = 0.1; denominator ≈ 10⁹ → 10⁻¹⁰."],
            "use": "The justification for sizing two equal-EV strategies differently.", "hook": "'Same EV, 10% vs 10⁻¹⁰.'"})),
    C("sot-09-015", "zorlayici", "162–163",
      ("Kelly'ye itirazlar nelerdir? 'Olasılık ve kazanç tahminleri hiç doğru değil' itirazı Sinclair'e göre neden geçersizdir?",
       "What are the objections to Kelly? Why does Sinclair say the objection 'win probabilities and amounts are never right' is irrelevant?"),
      ("Kelly bir fayda seçimi (risk iştahı) içerir: sonuçlar rahatsız edici derecede oynak olabilir; trader uzun vadede en çok parayı kazanmak istemeyebilir, kısa vadeli sonuçlar daha önemli olabilir. "
       "Ama 'tahminler hiç doğru değil' itirazı geçersiz: (1) <b>Tüm trading</b> bu tahminleri gerektirir: işlem yapmak pozitif beklenen değer düşünmek demek; bunu kazanma olasılığı ve miktarı tahmini olmadan nasıl söyleyebilir? EV (9.1) ve Kelly (9.13) aynı girdileri ister; en kantitatif olmayan trader bile zorlanınca bir aralık verebilir. "
       "(2) Kelly'yi kullanmasan da <b>var</b>: optimal kaldıraç seviyesini belirler; matematik tartışılmaz: bundan fazla işlem yaparsan uzun vadede büyüme oranın düşer. Bu her sermaye için geçerli, yerçekiminin dünyanın kütlesini bilmeyen biri için de geçerli olması gibi.",
       "Kelly involves a utility choice (risk appetite): results may be uncomfortably volatile; a trader may not want the most money in the long run, short-term results may matter more. "
       "But 'the estimates are never right' is irrelevant: (1) <b>All trading</b> requires these estimates: trading at all means believing in positive EV; how without estimates of win probabilities and amounts? EV (9.1) and Kelly (9.13) need the same inputs; even the least quantitative trader can give a range if pushed. "
       "(2) Even if you don't size by Kelly, <b>it still exists</b>: it specifies the optimal leverage; the maths is indisputable: trade more and your long-run growth falls. This applies to any bankroll, like gravity applies to someone who doesn't know the earth's mass."),
      dd({"intu": "Kelly bir öneri değil, bir doğa yasası: aşarsan büyüme cezası ödersin.", "simple": "EV'yi hesaplayabiliyorsan Kelly'yi de hesaplayabilirsin.",
          "use": "Pozisyon büyüklüğü tartışmalarında 'tahmin yapamayız' kaçamağını kapatmak için.", "hook": "'Kelly yerçekimi gibidir.'"},
         {"intu": "Kelly isn't a suggestion but a law of nature: exceed it and you pay a growth penalty.", "simple": "If you can compute EV, you can compute Kelly.",
          "use": "To close off the 'we can't estimate' escape in sizing debates.", "hook": "'Kelly is like gravity.'"})),
    C("sot-09-016", "atom", "163",
      ("Ölçeklenebilirlik ve genişlik (breadth) neden önemlidir? Günde bir kez atılabilen %51 yazı parası ile yılda bir kez kullanılabilen %75'lik parayı karşılaştır. Ürün içi ölçeklenebilirlik nedir?",
       "Why do scalability and breadth matter? Compare a 51%-heads coin tossed once a day with a 75% coin usable once a year. What is scalability within products?"),
      ("Bazı kârlı trade'ler dert edilecek kadar sık çıkmaz. Günde bir kez atılan %51'lik para, yılda bir kez kullanılabilen %75'likten <b>çok daha değerli</b>. Ürün sınıfı ve zaman açısından sınırlı uygulanabilen 'öldürücü' edge'ler yerine birçok üründe uygulanabilen <b>küçük edge'ler</b> ara. "
       "Ürün içi: bazı ürünler işlem yapmaya değecek kadar büyük değil; kitap döneminde VIX futures günde sadece birkaç bin kontrat işlem görüyordu; ciddi para için düzgün büyüklükte işlem gerekir. Uygunluk sermayene bağlı: yeni başlayanlar ya da kendi parasıyla çalışanlar için uygun ürün büyük firmalar için olmayabilir.",
       "Some profitable trades just don't come up often enough to matter. A 51% coin tossed daily is <b>much more valuable</b> than a 75% coin usable once a year. Look for <b>small edges</b> applicable across many products rather than 'killer' edges with limited applicability across products or time. "
       "Within products: some aren't big enough; in the book era VIX futures traded only a few thousand contracts a day; serious money needs decent size. Suitability depends on bankroll: a product fine for beginners or self-backed traders may not be for larger firms."),
      dd({"intu": "Edge × tekrar sayısı × büyüklük = kazanç; küçük ama sık edge büyük ama nadirden iyi.", "simple": "Genişlik > tek seferlik kalite.",
          "use": "Bir stratejinin yıllık kâr potansiyelini fırsat sayısı ve kapasiteyle tahmin etmek için.", "hook": "'%51 her gün, %75 yılda birden iyi.'"},
         {"intu": "Edge × repetitions × size = profit; small frequent edges beat large rare ones.", "simple": "Breadth > one-off quality.",
          "use": "To estimate a strategy's annual profit from opportunity count and capacity.", "hook": "'51% daily beats 75% yearly.'"})),
    C("sot-09-017", "varyasyon", "163–164",
      ("Mark Cuban'ın spor bahisleri hedge fonu fikrini Sinclair'in zarf arkası hesabıyla değerlendir: beyzbol, 2.430 maç, kazanan ve toplam bahsi, maçların yarısı, 20.000$ bahis, dolar başına 5 cent. Sonuç ne söyler?",
       "Evaluate Mark Cuban's sports-betting hedge fund idea with Sinclair's back-of-envelope: baseball, 2,430 games, winner and total bets, half of games, $20,000 bets, 5 cents per dollar. What does the result say?"),
      ("30 takım × 162 maç / 2 = 2.430 maç; kazanan ve toplam bahsi → 4.860 fırsat; yarısına bahis; kumarhane normal sezon maçına ~5.000$ alır, birkaç kumarhane birlikte → 20.000$. \\[\\text{Kâr} = 2430 \\times 2 \\times 0{,}5 \\times 0{,}05 \\times 20{.}000 = 2{,}43\\text{ milyon \\$}\\] "
       "Fon yöneticisinin payı %20 → 486.000$: güzel bir gelir ama bunun için hedge fon kurmaya değer mi? (Başarılı kumarbazların bahisleri sık sık reddedilir ya da hesapları kapatılır.) Sayılar tahmine yakın (edge 0,05 yanlış olabilir) ama ana fikir değişmez: <b>genişlik, kalite kadar önemli</b>; bu tür zarf arkası hesap yeni bir trade'e girmeden önce şart. Beş dakika Sinclair'i ikna etmeye yetti; Cuban'ın fonu kurmamış olması aynı sonuca vardığını gösterebilir.",
       "30 teams × 162 games / 2 = 2,430 games; winner and total bets → 4,860 opportunities; bet half; a casino takes ~$5,000 on a regular-season game, several casinos together → $20,000. \\[\\text{Profit} = 2430 \\times 2 \\times 0.5 \\times 0.05 \\times 20{,}000 = \\$2.43\\text{ million}\\] "
       "The manager's 20% → $486,000: a nice income, but worth starting a hedge fund for? (Successful gamblers routinely have bets refused or accounts closed.) The numbers are near-guesses (the 0.05 edge may be wrong), but the point stands: <b>breadth is as important as quality</b>; this back-of-envelope calculation is essential before a new trade. Five minutes convinced Sinclair; that Cuban hasn't launched the fund may mean he reached the same conclusion."),
      dd({"intu": "Edge doğru olabilir ama kapasite yoksa iş yoktur.", "simple": "Fırsat × büyüklük × edge = kapasite.",
          "steps": ["Maç: \\(30 \\times 162/2 = 2430\\).", "Fırsat: \\(\\times 2 = 4860\\), yarısı 2430.", "\\(2430 \\times 20{.}000 \\times 0{,}05 = 2{,}43\\)M.", "Yönetici %20: 486.000."],
          "use": "Yeni bir strateji ya da ürüne girmeden önce 5 dakikalık kapasite hesabı yapmak için.", "hook": "'Önce zarf arkası, sonra fon.'"},
         {"intu": "The edge may be real, but without capacity there's no business.", "simple": "Opportunities × size × edge = capacity.",
          "steps": ["Games: \\(30 \\times 162/2 = 2430\\).", "Opportunities: \\(\\times 2 = 4860\\), half 2430.", "\\(2430 \\times 20{,}000 \\times 0.05 = 2.43\\)M.", "Manager 20%: 486,000."],
          "use": "To do a five-minute capacity calculation before a new strategy or product.", "hook": "'Envelope first, fund second.'"})),
    C("sot-09-018", "zorlayici", "164",
      ("Bölüm 9'u altı maddede özetle.", "Summarize Chapter 9 in six points."),
      ("(1) Trade'ler <b>pozitif beklenen değerli</b> olmalı. (2) Pozitif beklentinin <b>temel sebebi anlaşılmalı</b>. (3) Hedge riskleri <b>izole etmek</b> için. (4) Yüksek volatilite düşük beklenen değerden <b>daha tehlikeli</b>. "
       "(5) Doğru trade büyüklüğü hem <b>edge'in hem varyansın</b> fonksiyonu. (6) Bir stratejinin <b>genişliği</b> genelde nihai sınırlayıcı faktör.",
       "(1) Trades need <b>positive expected value</b>. (2) The <b>fundamental reason</b> for it must be understood. (3) Hedging is designed to <b>isolate risks</b>. (4) High volatility is <b>more dangerous</b> than low expected value. "
       "(5) Correct size is a function of both <b>edge and variance</b>. (6) A strategy's <b>breadth</b> is usually its ultimate limiting factor."),
      dd({"intu": "EV, neden, izolasyon, oynaklık, boyut, genişlik: bir trading işinin altı direği.", "simple": "Pozitif EV'yi anla, riski izole et, Kelly ile boyutla, genişliği ölç.",
          "use": "Bölümü bir strateji değerlendirme formuna çevirmek için.", "hook": "'EV – neden – hedge – oynaklık – boyut – genişlik.'"},
         {"intu": "EV, reason, isolation, volatility, size, breadth: the six pillars of a trading business.", "simple": "Understand positive EV, isolate risk, size with Kelly, measure breadth.",
          "use": "To turn the chapter into a strategy evaluation form.", "hook": "'EV – reason – hedge – volatility – size – breadth.'"})),
    C("sot-09-019", "uygulama", "153–164",
      ("Haftalık uygulama: Mevcut ya da planlanan bir VİOP/BİST stratejin için tek sayfalık bir değerlendirme yaz: edge'in kaynağı ve neden başkalarının bilmediği/yapamadığı; işlem başına beklenen değer (olasılık × kazanç/kayıp); "
       "Kelly oranı (W, L, p tahminleriyle) ve kullanmayı düşündüğün oran; yıllık fırsat sayısı ve ürün kapasitesi (günlük hacim, derinlik) ile zarf arkası yıllık kâr.",
       "Weekly exercise: write a one-page assessment of a current or planned strategy: the source of edge and why others don't know/can't do it; expected value per trade (probability × win/loss); "
       "the Kelly fraction (from W, L, p estimates) and the fraction you plan to use; annual opportunity count and product capacity (daily volume, depth) for a back-of-envelope annual profit."),
      ("Açık uçlu. Kapasite için resmi kaynaklardan (Borsa İstanbul günlük bülten/istatistikleri) son dönem ortalama hacim ve derinliği not et (tarihle). Sorular: Edge'in ortadan kalktığını hangi gözlem gösterir (SPY tick örneği gibi)? "
       "Kelly'nin yarısını kullanırsan beklenen büyüme ve drawdown nasıl değişir? Strateji genişlik mi yoksa tek seferlik kalite mi stratejisi?",
       "Open-ended. For capacity, note recent average volume and depth from official sources (Borsa İstanbul daily bulletins/statistics), dated. Questions: which observation would show the edge has gone (like the SPY tick example)? "
       "How do expected growth and drawdown change at half Kelly? Is it a breadth strategy or a one-off quality strategy?"),
      dd({"intu": "Bölümün tüm ilkeleri kendi stratejinde sayıya dökülünce test edilmiş olur.", "simple": "Edge sebebi + EV + Kelly + kapasite = tek sayfa.",
          "use": "Yatırım komitesine ya da kendine bir stratejiyi savunmadan önce.", "hook": "'Bir sayfa: neden, ne kadar, ne büyüklükte, kaç kez.'"},
         {"intu": "The chapter's principles are tested once you put numbers on your own strategy.", "simple": "Edge reason + EV + Kelly + capacity = one page.",
          "use": "Before defending a strategy to a committee or to yourself.", "hook": "'One page: why, how much, how big, how often.'"})),
]
