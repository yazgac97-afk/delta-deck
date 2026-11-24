CHAPTER = {"no": 10, "title": "Opsiyon mühendisliği ve uygulamalar", "pages": "277–313"}

_X = [70 + i for i in range(61)]


def _c(K):
    return [max(x - K, 0) for x in _X]


def _p(K):
    return [max(K - x, 0) for x in _X]


DIAGRAMS = {
    "c10_synth_fwd": ("payoff", {"title": "Uzun K-call + kısa K-put = K'dan uzun forward",
        "xlabel": r"$F_T$", "ylabel": "Vade payoff'u",
        "lines": [(_X, _c(100), "uzun call", "dashed"), (_X, [-v for v in _p(100)], "kısa put", "dotted"),
                  (_X, [x - 100 for x in _X], "toplam = F_T − K")], "marks": [(100, "K")]}),
    "c10_risk_rev": ("payoff", {"title": "Risk reversal: kısa K1-put + uzun K2-call",
        "xlabel": r"$S_T$", "ylabel": "Vade payoff'u",
        "lines": [(_X, [max(x - 110, 0) - max(90 - x, 0) for x in _X], "risk reversal")],
        "marks": [(90, "K1"), (110, "K2")]}),
    "c10_overwrite": ("payoff", {"title": "Call overwriting: uzun hisse + kısa Smax-call",
        "xlabel": r"$S_T$", "ylabel": "Değer (primle)",
        "lines": [(_X, [x - 100 for x in _X], "sadece hisse", "dashed"),
                  (_X, [min(x, 110) - 100 + 3 for x in _X], "hisse + kısa call + prim")],
        "marks": [(100, "S_t"), (110, "Smax")]}),
    "c10_strangle": ("payoff", {"title": "Kısa strangle (primle) ve uzun straddle (primle)",
        "xlabel": r"$S_T$", "ylabel": "Net payoff",
        "lines": [(_X, [4 - max(x - 108, 0) - max(92 - x, 0) for x in _X], "kısa strangle (Kp=92, Kc=108)"),
                  (_X, [abs(x - 100) - 8 for x in _X], "uzun straddle (K=100)", "dashed")],
        "marks": [(92, "Kp"), (100, "K"), (108, "Kc")]}),
    "c10_butterfly": ("payoff", {"title": "Uzun butterfly = uzun ATM straddle + kısa OTM strangle",
        "xlabel": r"$S_T$", "ylabel": "Vade payoff'u (primsiz)",
        "lines": [(_X, [abs(x - 100) for x in _X], "uzun straddle", "dashed"),
                  (_X, [-max(x - 110, 0) - max(90 - x, 0) for x in _X], "kısa strangle", "dotted"),
                  (_X, [abs(x - 100) - max(x - 110, 0) - max(90 - x, 0) for x in _X], "toplam")],
        "marks": [(90, "Kp"), (100, "K"), (110, "Kc")]}),
    "c10_binary": ("payoff", {"title": "Binary call ≈ (1/h)[C(K) − C(K+h)]",
        "xlabel": r"$S_T$", "ylabel": "Vade payoff'u",
        "lines": [(_X, [1 if x >= 100 else 0 for x in _X], "binary (R=1)", "dashed"),
                  (_X, [(max(x - 100, 0) - max(x - 104, 0)) / 4 for x in _X], "call spread / h (h=4)")],
        "marks": [(100, "K"), (104, "K+h")]}),
    "c10_range": ("payoff", {"title": "Range: uzun Hmin binary call + kısa Hmax binary call",
        "xlabel": r"$S_T$", "ylabel": "Vade payoff'u",
        "lines": [(_X, [1 if 90 <= x < 110 else 0 for x in _X], "range binary")],
        "marks": [(90, "Hmin"), (110, "Hmax")]}),
}

S = "s. "
CARDS = [
    dict(id="c10-001", t="atom", src=S + "277",
         q="Bölüm 10'un dayandığı 'önemli teorem' nedir? Pratikteki sınırı?",
         a="Tüm strike'larda opsiyon varsa, dikkatle seçilmiş (statik) bir opsiyon portföyü <b>istenen herhangi bir kazanç-kayıp profilini</b> replike edebilir; her varlık sentetik olarak opsiyonlarla kurulabilir. "
           "Teorik sonuç; gerçekte tüm strike'lar yok, ama yaklaşık olarak geçerli olabilir (dipnot 1)."),
    dict(id="c10-002", t="atom", src=S + "278–279",
         q="Payoff fonksiyonu \\(f(x_T)\\) ile finansal maruziyetlerin üç genel ilkesi nedir?",
         a="(1) Adil fiyatlı, başlangıç değeri sıfır bir maruziyet bazı x değerlerinde <b>negatif</b> olmalı (yoksa arbitraj) → swaplar; payoff her yerde ≥ 0 ise başlangıç değeri pozitif, peşin ödeme gerekir → opsiyonlar (market maker borçla alır, pozisyon değeri yine sıfır). "
           "(2) Maruziyet dışbükey, içbükey ya da doğrusal olabilir; dışbükeylikte volatilite fiyatlanmalı. (3) Payoff tercihen sadece x'e bağlı olmalı, dış risklerle oynamamalı (opsiyonla volatilite pozisyonu bunu sağlamayabilir; Bölüm 14)."),
    dict(id="c10-003", t="atom", src=S + "279–280",
         q="Opsiyonların dayanağı \\(x_t\\) olabilecek alışılmış ve 'karmaşık' risklere örnek ver.",
         a="Alışılmış: faizler (Libor, swap, CP, fed funds, EONIA), majör kurlar, hisse endeksleri, emtia vadelileri, tahvil endeksleri (EMBI+). "
           "Karmaşık: <b>toplam varyans</b> \\(x_T=\\int_t^T\\sigma_u^2S_u^2du\\) (volatilite = karekökü), iki risk arasındaki <b>korelasyon</b>, <b>temerrüt olasılığı</b>, olağanüstü olay olasılığı ('Cat' enstrümanları), depolanamayanlar (elektrik, hava, bant genişliği)."),
    # ---------- synthetic long/short ----------
    dict(id="c10-004", t="diyagram", src=S + "280–281 (Şekil 10-2, 10-3)", img="c10_synth_fwd",
         q="Çiz: aynı K ve T'li uzun call + kısa put. Vadede ne olur?",
         a="\\(C(T)-P(T)=F_T-K\\): sadece biri ITM olabilir. Toplam, K'dan girilmiş <b>uzun forward</b>'ın payoff'u. Opsiyonlar ATM ise tam sentetik."),
    dict(id="c10-005", t="formul", src=S + "282 (denklem 4–8)",
         q="Sentetik forward argümanından put-call parity'yi türet (forward ve spot versiyonu).",
         a="\\(C(T)-P(T)+(K-F_t)=F_T-F_t\\). \\(\\{\\)uzun call, kısa put, \\(e^{-r(T-t)}(K-F_t)\\) nakit\\(\\}\\) portföyünün t değeri sıfır olmalı:"
           "\\[C(t)-P(t)=e^{-r(T-t)}(F_t-K)\\]"
           "Depolama/convenience yield yoksa \\(F_t=e^{r(T-t)}S_t\\) → \\(C(t)-P(t)=S_t-e^{-r(T-t)}K\\). Avrupa tipi, ara ödeme yok."),
    dict(id="c10-006", t="formul", src=S + "283–285 (Şekil 10-5)",
         q="Conversion arbitrajı: S = 100, 90 günlük ATM, fonlama %5, C − P = 2.10. Maliyet kalemleri ve kâr? Tersi ne?",
         a="Hisseyi borçla al, ATM call sat, ATM put al → tam hedge. Maliyet: fonlama \\(100(.05)(90/360)=1.25\\) + hisse .05 + put .20 + call .20 + operasyon .25 = <b>1.95</b>. Kâr \\(2.10-1.95=0.15\\). "
           "C − P farkı negatifse ters pozisyon: <b>reversal</b> (risk reversal ile karıştırma)."),
    dict(id="c10-007", t="atom", src=S + "285",
         q="Conversion/reversal fırsatları neden dışarıdakiler için gerçek arbitraj değildir? (dört neden)",
         a="(1) Salon dışı yatırımcının işlem maliyeti çok yüksek. (2) Dayanak ve opsiyonları <b>eşzamanlı</b> işleyemez; emir salona ulaşana kadar fiyat kayar. "
           "(3) Kazanç ara sıra işlem için çok küçük; sadece uzman market maker'a değer. (4) Ciddi bir risk: <b>pin riski</b>."),
    dict(id="c10-008", t="atom", src=S + "285",
         q="Pin riski nedir? Nedeni nedir?",
         a="Conversion vadede (cuma) hisse tam strike'ta kapanırsa: put'u kullanmaz ve call atanmazsa hafta sonu <b>uzun hisse</b>; put'u kullanır ve call atanırsa <b>kısa hisse</b> pozisyonuyla kalırsın; pazartesiye kadar fiyat oynar. "
           "Neden: payoff'taki \\(S_T=K\\) <b>kırılma</b> noktası; hedge oranı küçük hareketle 0'dan 1'e atlar. Deltası kesikli sıçrayan her enstrümanda benzer risk var (egzotikler)."),
    dict(id="c10-009", t="diyagram", src=S + "286–287 (Şekil 10-6)", img="c10_risk_rev",
         q="Risk reversal nedir? Sıfır maliyetli nasıl kurulur, payoff'u?",
         a="Farklı strike'larla sentetik uzun/kısa: <b>kısa K<sub>1</sub>-put + uzun K<sub>2</sub>-call</b>, \\(K_1\\lt S_t\\lt K_2\\), ikisi de OTM. Strike'lar primler eşit olacak şekilde seçilirse <b>sıfır maliyet</b>. "
           "Vadede K<sub>1</sub>–K<sub>2</sub> arasında 0, altında kayıp, üstünde kazanç → küçük hareketlere nötr uzun pozisyon. Çıplak alınırsa boğa görüşü. FX'te emtia gibi işlem görür."),
    dict(id="c10-010", t="atom", src=S + "287–288 (Şekil 10-7)",
         q="'1 aylık 25-delta risk reversal 0.3'ten 0.91'e EUR call lehine yükseldi' ne anlama gelir?",
         a="İkisi de OTM ve 'güncel' deltası 0.25 olan bir call ve bir put'tan oluşan risk reversal; <b>25-delta EUR call, 25-delta EUR put'tan pahalı</b> (volatilite puanı cinsinden 0.91). "
           "Euro yükselişi beklentisiyle EUR call market maker'ları risk reversal alıyordu; ima edilen volatilite de genel olarak yükseldi (%11.78 → %13.1)."),
    dict(id="c10-011", t="kullanim", src=S + "287–288",
         q="Paris'teki seyahat şirketi neden USD call alıp USD put satan sıfır maliyetli risk reversal kullandı? Futures'a göre avantajı?",
         a="EUR geliri var, ABD/Çin/Endonezya/Güney Amerika tedarikçilerine USD ödeyecek → USD/EUR yükselişine karşı hedge (maruziyetin %30'u). Doğrudan USD call almaktan <b>ucuz</b> (satılan put primi alınan call'u finanse ediyor). "
           "Küçük hareketlerde nötr, büyük hareketlerde futures gibi hedge. Avantaj: opsiyonlardan oluştuğu için genelde <b>günlük MtM yok</b>."),
    dict(id="c10-012", t="diyagram", src=S + "288–290 (denklem 14–18, Şekil 10-8, 10-9)", img="c10_overwrite",
         q="Call overwriting nedir? Vadedeki değer ve 'getiri artırımı' tam olarak neyi artırır?",
         a="Uzun hisse + \\(K=S_{max}\\) strike'lı kısa call (yatırımcının satmaya razı olduğu fiyat). Faiz sıfırken vade: kullanılmazsa \\(C_{max}+S_{t+\\Delta}\\); kullanılırsa \\(C_{max}+S_{max}\\). "
           "Fiyat \\(S_{max}\\) altında kalırsa ekstra prim; üstüne çıkarsa kazanç zaten satmaya razı olunan seviyede kesilir. Artan şey nesnel risk-getiri değil, yatırımcının <b>öznel</b> beklenen getirisi."),
    dict(id="c10-013", t="kullanim", src=S + "290–291",
         q="Russell endeksi yeniden dengelemesi öncesi fon yöneticileri neden call overwriting kullanır?",
         a="Piyasa yönsüz (küçük hisseler yıl içinde az hareket etti); hedge fonlarla rekabet mutlak getiri arayışını artırıyor. Volatiliteyi bastırsa da en kötü sonuç <b>düşüşte hisseden iyi performans</b> → getiri artırımı. "
           "Endeksi takip eden fonlar periyodik revizyonlarda zaten yeniden dengeleme yapmak zorunda."),
    # ---------- volatility strategies ----------
    dict(id="c10-014", t="formul", src=S + "291–292 (denklem 19, Şekil 10-10)",
         q="İtalyan banka örneği: ABC 1874.6, %4 OTM put ve call satıldı (6 hafta, vol %22). Başabaş noktaları ve piyasanın ima ettiği hareket? Müşterinin görüşü?",
         a="Strike'lar ≈ 1799 / 1949; alınan primle başabaş (faiz hariç) <b>1762 ve 1987</b> (kitap ±37.5 kullanıyor). İma edilen dönem hareketi: \\(0.22\\sqrt{6/52}\\times1874.6=140.09\\) → yaklaşık <b>±%7.5</b>. "
           "Başabaşlar ±%4'e göre kurulduğundan müşteri gerçekleşen volatilitenin %7.5'ten çok daha düşük, %4'ün de biraz altında olmasını bekliyor (kısa volatilite görüşü).",
         ex="Kitap primi spot'un %2.5'i olarak veriyor (≈ 46.9) ama başabaşı ±37.5 ile hesaplıyor; tutarsızlığı not et."),
    dict(id="c10-015", t="diyagram", src=S + "292–294 (Şekil 10-11, 10-12)", img="c10_strangle",
         q="Strangle ve straddle'ı tanımla ve kısa strangle ile uzun straddle'ı çiz. Hangisi daha pahalı/daha dışbükey?",
         a="<b>Strangle:</b> farklı strike'lı put (K<sub>p</sub>) ve call (K<sub>c</sub>), \\(K_p\\lt S_{t_0}\\lt K_c\\); satıcı \\(C(t)+P(t)\\) toplar, fiyat ılımlı kalırsa kazanır. "
           "<b>Straddle:</b> \\(K_p=K_c\\). Uzun straddle uzun strangle'dan pahalı; ATM straddle başlangıçta daha dışbükey, <b>maksimum gamma</b>."),
    dict(id="c10-016", t="kullanim", src=S + "293",
         q="Bayram/tatil döneminde 1 aylık 10-delta EUR/USD strangle satma önerisinin mantığı nedir?",
         a="Put 1.3510, call 1.3610, spot 1.3562, prim nominalin %0.3875'i. İma edilen volatilite tatilde gelecekteki <b>gerçekleşen</b> volatiliteden yüksek; kur dar bantta kalır, opsiyonlar kullanılmadan sona erer. "
           "FX'te 10-delta, 25-delta opsiyonlar 'yüzde OTM'den daha likit. Mevsimsellik tartışmaya açık, ampirik bir önerme."),
    dict(id="c10-017", t="atom", src=S + "294–295 (Şekil 10-13)",
         q="Straddle/strangle statik mi dinamik mi? S sürekli küçük salınıp [S₁, S₂] dışına hiç çıkmazsa iki yaklaşım nasıl farklılaşır?",
         a="Burada anlatıldığı haliyle <b>statik</b> (delta hedge yok). Dinamik versiyon: ATM straddle başta delta-nötr, fiyat oynadıkça hedge ayarlanır. "
           "S sık ve küçük salınıp bandı terk etmezse <b>statik straddle zarar eder</b> (prim gider), <b>dinamik delta-hedge'li straddle kazanabilir</b> (salınımların büyüklüğü ve sıklığına bağlı)."),
    dict(id="c10-018", t="diyagram", src=S + "295–296 (denklem 22–23, Şekil 10-14)", img="c10_butterfly",
         q="Butterfly'ın kontrat denklemleri nedir? Kısa butterfly neden kullanılır? AUD örneği?",
         a="Uzun butterfly = uzun ATM straddle + kısa %k OTM strangle (strangle satışı straddle maliyetini düşürür). "
           "Kısa butterfly = kısa ATM straddle + uzun OTM strangle: kısa straddle prim getirir ama kaybı sınırsız; risk yöneticisi için strangle alınarak kayıp sınırlanır (net prim azalır). "
           "AUD: ATM call/put sat, 0.682 call ve 0.6375 put al; nominalin %0.3'ü. Vega-nötr de kurulabilir."),
    # ---------- exotics ----------
    dict(id="c10-019", t="atom", src=S + "296–297",
         q="Egzotik opsiyonların vanilla kombinasyonlarına karşı genel ilkesi nedir?",
         a="Vanilla'ları birleştirip istenen payoff'u kurmak yerine istenen şeyi <b>doğrudan</b> yapan yeni kontrat tasarla; bunlar genelde vanilla opsiyonlarla hedge edilir ama egzotik olarak satılır. "
           "'Egzotik' terimi yanıltıcı olabilir; birçoğu artık vanilla gibi işlem görüyor."),
    dict(id="c10-020", t="diyagram", src=S + "297–299 (denklem 24–27, Şekil 10-15, 10-16)", img="c10_binary",
         q="Binary (dijital) call'u tanımla ve vanilla call'larla replike et. Minimum tick neden eşitliği tam yapar?",
         a="\\(C^{bin}(T)=R\\) eğer \\(K\\le S_T\\), değilse 0 (nakit ya da varlık ödeyebilir). R = 1, minimum tick h ile: "
           "\\[\\text{Binary call}(K)\\cong\\tfrac1h\\text{ uzun }K\\text{-call}+\\tfrac1h\\text{ kısa }(K+h)\\text{-call}\\]"
           "Borsa minimum tick'i \\(|S_t-S_{t+\\Delta}|\\lt h\\)'yi imkânsız kılar → yaklaşım tam eşitlik olur."),
    dict(id="c10-021", t="formul", src=S + "299 (denklem 28–33)",
         q="Binary fiyatı vanilla call fiyatının hangi türevidir? BS altında kapalı formu ve deltayla benzerliği?",
         a="σ K'ya bağlı değilse \\(C^{bin}(t)=\\lim_{h\\to0}\\frac{C_K-C_{K+h}}{h}\\) — vanilla call'un K'ya göre türevi (eksi işaretiyle; kitap ∂C/∂K yazıyor). BS: "
           "\\[C^{bin}(t)=e^{-r(T-t)}N(d_2)\\]"
           "Vanilla delta \\(N(d_1)\\) ile aynı biçim; olasılık dağılımı gibi S-şekilli."),
    dict(id="c10-022", t="atom", src=S + "300 (Şekil 10-17)",
         q="Binary call'un zaman değeri ve volatilite pozisyonu moneyness'a göre nasıl değişir? Gamma'sı neye benzer?",
         a="Derin OTM ≈ 0, ATM ≈ ½, ITM 1'e yaklaşır ama asla 1'i (R'yi) geçmez → ITM binary'nin zaman değeri <b>negatif</b>. "
           "Binary alan: OTM'de <b>uzun</b> volatilite, ITM'de <b>kısa</b> volatilite (K+h call'un eğriliği baskın, fiyat içbükey), ATM'de nötr. "
           "Binary fiyatı ≈ vanilla delta → binary deltası ≈ vanilla gamma → binary gamması ≈ vanilla'nın S'ye göre üçüncü türevi (S artınca negatife döner)."),
    dict(id="c10-023", t="diyagram", src=S + "300–301 (denklem 34–35, Şekil 10-18)", img="c10_range",
         q="Range opsiyonunu binary'lerle kur. Japon ihracatçı örneği?",
         a="Range = uzun \\(H_{min}\\)-binary call + kısa \\(H_{max}\\)-binary call. Yol bağımlı versiyon: S tüm ömür boyunca \\((H_{min},H_{max})\\) içinde kalırsa R öder, değilse 0. "
           "İhracatçılar yenin 114–119 bandında kalacağına oynayan 1–3 aylık binary'ler aldı; bariyere değerse prim kaybedilir. Kayıp sınırlı; dolar strangle'ı <b>satmaya</b> benzer (yen açısından yen strangle'ı almak)."),
    dict(id="c10-024", t="atom", src=S + "301–302 (Şekil 10-19, 10-20)",
         q="Knock-out ve knock-in opsiyonları tanımla; down-and-out ve up-and-out örneklerini ver.",
         a="Vanilla opsiyona eşikler eklenir; dayanak eşiği aşarsa payoff kesikli değişir. <b>Knock-out:</b> eşik geçilince opsiyon ölür (down-and-out call: \\(S_u\\lt H_{min}\\); up-and-out put: \\(H_{max}\\lt S_u\\)). "
           "<b>Knock-in:</b> eşik geçilince opsiyon doğar. Burada ele alınanlar knock-in/out anında OTM olanlar (pozitif içsel değerliler de var)."),
    dict(id="c10-025", t="denklem", src=S + "302–304 (denklem 38–40)",
         q="Bariyer opsiyonlar için kontrat denklemini mantığıyla türet.",
         a="\\(S_t\\lt H\\): knock-out zaten değersiz, knock-in zaten 'içeride' → knock-in + knock-out = vanilla. \\(H\\lt S_t\\): ömür boyunca S ya H'nin üstünde kalır ya altına iner, ikisinden biri kesin olur → ikisini birlikte almak vanilla payoff'u garanti eder."
           "\\[\\text{Vanilla call}(K)=\\text{Knock-in call}(K,H)+\\text{Knock-out call}(K,H)\\]"),
    dict(id="c10-026", t="formul", src=S + "304–305 (denklem 41–47, Şekil 10-21)",
         q="Down-and-out ve down-and-in call fiyatlarını yaz. Knock-in neden S, K'nın sağına gittikçe ucuzlar?",
         a="\\(C^O(t)=C(t)-J(t)\\) (\\(H\\le S_t\\)), \\(C^O+C^I=C\\) → \\(C^I(t)=J(t)\\). \\(S_t=H\\)'de \\(J=C\\) → \\(C^O=0\\). "
           "Knock-out vanilla'dan ucuz; S bariyere yaklaştıkça iskonto büyür; deltası her yerde yüksek ve H'de süreksiz. "
           "Knock-in: \\(H\\lt S_t\\) olduğu sürece sahibi vanilla payoff'a erişemiyor; S sağa gittikçe vanilla'ya sahip olma olasılığı düşüyor.",
         ex="Formüller BS varsayımları (smile yok) altında; smile fiyatı değiştirir (dipnot 12)."),
    dict(id="c10-027", t="kullanim", src=S + "305",
         q="Dolar/yen knock-in örneği: JPY119 strike'lı, JPY109.30'da knock-in olan dolar put satanlar yen yükselince neden panikle put aldı?",
         a="Dolar bariyere (109.30) yaklaştıkça sattıkları opsiyonların <b>varlığa gelme</b> ve zarar ettirme olasılığı sıçradı; pozisyonu kapatmak için OTM dolar put'ları aldılar (stop-loss talebi), risk reversal dolar put lehine 4 puana çıktı. "
           "Ders: bariyer opsiyonların MtM değerleri küçük aralıklarda <b>kesikli</b> değişebilir."),
    dict(id="c10-028", t="kullanim", src=S + "306",
         q="Havayolu örneği: faiz ve yakıt riskini tek bir bariyer opsiyonla nasıl ucuza hedge eder?",
         a="Normal cap faiz eşiği aşınca öder. Bariyerli yapıda cap sadece <b>hem faiz hem yakıt fiyatı yüksekse</b> tetiklenir (yakıt ucuzken faiz yüksekse ödemez). Bariyer opsiyonun dayanağından farklı bir riske bağlı. "
           "Ayrı ayrı iki opsiyondan daha ucuz."),
    dict(id="c10-029", t="atom", src=S + "306",
         q="Egzotik opsiyon kitaplarının risk yönetimini zorlaştıran üç yeni risk nedir?",
         a="(1) Eşikler yüzünden Greeks'te <b>sıçramalar/süreksizlikler</b>; bazı Greeks eşikte tanımsız; spot eşiğe yakınken küçük hareketle delta/gamma/vega kesikli değişir. "
           "(2) <b>Yol bağımlılık</b> → Monte Carlo daha hassas ve pahalı, eşik yakınında daha fazla yol gerekir. (3) Vanilla ve dijitallerle hedge <b>smile</b>'dan güçlü etkilenir."),
    dict(id="c10-030", t="atom", src=S + "307–309 (denklem 48–51, Şekil 10-22, 10-23)",
         q="Risk reversal kotasyonu: '0.3/0.6 USD call bid' ne demek? 'flat/0.3' ile farkı?",
         a="Sayılar dolar değil <b>volatilite farkı</b>. Sağdaki: market maker'ın 25-delta USD call satıp 25-delta USD put alması (müşteri için dolar gücü) için almak istediği volatilite farkı. "
           "Soldaki: 25-delta USD call alıp put satması (dolar zayıflığı) için ödemeye razı olduğu fark. "
           "'flat/0.3': alış tarafında call ve put aynı volatiliteyle (sıfır maliyet); satışta call volatilitesi put'tan 0.3 puan yüksek. '0.3/0.6': dolar gücü talebi o kadar yüksek ki market maker alış tarafında bile 0.3 puan <b>öder</b>. "
           "Opsiyon maliyetleri için önce bir <b>baz volatilite</b> üzerinde anlaşılır, farklar ona eklenir."),
    dict(id="c10-031", t="formul", src=S + "309–310 (denklem 52–53)",
         q="Volatilite smile varsa binary fiyat formülü nasıl değişir?",
         a="Ima edilen volatilite strike'ın fonksiyonu \\(\\sigma(K)\\):"
           "\\[C^{bin}(t)=\\lim_{h\\to0}\\frac{C_K-C_{K+h}}{h}=\\frac{\\partial C_K}{\\partial K}+\\frac{\\partial C_K}{\\partial\\sigma(K)}\\frac{\\partial\\sigma(K)}{\\partial K}\\]"
           "(kitabın işaret konvansiyonuyla). Vanilla delta benzetmesi değişir; bariyerlerin hedge'i ve sentetik kurulumu da ciddi düzeltme ister."),
    dict(id="c10-032", t="atom", src=S + "310",
         q="Pozisyon limitleri statik opsiyon stratejilerini nasıl etkiler?",
         a="Vadeden önce değer r ve σ'ya da bağlı (\\(C(x_t,t|\\sigma,r)\\)); vadede sadece \\(\\max(x_T-K,0)\\). r ve σ stokastikse pozisyonlar <b>vega</b> ve <b>rho</b> riski taşır. "
           "Bu risklerde limiti olan oyuncu pozisyonu vadeden önce <b>kapatmak</b> zorunda kalabilir; özellikle vega riskli pozisyonlar."),
    dict(id="c10-033", t="zorlayici", src=S + "277–310",
         q="Bölüm 10'u tek cümleye indir.",
         a="<b>Her payoff vanilla call/put'ların (ve gerekirse binary'lerin) toplamıdır: call − put = forward, straddle/strangle = volatilite, call spread/h = binary, knock-in + knock-out = vanilla; egzotik, bu toplamı tek kontrata paketlemektir, ama kırılma noktaları (pin, bariyer) yeni riskler doğurur.</b>"),
    dict(id="c10-034", t="varyasyon", src=S + "280–286",
         q="Varyasyon: Uzun put + kısa call (aynı K) ne verir? Kısa K₁-put + uzun K₂-call'u tersine çevirirsen ne olur?",
         a="Uzun put + kısa call = <b>kısa forward</b> (K'dan). Uzun K₁-put + kısa K₂-call = ters risk reversal (yaka/collar'ın opsiyon kısmı): küçük hareketlere nötr <b>kısa</b> pozisyon; uzun hisseye eklenirse koruma + kazanç tavanı."),
    dict(id="c10-035", t="uygulama", src=S + "311 (Alıştırma 2)",
         q="Alıştırma: Danimarka EMU referandumu öncesi sıfır maliyetli risk reversal: EUR call 7.52 al, EUR put 7.44 sat, spot 7.45. Spot iki strike'ın ortasında değilken nasıl sıfır maliyet? Ima edilen volatiliteler hakkında ne söyler?",
         a="Call spot'tan uzak (7.52), put yakın (7.44) olmasına rağmen primler eşit → call'un <b>ima edilen volatilitesi daha yüksek</b> olmalı (risk reversal 0.25/0.45 EUR call lehine). Piyasa 'hayır' oyuyla krone'nin sert zayıflamasına prim veriyor (çarpık smile). "
           "'6 ve 12 aylık vol %1.55/%1.95' iki farklı vadenin ATM ima edilen volatilitesi; ATM vol varsa OTM vol de vardır (smile)."),
    dict(id="c10-036", t="uygulama", src=S + "312–313 (Alıştırma 4–5)",
         q="Alıştırma: Double no-touch (range binary) ve range accrual opsiyonları strangle/straddle'a nasıl benzer? Neden küçük ekipler range accrual'ı tercih eder?",
         a="İkisi de <b>kısa volatilite</b> görüşü: fiyat bantta kalırsa ödeme (range accrual'da bantta kalınan gün başına). Fark: dinamik hedge gerektirmez, kayıp ödenen primle sınırlı. "
           "Dinamik delta hedge'in kaynak ve beceri gerektirdiği küçük ekipler (Ontario Teachers örneği) için uygun. Double no-touch satıcısının riski: bariyere değmeme olasılığı düşerken büyük ödeme; butterfly ile kısa vol hedge edilebilir."),
    dict(id="c10-037", t="uygulama", src=S + "283, 286–288",
         q="Haftalık uygulama: VİOP'ta aynı vadeli ATM call ve put primlerini al; put-call parity ile sentetik vadeli fiyatı hesapla ve gerçek VİOP vadeli fiyatıyla karşılaştır. Conversion/reversal fırsatı işlem maliyetlerinden sonra kalıyor mu?",
         a="\\(F^{sentetik}=K+e^{rT}(C-P)\\). Fark ≥ (komisyon + spread + fonlama + teminat maliyeti) ise conversion (sentetik kısa + vadeli uzun) ya da reversal. Pin riski ve opsiyonların Avrupa/Amerikan tipi olduğunu kontrol et.",
         ex="Açık uçlu; VİOP kontrat şartlarını borsanın güncel şartnamesinden doğrula."),
]
