CHAPTER = {"no": 13, "title": "Sabit getiri mühendisliği: swap çerçevesi, forward Libor modeli, ölçü değişimi", "pages": "373–414"}

T5 = [(0, "$t_0$"), (1, "$t_1$"), (2, "$t_2$"), (3, "$t_3$"), (4, "$t_4$")]

DIAGRAMS = {
    "c13_fwdswap": {"title": "3 dönemlik forward ödeyici swap (t0'da imza, t1'de başlar)", "dates": T5, "flows": [
        (2, +0.5, r"$L_{t_1}\delta N$", True), (2, -0.45, r"$-s_{t_0}\delta N$", False, 0.2),
        (3, +0.5, r"$L_{t_2}\delta N$", True), (3, -0.45, r"$-s_{t_0}\delta N$", False, 0.2),
        (4, +0.5, r"$L_{t_3}\delta N$", True), (4, -0.45, r"$-s_{t_0}\delta N$", False, 0.2)],
        "note": "reset: t1,t2,t3 · settlement: t2,t3,t4"},
    "c13_equiv": ("eq", [
        {"title": "FRA şeridi: Libor al, farklı F'ler öde (t0 değeri 0)", "dates": T5, "flows": [
            (2, +0.5, r"$L_{t_1}$", True), (2, -0.45, r"$-F_1$", False, 0.2), (3, +0.5, r"$L_{t_2}$", True), (3, -0.45, r"$-F_2$", False, 0.2),
            (4, +0.5, r"$L_{t_3}$", True), (4, -0.45, r"$-F_3$", False, 0.2)]},
        {"title": "Swap'ı tersle: sabit s al, Libor öde (t0 değeri 0)", "dates": T5, "flows": [
            (2, +0.45, r"$+s$", False, 0.2), (2, -0.5, r"$-L_{t_1}$", True), (3, +0.45, r"$+s$", False, 0.2), (3, -0.5, r"$-L_{t_2}$", True),
            (4, +0.45, r"$+s$", False, 0.2), (4, -0.5, r"$-L_{t_3}$", True)]},
        {"title": "Sonuç: iki BİLİNEN akış takası → PV eşit", "dates": T5, "flows": [
            (2, +0.45, r"$s-F_1$"), (3, +0.45, r"$s-F_2$"), (4, -0.45, r"$s-F_3$")]},
    ], ["+", "="]),
    "c13_synth": ("eq", [
        {"title": "t1 vadeli iskonto bonosu al", "dates": T5, "flows": [(0, -0.5, r"$-B(t_0,t_1)$"), (1, +0.6, "+1")]},
        {"title": "t4 vadeli, s kuponlu tahvili açığa sat (değeri = B(t0,t1))", "dates": T5, "flows": [
            (0, +0.5, r"$+B(t_0,t_1)$"), (2, -0.35, r"$-\delta s$"), (3, -0.35, r"$-\delta s$"), (4, -0.75, r"$-(1+\delta s)$")]},
        {"title": "= Sabit ödeyici forward swap (t1'deki 1$ Libor'la çevrilir → değişken bacak)", "dates": T5, "flows": [
            (1, +0.6, "+1"), (2, -0.35, r"$-\delta s$"), (3, -0.35, r"$-\delta s$"), (4, -0.75, r"$-(1+\delta s)$")]},
    ], ["+", "="]),
    "c13_inarrears": ("eq", [
        {"title": "Vanilya: Libor t_i'de belirlenir, t_{i+1}'de ödenir", "dates": T5, "flows": [
            (2, +0.5, r"$L_{t_1}$", True), (3, +0.5, r"$L_{t_2}$", True), (4, +0.5, r"$L_{t_3}$", True)]},
        {"title": "In-arrears: t_{i+1}'de az önce gözlenen L_{t_{i+1}} ödenir", "dates": T5, "flows": [
            (2, +0.5, r"$L_{t_2}$", True), (3, +0.5, r"$L_{t_3}$", True), (4, +0.5, r"$L_{t_4}$", True)]},
    ], ["vs"]),
}

S = "s. "
CARDS = [
    dict(id="c13-001", t="atom", src=S + "373",
         q="Sabit getiri modellemesinin tarihsel seyri: kısa oran → HJM → BGM. Bugün piyasa standardı hangisi?",
         a="Uzun süre <b>kısa oran</b> modellemesi en yaygındı. 1992'de <b>HJM</b> çok faktörlü arbitrajsız vade yapısını mümkün kıldı ama piyasa kısa orana devam etti. "
           "Bugün <b>Forward Libor / Brace-Gatarek-Musiela (BGM)</b> modeli fiyatlama ve risk yönetiminde piyasa standardı oluyor."),
    dict(id="c13-002", t="atom", src=S + "373",
         q="Swap mühendisliğinin (Bölüm 5) üç temel ilkesi nedir ve bunlar swaption'lara nasıl bağlanır?",
         a="(1) Swap'lar neredeyse hep başlangıç değeri <b>sıfır</b> olacak şekilde tasarlanır. (2) Sıfırı sağlayan şey bu amaçla seçilen bir <b>spread ya da oran</b>dır. "
           "(3) Birden çok settlement → swap oranı, kısa vadeli değişken oranların bir tür <b>ortalaması</b>. Bu hem arbitraj koşulları getirir hem de ortalamanın volatilitesini <b>swaption</b>'larla işlemeye imkân verir; swaption volatilitesi alt dönem (cap/floor) volatilitelerine bağlıdır → CMS gibi karmaşık ürünler."),
    dict(id="c13-003", t="diyagram", src=S + "374 (Şekil 13-1)", img="c13_fwdswap",
         q="3 dönemlik forward sabit ödeyici swap'ın nakit akışlarını çiz. Reset ve settlement tarihleri hangileri?",
         a="Notional N, tenor δ. t0'da imzalanır, t1'de başlar (forward), \\(T=t_4\\)'te biter. Reset tarihleri \\(\\{t_1,t_2,t_3\\}\\): \\(L_{t_i}\\) belirlenir. "
           "Settlement \\(\\{t_2,t_3,t_4\\}\\): \\(\\delta NL_{t_i}\\) karşılığı \\(\\delta Ns_{t_0}\\). \\(t_1-t_0\\) δ'ya eşit olmak zorunda değil (gösterim kolaylığı için eşit alınır)."),
    dict(id="c13-004", t="atom", src=S + "375–376 (Şekil 13-2, 13-3, denklem 1–3)",
         q="Sabit getiri çerçevesinin üç bileşeni nedir?",
         a="(1) <b>Swap'lar</b>. (2) Temerrütsüz <b>iskonto bonoları</b> \\(B(t_0,T_i)\\): 'discount'lar; eğimden bağımsız \\(B(t_0,T_1)\\gt B(t_0,T_2)\\gt\\dots\\). "
           "(3) Paid-in-arrears <b>FRA</b>'lar \\(t_i\\times t_{i+1}\\): \\(t_{i+1}\\)'de net \\([L_{t_i}-F(t_0,t_i)]N\\delta\\). FRA sabit ödemeleri birbirine ve swap oranına eşit değil."),
    dict(id="c13-005", t="diyagram", src=S + "376–377 (denklem 4–8)", img="c13_equiv",
         q="Nakit akışı denkliği: FRA şeridi ile swap'tan hangi sonuç çıkar?",
         a="Piyasa aynı değişken şerit \\(\\{L_{t_i}N\\delta\\}\\) için hem \\(\\{F(t_0,t_i)N\\delta\\}\\) (FRA'lar) hem \\(\\{s_{t_0}N\\delta\\}\\) (swap) vermeye razı, ikisi de peşin ödeme olmadan ve aynı tarihlerde. "
           "Birleştirince: <b>bilinen</b> sabit \\(\\{s_{t_0}N\\delta\\}\\) ile <b>bilinen</b> değişken \\(\\{F(t_0,t_i)N\\delta\\}\\) bedelsiz takas edilir → t0 değerleri eşit; bu fiyatlamada kullanılacak bir <b>denklem</b>."),
    dict(id="c13-006", t="formul", src=S + "377–378 (denklem 9–14)",
         q="Forward swap oranını türet (genel n ödemeli).",
         a="Her iki bilinen akışı iskonto bonolarıyla değerle ve eşitle: \\([\\sum B(t_0,t_{i+1})F(t_0,t_i)]\\delta N=[\\sum B(t_0,t_{i+1})]\\delta Ns_{t_0}\\):"
           "\\[s_{t_0}=\\frac{\\sum_{i=1}^nB(t_0,t_{i+1})F(t_0,t_i)}{\\sum_{i=1}^nB(t_0,t_{i+1})}\\]"
           "Eşitlik iki şey söyler: swap'ın t0 değeri sıfır; ve tek bilinmeyen \\(s_{t_0}\\)'ı belirleyen denklem. (Temerrütsüz bonolar → karşı taraf riski göz ardı.)"),
    dict(id="c13-007", t="formul", src=S + "378–379 (denklem 15–22)",
         q="Swap oranının yorumu: neyin ağırlıklı ortalamasıdır? Ağırlıklar neye bağlı? Hangi FRA türü için geçerli?",
         a="\\[s_{t_0}=\\sum\\omega_iF(t_0,t_i),\\quad\\omega_i=\\frac{B(t_0,t_{i+1})}{\\sum_jB(t_0,t_{j+1})},\\quad\\sum\\omega_i=1\\]"
           "<b>Paid-in-arrears</b> FRA oranlarının ortalaması (Libor-in-arrears FRA için konveksite düzeltmesi gerekir). Ağırlıklar bono fiyatlarından, onlar da forward'lardan: \\(B(t_0,t_i)=1/\\prod_{j=0}^{i-1}(1+\\delta F(t_0,t_j))\\) → swap, FRA ve bono piyasaları forward'ların <b>doğrusal olmayan</b> fonksiyonlarıyla bağlı; forward'ların arbitrajsız dinamiği her şeyin anahtarı."),
    dict(id="c13-008", t="atom", src=S + "379 (dipnot 5)",
         q="Paid-in-arrears ile Libor-in-arrears arasındaki terminoloji farkı nedir?",
         a="<b>Paid-in-arrears</b>: \\(t_i\\) ödemesi bir önceki settlement'ta (\\(t_{i-1}\\)) gözlenen Libor'la belirlenir (normal). "
           "<b>Libor-in-arrears</b>: \\(t_i\\) nakit akışını belirlemek için \\(t_i\\)'nin Libor'u kullanılır (doğal olmayan; konveksite düzeltmesi)."),
    dict(id="c13-009", t="formul", src=S + "379–380 (denklem 23–31)",
         q="Örnek: FRA (yarıyıllık) 0×6 4.05–4.07, 6×12 4.15–4.17, 12×18 4.32–4.34, 18×24 4.50–4.54; strip 12a 96.00–96.02, 18a 93.96–93.99, 24a 91.88–91.92. Veri arbitrajsız mı? 6–24 ay forward swap bid/ask?",
         a="Kontrol: \\(B(0,2)^{ask}=\\frac{100}{(1+.5(.0405))(1+.5(.0415))}=96.02\\) ✓ (diğerleri de tutar). "
           "Ağırlıklar (ask bono fiyatlarıyla): \\(96.02/281.93=.341\\), \\(.333\\), \\(.326\\) (yaklaşık eşit). "
           "\\(s^{ask}=.341(4.17)+.333(4.34)+.326(4.54)=\\)<b>4.34</b>; \\(s^{bid}=.341(4.15)+.333(4.32)+.326(4.50)=\\)<b>4.32</b>.",
         ex="Dikkat: bononun <b>ask</b> fiyatı FRA'nın <b>bid</b> oranlarından çıkıyor (düşük oran → yüksek fiyat)."),
    dict(id="c13-010", t="atom", src=S + "379 (dipnot 6)",
         q="Gerçek piyasada \\(B(t_0,t_i)\\)'nin en yakın karşılığı nedir ve neden doğrudan kullanılamaz?",
         a="ABD'de <b>Treasury strip</b>'ler (mevcut hazine tahvillerinden ayrılmış nakit akışları). Sayıları az değil ama <b>likit değiller</b> ve teknik nedenlerle kotasyonları \\(B(t_0,t_i)\\) yerine kullanılamaz. Swap ve FRA piyasaları ise likit."),
    dict(id="c13-011", t="diyagram", src=S + "381–382 (denklem 32–42)", img="c13_synth",
         q="\\(1+\\delta F=B(t_i)/B(t_{i+1})\\)'i swap formülüne koyarak forward swap için alternatif bir sentetik türet.",
         a="Teleskopik toplam: \\[s_{t_0}=\\frac{B(t_0,t_1)-B(t_0,t_4)}{\\delta\\sum_{i=1}^3B(t_0,t_{i+1})}\\]"
           "→ \\(B(t_0,t_1)-[s\\delta B(t_0,t_2)+s\\delta B(t_0,t_3)+B(t_0,t_4)(1+\\delta s)]=0\\). "
           "<b>Sabit ödeyici forward swap = {t1 iskonto bonosu al, t4 vadeli s kuponlu tahvili (forward) sat}</b>; (41) iki fiyatın eşit olduğunu söyler → t0'da net nakit yok, t1'de +1, sonra kuponlar ve anapara çıkışı. Değişken akışları replike etmeye gerek yok: t1'deki 1\\$ gelecekte o günün Libor'uyla yenilenen mevduatlardır."),
    dict(id="c13-012", t="formul", src=S + "382–383 (denklem 43–48)",
         q="Swap'ı Δ süre sonra mark-to-market et (sabit ödeyici gözünden). Neden swap defteri yönetimi forward dinamiklerine doğrusal olmayan biçimde bağlı?",
         a="Yeni swap oranı \\(s_{t_0+\\Delta}\\) aynı değişken şeride karşı. Değer:"
           "\\[[s_{t_0+\\Delta}-s_{t_0}]N\\delta\\sum_iB(t_0+\\Delta,t_{i+1})\\]"
           "FRA cinsinden: \\((N\\delta\\sum\\omega_{it_0}F(t_0,t_i)-N\\delta\\sum\\omega_{i,t_0+\\Delta}F(t_0+\\Delta,t_i))\\sum B(t_0+\\Delta,t_{i+1})\\) (sabit alıcı). Ağırlıklar da zamanla değişiyor → doğrusal olmayan bağımlılık."),
    # ---------- term structure ----------
    dict(id="c13-013", t="atom", src=S + "383–384 (denklem 49–52)",
         q="Swap, FRA ve bono piyasalarından ikisi verilirse üçüncüsü nasıl bulunur? 'Curve algorithm' nedir?",
         a="Spot swap oranları \\(s^n_{t_0}\\) (n = 1…30 yıl) ve \\(B_i/B_{i+1}=1+\\delta F_i\\) ile δ = 1 için n denklem n forward → tüm forward'lar. "
           "Sonra \\(B(t_0,t_{i+1})=1/\\prod_{j=0}^i(1+\\delta F(t_0,t_j))\\) → FRA'ları ve bonoları swap piyasasından fiyatlamak = <b>curve algorithm</b>. Ters yönde: forward'lardan bonolar, sonra swap formülüyle <b>swap eğrisi</b>.",
         ex="δ = ¼ ya da ½ ise yıllık swap kotalarından daha fazla forward bilinmeyeni var → interpolasyon/modelleme gerekir. Swap'lar 2 yıldan itibaren işlem görür (1 yıllık swap önemsiz bir FRA)."),
    dict(id="c13-014", t="atom", src=S + "384",
         q="Swap/FRA/bono arasında gidip gelmenin üç gerçek dünya komplikasyonu nedir?",
         a="(1) Swap'lar yıllık, FRA/Eurodollar 3–6 aylık tenor → swap oranlarını yıl içine <b>interpolasyon</b>. "
           "(2) Piyasada işlem gören FRA'lar Libor gözlendiğinde settle olur (paid-in-arrears değil) ama formüllerle tutarlıdır; <b>futures</b> (Eurocurrency) daha şeffaf ve likit ama <b>konveksite düzeltmesi</b> gerekir. "
           "(3) Likidite vadeye bağlı: FRA kısa uçta, swap uzun uçta likit → 5 yıl üstü FRA'dan swap'a, çok kısa vadede swap kotasından gidemezsin."),
    dict(id="c13-015", t="atom", src=S + "385",
         q="Libor eğrisinden kurulan eğri neden 'swap eğrisi'dir, hazine eğrisi değil?",
         a="Libor fiili olarak <b>AA</b> kredilere uygulanır (BBA panel bankaları AA/AA−). Akademik konvansiyon Libor'u temerrütsüz sayar ama bu prosedür <b>swap eğrisi</b>ni verir; hazine/devlet eğrisinin üstündedir, fark = <b>swap spread</b> eğrisi.",
         ex="Kitap: 2007–2008 kredi krizinde Libor istikrarsızdı, bazen A ya da daha düşük ratingli gibi davrandı."),
    # ---------- term structure dynamics ----------
    dict(id="c13-016", t="atom", src=S + "385",
         q="Forward Libor Modeli'nin temel fikri nedir? Neden zor görünür?",
         a="Her forward oranın dinamiğini uygun seçilmiş bir <b>forward ölçü</b> altında <b>martingale</b>'e çevirmek; bağlantılar sayesinde diğer sabit getiri enstrümanlarının dinamikleri buradan üretilir. "
           "Zorluk: enstrümana göre <b>farklı</b> forward oranların dinamikleri <b>aynı</b> ölçü altında yazılmalı → özyinelemeli Girsanov tipi ölçü değişimleri gerekir. Kesikli çerçeve bunu sezgisel kılar."),
    dict(id="c13-017", t="formul", src=S + "385–387 (denklem 53–61)",
         q="Kesikli çerçevedeki dört basit menkul ve payoff matrisi D (t2'de 4 durum) nedir?",
         a="(1) \\(B(t_0,t_2)\\), (2) \\(B(t_0,t_3)\\), (3) in-arrears ödeyen birikim hesabı \\(R_{t_2}=(1+\\delta L_{t_0})(1+\\delta L_{t_1})\\), (4) t0'da yapılan, t2'de settle olan FRA (notional 1): \\((L_{t_1}-F_{t_0})\\delta\\). "
           "\\[\\begin{bmatrix}1\\\\B(t_0,t_2)\\\\B(t_0,t_3)\\\\0\\end{bmatrix}=\\begin{bmatrix}R^{uu}&R^{ud}&R^{du}&R^{dd}\\\\1&1&1&1\\\\B^{uu}_{t_2}&\\cdots&&B^{dd}_{t_2}\\\\\\delta(F-L^u_{t_1})&\\delta(F-L^u_{t_1})&\\delta(F-L^d_{t_1})&\\delta(F-L^d_{t_1})\\end{bmatrix}Q\\]"
           "\\(Q_{ij}\\gt0\\). FRA'nın değeri başlangıçta sıfır; \\(B^{ij}_{t_2}\\) t3 vadeli bononun t2'deki (rassal) değeri."),
    dict(id="c13-018", t="formul", src=S + "387–388 (denklem 62–71)",
         q="Risk-nötr ölçü neden faiz ortamında kullanışsızdır? Türet.",
         a="\\(\\tilde p_{ij}=R^{ij}_{t_2}Q_{ij}\\); FRA satırından:"
           "\\[F_{t_0}=\\frac{E^{\\tilde P}_{t_0}[L_{t_1}/R_{t_2}]}{E^{\\tilde P}_{t_0}[1/R_{t_2}]}\\]"
           "\\(R_{t_2}\\) rassal ve \\(L_{t_1}\\)'den bağımsız değil → beklentinin dışına alınamaz: \\(F(t,t_i)\\ne E^{\\tilde P}_t[L_{t_i}]\\). Forward, \\(\\tilde P\\) altında <b>yanlı</b> tahmin; \\(E^{\\tilde P}_t[L_{t_i}]\\) aslında <b>futures</b> oranı → yanlılık = konveksite düzeltmesi. "
           "F martingale değil: \\(F_{t+\\Delta}-F_t=a(F_t,t)F_t\\Delta+\\sigma F_t\\Delta W\\); a(.) kalibre edilmeli (HJM bunu sürekli bileşik anlık forward'larla yapar, Libor piyasalarına uzak ve sayısal olarak istikrarsız)."),
    dict(id="c13-019", t="formul", src=S + "388–389 (denklem 72–77)",
         q="t2-forward ölçüsünü tanımla. T-forward ölçüsü altında genel fiyatlama denklemi nedir; hangi oran martingale?",
         a="İkinci satır \\(B(t_0,t_2)=\\sum Q_{ij}\\) → \\(\\tilde p^{t_2}_{ij}=Q_{ij}/B(t_0,t_2)\\). Üst simge şart (her forward'a ayrı ölçü)."
           "\\[C_t=B(t,T)E^{\\tilde P^T}_t[C_T]\\]"
           "\\(Z_t=C_t/B(t,T)\\) — yani \\(C_t\\)'nin <b>T-forward değeri</b> — \\(\\tilde P^T\\) altında martingale; ölçü 'T tarihli dolarlarla' çalışır."),
    dict(id="c13-020", t="formul", src=S + "389–390 (denklem 78–86)",
         q="Forward Libor Modeli'nin kritik sonucunu türet: forward oran hangi ölçü altında martingale?",
         a="FRA satırını \\(B(t_0,t_2)\\)'ye böl, \\(\\tilde p^{t_2}\\) koy: \\(F_{t_0}=\\sum L^i_{t_1}\\tilde p^{t_2}_i=E^{\\tilde P^{t_2}}_{t_0}[L_{t_1}]\\) → forward, kendi ölçüsünde <b>yansız</b>. "
           "Genel: \\(1+\\delta F(t,T)=\\frac{B(t,T)}{B(t,T+\\delta)}\\) → \\(F(t,T,T+\\delta)\\) \\(\\tilde P^{T+\\delta}\\) altında martingale, drift yok:"
           "\\[F_{t+\\Delta}-F_t=\\sigma_tF_t\\Delta W_t\\]"
           "<b>Her forward oran kendi forward ölçüsü \\(\\tilde P^{T_i+\\delta}\\) altında martingale</b>; tek gereken parametre volatilitesi. Ama [T−δ,T] forward'ı \\(\\tilde P^{T+\\delta}\\) altında martingale değil."),
    dict(id="c13-021", t="formul", src=S + "390–392 (Şekil 13-4, denklem 87–93)",
         q="İki forward oran F(t0,t1) ve F(t0,t2): her birinin kendi ölçüsündeki dinamiği ve 'yabancı' ölçüdeki Wiener artışının ortalaması?",
         a="\\(F(t_1,t_2)-F(t_0,t_2)=\\sigma_2F(t_0,t_2)\\Delta W^{t_3}_{t_1}\\), \\(F(t_2,t_2)-F(t_1,t_2)=\\sigma_2F(t_1,t_2)\\Delta W^{t_3}_{t_2}\\) (\\(\\tilde P^{t_3}\\)); \\(F(t_1,t_1)-F(t_0,t_1)=\\sigma_1F(t_0,t_1)\\Delta W^{t_2}_{t_1}\\) (\\(\\tilde P^{t_2}\\)). "
           "Ama \\(E^{\\tilde P^{t_2}}_{t_0}[\\Delta W^{t_3}_{t_1}]=\\lambda^{t_2}_{t_0}\\Delta\\ne0\\): <b>ortalama düzeltmesi</b>. Varyanslar ölçüler arasında aynı (Girsanov, kesikli zamanda yaklaşık); tek faktör → aynı dönemin artışları tam korelasyonlu, kovaryans ≈ Δ."),
    dict(id="c13-022", t="atom", src=S + "392–393",
         q="Hisse ürünleri için risk-nötr ölçü, faiz ürünleri için forward ölçü neden doğru çalışma olasılığıdır?",
         a="Hisse: \\(\\tilde P\\) lognormal modellere uyar, drift r'nin bilinen basit fonksiyonu; kısa vadede sabit kısa oran makul. "
           "Faize yazılan kontratlar: \\(\\tilde P\\) martingale ile yakalanamayan karmaşık drift'ler verir, kalibrasyonu zor. Uygun forward (ve swap) ölçüleri martingale eşitlikleri verir, sıfır olmasa bile drift'leri hesaplamayı kolaylaştırır."),
    dict(id="c13-023", t="formul", src=S + "393–394 (denklem 94–102)",
         q="Monte Carlo: F(t,t2)'yi \\(\\tilde P^{t_3}\\) altında simüle ettin. Aynı rassal sayıyı F(t,t1) için kullanabilir misin?",
         a="Hayır: \\(\\Delta W^3\\)'ler \\(\\tilde P^{t_3}\\)'te sıfır ortalamalı; \\(\\tilde P^{t_2}\\) altında \\(N(\\lambda^{t_2}_{t_0}\\Delta,\\Delta)\\). Düzeltilmiş dinamik:"
           "\\[F(t_1,t_1)=F(t_0,t_1)-\\sigma_1F(t_0,t_1)\\lambda^{t_2}_{t_0}\\Delta+\\sigma_1F(t_0,t_1)\\Delta W^{t_3}_{t_1}\\]"
           "\\(\\tilde P^{t_2}\\) beklentisi \\(F(t_0,t_1)\\) verir. λ önceden hesaplanmalı."),
    dict(id="c13-024", t="atom", src=S + "394",
         q="Ne zaman ölçü değişimine gerek yoktur, ne zaman şarttır? Örnek ver.",
         a="Nakit akışları <b>toplamsal</b> ve her akış <b>tek</b> forward'a bağlıysa (FRA, swap'ın her bacağı): her akış kendi sıfır drift'li denklemiyle değerlenir, gözlenen \\(B(t,T_i)\\)'lerle toplanır. "
           "<b>CMS swap</b>'ta her settlement birden fazla forward'a doğrusal olmayan biçimde bağlı → tüm forward'lar tek ölçü altında birlikte projekte edilmeli."),
    dict(id="c13-025", t="formul", src=S + "394–395 (Sonuç 1–3, denklem 105–108)",
         q="Ölçü değişimi tekniği için gereken üç sonucu yaz.",
         a="<b>Sonuç 1:</b> \\(1+F(t,t_i)\\delta=\\frac{B(t,t_i)}{B(t,t_{i+1})}\\): normalleştirilmiş varlık fiyatı → \\(\\tilde P^{t_{i+1}}\\) altında martingale. "
           "<b>Sonuç 2:</b> \\(\\tilde p^{t_i}_j=Q_j/B(t,t_i)\\) (dönüşüm çarpanı j'ler arasında sabit). "
           "<b>Sonuç 3:</b> \\(t_i\\) olasılıkları için \\(\\tilde P^{t_{i+1}}\\): \\(\\tilde p^{t_{i+1}}_j=\\frac{B(t_i,t_{i+1})_j}{B(t,t_{i+1})}Q_j\\) — bono \\(t_i\\)'de henüz vadeye gelmediği için çarpanlar duruma bağlı."),
    dict(id="c13-026", t="formul", src=S + "396–397 (denklem 111–126)",
         q="\\(\\Delta W^1\\)'in (\\(\\tilde P^{t_{i+1}}\\) altında sıfır ortalamalı) \\(\\tilde P^{t_{i+2}}\\) altındaki ortalamasını türet.",
         a="\\(\\sum\\Delta W^{1j}\\tilde p^{t_{i+1}}_j=0\\)'a \\(\\frac{B(t,t_{i+2})B(t_i,t_{i+2})_j}{B(t,t_{i+2})B(t_i,t_{i+2})_j}\\equiv1\\) ekle, Sonuç 3 ile olasılıkları değiştir, Sonuç 1 ile \\(\\frac{B(t_i,t_{i+1})_j}{B(t_i,t_{i+2})_j}=1+\\delta F(t_i,t_{i+1})_j\\) tanı:"
           "\\[E^{\\tilde P^{t_{i+2}}}_t[\\Delta W^1]=-\\delta E^{\\tilde P^{t_{i+2}}}_t[\\Delta W^1F(t_i,t_{i+1})]\\equiv\\lambda_th\\]"
           "Forward'lar korelasyonluysa sıfır değil → ortalama, bir <b>kovaryans</b>."),
    dict(id="c13-027", t="formul", src=S + "397–398 (denklem 127–130)",
         q="λ'yı kullanarak F(t,t_i)'nin dinamiğini \\(\\tilde P^{t_{i+2}}\\) altına nasıl taşırsın?",
         a="\\(\\sigma_iF\\lambda_th\\) ekle-çıkar: \\(\\Delta W^2=\\lambda_th+\\Delta W^1\\) (yeni ölçüde sıfır ortalama):"
           "\\[F(t+h,t_i)=F(t,t_i)-\\sigma_iF(t,t_i)\\lambda_th+\\sigma_iF(t,t_i)\\Delta W^2_{t+h}\\]"
           "Artık drift'i var, martingale değil ama arbitrajsız; iki forward aynı ölçüde → <b>aynı</b> rassal sayılar her iki SDE'de kullanılabilir (Monte Carlo için ideal)."),
    dict(id="c13-028", t="formul", src=S + "398–399 (denklem 131–134)",
         q="Tek faktörlü Forward Libor Modeli: kendi ölçüsünde ve terminal ölçü \\(\\tilde P^{t_n}\\) altında SDE'ler.",
         a="Kendi ölçüsünde: \\(dF(t,t_i)=\\sigma_iF(t,t_i)dW^{i+1}_t\\) — faiz modeli gerekmez, sadece volatilite. Terminal ölçüde özyinelemeli drift düzeltmeleri:"
           "\\[dF(t,t_i)=-\\Big[\\sigma_iF(t,t_i)\\sum_{j=i+1}^{n-1}\\frac{\\delta\\sigma_jF(t,t_j)}{1+\\delta F(t,t_j)}\\Big]dt+\\sigma_iF(t,t_i)dW^{t_n}_t\\]"
           "Sadece son oran \\(F(t,t_{n-1})\\) martingale. Düzeltmedeki her terim t'de <b>gözlenebilir</b> → gerçek drift modellemesi gerekmez.",
         ex="Kitabın (133)'ü toplamı j = i'den başlatıyor; bu (134) ile çelişir (F_{n−1}'e de drift verir). Terminal ölçüde standart toplam j = i+1'den başlar."),
    # ---------- applications ----------
    dict(id="c13-029", t="atom", src=S + "399–400 (Şekil 13-5)",
         q="CMS swap nedir? Kitaptaki IFR örneğini ve neden zor fiyatlandığını açıkla.",
         a="Sabit bacak, tek dönemlik Libor'a değil, gelecekte belirlenecek <b>çok dönemli bir swap oranına</b> karşı takas edilir (ör. 3 yıl %4 öde, her yıl başında belirlenen 2 yıllık swap oranını al). "
           "IFR (1999): Avrupa kurumsal yatırımcıları euro faizlerinin yükseleceğine oynamak için \\$4 milyar+ CMS'e bağlı not aldı; İtalya ihracı: 1. yıl %4, sonraki 19 yıl 10 yıllık CMS'in %78'i, taban kuponlu. "
           "Her bacak birden fazla forward'a doğrusal olmayan biçimde bağlı → forward'lar tek ölçüde <b>ortak</b> projekte edilmeli."),
    dict(id="c13-030", t="formul", src=S + "400–403 (denklem 135–156)",
         q="Üç FRA türünün settlement'ını yaz. Ölçü değişimiyle piyasada işlem gören FRA'nın oranının paid-in-arrears FRA ile aynı olduğunu göster.",
         a="Paid-in-arrears: \\(t_{i+1}\\)'de \\(N\\delta[F-L_{t_i}]\\). Piyasa FRA: \\(t_i\\)'de \\(\\frac{N\\delta[F-L_{t_i}]}{1+\\delta L_{t_i}}\\). Libor-in-arrears: \\(t_i\\)'de \\(N\\delta[F-L_{t_i}]\\). "
           "Piyasa FRA'sı: \\(F=\\frac{E^{\\tilde P^{t_i}}[L/(1+\\delta L)]}{E^{\\tilde P^{t_i}}[1/(1+\\delta L)]}\\). \\(\\tilde p^{t_i}_j=\\frac{B(t_0,t_{i+1})}{B(t_0,t_i)B(t_i,t_{i+1})_j}\\tilde p^{t_{i+1}}_j\\), \\(1/B(t_i,t_{i+1})_j=1+L^j\\) → rassal \\((1+L^j)\\)'ler sadeleşir:"
           "\\[F(t_0,t_i)=E^{\\tilde P^{t_{i+1}}}_{t_0}[L_{t_i}]\\]"
           "Aynı forward oran; doğru ölçüde Libor'un yansız tahmini."),
    dict(id="c13-031", t="formul", src=S + "403 (denklem 157–160)",
         q="Paid-in-arrears FRA'yı t0 < t1 < t_i iken t1'de mark-to-market et. Piyasa konvansiyonu neden doğru?",
         a="Konvansiyon: rassal \\(L_{t_i}\\) yerine t1 forward'ını koy → \\([F(t_1,t_i)-F(t_0,t_i)]N\\delta\\). Doğruluğu: doğal ölçü \\(\\tilde P^{t_{i+1}}\\) altında"
           "\\[E^{\\tilde P^{t_{i+1}}}_{t_1}[L_{t_i}-F(t_0,t_i)]N\\delta=[F(t_1,t_i)-F(t_0,t_i)]N\\delta\\]"
           "çünkü bu ölçüde \\(F(t_1,t_i)\\) \\(L_{t_i}\\)'nin yansız tahmini. (\\(t_{i+1}\\) tarihli değer; bugüne iskonto için \\(B(t_1,t_{i+1})\\) ile çarp.)"),
    dict(id="c13-032", t="formul", src=S + "403–404 (denklem 161–164)",
         q="CMS oranı nasıl fiyatlanır? Endüstri yaklaşımı ve Forward Libor + Monte Carlo yaklaşımı.",
         a="Endüstri: swaption volatilitelerini al, swap'ın <b>annuity ölçüsü</b>nde martingale olduğunu kullan, \\(cms_t=s^f_t+\\epsilon_t\\) konveksite düzeltmesini tahmin et. "
           "Forward Libor: 2 dönemlik forward CMS (t2 ve t3'te \\(x_{t_0}\\) öde, 2 dönemlik spot swap oranını al), \\(\\tilde P^{t_3}\\) altında:"
           "\\[x_{t_0}=\\frac{\\sum_j[s^j_{t_1}D^j_2+s^j_{t_2}D^j_3]}{\\sum_j[D^j_2+D^j_3]},\\quad D^j_2=\\frac{1}{(1+L^j_{t_0})(1+L^j_{t_1})},\\ D^j_3=\\frac{D^j_2}{1+L^j_{t_2}}\\]"
           "F(t0,t1), F(t0,t2) aynı ölçüde (düzeltmelerle) simüle edilir; swap oranları aynı yollardan. Volatiliteleri/başlangıç forward'larını sarsıp tekrarla → Greeks."),
    dict(id="c13-033", t="diyagram", src=S + "404–405 (Şekil 13-6)", img="c13_inarrears",
         q="Libor in-arrears swap ile vanilya swap arasındaki fark nedir?",
         a="Vanilyada \\(L_{t_i}\\) \\(t_i\\)'de belirlenir, \\(t_{i+1}\\)'de ödenir. In-arrears'ta ödeme günleri aynı ama \\(t_{i+1}\\)'deki settlement <b>az önce</b> \\(t_{i+1}\\)'de gözlenen \\(L_{t_{i+1}}\\)'i kullanır (belirleme gecikmeli). Bu küçük değişiklik fiyatlamayı ciddi değiştirir; forward Libor volatiliteleri konveksite düzeltmesiyle doğrudan fiyata girer.",
         ex="Gerçekte Libor t_i'den 2 iş günü önce belirlenir; kitap formülleri sadeleştirmek için bunu yok sayar."),
    dict(id="c13-034", t="formul", src=S + "405–407 (denklem 165–181)",
         q="In-arrears swap'ın değişken bacağını ölçü değişimiyle değerle. Konveksite düzeltmesi neden in-arrears oranını büyütür?",
         a="\\(t_2\\)'de ödenen \\(L_{t_2}\\): \\((1+\\delta L)\\) ile çarp-böl, \\(\\tilde p^{t_2}_i\\frac{B(t_2,t_3)_iB(t_0,t_2)}{B(t_0,t_3)}=\\tilde p^{t_3}_i\\) ile ölçüyü değiştir: \\(E^{t_2}[B(t_0,t_2)L_{t_2}]=B(t_0,t_3)E^{t_3}[L_{t_2}(1+\\delta L_{t_2})]\\). "
           "\\(E^{t_3}[L_{t_2}]=F\\), lognormal: \\(E^{t_3}[L^2_{t_2}]=F^2e^{\\sigma^2(t_2-t_0)}\\) →"
           "\\[\\text{Float}=\\underbrace{\\sum B(t_0,t_{i+1})F_i\\delta N}_{\\text{vanilya}}+\\underbrace{\\sum B(t_0,t_{i+1})\\delta F_i^2e^{\\sigma_i^2\\tau_i}\\delta N}_{\\text{konveksite}\\gt0}\\]"
           "Pozitif → \\(s_{t_0}\\lt\\tilde s_{t_0}\\). Volatiliteler <b>caplet</b> volatilitelerinden; değer forward'lar arası korelasyona bağlı değil; swaption volatilitelerinden farklı olabilir.",
         ex="Kitapta volatilite \\(\\sigma_{t_2}(u)\\) gibi zamana bağlı yazılı: \\(e^{\\int_{t_0}^{t_2}\\sigma_{t_2}(u)^2du}\\); sabit σ ile \\(e^{\\sigma^2\\tau}\\). (180)'in ilk konveksite teriminde F'nin karesi eksik görünüyor (dizgi)."),
    dict(id="c13-035", t="formul", src=S + "407 (denklem 183)",
         q="Tek dönemli in-arrears özel durumu: futures-forward konveksite düzeltmesi. Futures fiyatı forward fiyatından büyük mü küçük mü?",
         a="Eurodollar futures \\(t_i\\)'de \\(f_{t_0}\\)'ı \\(L_{t_i}\\) ile takas eder; forward \\(F_{t_0}\\)'ı \\(L_{t_{i-1}}\\) ile \\(t_i\\)'de takas eder → tek dönemlik in-arrears karşılaştırması. "
           "Futures oranı forward oranından konveksite düzeltmesi kadar <b>büyük</b>; dolayısıyla futures <b>fiyatı</b> (100 − oran) forward fiyatından <b>küçük</b>.",
         ex="Kitap \\(f-F=\\delta F^2e^{\\int\\sigma^2}\\) yazıyor. (174)'teki mantıkla \\(t_i\\) ölçüsüne dönünce \\(f-F=\\frac{\\delta F^2(e^{\\sigma^2\\tau}-1)}{1+\\delta F}\\) çıkar (σ → 0'da sıfır olmalı). Günlük teminat etkisi ayrıca var."),
    dict(id="c13-036", t="atom", src=S + "408",
         q="Cross-currency swap'ın temel özellikleri: anapara takası, replikasyon, kullanıcılar.",
         a="İki anapara (her para birimi için), spot kurdan. Başta takas opsiyonel (banka için şart), <b>vadede takas esastır</b>: swap farklı para birimli para piyasası mevduatları/FRN'lerle replike edilir ve bunlar vadede geri ödenir. "
           "Başlangıç takası aynı kurdan spot işlemle replike edilir. Tüm FX forward'lar aslında cross-currency swap; bankalar uzun vadeli FX forward'ları bu masada yönetir. Kur riski taşır. Eurobond ihraççıları en ucuz para biriminde ihraç edip istediği para birimine swap'lar."),
    dict(id="c13-037", t="atom", src=S + "408",
         q="Cross-currency swap'ta Libor flat'e Libor flat neden takas edilmez? Basis nasıl kote edilir?",
         a="İki neden: (1) günlük <b>arz-talep</b> dengesizlikleri (belli bir para biriminde Libor ödemeye talep fazla → pozitif spread; büyük para birimlerinde 15 bp altı). (2) <b>Kredi riski</b> farkı (ör. Filipin pesosu Libor'u öden taraf daha riskli → daha yüksek spread). "
           "Konvansiyon: currency swap spread'i (<b>basis</b>) USD Libor'a göre kote edilir."),
    dict(id="c13-038", t="atom", src=S + "409",
         q="Quanto (differential) swap nedir? Ne zaman 'ucuz' olur? FAS 133 / IAS 39 neden ilgili?",
         a="Bir taraf USD Libor öder, Euro Libor alır ama <b>her iki ödeme de aynı para biriminde</b> → saf uluslararası faiz farkı pozisyonu, kur riski yok. "
           "İki forward eğriden biri kısa uçta düşük, uzun uçta yüksekse ucuzlar. FAS 133 (ABD) ve IAS 39 (Avrupa): türevler hedge muhasebesine uymadıkça MTM edilip gelir tablosuna yansır (vanilya swap'lar görece kolay uyar)."),
    dict(id="c13-039", t="atom", src=S + "409",
         q="Basis swap nedir? En yaygın türleri ve kim hangisini kullanır?",
         a="Bir taraf USD Libor öder, başka bir para piyasası oranı alır. Banka yükümlülükleri çoğunlukla Libor bazlı, varlıklar değil. "
           "Yaygın: <b>Fed Funds–Libor</b>, <b>T-bill–Libor</b>, <b>CP–Libor</b>, <b>Prime–Libor</b>. Kredi sıkışmasından korkan: Fed Funds ya da T-bill basis swap (güvenliğe kaçışta spread açılır). Kredi kartı, oto, tüketici kredisi işindekiler: Prime–Libor."),
    dict(id="c13-040", t="formul", src=S + "411–412 (Ek 13-1, denklem 184–191)",
         q="Par getiri ile sıfır kupon getirisi farkı. Örnek: B(0,1) = 96, B(0,2) = 91, B(0,3) = 87 → iki eğriyi hesapla.",
         a="Par getiri: fiyatı tam 100 olan (kupon = getiri) tahvilin getirisi: \\(\\tilde y\\sum B(t_0,t_i)+B(t_0,T)=1\\) (100 nominal). Sıfır kupon: \\(B=100/(1+y)^{T-t}\\). "
           "Sıfır: <b>4.167%, 4.828%, 4.752%</b>. Par: <b>4.167%, 4.813%, 4.745%</b>. Genelde farklı; kuponlu tahvillerde vade nakit ortalama zamanlamasını vermez ve farklı kuponlar farklı durasyon/getiri demektir."),
    dict(id="c13-041", t="formul", src=S + "412–413 (denklem 192–193)",
         q="Kuponlu tahvil fiyatlarından sıfır kupon eğrisi (bootstrap): 2 yıllık c kuponlu tahvil ve 1 yıllık faiz \\(r_t\\) ile sentetik nasıl kurulur?",
         a="Portföy: \\(\\frac{100c}{1+r_t}\\) borç al + 2 yıllık kuponlu tahvili al → ilk kupon borcu kapatır, kalan \\((1+c)\\) adet 2 yıllık iskonto bonosu:"
           "\\[P(t,t+2)-\\frac{100c}{1+r_t}=\\frac{100(1+c)}{(1+y^2_t)^2}\\]"
           "\\(y^2_t\\) bulunur; daha uzunlar özyinelemeli. Eskimiş ama türev piyasası olmayan, gelişmekte olan piyasalarda yararlı; temerrütsüz tahvillerle."),
    dict(id="c13-042", t="zorlayici", src=S + "373–410",
         q="Bölüm 13'ü iki denklem ve tek cümleye indir.",
         a="\\(s_{t_0}=\\sum\\omega_iF(t_0,t_i)\\), \\(\\omega_i\\propto B(t_0,t_{i+1})\\); ve \\(F(t,t_i)=E^{\\tilde P^{t_{i+1}}}_t[L_{t_i}]\\) (kendi ölçüsünde martingale). "
           "Cümle: <b>Swap, FRA ve bono piyasaları forward'larla bağlı; her forward kendi T-forward ölçüsünde driftsiz, birden çok forward'a doğrusal olmayan biçimde bağlı ürünlerde (CMS, in-arrears) tek ölçüye geçip gözlenebilir drift/konveksite düzeltmesi eklenir.</b>"),
    dict(id="c13-043", t="varyasyon", src=S + "380",
         q="Varyasyon: Örnekte tüm FRA oranları 18×24 dahil 4.32 (ask) olsaydı forward swap oranı ne olurdu? Ağırlıkları yeniden hesaplamak gerekir mi?",
         a="Tüm F'ler eşitse ağırlıklı ortalama, ağırlıklar ne olursa olsun o değer: <b>4.32</b>. Ağırlıklar ancak F'ler farklıysa önem kazanır (eğim arttıkça uzun ucun ağırlığı ve iskonto önemli)."),
    dict(id="c13-044", t="uygulama", src=S + "379–384",
         q="Haftalık uygulama: TL'de TLREF OIS / swap kotaları ve DİBS getirileriyle 'curve algorithm'i uygula: swap oranlarından forward'ları ve iskonto faktörlerini çıkar; DİBS'ten çıkan eğriyle karşılaştır, farkı (swap spread) yorumla.",
         a="Açık uçlu. Adımlar: (1) kotaları topla (kaynağı ve tarihi not et), (2) bootstrap, (3) iki eğri farkı. Kitaba göre Libor/swap eğrisi kredi riskli banka eğrisidir; TL'de benzer şekilde banka-devlet kredi farkı ve likidite etkisi beklenir. Kotasyonların güncel olup olmadığını doğrula."),
    dict(id="c13-045", t="uygulama", src=S + "393–404",
         q="Haftalık uygulama: Python'da 2 forward oranlı tek faktörlü Forward Libor simülasyonu yaz (σ1 = %20, σ2 = %18). Önce her birini kendi ölçüsünde, sonra ikisini terminal ölçüde drift düzeltmesiyle simüle et; F(t0,t1)'in ortalamasının kendi ölçüsünde korunduğunu kontrol et ve 2 dönemlik CMS oranını hesapla.",
         a="Açık uçlu. Kontrol noktaları: kendi ölçüsünde E[F] ≈ F(t0); terminal ölçüde sadece son forward martingale; CMS oranı forward swap oranından biraz yüksek çıkmalı (konveksite)."),
]
