CHAPTER = {"no": 5, "title": "Swap mühendisliğine giriş", "pages": "109–155"}

T4 = [(0, "$t_0$"), (1, "$t_1$"), (2, "$t_2$"), (3, "$t_3$")]

DIAGRAMS = {
    "c05_frn": ("eq", [
        {"title": "t0'da yapılan, t1→t2 Libor kredisi (değeri hep 0)", "dates": T4, "flows": [
            (0, +0.6, "+N"), (1, -0.8, r"$-N(1+L_{t_0})$")]},
        {"title": "t1'de yenile", "dates": T4, "flows": [
            (1, +0.6, "+N"), (2, -0.8, r"$-N(1+L_{t_1})$", True)]},
        {"title": "t2'de yenile", "dates": T4, "flows": [
            (2, +0.6, "+N"), (3, -0.8, r"$-N(1+L_{t_2})$", True)]},
        {"title": "Toplam: Libor flat ödeyen FRN (ihraççı gözünden)", "dates": T4, "flows": [
            (0, +0.6, "+N"), (1, -0.4, r"$-L_{t_0}N$"), (2, -0.4, r"$-L_{t_1}N$", True), (3, -0.8, r"$-N-L_{t_2}N$", True)]},
    ], ["+", "+", "="]),
    "c05_eqswap": ("eq", [
        {"title": "Hisse yatırımı: N yatır, her dönem kazanç/zararı realize et", "dates": T4, "flows": [
            (0, -0.6, "−N"), (1, +0.5, r"$\Delta S_{t_1}$", True), (2, +0.5, r"$\Delta S_{t_2}$", True), (3, +0.8, r"$+N+\Delta S_{t_3}$", True)]},
        {"title": "Risksiz Libor kredisi ('sıfır')", "dates": T4, "flows": [
            (0, +0.6, "+N"), (1, -0.4, r"$-L_{t_0}\delta N$"), (2, -0.4, r"$-L_{t_1}\delta N$", True), (3, -0.8, r"$-N-L_{t_2}\delta N$", True)]},
        {"title": "Hisse swapı: hisse getirisini al, Libor öde", "dates": T4, "flows": [
            (1, +0.5, r"$\Delta S$", True), (1, -0.4, "−Libor", False, 0.18), (2, +0.5, r"$\Delta S$", True),
            (2, -0.4, "−Libor", True, 0.18), (3, +0.5, r"$\Delta S$", True), (3, -0.4, "−Libor", True, 0.18)]},
    ], ["+", "="]),
    "c05_cds": ("eq", [
        {"title": "Riskli kuponlu tahvil + yenilenen Libor kredisi", "dates": T4, "flows": [
            (1, +0.45, r"$+(c-L)\delta N$", True), (2, +0.45, r"$+(c-L)\delta N$", True), (3, +0.45, r"$+(c-L)\delta N$", True)],
            "note": "temerrütte: elde batık tahvil, krediyi öde"},
        {"title": "Ödeyici faiz swapı: s öde, Libor al", "dates": T4, "flows": [
            (1, +0.4, r"$+L\delta N$"), (1, -0.4, r"$-s\delta N$", False, 0.18), (2, +0.4, r"$+L\delta N$", True), (2, -0.4, r"$-s\delta N$", False, 0.18),
            (3, +0.4, r"$+L\delta N$", True), (3, -0.4, r"$-s\delta N$", False, 0.18)]},
        {"title": "CDS (koruma satıcısı)", "dates": T4, "flows": [
            (1, +0.45, r"$+Sp\,\delta N$"), (2, +0.45, r"$+Sp\,\delta N$"), (3, +0.45, r"$+Sp\,\delta N$"),
            (2, -0.95, r"temerrütte $-(1+s\delta)N$, batık tahvili al", True, 0.18)]},
    ], ["+", "="]),
    "c05_irs": ("eq", [
        {"title": "Sabit ödemeler: ½·7%·1m = 35,000", "dates": [(0, "$t_0$"), (1, "6a"), (2, "12a"), (3, "18a"), (4, "24a")], "flows": [
            (1, -0.5, "−35k"), (2, -0.5, "−35k"), (3, -0.5, "−35k"), (4, -0.5, "−35k")]},
        {"title": "Değişken alımlar: ½·L·N (başta belirlenir, sonda ödenir)", "dates": [(0, "$t_0$"), (1, "6a"), (2, "12a"), (3, "18a"), (4, "24a")], "flows": [
            (1, +0.5, r"$L_{t_0}$"), (2, +0.5, r"$L_{t_1}$", True), (3, +0.5, r"$L_{t_2}$", True), (4, +0.5, r"$L_{t_3}$", True)]},
    ], ["+"]),
    "c05_horizontal": ("eq", [
        {"title": "Ödeyici swap + başta/sonda ±N ekle", "dates": T4, "flows": [
            (1, +0.4, r"$L_{t_0}N$"), (1, -0.4, r"$-sN$", False, 0.18), (2, +0.4, r"$L_{t_1}N$", True), (2, -0.4, r"$-sN$", False, 0.18),
            (3, +0.4, r"$L_{t_2}N$", True), (3, -0.4, r"$-sN$", False, 0.18)]},
        {"title": "Uzun FRN (Libor flat)", "dates": T4, "flows": [
            (0, -0.7, "−N"), (1, +0.4, r"$L_{t_0}N$"), (2, +0.4, r"$L_{t_1}N$", True), (3, +0.8, r"$N+L_{t_2}N$", True)]},
        {"title": "Kısa par kuponlu tahvil (kupon s)", "dates": T4, "flows": [
            (0, +0.7, "+N"), (1, -0.4, r"$-sN$"), (2, -0.4, r"$-sN$"), (3, -0.8, r"$-N-sN$")]},
    ], ["=", "+"]),
    "c05_synth_coupon": ("eq", [
        {"title": "AAA FRN al: Libor − 10 bp", "dates": T4, "flows": [
            (0, -0.7, "−1.00"), (1, +0.4, "L−10bp"), (2, +0.4, "L−10bp", True), (3, +0.8, "1.00+L−10bp", True)]},
        {"title": "Swap sat: sabit s al, Libor öde", "dates": T4, "flows": [
            (1, +0.4, "+s"), (1, -0.4, "−L", False, 0.18), (2, +0.4, "+s"), (2, -0.4, "−L", True, 0.18), (3, +0.4, "+s"), (3, -0.4, "−L", True, 0.18)]},
        {"title": "Sentetik AAA kuponlu tahvil (kupon s − 10 bp)", "dates": T4, "flows": [
            (0, -0.7, "−1.00"), (1, +0.4, "s−10bp"), (2, +0.4, "s−10bp"), (3, +0.8, "1.00+s−10bp")]},
    ], ["+", "="]),
    "c05_vertical": ("eq", [
        {"title": "FRA (t0'da, t2'de ödenir): sabit F(t0,t1)", "dates": T4, "flows": [
            (2, +0.5, r"$+L_{t_1}$", True), (2, -0.5, r"$-F(t_0,t_1)$", False, 0.18)]},
        {"title": "Swap'ın t2 dilimi: sabit s", "dates": T4, "flows": [
            (2, +0.5, r"$+L_{t_1}$", True), (2, -0.5, r"$-s_{t_0}$", False, 0.18)]},
        {"title": "FRA al − swap dilimi = bilinen akış, PV ≠ 0", "dates": T4, "flows": [
            (2, -0.5, r"$-(F-s)\delta N$ ; PV $=B(t_0,t_2)(F-s)\delta N$")]},
    ], ["vs", "⇒"]),
    "c05_ccs_fxs": ("eq", [
        {"title": "Döviz (currency) swapı", "dates": [(0, "$t_0$"), (1, "$t_1$"), (2, "$t_2$")], "flows": [
            (0, +0.6, "+100m EUR"), (0, -0.6, r"$-100m\,e_{t_0}$ USD", False, 0.18),
            (1, +0.35, "+USD Libor"), (1, -0.35, "−EUR Libor", False, 0.18),
            (2, +0.7, r"$+100m\,e_{t_0}$ USD"), (2, -0.7, "−100m EUR", False, 0.18)],
            "note": "anaparalar AYNI kurla geri değişilir"},
        {"title": "FX swap", "dates": [(0, "$t_0$"), (1, "$t_1$"), (2, "$t_2$")], "flows": [
            (0, +0.6, "+100m EUR"), (0, -0.6, r"$-100m\,e_{t_0}$ USD", False, 0.18),
            (2, +0.7, r"$+100m\,f_{t_0}$ USD"), (2, -0.7, "−100m EUR", False, 0.18)],
            "note": "ara faiz yok; geri değişim forward kurla"},
    ], ["vs"]),
    "c05_newissue": ("eq", [
        {"title": "Tahvil ihracı (ihraççı)", "dates": T4, "flows": [
            (0, +0.8, "+198.843m (net)"), (1, -0.4, "−8m"), (2, -0.4, "−8m"), (3, -0.9, "−208m")]},
        {"title": "Alıcı swap: sabit %3.369 al (6.738m), Libor öde", "dates": T4, "flows": [
            (1, +0.35, "+6.738m"), (1, -0.35, "−L", False, 0.18), (2, +0.35, "+6.738m"), (2, -0.35, "−L", True, 0.18),
            (3, +0.35, "+6.738m"), (3, -0.35, "−L", True, 0.18)]},
        {"title": "Net ≈ Libor + spread (değişken all-in-cost)", "dates": T4, "flows": [
            (0, +0.8, "+198.843m"), (1, -0.4, "−(L+sp)"), (2, -0.4, "−(L+sp)", True), (3, -0.9, "−200m −(L+sp)", True)]},
    ], ["+", "="]),
}

S = "s. "
CARDS = [
    # ---------- swap logic ----------
    dict(id="c05-001", t="atom", src=S + "109",
         q="Bölüm 5'e göre tüm swapları birleştiren tek mantık nedir?",
         a="Herhangi bir varlığa, piyasa riski (volatilitesi) <b>tam olarak sıfır</b> olan bir kontrat ekle. Sepetin riski orijinal varlığınkiyle aynı kalır, "
           "ama nakit akışı, düzenleme, vergi ve bilanço özellikleri değişir → daha likit, pratik, hedge/fiyatlama/idari açıdan kullanışlı. Nakit menkulden swap'a geçiş budur."),
    dict(id="c05-002", t="formul", src=S + "110 (denklem 1–3, dipnot 1–2)",
         q="Forward Libor kredisinin volatilitesi neden özdeş olarak sıfır, ama sabit \\(F_{t_0}\\) oranlı forward kredininki sıfır değil?",
         a="Libor kredisi: \\(\\frac{(1+L_{t_1}\\delta)100}{1+L_{t_1}\\delta}=100\\), t<sub>1</sub>'deki 100 ile birebir → \\(\\text{Vol}(V_t)\\equiv0\\). Forward oranı değişse de \\(\\frac{(1+F_{t_0+\\Delta}\\delta)100}{1+F_{t_0+\\Delta}\\delta}=100\\). "
           "Sabit \\(F_{t_0}\\)'lı kontratta ise \\(\\frac{(1+F_{t_0}\\delta)100}{1+F_{t_0+\\Delta}\\delta}\\neq100\\) çünkü genelde \\(F_{t_0}\\neq F_{t_0+\\Delta}\\). Sıfırlık <b>Libor kontratlarına özgü</b>."),
    dict(id="c05-003", t="atom", src=S + "111",
         q="\\(S_t+V_t\\) (varlık + 'sıfır') eklenince varlıkta neler değişir, ne değişmez?",
         a="Değişmez: volatilite ve korelasyon (\\(\\text{Vol}(S+V)=\\text{Vol}(S)\\)). Değişir: (1) bilanço dışına çıkabilir (nakitle bir şey alınmadı), "
           "(2) kayıt özellikleri (alınan şey varlığın türevi), (3) düzenleyici ve vergisel muamele, (4) peşin nakit gerekmez → çok daha likit."),
    dict(id="c05-004", t="atom", src=S + "111",
         q="Swapların dört avantajı (Remark 1–4) nedir?",
         a="(1) ABD hazine tahvili ya da ABD hissesi ancak ABD'de alınır; swap her yerde yapılabilir (sadece nakit takası). "
           "(2) Trader'ın günlük işinin doğal uzantısı: varlığı Libor kredisiyle <b>fonlamak</b> = 'sıfır'ı eklemek. "
           "(3) Kimse kredi vermediği için temerrüt riski yok (karşı taraf riski kalır). (4) Muhasebe, vergi ve düzenleyici muamele daha avantajlı olabilir."),
    dict(id="c05-005", t="diyagram", src=S + "111–112 (Şekil 5-2, denklem 8)", img="c05_frn",
         q="Çiz: aynı vadeli ama farklı zamanlarda başlayan n Libor kredisinin dikey toplamı. İki yorumu ve değeri nedir?",
         a="(1) Libor flat ödeyen bir <b>FRN</b>: değeri \\(V^1_t+\\dots+V^n_t=0\\) (anapara alındığı için net). (2) Her dönem yenilenen (roll-over) para piyasası kredileri dizisi."),
    # ---------- applications ----------
    dict(id="c05-006", t="denklem", src=S + "113–115 (Şekil 5-3, denklem 9–15)", img="c05_eqswap",
         q="Hisse portföyü (N yatır, temettü d, her dönem kazanç/zararı al, sonda N geri) + Libor kredisi = ? Swapta ne takas edilir?",
         a="Anaparalar götürür, her \\(t_i\\)'de \\(L_{t_{i-1}}\\delta N\\) karşılığında \\((\\Delta S_{t_i}+d)\\delta N\\) takas edilir. Eşdeğer olarak "
           "\\((L_{t_i}-d_i)\\delta N\\) karşılığında \\(\\Delta S_{t_i}\\delta N\\). \\(d_i\\) bilinmeyen temettü getirisi → piyasa bunu <b>equity swap spread</b> olarak kote eder (beklenen temettü + arz-talep). Peşin ödeme yok."),
    dict(id="c05-007", t="formul", src=S + "115 (denklem 16)",
         q="Hisse swapı yapısından piyasanın hisse portföyünün dönemlik değişimi için beklentisi hakkında ne çıkar?",
         a="\\[E^{P}_t[\\Delta S_{t_i}]=L_{t_{i-1}}-d_{t_i}\\]"
           "Normalde varlık fiyatlamasının temel teoremi ve risk-nötr olasılıkla ispatlanır; swap mühendisliği aynı sonucu verir."),
    dict(id="c05-008", t="atom", src=S + "115",
         q="Emtia swapında swap spread'i neden sıfırdan sapabilir?",
         a="Emtianın <b>convenience yield</b>'i (hissedeki temettünün karşılığı) ya da kısa dönemli arz-talep dengesizlikleri yüzünden. Yapı: sermaye kazancını öde, sermaye kaybını ve Libor + d al."),
    dict(id="c05-009", t="atom", src=S + "115–116",
         q="Döviz kurunu 'emtia' gibi görerek kurulan cross-currency swap'ın özel bir farkı nedir?",
         a="Notional tutarlar genellikle başlangıçta <b>değişilir</b> ve vadede yeniden değişilir (Şekil 5-4). Yapı: döviz üzerindeki sermaye kazancı + o dövizin faizi (yabancı Libor) karşılığında sermaye kaybı + Libor."),
    dict(id="c05-010", t="denklem", src=S + "116–117 (Şekil 5-5, 5-6, denklem 18)", img="c05_cds",
         q="Riskli kuponlu tahvil + yenilenen Libor kredisi + (sabit s öde, Libor al) IRS = ? CDS'in üç unsurunu yaz.",
         a="<b>CDS (koruma satıcısı = riskli tahvil tutan):</b> (1) her ödeme gününde \\(Sp_{t_0}=cds_{t_0}=c_{t_0}-s_{t_0}\\) alır; "
           "(2) temerrüt olur olmaz \\((1+s_{t_0}\\delta)N\\) öder; (3) karşılığında N nominalli batık tahvilin <b>fiziki teslimini</b> alır."),
    # ---------- swap instrument ----------
    dict(id="c05-011", t="atom", src=S + "117–119",
         q="Bir swap tasarlamanın iki ilkesi nedir? Swap spread'in rolü?",
         a="(1) Saf nakit akışı takası → başlangıç değeri <b>sıfır</b>, ek net ödeme yok. (2) Kontrat bir <b>swap spread</b>/oranı \\(s_{t_0}\\) belirtir; bu, iki tarafın peşin ödemesiz takasa razı olacağı şekilde ayarlanır. "
           "Aynı para birimindeyse sadece <b>net</b> tutar ödenir."),
    dict(id="c05-012", t="atom", src=S + "119–120",
         q="Başlangıçta sıfır değerli bir swap zamanla neden pozitif/negatif değer kazanır? Örnek ver.",
         a="Akışlar farklı risk faktörlerine (\\(x_{t_i}\\), \\(y_{t_i}\\)) bağlı; bunlar değiştikçe bir bacak diğerinden değerli olur. "
           "Örnek: %7 USD al / %6 EUR öde. Sonra USD faizleri EUR'ya göre düşerse %7 USD almak daha değerli olur → USD alan için swap değeri pozitif, karşı taraf için negatif. "
           "Ödeme, fiyat, tatil gibi detaylar ISDA dokümantasyonuyla belirlenir."),
    dict(id="c05-013", t="formul", src=S + "120–122 (denklem 21–25)",
         q="Hisse swapı: N = $1mn, 90 günde bir, endeks 800 → 850, \\(L_{t_0}=5\\%\\), Libor − 20 bp. t<sub>1</sub> akışları?",
         a="Hisse bacağı: \\(1{,}000{,}000\\times\\frac{850-800}{800}=62{,}500\\). Libor bacağı: \\(1{,}000{,}000\\times(0.05-0.002)\\times\\frac{90}{360}=12{,}000\\). "
           "Notional her dönem sıfırlanabilir (reset) ya da sabit N seçilebilir."),
    dict(id="c05-014", t="kullanim", src=S + "122",
         q="Endeks-endeks hisse swapı (S&P 500 öde, Nikkei/FTSE al) neyi sağlar? Vadeli işlemlere göre avantajı?",
         a="Peşin prim yok. Aynı pozisyon S&P vadelisi satıp diğer endeksin vadelisini alarak da kurulabilir, ama swap endeks takibini basitleştirir (roll ve MtM yok). "
           "Endeksi doğrudan referans aldığı için <b>takip hatası (tracking error) yok</b>; hisseleri satıp almakla aynı pozisyon kurulamaz."),
    dict(id="c05-015", t="kullanim", src=S + "122",
         q="Rafineri neden emtia swapı kullanır? Japon petrol şirketleri örneği?",
         a="Rafineri ham petrol alır, ürün satar → ham petrol için sabit fiyat kilitlemek ister: <b>değişken petrol fiyatı al, varil başına sabit öde</b>. "
           "Japon şirketler doğal olarak ham petrolde kısa, üründe uzun; ağır petrol ürünlerinde uzun, hafiflerde kısa → Singapur hafif ürünleri vs Japon ağır ürünleri swap piyasası; nakdi uzlaşmalı 'paper balance' piyasası."),
    dict(id="c05-016", t="atom", src=S + "122–123 (Şekil 5-10)",
         q="İki farklı kredinin akışlarını takas eden swap (Şekil 5-10) nasıl CDS verir?",
         a="(a) Libor + kredi spread'i ödeyen, temerrütte (sıfır geri kazanım) her şeyin kaybolduğu 4 yıllık akış; (b) risksiz 6 aylık Libor akışı. "
           "Dikey toplayınca Libor'lar götürür → spread al, temerrütte anaparayı öde = <b>CDS</b>."),
    # ---------- IRS ----------
    dict(id="c05-017", t="atom", src=S + "124",
         q="Plain vanilla faiz swapını tanımla. Alıcı kimdir?",
         a="t<sub>0</sub>'da başlayan, N notional üzerinden \\(\\{t_1..t_n\\}\\) tarihlerinde faiz takası taahhüdü. <b>Alıcı</b> sabit \\(s_{t_0}N\\delta\\) öder, değişken \\(L_{t_i}N\\delta\\) alır; "
           "\\(L_{t_i}\\) set tarihlerinde \\(\\{t_0..t_{n-1}\\}\\) belirlenir. Vade \\(m=n\\delta\\) yıl."),
    dict(id="c05-018", t="diyagram", src=S + "124–125 (Şekil 5-11)", img="c05_irs",
         q="Çiz: $1mn, 2 yıl, %7 sabit (6 aylık) karşılığı 6 aylık Libor. Hangi akışlar t<sub>0</sub>'da bilinir? 'Paid-in-arrears' ne demek?",
         a="Dört sabit ödeme × \\(\\tfrac12\\times7\\%\\times1m=35{,}000\\), t<sub>0</sub>'da biliniyor. Değişken: \\(\\tfrac12L_{t_i}N\\); sadece \\(L_{t_0}\\) biliniyor, diğerleri zamanla öğrenilir. "
           "\\(L_{t_i}\\) \\(t_i\\)'de gözlenir ama \\(t_{i+1}\\)'de ödenir → <b>paid-in-arrears</b>."),
    dict(id="c05-019", t="atom", src=S + "125–126, 129",
         q="Swap alıcısı/satıcısı, payer/receiver, uzun/kısa terminolojisi nedir? Swap oranı nasıl ayrıştırılır?",
         a="Sabit ödeyen = <b>alıcı = payer = swap'ta uzun</b> (faizi kilitleyen, 'koruma' alan müşteri, FRA terminolojisine benzer). Sabit alan = <b>satıcı = receiver = kısa</b>. "
           "Swap oranı = <b>benchmark oranı</b> (genelde aynı vadeli devlet tahvili) + <b>swap spread</b>."),
    dict(id="c05-020", t="kullanim", src=S + "126",
         q="Değişken faizli borç payını %30'dan %50–55'e çıkarmak isteyen şirketin iki yolu nedir?",
         a="(1) CP ihraç edip vadesi gelince yenilemek ($700mn CP programı). (2) Orta vadeli sabit faizli tahvil (MTN) ihraç edip faizi swap'la değişkene çevirmek. "
           "Swapların varlığı CP ve MTN piyasalarındaki faizleri birbirine bağlar."),
    dict(id="c05-021", t="atom", src=S + "126–127",
         q="Döviz (currency) swapı faiz swapından üç noktada nasıl ayrılır?",
         a="(1) Akışlar <b>farklı para birimlerinde</b> → fiyatlamada iki getiri eğrisi. (2) Çoğunlukla <b>değişken karşı değişken</b>. "
           "(3) Anaparalar başlangıçta değişilir, vadede yeniden değişilir (IRS'te aynı para birimi olduğundan sorun yok)."),
    dict(id="c05-022", t="formul", src=S + "126–127 (denklem 27–31)",
         q="Currency swap: USD notional 1mn, USD/EUR 0.95, spread 6 bp (USD bacağına), \\(L^{\\$}=3\\%\\), \\(L^{€}=3.5\\%\\), 3 aylık. İlk takas akışları?",
         a="USD: \\(1{,}000{,}000(0.03+0.0006)\\tfrac14=\\$7{,}650\\). EUR: \\(0.95(1{,}000{,}000)(0.035)\\tfrac14=€8{,}312.5\\). Anaparalar \\(e_{t_0}N^{\\$}=M^{€}\\) ile bağlı."),
    dict(id="c05-023", t="kullanim", src=S + "128",
         q="Basis swap nedir? Fannie Mae neden kullanır?",
         a="Aynı para biriminde iki <b>değişken</b> oranın takası; biri genelde Libor dışı bir oran. Fannie Mae USD Libor'dan borçlanıp ABD iskonto oranından borç veriyor → baz riski. "
           "Discount/Libor basis swap ile <b>Libor alır, iskonto oranı öder</b>; tahsilat ve ödeme aynı riske bağlanır."),
    dict(id="c05-024", t="kullanim", src=S + "128–129",
         q="Asset swap (dar anlamda) nedir ve yatırımcıya ne sağlar?",
         a="Riskli par tahvilin sabit kuponları ile 6 aylık Libor + spread \\(s_{t_0}\\) takası. Yatırımcı tahvili tutar ama sabit faiz riskinden çıkar: "
           "<b>ihraççı riski kalır, sabit faiz riski gider</b>. Spread, ilgili sabit swap oranına göre hesaplanır. Kredi riski tahvil sahibinde kalır."),
    dict(id="c05-025", t="atom", src=S + "129",
         q="Swap kotasyon konvansiyonları: USD, Avustralya ve EUR swapları nasıl kote edilir? Gün sayımı?",
         a="USD: Hazinelere karşı <b>spread</b>. Avustralya: tahvil <b>vadelilerine</b> karşı spread. EUR: swap <b>oranı</b>. Kotasyon bazen yıllık, bazen 6 aylık. "
           "Gün sayımı: USD genelde ACT/360, EUR 30/360."),
    # ---------- engineering IRS ----------
    dict(id="c05-026", t="atom", src=S + "130–131",
         q="Bir faiz swapı hangi iki yolla tersine mühendislikle ayrıştırılabilir?",
         a="(1) <b>Yatay:</b> sabit ve değişken iki akış dizisine ayır; her biri bir tahvile bağlanır. "
           "(2) <b>Dikey:</b> her ödeme tarihindeki takası ayrı dilimle; her dilim in-arrears FRA'ya benzer ama sabit oran tüm dilimlerde aynı."),
    dict(id="c05-027", t="denklem", src=S + "131 (Şekil 5-13, denklem 34–35)", img="c05_horizontal",
         q="Yatay ayrıştırma: başta ve sonda ±N ekle. Kontrat denklemi nedir?",
         a="\\[\\text{Uzun swap (payer)}=\\text{kuponu }s_{t_0}\\text{ olan par tahvilde kısa}+\\text{Libor flat ödeyen FRN'de uzun}\\]"
           "Tahvilin kredi riski, Libor bazlı krediyle aynı olmalı."),
    dict(id="c05-028", t="denklem", src=S + "132 (denklem 36, Şekil 5-14)", img="c05_synth_coupon",
         q="AAA kuruluş sadece Libor − 10 bp ödeyen 3 yıllık FRN ihraç ediyor. Müşteriye bu kuruluşun <b>sentetik kuponlu tahvilini</b> nasıl kurarsın?",
         a="\\[\\text{Uzun par tahvil (kupon }s_{t_0}-10bp)=\\text{swap sat (}s_{t_0}\\text{ al, Libor öde)}+\\text{uzun FRN (Libor}-10bp)\\]"
           "Libor ödemeleri götürür, sabit \\(s_{t_0}-10\\) bp kalır. −10 bp ihraççının AAA kalitesini yansıtır (2007–08 öncesi AAA'ların Libor'a spread'i negatifti)."),
    dict(id="c05-029", t="formul", src=S + "133–134 (denklem 40–44)",
         q="FRN'nin (Libor flat) reset günündeki bugünkü değerinin N olduğunu göster (δ = 1, 3 dönem).",
         a="Son terimden başla: \\(\\frac{L_{t_2}N+N}{(1+L_{t_0})(1+L_{t_1})(1+L_{t_2})}=\\frac{N}{(1+L_{t_0})(1+L_{t_1})}\\). Bir önceki terimle topla → \\(\\frac{N}{1+L_{t_0}}\\), onunla da topla → <b>N</b>. "
           "Forward oranlara bile gerek yok. Reset tarihleri arasında geçerli değil (son reset'ten beri gözlenen Libor kullanılır, dipnot 19)."),
    dict(id="c05-030", t="formul", src=S + "133–134 (denklem 38–46)",
         q="Swap oranını FRA oranlarından (yatay yöntem) nasıl bulursun?",
         a="Sabit bacağın PV'sini bilinmeyen Libor'lar yerine FRA oranlarıyla iskontola, FRN = N ile eşitle:"
           "\\[\\frac{s N}{1+F(t_0,t_0)}+\\frac{sN}{(1+F_0)(1+F_1)}+\\frac{sN+N}{(1+F_0)(1+F_1)(1+F_2)}=N\\]"
           "N sadeleşir, \\(s_{t_0}\\) çözülür."),
    dict(id="c05-031", t="atom", src=S + "134 (denklem 47–48)",
         q="Bilinmeyen \\(L_{t_i}\\) yerine \\(F(t_0,t_i)\\) koymak neden 'çok hassas' bir işlem? Burada neden izinli?",
         a="Formüller \\(L\\)'ye göre doğrusal değil; \\(F=E^{P^*}_{t_0}[L]\\) olsa bile Jensen eşitsizliği yüzünden "
           "\\(E\\left[\\frac1{1+L\\delta}\\right]\\gt\\frac1{1+E[L]\\delta}\\), yani beklenti doğrusal olmayan formülün içine alınamaz. "
           "Burada izinli çünkü forward oran, piyasanın t<sub>0</sub>'da o Libor için <b>ödediği</b> fiyattır. Genel çerçeve: risk-nötr ve forward ölçüler (Bölüm 11–12)."),
    dict(id="c05-032", t="diyagram", src=S + "135–137 (Şekil 5-15, 5-16, denklem 50–51)", img="c05_vertical",
         q="Dikey ayrıştırma: swap'ın her dilimi neden tek başına geçerli bir FRA değildir?",
         a="Genelde \\(F(t_0,t_i)\\neq s_{t_0}\\). FRA'yı al, swap dilimini sat → Libor'lar götürür ama sabitler götürmez → bilinen bir akış kalır, PV'si \\(B(t_0,t_2)[F(t_0,t_1)-s_{t_0}]\\delta N\\neq0\\). "
           "Yeni FRA'nın değeri sıfır olduğuna göre swap diliminin PV'si sıfır değil; dilime bu tutarda eksik bir t<sub>0</sub> akışı eklenirse işlem görebilir hale gelir. "
           "\\(s_{t_0}\\) Libor risklerinin <b>ortalaması</b> için adil fiyattır."),
    dict(id="c05-033", t="formul", src=S + "137 (denklem 52–54)",
         q="Dikey ayrıştırmadan swap oranı ile FRA oranlarını bağlayan genel formülü türet.",
         a="Dilimlerin PV'leri tek tek sıfır değil ama toplamı sıfır: \\(\\sum_iB(t_0,t_i)[F(t_0,t_{i-1})-s_{t_0}]\\delta N=0\\)."
           "\\[s_{t_0}=\\frac{\\sum_{i=1}^nB(t_0,t_i)F(t_0,t_{i-1})}{\\sum_{i=1}^nB(t_0,t_i)}\\]"
           "Swap oranı, FRA oranlarının iskonto faktörleriyle ağırlıklı <b>ortalaması</b>. Kitap boyunca rutin olarak kullanılır."),
    # ---------- uses ----------
    dict(id="c05-034", t="atom", src=S + "137–138",
         q="Swapların kullanımının genel özeti nedir?",
         a="Nakit akışları varlık, yükümlülük ve taahhütlerden doğar → swap, nakit varlıkları alıp satmanın standart, likit ve ucuz <b>alternatifi</b>: varlığın kendisi yerine ürettiği akışlar işlem görür. "
           "Başlangıç değeri sıfır ve çok likit → pozisyon alma, hedge ve risk yönetiminde ucuz."),
    dict(id="c05-035", t="kullanim", src=S + "138–139",
         q="Hisse swaplarının fon yönetimi ve vergi açısından kullanımları nedir?",
         a="<b>Fon yönetimi:</b> endeksi takip etmek için hisse sepeti tutmak karmaşık; vadeli roll + MtM ister. Equity swap: Libor ± spread öde, S&P 500 getirisi al (n yıl). "
           "<b>Vergi:</b> çok değer kazanmış hisseyi satmak sermaye kazancı vergisi doğurur; hisseyi tut, kazanç+temettüyü öde, Libor + spread al → satıp bankalar arası mevduata yatırmakla eşdeğer."),
    dict(id="c05-036", t="kullanim", src=S + "139",
         q="Kospi 200 örneği: hisse swapı yabancı yatırım limitlerini nasıl aşar? Hangi üç kısıtı çözer?",
         a="Yabancılar sadece açık pozisyonun %15'ine kadar tutabiliyor, tahsis vadede kayboluyor, pozisyon roll edilemiyor. Koreli aracı kurumun offshore iştiraki/SPV'siyle master swap anlaşması; "
           "swaplar vadeliyi replike eder, iki yerleşik olmayan taraf arasında ve yurt dışında kayıtlı → limit uygulanmaz. Kore kurumu kendi hesabına vadeliyle hedge eder (yerleşik olduğu için limit yok). "
           "Çözülen kısıtlar: (1) sahiplik, (2) işlem, (3) roll etme."),
    dict(id="c05-037", t="kullanim", src=S + "139–140",
         q="Tayvan/Kore'de hisse açığa satışı yasakken convertible bond arbitrajcısı nasıl kısa pozisyon alır?",
         a="Hissenin doğal sahibiyle equity swap: CB trader hisse getirisini sahibine öder (swap'ta kısa), sahibi uzun hisse pozisyonunu uzun swap'a çevirir ve fiziki hisseleri hedge için CB trader'a verir. "
           "Vadede (genelde 1 yıl) hisseler iade edilir, swap nakitle kapatılır. CB'deki gömülü opsiyonun hedge'i sürekli değişen kısa pozisyon gerektirir."),
    dict(id="c05-038", t="kullanim", src=S + "140",
         q="Riskli kuponlu tahvildeki kredi riskini nasıl 'soyarsın'? Sonuca ne denir?",
         a="Tahvil getirisi iki riske bağlı: kredi spread'i ve faiz. Asset swap ile sabit swap oranı öde, Libor al → faiz riski gider, kredi riski kalır. Sonuç: <b>asset swap spread</b>."),
    dict(id="c05-039", t="kullanim", src=S + "140",
         q="Swaplarla kurulabilecek üç spread işlemi nedir? Her ürünü 'spread ürünü'ne çevirmenin faydası?",
         a="(1) n dönem sabit s öde, Libor al. (2) Aynı para biriminde iki değişken oran: Libor öde, başka oran al (basis swap). (3) Farklı para birimlerinde iki değişken oran (currency swap). "
           "Fayda: kredi riski azalır, başlangıç değeri sıfır olur, değerlemesi kolaylaşır."),
    dict(id="c05-040", t="kullanim", src=S + "140–141",
         q="Devletler faiz swaplarını borç yönetiminde nasıl kullanabilir? Fransa örneğinin riski?",
         a="Borcun ortalama vadesini (durasyonunu) ayarlamak ve faiz maliyetini düşürmek için. Fransa €644.8 milyar borcun ortalama vadesini (~6 yıl 73 gün) belirgin kısaltmak için €150 milyara kadar swap kullanımını değerlendirdi. "
           "Risk: devletin OTC türev işlemleri spread'leri bozabilir, bankalar devletin pozisyonlarının önüne geçebilir (front-running); 'piyasaya birden yayılırsa korkunç bir karmaşa olur'."),
    dict(id="c05-041", t="kullanim", src=S + "141–142",
         q="LIFFE'nin swap referanslı 'Libor Financed Bond' vadelisi neden tasarlandı?",
         a="DTB Bund vadelisindeki <b>short squeeze</b>'den kaçınmak için (en ucuz teslim edilebilir tahvilin fiyatı uzlaşmaya yaklaşırken şişiriliyordu). "
           "Tahvil sepeti yerine ISDA benchmark swap oranına referanslı ve <b>nakdi uzlaşmalı</b> → squeeze yok; swap pozisyonunun dışbükeyliğini replike ettiği için baz riski azalır."),
    # ---------- swapping new issues ----------
    dict(id="c05-042", t="atom", src=S + "142",
         q="Yeni ihraçları swap'lamadaki dört pratik komplikasyon nedir?",
         a="(1) Ücret, komisyon, masraf → kupon değil <b>all-in-cost</b>. (2) Para piyasası (ACT/360), tahvil (30/360 yıllık/6 aylık) ve swap kotasyon konvansiyonları farklı → dönüşüm gerekir. "
           "(3) Kredi riski: ihraççı kredi spread'i swap spread'inden farklı. (4) Swap'la Libor altı (sub-Libor) finansmana nasıl ulaşılır."),
    dict(id="c05-043", t="formul", src=S + "143–144 (denklem 55–59)",
         q="Shinhan Bank: $200mn, 3 yıl, %4 kupon, reoffer 99.659, ücret 20 bp, masraf $75,000. Net gelir ve sabit all-in-cost?",
         a="Gelir = \\(200m(0.99659-0.0020)-75{,}000=198{,}843{,}000\\). IRR: \\(198.843m=\\frac{8m}{1+y}+\\frac{8m}{(1+y)^2}+\\frac{208m}{(1+y)^3}\\Rightarrow y\\approx\\) <b>%4.209</b> (30/360). Kupon %4 değil, gerçek maliyet bu."),
    dict(id="c05-044", t="formul", src=S + "144–145 (denklem 60–63, Şekil 5-17)", img="c05_newissue",
         q="Shinhan ihracını değişkene çevir: 3 yıllık receiver swap %3.341 (6 aylık 30/360). Yıllık eşdeğer, sabit alım ve eksik kalan tutar?",
         a="\\((1+r)=(1+0.03341/2)^2\\Rightarrow r=3.369\\%\\) → yıllık \\(200m\\times0.03369=6{,}738{,}000\\). Kupon 8m → eksik \\(1{,}262{,}000\\). "
           "Bunu kapatmak için ihraççı Libor + spread öder. Kitap: 30/360 bazında ~66 bp (≈ kupon − swap oranı), ACT/360 Libor konvansiyonuna çevirince <b>~60 bp</b>; piyasa haberi 63 bp diyordu (fark: basitlik için 12 aylık Libor kullanılması).",
         ex="Kontrol: 1,262,000 / 200m = 63.1 bp; %4 − %3.341 = 65.9 bp. Hangi oranı neye eşitlediğine dikkat."),
    dict(id="c05-045", t="formul", src=S + "146–148 (denklem 64–67)",
         q="A notlu İngiliz kuruluş: $100mn, 2 yıl, %6 kupon, ihraç fiyatı 100¾, komisyon 1¼, masraf $75,000. Net gelir ve IRR? Sonra ne yapar?",
         a="\\((100.75-1.25)/100\\times100m=99.5m\\); masraf sonrası <b>99,425,000</b>. IRR: \\(99.425m=\\frac{6m}{1+y}+\\frac{106m}{(1+y)^2}\\Rightarrow y\\approx\\) <b>%6.315</b>. "
           "Sonra swap <b>satar</b> (sabit %5.46 al, Libor öde) → yaklaşık USD Libor + 54 bp; sonra USD değişkeni GBP değişkene currency swap'la çevirir.",
         ex="Kitaptaki (66) denkleminde kupon '60,000' yazıyor; doğrusu 6,000,000."),
    dict(id="c05-046", t="atom", src=S + "146 (dipnot 26)",
         q="Negative pledge, pari passu ve cross default ne demek?",
         a="<b>Negative pledge:</b> ihraççının sonradan başka tahvillerin riskini iyileştirmesiyle bu yatırımcılar daha kötü duruma düşmez. "
           "<b>Pari passu:</b> bu tahvilin hiçbir yatırımcısı diğerine göre avantajlı değil. <b>Cross default:</b> ihraççı başka bir tahvilde temerrüde düşerse, vadesine zaman olsa bile bu tahvil de temerrütte sayılır."),
    dict(id="c05-047", t="atom", src=S + "148",
         q="Ödeme günü tatile denk gelirse tahvil ile swap konvansiyonu nasıl farklıdır? Sonuç?",
         a="Tahvil: ilk iş gününe kayar, <b>tutar değişmez</b>. Swap: bir sonraki iş gününe kayar (sonraki ay ise bir önceki iş günü) ve <b>tutar gerçek gün sayısına göre ayarlanır</b>. "
           "Swap tahvil portföyü hedge'i olarak kullanılınca tarih ve tutarlar tam örtüşmeyebilir. Ayrıca ekranda görülen swap oranları sadece en iyi müşterilere geçerli olabilir."),
    # ---------- CCS vs FX swap ----------
    dict(id="c05-048", t="diyagram", src=S + "148–150 (Şekil 5-19, 5-20, denklem 68)", img="c05_ccs_fxs",
         q="Çiz ve karşılaştır: currency swap vs FX swap. Neden biri anaparaları aynı kurla, diğeri farklı kurla geri değişir?",
         a="Currency swap: anaparalar \\(e_{t_0}\\) ile değişilir, ara dönemlerde iki para biriminde Libor faizleri ödenir, vadede <b>aynı</b> \\(e_{t_0}\\) ile geri değişilir. "
           "FX swap: ara faiz yok, geri değişim \\(f_{t_0}=e_{t_0}\\frac{1+L^{USA}\\delta}{1+L^{EUR}\\delta}\\) ile. "
           "Faiz farkı currency swap'ta ara ödemelerle açıkça ödenir; FX swap'ta vadedeki değişim kuruna gömülür."),
    dict(id="c05-049", t="atom", src=S + "150",
         q="Mühendislik açısından currency swap ve FX swap neye benzer?",
         a="Currency swap ≈ farklı para birimlerinde iki <b>FRN</b>'nin (kredi riski yok) takası. FX swap ≈ farklı para birimlerinde iki <b>sıfır kuponlu tahvil</b>in takası. "
           "Gelecek Libor'lar bilinmediği için risk profilleri hafifçe farklı."),
    dict(id="c05-050", t="atom", src=S + "150",
         q="Par swap, accrual swap, commodity-linked IRS, crack spread swap, extendible swap ve power Libor swap nedir?",
         a="<b>Par swap:</b> başta/sonda 100 nominal değişimiyle hesaplanan standart IRS. <b>Accrual:</b> Libor + spread sadece Libor belirli bant içindeyken işler. "
           "<b>Commodity-linked IRS:</b> Libor'a karşı emtia fiyatına bağlı sabit oran (petrol alıcısı: petrol arttıkça ödediği sabit oran düşer). "
           "<b>Crack spread:</b> rafineri ürünün değişken fiyatını öder, ham petrol + sabit marj alır. <b>Extendible:</b> bir tarafa vadeyi uzatma hakkı. <b>Power Libor:</b> Libor²/³ eksi sabit, değişkene karşı."),
    dict(id="c05-051", t="formul", src=S + "150–151 (denklem 69–70)",
         q="PV01 ve DV01'i tanımla.",
         a="<b>PV01:</b> \\(t_i\\)'lerde ödenen 0.0001'lik annuitenin Libor/forward oranlarla bugünkü değeri: \\(PV01=\\sum_{i=1}^n\\frac{(.01)\\delta}{\\prod_{j=1}^i(1+L_{t_j}\\delta)}\\) (1 bp duyarlılığı için 100'e böl). "
           "<b>DV01:</b> getiride 1 bp değişimin dolar değeri: \\(DV01=m\\times(\\text{tahvil fiyatı})\\times(.01)\\); m modifiye durasyon. Fiyat her zaman <b>kirli</b> fiyat (temiz + birikmiş faiz)."),
    dict(id="c05-052", t="atom", src=S + "151",
         q="Bölüm 5'in sonucu: menkul alıp satmak yerine getirileri swap'lamak neden daha iyi olabilir? (üç neden)",
         a="(1) Satış/alım nakit doğurur, yönetilmesi gerekir. (2) Menkul likit olmayabilir, satmak zor. (3) Satıldıktan sonra geri lazım olursa arama maliyeti: bulunabilir mi, kaça, komisyon? "
           "Swaplar nakit kullanımını kaldırır, iki işlemi bire indirir ve potansiyel kredi riskini ortadan kaldırır."),
    # ---------- forcing / variations ----------
    dict(id="c05-053", t="zorlayici", src=S + "109–151",
         q="Bölüm 5'i tek cümleye ve tek formüle indir.",
         a="Cümle: <b>Her swap = bir varlık + değeri hep sıfır olan Libor FRN'si; anaparalar götürür, geriye 'varlığın getirisini al, Libor öde' kalır.</b> "
           "Formül: \\(s_{t_0}=\\dfrac{\\sum B(t_0,t_i)F(t_0,t_{i-1})}{\\sum B(t_0,t_i)}\\) (FRN = par olduğu için de \\(s=\\frac{1-B(t_0,t_n)}{\\sum B(t_0,t_i)}\\), δ = 1)."),
    dict(id="c05-054", t="varyasyon", src=S + "131–137",
         q="Varyasyon: FRN = N ise swap oranını sadece iskonto faktörleriyle yaz (δ = 1). Bu, (54) ile neden tutarlı?",
         a="Sabit bacak = par tahvil: \\(s\\sum B_i+B_n=1\\Rightarrow s=\\frac{1-B_n}{\\sum_iB_i}\\). (54)'te \\(B_iF_{i-1}=B_{i-1}-B_i\\) (çünkü \\(1+F_{i-1}=B_{i-1}/B_i\\)); pay teleskopik toplanır: \\(\\sum(B_{i-1}-B_i)=1-B_n\\). Aynı sonuç.",
         ex="Alıştırma 4 verisiyle (orta fiyatlar f0=8.11, f1=9.02, f2=10.14): B1≈0.9250, B2≈0.8485, B3≈0.7703 → 3 dönemlik swap oranı ≈ %9.03."),
    dict(id="c05-055", t="varyasyon", src=S + "116, 140",
         q="Varyasyon: Asset swap ile CDS'i kontrat denklemiyle karşılaştır. Hangi bacak farkı yaratır?",
         a="Asset swap = riskli tahvil + (sabit öde, Libor al) IRS → Libor + spread al, <b>tahvil hâlâ sende</b> (kredi riski + anapara fonlaması). "
           "CDS = riskli tahvil + IRS + <b>Libor kredisi</b> (fonlamayı da ekle) → anaparalar götürür, sadece spread ve temerrüt ödemesi kalır. Fark: 'sıfır' olan Libor kredisinin eklenip eklenmemesi."),
    # ---------- applications ----------
    dict(id="c05-056", t="uygulama", src=S + "143–145",
         q="Haftalık uygulama: Türkiye'de yakın zamanda yapılmış bir Eurobond ihracı seç (Hazine, banka ya da şirket). Kupon, ihraç fiyatı ve tahmini ücretlerle sabit all-in-cost'u (IRR) hesapla; aynı vadeli USD swap oranıyla değişken all-in-cost'u (SOFR + spread) bul.",
         a="Adımlar: net gelir = tutar × (fiyat/100 − ücret) − masraf → IRR → kupon ile swap oranı farkını kapatan spread → gün sayımı dönüşümü (30/360 ↔ ACT/360). "
           "Sonucu ihraççının CDS seviyesiyle karşılaştır.",
         ex="Açık uçlu; kullandığın verilerin kaynağını not et."),
    dict(id="c05-057", t="uygulama", src=S + "126–128, 148–150",
         q="Haftalık uygulama: Bir şirket USD borçlanmış ama TL geliri var. Currency swap ile FX swap (roll edilen) arasındaki seçimi kontrat denklemleriyle karşılaştır: hangisinde faiz farkı ara ödemelerde, hangisinde vade kurunda?",
         a="Currency swap: USD Libor/SOFR al, TL değişken (ya da sabit) öde, anaparalar aynı kurla geri değişilir → faiz farkı ara ödemelerde. "
           "Roll edilen FX swap: her vadede forward kuruna gömülü faiz farkı + yeniden fiyatlama (roll) riski. Uzun vadeli borç için currency swap vade eşleşmesi sağlar."),
    dict(id="c05-058", t="uygulama", src=S + "154–155 (Alıştırma 7c)",
         q="Alıştırma: Şirket $10mn borçlanmak istiyor. EUR Libor %5.7, USD Libor %6.7; EUR-USD currency swap spread'i 2 yıl −90 bp. Doğrudan USD mi borçlanmalı, EUR borçlanıp swap'lamalı mı?",
         a="Karşılaştırma: doğrudan USD maliyeti (USD Libor + şirketin spread'i) vs EUR'da borçlanma maliyeti (EUR Libor + EUR spread'i) + currency swap'ta EUR Libor al / USD Libor + spread öde. "
           "Swap spread'inin hangi bacağa ve hangi işaretle uygulandığını açıkça yaz; sentetik USD maliyeti doğrudan maliyetten düşükse EUR'dan git. Şirketin iki piyasadaki kredi spread'i kararı belirler."),
]
