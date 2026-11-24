from math import log, sqrt
from statistics import NormalDist

CHAPTER = {"no": 21, "title": "Cap/floor ve swaption'lar: mortgage uygulaması", "pages": "611–636"}

T5 = [(0, "$t_0$"), (1, "$t_1$"), (2, "$t_2$"), (3, "$t_3$"), (4, "$t_4$")]
_F = [0.02 + 0.0005 * i for i in range(121)]
_N = NormalDist().cdf


def _blk(f, k=0.05, s=0.2, T=1.0, call=True):
    d1 = (log(f / k) + 0.5 * s * s * T) / (s * sqrt(T))
    d2 = d1 - s * sqrt(T)
    return f * _N(d1) - k * _N(d2) if call else k * _N(-d2) - f * _N(-d1)


DIAGRAMS = {
    "c21_mortgage": ("eq", [
        {"title": "Mortgage (aktif): c al; t2'de erken ödenebilir", "dates": T5, "flows": [
            (0, -0.7, "−N"), (1, +0.35, r"$+c_{t_0}N$"), (2, +0.35, r"$+c_{t_0}N$"),
            (3, +0.35, r"$+c_{t_0}N$ ya da $L_{t_2}N$", True), (4, +0.75, r"$+N+c_{t_0}N$ ya da $L_{t_3}N$", True)]},
        {"title": "4 yıllık ajans notu (pasif): c öde", "dates": T5, "flows": [
            (0, +0.7, "+N"), (1, -0.35, r"$-c_{t_0}N$"), (2, -0.35, r"$-c_{t_0}N$"),
            (3, -0.35, r"$-c_{t_0}N$"), (4, -0.75, r"$-N-c_{t_0}N$")]},
        {"title": "= Net: erken ödeme olursa c öde, Libor al (forward payer swap)", "dates": T5, "flows": [
            (3, +0.35, r"$L_{t_2}N$", True), (3, -0.35, r"$-c_{t_0}N$", True, 0.2),
            (4, +0.35, r"$L_{t_3}N$", True), (4, -0.35, r"$-c_{t_0}N$", True, 0.2)]},
    ], ["+", "="]),
    "c21_swaption_eq": ("payoff", {"title": "Payer swaption − receiver swaption = forward payer swap",
        "xlabel": r"$t_1$'deki swap oranı $s$", "ylabel": "Değer (annuity × fark)",
        "lines": [(_F, [max(f - 0.05, 0) for f in _F], "uzun payer swaption (K = κ)", "dashed"),
                  (_F, [-max(0.05 - f, 0) for f in _F], "kısa receiver swaption (K = κ)", "dotted"),
                  (_F, [f - 0.05 for f in _F], "toplam = forward payer swap (s − κ)")],
        "marks": [(0.05, "κ")]}),
    "c21_cap_floor": ("payoff", {"title": "Caplet − floorlet = FRA (her dönem); cap − floor = forward swap",
        "xlabel": r"Libor $L_{t_i}$", "ylabel": r"$t_{i+1}$ ödemesi / $N\delta$",
        "lines": [(_F, [max(f - 0.05, 0) for f in _F], "uzun caplet", "dashed"),
                  (_F, [-max(0.05 - f, 0) for f in _F], "kısa floorlet", "dotted"),
                  (_F, [f - 0.05 for f in _F], "toplam = L − κ")],
        "marks": [(0.05, "κ")]}),
    "c21_black": ("payoff", {"title": "Black: payer/receiver swaption (κ=5%, σ=20%, T=1)",
        "xlabel": r"Forward swap oranı $f_{t_0}$", "ylabel": "Swaption / annuity",
        "lines": [(_F, [_blk(f) for f in _F], "payer: fN(d1) − κN(d2)"),
                  (_F, [_blk(f, call=False) for f in _F], "receiver: κN(−d2) − fN(−d1)", "dashed")],
        "marks": [(0.05, "κ")]}),
}

S = "s. "
CARDS = [
    dict(id="c21-001", t="atom", src=S + "611",
         q="Swap ve swaption piyasaları neden dünyanın en likit piyasaları arasında? Üç kaynak.",
         a="(1) <b>Yeni ihraçlar</b>: borçlu en düşük all-in-cost'lu para biriminde sabit kuponlu ihraç eder; sabiti aynı para biriminde değişkene (vanilya IRS), değişkeni currency swap ile istenen para birimine, oradan tekrar sabite çevirir → bir ihraç <b>iki</b> vanilya IRS + bir currency swap. "
           "(2) Kurumların <b>bilanço faiz maruziyeti</b> yönetimi (değişkenle borçlan, sabitle borç ver → IRS). (3) <b>Mortgage</b> faaliyeti: erken ödeme maddeleri bankaların sabit getiri portföylerine konveksite sokar → swaption'la hedge; swaption'lar da forward swap'larla dinamik hedge edilir → daha fazla swap işlemi. Mortgage piyasası bazen swap/swaption piyasalarına hâkim olur."),
    dict(id="c21-002", t="atom", src=S + "612",
         q="Birincil ve ikincil mortgage piyasası nasıl işler? Ajans mortgage'ları hangi iki yolla alır?",
         a="Birincil: mortgage bankaları, S&L'ler, ticari bankalar, kredi birlikleri ev alıcısına krediyi <b>originate</b> eder. Benzer kredileri gruplayıp Fannie Mae/Freddie Mac tipi <b>ajanslara</b> satarlar (ikincil piyasa; emeklilik fonları, sigortacılar, dealer'lar da var). "
           "Ajans: (1) mortgage'ları nakitle alıp bilançosunda tutar; (2) kredi havuzları karşılığında <b>MBS</b> ihraç eder → <b>securitization</b>. Ajans anapara ve faizi garanti eder → kredi riski ajansta.",
         ex="Dipnot: ajansların hazine borçlanmasına doğrudan erişimi var; piyasada örtük devlet garantisi algısı."),
    dict(id="c21-003", t="atom", src=S + "612–613 (Şekil 21-1)",
         q="Bölümün basitleştirilmiş mortgage kurgusu nedir? Ev alıcısı hangi durumda refinanse eder?",
         a="t0'da <b>balloon</b> mortgage: sadece faiz ödenir, anapara N vadede (t4) tek seferde; oran \\(c_{t_0}\\), yıllık ödemeler. Amortisman yok → vanilya IRS kullanılabilir. "
           "Ev alıcısı sadece <b>t2</b>'de erken ödeyebilir: mortgage oranı \\(c_t\\) bir eşiğin altına düşerse krediyi kapatır, yerine daha düşük oranlı 2 dönemlik yeni mortgage alır. Banka Libor'la borçlanıp sabit \\(c_{t_0}\\)'la borç verir, sonra mortgage'ı ajansa satar ve servis ücreti kazanır.",
         ex="Gerçekte ödemeler aylık ve erken ödeme her an mümkün (rassal zaman); varsayım notasyonu basitleştirmek için."),
    dict(id="c21-004", t="diyagram", src=S + "613–615 (Şekil 21-2, 21-3)", img="c21_mortgage",
         q="Çiz: ajansın aktifi (mortgage) + pasifi (4 yıllık sabit kuponlu not) = ? Erken ödeme olursa ajans ne pozisyonda kalır?",
         a="Erken ödeme yoksa tüm akışlar birbirini götürür → <b>düz</b> pozisyon. t2'de erken ödeme olursa ajans N'i t4'e kadar Libor'la para piyasasına yatırır (ya da t2'de alıcı swap'a girer) ama nota \\(c_{t_0}\\) ödemeye devam eder → <b>\\(c_{t_0}\\) oranından sabit ödeyici (payer) forward swap</b>'ta uzun."),
    dict(id="c21-005", t="denklem", src=S + "615 (denklem 1)",
         q="\\(c_t=s_t\\) varsayımıyla ajansın nihai pozisyonu hangi kontrata eşdeğerdir? Kim uzun, kim kısa?",
         a="Ajans, karşı tarafa \\(c_{t_0}\\) önceden belirli oranından <b>sabit alıcı (receiver) swap'a girme hakkını satmıştır</b>: nominal N, Avrupa tipi, kullanım t2, dayanak 2 yıllık swap → bir <b>swaption</b>. "
           "Ajans opsiyonda kısa (kullanılırsa sabit ödeyici olur), <b>kısa konveksite</b>; ev alıcısı uzun konveksite. Kullanım koşulu \\(s_{t_2}\\le c_{t_0}\\); prim \\(Sw_{t_0}\\), t0'da ödenir (ABD'de 'points' olarak).",
         ex="Ev alıcısı finansal kurum değil, Amerikan tipi bu opsiyonu optimal zamanda kullanmayabilir → fiyatlama daha da zor (dipnot 3). Mortgage, swap ve ajans borç maliyeti arasındaki spread'ler ihmal."),
    dict(id="c21-006", t="kullanim", src=S + "615–616",
         q="Ajans kısa Avrupa swaption pozisyonunu hangi üç yolla hedge edebilir? Fannie Mae Callable Benchmark örneği?",
         a="(1) <b>Doğrudan dinamik hedge</b>: swaption'ın delta'sını hesapla, t2 başlangıçlı 2 yıllık forward <b>receiver</b> swap'tan delta kadar al → kalan pozisyon kısa konveksite = kısa volatilite; vol artarsa zarar. (2) <b>Callable tahvil ihraç et</b>: konveksiteyi doğrudan yatırımcılardan satın al. (3) Piyasadan benzer bir swaption <b>al</b>. "
           "Fannie Mae Callable Benchmark Notes: en az \\$500m, ayda en az bir ihraç; 5y non-call 2, 5y NC3, 10y NC3, 10y NC5. Ajansların doğal volatilite talebi geleneksel olarak bankalardan karşılanıyordu; program sayesinde <b>kurumsal yatırımcılardan</b> volatilite sağlamaya başladılar (program volatiliteyi bastırması beklenen düzenlilikte).",
         ex="Kitabın dipnot 11'i: konvansiyonda swap 'almak' sabit ödemek demek; receiver swap almak = swap satmak."),
    dict(id="c21-007", t="atom", src=S + "616–617",
         q="Modelin üç temel varsayımı ve gevşetilince ne olur?",
         a="(1) Ev alıcısı <b>sadece t2</b>'de refinanse eder → <b>Avrupa</b> swaption. Gerçekte t1, t2, t3'te mümkün → <b>Bermudan</b>; kapalı formu yok, ileri teknik gerekir, faiz smile'ı işi zorlaştırır. "
           "(2) <b>Kredi riski yok</b> varsayıldı; 2007–2008 krizi mortgage'ların (özellikle vanilya olmayanların) ciddi kredi riski taşıyabildiğini gösterdi; bu kuruluma türev 'eklenerek' kriz dönemi mortgage'ları üretilebilir. "
           "(3) <b>Balloon</b> mortgage; gerçekte 15–30 yılda amortize olur → vanilya swap yerine <b>amortizing swap</b>. İşlem maliyeti, ücretler, vade/settlement detayları küçük uzantılar."),
    dict(id="c21-008", t="atom", src=S + "617",
         q="Erken ödemeyle ilişkili iki risk nedir? Derivatives Week örneği?",
         a="(1) Erken ödemede ajans payer swap'ta uzun kalır: kalan ömür boyunca \\(c_{t_0}\\) öder, ama faizler düştüğü için cari receiver swap oranı \\(s_\\tau\\lt c_{t_0}\\) → <b>negatif carry</b> \\(s_\\tau-c_{t_0}\\lt0\\) (τ rassal erken ödeme tarihi) → <b>konveksite</b> hedge sorunu. "
           "(2) Erken ödemenin <b>ne zaman</b> olacağı bilinmez: ajans beklenen vadeyi tahmin edip sabit vadeli not satar → pasifin durasyonu öngörülebilir, aktifinki değil → opsiyonların <b>Amerikan</b> tipliği. "
           "Örnek: faizler rally yapınca call riski aktif durasyonunu kısalttı; Freddie/Fannie konveksite hedge için volatilite aldı; New Jersey'deki bir mortgage arbitraj fonu ~\\$400m zarar açıkladı. Ters yönde <b>extension risk</b>: getiriler artıp erken ödemeler azalınca aktif durasyonu uzar. Fannie Mae'nin nominal türev maruziyeti \\$594.5 milyar, Freddie'ninki \\$1.1 trilyon."),
    dict(id="c21-009", t="atom", src=S + "618",
         q="Bermudan swaption'lar neden büyük bir varlık sınıfıdır? Erken ödeme dışında hangi enstrümanlar benzer maruziyet yaratır?",
         a="Mortgage'lar hane halkının doğrudan/dolaylı sahip olduğu en büyük varlık sınıfı; toplam stok ABD hazine borcu büyüklüğünde; çoğunda erken ödeme maddesi → devasa <b>kısa swaption</b> pozisyonları. "
           "<b>Callable ve puttable tahviller</b> de koşullu, açık forward swap pozisyonları yaratır; ancak ilgili swaption piyasasında ters pozisyonla tam hedge edilir."),
    dict(id="c21-010", t="atom", src=S + "618",
         q="Swaption, caplet/floorlet'in nasıl bir genellemesidir?",
         a="Caplet <b>tek</b> dönemin Libor'unu \\(L_{t_i}\\) seçer, cap oranı κ'yı aşarsa farkla orantılı tazminat öder. Swaption <b>n dönemlik</b> bir swap oranını seçer: t1'deki \\(s_{t_1}\\) strike \\(f_{t_0}=\\kappa\\)'yı aşarsa farkla orantılı ödeme. Hem dayanak hem strike birden çok dönemi kapsayan <b>forward swap oranları</b>. "
           "→ <b>Payer swaption ≈ caplet'in genellemesi</b>, <b>receiver swaption ≈ floorlet'in genellemesi</b>."),
    dict(id="c21-011", t="formul", src=S + "618–619 (denklem 2–6)",
         q="ATM payer swaption (t1'de 2 dönemlik swap, δ = 1): t1'de kullanılırsa akışların t1 değeri? Neden 'swap oranı üzerine opsiyon' ya da 'swap değeri üzerine opsiyon' diye görülebilir?",
         a="\\(f_{t_0}\\lt s_{t_1}\\) ise sahibi \\(f_{t_0}\\) öder, \\(s_{t_1}\\) alır (piyasada \\(s_{t_1}\\)'lik swap sıfır değerli):"
           "\\[\\left[\\frac{s_{t_1}-f_{t_0}}{1+L_{t_1}}+\\frac{s_{t_1}-f_{t_0}}{(1+L_{t_1})(1+F(t_1,t_2))}\\right]N\\]"
           "\\(L_{t_2}\\) t1'de bilinmez ama \\(F(t_1,t_2)=E^{\\tilde P^{t_3}}_{t_1}[L_{t_2}]\\) ile değiştirilir. \\(s_{t_1}=f_{t_0}\\) ise sıfır (ATM). Dolayısıyla: (forward) swap oranı \\(f_{t_0}\\) üzerine opsiyon <b>ya da</b> forward swap'ın değeri üzerine strike'ı κ = 0 olan opsiyon. Prim t0'da ödenir, t1'de nakit el değiştirmez; \\(s_{t_1}\\lt f_{t_0}\\) ise piyasadan daha ucuz swap alınır, opsiyon kullanılmaz."),
    dict(id="c21-012", t="diyagram", src=S + "619 (denklem 7–8)", img="c21_swaption_eq",
         q="Swaption'ları forward swap'a bağlayan kontrat denklemini yaz ve yorumla.",
         a="\\[\\text{Forward payer swap (oran }f_{t_0})=\\text{Payer swaption (strike }\\kappa)-\\text{Receiver swaption (strike }\\kappa)\\]"
           "t1'de başlayıp \\(t_{n+1}\\)'de biten forward payer swap, \\(f_{t_0}\\lt s_{t_1}\\) olsun olmasın n settlement'ta \\(\\{(f_{t_0}-L_{t_i})N\\delta\\}\\) öder/alır. Payer swaption bu akışları <b>sadece</b> \\(f_{t_0}\\lt s_{t_1}\\) iken verir; \\(f_{t_0}\\gt s_{t_1}\\) durumunu karşılamak için receiver swaption (kısa) gerekir. (Cap/floor'daki put-call parity'nin swap karşılığı.)"),
    dict(id="c21-013", t="atom", src=S + "620",
         q="Swaption fiyatlamada hangi çalışma ölçüleri kullanılabilir? Kitap neden swap ölçüsünü seçer?",
         a="Forward swap oranı \\(f(t_0,t_1,T)\\) forward oranların \\(F(t_0,t_i,t_{i+1})\\) ağırlıklı ortalaması (Bölüm 5, 13) → T-forward ölçüsü bir seçenek: tüm forward'ların martingale dinamiği elde edilip swaption'lar fiyatlanabilir. "
           "Alternatif: <b>swap ölçüsü</b> — bazı fiyatlama/risk problemlerinde daha kullanışlı; tek bir varlık fiyatıyla değil bir <b>ödemeler akışının</b> değeriyle normalleştirme."),
    dict(id="c21-014", t="formul", src=S + "620–621 (denklem 9–11, Şekil 21-4)",
         q="Annuity nedir? t2'de başlayıp t3 ve t4'te \\$1·δ ödeyen annuity'nin t2 değeri?",
         a="Her δ zamanda δ dolar ödeyen kontrat (\\(t_i-t_{i-1}=\\delta\\)), N yıl boyunca. t2'de i durumunda:"
           "\\[PV^i_{t_2}=\\frac{\\delta}{1+L^i_{t_2}\\delta}+\\frac{\\delta}{(1+L^i_{t_2}\\delta)(1+F(t_2,t_3)^i\\delta)}=\\delta B(t_2,t_3)^i+\\delta B(t_2,t_4)^i\\]"
           "t0'dan bakınca rassal (duruma bağlı). Temerrütsüz varsayılır (gerçekte 2007–2008'de görüldüğü gibi ciddi kredi riski olabilir)."),
    dict(id="c21-015", t="formul", src=S + "621–622 (denklem 12–17)",
         q="Annuity, forward swap ve Avrupa swaption'ı için durum fiyatı matris denklemini kur.",
         a="\\[\\begin{bmatrix}B(t_0,t_3)\\delta+B(t_0,t_4)\\delta\\\\0\\\\Sw_{t_0}\\end{bmatrix}=\\begin{bmatrix}\\cdots&PV^i_{t_2}&\\cdots\\\\\\cdots&(f_{t_0}-s^i_{t_2})\\,PV^i_{t_2}&\\cdots\\\\\\cdots&Sw^i_{t_2}&\\cdots\\end{bmatrix}\\begin{bmatrix}\\vdots\\\\Q_i\\\\\\vdots\\end{bmatrix}\\]"
           "Arbitraj yoksa \\(Q_i\\gt0\\). Forward swap başlangıçta sıfır değerli. İlk m durumda (\\(f_{t_0}\\gt s^i_{t_2}\\) olmayan) \\(Sw^i_{t_2}=0\\); kalanlarda \\(Sw^i_{t_2}=(f_{t_0}-s^i_{t_2})PV^i_{t_2}\\) (\\(s^i_{t_2}\\lt f_{t_0}\\)). Annuity'nin bugünkü değeri = <b>PV01</b> → sabit getiri akışlarında PV01 merkeze gelir.",
         ex="Q'ların varlığı için n baz varlık gerekir; matriste sadece üç satır yazılı (dipnot 17)."),
    dict(id="c21-016", t="formul", src=S + "622 (denklem 18–22)",
         q="Swap ölçüsünü türet. Neden iyi tanımlı bir olasılık dağılımıdır?",
         a="İlk satırı sol tarafa böl:"
           "\\[\\tilde p^s_i=\\frac{PV^i_{t_2}}{B(t_0,t_3)\\delta+B(t_0,t_4)\\delta}\\,Q_i\\]"
           "\\(Q_i\\gt0\\) oldukça \\(\\tilde p^s_i\\gt0\\) ve \\(\\sum\\tilde p^s_i=1\\) → <b>swap ölçüsü</b>. Normalleştirici tek varlık değil, bir ödeme akışının (annuity) değeri."),
    dict(id="c21-017", t="formul", src=S + "623 (denklem 23–29)",
         q="Forward swap oranının swap ölçüsü altında martingale olduğunu göster.",
         a="İkinci satır: \\(0=\\sum(f_{t_0}-s^i_{t_2})PV^i_{t_2}Q_i\\). Annuity'nin bugünkü değeriyle çarp-böl, \\(\\tilde p^s_i\\)'yi koy: \\(0=\\sum(f_{t_0}-s^i_{t_2})[B(t_0,t_3)\\delta+B(t_0,t_4)\\delta]\\tilde p^s_i\\) → sabit terim çıkar:"
           "\\[f_{t_0}=\\sum s^i_{t_2}\\tilde p^s_i=E^{\\tilde P^s}_{t_0}[s_{t_2}]\\]"
           "Dinamik (difüzyon varsayımıyla): \\(df_t=\\sigma f_tdW_t\\), \\(t\\in[t_0,T]\\) → σ verilirse Monte Carlo yolları kolay üretilir."),
    dict(id="c21-018", t="formul", src=S + "623–624 (denklem 30–36)",
         q="Swaption fiyatını swap ölçüsüyle türet. Kritik sadeleşme nerede olur?",
         a="\\(Sw_{t_0}=\\sum Sw^i_{t_2}Q_i\\); \\(Q_i=\\frac{[B(t_0,t_3)+B(t_0,t_4)]\\delta}{PV^i_{t_2}}\\tilde p^s_i\\) koy. \\(Sw^i_{t_2}=(f-s^i)PV^i_{t_2}\\) olduğundan <b>duruma bağlı annuity değerleri her i için sadeleşir</b>:"
           "\\[Sw_{t_0}=[B(t_0,t_3)+B(t_0,t_4)]\\,E^{\\tilde P^s}_{t_0}\\left[\\max[(f_{t_0}-s_{t_2})\\delta,0]\\right]\\]"
           "Rassal iskonto faktörleri beklentinin dışına çıkar; geriye martingale swap oranı üzerine bir opsiyon kalır."),
    dict(id="c21-019", t="diyagram", src=S + "624–625 (denklem 37–42)", img="c21_black",
         q="Piyasa konvansiyonu: Avrupa swaption'ı Black formülüyle nasıl fiyatlanır? Üç adım.",
         a="(1) Forward swap oranı lognormal: \\(df_t=\\mu dt+\\sigma f_tdW_t\\); swap ölçüsünde \\(df_t=\\sigma f_td\\tilde W_t\\). (2) Black: \\(f_{t_0}N(d_1)-\\kappa N(d_2)\\), \\(d_{1,2}=\\frac{\\log(f_{t_0}/\\kappa)\\pm\\frac12\\sigma^2(t_2-t_0)}{\\sigma\\sqrt{t_2-t_0}}\\). (3) Annuity'nin bugünkü değeriyle iskontola:"
           "\\[Sw_{t_0}=[B(t_0,t_3)\\delta+B(t_0,t_4)\\delta]\\,[f_{t_0}N(d_1)-\\kappa N(d_2)]\\]"
           "Swaption'lar konvansiyonla Black formülü + uygun annuity iskontosuyla fiyatlanır.",
         ex="(42) payer (swap oranı üzerine call) formülü. Kitabın (15)/(36)'daki payoff'u ise max(f − s), yani receiver tipi; receiver için doğru Black karşılığı annuity × [κN(−d₂) − fN(−d₁)]. Kontrat denklemi (7) ile payer − receiver = annuity × (f − κ)."),
    dict(id="c21-020", t="atom", src=S + "625",
         q="Swaption fiyatlamada gerçek dünyanın iki komplikasyonu nedir?",
         a="(1) Piyasa σ'yı doğrudan kote eder, formül dolar değeri verir; ama gerçek uygulamaların çoğu <b>Bermudan</b> (birden çok belirli kullanım tarihi; Amerikan değil) → kapalı formül yok. "
           "(2) <b>Volatilite smile</b>: swap eğrisi düz değilse tek bir strike'a göre farklı forward swap oranlarının moneyness'ı farklı → Bermudan fiyatlama daha da karmaşık."),
    dict(id="c21-021", t="atom", src=S + "625–626",
         q="MBS (mortgage pass-through) nedir? Tipik Fannie Mae MBS özellikleri?",
         a="Ev alıcılarının ödediği faiz ve amortismanı yatırımcıya 'geçiren' menkul; dayanak seçilmiş bir mortgage havuzu, yatırımcı nakit akışlarından <b>pro-rata</b> pay alır. "
           "Fannie Mae: her havuzun bir pass-through oranı (kupon), ilk ihraç ayını izleyen ayın 25'inde ödenir; dayanak mortgage faizinden <b>düşük</b> (fark Fannie Mae ve servis kurumu ücreti); havuzdaki kredilerin faizleri birbirinin 250 bp'si içinde; dealer'lar aracılığıyla satılır, kaydi, ödeme ajanı New York Fed; başlangıçta en az \\$1,000 ödenmemiş anapara (amortismanla azalır)."),
    dict(id="c21-022", t="atom", src=S + "626",
         q="Fannie Mae tipi kurumların faaliyetlerinin beş önemli sonucu nedir?",
         a="(1) MBS ve ajans menkulleri büyük hacimli, <b>likit</b>; örtük call/put opsiyonları büyük bir <b>konveks</b> varlık sınıfı yaratır → hedge, arbitraj, fiyatlama sorunları. "
           "(2) Bu kurumlar türev piyasalarında devleşir → swap, swaption ve faiz opsiyonu piyasalarının likiditesini ve işleyişini etkiler. (3) <b>Erken ödeme</b> özel ilgi gerektirir. (4) Kredi riskini taşıyarak mortgage'ların <b>kredi riskini piyasa riskinden ayırırlar</b>; 2007–2008 bu kredi riskini tahmin etmenin zor olduğunu gösterdi. (5) Bilanço yapısı ve federal hükümet bağlantısı zaman zaman piyasa çalkantıları yaratabilir."),
    dict(id="c21-023", t="diyagram", src=S + "626–628 (Şekil 21-6, denklem 43–47)", img="c21_cap_floor",
         q="2 dönemlik forward payer swap'ı caplet ve floorlet'lere ayrıştır ve kontrat denklemini yaz.",
         a="Settlement'lar \\((f_{t_0}-L_{t_1})N\\delta\\), \\((f_{t_0}-L_{t_2})N\\delta\\). Her biri iki koşullu akışa bölünür: \\(L_{t_1}\\gt f_{t_0}\\) ise müşteri t2'de \\((L_{t_1}-f_{t_0})N\\delta\\) alır → <b>uzun caplet</b> \\(Cl_{t_1}\\) (κ = \\(f_{t_0}\\)); \\(L_{t_1}\\lt f_{t_0}\\) ise \\((f_{t_0}-L_{t_1})N\\delta\\) öder → <b>kısa floorlet</b> \\(Fl_{t_1}\\). t3 için aynısı (\\(L_{t_2}\\)). Cap = \\(\\{Cl_{t_1},Cl_{t_2}\\}\\), Floor = \\(\\{Fl_{t_1},Fl_{t_2}\\}\\):"
           "\\[\\text{Forward payer swap }(f_{t_0}=\\kappa)=\\text{Forward cap }(\\kappa)-\\text{Forward floor }(\\kappa)\\]"
           "Cap, floor ve swap yakından bağlı. (Kitap öğretim için hemen başlayan spot değil, <b>forward</b> cap/floor kullanır.)"),
    dict(id="c21-024", t="formul", src=S + "628–629 (denklem 48–54)",
         q="Caplet fiyatlama konvansiyonunu türet: hangi ölçü, hangi dinamik, hangi formül?",
         a="Piyasa varsayımı: \\(dF(t,t_1)=\\sigma F(t,t_1)dW_t\\) (sabit yüzde vol, martingale). İskonto, caplet'in <b>settlement</b> tarihinde (t2) vadesi dolan bono ile (opsiyon vadesi t1 değil):"
           "\\[Cl^{t_1}_{t_0}=B(t_0,t_2)E^{\\tilde P^{t_2}}_{t_0}[\\max(L_{t_1}-\\kappa,0)N\\delta]\\]"
           "\\(F(t_0,t_1)=E^{\\tilde P^{t_2}}_{t_0}[L_{t_1}]\\), sıfır drift → Black: \\(Cl^{t_1}_{t_0}=B(t_0,t_2)[F(t_0,t_1)N(h_1)-\\kappa N(h_2)]\\delta N\\), \\(h_{1,2}=\\frac{\\log(F/\\kappa)\\pm\\frac12\\sigma^2(t_1-t_0)}{\\sigma\\sqrt{t_1-t_0}}\\). κ = \\(f_{t_0}\\) → ATM cap.",
         ex="N(.) olasılık, sondaki N nominal (dipnot 21)."),
    dict(id="c21-025", t="formul", src=S + "629–630 (denklem 55–58)",
         q="İkinci caplet ve cap fiyatı. Hangi incelik var?",
         a="İkinci caplet \\(\\tilde P^{t_3}\\) altında, dayanak \\(F(t_0,t_2)\\): \\(Cl^{t_2}_{t_0}=B(t_0,t_3)[F(t_0,t_2)N(g_1)-\\kappa N(g_2)]\\delta N\\), g'ler \\(t_2-t_0\\) ile. Cap = caplet'lerin toplamı:"
           "\\[Cap_{t_0}=B(t_0,t_2)[F(t_0,t_1)N(h_1)-\\kappa N(h_2)]+B(t_0,t_3)[F(t_0,t_2)N(g_1)-\\kappa N(g_2)]\\]"
           "(N, δ = 1.) İncelik: ömürleri farklı (\\([t_0,t_1]\\) vs \\([t_0,t_2]\\)) ve strike aynı olsa da moneyness'ları farklı iki caplet'e <b>aynı</b> sabit yüzde volatilite uygulanır.",
         ex="\\(L_{t_2}\\), \\(\\tilde P^{t_2}\\) altında martingale değildir; drift'i sıfır olmaz (dipnot 22)."),
    dict(id="c21-026", t="atom", src=S + "630",
         q="Cap/floor fiyatlama konvansiyonunun dört kritik adımını özetle.",
         a="(1) Her caplet için <b>o caplet'in settlement tarihinde</b> vadesi dolan iskonto bonosuyla normalleştir → o caplet'e özgü forward ölçü. (2) Bu ölçüde forward Libor martingale → <b>sıfır drift</b>li SDE. (3) <b>Tüm</b> caplet'ler için yüzde volatilite sabit ve aynı. (4) Uygun forward ölçüleri, rassal iskonto faktörlerinin ve caplet payoff'larının beklentilerini <b>ayrı ayrı</b> hesaplamayı mümkün kılar; Black fiyatları likit iskonto bonolarıyla toplanır."),
    dict(id="c21-027", t="formul", src=S + "630 (denklem 59–60)",
         q="Smile neden cap/floor fiyatlamasında ve MTM'de kritik?",
         a="Cap, farklı forward oranlar \\(F(t_0,t_i)\\) üzerine yazılmış caplet sepeti; eğri düz değilse forward'lar farklı ama strike tek:"
           "\\[\\frac{F(t_0,t_1)}{\\kappa}\\ne\\frac{F(t_0,t_2)}{\\kappa}\\ne\\dots\\ne\\frac{F(t_0,t_n)}{\\kappa}\\]"
           "→ her caplet'in moneyness'ı farklı. Smile varken ayrı satılsalar her birine farklı vol konurdu; ama cap'te <b>tek</b> vol. Sonuçlar: (1) cap vol'ü farklı moneyness'lı caplet vol'lerinin bir tür ağırlıklı ortalaması; (2) gerçekleşen ve ATM vol aynı kalsa bile eğri hareketi caplet moneyness'larını, smile yoluyla da kullanılması gereken vol'ü değiştirir → cap/floor defterlerini MTM etmek hassas iş."),
    dict(id="c21-028", t="kullanim", src=S + "632–633 (Alıştırma 1)",
         q="Alıştırma (Derivatives Week 2001): Lehman ve CSFB swaption volatilitesi hakkında ne öneriyordu ve neden? Ajansların callable ihraçlarıyla bağlantısı?",
         a="CSFB: Fed toplantısı öncesi <b>uzun vadeli swaption straddle al</b> (uzun vol): faizler düşerken mortgage servis şirketleri refinansman riskini swaption'la hedge edecek; ajansların callable not ihracıyla sağladığı vol arzı azalıyor (yüksek vol ve bankaların düşük talebi). 5y×5y swaption primi ~570 bp (zirve 670, 1994–95'te ~700). "
           "Lehman: <b>relative value</b> — kısa vadeli vol'ü sat (1 yıl sonra 10y swap'a girme opsiyonu), uzun vadeli vol'ü al (5 yıl sonra 10y swap), ATM straddle'larla, vol eğrisinin eğimi üzerine (tarihsel olarak fazla ters eğimli); Fed'in planı netleşince kısa vadeli vol daha çok düşer. "
           "Ajans: callable bond ihraç eder → <b>opsiyon alıcısı</b> (yatırımcılar opsiyon yazarı); hedge için ajans swaption satıcısı olmalı. Risk farkı: CSFB'nin pozisyonu çıplak uzun vol (Fed sonrası kısa vol düşüşü uzun vol'ü de sürükleyebilir), Lehman'ınki vol eğrisi eğimine spread."),
    dict(id="c21-029", t="kullanim", src=S + "634–636 (Vaka)",
         q="Vaka — Danimarka mortgage tahvilleri (IFR 1998): arbitrajcılar ne yaptı ve gerçek arbitraj mı?",
         a="DKr900 milyarlık piyasa (7 özel ihraççı). Yabancı banka/hedge fonlar uzun vadeli Danimarka mortgage tahvillerini alıp <b>Bermudan receiver swaption</b> (DKK ya da yakın korele DEM) alarak erken ödeme riskini iptal etti → saf faiz ve kredi maruziyeti; daha ileri gidenler <b>sabit ödeyici swap</b> da yaparak faiz riskini sildi → Libor + spread ve kilitli kâr (kredi riskine tabi). "
           "Gerçek arbitraj değil: (1) uzun vadeli Bermudan swaption fiyatlaması eğrinin eğim ve şekline duyarlı, tek faktörlü modeller yakalamaz; (2) erken ödemenin büyüklüğü hane halkının davranışına bağlı (bazıları hiç refinanse etmez, mevsim ve bölge etkileri) → faiz dışı faktörlerin istatistiksel modellemesi; ABD'de yanlış varsayımlar yüzünden 'patlayan' masalar. Danimarka 30 yıllık ihraçları kısıtlamayı düşünüyordu → likidite ve arbitraj azalır.",
         ex="Okuma 2: para piyasası fonları <b>corridor</b> yapılarla (iki Libor'un bantta kalmasına bağlı kupon) Libor volatilitesi satarak getiri artırıyor; dar bant ~200 bp, geniş ~50 bp ekstra. <b>Balance-protected swap</b> kuponları garanti eder ama erken ödeme artarsa durasyon riskini bırakır."),
    dict(id="c21-030", t="zorlayici", src=S + "611–631",
         q="Bölüm 21'i iki kontrat denklemi ve tek fiyatlama formülüne indir.",
         a="Forward payer swap = payer swaption − receiver swaption = cap − floor; mortgage + sabit kuponlu fonlama = kısa receiver swaption. "
           "Formül: \\(Sw_{t_0}=A_{t_0}\\,E^{\\tilde P^s}[\\max(\\cdot,0)]\\), \\(A_{t_0}=\\sum B(t_0,t_i)\\delta\\) → Black × annuity. "
           "Cümle: <b>Erken ödeme hakkı, sabit fonlanan mortgage sahibini kısa swaption'a sokar; annuity ile normalleştirince forward swap oranı martingale olur ve swaption = annuity × Black; smile ve Bermudan yapı bu temiz resmi bozar.</b>"),
    dict(id="c21-031", t="varyasyon", src=S + "624–625",
         q="Varyasyon: \\(f_{t_0}\\) = %5, κ = %5, σ = %20, kullanım 1 yıl, annuity = 1.8 (2 dönem). ATM payer ve receiver swaption fiyatları? Neden eşit?",
         a="ATM: \\(d_1=\\frac12\\sigma\\sqrt T=0.1\\), \\(d_2=-0.1\\); \\(N(0.1)-N(-0.1)\\approx0.0797\\) → payer \\(=1.8\\times0.05\\times0.0797\\approx\\)<b>0.00717</b> (N = 1 için ~72 bp × nominal). Receiver aynı: kontrat denklemi payer − receiver = annuity × (f − κ) = 0. ATM'de ikisi eşit."),
    dict(id="c21-032", t="uygulama", src=S + "612–617",
         q="Haftalık uygulama: Türkiye'de sabit faizli bir konut kredisini mevduatla (ya da kısa vadeli fonlamayla) finanse eden bir bankanın pozisyonunu cash flow diyagramıyla kur. Müşterinin erken ödeme hakkı bankaya hangi opsiyonu sattırıyor? Yürürlükteki erken ödeme tazminatı kuralı bu opsiyonun değerini nasıl sınırlıyor?",
         a="Açık uçlu. Banka uzun sabit (kredi) + kısa değişken (mevduat) → faiz riski; ayrıca erken ödeme = müşterinin uzun receiver swaption'ı → banka kısa konveksite. Erken ödeme tazminatı opsiyonun strike'ını kaydırır (refinansman için faizin daha çok düşmesi gerekir). Tazminat oranlarını ve koşullarını güncel mevzuattan (tüketici kredisi/konut finansmanı düzenlemeleri) doğrula; tahmin etme."),
    dict(id="c21-033", t="uygulama", src=S + "628–630",
         q="Haftalık uygulama: TLREF'e ya da TL değişken faize endeksli 1 yıllık bir cap'i (çeyreklik caplet'ler) Black formülüyle fiyatla: forward'ları TL OIS/swap eğrisinden, volatiliteyi varsayım olarak al. Her caplet'in moneyness'ını yaz; tek vol kullanmanın etkisini tartış.",
         a="Açık uçlu. Adımlar: forward'lar \\(F_i\\) ve iskonto \\(B(t_0,t_{i+1})\\) → her caplet \\(B\\,[F N(h_1)-\\kappa N(h_2)]\\delta N\\) → topla. Ters/dik eğride caplet'lerin moneyness'ı belirgin farklı → smile'a duyarlılık. Kotasyon yoksa vol varsayımını açıkça yaz."),
]
