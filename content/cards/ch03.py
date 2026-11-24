CHAPTER = {"no": 3, "title": "Nakit akışı mühendisliği ve forward kontratlar", "pages": "47–81"}

T2 = [(0, "$t_0$"), (1, "$t_1$")]
T3 = [(0, "$t_0$"), (1, "$t_1$"), (2, "$t_2$")]

DIAGRAMS = {
    "c03_loan": ("eq", [
        {"title": "Kredi (borçlu gözünden)", "dates": T2, "flows": [(0, +0.7, "+USD 100"), (1, -0.9, "−USD 105")]},
        {"title": "Aynı kredi (borç veren gözünden) = mevduat", "dates": T2, "flows": [(0, -0.7, "−USD 100"), (1, +0.9, "+USD 105")]},
    ], ["×(−1)"]),
    "c03_swap_attr": {"title": "Değişken (Libor) öde, forward oranı (sabit) al", "dates": T3, "flows": [
        (2, +0.6, r"$+F_{t_0}\delta N$  ($t_0$'da belli)"), (2, -0.6, r"$-L_{t_1}\delta N$  ($t_1$'de belli)", True, 0.18)]},
    "c03_fxfwd": {"title": "Forward: t1'de USD 100 al, EUR öde", "dates": T2, "flows": [
        (1, +0.8, "+USD 100"), (1, -0.8, r"$-(100/F_{t_0})$ EUR", False, 0.18)],
        "note": "t0'da hiçbir şey el değiştirmez"},
    "c03_fxfwd_eq": ("eq", [
        {"title": "(d) EUR kredisi", "dates": T2, "flows": [
            (0, +0.6, r"$+C^{EUR}_{t_0}$"), (1, -0.8, r"$-(100/F_{t_0})$ EUR")]},
        {"title": "(f) Spot: EUR ver, USD al", "dates": T2, "flows": [
            (0, -0.6, r"$-C^{EUR}_{t_0}$"), (0, +0.6, r"$+C^{USD}_{t_0}$", False, 0.18)]},
        {"title": "(e) USD mevduatı", "dates": T2, "flows": [
            (0, -0.6, r"$-C^{USD}_{t_0}$"), (1, +0.8, "+USD 100")]},
        {"title": "(a) = FX forward", "dates": T2, "flows": [
            (1, +0.8, "+USD 100"), (1, -0.8, r"$-(100/F_{t_0})$ EUR", False, 0.18)]},
    ], ["+", "+", "="]),
    "c03_synth_usd_bond": ("eq", [
        {"title": "Spot EUR al (USD öde)", "dates": T2, "flows": [
            (0, -0.6, r"$-B(t_0,t_1)$ USD"), (0, +0.6, "+EUR", False, 0.18)]},
        {"title": "EUR cinsi iskontolu tahvil al", "dates": T2, "flows": [
            (0, -0.6, "−EUR"), (1, +0.8, "+EUR (vade)")]},
        {"title": "Vadedeki EUR'yu forward sat", "dates": T2, "flows": [
            (1, -0.8, "−EUR"), (1, +0.8, r"+USD 1.00 ($F_{t_0}$ ile)", False, 0.18)]},
        {"title": "= Sentetik risksiz USD iskontolu tahvil", "dates": T2, "flows": [
            (0, -0.6, r"$-B(t_0,t_1)$ USD"), (1, +0.8, "+USD 1.00")]},
    ], ["+", "+", "="]),
    "c03_fwd_payoff": ("payoff", {"title": "Forward: uzun ve kısa pozisyon",
        "xlabel": r"Vadedeki fiyat $F_{t_1}$", "ylabel": "Kâr / zarar",
        "lines": [([80, 120], [-20, 20], "uzun: eğim +1"), ([80, 120], [20, -20], "kısa: eğim −1", "dashed")],
        "marks": [(100, r"$F_{t_0}$")]}),
    "c03_synth_zbill": ("eq", [
        {"title": "Spot: Z ver, X al", "dates": T2, "flows": [(0, -0.6, "−Z (100 Z'nin bugünkü değeri)"), (0, +0.6, "+X", False, 0.18)]},
        {"title": "X cinsi T-bill al / X'i borç ver", "dates": T2, "flows": [(0, -0.6, "−X"), (1, +0.8, r"$+(1+r^*\delta)X$")]},
        {"title": "Forward: X ver, Z al", "dates": T2, "flows": [(1, -0.8, r"$-(1+r^*\delta)X$"), (1, +0.8, "+100 Z", False, 0.18)]},
        {"title": "= Sentetik Z cinsi T-bill (nominal 100 Z)", "dates": T2, "flows": [(0, -0.6, "−Z"), (1, +0.8, "+100 Z")]},
    ], ["+", "+", "="]),
    "c03_synth_spot": ("eq", [
        {"title": "X mevduatı (yatır)", "dates": T2, "flows": [(0, -0.6, "−X"), (1, +0.8, "+X faiziyle")]},
        {"title": "USD kredisi (borçlan)", "dates": T2, "flows": [(0, +0.6, "+USD"), (1, -0.8, "−USD faiziyle")]},
        {"title": "Forward: X sat, USD al (t1)", "dates": T2, "flows": [(1, -0.8, "−X faiziyle"), (1, +0.8, "+USD faiziyle", False, 0.18)]},
        {"title": "= Sentetik spot USD alımı", "dates": T2, "flows": [(0, -0.6, "−X"), (0, +0.6, "+USD", False, 0.18)]},
    ], ["+", "+", "="]),
    "c03_cross": ("eq", [
        {"title": "TWD ile USD al", "dates": [(0, "$t_0$")], "flows": [(0, -0.6, "−TWD"), (0, +0.6, "+USD", False, 0.12)]},
        {"title": "USD ile CHF al", "dates": [(0, "$t_0$")], "flows": [(0, -0.6, "−USD"), (0, +0.6, "+CHF", False, 0.12)]},
        {"title": "= Çapraz kur: TWD ile CHF al", "dates": [(0, "$t_0$")], "flows": [(0, -0.6, "−TWD"), (0, +0.6, "+CHF", False, 0.12)]},
    ], ["+", "="]),
    "c03_fxswap": ("eq", [
        {"title": "USD mevduatı", "dates": T2, "flows": [(0, -0.6, "−USD"), (1, +0.8, "+USD faiziyle")]},
        {"title": "EUR kredisi", "dates": T2, "flows": [(0, +0.6, "+EUR"), (1, -0.8, "−EUR faiziyle")]},
        {"title": "= FX swap (tek fiş): bugün spot, vadede ters forward", "dates": T2, "flows": [
            (0, +0.6, "+EUR"), (0, -0.6, "−USD", False, 0.18), (1, +0.8, "+USD faiziyle"), (1, -0.8, "−EUR faiziyle", False, 0.18)]},
    ], ["+", "="]),
    "c03_fxswap_spot": ("eq", [
        {"title": "FX swap", "dates": T2, "flows": [
            (0, +0.6, "+EUR"), (0, -0.6, "−USD", False, 0.18), (1, +0.8, "+USD faiziyle"), (1, -0.8, "−EUR faiziyle", False, 0.18)]},
        {"title": "Spot: EUR ver, USD al", "dates": T2, "flows": [(0, -0.6, "−EUR"), (0, +0.6, "+USD", False, 0.18)]},
        {"title": r"= Forward USD alımı ($F_{t_0}$ kuruyla)", "dates": T2, "flows": [
            (1, +0.8, "+USD"), (1, -0.8, "−EUR", False, 0.18)]},
    ], ["+", "="]),
    "c03_mtm": ("eq", [
        {"title": r"Uzun futures: her akşam kapat-aç ($f_t>f_{t+1}>f_{t+2}=f_{t+3}$)",
         "dates": [(0, "t"), (1, "t+1"), (2, "t+2"), (3, "t+3=T")], "flows": [
            (1, -0.6, r"$f_{t+1}-f_t$"), (2, -0.6, r"$f_{t+2}-f_{t+1}$"), (3, 0.0001, "0")]},
        {"title": "Uzun forward: tek akış vadede", "dates": [(0, "t"), (1, "t+1"), (2, "t+2"), (3, "t+3=T")], "flows": [
            (3, -0.95, r"$F_{t+3}-F_t$")]},
    ], ["vs"]),
    "c03_carry": ("eq", [
        {"title": "USD borçlan", "dates": [(0, "$t_0$"), (1, "T")], "flows": [(0, +0.6, r"$+S_{t_0}$"), (1, -0.8, r"$-(1+r\delta)S_{t_0}$")]},
        {"title": "Spot kahve al + T'ye kadar depola", "dates": [(0, "$t_0$"), (1, "T")], "flows": [
            (0, -0.6, r"$-S_{t_0}$"), (1, -0.4, r"$-q(T-t_0)$ depolama"), (1, +0.8, "+1 birim kahve", False, 0.18)]},
        {"title": "= Uzun kahve futures (vade T)", "dates": [(0, "$t_0$"), (1, "T")], "flows": [
            (1, -0.8, r"$-f_{t_0}$"), (1, +0.8, "+1 birim kahve", False, 0.18)]},
    ], ["+", "="]),
    "c03_contango": ("payoff", {"title": "Vadeli fiyat eğrisi",
        "xlabel": "Vade", "ylabel": "Vadeli fiyat",
        "lines": [([0, 1, 2, 3], [100, 103, 106, 109], "contango (ör. altın)"),
                  ([0, 1, 2, 3], [100, 97, 94.5, 92.5], "backwardation (ör. petrol)", "dashed")]}),
}

S = "s. "
CARDS = [
    # ---------- intro / synthetic ----------
    dict(id="c03-001", t="atom", src=S + "47",
         q="Bölüm 3'ün temel önermesi nedir? Hangi varsayımlarla çalışılır?",
         a="Tüm finansal enstrümanlar <b>nakit akışı paketleri</b> olarak görülebilir; akışlar kopyalanıp yeniden paketlenerek sentetikler kurulur ve yöntem bir <b>kontrat denklemiyle</b> özetlenir. "
           "Varsayımlar: <b>temerrüt riski yok</b> ve sadece <b>statik replikasyon</b> (pozisyon vadeye kadar değiştirilmez; dinamik replikasyon Bölüm 7)."),
    dict(id="c03-002", t="atom", src=S + "47",
         q="Sentetik (replike eden portföy) nedir ve neden kurarız?",
         a="Bir enstrümanın ömrü boyunca ürettiği nakit akışlarını, <b>daha basit ve likit</b> enstrümanlardan oluşan bir portföyle birebir kopyalamak. "
           "Bileşenler orijinalden daha kolay fiyatlanır, anlaşılır ve analiz edilir → fiyatlama, hedge ve risk anlayışı için."),
    dict(id="c03-003", t="atom", src=S + "48",
         q="Neftci'ye göre bir 'nakit akışı'nı tanımlayan üç özellik nedir?",
         a="Belirli bir <b>zamanda</b>, belirli bir <b>para biriminde</b>, belirli bir <b>kredi riskiyle</b> yapılan ödeme veya tahsilat."),
    dict(id="c03-004", t="diyagram", src=S + "48 (Şekil 3-1a)", img="c03_loan",
         q="Çiz: %5 faizle 1 yıllık 100 USD kredi, önce borçlu sonra borç veren gözünden. İkisi arasındaki ilişki ne?",
         a="Borçlu: t<sub>0</sub>'da +100, t<sub>1</sub>'de −105. Borç veren için diyagram ters döner (−1 ile çarp) → mevduat. "
           "Alış-satış farkı açısından faiz <b>ask</b> oranıdır."),
    dict(id="c03-005", t="atom", src=S + "49 (Şekil 3-1b)",
         q="Temerrüt riskli bir mevduatın nakit akış diyagramı risksiz olandan nasıl farklıdır?",
         a="t<sub>1</sub>'de <b>iki durum</b> çizilir: temerrüt yoksa +105, temerrüt varsa 0 (kısmi geri kazanım yok varsayımıyla). Belirsizlik, dünya durumlarına göre ayrı akışlarla gösterilir."),
    dict(id="c03-006", t="atom", src=S + "49–50",
         q="Nakit akışlarının hangi dört 'özniteliği' takas edilerek farklı enstrüman aileleri doğar?",
         a="(1) <b>Para birimi</b> → spot FX. (2) <b>Piyasa riski</b> (değişken vs sabit) → swaplar. "
           "(3) <b>Kredi riski</b> → kredi enstrümanları (temerrüde bağlı ödeme karşılığında garanti ücret; ör. AA akışları BBB ile). "
           "(4) <b>Volatilite</b> → volatilite (vol) swapları: sabit volatilite karşılığı [t<sub>1</sub>,t<sub>2</sub>]'de gerçekleşen volatilite."),
    dict(id="c03-007", t="diyagram", src=S + "50 (Şekil 3-3)", img="c03_swap_attr",
         q="Çiz: N nominal üzerinden t<sub>2</sub>'de \\(L_{t_1}\\) öde, \\(F_{t_0}\\) al. Hangi oran ne zaman belli olur?",
         a="\\(F_{t_0}\\) t<sub>0</sub>'da sabitlenir (forward faiz). \\(L_{t_1}\\) t<sub>0</sub>'da bilinmez, t<sub>1</sub>'de öğrenilir. Ödeme t<sub>2</sub>'de. "
           "Değişken riski sabit riskle takas eden bu yapı bir <b>swap</b>; petrol vb. emtialar için de kurulabilir."),
    # ---------- forwards ----------
    dict(id="c03-008", t="atom", src=S + "51",
         q="Forward, futures ve para piyasası ürünleri sentetik kurmak için neden ideal?",
         a="Genelde <b>doğrusal</b> → statik replikasyon mümkün. Çoğu çok <b>likit</b>. Döviz forward'larında dayanak <b>homojen</b> (bir para birimi), bu da teknik komplikasyonları ortadan kaldırır. "
           "Faiz forward/vadelileri daha zor (Bölüm 4)."),
    dict(id="c03-009", t="atom", src=S + "51",
         q="Likit USD/CHF forward'ları İsviçreli bir bankaya ne kazandırır?",
         a="CHF cinsi likit ürün azken, bugün USD alıp satarak USD cinsi bir enstrümanla istenen işlemi yapabilir; forward ile gelecekteki USD akışlarını bugünden CHF'ye çevirir. "
           "Pozisyona <b>giriş ve çıkış t<sub>0</sub>'da sabitlenir</b> → kur riski almadan başka para birimindeki piyasaları kullanabilir."),
    dict(id="c03-010", t="denklem", src=S + "51–52 (Şekil 3-6)", img="c03_synth_usd_bond",
         q="EUR tahvil piyasası ve FX ile <b>sentetik risksiz USD iskontolu tahvil</b> nasıl kurulur?",
         a="1) Spot EUR al (USD öde). 2) Aynı vade ve kredi riskli EUR cinsi iskontolu tahvili al. 3) Vadede gelecek EUR'yu bugünden <b>forward sat</b> (\\(F_{t_0}\\)). "
           "Toplam: bugün USD öde, vadede bilinen USD al → arbitrajsızlıkta USD tahvili ile aynı akışlar. EUR akışları dikey toplamda sıfırlanır."),
    dict(id="c03-011", t="atom", src=S + "52",
         q="Forward kontratın tanımı nedir? Spot fiyat kontratta yer alır mı?",
         a="t<sub>0</sub>'da yazılan; t<sub>1</sub>&gt;t<sub>0</sub> tarihinde N birim dayanağı \\(F_{t_0}\\) forward fiyatından teslim alma (verme) taahhüdü. "
           "t<sub>0</sub>'da hiçbir şey el değiştirmez. Spot fiyat \\(S_{t_0}\\) kontratta <b>yazmaz</b>; takasta \\(F_{t_0}\\) kullanılır. Taraflar N, vade vb. şartları serbestçe ayarlar (esnek)."),
    dict(id="c03-012", t="atom", src=S + "52–53",
         q="Bir forward işlemi hangi koşullar sağlanınca <b>futures</b> olur?",
         a="Büyüklük, vade ve diğer şartlar önceden belirlenmiş <b>homojen kontrat</b>; <b>resmi borsada</b> işlem; karşı taraf riskinin <b>takas odasına</b> devri; resmi <b>mark-to-market</b>."),
    dict(id="c03-013", t="diyagram", src=S + "53 (Şekil 3-7)", img="c03_fwd_payoff",
         q="Çiz: forward'da uzun ve kısa pozisyonun kâr/zarar diyagramı. Başlangıç değeri neden x ekseninde?",
         a="Uzun: \\(F_{t_1}-F_{t_0}\\); kısa: \\(F_{t_0}-F_{t_1}\\). Başlangıçta nakit ödenmediği için t<sub>0</sub> değeri x ekseninde, yani piyasa değeri <b>sıfır</b>. "
           "Vadede spot ve forward fiyat aynı (ya da çok yakın): \\(S_{t_1}\\approx F_{t_1}\\)."),
    dict(id="c03-014", t="atom", src=S + "53–54",
         q="Kitaptaki 6 temel forward/futures türünü say.",
         a="(1) Döviz (FX-forward). (2) Kredi ve mevduat (forward loan/<b>forward-forward</b>; forward krediler likit değil, onlar üzerindeki futures en likitler arasında). "
           "(3) Emtia (petrol, mısır, altın, hava durumu bile). (4) Hisse ve endeks (sepet teslim edilemez → <b>nakdi uzlaşma</b>). "
           "(5) Swap futures (nakdi; OTC forward piyasası baskın). (6) Volatilite endeksleri."),
    # ---------- currency forward engineering ----------
    dict(id="c03-015", t="diyagram", src=S + "54 (Şekil 3-8a)", img="c03_fxfwd",
         q="Çiz: t<sub>1</sub>'de 100 USD'yi EUR karşılığı forward almanın nakit akışları. t<sub>0</sub> değeri kaçtır?",
         a="t<sub>1</sub>'de +USD 100, −(100/\\(F_{t_0}\\)) EUR. \\(F_{t_0}\\) iki taraf da peşin ödeme istemeyecek şekilde seçildiği için başlangıç değeri <b>sıfır</b>; sonra piyasa hareketiyle pozitif/negatif olabilir."),
    dict(id="c03-016", t="atom", src=S + "54",
         q="Herhangi bir doğrusal enstrümanı mühendislikle ayrıştırmanın 4 adımlı genel yöntemi nedir?",
         a="1) Nakit akış diyagramıyla başla. 2) Dikdörtgenleri (akışları) ayrı diyagramlara ayır. "
           "3) Seçilmiş tarihlere yeni akışlar <b>ekleyip çıkararak</b> her parçayı oyuncuların alıp satacağı anlamlı bir kontrata çevir. "
           "4) Dikey toplamda eklenen akışlar birbirini götürmeli ve orijinal akışlar geri gelmeli."),
    dict(id="c03-017", t="atom", src=S + "55",
         q="Forward'ın ayrılmış iki akışına (t<sub>1</sub>'de sadece EUR ödeme / sadece USD alma) neden yeni akış eklemek gerekir? Yeni akışlar neden t<sub>0</sub>'a eklenir?",
         a="Karşılıksız ödeme yapan bir akışı kimse almaz, karşılıksız alanı da kimse satmaz → işlem görebilir kontrat değiller. "
           "t<sub>0</sub>'a eklemek en basit sentetiği verir; başka bir tarihe eklemek daha karmaşık, daha az likit ve genelde daha pahalı bir sentetik üretir (dipnot 2)."),
    dict(id="c03-018", t="denklem", src=S + "55–58 (Şekil 3-8)", img="c03_fxfwd_eq",
         q="Para piyasası sentetiği: FX forward (EUR karşılığı USD al) hangi üç işlemle kurulur?",
         a="(d) Bankalar arası <b>EUR kredisi</b> al → (f) bu EUR ile <b>spot USD al</b> → (e) USD'yi bankalar arası <b>mevduata</b> yatır. "
           "t<sub>0</sub>'daki \\(C^{EUR}\\) ve \\(C^{USD}\\) birbirini götürür; geriye forward'ın t<sub>1</sub> akışları kalır."),
    dict(id="c03-019", t="formul", src=S + "57 (denklem 1–2)",
         q="Sentetikteki \\(C^{USD}_{t_0}\\) ve \\(C^{EUR}_{t_0}\\) nasıl hesaplanır? Hangi gün sayımı?",
         a="\\[C^{USD}_{t_0}=\\frac{100}{1+L^{USD}_{t_0}\\frac{t_1-t_0}{360}}\\qquad C^{EUR}_{t_0}=\\frac{100/F_{t_0}}{1+L^{EUR}_{t_0}\\frac{t_1-t_0}{360}}\\]"
           "Eurodollar için ACT/360 ve para piyasası konvansiyonu. Yurtiçi ya da Eurosterling mevduatı olsaydı 365 (dipnot 3)."),
    dict(id="c03-020", t="atom", src=S + "57",
         q="Para piyasası ürünlerini karşılaştır: mevduat/kredi, CD, T-bill, CP, Euro-CP (vade, kotasyon, takas, devredilebilirlik).",
         a="<b>Mevduat/kredi:</b> &lt;1 yıl; yurtiçi aynı gün, Euro 2 iş günü; kayıtsız, devredilemez. "
           "<b>CD:</b> 1 yıla kadar; kupon (bazen iskontolu); getiri bazlı kotasyon; genelde hamiline, devredilebilir. "
           "<b>T-bill:</b> 13, 26, 52 hafta; ABD/İngiltere'de iskonto bazlı; hamiline. "
           "<b>CP:</b> 1–270 gün; iskontolu; aynı gün takas; hamiline. "
           "<b>Euro-CP:</b> 2–365 gün (çoğu 30 ya da 180); iskontolu ihraç, getiriyle kote; 2 iş günü takas."),
    dict(id="c03-021", t="atom", src=S + "58",
         q="T-bill sentetiği: FX forward (EUR karşılığı USD al) hazine bonolarıyla nasıl kurulur?",
         a="(d) 1/\\(F_{t_0}\\) birim EUR bonosunu <b>ödünç alıp sat</b> (kısa) → \\(B^{EUR}/F_{t_0}\\) EUR elde et. (f) EUR'yu spot USD'ye çevir. "
           "(e) 1 birim USD bonosu al. t<sub>1</sub>'de bonolar nominalden itfa olunca EUR 100/\\(F_{t_0}\\) karşılığı USD 100 takas edilmiş olur."),
    dict(id="c03-022", t="atom", src=S + "58",
         q="Aynı enstrüman için birden fazla sentetik varsa hangisi seçilir?",
         a="(1) En <b>ucuz</b>. (2) En <b>likit</b> (ceteris paribus genelde en ucuzu). (3) <b>Düzenleyici</b> açıdan en uygun. (4) <b>Bilanço</b> açısından en uygun. Sonuç bir uzlaşmadır."),
    dict(id="c03-023", t="atom", src=S + "58",
         q="Kredi ve T-bill sentetiği arasında serbestçe geçiş yapmamızı sağlayan varsayım nedir?",
         a="<b>Kredi riski yok</b> varsayımı. Kredi riski hesaba katılsa kredilerin akışları temerrüt durumlarıyla çizilmeli; T-bill'lerde temerrüt riski yok."),
    # ---------- pricing ----------
    dict(id="c03-024", t="formul", src=S + "59 (denklem 3–5)",
         q="Sentetikten başlayarak <b>covered interest parity</b> formülünü türet.",
         a="Spot ayağında değerler eşit olmalı: \\(C^{USD}_{t_0}=C^{EUR}_{t_0}e_{t_0}\\). (1) ve (2)'yi yerine koy:"
           "\\[F_{t_0}=e_{t_0}\\frac{1+L^{USD}_{t_0}\\frac{t_1-t_0}{360}}{1+L^{EUR}_{t_0}\\frac{t_1-t_0}{360}}\\]"
           "Bilinmeyen \\(F_{t_0}\\), t<sub>0</sub>'da gözlenen değişkenlerle ifade edilir."),
    dict(id="c03-025", t="atom", src=S + "59 (dipnot 5)",
         q="Forward kuru hesaplamak için bir döviz kuru tahmin modeli kullanmak neden yanlış?",
         a="CIP forward'ı bugün gözlenen spot ve faizlerle tamamen belirler; <b>tahmin gerektirmez</b>. Tahmin modeliyle fiyat vermek yanlış piyasa fiyatı üretir ve <b>arbitraj fırsatı</b> yaratır."),
    dict(id="c03-026", t="formul", src=S + "59 (denklem 6–7)",
         q="T-bill sentetiğinden forward kur formülünü yaz. Para piyasası formülünden ne zaman sapar?",
         a="\\[F_{t_0}B(t_0,t_1)^{USD}=e_{t_0}B(t_0,t_1)^{EUR}\\Rightarrow F_{t_0}=e_{t_0}\\frac{B(t_0,t_1)^{EUR}}{B(t_0,t_1)^{USD}}\\]"
           "Bono ve mevduat piyasaları eşit likit ve kredi riski yoksa sonuçlar çok yakın. Pratikte likidite ve kredi riski farkları sonuçları ayrıştırır (dipnot 6)."),
    # ---------- contractual equation ----------
    dict(id="c03-027", t="denklem", src=S + "60 (denklem 8)",
         q="Kitabın ilk <b>kontrat denklemini</b> yaz: FX forward (EUR karşılığı USD al) = ?",
         a="\\[\\text{FX forward (USD al/EUR)}=\\text{EUR borçlan }(t_0\\to t_1)+\\text{spot: EUR ile USD al}+\\text{USD mevduat }(t_0\\to t_1)\\]"
           "Herhangi iki para birimine uygulanabilir."),
    dict(id="c03-028", t="atom", src=S + "60",
         q="Kontrat denklemi hangi 4 (gerçekçi olmayan) varsayımla yazılır? '=' işareti tam olarak neyi söyler?",
         a="Varsayımlar: işlem maliyeti yok, alış-satış farkı yok, kredi riski yok, likit piyasalar. "
           "'=' sol taraftaki kontratın, sağdakilerin <b>birlikte</b> ürettiği aynı nakit akışlarını ve risk özelliklerini ürettiğini söyler; parasal değerlerin her zaman eşit olduğunu <b>söylemez</b>. "
           "Sağdaki bir kontrat o ekonomide var bile olmayabilir. Varsayımlar sağlanırsa arbitraj değerleri eşitler."),
    dict(id="c03-029", t="atom", src=S + "64",
         q="Kontrat denklemini cebirsel olarak düzenlerken eksi işareti ne anlama gelir?",
         a="Bir kontratı diğer tarafa geçirince işareti değişir = nakit akışları ters döner. Eksi mevduat = <b>kredi</b>; eksi kredi = mevduat; "
           "eksi spot işlem = <b>para birimlerinin yer değiştirmesi</b>; eksi uzun forward = kısa forward."),
    # ---------- applications ----------
    dict(id="c03-030", t="formul", src=S + "61 (denklem 9–12)",
         q="Stopaj problemi: Sıfır kuponlu tahvil 92, nominal 100, faize %20 stopaj. Kazanılan ve eline geçen faiz?",
         a="Kazanılan: 100 − 92 = 8. Eline geçen: 8 − 0.2(8) = <b>6.4</b>. Sentetik aynı riski stopajsız sağlayabilirse müşteriye çok daha yüksek net getiri sunulur."),
    dict(id="c03-031", t="denklem", src=S + "61–63 (denklem 13–15, Şekil 3-9)", img="c03_synth_zbill",
         q="Stopajdan kaçınmak için <b>sentetik Z cinsi T-bill</b>'in kontrat denklemini türet.",
         a="(13): FX forward (Z sat/X al) = kısa Z bono + spot (Z ile X al) + X bono al. Z bonosunu sola al, işaretleri çevir:"
           "\\[\\text{Uzun Z bono}=\\text{FX forward (Z al/X sat)}+\\text{spot (Z ile X al)}+\\text{X bono al}\\]"
           "Mantık: fonları stopaj olmayan başka bir para birimini <b>araç (vehicle)</b> olarak kullanarak zamanda taşı; giriş ve çıkış t<sub>0</sub>'da sabit."),
    dict(id="c03-032", t="atom", src=S + "63",
         q="1997 Hokkaido Takushoku olayı: 'Japon primi' ne oldu ve Japon bankalar ne yaptı?",
         a="Japon bankaların Eurodollar fonlama maliyeti, benzer ABD bankalarının ~30 bp altından ~40 bp üstüne çıktı. "
           "Bankalar yen borçlanıp yeni spot satarak dolar aldı ve forward'da yen alıp dolar sattı → USD/JPY forward'ı belirgin şekilde 'richen' etti (pahalandı). Sentetik USD kredisi.",
         ex="1 baz puan = %0.01; %1 = 100 bp."),
    dict(id="c03-033", t="denklem", src=S + "63–64 (denklem 16–18)",
         q="Kontrat denkleminden <b>sentetik USD kredisi</b>ni türet (USD/JPY).",
         a="(16) FX forward (USD sat/JPY al) = USD borçlan + spot (USD ver, JPY al) + JPY mevduat. Krediyi yalnız bırak, işaretleri çevir:"
           "\\[\\text{USD kredisi}=\\text{FX forward (USD sat/JPY al)}+\\text{spot (JPY ile USD al)}+\\text{JPY borçlan}\\]"
           "Japon bankaların yaptığı tam olarak buydu."),
    dict(id="c03-034", t="denklem", src=S + "64–65 (denklem 19, Şekil 3-10)", img="c03_synth_spot",
         q="Sermaye kontrolü: X ülkesinde spot USD alımı yasak. <b>Sentetik spot</b> nasıl kurulur?",
         a="\\[\\text{Spot USD al (X ile)}=\\text{FX forward (X sat/USD al, }t_1)+\\text{USD borçlan }(t_0)+\\text{X mevduat }(t_0\\to t_1)\\]"
           "Öncülleri <b>paralel krediler</b>; özellikle Brezilya'da yaygındı. USD borçlanması yabancı bir karşı tarafla yapılır (dipnot 8)."),
    dict(id="c03-035", t="denklem", src=S + "65–66 (denklem 20, Şekil 3-11)", img="c03_cross",
         q="Tayvan'da CHF almak isteyen trader neden iki işlem yapar? Kontrat denklemini yaz.",
         a="\\[\\text{TWD ile spot CHF al}=\\text{TWD ile USD al}+\\text{USD ile CHF al}\\]"
           "USD/TWD ve USD/CHF daha likit, işlem maliyeti düşük → burada <b>sentetik daha ucuz</b>. Ders: bir enstrümanı almadan önce aynı işi gören daha ucuz bir sentetik var mı bak. "
           "Fiyat farkları işlem maliyeti, likidite ve hukuki yapı yüzünden her zaman arbitrajla kapatılamaz."),
    # ---------- FX swaps ----------
    dict(id="c03-036", t="diyagram", src=S + "67 (Şekil 3-12)", img="c03_fxswap",
         q="Çiz: FX swap. Neftci'ye göre iki yorumu nedir?",
         a="(1) Aynı fişe yazılmış, farklı para birimlerinde bir para piyasası <b>mevduatı ve kredisi</b>. "
           "(2) Aynı fişte iki para biriminin <b>spot alınıp forward satılması</b>."),
    dict(id="c03-037", t="denklem", src=S + "67–68 (Şekil 3-13)", img="c03_fxswap_spot",
         q="Kontrat denklemi: FX swap + spot işlem = ?",
         a="<b>Outright forward</b> (\\(F_{t_0}\\) ile USD alımı). Spot ayağı FX swap'ın t<sub>0</sub> akışlarını götürür, geriye vadedeki değişim kalır."),
    dict(id="c03-038", t="atom", src=S + "67",
         q="FX swap'ta taraflar t<sub>1</sub>'de neden t<sub>0</sub>'dakinden farklı tutarlar değişir?",
         a="Bir taraf daha yüksek faiz kazandıracak para birimini veriyor; bu 'kaybı' telafi edilmeli. Telafi, t<sub>1</sub>'de orantılı olarak daha yüksek bir ödemeyle döner → faiz farkı FX swap'ta belirleyici."),
    dict(id="c03-039", t="kullanim", src=S + "67–68",
         q="Bankalar outright forward ya da kredi+mevduat sentetiği yerine neden FX swap kullanır? (4 avantaj)",
         a="(1) <b>Tek alış-satış farkı</b> ödenir (sentetikte iki ayrı spread). (2) Bankalar arası ürün; bankalar her gün işlem yapar → düşük <b>karşı taraf riski</b>. "
           "(3) <b>Likidite:</b> mevduat alıp satmıyor, takas ediyorsun → fiyatı oynatmadan iki para biriminde borçlanıp borç verebilirsin. "
           "(4) <b>Bilanço dışı:</b> kredi+mevduat sentetiği aktif ve pasifi büyütür (yeni kredi riski, sermaye); FX swap'ın bilanço etkisi küçük."),
    dict(id="c03-040", t="formul", src=S + "68–69",
         q="Outright forward EUR/USD 1.0210/1.0220, spot 1.0202/1.0205. Forward puanları nedir?",
         a="Forward − spot: bid 1.0210 − 1.0202 = <b>8</b>, ask 1.0220 − 1.0205 = <b>15</b> → 8/15. Gerçekte puanlar doğrudan (5) ya da (7) denkleminden belirlenir."),
    dict(id="c03-041", t="formul", src=S + "69–70 (denklem 21–25)",
         q="Bankalar neden outright yerine <b>forward puanı</b> kote eder? Matematiksel olarak göster.",
         a="\\[F_{t_0}-e_{t_0}\\cong(r^d_{t_0}-r^f_{t_0})\\frac{t_1-t_0}{360}e_{t_0}\\Rightarrow\\partial(F-e)\\cong(r^d-r^f)\\frac{t_1-t_0}{360}\\partial e\\cong0\\]"
           "Faizler sabitken normal günlük kur hareketi puanları neredeyse değiştirmez. Örnek: \\(0.0133\\times90/360\\times0.0100=0.00003325\\); dört ondalıkta ihmal edilebilir. "
           "Böylece spot kur riski spot trader'da, faiz farkı riski forward trader'da kalır → <b>forward FX 'gizli' bir faiz kontratıdır</b>."),
    # ---------- futures ----------
    dict(id="c03-042", t="atom", src=S + "70",
         q="Futures ile forward fiyatları aynı dayanakta bile neden farklılaşabilir?",
         a="Futures <b>homojen</b> olmalı: vade ve teslim şartları belli ama oyunculara son dakika seçenekleri bırakır; bu 'opsiyonların' piyasa değeri olabilir. "
           "Futures <b>her zaman</b> mark-to-market edilir (forward'da isteğe bağlı) → akışlar değişir, ılımlı dışbükeylikler doğar."),
    dict(id="c03-043", t="atom", src=S + "70–71",
         q="CBOT soya fasulyesi örneğinden: futures pozisyonları neden çoğunlukla teslimatla bitmez? Amaç teslimatsa hangisi daha uygun?",
         a="Teslim alan belirli bir türü (No.2 sarı nominalden; No.1 +6 cent, No.3 −6 cent) alır; aynı miktarı başka yerden daha iyi şartlarla bulabilir → pozisyon vadeden önce ters işlemle kapatılır. "
           "Amaç teslimatsa, teslim tarihi esnek olan <b>forward</b> daha uygun.",
         ex="Kitaptaki örnek şartname: 5000 bushel, tick ¼ cent = $12.50, günlük limit 50 cent = $2500. Borsalar şartnameyi değiştirebilir; güncelini kontrol et."),
    dict(id="c03-044", t="atom", src=S + "71",
         q="LIFFE 3 aylık Euro Libor vadelisi (kitaptaki örnek): fiyat nasıl kote edilir ve bunun mühendislik açısından önemi ne?",
         a="Fiyat = <b>100 − faiz</b> (üç ondalık; uzlaşmada BBA Libor kullanılır). €1,000,000; Mart/Haziran/Eylül/Aralık; tick 0.005 (12.50); son işlem: teslim ayının 3. çarşambasından 2 iş günü önce. "
           "Bu kotasyon konvansiyonu, forward faiz ile futures fiyatı arasında <b>doğrusal</b> bir ilişki kurar (Bölüm 4)."),
    dict(id="c03-045", t="diyagram", src=S + "72–73 (Şekil 3-14)", img="c03_mtm",
         q="Çiz: \\(f_t>f_{t+1}>f_{t+2}=f_{t+3}\\) iken uzun futures ile uzun forward'ın nakit akışları. Futures'un 'etkin vadesi' nedir?",
         a="Futures: her akşam kapatılıp uzlaşma fiyatından yeniden açılmış gibi → t+1'de \\(f_{t+1}-f_t\\lt0\\), t+2'de \\(f_{t+2}-f_{t+1}\\lt0\\), T'de 0. "
           "Forward: tek zarar vadede. Mark-to-market yüzünden futures'un etkin vadesi <b>1 gün</b>."),
    # ---------- carry ----------
    dict(id="c03-046", t="denklem", src=S + "72–73 (denklem 30)", img="c03_carry",
         q="Kontrat denklemi: uzun kahve futures (vade T) = ?",
         a="\\[\\text{Uzun futures}=\\text{USD borçlan }(t_0\\to T)+\\text{spot 1 birim kahve al }(S_{t_0})+\\text{T'ye kadar günlük }q_{t_0}\\text{ ile depola}\\]"),
    dict(id="c03-047", t="denklem", src=S + "73 (denklem 31)",
         q="Denklem (30)'dan <b>sentetik spot</b> emtia alımını türet. Pratikte ne yaparsın?",
         a="Spot al = −kredi + uzun futures − depolama. İşaretleri çevirince: <b>bir birim kahve ödünç al, \\(S_{t_0}\\) dolar mevduata yatır, uzun futures al</b>."),
    dict(id="c03-048", t="formul", src=S + "74 (denklem 32–33)",
         q="Taşıma maliyeti (cost of carry) ile futures fiyatını yaz: depolama sabit tutar ve yıllık yüzde olarak.",
         a="\\[f_{t_0}=(1+r_{t_0}\\delta)S_{t_0}+q_{t_0}(T-t_0)\\qquad f_{t_0}=(1+r_{t_0}\\delta+q_{t_0}\\delta)S_{t_0}\\]"
           "Taşıma maliyeti = faiz + depolama."),
    dict(id="c03-049", t="diyagram", src=S + "74 (Şekil 3-15)", img="c03_contango",
         q="Contango ve backwardation nedir? Hangi durumda backwardation görülür?",
         a="<b>Contango:</b> vade uzadıkça futures fiyatı artar (taşıma maliyeti formülünün normal sonucu; ör. altın). "
           "<b>Backwardation:</b> eğri aşağı eğimli; depolama mümkün değilse (mevsimsellik) ya da çok pahalıysa (ör. ham petrol)."),
    dict(id="c03-050", t="formul", src=S + "74–75 (denklem 34–35)",
         q="Forward/futures almak peşin ödeme gerektirmez; yine de neden 'bedava' değildir?",
         a="Depolama yokken \\(P^f_{t_0}=(1+r_{t_0}\\delta)P_{t_0}\\). Spot fiyat sabit kalırsa \\(P^f-P=r_{t_0}\\delta P_{t_0}\\) pozisyonun maliyetidir: "
           "sanki uzun pozisyonu taşımak için δ süreyle \\(P_{t_0}\\) borçlanılmış gibi. Ama anapara değişimi yok; temerrütte anapara kaybedilmez."),
    # ---------- conventions ----------
    dict(id="c03-051", t="formul", src=S + "75 (denklem 37–38)",
         q="EUR/USD spot 0.8567/0.8572; 1 yıl puanı −28.3/−27.3; 2 yıl 44/54. Outright forward'ları hesapla.",
         a="1 yıl (negatif puanlar çıkarılır): 0.8567 − 0.00283 = <b>0.85387</b> / 0.8572 − 0.00273 = <b>0.85447</b>. "
           "2 yıl (pozitif puanlar eklenir): 0.8567 + 0.0044 = <b>0.8611</b> / 0.8572 + 0.0054 = <b>0.8626</b>."),
    dict(id="c03-052", t="atom", src=S + "76 (denklem 39–42)",
         q="Forward puanları işaretsiz kote edildiğinde ne zaman eklenir, ne zaman çıkarılır? 1.0110/1.0120 ile 12/16 ve 23/18 örnekleri.",
         a="Bid puanı &lt; ask puanı → <b>ekle</b>: 1.0122 / 1.0136. Bid puanı &gt; ask puanı → <b>çıkar</b> (eksi işareti bazen yazılmaz): 1.0087 / 1.0102. "
           "Her iki durumda outright'ın alış-satış farkı spot'unkinden <b>geniş</b> olur. Kontrol kuralı bu."),
    dict(id="c03-053", t="atom", src=S + "76–77",
         q="Bölüm 3'ün sonucunda forward kontratları (ve swap tipi türevleri) kullanışlı yapan üç özellik nedir?",
         a="(1) Başlangıçta <b>nakit ödeme yok</b> → fonlama derdi yok. (2) Başlangıç değeri sıfır → bilançoya yazılacak bir şey yok, <b>bilanço dışı</b>. "
           "(3) Değişim gelecekte → karşı taraf erken batarsa hasar sınırlı; anapara verilmedi, risk altındaki sadece birikmiş kazanç."),
    # ---------- Nielsen forcing + variations ----------
    dict(id="c03-054", t="zorlayici", src=S + "47–77",
         q="Bölüm 3'ü tek bir denkleme ve tek bir kurala indir.",
         a="Denklem: <b>FX forward = bir para biriminde borçlan + spot çevir + diğerinde mevduata yatır.</b> "
           "Kural: kontrat denklemini cebir gibi kullan; istediğin kontratı yalnız bırak, diğerlerini karşı tarafa geçirip işaretlerini çevir (eksi mevduat = kredi, eksi spot = para birimlerini ters çevir). "
           "Böylece aynı denklemden sentetik kredi, sentetik spot, sentetik bono, sentetik emtia ve CIP fiyatı çıkar."),
    dict(id="c03-055", t="zorlayici", src=S + "59",
         q="CIP'i ezberlemeden 10 saniyede nasıl yeniden kurarsın?",
         a="'Bugün 1 EUR'yu iki yoldan USD'ye taşı, sonuç aynı olmalı': (a) EUR mevduat \\(\\times(1+L^{EUR}\\delta)\\) sonra forward'dan çevir \\(\\times F\\); "
           "(b) bugün spot çevir \\(\\times e\\) sonra USD mevduat \\(\\times(1+L^{USD}\\delta)\\). Eşitle: \\(F(1+L^{EUR}\\delta)=e(1+L^{USD}\\delta)\\).",
         ex="Kur USD per EUR (EUR/USD) yazıldığında. Kotasyon yönü değişirse faiz oranları da yer değiştirir; her zaman birimlere bak."),
    dict(id="c03-056", t="varyasyon", src=S + "59–60",
         q="Varyasyon: EUR faizi USD faizinden yüksekse EUR/USD forward puanları pozitif mi negatif mi? Neden?",
         a="CIP'te pay (USD faizi) paydadan (EUR faizi) küçük → \\(F\\lt e\\), puanlar <b>negatif</b>. Yüksek faizli para birimi forward'da iskontoyla işlem görür; "
           "aksi halde 'yüksek faizi kazan, kur riskini forward'la kapat' arbitrajı olurdu."),
    dict(id="c03-057", t="varyasyon", src=S + "72–74",
         q="Varyasyon: Depolama yok, emtia/hisse dayanağı bir getiri (ör. temettü oranı \\(d\\)) ödüyor. Taşıma maliyeti formülü nasıl değişir?",
         a="Dayanağı elde tutmak getiri sağlıyorsa bu, taşıma maliyetini <b>azaltır</b>: yaklaşık \\(f=(1+r\\delta-d\\delta)S\\). Getiri faizden büyükse eğri backwardation'a döner. "
           "(Formül kitabın (33)'ündeki depolama terimini getiri ile değiştirerek kurulmuş bir türetmedir; Bölüm 1'deki 'convenience yield' uyarısıyla aynı mantık.)"),
    # ---------- applications (TR + exercises) ----------
    dict(id="c03-058", t="uygulama", src=S + "59, 69",
         q="Haftalık uygulama: Bugünkü USD/TRY spot kurunu, 1 aylık TL faizini (ör. TLREF ya da mevduat/repo) ve USD faizini (ör. SOFR) bul. CIP ile 1 aylık forward kuru ve forward puanlarını hesapla; VİOP'taki USD/TRY vadeli fiyatıyla karşılaştır.",
         a="\\(F=e\\,(1+r^{TL}\\delta_{TL})/(1+r^{USD}\\delta_{USD})\\); gün sayımlarını ayrı ayrı uygula. Fark varsa: hangi faizi kullandın (kredi riski, fonlama erişimi), alış-satış farkları, vadeli-forward farkı (mark-to-market, teminat), likidite. "
           "Puanların faiz farkının 'gizli' bir fiyatı olduğunu doğrula.",
         ex="Açık uçlu; kullandığın oranların kaynağını ve gün sayım konvansiyonunu yaz."),
    dict(id="c03-059", t="uygulama", src=S + "63–64",
         q="Haftalık uygulama: Bir bankanın TL ile USD fonlaması (ya da tersi) ihtiyacını FX swap ile karşılamasını kontrat denklemiyle yaz ve çiz. Kredi limiti yetersizse sentetik neden işe yarar?",
         a="USD kredisi = FX forward (USD sat/TL al) + spot (TL ile USD al) + TL borçlan; tek fişte yapılırsa FX swap + spot. "
           "Karşı tarafın riski anapara değil, sadece forward/swap ayağındaki yeniden ikame maliyeti → kredi limiti daha az tüketilir (Bölüm 1 ve 3)."),
    dict(id="c03-060", t="uygulama", src=S + "78 (Alıştırma 3)",
         q="Alıştırma: 1 Mart 2004, ACT/365. Spot EUR/USD 1.1500/1.1505; USD faiz 2.25/2.27; EUR faiz 2.35/2.36. A: 15 Mart'ta €1mn sat (\\(F^1\\)). B: 30 Nisan'da €1mn al (\\(F^2\\)). Forward'ları hesapla. \\(F^1\\) için piyasa puanı 10/20 ise arbitraj?",
         a="A (EUR sat, 14 gün): EUR borçlan (2.36), spot sat (1.1500), USD yatır (2.25): \\(F^1=1.1500\\frac{1+0.0225\\cdot14/365}{1+0.0236\\cdot14/365}\\approx1.14995\\). "
           "B (EUR al, 60 gün): USD borçlan (2.27), spot al (1.1505), EUR yatır (2.35): \\(F^2\\approx1.15035\\). "
           "Piyasa 10/20 → outright 1.1510/1.1525. Piyasada EUR'yu 1.1510'dan forward <b>sat</b>, sentetik olarak ~1.15047'den (USD borç 2.27, spot ask, EUR mevduat 2.35) forward <b>al</b> → €1mn'da yaklaşık $535 kâr.",
         ex="Takas günü (T+2) ihmal edildi; kendi hesabınla doğrula."),
    dict(id="c03-061", t="uygulama", src=S + "78 (Alıştırma 2)",
         q="Alıştırma: Altın madencisinin doğal pozisyonu nedir? Fiyatların yıllarca düşeceği bekleniyorsa nasıl hedge eder? Bu hedge zarar ettirebilir mi?",
         a="Doğal pozisyon <b>uzun altın</b> (üretim gelecekte satılacak) → payoff eğimi +1. Hedge: altını forward/futures <b>satmak</b> (kısa, eğim −1) → net düz. "
           "Fiyat yükselirse hedge'de zarar edilir (fırsat maliyeti; madenin değeri artar ama forward'da kaybedilir) ve teminat/nakit akışı baskısı yaşanabilir."),
    dict(id="c03-062", t="uygulama", src=S + "80–81 (Vaka)",
         q="Vaka (HKMA, 1998): HKD'yi 1 yıllık forward satmanın maliyeti neydi? Fon yöneticisi hangi olasılıkta işleme girmeli? 'Double play' nedir?",
         a="Kur bandı korunursa maliyet ≈ 12 aylık faiz farkı: %6.3 → $1mn'lık pozisyonda <b>$63,000</b>. %30 devalüasyon beklentisinde potansiyel kazanç $300,000 → bandın bir yıl içinde bozulma olasılığı en az <b>1/4</b> ise mantıklı. "
           "Double play: currency board'da HKD satışı faizleri (HIBOR) otomatik yükseltir, bu da hisseleri düşürür → aynı anda HKD forward kısa + HSI vadeli kısa.",
         ex="Vaka sorusu 6: Hong Kong peg'i bıraktı mı? Cevabı kendin araştır."),
]
