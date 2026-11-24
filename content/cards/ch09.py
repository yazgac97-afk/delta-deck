CHAPTER = {"no": 9, "title": "Dışbükeylik (convexity) pozisyonları", "pages": "249–275"}

_Y = [0.01 + i * 0.001 for i in range(120)]
_B30 = [1 / (1 + y) ** 30 for y in _Y]
_B1 = [1 / (1 + y) for y in _Y]
_F = [0.03 + i * 0.0005 for i in range(141)]
_SW = [(f - 0.07) * ((1 + f) ** 30 - 1) / (f * (1 + f) ** 30) for f in _F]

DIAGRAMS = {
    "c09_bond_curves": ("payoff", {"title": "30 yıllık sıfır kupon dışbükey, 1 yıllık neredeyse doğrusal",
        "xlabel": "Getiri y", "ylabel": "Fiyat (1 nominal)",
        "lines": [(_Y, _B30, "B(0,30)"), (_Y, _B1, "B(0,1)", "dashed")]}),
    "c09_swap_concave": ("payoff", {"title": "Sabit ödeyici swap değeri: forward orana göre içbükey (s=7%, T=30)",
        "xlabel": r"Düz forward oran $F_{t_0}$", "ylabel": "Swap değeri",
        "lines": [(_F, _SW, "payer swap")], "marks": [(0.07, "s")]}),
    "c09_quanto": ("eq", [
        {"title": "Standart currency swap (USD Libor vs EUR Libor)", "dates": [(0, "$t_0$"), (1, "$t_1$"), (2, "$t_2$")], "flows": [
            (0, +0.6, "+100m EUR"), (0, -0.6, r"$-100m\,e_{t_0}$ USD", False, 0.18), (1, +0.35, "+USD L"), (1, -0.35, "−EUR L (EUR)", True, 0.18),
            (2, +0.7, r"+USD anapara + L"), (2, -0.7, "−EUR anapara + L", True, 0.18)]},
        {"title": "Quanto (differential) swap: hepsi USD, anapara değişimi yok", "dates": [(0, "$t_0$"), (1, "$t_1$"), (2, "$t_2$")], "flows": [
            (1, +0.35, "+USD L × N$"), (1, -0.35, "−(EUR L + c) × N$", True, 0.18), (2, +0.35, "+USD L × N$", True), (2, -0.35, "−(EUR L + c) × N$", True, 0.18)]},
    ], ["→"]),
}

S = "s. "
CARDS = [
    dict(id="c09-001", t="atom", src=S + "249",
         q="Volatilite neden 'işlem görmesi' tuhaf bir şeydir? Kitap iki istatistiksel tanım örneği verir; ne söyler?",
         a="Volatilite bir <b>varlık</b> değil ve tanımı belirsiz: koşullu standart sapma \\(\\sqrt{E_t[S_t-E_t[S_t]]^2}\\) mı, ortalama mutlak sapma \\(E_t|S_t-E_t[S_t]|\\) mı? Farklı sayılar verir. "
           "Yine de piyasalar volatiliteyi doğrudan kote eder (cap/floor ve swaption volatiliteleri, hisse ima edilen volatilitesi) → onu izole edip fiyatlamanın bir yolu olmalı: farklı dışbükeyliğe sahip varlıklarla delta-nötr portföy."),
    dict(id="c09-002", t="atom", src=S + "250",
         q="Getiri eğrisi bulmacası: 10 yıllık sıfır kupon %5.2, 30 yıllık %4.94. Kurumsal açıklamalar ve Neftci'nin ek açıklaması nedir?",
         a="Kurumsal: 20 yıl sonrasına enflasyon beklentisi düşük olabilir; <b>preferred habitat</b> (sigortacılar uzun vadeli emeklilik yükümlülüklerini hedge etmek için uzun tahvil ister); hazinenin borç geri alımı 30 yıllık arzını azaltır. "
           "Ek açıklama: vadeye kadar getiri, uzun tahvili tutmanın tüm kazancını göstermez; ona karşı işlem yapılabilecek başka bir enstrüman ve volatilite varsa <b>dışbükeylik kazancı</b> eklenir → toplam getiri 10 yıllığı aşabilir."),
    dict(id="c09-003", t="diyagram", src=S + "251 (Şekil 9-2, 9-3)", img="c09_bond_curves",
         q="Çiz: 30 yıllık ve 1 yıllık sıfır kupon tahvil fiyatını getiriye karşı. Delta-nötr bir 'tahvil gamma' pozisyonu nasıl kurulur?",
         a="\\(B(0,30)=1/(1+y)^{30}\\) belirgin dışbükey; \\(B(0,1)\\approx1-y\\) neredeyse doğrusal. Uzun tahvili borçla al (net pozisyon: getiriye göre aşağı eğimli dışbükey eğri, borçla finanse edilmiş <b>getiri üzerine ATM put</b>'a benzer), "
           "birinci derece getiri maruziyetini kısa tahvili açığa satarak hedge et. Varsayım: iki getiri tam korele (tek faktör)."),
    dict(id="c09-004", t="formul", src=S + "253–254 (denklem 6–11)",
         q="Tek faktör \\(r_t\\) ile tahvil delta hedge oranını yaz ve küçük \\(\\Delta r\\)'ye tepkiyi göster.",
         a="\\(B(t,T_s)=S(r_t,t,T_s)\\) (neredeyse doğrusal), \\(B(t,T)=B(r_t,t,T)\\). \\(h_t=B_r/S_r\\). "
           "\\(\\Delta[B-h_tS]=B_r\\Delta r-\\frac{B_r}{S_r}S_r\\Delta r+R=R\\): kalan, esasen \\(B_{rr}\\) ve \\(r_t\\) volatilitesine bağlı. \\(S_r\\) sabit, \\(h_t\\) ise \\(B_r\\) değiştikçe değişir."),
    dict(id="c09-005", t="atom", src=S + "255",
         q="Delta-hedge'li uzun tahvil pozisyonunun sonucu nedir? Getiri eğrisine etkisi?",
         a="r salındıkça hedge ayarı 'yüksekten sat, düşükten al' yaptırır → uzun tahvil sahibi <b>gamma kârı</b> eder; volatilite arttıkça kazanç artar. "
           "→ Diğer her şey sabitken volatilite arttıkça uzun tahvil daha değerli; daha çok kişi bu işlemi kurar, fiyatı yükselir, <b>dışbükey enstrümanın getirisi düşer</b>. Volatilite eğrinin şeklini değiştirir."),
    dict(id="c09-006", t="formul", src=S + "255–256 (denklem 13–23)",
         q="Örnek: eğri %5'te düz. 30 yıllık sıfır kupon ve 1 yıllık (≈ 1 − r) tahvil. Delta, hedge, r %6'ya çıkınca değer değişimi ve yeniden dengeleme kârı?",
         a="\\(B(0,30)=1/1.05^{30}=0.23\\); delta \\(=-30/1.05^{31}=-6.61\\). 0.23 borçlan, tahvili al, 6.61 adet kısa tahvil aç sat. "
           "r %6: \\([1/1.06^{30}-1/1.05^{30}]-6.61[(1-.06)-(1-.05)]\\approx0.009\\). Yeni delta −4.9 → 1.7 adedi 0.94'ten kapat: \\(1.7(0.95-0.94)=\\$0.017\\). r %5'e dönünce döngü tekrarlar."),
    dict(id="c09-007", t="atom", src=S + "256",
         q="Uzun tahvil volatilite pozisyonunun maliyetleri (ve diğer kazançları) nelerdir?",
         a="(1) <b>Fonlama:</b> B(t,T) için \\(r_t\\) faiz gideri. (2) Zaman geçtikçe fiyat fonksiyonu daha az dışbükey → aynı volatiliteden daha az kazanç. "
           "(3) Faizler düşmese de zaman geçtikçe tahvil değeri kendiliğinden artar (birikmiş getiri, eğride 'roll-down')."),
    dict(id="c09-008", t="formul", src=S + "256–258 (denklem 24–33)",
         q="Tahvil PDE'sini gamma kazançları ve maliyetlerden türet. Opsiyon PDE'sinden hangi terim farklı ve neden?",
         a="Gamma: \\(\\tfrac12B_{rr}\\sigma^2r^2\\Delta\\); faiz: \\(-rB\\Delta\\); zaman: \\(B_t\\Delta\\); ve \\(\\mu(r_t,t)B_r\\Delta\\) (Vasicek 1977):"
           "\\[\\tfrac12B_{rr}\\sigma^2r_t^2+\\mu(r_t,t)B_r-r_tB+B_t=0,\\qquad B(T,T)=1\\]"
           "Fark: risk \\(r_t\\) bir <b>varlık değil</b>; hedge r'nin kendisi değil, r'den dolaylı etkilenen bir varlık. \\(\\mu\\) risk-nötr beklenen değişim (Bölüm 11)."),
    dict(id="c09-009", t="formul", src=S + "258 (denklem 34–35)",
         q="Tahvil PDE'sinin çözümü hangi koşullu beklentidir? Call için karşılığı? Bu iki opsiyon bakışını nasıl uzlaştırır?",
         a="\\[B(t,T)=E^{\\tilde P}_t\\left[e^{-\\int_t^Tr_udu}\\right],\\qquad C(S_t,t)=E^{\\tilde P}_t\\left[e^{-r(T-t)}C(S_T,T)\\right]\\]"
           "\\(\\tilde P\\) uygun olasılık (r Markov olmalı). Yön bakışı: (35) uygun olasılık altında vadedeki beklenen kazanç. Volatilite bakışı: bu beklenti, gamma kazancı = maliyet arbitraj ilişkisinden çıkan PDE'yi çözer → <b>iki yorum eşdeğer</b>. BS'de r sabit, tahvilde stokastik."),
    dict(id="c09-010", t="atom", src=S + "259–260",
         q="BS PDE ile tahvil PDE'si arasındaki üç önemli fark nedir?",
         a="(1) Opsiyonda tek risk bir <b>varlık fiyatı</b> \\(S_t\\); tahvilde risk \\(r_t\\), bir varlık değil. (2) Bu yüzden tahvil PDE'sinde şeffaf olmayan \\(\\mu(r_t,t)\\) terimi var (faiz riskinin etkisi çıkarıldıktan sonra spot oranın beklenen değişimi). "
           "(3) \\(\\mu\\) başka parametrelere bağlı olabilir → kapalı form tahvil fiyatı sürecin <b>tüm</b> parametrelerine bağlı; BS ise sadece volatiliteye."),
    dict(id="c09-011", t="formul", src=S + "260 (denklem 45–48)",
         q="Durum 1: \\(r_t\\) sabit. Tahvil PDE'si neye indirgenir, çözüm nedir?",
         a="\\(\\sigma=\\mu=0\\) → adi diferansiyel denklem \\(-rB+B_t=0\\), \\(B(T,T)=1\\) → \\(B(t,T)=e^{-r(T-t)}\\)."),
    dict(id="c09-012", t="formul", src=S + "260–261 (denklem 49–53)",
         q="Vasicek modelinin risk-ayarlı dinamiğini ve kapalı form tahvil fiyatını yaz.",
         a="\\(dr_t=\\alpha(\\kappa-r_t)dt+\\sigma dW_t\\) (ortalamaya dönüş, <b>sabit mutlak</b> volatilite). PDE: \\(B_r\\alpha(\\kappa-r)+B_t+\\tfrac12B_{rr}\\sigma^2-rB=0\\)."
           "\\[B(t,T)=A(t,T)e^{-C(t,T)r_t},\\quad C=\\frac{1-e^{-\\alpha(T-t)}}{\\alpha}\\]"
           "\\(A=\\exp\\left[\\frac{(C-(T-t))(\\alpha^2\\kappa-\\frac12\\sigma^2)}{\\alpha^2}-\\frac{\\sigma^2C^2}{4\\alpha}\\right]\\). Dinamik risk-nötr olasılık altında; gerçek dünyadakinden çok farklı olabilir."),
    dict(id="c09-013", t="formul", src=S + "261 (denklem 54–58)",
         q="CIR modelinin dinamiğini ve tahvil fiyat formunu yaz. Vasicek'ten farkı?",
         a="\\(dr_t=\\alpha(\\kappa-r_t)dt+\\sigma\\sqrt{r_t}dW_t\\) (<b>karekök</b> volatilite). \\(B=A(t,T)e^{-C(t,T)r_t}\\), \\(\\gamma=\\sqrt{\\alpha^2+2\\sigma^2}\\),"
           "\\(C=\\frac{2(e^{\\gamma(T-t)}-1)}{(\\alpha+\\gamma)(e^{\\gamma(T-t)}-1)+2\\gamma}\\), \\(A=\\left(\\frac{2\\gamma e^{(\\alpha+\\gamma)(T-t)/2}}{(\\alpha+\\gamma)(e^{\\gamma(T-t)}-1)+2\\gamma}\\right)^{2\\alpha\\kappa/\\sigma^2}\\). Volatilite σ tahvil getirilerindeki risk primlerini belirler."),
    dict(id="c09-014", t="atom", src=S + "261–262",
         q="Genelleme: dışbükeylik ticareti ne zaman mümkündür? Long gamma/short gamma nedir? Hangi durumda kazanç garanti değil?",
         a="Aynı risk faktörüne bağlı, farklı dışbükeylikte iki enstrüman varsa delta-hedge stratejisi kurulabilir; yapmaya değer mi, volatilitenin işlem maliyeti ve spread'e göre büyüklüğüne bağlı. "
           "Dışbükeyi al, doğrusalı uygun oranda aç sat → <b>long volatility / long gamma</b>; tersi short. Eğri eğimi ikinci bir faktörle değişirse dışbükeylik kazancı garanti değil."),
    # ---------- sources of convexity ----------
    dict(id="c09-015", t="atom", src=S + "262",
         q="Mark-to-market dışbükeylik kaynağı nasıl olur? Hangi korelasyonda futures forward'dan ucuz?",
         a="Futures günlük kâr/zararı gecelik faizle yatırılır/borçlanılır. \\(\\Delta f_t\\) ile \\(\\Delta r_t\\) korelesiz ise fark yok. Dayanak faize bağlıysa korele: pozitif korelasyonda kazançlar yüksek faizle yatırılır → futures <b>pahalı</b>; "
           "dayanak r ile <b>negatif</b> koreleyse futures forward'dan <b>ucuz</b>; korelasyon sıfırsa eşit. Forward'da günlük MtM yok."),
    dict(id="c09-016", t="atom", src=S + "263",
         q="Eurodollar futures neden forward'dan biraz ucuzdur ve futures faizi neden forward faizinden biraz yüksektir?",
         a="\\(V_t=100(1-f_t)\\); gecelik faiz \\(r_t\\) normalde futures faizi \\(f_t\\) ile pozitif korele → fiyat \\(V_t\\) r ile <b>negatif</b> korele → futures biraz ucuz → futures faizi biraz <b>yüksek</b>. MtM, futures ve forward oranlarının farklı olmasının bir nedeni."),
    dict(id="c09-017", t="atom", src=S + "263",
         q="'Tasarımdan gelen dışbükeylik' örnekleri nelerdir? Strips mi kuponlu tahvil mi daha dışbükey?",
         a="Opsiyonlar; uzun vadeli tahviller: \\(B=100/(1+y)^T\\), kuponlu \\(P=\\sum\\frac{100c}{(1+y)^i}+\\frac{100}{(1+y)^T}\\). Aynı vadede risksiz sıfır kuponlu tahvil (strips) kuponlu tahvilden <b>daha dışbükey</b>."),
    dict(id="c09-018", t="diyagram", src=S + "263–264 (denklem 64–68, Şekil 9-5)", img="c09_swap_concave",
         q="Düz eğri ve paralel kayma varsayımıyla sabit ödeyici swapın değerini forward orana göre yaz. Dışbükey mi içbükey mi, neden?",
         a="\\[V_{t_0}=(F_{t_0}-s)\\frac{(1+F_{t_0})^T-1}{F_{t_0}(1+F_{t_0})^T}\\]"
           "İkinci türev \\(F\\gt0\\) için negatif → <b>içbükey</b>. Payer swap 30 yıllık tahvil <b>ihraç etmeye</b> benzer; receiver swap dışbükey, uzun kuponlu tahvile benzer.",
         ex="Genel formülde Libor yerine forward koymak hassas bir işlem; Libor'un i'de belirlenip i+1'de ödenmesi gibi koşullara bağlı (dipnot 12)."),
    dict(id="c09-019", t="kullanim", src=S + "265–266",
         q="CBOT'un 5 ve 10 yıllık swap futures'ı ikinci denemede neden 'dışbükey' tasarlandı? Genel ders?",
         a="İlk (1990'lar) kontrat doğrusaldı ve 3–5 yıllık vadelerdeydi (iş 5–10 yılda). Swap pozisyonları dışbükey bazda MtM edilir; hedge aracının dışbükeyliği hedge edilen riskinkinden farklıysa volatilite değiştikçe hedge bozulur. "
           "Volatilite artınca daha dışbükey enstrüman daha fazla gamma kazancı sağlar ve fiyatı etkilenir. Ayrıca borsa: düşük idari maliyet, karşı taraf riski yok."),
    dict(id="c09-020", t="formul", src=S + "266–267 (denklem 73–75, Şekil 9-6)",
         q="Üç FRA türünü yaz: doğal in-arrears ödeme, piyasada işlem gören ve Libor-in-arrears FRA. Hangi oranlar neden farklı?",
         a="(1) \\(t_i\\)'de belirlenir, \\(t_i+\\delta\\)'da ödenir: \\([L-F]N\\delta\\). (2) Piyasa FRA'sı \\(t_i\\)'de: \\(\\frac{[L-F]\\delta}{1+L\\delta}N\\) (Şekil 9-6: Libor'a göre doğrusal değil). "
           "(3) <b>Libor-in-arrears:</b> \\(t_i\\)'de belirlenen Libor \\(t_i\\)'de ödenir: \\([L-f]\\delta N\\). \\(f\\neq F\\) çünkü kontratların dışbükeylikleri farklı → piyasa <b>convexity adjustment</b> ile yaklaşık hesaplar."),
    dict(id="c09-021", t="atom", src=S + "267",
         q="İpotek kredilerindeki erken ödeme opsiyonu neden negatif dışbükeylik yaratır?",
         a="Kredi alan, kalan bakiyeyi küçük bir maliyetle istediği zaman ödeyebilir → ipotek faizi \\(R_t\\) üzerine yazılmış <b>Amerikan tipi put</b>: \\(R_t\\) bir eşiğin altına düşerse yeni faizden refinanse eder. "
           "Kredi veren (ve MBS sahibi) bu opsiyonu satmış durumda → <b>negatif dışbükeylik</b>. Bir sabit akışın başka bir sabit akışla değişimi olduğu için faiz swapları hedge'de kritik (Bölüm 21)."),
    # ---------- quantos ----------
    dict(id="c09-022", t="diyagram", src=S + "267–268 (Şekil 9-7)", img="c09_quanto",
         q="Standart currency swap'tan <b>quanto (differential) swap</b>'a nasıl geçilir?",
         a="İki değişken Libor (USD ve EUR) aynı kalır ama <b>tüm ödemeler tek para biriminde</b> (USD) yapılır: EUR Libor USD anaparaya uygulanır. Anaparalar aynı para biriminde olduğu için değişime gerek yok, sadece net faiz akışları."),
    dict(id="c09-023", t="formul", src=S + "268",
         q="Quanto swap örneği: notional $30mn, 6 aylık USD Libor %1.64, JPY Libor %0.185. 6 ay sonra USD Libor alan/JPY Libor ödeyen ne alır?",
         a="\\(30m(0.0164)\\tfrac12-30m(0.00185)\\tfrac12-30m\\tfrac12c\\); c fiyatlamayla belirlenen sabit spread. JPY faizi USD cinsi anaparaya uygulanıyor."),
    dict(id="c09-024", t="kullanim", src=S + "268–269",
         q="Quanto swaplara neden ilgi duyulur? Riskleri nelerdir? İngiliz şirketleri örneği?",
         a="İki para biriminin kısa vadeli faizleri çok farklıyken, spread eklense bile 'JPY Libor + c' (USD olarak ödenen) USD Libor'dan çok düşük olabilir → fonlama maliyetini düşürme. Kur riski olmadan yabancı bir getiri eğrisine maruz kalma. "
           "İngiliz şirketleri: İsviçre Libor + spread öde, sterlin olarak. Risk: faiz farkı riski (eğrilerin biraz yakınsaması bile işlemi ekonomik olmaktan çıkarır) ve olası kur riski; quanto risksiz değil."),
    dict(id="c09-025", t="kullanim", src=S + "269–270 (denklem 78)",
         q="Hisse quanto forward: kur riskini istemeyen USD yatırımcısı Avrupa hissesine nasıl maruz kalır? Uzlaşma formülü?",
         a="Bugünkü EUR/USD kuru \\(e_t\\) ile sabitlenmiş forward: \\(V_T=e_tS^*_T-F_t\\) (USD). Hisse yükselirse pozitif. \\(F_t\\) uygun bir fiyatlama stratejisiyle bulunur. "
           "Aynı fikir: Japon endeksinin kazanç/kayıplarını yatırımcının kendi para biriminde ödeyen kontrat."),
    dict(id="c09-026", t="formul", src=S + "270–271 (denklem 79–85)",
         q="Üç durumlu tek dönem modelde quanto forward fiyatı nasıl bulunur?",
         a="Dört enstrüman: yabancı hisse, yurtiçi mevduat, yabancı mevduat, FX forward (\\(f_t=e_t\\frac{1+r\\Delta}{1+r^*\\Delta}\\)). İlk üçüyle her durumda \\(e_tS^*_{t+\\Delta}\\)'yi veren portföy:"
           "\\(\\lambda_1S^{*i}e^i+\\lambda_2(1+r\\Delta)+\\lambda_3e^i(1+r^*\\Delta)=S^{*i}e_t\\) (i = 1,2,3). Maliyet \\(\\lambda_1S^*_te_t+\\lambda_2+\\lambda_3e_t\\), vadeye taşı: \\(F_t=[\\cdot](1+r\\Delta)\\)."),
    dict(id="c09-027", t="formul", src=S + "271 (denklem 86–93)",
         q="Sayısal örnek: S* = 100 → 115/100/90; e = 0.98 → 1.05/0.98/0.90; r = %5, r* = %3, Δ = 1. Ağırlıklar ve quanto forward?",
         a="\\(\\lambda_1\\approx0.78\\), \\(\\lambda_2\\approx60.67\\), \\(\\lambda_3\\approx-41.53\\): 42 birim yabancı para borçlan, 61 birim yurtiçi para borç ver, 0.78 hisse al. "
           "Maliyet ≈ 96.41, \\(F_t=1.05\\times96.41=101.23\\) (kitap). Kur ve hisse <b>pozitif korele</b> → quanto standart forward'dan daha az değerli.",
         ex="Kitap λ₁'i 0.78'e yuvarlıyor; tam değer 0.7778 ile maliyet ≈ 96.19 ve F ≈ 101.00 çıkar."),
    dict(id="c09-028", t="atom", src=S + "271–272",
         q="Quanto değeri neye bağlıdır ve dışbükeylik nereden gelir?",
         a="Kur ile yabancı varlık arasındaki <b>korelasyona</b>: sıfırsa quanto = standart forward; pozitifse daha az, negatifse daha çok değerli. Durum sayısı artıp zaman sürekli olunca portföy yeniden dengelenmeli; "
           "korelasyonun işaretine göre pozitif/negatif ticaret kazançları oluşur → fiyat varyans ve <b>kovaryanslara</b> bağlı (ikinci derece duyarlılıklar)."),
    dict(id="c09-029", t="atom", src=S + "272",
         q="Quanto almanın pratik sakıncaları nelerdir?",
         a="(1) Peşin ödeme olabilir; risk primleri, alış-satış farkları, işlem maliyetleri yüksek olabilir → döviz forward'larıyla yaklaşık hedge daha ucuz çıkabilir. "
           "(2) Vade var: erken kapatma ek maliyet; varlık vadeden sonra tutulursa quanto özelliği biter. (3) <b>Korelasyon istikrarsız olabilir</b> → korelasyon değişimine maruziyet, MtM'i ciddi etkiler."),
    dict(id="c09-030", t="atom", src=S + "272",
         q="Bölüm 9'un genel sonucu nedir? Çok faktörlü modellerin dersi?",
         a="Fiyat fonksiyonları doğrusal değilse, periyodik ayarlanan doğrusal varlıklarla replikasyon hedge sırasında pozitif/negatif nakit akışları üretir; volatilite ve korelasyonlar önemliyse bu kazançlar işlem maliyetini aşar ve doğrusal olmama işlem görebilir. "
           "Örnekler: tahvil dışbükeyliği ve quanto. Birden fazla faktörde volatilitelerle birlikte <b>kovaryanslar</b> da önemli."),
    dict(id="c09-031", t="kullanim", src=S + "275 (Vaka)",
         q="Vaka: JP Morgan/Goldman Libor-in-arrears swaplarında nasıl 8–10 bp ekstra değer çıkardı? Hangi koşullarda işe yarar?",
         a="Libor-in-arrears <b>alıp</b>, dönem başında belirlenen Libor <b>ödeyerek</b>, naif (dışbükeyliği yok sayan) modellerle fiyatlayan karşı taraflara karşı; eğrinin şeklinden bağımsız. "
           "Değer uzun vadeli (5–10 yıl) ve <b>12 aylık Libor</b> bazlı swaplarda anlamlı. Değer, alınan Libor-in-arrears'a karşı <b>cap satarak</b> + swap'ı delta hedge ederek yakalanır → cap volatilitesine bağlı (yen gibi düşük volatilitede çalışmaz). "
           "Herkes fiyatları düzeltince fırsat kapandı."),
    dict(id="c09-032", t="zorlayici", src=S + "249–272",
         q="Bölüm 9'u tek cümleye indir.",
         a="<b>Aynı riske bağlı farklı dışbükeylikteki her enstrüman çifti (uzun/kısa tahvil, receiver swap/ED futures, quanto/kur) bir 'opsiyon' gibidir: delta-hedge salınımları nakde çevirir, bu yüzden volatilite (ve korelasyon) fiyata girer — vadeye kadar getiri bile bunu saklar.</b>"),
    dict(id="c09-033", t="varyasyon", src=S + "255–256",
         q="Varyasyon: Uzun tahvili <b>açığa satıp</b> kısa tahvili alarak delta-nötr olursan volatilite artışında ne olur? Bu kimin doğal pozisyonuna benzer?",
         a="Short gamma: r salındıkça 'düşükten sat, yüksekten al' yapmak zorunda kalırsın → volatilite arttıkça kaybedersin; karşılığında taşıma/roll-down avantajı. "
           "Sabit faizli swap'ta sabit ödeyen (payer) ve MBS sahibi (erken ödeme opsiyonu satmış) benzer negatif dışbükeyliğe sahiptir."),
    dict(id="c09-034", t="uygulama", src=S + "273 (Alıştırma 1)",
         q="Alıştırma: 30 yıllık %6 kuponlu par tahvil (getiri y) ve 1 yıllık Libor futures \\(V=100(1-f)\\); eğri düz → y = f. y₀ = %7'de sıfır maliyetli delta-nötr portföy kur; getiri 9, 7, 9, 7, 9, 7 salınırsa dışbükeylik kazancını hesapla.",
         a="Tahvil fiyatını y'ye göre yaz, türevini al (DV01), futures'ın DV01'i sabit (100 × 1 yıl × 0.0001 başına). Kontrat sayısı = tahvil DV01 / futures DV01. Her turda yeniden hesapla ve 'yüksekten sat/düşükten al' kazançlarını topla. "
           "Diğer maliyetler: fonlama, zaman (roll-down), işlem maliyeti, MtM'in faize etkisi."),
    dict(id="c09-035", t="uygulama", src=S + "250–256",
         q="Haftalık uygulama: TL getiri eğrisinde uzun vadeli bir DİBS ile kısa vadeli bir bonoyu (ya da TLREF vadelisini) seç. Uzun tahvilin dışbükeylik katkısını \\(\\tfrac12\\cdot\\text{convexity}\\cdot(\\sigma_y\\Delta y)^2\\) mantığıyla kabaca hesapla. Eğrinin uzun ucundaki getiri bundan nasıl etkilenebilir?",
         a="Açık uçlu. Uzun tahvilin konveksitesini hesapla, getiri volatilitesini (bp/gün) tarihsel veriyle tahmin et; yıllık 'konveksite getirisi' ≈ ½ · C · σ_y². Volatilite yüksekse uzun ucun getirisi bu kadar düşük olabilir (Neftci'nin bulmacası).",
         ex="Formül kitabın gamma kazancı ifadesinin (½B_rr σ²r²) getiri cinsinden sezgisel uyarlamasıdır."),
]
