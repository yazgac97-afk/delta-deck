CHAPTER = {"no": 1, "pages": "1–6",
           "title": {"tr": "Tarihçe", "en": "History"}}

CARDS = [
    dict(id="sot-01-001", t="atom", src="1",
         q=("Türevler hangi dört krizden sorumlu tutulmuştur ve Sinclair bu 'saman adam' eleştirisine nasıl bakar?",
            "Which four crises have derivatives been blamed for, and how does Sinclair view this 'straw man' critique?"),
         a=("1987 çöküşü, Barings Bank'ın iflası, Long Term Capital Management'ın çöküşü ve 'subprime krizi'. Eleştiriye göre türevler, gerçeklikten kopuk matematikçilerin icat ettiği, "
            "vicdansız satıcıların riskleri anlamayan saf müşterilere sattığı tehlikeli spekülasyon araçlarıdır. Sinclair: popülist yanılgıların çoğu gibi içinde gerçek kırıntıları var, "
            "ama tam gerçek çok daha nüanslı, karmaşık, ilginç ve <b>anlayanlar için kârlı</b>. (Buffett 2002: türevler 'finansal kitle imha silahları'.)",
            "The 1987 crash, the bankruptcy of Barings Bank, the meltdown of Long Term Capital Management and the 'subprime crisis'. The critique: derivatives are dangerous tools of speculation, "
            "invented by mathematicians out of touch with reality and sold by unscrupulous salesmen to gullible customers. Sinclair: like many populist misconceptions there are germs of truth, "
            "but the full truth is far more nuanced, complex, interesting and <b>profitable to those who understand</b>. (Buffett 2002: derivatives are 'financial weapons of mass destruction'.)"),
         d={"tr": {"intu": "Bıçak hem cerrahın hem suçlunun elinde; suç aletin değil kullanımın.",
                   "simple": "Türevler krizlerde vardı, ama krizlerin sebebi değildi.",
                   "use": "Mesleğini savunurken somut ve dengeli bir cevap verebilmek için.",
                   "hook": "'87, Barings, LTCM, subprime: dört suçlama, bir savunma.'"},
            "en": {"intu": "A knife is in both the surgeon's and the criminal's hand; the fault is in the use, not the tool.",
                   "simple": "Derivatives were present in crises, but they were not the cause.",
                   "use": "To give a concrete, balanced answer when defending your profession.",
                   "hook": "'87, Barings, LTCM, subprime: four charges, one defense.'"}}),
    dict(id="sot-01-002", t="atom", src="1–2",
         q=("Bildiğimiz ilk türev ve ilk temerrüt hangisidir? Hangi türev türüdür?",
            "What is the first derivative (and first default) we know of? What type of derivative is it?"),
         a=("Tekvin 29: Yakup, Rahel'le evlenmek karşılığında yedi yıl çalışmayı kabul eder. Bu bir <b>forward</b>: bugün (emekle) ödeme, belirli bir gelecek tarihte (yedi yıl) teslim. "
            "Laban yükümlülüğünü yerine getirmeyip Yakup'u büyük kızı Leah ile evlendirir → <b>ilk temerrüt</b>. Yakup aynı anlaşmayı yedi yıl için tekrar yapar; "
            "Sinclair'in yorumu: Yakup iyi bir trader değildi, yüksek fiyattan girdi, aldatıldı ve aynısını tekrar yaptı.",
            "Genesis 29: Jacob agrees to work seven years for the hand of Rachel. This is a <b>forward</b>: payment (in labor) for something delivered at a set future time (seven years). "
            "Laban defaults and makes Jacob marry his elder daughter Leah → the <b>first default</b>. Jacob enters the same deal again for seven more years; "
            "Sinclair's comment: Jacob may not have been a great trader; he paid a high price, was cheated, then did the same again."),
         d={"tr": {"intu": "Forward'ın riski fiyat değil, karşı tarafın sözünü tutmaması da olabilir.",
                   "simple": "Önden öde, sonra teslim al; karşı taraf kaçarsa kaybedersin.",
                   "use": "Karşı taraf (kredi) riskinin türev kadar eski olduğunu hatırlamak için; borsa takas merkezlerinin varlık sebebi.",
                   "hook": "'Yakup: ilk forward, ilk temerrüt, ilk kötü trader.'"},
            "en": {"intu": "A forward's risk is not only price; the counterparty may not keep its word.",
                   "simple": "Pay up front, receive later; if the other side walks away, you lose.",
                   "use": "To remember that counterparty (credit) risk is as old as derivatives; it is why exchange clearing houses exist.",
                   "hook": "'Jacob: first forward, first default, first bad trader.'"}}),
    dict(id="sot-01-003", t="atom", src="2",
         q=("Tarihte opsiyona ilk açık referans nedir? Thales tam olarak ne satın aldı?",
            "What is the first unambiguous historical reference to options? What exactly did Thales buy?"),
         a=("Aristoteles, <i>Politika</i>: Miletli Thales (MÖ 624–527), yıldız bilgisinden iyi bir zeytin hasadı çıkarıp kışın Milet ve Sakız'daki tüm zeytinyağı preslerine "
            "küçük depozitolar verdi; başka teklif veren olmadığı için ucuzdu. Hasatta talep patlayınca presleri istediği fiyattan kiraladı. Bu bir <b>call opsiyonu</b>: "
            "depozito = <b>prim</b>; presleri kiralama <b>hakkı ama yükümlülüğü değil</b>. Hasat kötü olsaydı kullanmaz, sadece depozitoyu kaybederdi.",
            "Aristotle, <i>Politics</i>: Thales of Miletus (624–527 BC) deduced from the stars a good olive harvest and in winter paid small deposits on all the oil presses in Miletus and Chios; "
            "with no other bidders it was cheap. At harvest, demand surged and he hired them out at any price he liked. This is a <b>call option</b>: the deposit = <b>premium</b>; "
            "the <b>right but not the obligation</b> to hire the presses. With a poor harvest he would not have exercised and would have lost only the deposit."),
         d={"tr": {"intu": "Küçük, bilinen bir kayıp karşılığında büyük, belirsiz bir kazanç ihtimali.",
                   "simple": "Prim öde, işine gelirse kullan, gelmezse bırak.",
                   "real": "Kitapta: rakip teklif olmadığı için prim düşüktü; yani Thales'in kazancı hem doğru tahminden hem ucuz fiyattan geldi.",
                   "use": "Call'un payoff mantığını tek bir hikâyeyle hatırlamak için: kayıp primle sınırlı, kazanç sınırsız.",
                   "hook": "'Thales: depozito = prim, pres = dayanak, hasat = vade.'"},
            "en": {"intu": "A small, known loss in exchange for the chance of a large, uncertain gain.",
                   "simple": "Pay a premium, exercise if it pays, walk away if not.",
                   "real": "In the book: the premium was low because there were no other bidders, so Thales' profit came from both a right forecast and a cheap price.",
                   "use": "To remember the call payoff with one story: loss capped at the premium, gain open-ended.",
                   "hook": "'Thales: deposit = premium, press = underlying, harvest = expiry.'"}}),
    dict(id="sot-01-004", t="zorlayici", src="2",
         q=("Aristoteles 'filozofların istedikleri takdirde zengin olmaları kolaydır' der. Sinclair neye itiraz eder, Thales hikâyesinden hangi dersi çıkarır?",
            "Aristotle says 'it is easy for philosophers to be rich, if they want to'. What does Sinclair object to, and what lesson does he draw from Thales?"),
         a=("Trade'in kârlı olduğundan şüphe etmez, ama <b>para kazanmanın asla kolay olmadığını</b> vurgular. Thales'in gösterdiği: opsiyon trade ederken <b>akıllı olmak yardımcıdır</b>.",
            "He does not doubt the trade was profitable, but stresses that <b>making money is never easy</b>. What Thales shows is that <b>being smart is helpful</b> when trading options."),
         d={"tr": {"intu": "Bir başarılı trade, yöntemin kolay olduğunu kanıtlamaz.",
                   "simple": "Zekâ yardımcı, ama garanti değil.",
                   "use": "Tek bir kazanan örnekten genelleme yapmamak için.",
                   "hook": "'Kolay değil, akıllıca.'"},
            "en": {"intu": "One successful trade does not prove the method is easy.",
                   "simple": "Brains help, but guarantee nothing.",
                   "use": "To avoid generalizing from a single winning example.",
                   "hook": "'Not easy, smart.'"}}),
    dict(id="sot-01-005", t="atom", src="2–3",
         q=("Antik çağda başka hangi opsiyon örnekleri var ve ortaçağ İngiltere'sinde opsiyonlar faiz yasağını nasıl aştırdı?",
            "What other ancient examples of options exist, and how did options get around the interest ban in medieval England?"),
         a=("Fenikeliler ve Romalılar deniz yük sözleşmelerinde bugün opsiyon sayılacak şartlar kullandı; opsiyonlar muhtemelen denizcilikte yaygındı. "
            "Ortaçağ İngiliz kilisesi kredi faizini yasakladı; kredi, ileride göreceğimiz <b>put-call parity</b> ilkeleriyle <b>sentetik</b> olarak kuruldu. "
            "Sinclair'in çıkarımı: opsiyonlar mortgage'lardan bile <b>daha temel</b> sayılabilir.",
            "Phoenicians and Romans had terms in maritime cargo contracts that would today count as options; options were probably common in shipping. "
            "The medieval English church forbade charging interest on loans, so a loan was structured <b>synthetically</b> using the principles behind <b>put-call parity</b>. "
            "Sinclair's inference: options are arguably <b>more fundamental</b> than mortgages."),
         d={"tr": {"intu": "Long call + short put = forward; forward'a nakit eklersen kredi çıkar. Faiz adını almadan faiz.",
                   "simple": "Yasaklı ürünü izinli parçalarla kur.",
                   "use": "Düzenleme ya da vergi kısıtını sentetik yapıyla aşma fikrinin tarihsel kökü.",
                   "hook": "'Kilise faizi yasakladı, parity faizi geri getirdi.'"},
            "en": {"intu": "Long call + short put = forward; add cash to a forward and you get a loan. Interest without the name.",
                   "simple": "Build the banned product from permitted pieces.",
                   "use": "The historical root of using synthetic structures to work around regulation or tax.",
                   "hook": "'The church banned interest; parity brought it back.'"}}),
    dict(id="sot-01-006", t="atom", src="3",
         q=("1636–37 Hollanda lale vakası: piyasa nasıl işliyordu, çöküşün sebebi olarak ne gösterilir ve Sinclair buna neden şüpheyle bakar?",
            "The 1636–37 Dutch tulip case: how did the market work, what is given as the cause of the crash, and why is Sinclair sceptical?"),
         a=("Lale ticareti bir <b>futures</b> piyasasıyla yapılıyordu: tüccar ve üreticiler hasattan önce fiyatta anlaşıyordu. 1630'larda fiyatlar yükselirken birçok Alman belediye başkanı "
            "saf spekülasyon için futures aldı; Şubat 1637'de fiyatlar çöktü. Sebep olarak bazen Ekim 1636 Wittstock Muharebesi'nde Almanların İsveçlilere yenilmesi gösterilir. "
            "Sinclair: tek sebebi olmayan bir olaya tek sebep aramak; Otuz Yıl Savaşları (1618–1648) Alman nüfusunun %10–20'sini öldürmüştü, tek bir muharebenin piyasayı çökertmesi açık değil.",
            "Tulips traded through a <b>futures</b> market: dealers and growers agreed prices before the harvest. As prices rose in the 1630s many German burgomasters bought futures as pure speculation; "
            "in February 1637 prices crashed. The cause is sometimes given as the German defeat by the Swedes at the Battle of Wittstock (October 1636). "
            "Sinclair: this seeks a single cause for an event without one; the Thirty Years War (1618–1648) killed 10–20% of the German population, so why one battle would crash the market is not obvious."),
         d={"tr": {"intu": "Kriz sonrası anlatılar tek, temiz bir sebep sever; gerçek genelde çok sebeplidir.",
                   "simple": "Tek sebep hikâyesine şüpheyle bak.",
                   "use": "Bir piyasa hareketini 'şu haber yüzünden' diye açıklamadan önce zamanlama ve büyüklüğü sorgulamak için.",
                   "hook": "'Lale çöktü, Wittstock suçlandı, savaş zaten vardı.'"},
            "en": {"intu": "Post-crisis narratives love one clean cause; reality usually has many.",
                   "simple": "Be sceptical of single-cause stories.",
                   "use": "Before explaining a move by 'that headline', question its timing and size.",
                   "hook": "'Tulips crashed, Wittstock got blamed, the war was already there.'"}}),
    dict(id="sot-01-007", t="zorlayici", src="3",
         q=("Lale çöküşünden sonra Hollandalı politikacılar futures'ları neye çevirdi? Sinclair'e göre türev trader'ının buradan çıkarması gereken en önemli ders nedir?",
            "After the tulip crash, what did Dutch politicians turn the futures into? According to Sinclair, what is the key lesson for derivatives traders?"),
         a=("Piyasa üstü fiyat ödemekle karşı karşıya kalan yerel politikacılar önce yükümlülükten kaçmaya çalıştı, sonra <b>kuralları değiştirdi</b>: futures'ları <b>opsiyona</b> çevirdiler "
            "(fiyat yüksek değilse alım zorunlu değil); short futures sahiplerine telafi olarak küçük bir <b>prim</b> ödendi. Bu opsiyonlar sonra spekülatif araç olarak işlem gördü. "
            "Ders: <b>sözleşmeler sadece hukuki sözleşme olarak vardır</b>, hukuk sistemiyle değiştirilebilir; bunu unutanlar en az 1636'dan beri zarar görüyor.",
            "Facing above-market prices, the local politicians first tried to renege and then <b>changed the rules</b>: they turned the futures into <b>options</b> "
            "(no obligation to buy unless prices were higher), paying a small <b>premium</b> to short futures holders as compensation. These options then traded as speculative vehicles. "
            "Lesson: <b>contracts exist only as legal contracts</b> and can be changed through the legal system; traders who forget this have been getting hurt since at least 1636."),
         d={"tr": {"intu": "Long futures'a geriye dönük bir put eklendi: zarar eden tarafa bedava sigorta.",
                   "simple": "Kural koyan, kuralı değiştirebilir.",
                   "use": "Bir pozisyonun riskine 'hukuki/düzenleyici risk' kalemini eklemek için: sözleşme şartları, piyasa kuralları, kısıtlamalar değişebilir.",
                   "hook": "'1636: futures sabah, opsiyon akşam.'"},
            "en": {"intu": "A put was retroactively attached to the long futures: free insurance for the losing side.",
                   "simple": "Whoever writes the rules can change them.",
                   "use": "To add 'legal/regulatory risk' to a position's risk list: contract terms, market rules and restrictions can change.",
                   "hook": "'1636: futures in the morning, options by night.'"}}),
    dict(id="sot-01-008", t="atom", src="3–4",
         q=("1720 South Sea balonunda opsiyonların rolü neydi ve sonucu ne oldu?",
            "What role did options play in the 1720 South Sea bubble, and what was the outcome?"),
         a=("Fransa'ya karşı savaşı finanse etmek için 7 milyon £ kredi karşılığında South Sea Company'ye Güney Amerika ticaret tekeli verildi; şirket hükümetten %6 faiz vaadiyle "
            "30 milyon £'luk İngiliz devlet borcunu üstlendi. Hisse sadece 499 kişideydi (aralarında birçok milletvekili). Şirket <b>'subscription shares'</b> çıkardı; bunlar aslında "
            "<b>compound call opsiyonlarıydı</b> (opsiyon üzerine opsiyon) ve çılgınlığı körükledi. Eylül 1720'de içeriden satış haberleriyle fiyat %85 düştü; Isaac Newton'un 20.000 £ "
            "(bugün bir milyon £'dan fazla) kaybettiği söylenir. Sonuç: İngiltere'de opsiyon ticareti <b>1825'e kadar yasaklandı</b>.",
            "In return for a £7m loan to finance a war against France, the South Sea Company got a monopoly on trade with South America; it underwrote the £30m English national debt on a promise of 6% "
            "interest from the government. Only 499 people held the stock (many MPs among them). The company issued <b>'subscription shares'</b>, which were really <b>compound call options</b> "
            "(options on options) and fueled the frenzy. In September 1720, as news of insider selling spread, the price fell 85%; Isaac Newton reportedly lost £20,000 (over £1m today). "
            "Outcome: option trading was <b>illegal in the UK until 1825</b>."),
         d={"tr": {"intu": "Opsiyonun opsiyonu kaldıraç üstüne kaldıraçtır; balonda ateşe benzin.",
                   "simple": "Compound call = bir call alma hakkı.",
                   "use": "Kaldıraçlı ürünlerin balon dönemlerinde nasıl talep gördüğünü ve kriz sonrası düzenleyici tepkiyi hatırlamak için.",
                   "hook": "'Newton yerçekimini çözdü, South Sea'yi çözemedi.'"},
            "en": {"intu": "An option on an option is leverage on leverage: petrol on a bubble's fire.",
                   "simple": "Compound call = the right to buy a call.",
                   "use": "To remember how leveraged products attract demand in bubbles, and the regulatory backlash afterwards.",
                   "hook": "'Newton solved gravity, not the South Sea.'"}}),
    dict(id="sot-01-009", t="atom", src="4",
         q=("Finansal mühendislik nedir? Sinclair erken örnek olarak hangi hibrit ürünü verir ve yapısı nasıldı?",
            "What is financial engineering? Which hybrid product does Sinclair give as an early example, and how was it structured?"),
         a=("Finansal mühendislik = <b>birden çok varlık sınıfının özelliklerini taşıyan hibrit türev ürünler</b> kurmak. Örnek: 1863 Konfederasyon savaş tahvilleri. "
            "Vergi altyapısı olmayan Konfederasyon <b>sterlin</b> cinsinden borçlandı; tahvile, sahibine ödemeyi <b>pamuk</b> olarak alma hakkı veren gömülü bir opsiyon eklendi "
            "(pamuk Güney'in en büyük ürünüydü → ödeme kesinliği). Püf noktası: pamuk Konfederasyon içinde teslim edilecekti. Askeri harcamaların sadece ~%1'ini finanse etti; "
            "asıl değeri politikti (Londra'da kote, Maliye Bakanı Gladstone sahipler arasında). Birlik savaşı kazandı, Konfederasyon tüm borçlarında temerrüde düştü.",
            "Financial engineering = constructing <b>hybrid derivative products with features of multiple asset classes</b>. Example: Confederate war bonds of 1863. "
            "Lacking tax infrastructure, the Confederacy borrowed in <b>pounds</b>, with an embedded option letting the holder take payment in <b>cotton</b> "
            "(the South's largest crop → more certainty of payment). The catch: the cotton would be delivered inside the Confederacy. They financed only ~1% of military spending; "
            "their value was political (listed in London, Chancellor Gladstone among holders). The Union won and the Confederacy defaulted on all obligations."),
         d={"tr": {"intu": "Opsiyon ne kadar cazip görünse de, kullanılabilirliği teslim yerine ve ihraççının varlığına bağlı.",
                   "simple": "Tahvil + emtia ile ödeme opsiyonu = hibrit.",
                   "use": "Yapılandırılmış üründe gömülü opsiyonun gerçekte ne kadar değerli olduğunu (teslim koşulu, ihraççı kredi riski) sorgulamak için.",
                   "hook": "'Sterlin tahvili, pamuk opsiyonu, Güney'de teslim.'"},
            "en": {"intu": "However attractive an option looks, its value depends on the delivery location and on the issuer still existing.",
                   "simple": "Bond + option to be paid in a commodity = hybrid.",
                   "use": "To question how much an embedded option in a structured product is really worth (delivery terms, issuer credit risk).",
                   "hook": "'Sterling bond, cotton option, delivered in the South.'"}}),
    dict(id="sot-01-010", t="atom", src="4",
         q=("19. yüzyıl ABD tezgâhüstü hisse opsiyonu piyasası nasıl yapılanmıştı ve opsiyonlara neden 'privilege' denirdi?",
            "How was the 19th-century US OTC equity option market structured, and why were options called 'privileges'?"),
         a=("Zengin bireyler put ve call bloklarını brokerlara satar, brokerlar da küçük spekülatörlere satardı. Kredi riskini azaltmak için küçük trader'lar <b>sadece opsiyon alabilir</b> "
            "ve primi <b>peşin, tam</b> öderdi. Alıcı, hisseyi call ya da put etme <b>ayrıcalığına</b> sahipti ama yükümlülüğü yoktu → 'privileges'. "
            "Karşı taraf riski yüzünden piyasa ağırlıklı olarak <b>ihraç</b> piyasasıydı; ikincil piyasa çok daha az likitti ve yüz yıl boyunca tezgâhüstü kaldı.",
            "Wealthy individuals sold blocks of puts and calls to brokers, who sold them on to smaller speculators. To mitigate credit risk, the small traders could <b>only buy</b> options "
            "and had to <b>pay in full up front</b>. The buyer had the <b>privilege</b> of calling or putting the stock with no obligation → 'privileges'. "
            "Because of counterparty risk the market was mainly one of <b>issuance</b>; the secondary market was far less liquid, and it stayed OTC for a hundred years."),
         d={"tr": {"intu": "Kredi riskini kim taşıyamıyorsa ona sadece riski sınırlı taraf verilir.",
                   "simple": "Küçükler sadece alır, peşin öder; satıcı zengindir.",
                   "use": "Bugün de küçük yatırımcının neden opsiyon yazmak için teminat/yetki gerektirdiğinin tarihsel mantığı.",
                   "hook": "'Privilege: hak var, borç yok.'"},
            "en": {"intu": "Whoever cannot carry credit risk is given only the side with limited risk.",
                   "simple": "Small players only buy and pay up front; sellers are wealthy.",
                   "use": "The historical logic of why small investors still need margin/approval to write options.",
                   "hook": "'Privilege: a right, no debt.'"}}),
    dict(id="sot-01-011", t="atom", src="4–5",
         q=("1874'te ne oldu ve opsiyonlar o dönem neden toplumca kabul görmüyordu? Buna rağmen trader'lar o yüz yılda neler geliştirdi?",
            "What happened in 1874, and why were options socially unacceptable then? What did traders develop over that century anyway?"),
         a=("1874'te Illinois eyalet meclisi opsiyon ticaretini yasakladı; diğer eyaletler izledi. Gerekçe: spekülasyon 'gerçek' işlere zararlı ve kumardan farksız; opsiyonlar bucket shop'lar "
            "ve düpedüz dolandırıcılık kadar gayrimeşru görülüyordu. Yine de trader'lar bugün kullandığımız <b>pratik kuralların</b> çoğunu geliştirdi: put ve call'ların <b>denkliği</b>, "
            "dayanakla ve başka opsiyonlarla <b>hedge</b> fikri, birkaç fiyatlama modeli. Muhtemelen BSM modelinin temel özelliklerini o dönemde zaten kullanıyorlardı.",
            "In 1874 the Illinois legislature made option trading illegal; other states followed, on the idea that speculation harmed 'real' businesses and was just gambling; options were seen as no more "
            "legitimate than bucket shops or outright frauds. Even so, traders developed many of the <b>rules of thumb</b> still used today: the <b>equivalence of puts and calls</b>, "
            "<b>hedging</b> with the underlying and with other options, and several pricing models. Traders were probably already using the essential features of BSM."),
         d={"tr": {"intu": "Pratik, teoriden önce gelir: formül yayımlanmadan önce piyasa onu sezgiyle uyguluyordu.",
                   "simple": "Yasak dönemde bile parity ve hedge biliniyordu.",
                   "use": "BSM'yi 'her şeyi açıklayan formül' değil, pratiğin sistemleştirilmesi olarak görmek için.",
                   "hook": "'1874 yasakladı, trader'lar parity'yi yine buldu.'"},
            "en": {"intu": "Practice precedes theory: the market applied the formula by instinct before it was published.",
                   "simple": "Even under bans, parity and hedging were known.",
                   "use": "To see BSM as the systematization of practice, not a formula that explains everything.",
                   "hook": "'1874 banned them; traders found parity anyway.'"}}),
    dict(id="sot-01-012", t="atom", src="5",
         q=("Standart kontratları listeleyen ilk borsa hangisi, ne zaman? Aynı yıl piyasayı ne destekledi? Başlangıç ve bugün (kitap dönemi) ölçek nedir?",
            "Which was the first exchange to list standardized contracts, and when? What boosted the market that year? What was the scale at the start and today (book era)?"),
         a=("<b>Chicago Board Options Exchange (CBOE)</b>, işlemler 26 Nisan 1973'te başladı. Aynı yıl yayımlanan <b>Black-Scholes</b> (bugün doğrusu Black-Scholes-Merton) modeli, "
            "insanların opsiyonları fiyatlayıp hedge edebileceğine inanmasıyla piyasayı güçlendirdi. Başta <b>16 hisse</b> üzerinde opsiyon; kitap döneminde binlerce hisse, endeks, döviz ve futures "
            "üzerinde, <b>30'dan fazla ülkede en az 50 borsada</b>. ABD hisse opsiyonu hacmi 1973'ten beri katlanarak arttı (Şekil 1.1) ve 2008 kargaşasında bile yükselmeye devam etti.",
            "The <b>Chicago Board Options Exchange (CBOE)</b>, trading from April 26, 1973. The <b>Black-Scholes</b> (properly Black-Scholes-Merton) model published the same year boosted the market, "
            "as more people believed they could price and hedge options. Initially options were listed on <b>16 stocks</b>; in the book era, on thousands of stocks, indices, currencies and futures "
            "on <b>at least 50 exchanges in over 30 countries</b>. US stock option volume grew exponentially from 1973 (Figure 1.1) and kept rising even in the 2008 turmoil."),
         d={"tr": {"intu": "Standartlaşma + takas merkezi + fiyatlama modeli = likidite patlaması.",
                   "simple": "1973: CBOE ve BSM aynı yıl.",
                   "use": "Borsada standart kontratın, OTC'ye göre neyi çözdüğünü (karşı taraf riski, ikincil piyasa likiditesi) hatırlamak için.",
                   "hook": "'1973: 16 hisse, bir formül, sonsuz hacim.'"},
            "en": {"intu": "Standardization + clearing + a pricing model = a liquidity explosion.",
                   "simple": "1973: CBOE and BSM in the same year.",
                   "use": "To remember what exchange-listed standard contracts solved compared with OTC (counterparty risk, secondary liquidity).",
                   "hook": "'1973: 16 stocks, one formula, endless volume.'"}}),
    dict(id="sot-01-013", t="zorlayici", src="5–6",
         q=("Sinclair türevleri yasaklamayı savunan 'finansal Ludizm'e karşı hangi argümanları sıralar?",
            "Which arguments does Sinclair give against the 'financial Luddism' that would ban derivatives?"),
         a=("(1) 2008 kargaşasında bile hacim arttı: türevler <b>yararlı</b> ve kullanıcıları onları seviyor. (2) Baskın kullanım spekülasyon olsa bile bu zayıf bir argüman: neredeyse her şeyle "
            "spekülasyon yapılır (beyzbol kartı, pul, klasik araba, şarap, madeni para balonları). (3) Subprime krizi karşılayamayacakları evi alan insanlarla başladı; opsiyonlar araç olabilir ama "
            "<b>kök neden değil</b>. (4) 'Kimse anlamıyor' argümanını genelde kendini anlıyor sanan söyler; profesyoneller sağlam, muhafazakâr yöntemler geliştirdi ve çoğu 2008'de iyi bir yıl geçirdi "
            "(yüksek volatilite → daha geniş spread). (5) Türevler erken ödeme opsiyonlu sabit faizli mortgage gibi ürünleri yaygın ve ucuz yaptı, portföyü istenen riske göre ayarlamayı sağlar; "
            "'basit' finansa dönüş, sermaye maliyeti daha yüksek, büyümesi daha düşük 'basit' ekonomiye dönüş demek. (6) Türevler <b>icat edilmemiş hale getirilemez</b>.",
            "(1) Volume kept rising even in the 2008 turmoil: derivatives are <b>useful</b> and their users like them. (2) Even if speculation dominated, that is a weak argument: almost anything is used for "
            "speculation (bubbles in baseball cards, stamps, classic cars, wine, coins). (3) The subprime crisis began with people buying property they could not afford; options may have been a tool but "
            "<b>not the root cause</b>. (4) 'No one understands them' is usually said by people who think they understand; professionals have robust, conservative methods and most had a good 2008 "
            "(high volatility → wider spreads). (5) Derivatives made products such as fixed-rate mortgages with prepayment options widely available and cheaper, and let users tailor risk; a 'simple' "
            "financial system means a 'simple' economy with a higher cost of capital and lower growth. (6) Derivatives <b>cannot be uninvented</b>."),
         d={"tr": {"intu": "Araç ve kullanım ayrılmalı; aracı yasaklamak, faydalı kullanımları da yok eder.",
                   "simple": "Faydalı, her şey gibi spekülasyona açık, krizin kökü değil, geri alınamaz.",
                   "real": "Kitap dönemi bilgisi: 2008'de yüksek volatilite opsiyon market maker'larının alabildiği spread'i genişletti.",
                   "use": "Bir yatırım komitesi, düzenleyici ya da sosyal ortamda türev kullanımını savunmak için hazır bir argüman listesi.",
                   "hook": "'Faydalı, evrensel, kök değil, geri alınamaz.'"},
            "en": {"intu": "Separate the tool from its use; banning the tool also destroys the useful uses.",
                   "simple": "Useful, open to speculation like everything, not the root cause, cannot be undone.",
                   "real": "Book-era fact: in 2008 high volatility widened the spreads option market makers could charge.",
                   "use": "A ready list of arguments for defending derivatives use to an investment committee, a regulator or socially.",
                   "hook": "'Useful, universal, not the root, irreversible.'"}}),
    dict(id="sot-01-014", t="zorlayici", src="6",
         q=("Bölüm 1'i üç maddede özetle.", "Summarize Chapter 1 in three points."),
         a=("(1) Türevler modern bir icat değil: <b>hisse ve tahvillerden daha uzun bir geçmişleri var</b>. (2) Özellikle büyük borsalarda listelendikten sonra popülerlikleri sürekli arttı. "
            "(3) 'Fazla karmaşıklar' argümanı ne mantıken ne finansal olarak makul.",
            "(1) Derivatives are not a modern invention: they <b>have a longer history than either stocks or bonds</b>. (2) They have consistently gained popularity, particularly since listing on major exchanges. "
            "(3) Arguing that they are 'too complex' is neither logically nor financially sensible."),
         d={"tr": {"intu": "Eski, büyüyen, savunulabilir.",
                   "simple": "Türevler hep vardı ve kalacak.",
                   "use": "Bölümün tamamını tek cümleyle hatırlamak için: Yakup'tan CBOE'ye.",
                   "hook": "'Yakup'tan CBOE'ye: eski, büyüyen, gerekli.'"},
            "en": {"intu": "Old, growing, defensible.",
                   "simple": "Derivatives always existed and will stay.",
                   "use": "To recall the whole chapter in one line: from Jacob to the CBOE.",
                   "hook": "'From Jacob to the CBOE: old, growing, necessary.'"}}),
    dict(id="sot-01-015", t="uygulama", src="1–6",
         q=("Haftalık uygulama: Borsa İstanbul VİOP'ta hisse ve endeks opsiyonlarının ne zaman işleme açıldığını ve bugün hangi dayanaklarda opsiyon listelendiğini resmi kaynaktan bul. "
            "CBOE'nin 1973'teki 16 hisselik başlangıcıyla karşılaştır.",
            "Weekly exercise: find from an official source when Borsa İstanbul VİOP started trading equity and index options and on which underlyings options are listed today. "
            "Compare with the CBOE's 16-stock start in 1973."),
         a=("Açık uçlu. Kaynak: borsaistanbul.com VİOP sözleşme listeleri ve duyuruları. Not al: başlangıç tarihi, dayanak sayısı, opsiyon tipi (Avrupa/Amerikan), uzlaşma şekli. "
            "Sorular: Likidite hangi dayanaklarda yoğunlaşıyor? Bu, Sinclair'in 'ikincil piyasa likiditesi' vurgusuyla nasıl ilişkili?",
            "Open-ended. Source: borsaistanbul.com VİOP contract lists and announcements. Note: start date, number of underlyings, option style (European/American), settlement. "
            "Questions: on which underlyings is liquidity concentrated? How does that relate to Sinclair's emphasis on secondary-market liquidity?"),
         d={"tr": {"intu": "Tarihi kendi piyasana taşı: aynı evrim Türkiye'de de yaşanıyor.",
                   "simple": "VİOP opsiyon geçmişini resmi kaynaktan çıkar.",
                   "use": "Hangi dayanakta gerçekten trade edilebilir likidite olduğunu bilmek için.",
                   "hook": "'CBOE 1973, VİOP ne zaman?'"},
            "en": {"intu": "Bring the history to your own market: the same evolution is happening in Turkey.",
                   "simple": "Pull VİOP's option history from the official source.",
                   "use": "To know which underlyings really have tradeable liquidity.",
                   "hook": "'CBOE 1973, VİOP when?'"}}),
]
