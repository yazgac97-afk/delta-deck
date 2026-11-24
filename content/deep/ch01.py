# Deep-dive layer for Chapter 1. Keys: intu, simple, real, use, sym [(latex, meaning)], steps [..], hook.
# Real-world facts outside the book carry their source in the text.

LIBOR_TR = ("Libor artık yok: USD Libor paneli 30 Haziran 2023'te sona erdi, yerini gecelik SOFR aldı (FCA, 3 Temmuz 2023). "
            "TL'deki karşılığı Borsa İstanbul'un yönettiği, gecelik repo işlemlerinden hesaplanan TLREF (Borsa İstanbul TLREF Kural Seti). "
            "Kitaptaki 'Libor' yerine bugün bunları düşün; mantık aynı.")
LIBOR_EN = ("Libor is gone: the USD Libor panel ended on 30 June 2023 and overnight SOFR replaced it (FCA, 3 July 2023). "
            "The TL counterpart is TLREF, administered by Borsa İstanbul and computed from overnight repo trades (Borsa İstanbul TLREF Rule Set). "
            "Read the book's 'Libor' as these today; the logic is unchanged.")

DEEP = {
    "c01-001": {
        "tr": {
            "intu": "Cebirde 0'ı bir sayıya eklersin, sayı değişmez ama denklemin şekli değişir. Finansta da değeri hep sıfır olan bir kontratı bir pozisyona eklersin: risk aynı kalır, ama nakit akışlarının görünüşü değişir.",
            "simple": "Bugün 'üç ay sonra 100 lira borç alacağım, faizini o günün piyasa faizi ne ise onu ödeyeceğim' diye anlaşırsın. Bu anlaşmanın bugün kimseye kazandırdığı ya da kaybettirdiği bir şey yok: değeri sıfır.",
            "real": LIBOR_TR,
            "use": "Swap'ları üretmenin ana malzemesi: bir tahvile, hisseye ya da riskli tahvile bu 'sıfır'ı ekleyince sırasıyla faiz swapı, equity swap ve CDS çıkar (Bölüm 1, 5).",
            "sym": [["t_0", "anlaşmanın yapıldığı gün (bugün)"], ["t_1", "paranın alındığı gün"], ["t_2", "anapara + faizin ödendiği gün"], ["L_{t_1}", "t<sub>1</sub>'de belirlenen piyasa faizi (bugün bilinmiyor)"]],
            "hook": "Hikâye: Bir terzi ölçünü almadan sana 'ne beden olursan ol, tam o bedende dikerim' diyor. Elbise her zaman tam oturacağı için bugün o sözün ne kârı ne zararı var. Forward Libor kredisi de öyle: faiz her zaman 'tam ölçüde', o günün faizi."},
        "en": {
            "intu": "In algebra you add 0 to a number: the number doesn't change, but the shape of the equation does. In finance you add a contract that is always worth zero to a position: the risk stays the same, but how the cash flows look changes.",
            "simple": "Today you agree: 'in three months I'll borrow 100 and pay whatever the market rate is that day.' Nobody gains or loses from this deal today: it's worth zero.",
            "real": LIBOR_EN,
            "use": "The main ingredient for building swaps: add this 'zero' to a bond, a stock or a defaultable bond and you get an interest rate swap, an equity swap and a CDS respectively (Ch. 1, 5).",
            "sym": [["t_0", "the day the deal is made (today)"], ["t_1", "the day the money is received"], ["t_2", "the day principal + interest are paid"], ["L_{t_1}", "the market rate set at t<sub>1</sub> (unknown today)"]],
            "hook": "Story: a tailor says, without measuring you, 'whatever size you turn out to be, I'll make it exactly that size.' Since the suit always fits, the promise is worth nothing either way today. A forward Libor loan is the same: the rate always 'fits', it's that day's rate."}},
    "c01-002": {
        "tr": {
            "intu": "Diyagram bir zaman çizelgesi: yukarı ok kasana giren para, aşağı ok çıkan para. Kesikli ok 'miktarı bugün bilinmiyor' demek.",
            "steps": ["Yatay zaman eksenini çiz, üstüne \\(t_0,t_1,t_2\\) yaz.", "\\(t_0\\)'a hiçbir şey koyma: anlaşma bedava.", "\\(t_1\\)'e yukarı ok: +100 (borcu aldın).", "\\(t_2\\)'ye aşağı kesikli ok: \\(-100(1+L_{t_1}\\delta)\\) (faiz bugün bilinmiyor, o yüzden kesikli)."],
            "hook": "'Bugün boş, yarın gelir, öbür gün gider': üç kutu, ortası yukarı, sonu aşağı ve kesikli."},
        "en": {
            "intu": "The diagram is a timeline: an up arrow is money coming in, a down arrow money going out. A dashed arrow means 'the amount is unknown today'.",
            "steps": ["Draw the horizontal time axis and mark \\(t_0,t_1,t_2\\).", "Put nothing at \\(t_0\\): the deal costs nothing.", "Up arrow at \\(t_1\\): +100 (you receive the loan).", "Dashed down arrow at \\(t_2\\): \\(-100(1+L_{t_1}\\delta)\\) (the rate is unknown today, hence dashed)."],
            "hook": "'Empty today, in tomorrow, out the day after': three boxes, the middle up, the last down and dashed."}},
    "c01-003": {
        "tr": {
            "intu": "Faiz ne olursa olsun, borcu o faizle iskontoladığında tam aldığın paraya dönersin. Payda ile pay aynı \\(L\\)'yi taşıdığı için sadeleşir.",
            "sym": [["PV_{t_1}", "t<sub>1</sub>'deki bugünkü değer"], ["L_{t_1}", "t<sub>1</sub>'de belirlenen Libor"], ["\\delta", "dönemin yıl cinsinden payı (ör. 3 ay = 1/4)"], ["100", "anapara"]],
            "steps": ["t<sub>2</sub>'deki ödemeyi yaz: \\(100(1+L_{t_1}\\delta)\\).", "Bunu t<sub>1</sub>'e aynı faizle iskontola: \\(\\div(1+L_{t_1}\\delta)\\).", "Pay ve payda sadeleşir → 100.", "t<sub>1</sub>'de 100 alıyorsun, 100 değerinde borç veriyorsun → net sıfır."],
            "real": "Gecelik faizle her gün yenilenen bir mevduatın değeri hep anaparaya eşittir; faiz ne kadar oynarsa oynasın 'faiz riski' yok gibidir. Değişken faizli tahvillerin (FRN) her faiz belirleme gününde par'a dönmesi bu yüzden.",
            "hook": "'Kendi faizinle iskontolanan borç kendine eşittir': ayna karşısında ayna."},
        "en": {
            "intu": "Whatever the rate is, discounting the debt at that same rate brings you back to exactly the money you received. Numerator and denominator carry the same \\(L\\) and cancel.",
            "sym": [["PV_{t_1}", "present value at t<sub>1</sub>"], ["L_{t_1}", "Libor set at t<sub>1</sub>"], ["\\delta", "the period's fraction of a year (e.g., 3 months = 1/4)"], ["100", "principal"]],
            "steps": ["Write the payment at t<sub>2</sub>: \\(100(1+L_{t_1}\\delta)\\).", "Discount it to t<sub>1</sub> at the same rate: \\(\\div(1+L_{t_1}\\delta)\\).", "Numerator and denominator cancel → 100.", "At t<sub>1</sub> you receive 100 and owe something worth 100 → net zero."],
            "real": "A deposit rolled every day at the overnight rate is always worth its principal; however the rate moves, there's essentially no 'rate risk'. That's why floating rate notes (FRNs) return to par on every reset date.",
            "hook": "'A debt discounted at its own rate equals itself': a mirror facing a mirror."}},
    "c01-004": {
        "tr": {
            "intu": "Değeri her durumda sıfır olan bir şeyin oynaklığı da sıfırdır. Bu yüzden onu bir pozisyona eklemek riski değiştirmez.",
            "use": "Risk yöneticisine 'bu kontratı ekledim ama risk profilin değişmedi' diyebilmenin garantisi. Swap'lar bu sayede dayanak varlıkla aynı piyasa riskini taşır.",
            "real": "Bir şirket tahvil almak yerine faiz swapına girdiğinde faiz riski tahvilinkine çok yakındır ama bilançosunda tahvil görünmez; risk aynı, görünüş farklı.",
            "hook": "'Sıfırın sallanması da sıfırdır': sıfırı ne kadar sallarsan salla sıfır kalır."},
        "en": {
            "intu": "Something worth zero in every state also has zero volatility. So adding it to a position doesn't change the risk.",
            "use": "The guarantee that lets you tell a risk manager 'I added this contract but your risk profile didn't change.' That's why swaps carry the same market risk as the underlying.",
            "real": "When a company enters an interest rate swap instead of buying a bond, its rate risk is very close to the bond's, but no bond shows up on its balance sheet: same risk, different look.",
            "hook": "'Shaking a zero still gives zero': however hard you shake it, it stays zero."}},
    "c01-005": {
        "tr": {
            "intu": "Yıllık faizi dönemin uzunluğuyla ölçeklemenin katsayısı. Yıllık %8 faiz 3 ay için %8 × 1/4 = %2 eder.",
            "sym": [["\\delta", "gün sayısı / yıl gün sayısı"], ["30/360", "her ay 30, yıl 360 gün sayılır"]],
            "real": "Gün sayım kuralı piyasaya göre değişir. Örneğin TLREF yıllık bazda ve 'actual/365' ile ifade ediliyor (Borsa İstanbul TLREF Kural Seti); ABD para piyasalarında ACT/360 yaygın. Aynı yıllık faiz, farklı gün sayımıyla farklı TL tutarı verir.",
            "steps": ["Dönemin gün sayısını bul (30/360'ta 3 ay = 90).", "Yıl gün sayısına böl: 90/360 = 0.25.", "Faiz tutarı = yıllık faiz × δ × anapara."],
            "hook": "δ = 'dilim': yıllık pastadan kesilen dilim."},
        "en": {
            "intu": "The factor that scales an annual rate to the length of the period. 8% a year for 3 months is 8% × 1/4 = 2%.",
            "sym": [["\\delta", "number of days / days in the year"], ["30/360", "every month counts as 30 days, the year as 360"]],
            "real": "Day-count conventions differ by market. TLREF, for example, is expressed annually on an 'actual/365' basis (Borsa İstanbul TLREF Rule Set); ACT/360 is common in US money markets. The same annual rate gives different amounts under different day counts.",
            "steps": ["Find the number of days in the period (90 for 3 months in 30/360).", "Divide by days in the year: 90/360 = 0.25.", "Interest amount = annual rate × δ × principal."],
            "hook": "δ = 'slice': the slice cut from the annual pie."}},
    "c01-006": {
        "tr": {
            "intu": "Par tahvil, kuponu tam piyasa faizine eşit olan tahvildir; bu yüzden fiyatı tam 100'dür. Kupon da anapara da aynı faizle iskontolanınca 100'e döner.",
            "sym": [["r_{t_0}", "t<sub>0</sub>'da bilinen sabit kupon oranı"], ["\\delta", "dönem payı"], ["100", "nominal (par)"]],
            "steps": ["Vadede alacağın: kupon \\(r\\delta100\\) + anapara 100.", "Bugüne \\((1+r\\delta)\\) ile iskontola.", "\\(\\frac{(1+r\\delta)100}{1+r\\delta}=100\\)."],
            "real": "Hazine yeni tahvil ihraç ederken kuponu genelde piyasa getirisine yakın seçer ki tahvil par civarında satılsın.",
            "hook": "Libor kredisiyle aynı denklem, sadece faiz sabit: biri 'kaygan', biri 'çivili'."},
        "en": {
            "intu": "A par bond is one whose coupon equals the market rate, so its price is exactly 100. Coupon and principal discounted at the same rate return to 100.",
            "sym": [["r_{t_0}", "fixed coupon rate known at t<sub>0</sub>"], ["\\delta", "period fraction"], ["100", "face (par)"]],
            "steps": ["At maturity you get: coupon \\(r\\delta100\\) + principal 100.", "Discount to today with \\((1+r\\delta)\\).", "\\(\\frac{(1+r\\delta)100}{1+r\\delta}=100\\)."],
            "real": "When a treasury issues a new bond it usually sets the coupon close to the market yield so the bond sells near par.",
            "hook": "The same equation as the Libor loan, just with a fixed rate: one is 'floating', the other 'nailed down'."}},
    "c01-007": {
        "tr": {
            "intu": "Bir tahvili gerçekten satın almak 'eşyayı eve getirmek' gibi: para lazım, kayıt lazım, bilançoda yer kaplar, vergisi var.",
            "simple": "Tahvil almak = nakit bul + tescil et + bilançoda taşı + kredi riskini üstlen. Swap = aynı faiz riskini nakitsiz ve bilançosuz al.",
            "use": "Bu dört sakınca swap piyasasının neden bu kadar büyüdüğünü açıklar: aynı riski daha ucuz ve pratik almak.",
            "real": "Bir yatırım fonu faiz görüşünü uygulamak için milyarlarca liralık tahvil almak yerine faiz swapı ya da vadeli işlem kullanabilir; nakit başka işe kalır.",
            "hook": "'NKBK': Nakit, Kayıt, Bilanço, Kredi. Tahvil almanın dört yükü."},
        "en": {
            "intu": "Actually buying a bond is like 'bringing the goods home': you need cash, registration, it takes up balance sheet space, it gets taxed.",
            "simple": "Buying a bond = find cash + register it + carry it on the balance sheet + bear the credit risk. A swap = take the same rate risk without cash or balance sheet.",
            "use": "These four drawbacks explain why the swap market grew so large: the same risk, cheaper and more practical.",
            "real": "A fund wanting to act on a rate view can use an interest rate swap or futures instead of buying billions of bonds; the cash stays free for other uses.",
            "hook": "'CRBC': Cash, Registration, Balance sheet, Credit. The four burdens of buying a bond."}},
    "c01-008": {
        "tr": {
            "intu": "Tahvili forward alırsan t<sub>1</sub>'de 100 ödersin; Libor kredisi t<sub>1</sub>'de sana 100 verir. Bu iki 100 birbirini götürür, geriye sadece faizler kalır: sabit al, değişken öde.",
            "steps": ["Tahvil: t<sub>1</sub>'de −100, t<sub>2</sub>'de \\(+100(1+r\\delta)\\).", "Libor kredisi: t<sub>1</sub>'de +100, t<sub>2</sub>'de \\(-100(1+L\\delta)\\).", "Topla: t<sub>1</sub>'de 0; t<sub>2</sub>'de \\(100\\delta(r-L)\\).", "Bu, sabit \\(r\\) alıp değişken \\(L\\) ödeyen faiz swapıdır."],
            "real": "Bankalar sabit faizli kredi verip mevduatla (değişken) fonlandığında tam ters pozisyondadır; bu riski sabit öde/değişken al swapıyla kapatırlar.",
            "hook": "'Tahvil + borç = swap': tahvili borçla alırsan anaparalar ölür, sadece faiz farkı yaşar."},
        "en": {
            "intu": "Buying the bond forward, you pay 100 at t<sub>1</sub>; the Libor loan gives you 100 at t<sub>1</sub>. The two 100s cancel, only interest remains: receive fixed, pay floating.",
            "steps": ["Bond: −100 at t<sub>1</sub>, \\(+100(1+r\\delta)\\) at t<sub>2</sub>.", "Libor loan: +100 at t<sub>1</sub>, \\(-100(1+L\\delta)\\) at t<sub>2</sub>.", "Add: 0 at t<sub>1</sub>; \\(100\\delta(r-L)\\) at t<sub>2</sub>.", "That's an interest rate swap receiving fixed \\(r\\), paying floating \\(L\\)."],
            "real": "A bank lending at fixed rates and funding with (floating) deposits has exactly the opposite position; it closes this risk with a pay-fixed/receive-floating swap.",
            "hook": "'Bond + loan = swap': buy the bond with borrowed money and the principals die, only the rate difference lives."}},
    "c01-009": {
        "tr": {
            "intu": "Swap, tahvilin 'faiz kısmını' tahvilin kendisi olmadan sunar. Kaybolan şeyler nakit ve bilanço yükü; kalan şey faiz riski.",
            "use": "Hazine birimleri ve fonlar faiz pozisyonunu ayarlamak için en çok bunu kullanır.",
            "real": "Bir şirket sabit faizli borcunu değişkene çevirmek isterse borcu kapatıp yeniden borçlanmaz; tek bir faiz swapı imzalar.",
            "hook": "'Kek yok, kremasını al': tahvilin kendisi yok, faiz getirisi var."},
        "en": {
            "intu": "A swap offers a bond's 'rate part' without the bond itself. What disappears is the cash and balance sheet burden; what stays is the rate risk.",
            "use": "Treasury desks and funds use this most to adjust rate positions.",
            "real": "A company wanting to turn fixed-rate debt into floating doesn't repay and re-borrow; it signs a single interest rate swap.",
            "hook": "'No cake, just the icing': no bond, but its interest return."}},
    "c01-010": {
        "tr": {
            "intu": "Hisseyi borçla alırsan, hisse getirisini alıp faizi ödersin. Anapara alışverişini atınca kalan şey tam bir equity swap.",
            "steps": ["Hisseyi forward al: t<sub>1</sub>'de −100, t<sub>2</sub>'de \\(100+\\Delta S\\).", "Libor kredisi ekle: t<sub>1</sub>'de +100, t<sub>2</sub>'de \\(-100(1+L\\delta)\\).", "Net t<sub>2</sub>: \\(\\Delta S-100L\\delta\\) → hisse getirisini al, Libor öde."],
            "real": "Hedge fonlar ve yurtdışı yatırımcılar bir ülkenin hisselerine doğrudan sahip olmadan, aracı kurumla equity swap/total return swap yaparak aynı getiriyi alabilir.",
            "use": "Hisseye sahip olmadan hisse riski almak: yasal kısıt, vergi ya da operasyonel nedenlerle.",
            "hook": "'Hisseyi kirala': getirisi senin, kirası Libor."},
        "en": {
            "intu": "If you buy the stock with borrowed money you receive the stock's return and pay interest. Drop the principal exchange and what remains is exactly an equity swap.",
            "steps": ["Buy the stock forward: −100 at t<sub>1</sub>, \\(100+\\Delta S\\) at t<sub>2</sub>.", "Add a Libor loan: +100 at t<sub>1</sub>, \\(-100(1+L\\delta)\\) at t<sub>2</sub>.", "Net at t<sub>2</sub>: \\(\\Delta S-100L\\delta\\) → receive the stock return, pay Libor."],
            "real": "Hedge funds and foreign investors can get the same return on a country's stocks without owning them, through an equity swap/total return swap with a broker.",
            "use": "Taking equity risk without owning the shares: for legal, tax or operational reasons.",
            "hook": "'Rent the stock': its return is yours, the rent is Libor."}},
    "c01-011": {
        "tr": {
            "intu": "Bazı hisseleri alman yasak, bazılarını almak pahalı ya da zor. Swap bu kapıları aşmanın yolu.",
            "real": "Kitabın örneği: Şanghay'da işlem gören Çin A hisselerini yalnızca izinli yabancı kurumlar alabiliyordu (kitap dönemi). Diğer yatırımcılar bu hisselerin getirisine swap ya da benzeri ürünlerle erişti.",
            "use": "Erişimi kısıtlı piyasalara sentetik erişim.",
            "hook": "'Kapı kilitliyse pencereden': yasak hisseye swap penceresinden gir."},
        "en": {
            "intu": "Some stocks you're not allowed to buy, others are expensive or hard to buy. A swap is the way around those doors.",
            "real": "The book's example: Chinese A-shares traded in Shanghai could be bought only by authorized foreign institutions (book era). Other investors accessed their returns through swaps or similar products.",
            "use": "Synthetic access to restricted markets.",
            "hook": "'If the door is locked, use the window': enter the forbidden stock through the swap window."}},
    "c01-012": {
        "tr": {
            "intu": "Hisse swapı formülü, sahip olmanın ek bir getirisi ya da maliyeti olmadığını varsayar. Emtiada depolama maliyeti ve 'elde tutmanın faydası' (convenience yield) bunu bozar.",
            "real": "Petrol rafinerisi stokta ham petrol tutmaktan fayda sağlar (üretim durmaz): bu convenience yield'dir. Altın depolamak ise kasa ve sigorta maliyeti getirir.",
            "sym": [["\\text{convenience yield}", "malı fiziken elde tutmanın getirisi (temettünün emtiadaki karşılığı)"]],
            "hook": "Emtia = 'temettüsüz, kirasız ev' olursa hisse gibi davranır; ama gerçek evler kira (convenience) getirir ve aidat (depolama) ister."},
        "en": {
            "intu": "The equity swap formula assumes ownership has no extra return or cost. In commodities, storage costs and the 'benefit of holding' (convenience yield) break that.",
            "real": "A refinery benefits from holding crude in stock (production doesn't stop): that's convenience yield. Storing gold, on the other hand, costs vault and insurance fees.",
            "sym": [["\\text{convenience yield}", "the return to physically holding the good (the commodity counterpart of a dividend)"]],
            "hook": "A commodity behaves like a stock only if it's 'a house with no rent and no fees'; real houses yield rent (convenience) and charge fees (storage)."}},
    "c01-013": {
        "tr": {
            "intu": "Riskli tahvili borçla al, faiz riskini swapla sat: geriye sadece 'şirket batarsa kaybederim, batmazsa prim kazanırım' kalır. Bu tam olarak koruma satmaktır.",
            "steps": ["Riskli par tahvil: kupon \\(c\\), temerrütte kayıp.", "Libor kredisiyle fonla → anaparalar gider.", "Sabit \\(s\\) öde / Libor al swapı ekle → faiz riski gider.", "Kalan: her dönem \\(c-s\\) al; temerrütte zararı öde = CDS satışı."],
            "real": "Türkiye'nin 5 yıllık CDS'i, piyasanın Türkiye'nin kredi riskini nasıl fiyatladığının gündelik göstergesi olarak haberlerde sıkça geçer.",
            "use": "Kredi riskini tahvilin kendisinden ayırıp tek başına alınıp satılabilir hale getirmek.",
            "hook": "'Tahvilden faizi ve parayı çıkar, korku kalır': CDS saf temerrüt korkusudur."},
        "en": {
            "intu": "Buy the defaultable bond with borrowed money, sell its rate risk with a swap: what remains is 'I lose if the company fails, earn a premium if it doesn't.' That's exactly selling protection.",
            "steps": ["Defaultable par bond: coupon \\(c\\), loss on default.", "Fund it with a Libor loan → principals go away.", "Add a pay-fixed \\(s\\) / receive-Libor swap → rate risk goes away.", "What remains: receive \\(c-s\\) each period; pay the loss on default = selling a CDS."],
            "real": "Turkey's 5-year CDS is frequently cited in the news as the everyday gauge of how markets price Turkey's credit risk.",
            "use": "Separating credit risk from the bond itself so it can be bought and sold on its own.",
            "hook": "'Take the interest and the money out of the bond, the fear remains': a CDS is pure default fear."}},
    "c01-014": {
        "tr": {
            "intu": "Riskli şirket, risksiz swap oranından fazla kupon ödemek zorunda; aradaki fark temerrüt riskinin bedeli.",
            "sym": [["cds_{t_0}", "CDS spread'i (yıllık prim oranı)"], ["c_{t_0}", "riskli par tahvilin kuponu"], ["s_{t_0}", "aynı vadeli swap oranı"]],
            "simple": "Şirket %9 öderken risksiz oran %7 ise, 2 puanlık fark 'bu şirket batabilir' korkusunun fiyatı.",
            "hook": "'Kupon eksi swap = korku primi'."},
        "en": {
            "intu": "A risky company must pay a coupon above the risk-free swap rate; the difference is the price of default risk.",
            "sym": [["cds_{t_0}", "CDS spread (annual premium rate)"], ["c_{t_0}", "coupon of the defaultable par bond"], ["s_{t_0}", "swap rate of the same maturity"]],
            "simple": "If the company pays 9% while the risk-free rate is 7%, the 2-point gap is the price of the fear 'this company could fail'.",
            "hook": "'Coupon minus swap = fear premium'."}},
    "c01-015": {
        "tr": {
            "intu": "Riskli tahvili gerçekten almak iki ek dert getirir: alıcısını bulamayabilirsin (likidite) ve açığa satamayabilirsin.",
            "real": "Pek çok şirket tahvili ihraç edildikten sonra neredeyse hiç el değiştirmez; bu yüzden kredi riski almak isteyenler çoğu zaman CDS'i tercih eder.",
            "hook": "'Kurumsal tahvil = tek yönlü sokak': girmek kolay, çıkmak zor."},
        "en": {
            "intu": "Actually buying a defaultable bond brings two extra headaches: you may not find a buyer (liquidity) and you may not be able to short it.",
            "real": "Many corporate bonds barely change hands after issuance; that's why those wanting credit exposure often prefer CDS.",
            "hook": "'Corporate bond = one-way street': easy to enter, hard to exit."}},
    "c01-016": {
        "tr": {
            "intu": "Ters mühendislik: karmaşık bir ürünü al, nakit akışlarını basit parçalara ayır, her parçanın fiyatını bul, topla.",
            "steps": ["Ürünün nakit akış diyagramını çiz.", "Akışları bilinen parçalara böl (tahvil, Libor kredisi, swap, opsiyon).", "Her parçanın piyasa fiyatını bul.", "Toplam = ürünün adil fiyatı; fark varsa arbitraj ya da marj."],
            "use": "Bir bankanın sana sattığı yapılandırılmış ürünün gerçek maliyetini anlamak.",
            "hook": "'Lego'yu sök, parçaları say, kutunun fiyatını bul'."},
        "en": {
            "intu": "Reverse engineering: take a complex product, split its cash flows into simple pieces, price each piece, add them up.",
            "steps": ["Draw the product's cash flow diagram.", "Split the flows into known pieces (bond, Libor loan, swap, option).", "Find each piece's market price.", "Sum = the product's fair price; a gap means arbitrage or margin."],
            "use": "Understanding the true cost of a structured product a bank sells you.",
            "hook": "'Take the Lego apart, count the bricks, find the box's price'."}},
    "c01-017": {
        "tr": {
            "intu": "Kredi limiti (credit line), bir bankanın diğerine 'sana en fazla şu kadar borç veririm' dediği tavan. Dolunca para yok.",
            "real": "Kitabın vakası 1990'ların sonu Japon bankaları: güven azalınca diğer bankalar onlara USD limiti açmadı, 'Japan premium' denen ek maliyet doğdu.",
            "hook": "'Kapı açık ama içeri alınmıyorsun': piyasa var, ama senin limitin yok."},
        "en": {
            "intu": "A credit line is the ceiling one bank sets: 'I'll lend you at most this much.' When it's full, no money.",
            "real": "The book's case is late-1990s Japanese banks: as confidence fell, other banks wouldn't open USD lines to them and an extra cost known as the 'Japan premium' emerged.",
            "hook": "'The door is open but you're not let in': the market exists, but your line doesn't."}},
    "c01-018": {
        "tr": {
            "intu": "Dolar borç bulamıyorsan, bulabildiğin para biriminde borçlan, onu dolara çevir ve vadede geri çevirmeyi bugünden forward'la sabitle. Toplam akış dolar kredisinin aynısı.",
            "steps": ["Yurtiçinde yen borçlan.", "Yenleri spot piyasada satıp USD 100 al.", "Vadede ödeyeceğin yen borcu + faiz kadar yeni bugünden forward'la al (karşılığında USD öde).", "Net: bugün +USD 100, vadede −USD (100 + faiz) = sentetik USD kredisi."],
            "real": "Dolar likiditesi sıkıştığında bankalar yerel para + FX swap ile dolar fonlaması sağlar; bu, Japon bankasının yaptığının aynısıdır.",
            "use": "Doğrudan erişemediğin para biriminde fonlama.",
            "hook": "'Kendi dilinde borçlan, çevirmenle konuş': forward senin çevirmenin."},
        "en": {
            "intu": "If you can't borrow dollars, borrow in a currency you can get, convert it to dollars, and lock in today the reverse conversion at maturity with a forward. The total flow is the same as a dollar loan.",
            "steps": ["Borrow yen domestically.", "Sell the yen spot for USD 100.", "Buy forward today the yen needed at maturity for the yen loan + interest (paying USD).", "Net: +USD 100 today, −USD (100 + interest) at maturity = a synthetic USD loan."],
            "real": "When dollar liquidity tightens, banks fund in dollars through local currency + FX swaps; that's exactly what the Japanese bank did.",
            "use": "Funding in a currency you can't access directly.",
            "hook": "'Borrow in your own language and talk through an interpreter': the forward is your interpreter."}},
    "c01-019": {
        "tr": {
            "intu": "Gerçek krediyi veren banka 100 doları riske atar. Sentetikte sadece forward'ın piyasa değeri risktedir; bu çok daha küçük bir tutar.",
            "simple": "Kredi: 'paramı geri alamazsam 100 kaybederim'. Forward: 'kur oynarsa ve karşı taraf batarsa sadece aradaki farkı kaybederim'.",
            "use": "Bankanın daha az sermaye ayırarak aynı müşteriye hizmet vermesi.",
            "hook": "'Bütün pastayı değil, kenardaki kırıntıyı riske at'."},
        "en": {
            "intu": "A bank making a real loan puts 100 dollars at risk. In the synthetic only the forward's market value is at risk; that's a much smaller amount.",
            "simple": "Loan: 'if I don't get my money back I lose 100.' Forward: 'if the rate moves and the counterparty fails, I lose only the difference.'",
            "use": "Letting a bank serve the same client while holding less capital.",
            "hook": "'Risk the crumbs at the edge, not the whole cake'."}},
    "c01-020": {
        "tr": {
            "intu": "Sentetik kredi gerçek krediyle aynı nakit akışını verse de hukuki, düzenleyici ve muhasebe sonuçları farklı.",
            "use": "Aynı ekonomik sonuca farklı yollarla ulaşmanın düzenleme, sermaye ve vergi avantajlarını seçmek.",
            "hook": "'Aynı yemek, farklı tabak': nakit akışı aynı, etiketler farklı."},
        "en": {
            "intu": "Even though a synthetic loan gives the same cash flows as a real loan, its legal, regulatory and accounting consequences differ.",
            "use": "Choosing among the regulatory, capital and tax advantages of reaching the same economic outcome in different ways.",
            "hook": "'Same meal, different plate': same cash flows, different labels."}},
    "c01-021": {
        "tr": {
            "intu": "Vergi idaresi 'zararını sırf vergi için realize edip ertesi gün aynı hisseyi geri aldın' dediğinde o zararı kabul etmez.",
            "real": "ABD'de wash-sale kuralı (kitabın örneği) zarardaki menkulün satışından önceki ve sonraki kısa bir dönem içinde aynı menkulün geri alınmasını hedefler. Kuralların ayrıntısı ülkeye göre değişir; Türkiye'deki uygulamayı güncel vergi mevzuatından kontrol et.",
            "hook": "'Çamaşırı yıkayıp aynı kirli gömleği giymek': vergi idaresi bunu temizlik saymaz."},
        "en": {
            "intu": "When the tax authority sees 'you realized a loss just for tax and bought the same stock back the next day,' it disallows that loss.",
            "real": "The US wash-sale rule (the book's example) targets buying back the same security within a short window around the sale of a loss-making position. Details vary by country; check current tax law for practice in Turkey.",
            "hook": "'Washing the shirt and putting the same dirty shirt back on': the tax authority doesn't count that as cleaning."}},
    "c01-022": {
        "tr": {
            "intu": "Aynı strike'lı call satıp put alırsan, fiyat ne yöne giderse gitsin hisseyi strike'tan satmış gibi olursun: sentetik açığa satış.",
            "steps": ["Kısa call: fiyat yükselirse hisseyi K'dan teslim edersin.", "Uzun put: fiyat düşerse hisseyi K'dan satarsın.", "İki durumda da vadede hisseyi K'dan satmış olursun = kısa hisse (forward)."],
            "real": "Put-call parity'nin en sade hali; opsiyon piyasası olan her yerde (VİOP dahil) bu kombinasyon sentetik vadeli işlem yaratır.",
            "hook": "'Call'u ver, put'u al, hisseyi sat': CV-PA-HS."},
        "en": {
            "intu": "Sell a call and buy a put with the same strike: whichever way the price goes, you've effectively sold the stock at the strike — a synthetic short.",
            "steps": ["Short call: if the price rises you deliver the stock at K.", "Long put: if the price falls you sell the stock at K.", "Either way, at expiry you've sold the stock at K = a short stock (forward)."],
            "real": "The simplest form of put-call parity; anywhere options trade (including VİOP) this combination creates a synthetic futures position.",
            "hook": "'Give the call, take the put, sell the stock'."}},
    "c01-023": {
        "tr": {
            "intu": "Elindeki zarardaki hisseyi satmadan zararı realize etmek için ikinci bir hisse alıp opsiyonlarla piyasa riskini sıfırlarsın; vadede hangi hissenin teslim edileceğini opsiyonlar belirler.",
            "steps": ["Z'yi 100'den almışsın, şimdi 50.", "50'den ikinci bir Z al.", "Strike 50, vadesi yıl sonu: call sat + put al → elindeki Z'lerden biri için sentetik satış.", "Vadede opsiyon kullanılınca maliyeti 100 olan ilk Z 50'den teslim edilir → 50 zarar realize olur, piyasada hâlâ bir Z'n var."],
            "use": "Kitabın vergi mühendisliği örneği; amacı yöntemi göstermek. Gerçek hayatta vergi mevzuatı ve 'özün önceliği' ilkeleri bu tür işlemleri sınırlayabilir.",
            "hook": "'İkiz al, eskisini opsiyonla gönder'."},
        "en": {
            "intu": "To realize a loss without selling the losing stock, buy a second share and neutralize market risk with options; the options decide which share is delivered at expiry.",
            "steps": ["You bought Z at 100, it's now 50.", "Buy a second Z at 50.", "Strike 50, expiring at year-end: sell a call + buy a put → a synthetic sale of one of your Z's.", "At expiry the option is exercised and the first Z (cost 100) is delivered at 50 → a 50 loss is realized, and you still hold one Z."],
            "use": "The book's tax engineering example; its purpose is to show the method. In real life, tax law and 'substance over form' principles can limit such trades.",
            "hook": "'Buy the twin, send the old one away with options'."}},
    "c01-024": {
        "tr": {
            "intu": "Strateji piyasa riskini sıfırlar, maliyeti komisyonlar; ama risk tamamen yok olmaz: karşı taraf ve operasyonel risk kalır.",
            "hook": "'Risksiz' finansta hep yıldızlıdır: piyasa riski yok, karşı taraf riski var."},
        "en": {
            "intu": "The strategy neutralizes market risk at the cost of commissions; but risk doesn't vanish entirely: counterparty and operational risk remain.",
            "hook": "'Risk-free' in finance always has an asterisk: no market risk, but counterparty risk."}},
    "c01-025": {
        "tr": {
            "intu": "Kitap boyunca sen müşteri değil, ürünü üreten bankacısın. Bu bakış, her ürünü 'nasıl üretirim, nasıl hedge ederim' sorusuyla okumanı sağlar.",
            "use": "Yapılandırılmış ürün masasında ya da hazine biriminde düşünme biçimi.",
            "hook": "'Mutfaktasın, salonda değil': yemeği yiyen değil, pişiren sensin."},
        "en": {
            "intu": "Throughout the book you're not the client but the banker who manufactures the product. This view makes you read every product through 'how do I make it, how do I hedge it'.",
            "use": "The way of thinking on a structured products desk or in a treasury unit.",
            "hook": "'You're in the kitchen, not the dining room': you cook the meal, you don't eat it."}},
    "c01-026": {
        "tr": {
            "intu": "Trader'ın kasası boş; her pozisyonu borçla fonlar. Değeri sıfır başlayan bir kontrat fonlama gerektirmez.",
            "real": "Vadeli işlem ve swap'lar başlangıçta sıfır değerlidir; sadece teminat yatırılır. Bu yüzden VİOP vadelileri ve swap'lar nakit tahvil/hisseden çok daha likittir.",
            "hook": "'Cüzdanı boş adamın en sevdiği şey bedava başlayan iş'."},
        "en": {
            "intu": "The trader's till is empty; every position is funded with borrowed money. A contract that starts at zero value needs no funding.",
            "real": "Futures and swaps start at zero value; only margin is posted. That's why VİOP futures and swaps are much more liquid than cash bonds/stocks.",
            "hook": "'The man with an empty wallet loves a deal that starts free'."}},
    "c01-027": {
        "tr": {
            "intu": "Volatiliteden para kazanmak için biri düz (doğrusal), biri kıvrımlı (dışbükey) iki enstrüman lazım. Kıvrımlıyı tutup düzle hedge edince salınımlar paraya dönüşür.",
            "real": "VİOP'ta bir hisse opsiyonu (dışbükey) ve aynı hissenin vadelisi (doğrusal) bu ikiliye örnek.",
            "sym": [["F_t", "doğrusal enstrümanın fiyatı (ör. vadeli)"], ["C(F_t)", "F'ye bağlı dışbükey enstrümanın fiyatı (ör. opsiyon)"]],
            "hook": "'Düz cetvel + kavisli cetvel': aradaki boşluk volatilite."},
        "en": {
            "intu": "To make money from volatility you need two instruments, one straight (linear) and one curved (convex). Hold the curved one and hedge with the straight one, and oscillations turn into cash.",
            "real": "On VİOP, a single-stock option (convex) and the same stock's futures (linear) are an example of this pair.",
            "sym": [["F_t", "price of the linear instrument (e.g., futures)"], ["C(F_t)", "price of the convex instrument depending on F (e.g., an option)"]],
            "hook": "'Straight ruler + curved ruler': the gap between them is volatility."}},
    "c01-028": {
        "tr": {
            "intu": "Dışbükey enstrümanı al, eğimi kadar doğrusal enstrümanı aç sat. Fiyat yükselince eğim artar → fazladan sat (yüksekten). Fiyat düşünce eğim azalır → geri al (düşükten). Otomatik 'yüksekten sat, düşükten al'.",
            "steps": ["\\(t_0\\)'da 1 birim \\(C(F)\\) al.", "\\(D_0\\) (eğim) kadar F sat → delta-nötr.", "F yükselip eğim \\(D_1\\)'e çıkınca ek \\(D_1-D_0\\) birim sat.", "F geri düşünce bu ek birimleri geri al.", "Her tur küçük bir kâr bırakır."],
            "simple": "Dalgalı denizde kürek çekmeden ilerleyen bir tekne: her dalga seni biraz ileri iter.",
            "hook": "'Kıvrım satar, düzlük alır': eğri yükseldikçe satarsın, indikçe alırsın."},
        "en": {
            "intu": "Buy the convex instrument, short the linear one in the amount of its slope. When the price rises the slope rises → sell more (high). When it falls the slope falls → buy back (low). An automatic 'sell high, buy low'.",
            "steps": ["Buy 1 unit of \\(C(F)\\) at \\(t_0\\).", "Sell \\(D_0\\) (the slope) of F → delta-neutral.", "When F rises and the slope goes to \\(D_1\\), sell an extra \\(D_1-D_0\\) units.", "When F falls back, buy these extra units back.", "Each round leaves a small profit."],
            "simple": "A boat moving on a choppy sea without rowing: every wave pushes it a little forward.",
            "hook": "'The curve sells, the line buys': you sell as the curve rises and buy as it falls."}},
    "c01-029": {
        "tr": {
            "intu": "Yüksek fiyatta \\(D_1-D_0\\) birim sattın, düşük fiyatta geri aldın; kazanç = birim sayısı × fiyat farkı.",
            "sym": [["D_0", "başlangıç fiyatında dışbükey enstrümanın eğimi"], ["D_1", "yüksek fiyattaki eğim"], ["F^0,\\ F^1", "düşük ve yüksek fiyat"]],
            "steps": ["\\(F^1\\)'de ek \\(D_1-D_0\\) birim sat.", "\\(F^0\\)'a dönünce geri al.", "Kazanç \\((D_1-D_0)(F^1-F^0)\\).", "Dışbükeylik \\(D_1\\gt D_0\\) demek; \\(F^1\\gt F^0\\) → çarpım pozitif."],
            "simple": "100'den 110'a çıkan fiyatta eğim 0.5'ten 0.7'ye çıkarsa: 0.2 × 10 = 2 kazanç (her tur).",
            "hook": "'Eğim farkı × fiyat farkı': iki farkın çarpımı, ikisi de pozitif."},
        "en": {
            "intu": "You sold \\(D_1-D_0\\) units at the high price and bought them back at the low price; gain = number of units × price difference.",
            "sym": [["D_0", "slope of the convex instrument at the starting price"], ["D_1", "slope at the high price"], ["F^0,\\ F^1", "the low and high price"]],
            "steps": ["At \\(F^1\\) sell an extra \\(D_1-D_0\\) units.", "Buy them back when back at \\(F^0\\).", "Gain \\((D_1-D_0)(F^1-F^0)\\).", "Convexity means \\(D_1\\gt D_0\\); \\(F^1\\gt F^0\\) → the product is positive."],
            "simple": "If the price goes from 100 to 110 and the slope from 0.5 to 0.7: 0.2 × 10 = 2 gain (per round).",
            "hook": "'Slope gap × price gap': the product of two gaps, both positive."}},
    "c01-030": {
        "tr": {
            "intu": "Kazanç fiyatın nereye gittiğine değil, ne kadar salındığına bağlı. Yönü bilmene gerek yok; hareketi bilmen yeter.",
            "real": "Opsiyon trader'ları bu yüzden 'yön' değil 'volatilite' alıp satar: gerçekleşen volatiliteyi opsiyonun ima ettiğinden yüksek bekliyorlarsa opsiyon alıp delta hedge ederler.",
            "hook": "'Pusulaya değil, deprem ölçere bak'."},
        "en": {
            "intu": "The gain depends not on where the price goes but on how much it oscillates. You don't need to know the direction, only the movement.",
            "real": "That's why option traders trade 'volatility', not 'direction': if they expect realized volatility above what the option implies, they buy options and delta hedge.",
            "hook": "'Look at the seismograph, not the compass'."}},
    "c01-031": {
        "tr": {
            "intu": "Kitabın üç aracı: 'sıfırı ekle' (swap mühendisliği), 'parçalara ayır ve yeniden kur' (sentetik/ters mühendislik), 'eğriyi düzle hedge et' (volatilite).",
            "hook": "'Ekle – Ayır – Salla': sıfırı ekle, ürünü ayır, volatiliteyi salınımla kazan."},
        "en": {
            "intu": "The book's three tools: 'add the zero' (swap engineering), 'take apart and rebuild' (synthetics/reverse engineering), 'hedge the curve with the line' (volatility).",
            "hook": "'Add – Split – Swing': add the zero, split the product, earn volatility from the swings."}},
    "c01-032": {
        "tr": {
            "intu": "Tek formül: Varlık + Libor kredisi = 'varlığın getirisini al, Libor öde' swapı.",
            "hook": "'Her varlık + sıfır = swap'."},
        "en": {
            "intu": "One formula: Asset + Libor loan = a swap 'receive the asset's return, pay Libor'.",
            "hook": "'Every asset + zero = a swap'."}},
    "c01-033": {
        "tr": {
            "intu": "İşaretleri ters çevir: tahvili satıp parayı Libor'la yatırırsan sabit öder, değişken alırsın.",
            "real": "Sabit faizli kredi portföyü olan bir banka faiz artışından korunmak için tam bu pozisyonu (payer swap) alır.",
            "hook": "'Ayna': her ok yön değiştirir, alıcı swap ödeyici olur."},
        "en": {
            "intu": "Flip the signs: if you sell the bond and deposit the money at Libor, you pay fixed and receive floating.",
            "real": "A bank with a fixed-rate loan book takes exactly this position (a payer swap) to protect against rising rates.",
            "hook": "'Mirror': every arrow flips, the receiver swap becomes a payer swap."}},
    "c01-034": {
        "tr": {
            "intu": "Japon bankanın tarifi her ülke için geçerli: bulabildiğin parayla borçlan, çevir, geri çevirmeyi forward'la sabitle.",
            "real": "Türk bankalarının döviz fonlamasında TL karşılığı yapılan FX swap ve forward işlemleri bu mantığın günlük uygulaması. Güncel tutarları TCMB verilerinden kontrol et.",
            "steps": ["TL borçlan.", "TL'yi spot satıp USD al.", "Vadede TL borcu + faiz kadar TL'yi bugünden forward'la al (USD öde).", "Net: sentetik USD kredisi; maliyet = TL faizi ile forward kurun ima ettiği USD faizi."],
            "hook": "'Yen yerine TL koy, tarif aynı'."},
        "en": {
            "intu": "The Japanese bank's recipe works for any country: borrow in the money you can get, convert it, lock in the reverse conversion with a forward.",
            "real": "Turkish banks' FX swaps and forwards against TL are the daily application of this logic. Check current amounts in CBRT data.",
            "steps": ["Borrow TL.", "Sell TL spot for USD.", "Buy forward today the TL needed at maturity for the TL loan + interest (paying USD).", "Net: a synthetic USD loan; cost = the TL rate and the USD rate implied by the forward."],
            "hook": "'Swap yen for TL, same recipe'."}},
    "c01-035": {
        "tr": {
            "intu": "Bazen elinde tutmak bile maliyetli olan bir şeyi zararına elden çıkarmak, onu tutmaktan ucuzdur. Düzenleyici sermaye ve kredi limitleri bu hesabı değiştirir.",
            "real": "Kitabın vakası (1998): Batılı bankalar yen fazlasını, sermaye maliyeti ve dolu limitler yüzünden negatif faizle bile elden çıkarmaya razıydı.",
            "hook": "'Sıcak patates': elinde tutmak yakıyorsa zararına da olsa atarsın."},
        "en": {
            "intu": "Sometimes getting rid of something at a loss is cheaper than holding it, when even holding it is costly. Regulatory capital and credit limits change that calculation.",
            "real": "The book's case (1998): Western banks were willing to offload surplus yen even at negative rates because of capital costs and full limits.",
            "hook": "'Hot potato': if holding it burns, you drop it even at a loss."}},
    "c01-036": {
        "tr": {
            "intu": "Kâğıt üstünde birkaç salınım simüle ederek volatilite kazancının mekaniğini elle görmek.",
            "steps": ["Bir VİOP opsiyonunun deltasını (eğimini) iki fiyat seviyesinde not et.", "Vadeliyle delta kadar hedge et.", "Fiyat yukarı ve geri gelince hedge'i ayarla.", "Her turun kazancını \\((D_1-D_0)(F^1-F^0)\\) ile karşılaştır."],
            "use": "Opsiyon masasında 'gamma scalping' denen günlük işin sezgisi.",
            "hook": "'Üç dalga, üç kâr': her salınım bir küçük kazanç."},
        "en": {
            "intu": "Seeing the mechanics of volatility gains by hand, simulating a few oscillations on paper.",
            "steps": ["Note a VİOP option's delta (slope) at two price levels.", "Hedge with futures in the amount of delta.", "Adjust the hedge as the price goes up and back.", "Compare each round's gain with \\((D_1-D_0)(F^1-F^0)\\)."],
            "use": "The intuition behind the everyday 'gamma scalping' on an options desk.",
            "hook": "'Three waves, three profits': each oscillation a small gain."}},
}
