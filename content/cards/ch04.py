CHAPTER = {"no": 4, "title": "Basit faiz türevleri: forward kredi, FRA, Eurodollar futures", "pages": "83–108"}

T3 = [(0, "$t_0$"), (1, "$t_1$"), (2, "$t_2$")]

DIAGRAMS = {
    "c04_fwdloan": {"title": r"Forward kredi: $F(t_0,t_1,t_2)$ t0'da sabit", "dates": T3, "flows": [
        (1, +0.7, "+100"), (2, -0.95, r"$-(1+F_{t_0}\delta)100$")]},
    "c04_fwdloan_bond": ("eq", [
        {"title": "t1 vadeli iskontolu tahvil al", "dates": T3, "flows": [
            (0, -0.6, r"$-C_{t_0}=-B(t_0,t_1)$"), (1, +0.7, "+100")]},
        {"title": r"$\lambda=B(t_0,t_1)/B(t_0,t_2)$ adet t2 tahvilini açığa sat", "dates": T3, "flows": [
            (0, +0.6, r"$+\lambda B(t_0,t_2)=+C_{t_0}$"), (2, -0.95, r"$-\lambda 100=-(1+F\delta)100$")]},
        {"title": "Forward kredi", "dates": T3, "flows": [
            (1, +0.7, "+100"), (2, -0.95, r"$-(1+F_{t_0}\delta)100$")]},
    ], ["+", "="]),
    "c04_fwdloan_mm": ("eq", [
        {"title": r"t1'e kadar mevduat ($L^1_{t_0}$)", "dates": T3, "flows": [
            (0, -0.6, r"$-C_{t_0}$"), (1, +0.7, "+100")]},
        {"title": r"t2'ye kadar kredi ($L^2_{t_0}$)", "dates": T3, "flows": [
            (0, +0.6, r"$+C_{t_0}$"), (2, -0.95, r"$-(1+L^2_{t_0}\delta_2)C_{t_0}$")]},
        {"title": "Forward kredi", "dates": T3, "flows": [
            (1, +0.7, "+100"), (2, -0.95, r"$-(1+F_{t_0}\delta)100$")]},
    ], ["+", "="]),
    "c04_fra": ("eq", [
        {"title": "Forward kredi (t0'da kilitle)", "dates": T3, "flows": [
            (1, +0.7, "+100"), (2, -0.95, r"$-(1+F_{t_0}\delta)100$")]},
        {"title": "t1'de spot mevduat (Libor ile)", "dates": T3, "flows": [
            (1, -0.7, "−100"), (2, +0.95, r"$+(1+L_{t_1}\delta)100$", True)]},
        {"title": "FRA alımı: değişken al, sabit öde", "dates": T3, "flows": [
            (2, +0.55, r"$+L_{t_1}\delta 100$", True), (2, -0.55, r"$-F_{t_0}\delta 100$", False, 0.18)]},
    ], ["+", "="]),
    "c04_synth_bond": ("eq", [
        {"title": r"$B(t_0,t_1)/B(t_0,t_2)$ adet t2 tahvili al", "dates": T3, "flows": [
            (0, -0.6, r"$-B(t_0,t_1)$"), (2, +0.95, r"$+(1+F\delta)1.00$")]},
        {"title": "t1'de 1.00 forward borçlan", "dates": T3, "flows": [
            (1, +0.7, "+1.00"), (2, -0.95, r"$-(1+F_{t_0}\delta)1.00$")]},
        {"title": "Sentetik t1 vadeli tahvil (nominal 1.00)", "dates": T3, "flows": [
            (0, -0.6, r"$-B(t_0,t_1)$"), (1, +0.7, "+1.00")]},
    ], ["+", "="]),
    "c04_strip": ("eq", [
        {"title": "Bugün 3 aylık Libor kredisi", "dates": [(0, "0"), (1, "3a"), (2, "6a"), (3, "9a")], "flows": [
            (0, +0.6, "+N"), (1, -0.6, r"$-L_0\delta N$")]},
        {"title": "3×6 FRA al + 6×9 FRA al (sabit öde)", "dates": [(0, "0"), (1, "3a"), (2, "6a"), (3, "9a")], "flows": [
            (2, -0.6, r"$-F_{3\times6}\delta N$"), (3, -0.6, r"$-F_{6\times9}\delta N$")],
            "note": "Libor ayakları kredinin yenilenen faizini götürür"},
        {"title": "= Sentetik 9 aylık sabit faizli kredi", "dates": [(0, "0"), (1, "3a"), (2, "6a"), (3, "9a")], "flows": [
            (0, +0.6, "+N"), (1, -0.35, "sabit"), (2, -0.35, "sabit"), (3, -0.9, "−N − sabit")]},
    ], ["+", "="]),
}

S = "s. "
CARDS = [
    dict(id="c04-001", t="atom", src=S + "83",
         q="Faiz türevlerinin strateji, hedge ve risk yönetimi FX/hisse/emtiaya göre neden daha zor? (iki neden)",
         a="(1) Payoff bir faize bağlı, ama iskonto faktörü de faize bağlı → faizler stokastikse bugünkü değer <b>doğrusal olmayan</b> bir rastgele değişken; iki dalgalanma kaynağı var: akışın kendisi ve iskonto faktörü. "
           "(2) Her faizin bir <b>vadesi (tenor)</b> var → tek bir rastgele değişken değil, <b>vektör değerli</b> bir stokastik süreç."),
    dict(id="c04-002", t="kullanim", src=S + "84",
         q="Euro öncesi 'yakınsama oyunu': JP Morgan 12×24 İspanya FRA al, 12×24 İtalya FRA sat dedi. Mantığı neydi? Neden buna spread'i 'satmak' denir?",
         a="İspanya Euro'ya girerse İtalya da girer → İtalya eğrisi İspanya'nınkine yakınsar, 133 bp olan spread 50 bp altına iner beklentisi. "
           "Spread düştükçe kazanılır → spread'de <b>kısa</b>, yani spread satılmış olur. Tek tek faizler yükselip düşebilir; kazanç farka bağlı."),
    dict(id="c04-003", t="atom", src=S + "84",
         q="Libor nedir? (kitaba göre tanım, kotasyon, yayım)",
         a="Londra'da önceden seçilmiş katkı bankalarının borçlanma maliyetinin aritmetik ortalaması: London Interbank <b>Offered</b> Rate. Sadece bankalara açık paranın <b>ask/offer</b> fiyatı; <b>teminatsız</b>. "
           "BBA panel anketiyle, her gün Londra saatiyle 11:00'de dokuz para birimi için yayımlanır. Para piyasası getirisi; çoğu para biriminde ACT/360. "
           "Önemli vadeler: gecelik, 1 hafta, 1, 2, 3, 6, 9, 12 ay. Benzerleri: Euribor (Brüksel, kıta Avrupası paneli), Tibor, Hibor.",
         ex="Kitap 2008 tarihli; Libor sonrası risksiz gecelik oranlara geçişi ayrıca not et."),
    dict(id="c04-004", t="diyagram", src=S + "85 (Şekil 4-1)", img="c04_fwdloan",
         q="Çiz: t<sub>0</sub>'da anlaşılan, t<sub>1</sub>'de başlayıp t<sub>2</sub>'de biten forward kredi. δ nasıl tanımlı?",
         a="t<sub>1</sub>'de +100, t<sub>2</sub>'de \\(-(1+F_{t_0}\\delta)100\\); \\(\\delta=(t_2-t_1)/360\\) (ACT/360). \\(F(t_0,t_1,t_2)\\) t<sub>0</sub>'da belirlenir ve bilinmeyen \\(L_{t_1}\\) riskini ortadan kaldırır."),
    dict(id="c04-005", t="kullanim", src=S + "85",
         q="Forward krediye hangi üç durumda ihtiyaç duyulur?",
         a="(1) Bir şirket bugünkü <b>düşük</b> borçlanma faizini kilitlemek ister. (2) Bir banka bugünkü <b>yüksek</b> kredi faizini kilitlemek ister. "
           "(3) Bir şirketin t<sub>1</sub>'de değişken faizli bir yükümlülüğü var ve maliyeti bilinen gelecek bir krediyle hedge etmek ister."),
    dict(id="c04-006", t="denklem", src=S + "86–88 (Şekil 4-2)", img="c04_fwdloan_bond",
         q="Tahvil piyasasıyla forward krediyi replike et. Neden bir değil λ adet t<sub>2</sub> tahvili açığa satılır?",
         a="t<sub>1</sub> vadeli tahvil al (\\(C_{t_0}=B(t_0,t_1)\\)) + \\(\\lambda\\) adet t<sub>2</sub> tahvili sat. "
           "\\(B(t_0,t_2)\\lt B(t_0,t_1)\\) olduğundan tek bir t<sub>2</sub> tahvili alımı fonlamaya yetmez; \\(\\lambda B(t_0,t_2)=C_{t_0}\\Rightarrow\\lambda=\\dfrac{B(t_0,t_1)}{B(t_0,t_2)}\\gt1\\)."),
    dict(id="c04-007", t="formul", src=S + "88 (denklem 7)",
         q="Forward oranı iskontolu tahvil fiyatlarıyla bağlayan temel arbitraj eşitliği nedir?",
         a="\\[1+F(t_0,t_1,t_2)\\delta=\\frac{B(t_0,t_1)}{B(t_0,t_2)}\\]"
           "Forward krediyi tahvil piyasasından fiyatlar; daha önemlisi forward oranlar ile iskonto faktörleri arasında temel bir ilişki kurar → forward oranlar fiyatlama ve risk yönetiminin merkezinde."),
    dict(id="c04-008", t="atom", src=S + "88–89 (denklem 8–10)",
         q="\\(1+F_{t_0}\\delta\\gt B(t_0,t_1)/B(t_0,t_2)\\) ise arbitrajı adım adım kur. Ters durumda ne yaparsın?",
         a="Sentetik fonlama maliyeti \\(F^*=\\frac{B_1}{\\delta B_2}-\\frac1\\delta\\lt F\\). (1) \\(B_1/B_2\\) adet t<sub>2</sub> tahvili sat → \\(B_1\\) nakit. (2) Bir t<sub>1</sub> tahvili al. "
           "(3) t<sub>1</sub>'de gelen 100'ü F'den forward borç ver. t<sub>2</sub>'de \\((B_1/B_2)100\\) öde, \\((1+F\\delta)100\\) al → risksiz kâr. "
           "<b>Tersi:</b> \\(B_1/B_2\\) adet t<sub>2</sub> tahvili al, t<sub>1</sub> tahvili açığa sat ve 100'ü forward borçlan."),
    dict(id="c04-009", t="denklem", src=S + "89–90 (Şekil 4-3)", img="c04_fwdloan_mm",
         q="Para piyasasıyla forward krediyi replike et. Kontrat denklemini yaz.",
         a="\\(C_{t_0}\\)'ı t<sub>2</sub>'ye kadar \\(L^2_{t_0}\\)'dan borçlan, hemen t<sub>1</sub>'e kadar \\(L^1_{t_0}\\)'dan mevduata yatır:"
           "\\[\\text{Forward kredi }(t_1\\to t_2)=\\text{t}_2\\text{ vadeli kredi}+\\text{t}_1\\text{ vadeli mevduat}\\]"),
    dict(id="c04-010", t="formul", src=S + "90 (denklem 11–15)",
         q="Para piyasası sentetiğinden forward oranın fiyatlama formülünü türet.",
         a="\\(C_{t_0}(1+L^1\\delta_1)=100\\) ve \\((1+F\\delta)100=C_{t_0}(1+L^2\\delta_2)\\). Birleştir:"
           "\\[1+F_{t_0}\\delta=\\frac{1+L^2_{t_0}\\delta_2}{1+L^1_{t_0}\\delta_1}\\]"
           "\\(\\delta_1=(t_1-t_0)/360,\\ \\delta_2=(t_2-t_0)/360,\\ \\delta=(t_2-t_1)/360\\). Forward oranları belirlemede Libor'un rolünü gösterir."),
    dict(id="c04-011", t="denklem", src=S + "90 (denklem 16)",
         q="Tahvil piyasası versiyonuyla forward kredi kontrat denklemi?",
         a="\\[\\text{Forward kredi }(t_1\\to t_2)=\\text{kısa }\\frac{B(t_0,t_1)}{B(t_0,t_2)}\\text{ adet t}_2\\text{ tahvili}+\\text{uzun bir t}_1\\text{ tahvili}\\]"),
    dict(id="c04-012", t="denklem", src=S + "91–92 (denklem 18, Şekil 4-4)", img="c04_synth_bond",
         q="Uygulama 1: Sadece daha uzun vadeli on-the-run tahvil likit. Likit bir <b>t<sub>1</sub> vadeli sentetik tahvil</b> nasıl kurulur?",
         a="(16)'yı düzenle: Uzun t<sub>1</sub> tahvili = forward kredi (t<sub>1</sub>→t<sub>2</sub>) − kısa \\(B_1/B_2\\) adet t<sub>2</sub> tahvili. "
           "Yani t<sub>1</sub>→t<sub>2</sub> forward <b>borçlan</b> ve \\(B_1/B_2\\) adet t<sub>2</sub> tahvilini <b>al</b>. Forward kredi ve uzun tahvil likitse sentetik, off-the-run t<sub>1</sub> tahvilinden daha likit olur.",
         ex="On-the-run: o vadedeki en son ihraç, trader'ların kullandığı likit tahvil. Off-the-run: bu işlevi bitmiş, yatırımcı portföyünde duran, likit olmayan tahvil."),
    dict(id="c04-013", t="denklem", src=S + "91–92 (denklem 19–20)",
         q="Uygulama 2: Banka t<sub>1</sub> vadeli borçlanıp t<sub>2</sub> vadeli kredi vermiş (vade uyumsuzluğu). Kontrat denklemiyle hedge'i bul.",
         a="Risk: t<sub>1</sub>'de krediyi bilinmeyen \\(L_{t_1}\\)'den yenilemek. (17)'den: t<sub>2</sub> vadeli kredi = forward kredi (t<sub>1</sub>→t<sub>2</sub>) − t<sub>1</sub> mevduatı. İşaret değişince:"
           "\\[\\text{t}_2\\text{ vadeli kredi}=\\text{forward kredi }(t_1\\to t_2)+\\text{t}_1\\text{ vadeli kredi}\\]"
           "Forward kredi kısa krediyi uzun vadeliye çevirir, t<sub>1</sub> fonlama maliyetini kilitler."),
    # ---------- FRA ----------
    dict(id="c04-014", t="atom", src=S + "92–93",
         q="Forward kredinin bir finans mühendisliği aracı olarak üç sakıncası nedir?",
         a="(1) İki yükümlülük var: t<sub>1</sub>'de 100 nakit almak ve F ödemek. Hedge/arbitrajcının nakde ihtiyacı yok, sadece faizi kilitlemek istiyor (yakınsama oyununda kimse kredi istemiyordu). "
           "(2) <b>Kredi riski</b> içerir; sadece faiz kilitlemek için bilançoya kredi riski koymak mantıksız. (3) Bu yüzden spekülatör/arbitrajcı uzak durur → <b>likit değil</b>. "
           "İyi bir enstrüman kredi riskini faiz taahhüdünden <b>ayırmalı</b>."),
    dict(id="c04-015", t="denklem", src=S + "93–94 (Şekil 4-5)", img="c04_fra",
         q="Kontrat denklemi: t<sub>0</sub>'da forward kredi + t<sub>1</sub>'de Libor'dan spot mevduat = ? t<sub>2</sub>'deki net akış?",
         a="t<sub>1</sub>'deki ±100 ve t<sub>2</sub>'deki anaparalar birbirini götürür; sadece faizler kalır: \\(N(L_{t_1}-F_{t_0})\\delta\\). Bu, in-arrears ödenen bir <b>FRA</b>: "
           "\\[\\text{FRA alımı}=\\text{sabit faizli kredi }(t_1\\to t_2)+\\text{değişken faizli mevduat }(t_1\\to t_2)\\]"),
    dict(id="c04-016", t="atom", src=S + "94",
         q="FRA'yı tanımla. Alıcı ne zaman alır, ne zaman öder? N neden 'notional'?",
         a="N, t<sub>1</sub>, t<sub>2</sub> ve 'fiyat' \\(F_{t_0}\\)'ı belirten, payoff'u \\(N(L_{t_1}-F_{t_0})\\delta\\) olan kontrat. "
           "<b>Alıcı sabit öder, değişken alır:</b> \\(L_{t_1}\\gt F_{t_0}\\) ise \\((L-F)\\delta N\\) alır, \\(L\\lt F\\) ise \\((F-L)\\delta N\\) öder. "
           "N notional, çünkü anapara hiç el değiştirmez; sadece faiz tutarını hesaplamak için gerekir."),
    dict(id="c04-017", t="formul", src=S + "95 (denklem 25–26)",
         q="Piyasada işlem gören FRA'lar t<sub>2</sub>'de değil t<sub>1</sub>'de takas edilir. Takas tutarı nedir ve bu kimin işine yarar?",
         a="\\[\\frac{(L_{t_1}-F_{t_0})\\delta N}{1+L_{t_1}\\delta}\\]"
           "(pozitifse alıcı alır, negatifse öder). [t<sub>0</sub>,t<sub>1</sub>]'de faiz bankanın lehine döndüyse, t<sub>1</sub>'de takas ödeme üzerindeki marjinal kredi riskini azaltır → genelde satıcı olan banka daha düşük kredi limitiyle çalışabilir."),
    dict(id="c04-018", t="atom", src=S + "95",
         q="\\(F_{t_0}\\delta N\\)'yi nasıl yorumlarız?",
         a="FRA iki faiz ödemesinin takası: bilinen \\(F_{t_0}\\delta N\\) karşılığında bilinmeyen \\(L_{t_1}\\delta N\\). "
           "\\(F_{t_0}\\delta N\\), t<sub>0</sub> itibarıyla piyasanın rastgele \\(L_{t_1}\\delta N\\) için ödemeye razı olduğu adil tutar; yani onun bugünkü 'piyasa değeri'."),
    dict(id="c04-019", t="denklem", src=S + "95 (denklem 27–28)",
         q="FRA kontrat denkleminde forward krediyi yerine koyarak FRA'yı sadece spot para piyasası ürünleriyle yaz.",
         a="\\[\\text{FRA alımı}=\\text{t}_2\\text{ vadeli kredi}+\\text{t}_1\\text{ vadeli mevduat}+\\text{t}_1\\to t_2\\text{ spot mevduat (t}_1\\text{'de yapılacak)}\\]"
           "FRA anaparaya bağlı kredi riskini yok eder (N'ler sıfırlanır), geriye faiz riski değişimi kalır."),
    dict(id="c04-020", t="denklem", src=S + "96", img="c04_strip",
         q="FRA strip: 9 aylık <b>sabit faizli</b> borçlanmayı sentetik olarak nasıl kurarsın? '3×6' ne demek?",
         a="Bugün 3 aylık nakit kredi al (\\(L_{t_0}\\)) + bir <b>3×6 FRA</b> ve bir <b>6×9 FRA</b> al. FRA'ların değişken bacakları her yenilemedeki Libor'u götürür, sabit ödemeler kalır. "
           "'3×6': t<sub>1</sub> = 3 ay, t<sub>2</sub> = 6 ay. FRA strip'leri sentetik kredi/mevduat kurmak ve swap pozisyonlarını hedge etmek için kullanılır."),
    # ---------- Eurodollar futures ----------
    dict(id="c04-021", t="atom", src=S + "96",
         q="Eurodollar futures alıcısı ne vaat eder? Fiyat ve ima edilen faiz ilişkisi nedir?",
         a="Alıcı potansiyel bir 3 aylık Eurodollar <b>mevduat sahibi</b>dir (gelecekteki mevduat faizini kilitler). t<sub>1</sub>'de \\(100(1-\\tilde F_{t_0}\\tfrac14)\\) yatırıp 3 ay sonra 100 almayı 'vaat eder'; mevduat teslim edilmez, nakdi uzlaşma yapılır. "
           "\\[\\tilde F_{t_0}=\\frac{100-Q_{t_0}}{100}\\qquad Q_{t_0}=100(1-\\tilde F_{t_0})\\]"),
    dict(id="c04-022", t="atom", src=S + "96–97 (denklem 31–33)",
         q="Forward kredi ile Eurodollar futures'taki forward oranlar neden aynı olamaz? (iki neden)",
         a="(1) Konvansiyon: forward kredi <b>money market yield</b> kullanır: \\(PV=100/(1+F\\delta)\\); futures <b>iskonto oranı</b> benzeri: \\(\\tilde{PV}=100(1-\\tilde F\\delta)\\). Tutarlar eşitse oranlar farklı olmalı. "
           "(2) Futures'ta günlük mark-to-market var; günlük kâr/zarar gecelik fonlama faiziyle korele olabilir → FRA forward'ı ile futures forward'ı arasında düzeltme gerekir."),
    dict(id="c04-023", t="formul", src=S + "97 (denklem 34–39)",
         q="Aralık ED futures 94.67'den alındı; vadede uzlaşma fiyatı 95.60. İma edilen oranlar, 'teslim' tutarları ve kazanç?",
         a="Başlangıç: \\(F=5.33\\%\\), \\(100(1-0.0533/4)=98.67\\). Vade: \\(F=4.40\\%\\), \\(100(1-0.0440/4)=98.90\\). "
           "Alıcı 98.67 yatırıp 98.90'lık kredi almış gibi tazmin edilir → <b>100 dolar başına 0.23</b> kazanç. Forward mevduat faizi %5.33'ten %4.40'a düştü. "
           "Gerçekte kazanç mark-to-market ile günlük birikir, faiz de kazanır."),
    dict(id="c04-024", t="atom", src=S + "98",
         q="CME Eurodollar kontratının (kitaptaki) parametreleri ve tasarımının başarılı olmasının üç nedeni nedir?",
         a="Mart/Haziran/Eylül/Aralık (10 yıl); vade: ayın 3. çarşambası; son işlem: vadeden 2 iş günü önce 11:00; tick 0.0025 (spot ay) = $6.25; uzlaşma: BBA Libor. "
           "Başarı: (1) Faiz yerine Q kote etmek T-bill futures'a benzetir, hedge ve arbitrajı kolaylaştırır. (2) <b>Nakdi uzlaşma</b>, kredi temini ile faiz kilitlemeyi ayırır. "
           "(3) Q ile \\(\\tilde F\\) arasındaki <b>doğrusal</b> ilişki."),
    dict(id="c04-025", t="formul", src=S + "98 (denklem 40–41)",
         q="ED futures'ın faiz riskine duyarlılığı neden sabittir? Değeri kaç?",
         a="\\(D=100(1-\\tilde F\\delta)\\Rightarrow\\dfrac{\\partial D}{\\partial\\tilde F}=-\\delta100=-25\\) (δ = 1/4). Duyarlılık sabit → ürün \\(\\tilde F\\)'e göre gerçekten <b>doğrusal</b>.",
         ex="Pratik: 1 bp = 0.01 → $1mn nominalde 0.0001 × 0.25 × 1,000,000 = <b>$25</b>."),
    dict(id="c04-026", t="kullanim", src=S + "98–99",
         q="TED spread nedir, neyi ölçer ve nasıl işlem görür?",
         a="Hazine (T-Note) faizleri ile Eurodollar futures faizleri arasındaki fark. T-Note devletin orta vadeli, ED özel sektörün kısa vadeli borçlanma maliyeti → spread <b>kredi riski</b> içerir (2007–08 krizinde bankacılık kredi riskinin ölçüsü olarak kullanıldı). "
           "ED futures strip'i benzer vadeli T-Note'a karşı işlem görür; getiri konvansiyonu farkları (BEY vs iskonto bazı) düzeltilmeli. Spread'in açılmasını bekleyen <b>uzun</b>, daralmasını bekleyen <b>kısa</b> pozisyon alır."),
    dict(id="c04-027", t="atom", src=S + "99",
         q="FRA ile Eurodollar futures'ı 6 boyutta karşılaştır.",
         a="(1) FRA OTC, esnek; ED homojen. (2) FRA <b>gizli</b>; ED şartları biliniyor. (3) FRA'da genelde teminat yok, MtM gevşek, para sadece takasta el değiştirir; ED'de teminat ve günlük MtM. "
           "(4) FRA'da karşı taraf riski var; ED'nin kredi riski önemsiz. (5) FRA faizle, ED fiyatla kote → <b>FRA satan, ED satarak hedge eder</b>. "
           "(6) <b>Fungibility:</b> aynı vadeli ED kontratları farklı zamanlarda/amaçlarla alınsa da netleşir; FRA'lar özel anlaşma yoksa aynı karşı tarafla bile netleşmez."),
    dict(id="c04-028", t="atom", src=S + "99",
         q="FRA ve ED futures arasındaki dışbükeylik (convexity) farkı nereden gelir?",
         a="ED fiyat denklemi \\(\\tilde F\\)'e göre <b>doğrusal</b>; piyasa FRA'sının fiyat denklemi (Libor ile iskontolanan takas tutarı) Libor'a göre <b>doğrusal değil</b> → <b>convexity adjustment</b> gerekir. Bu yüzden iki forward oranı farklı sembollerle gösterilir."),
    dict(id="c04-029", t="formul", src=S + "99–100 (denklem 42–43)",
         q="17 Haziran 2002: Eylül ED 96.50 (%3.50). $100mn'lık 3×6 FRA satan trader ED ile nasıl hedge eder? Ayarlanacak farklar?",
         a="FRA 19 Eyl–19 Ara (92 gün), 17 Eylül fixing'ine karşı: \\(100m\\frac{((0.035+\\Delta)-L)\\frac{92}{360}}{1+L\\frac{92}{360}}\\). "
           "ED: \\(\\alpha\\cdot1m(0.035-L)\\frac{90}{360}\\); α kontrat sayısı, iki takas tutarı mümkün olduğunca yakın olacak şekilde seçilir; FRA satan ED de <b>satar</b>. "
           "Farklar: kontrat nominali $1mn; ED'de 3 ay = 90 gün, FRA'da gerçek gün; fixing günleri 1–2 gün farklı; convexity; FRA strip'inde artan nominaller için kontrat sayısı ayarı."),
    # ---------- complications ----------
    dict(id="c04-030", t="formul", src=S + "101 (denklem 44–48)",
         q="Tahvil piyasası sentetiğinden FRA'nın alış ve satış oranlarını türet. Hangisi büyük?",
         a="Forward borçlanmak için t<sub>1</sub> tahvili <b>ask</b>'tan al, t<sub>2</sub> tahvilini <b>bid</b>'den sat: \\(1+F^{ask}\\delta=\\frac{B_1^{ask}}{B_2^{bid}}\\); tersi \\(1+F^{bid}\\delta=\\frac{B_1^{bid}}{B_2^{ask}}\\) → \\(F^{bid}\\lt F^{ask}\\). "
           "Para piyasasıyla da aynı. Pratikte FRA kotasyonu Libor'lardan bir oran türetip iki tarafa spread eklenerek ya da likit ED futures'tan yapılır."),
    dict(id="c04-031", t="atom", src=S + "101–102",
         q="FRA ile hedge'deki asimetri: değişken borçlanma maliyetini hedge eden şirket ile değişken getiriyi hedge eden şirketin net oranı ne olur?",
         a="FRA her iki yönde de <b>Libor'a</b> (offer oranı) karşı takas edilir. "
           "Borçlanma hedge'i: Libor + marj öde, FRA oranı öde, Libor al → net <b>FRA + marj</b>. "
           "Getiri hedge'i: Libid (mevduat oranı) al, FRA oranı al, Libor öde → net <b>FRA − (Libor − Libid)</b>."),
    # ---------- term structure ----------
    dict(id="c04-032", t="formul", src=S + "102 (denklem 49)",
         q="Deterministik akışlar \\(C_{t_i}\\) ödeyen risksiz bir varlık iskontolu tahvil ailesiyle nasıl fiyatlanır?",
         a="\\[A_{t_0}=\\sum_iC_{t_i}B(t_0,t_i)\\]"
           "Her akışı o tarihe ait 1 birim paranın bugünkü değeriyle çarp, topla. Kuponlu tahvilde son akış anaparayı da içerir."),
    dict(id="c04-033", t="formul", src=S + "102–103 (denklem 50–55)",
         q="İskontolu tahvil fiyatını forward oranlar ailesiyle ifade et ve türet.",
         a="Her ardışık çift için \\(1+F(t_0,t_{i-1},t_i)\\delta=B(t_0,t_{i-1})/B(t_0,t_i)\\). Payları ardışık yerine koy, \\(B(t_0,t_0)=1\\):"
           "\\[B(t_0,t_n)=\\frac{1}{(1+F(t_0,t_0,t_1)\\delta)\\cdots(1+F(t_0,t_{n-1},t_n)\\delta)}\\]"
           "Tüm tahvil fiyatları biliniyorsa forward oranlar belirlenir (ve tersi)."),
    dict(id="c04-034", t="atom", src=S + "103 (denklem 57–58)",
         q="İlk forward oran \\(F(t_0,t_0,t_1)\\) neye eşittir?",
         a="t<sub>0</sub>'da sözleşilip t<sub>0</sub>'da başlayan krediye uygulandığı için <b>spot oran</b>dır: \\(1+F(t_0,t_0,t_1)\\delta=1+L_{t_0}\\delta=1/B(t_0,t_1)\\). "
           "Forward oranları modellemek getiri/iskonto eğrisini modellemek demektir."),
    dict(id="c04-035", t="formul", src=S + "103–104 (denklem 59)",
         q="FRA kotasyonu: 3×9 4.90/4.95. $1mn için 3 ay sonra 6 aylığa sabit ödeyici kilitlemek isteyen müşteri ne yapar, takas tutarı nedir?",
         a="'3s against 9s' <b>alır</b> ve 4.95 öder. Net takas (3. ayda):"
           "\\[1{,}000{,}000\\frac{(L_3/100-0.0495)\\frac12}{1+\\frac12L_3/100}\\]"
           "\\(L_3\\): 3 ay sonra gözlenecek 6 aylık Libor. FRA'yı satan için de referans oran Libor'dur; değişmez.",
         ex="Kotasyon serisi: 1×4, 2×5, 3×6… (3 aylık); 1×7, 2×8, 3×9… (6 aylık). İlk sayı başlangıç ayı, ikincisi bitiş ayı."),
    dict(id="c04-036", t="atom", src=S + "104–105",
         q="Strips nedir, nasıl oluşur? 10 yıllık gilt kaç parçaya ayrılır?",
         a="Kuponlu devlet tahvilinin her kupon ödemesi ve anaparasının ayrı ayrı işlem gören sıfır kuponlu parçalara bölünmesi; istenirse yeniden birleştirilebilir. Risksiz iskontolu tahvilin gerçek hayattaki en yakın karşılığı. "
           "Sadece belirlenmiş dealer'lar ayırabilir/birleştirebilir; strippable tahvilleri otorite (ABD Hazinesi, Bank of England) belirler. 10 yıllık gilt → 20 kupon + anapara = <b>21</b> sıfır kuponlu tahvil.",
         ex="Kupon tarihleri ortak olmalı ki farklı tahvillerin kupon strip'leri birbirinin yerine geçebilsin → likidite artar (dipnot 15)."),
    # ---------- forcing / variation ----------
    dict(id="c04-037", t="zorlayici", src=S + "83–105",
         q="Bölüm 4'ü tek bir zincire indir: forward kredi → FRA → ED futures → iskonto eğrisi.",
         a="Forward kredi = uzun kredi + kısa mevduat (\\(1+F\\delta=B_1/B_2\\)). Anaparayı ve kredi riskini at (t<sub>1</sub>'de Libor mevduatı ekle) → FRA = faiz değişimi \\(N(L-F)\\delta\\). "
           "Bunu homojenleştir, nakdi uzlaştır, 100−faiz ile doğrusal kote et → ED futures. Forward oranları çarpınca \\(B(t_0,t_n)=\\prod1/(1+F\\delta)\\) → iskonto eğrisi."),
    dict(id="c04-038", t="varyasyon", src=S + "93–96",
         q="Varyasyon: FRA <b>satarsan</b> (sabit al, değişken öde) hangi kontrat denklemini elde edersin ve bu kimin hedge'idir?",
         a="FRA satışı = sabit faizli mevduat (t<sub>1</sub>→t<sub>2</sub>) + değişken faizli kredi. Gelecekte değişken getiri alacak birinin (ör. t<sub>1</sub>'de nakit yatıracak şirket) mevduat faizini kilitlemesi; Libid asimetrisine dikkat."),
    dict(id="c04-039", t="varyasyon", src=S + "88–90",
         q="Varyasyon: \\(L^1=\\%4\\) (3 ay, 90 gün), \\(L^2=\\%5\\) (6 ay, 180 gün). 3×6 forward oranı yaklaşık kaç? Eğri yukarı eğimliyse forward spot'a göre nerede?",
         a="\\(1+F\\cdot\\frac{90}{360}=\\frac{1+0.05\\cdot0.5}{1+0.04\\cdot0.25}=\\frac{1.025}{1.01}\\Rightarrow F\\approx5.94\\%\\). "
           "Yukarı eğimli eğride forward oran, iki spot oranın da <b>üstünde</b>; 'uzun oran ≈ kısa oran ile forward'ın ortalaması'."),
    # ---------- applications ----------
    dict(id="c04-040", t="uygulama", src=S + "106 (Alıştırma 1)",
         q="Alıştırma: 1 ED kontratı 94.13'ten alındı. Uzlaşma fiyatları 94.23, 94.03, 93.93, 93.43, 93.53. Günlük MtM ve toplam?",
         a="1 bp = $25. Değişimler: +10, −20, −10, −50, +10 bp → +$250, −$500, −$250, −$1,250, +$250. Toplam <b>−$1,500</b> (= (93.53 − 94.13) × 2500). "
           "Teminat hesabındaki faiz etkisi: günlük bakiyelere spot faiz (%6.9) uygulanarak hesaplanır; kendin yap."),
    dict(id="c04-041", t="uygulama", src=S + "106 (Alıştırma 2)",
         q="Alıştırma: Hazine müdürü 3 ay %6.73'ten borçlanmış, 6 ay %7.87'den borç vermiş, $38mn. 3×6 kotasyonları: A 6.92–83, B 6.87–78, C 6.89–80. Risk, başabaş forward, en iyi FRA, Libor 6.09 fixlerse takas?",
         a="Risk: 3 ay sonra 3 aylık yeniden fonlama faizinin yükselmesi. Başabaş: \\((1+0.0787\\cdot\\frac12)=(1+0.0673\\cdot\\frac14)(1+F\\frac14)\\Rightarrow F\\approx\\%8.86\\). "
           "FRA <b>al</b> (sabit öde) → en düşük offer: <b>Banka B, %6.87</b> (Londra konvansiyonunda önce offer). "
           "Libor %6.09: \\(38m\\frac{(0.0609-0.0687)\\cdot\\frac14}{1+0.0609\\cdot\\frac14}\\approx-\\$73{,}000\\) → hazine müdürü öder (ama nakit borçlanması daha ucuz olur).",
         ex="Gün sayısı yerine 1/4 kullanıldı; gerçek günlerle yeniden hesapla."),
    dict(id="c04-042", t="uygulama", src=S + "108 (Alıştırma 6)",
         q="Alıştırma: 3a Libor %3.2 (92 gün); 3×6 3.3–3.4; 6×9 3.6–3.7 (90'ar gün). Sentetik 9 aylık sabit kredi ve maliyeti?",
         a="3 aylık kredi al + 3×6 ve 6×9 FRA <b>al</b> (offer: 3.4 ve 3.7). "
           "\\((1+0.032\\tfrac{92}{360})(1+0.034\\tfrac{90}{360})(1+0.037\\tfrac{90}{360})=1.02615\\) → 272 günde yıllık ≈ <b>%3.46</b> (ACT/360, basit)."),
    dict(id="c04-043", t="uygulama", src=S + "106–107 (Alıştırma 4)",
         q="Alıştırma: BBA, yen Libor panelinden zayıf Japon bankalarını çıkarıp güçlü bankalar ekleyecek. Piyasa yönünden bağımsız olarak bundan nasıl kâr edersin?",
         a="Yen Libor'un mutlak seviyesi değil, Tibor'a <b>göre</b> düşmesi bekleniyor → <b>Libor öde, Tibor al</b>: yen Libor FRA'sı <b>sat</b> (sabit al, Libor öde) + aynı vadeli Tibor FRA'sı <b>al</b> (sabit öde, Tibor al). "
           "Sabit bacaklar ve paralel faiz hareketleri birbirini büyük ölçüde götürür; geriye (Tibor − Libor) spread'i kalır, tek önemli değişken BBA kararı. "
           "Gerçek olayda Libor tek günde 8 bp düştü, spread 17 bp'den ~22 bp'ye açıldı; Japon bankalarının panelde kalacağına oynayıp spread'de kısa olan dealer'lar zarar etti.",
         ex="Spread'in hangi oran eksi hangisi olarak tanımlandığına göre al/sat yönünü her zaman çizerek kontrol et."),
    dict(id="c04-044", t="uygulama", src=S + "84, 96",
         q="Haftalık uygulama: TL faiz eğrisinde (ör. TLREF vadelileri ya da TL repo/mevduat oranları) iki vade seç. Ima edilen forward oranı \\(1+F\\delta=(1+L^2\\delta_2)/(1+L^1\\delta_1)\\) ile hesapla ve bir 'FRA strip' ile sentetik sabit faizli TL borçlanması kur.",
         a="Açık uçlu. Kontrol: forward oran eğri yukarı eğimliyse iki spot oranın üstünde, aşağı eğimliyse altında olmalı. Kullandığın oranların konvansiyonunu (ACT/365?) ve kaynağını not et."),
]
