CHAPTER = {"no": 11, "title": "Fiyatlama araçları: durum fiyatları ve martingale", "pages": "315–343"}

_X = [700 + 5 * i for i in range(161)]

DIAGRAMS = {
    "c11_states": ("payoff", {"title": "S&P 500: 5 strike sınırı → 6 durum (ω1…ω6)",
        "xlabel": r"$S_T$", "ylabel": "Vade payoff'u",
        "lines": [(_X, [max(900 - x, 0) for x in _X], "900-put"), (_X, [max(1050 - x, 0) for x in _X], "1050-put", "dashed"),
                  (_X, [max(1200 - x, 0) for x in _X], "1200-put", "dotted"),
                  (_X, [max(x - 1200, 0) for x in _X], "1200-call"), (_X, [max(x - 1275, 0) for x in _X], "1275-call", "dashed"),
                  (_X, [max(x - 1350, 0) for x in _X], "1350-call", "dotted")],
        "marks": [(900, "900"), (1050, "1050"), (1200, "1200"), (1275, "1275"), (1350, "1350")]}),
    "c11_crr": ("tree", {"title": r"CRR: $u=e^{\sigma\sqrt{\Delta}}$, $d=1/u$, $p=(e^{r\Delta}-d)/(u-d)$",
        "nodes": {"": "S", "u": "uS", "d": "dS", "uu": "u²S", "ud": "S", "du": "S", "dd": "d²S"},
        "cols": ["i", "i+Δ", "i+2Δ (recombining)"]}),
}

S = "s. "
CARDS = [
    dict(id="c11-001", t="atom", src=S + "315–316",
         q="Fiyatlamanın iki 'can sıkıcı' problemi nedir ve modern finans bunları nasıl birlikte çözer?",
         a="(1) Yatırımcılar riskten hoşlanmaz → çeşitlendirilemeyen risk <b>risk primi</b> taşır, ama tercihler öznel; fayda fonksiyonuyla modellemek trader için cazip değil. "
           "(2) Gelecek akışların volatilitesi için <b>gerçek dünya olasılıkları</b> gerekir; bunları elde etmek zor. "
           "Çözüm: risk primli problemi risk primi olmayan bir probleme <b>dönüştür</b>; olasılık gerçek değil, likit enstrümanlardan her an hesaplanabilen <b>piyasa belirlenmiş</b> olasılık olur → <b>martingale yaklaşımı</b> (risk-nötr ortam)."),
    dict(id="c11-002", t="atom", src=S + "316",
         q="Bölümdeki tüm modellerin ortak varsayımı nedir?",
         a="<b>Tam piyasalar</b> (complete markets): çalışma olasılık dağılımını elde etmeye yetecek kadar likit enstrüman var."),
    dict(id="c11-003", t="atom", src=S + "316–317",
         q="Fiyatlamanın üç adımlı özeti nedir? Fiyatlama ile hedge ve yeni ürün yaratma ilişkisi?",
         a="(1) Likit kontratlarla bir sentetik kur. (2) Arbitraj: replike eden portföyün maliyeti = enstrümanın maliyeti. (3) Uygun marj ekle → adil fiyat. "
           "Hedge, replike eden portföyü bulup ters pozisyon almak → fiyatlama ve hedge aynı madalyonun iki yüzü (hedge kusurluysa market maker ek marj ekler). "
           "Yeni ürün = koşullu akışlar dizisi; aynı akışları veren portföyü kur, yeni isimle sat (ör. FRA strip → swap)."),
    dict(id="c11-004", t="atom", src=S + "317–318 (denklem 1–6, Şekil 11-1)",
         q="Dünya durumları (states of the world) nasıl kurulur? S = 100 örneğini ver.",
         a="Fiyatlar sınırlı ondalıkla kote edildiği için sayılabilir sayıda olası değer var. Bir ızgara parametresi \\(\\Delta S\\) (ör. 2) ve dışı ihmal edilebilir bir aralık \\([S_{min},S_{max}]\\) (ör. [96, 104]) seç: "
           "\\(\\omega_1=\\{S_T\\lt96\\}\\), \\(\\omega_2=[96,98]\\), \\(\\omega_3=[98,100]\\)… \\(\\omega_n=\\{S_{max}\\lt S_T\\}\\). Durum sayısı ızgaraya ve sınırlara, bunlar da o günkü volatilite algısına bağlı; sınırlar likit, arbitrajsız fiyatlara kalibre edilmeli."),
    dict(id="c11-005", t="formul", src=S + "319 (denklem 8–9)",
         q="Payoff matrisini ve varlık fiyatlamanın temel teoremini yaz.",
         a="\\(D\\): satırlar varlıklar, sütunlar durumlar, \\(z^i_k\\) = k. varlığın \\(\\omega_i\\)'deki T değeri. "
           "\\[\\begin{pmatrix}S_{1t_0}\\\\ \\vdots\\\\ S_{nt_0}\\end{pmatrix}=D\\begin{pmatrix}Q_1\\\\ \\vdots\\\\ Q_n\\end{pmatrix}\\]"
           "<b>Teorem:</b> \\(\\{S_{kt_0}\\}\\) fiyatları ancak ve ancak \\(\\{Q_i\\}\\) <b>var ve pozitif</b> ise arbitrajsızdır (iki yönlü)."),
    dict(id="c11-006", t="atom", src=S + "319–320 (denklem 10–13)",
         q="Arbitraj fırsatının iki biçimsel tanımı nedir? Piyasanın 'arb'ı ile farkı?",
         a="(1) \\(\\sum\\theta_iS_{it}=0\\) ve \\(0\\le\\sum\\theta_iS_{iT}\\) (sıfır olmayan bir kazançla): bugün nakit koymadan gelecekte kazanç. "
           "(2) \\(\\sum\\theta_iS_{it}\\le0\\) ve \\(\\sum\\theta_iS_{iT}=0\\): bugün nakit al, gelecekte yükümlülük yok. Büyüklük keyfi. "
           "Pratisyenin 'arb'ı küçük kayıp olasılıklı pozisyonlar; ikisini de ihlal eder. Fiyatlama araçlarını veren biçimsel tanımdır."),
    dict(id="c11-007", t="formul", src=S + "320–321 (denklem 14–18)",
         q="Elementer sigorta kontratları \\(C_i\\) nedir? \\(Q_i\\)'nin ilk iki özelliği?",
         a="\\(C_i\\): T'de \\(\\omega_i\\) olursa \\(\\$1\\), aksi halde 0 öder. Birikim hesabı + \\(C_i\\)'ler matris denklemine konunca: (1) \\(C_i=Q_i\\) → <b>durum fiyatları</b>. "
           "(2) Her birinden birer tane almak T'de kesin \\(\\$1\\) verir; faiz pozitifse bugünkü değeri 1'den az: \\(\\sum Q_i=\\frac{1}{1+r_{t_0}}\\lt1\\)."),
    dict(id="c11-008", t="atom", src=S + "321–322 (denklem 19)",
         q="\\(Q_i\\)'lerden biri negatifse arbitraj nasıl kurulur? (n = 4, \\(C_1=-1\\))",
         a="\\(\\{(Q_2+Q_3+Q_4)\\text{ adet }C_1,\\ 1\\ C_2,\\ 1\\ C_3,\\ 1\\ C_4\\}\\): maliyeti sıfır, ama T'de 2–4 durumlarında \\(\\$1\\), 1. durumda \\((Q_2+Q_3+Q_4)\\) öder → garanti pozitif getiri. "
           "Negatif fiyatlıyı 'al', gelen nakitle diğerlerini al. Arbitraj olmaması için tüm \\(0\\lt Q_i\\)."),
    dict(id="c11-009", t="atom", src=S + "322",
         q="Elementer kontratlar gerçekte işlem görür mü? Sonlu az sayıda durum gerçekçi mi?",
         a="'Nitelikli evet'. Opsiyonlar \\(C_i\\) sepetlerini işlemenin yolu: opsiyon birden fazla durumda öder ama tüm strike'larda opsiyon varsa tüm \\(C_i\\)'ler opsiyon fiyatlarından elde edilir. "
           "Pratikte bir serinin sadece birkaç strike'ı likit → sonlu durum varsayımı o kadar gerçek dışı değil."),
    dict(id="c11-010", t="diyagram", src=S + "322–325 (Tablo 11-1, denklem 20–29, Şekil 11-2)", img="c11_states",
         q="S&P 500 (1187, Aralık 2001 opsiyonları) örneğinde durumlar nasıl tanımlandı? Uç noktalar sorunu?",
         a="En likit üç OTM put (900, 1050, 1200) ve üç OTM call (1200, 1275, 1350): \\(\\omega_1=S\\lt900\\), \\(\\omega_2=[900,1050)\\), \\(\\omega_3=[1050,1200)\\), \\(\\omega_4=[1200,1275)\\), \\(\\omega_5=[1275,1350)\\), \\(\\omega_6=S\\ge1350\\). Likit opsiyonlar hep OTM. "
           "Durumlar orta noktalarla temsil; açık uçlar keyfi seçildi (\\(\\bar S_1=750\\), \\(\\bar S_6=1400\\)) → volatiliteyi keyfi ayarlamak gibi; uçlar \\(Q_i\\)'ler pozitif olacak ve başka bir likit varlığı doğru fiyatlayacak şekilde <b>kalibre</b> edilmeli."),
    dict(id="c11-011", t="formul", src=S + "325–326 (denklem 30–31)",
         q="Opsiyon fiyatlarından elementer kontrat fiyatlarını nasıl çıkarırsın?",
         a="900-put ≈ \\((K_1-\\bar S_1)\\) adet \\(C_1\\); 1350-call ≈ \\((\\bar S_6-K_6)\\) adet \\(C_6\\); 1050-put = \\((K_2-\\bar S_1)C_1+(K_2-\\bar S_2)C_2\\) vb. "
           "Opsiyon fiyatları vektörü = (6×6 payoff matrisi) × \\(C\\). Matris iki <b>üçgen</b> alt sistemden oluşur: put'larla ilk put'tan başla, call'larla son call'dan başla, ardışık çöz. Pozitifse \\(Q_i\\)'ler aynı riske bağlı likit olmayan varlıkları fiyatlar."),
    dict(id="c11-012", t="formul", src=S + "326–327 (denklem 32–39)",
         q="T'de durumlarda \\(z^i_T\\) ödeyen herhangi bir varlığı elementer kontratlarla replike et. Örnek: payoff'lar 10, 1, 14, 16; fiyatlar .3, .2, .4, .07.",
         a="Sentetik: \\(\\{z^1_T\\ C_1,\\dots,z^n_T\\ C_n\\}\\); maliyet \\(\\sum C_iz^i_T\\) (+ marj = adil fiyat). Örnek: \\(.3(10)+.2(1)+.4(14)+.07(16)=\\)<b>9.92</b>. "
           "Opsiyonlar geniş strike aralığında işlem görüyorsa keyfi payoff'lu varlıklar için <b>statik</b> replike eden portföyler kurulabilir."),
    # ---------- implications ----------
    dict(id="c11-013", t="formul", src=S + "328–329 (denklem 40–43)",
         q="Durum fiyatlarından risk-nötr olasılıkları türet. Neden olasılık gibi davranır ama tahmin için kullanılamaz?",
         a="Birikim hesabı satırı: \\(\\sum(1+r_{t_0})Q_i=1\\). \\(\\tilde p_i=(1+r_{t_0})Q_i\\) → pozitif ve toplamı 1. "
           "Piyasa belirlediği için 'risk-ayarlı'; n güncel fiyatın doğrusal kombinasyonu. Gerçek dünya olasılıkları değil → ekonometrik tahminde kullanılamaz, ama <b>doğru arbitrajsız fiyatları</b> verir."),
    dict(id="c11-014", t="formul", src=S + "329 (denklem 44–48)",
         q="Başka bir varlıkla normalleştirerek olasılık nasıl elde edilir? T-forward ölçüsü nedir?",
         a="Fiyatı ve tüm T değerleri pozitif herhangi bir k. varlık için: \\(1=\\sum_i\\frac{z^i_k}{S_{kt_0}}Q_i\\) → \\(\\tilde p^k_i=\\frac{z^i_k}{S_{kt_0}}Q_i\\). "
           "\\(S_{kt_0}=B(t_0,T)\\) (z = 1 her durumda) özel durum: \\[\\tilde p^T_i=\\frac{Q_i}{B(t_0,T)}\\]"
           "<b>T-forward ölçüsü</b>; T tarihli payoff'lar için doğal ölçü (Bölüm 13)."),
    dict(id="c11-015", t="formul", src=S + "330 (denklem 49–55)",
         q="Örnek: r = %5, dört varlık fiyatı 2.45238, 1.72238, 6.69429, 3.065. Durum fiyatları ve risk-nötr olasılıklar?",
         a="İlk dört satırla (birikim + 3 varlık) çöz: \\(Q=(0.1,\\ 0.3,\\ 0.07,\\ 0.482)\\); \\(\\tilde p=1.05\\,Q=(0.105,\\ 0.315,\\ 0.0735,\\ 0.5065)\\). "
           "Kontrol: dördüncü varlık \\(\\sum Q_iz^i_4=3.065\\) → o da arbitrajsız.",
         ex="(50)'deki matriste üçüncü varlığın son değeri 1 yazıyor, (51)'de 6; sonuç 6 ile tutuyor. Kısa vadede ve %3–5 faizle Q ile p̃ çok az farklı (1 aylık bono ≈ 0.9958)."),
    dict(id="c11-016", t="atom", src=S + "331",
         q="Bir türev (ör. swap) normalleştirici olarak kullanılabilir mi? Swap ölçüsü nedir?",
         a="Hayır: normalleştirme \\(\\frac{z^i_k}{S_{kt}}\\frac{S_{kt}}{z^i_k}=1\\) çarpanları gerektirir; hem \\(z^i_k\\)'ler hem \\(S_{kt}\\) sıfırdan farklı olmalı (swap başlangıç değeri sıfır, bazı durumlarda değeri sıfır/negatif). "
           "<b>Swap (annuity) ölçüsü</b>: normalleştirici swap değil, birçok varlığın doğrusal kombinasyonu olan <b>annuity</b> (Bölüm 21)."),
    dict(id="c11-017", t="formul", src=S + "331–332 (denklem 58–64)",
         q="Martingale'i tanımla ve birikim hesabıyla normalleştirilmiş fiyatların risk-nötr ölçü altında martingale olduğunu göster.",
         a="\\(X_t=E^{\\tilde P^k}_t[X_T]\\): öngörülebilir trend yok. k. satır: \\(S_{kt_0}=\\sum z^i_kQ_i\\), \\(Q_i=\\tilde p_i/(1+r)\\) →"
           "\\[S_{kt_0}=\\frac{1}{1+r_{t_0}}E^{\\tilde P}_{t_0}[S_{kT}]\\]"
           "\\(X_t=S_{kt}/(\\text{birikim hesabı})\\) için \\(X_t=E^{\\tilde P}_t[X_T]\\)."),
    dict(id="c11-018", t="formul", src=S + "332 (denklem 65–69)",
         q="Herhangi bir sıfır olmayan \\(S_{jt}\\) ile normalleştirince hangi oran martingale olur?",
         a="\\(\\tilde p^j_i=Q_iz^i_j/S_{jt_0}\\) ile \\(S_{kt_0}=S_{jt_0}\\sum\\frac{z^i_k}{z^i_j}\\tilde p^j_i\\) → \\(X_t=\\frac{S_{kt}}{S_{jt}}\\) \\(\\tilde P^j\\) altında martingale. "
           "Normalleştiriciyi (numéraire) seçmek, çalışılacak olasılığı seçmektir."),
    dict(id="c11-019", t="formul", src=S + "333 (denklem 70–71)",
         q="Risk-nötr ölçü altında tüm likit varlıkların beklenen getirisi nedir? Bu neden kullanışlı?",
         a="\\[1+r_t\\delta=E^{\\tilde P}_t\\left[\\frac{S_{t+\\delta}}{S_t}\\right]\\]"
           "Tüm likit varlıkların beklenen net getirisi \\(r_t\\). Farklı ölçüler farklı beklenen getiri verir; pratisyen ölçüyü seçerek beklenen getiriyi istediği sayıya ayarlar → risk primini tahmin etmeye gerek kalmaz (Bölüm 13: T-forward ölçüsünde forward oranın beklenen değişimi sıfır)."),
    dict(id="c11-020", t="formul", src=S + "333–334 (denklem 72–77)",
         q="Martingale'ler risk primini nasıl 'içselleştirir'? Gerçek dünya ve risk-nötr denklemleri karşılaştır.",
         a="Gerçek: \\(1+\\hat R_t\\Delta=E^P_t[X_{t+\\Delta}/X_t]\\), \\(\\hat R=r+\\mu\\) → \\(X_t=\\frac{1}{1+r\\Delta+\\mu\\Delta}E^P_t[X_{t+\\Delta}]\\): <b>iki bilinmeyen</b> (μ ve P). "
           "μ = 0 koyunca \\(X_t\\lt\\frac{1}{1+r\\Delta}E^P[X_{t+\\Delta}]\\); P'den \\(\\tilde P\\)'ye geçince eşitlik geri gelir: \\(X_t=\\frac{1}{1+r\\Delta}E^{\\tilde P}_t[X_{t+\\Delta}]\\). İki bilinmeyen, bilinen nesnel bir \\(\\tilde P\\)'ye dönüşür."),
    dict(id="c11-021", t="formul", src=S + "334–335 (denklem 78–84)",
         q="Risk-nötr ölçü altında arbitrajsız SDE'yi türet. En büyük avantajı?",
         a="Gerçekleşen değişim = beklenen + beklenmeyen. \\(E^{\\tilde P}_t[S_{t+\\Delta}-S_t]=r_tS_t\\Delta\\); beklenmeyen kısım \\(\\epsilon_t=\\sigma(S_t)S_t\\Delta W_t\\):"
           "\\[dS_t=r_tS_tdt+\\sigma(S_t)S_tdW_t\\]"
           "Avantaj: <b>drift biliniyor</b> (r). Arbitrajsız yollar simüle edilir ya da binom/trinom ağaçlar kurulur; PDE yöntemleri de bunu kullanır."),
    dict(id="c11-022", t="formul", src=S + "335–338 (denklem 85–102)",
         q="CRR binom ağacının parametrelerini türet. Hangi koşulları sağlar?",
         a="Geometrik SDE'nin çözümü \\(S_{t+\\Delta}=S_te^{r\\Delta-\\frac12\\sigma^2\\Delta+\\sigma(W_{t+\\Delta}-W_t)}\\). Martingale: \\(S_i=e^{-r\\Delta}[pS_iu+(1-p)S_id]\\); ortalama \\(e^{r\\Delta}=pu+(1-p)d\\), varyans \\(e^{2r\\Delta+\\sigma^2\\Delta}=pu^2+(1-p)d^2\\); üçüncü denklem \\(u=1/d\\) (ağaç birleşir):"
           "\\[p=\\frac{e^{r\\Delta}-d}{u-d},\\quad u=e^{\\sigma\\sqrt\\Delta},\\quad d=e^{-\\sigma\\sqrt\\Delta}\\]"
           "Δ'nın yüksek dereceli terimleri ihmal; Δ → 0'da p → ½ ve dağılım normale yakınsar.",
         img="c11_crr"),
    dict(id="c11-023", t="formul", src=S + "338 (denklem 104–108)",
         q="Alternatif ağaç (Durum 2): p = 0.5 ile u ve d nasıl seçilir?",
         a="Wiener artışını \\(\\pm\\sqrt\\Delta\\) (olasılık ½) ile yaklaşık al:"
           "\\[u=e^{r\\Delta-\\frac12\\sigma^2\\Delta+\\sigma\\sqrt\\Delta},\\quad d=e^{r\\Delta-\\frac12\\sigma^2\\Delta-\\sigma\\sqrt\\Delta},\\quad p=0.5\\]"
           "Martingale, ortalama ve varyans eşitliklerini aynı yaklaşık anlamda sağlar. Ağaç kurmanın tek bir yolu yok."),
    dict(id="c11-024", t="atom", src=S + "338–339",
         q="Fiyatlama yöntemi seçiminde dört kriter nedir?",
         a="(1) <b>Doğruluk</b> ve sayısal kararlılık. (2) <b>Hız</b>. (3) <b>Uygulama ve anlama kolaylığı</b>. (4) <b>Tutumluluk (parsimony)</b>: az parametre → az kalibrasyon, az hata; trader tutumlu modeli deneyimiyle telafi edebilir. Sonuçta koşullara ve deneyime bağlı."),
    dict(id="c11-025", t="atom", src=S + "339",
         q="Bölüm 11'in vardığı 'her varlık opsiyonlardan kurulabilir' sonucunun üç adımlı mantığı nedir?",
         a="(1) Opsiyon fiyatlarından elementer sigorta kontratlarının fiyatları elde edilir. (2) Her varlık elementer kontratların portföyü olarak sentetik kurulabilir. "
           "(3) Dolayısıyla her varlık likit opsiyonların portföyü olarak kurulabilir. Pratik uygulama likit opsiyonların varlığına bağlı ve hangi opsiyonların likit olduğu günden güne değişir."),
    dict(id="c11-026", t="formul", src=S + "340–341 (Ek 11-1, denklem 109–118)",
         q="Mikroekonomik gerekçe: iki dönemli fayda maksimizasyonundan \\(Q_i\\) nasıl çıkar? Neden herkes için aynıdır?",
         a="\\(\\max U(X_t)+\\beta(p_1U(X^1_T)+p_2U(X^2_T))\\), bütçe kısıtları ile; \\(h_t\\)'ye göre birinci derece koşul → \\(S_t=S^1_TQ_1+S^2_TQ_2\\), "
           "\\(Q_i=\\beta p_i\\frac{U'(\\text{T'de }i\\text{ durumunda tüketim})}{U'(\\text{bugünkü tüketim})}\\frac{q_t}{q^i_T}\\gt0\\) (fayda artan, içbükey). "
           "Genel dengede marjinal ikame oranları eşitlenir → fayda ve öznel olasılıklar farklı olsa da \\(Q_i\\) <b>herkes için aynı</b>."),
    dict(id="c11-027", t="zorlayici", src=S + "315–339",
         q="Bölüm 11'i tek denklem ve tek cümleye indir.",
         a="Denklem: \\(S_{t_0}=DQ\\), \\(Q\\gt0\\Leftrightarrow\\) arbitraj yok; \\(\\tilde p_i=(1+r)Q_i\\) → \\(S_t=\\frac{1}{1+r}E^{\\tilde P}[S_T]\\). "
           "Cümle: <b>Likit fiyatlardan durum fiyatlarını çıkar; onları bir numéraire'le olasılığa çevir; o ölçüde normalleştirilmiş her fiyat martingale'dir, drift bilinir, risk primi kaybolur.</b>"),
    dict(id="c11-028", t="varyasyon", src=S + "321, 329",
         q="Varyasyon: Faizler sıfırsa \\(\\sum Q_i\\) kaçtır ve risk-nötr ile T-forward olasılıkları arasında ne fark kalır?",
         a="\\(\\sum Q_i=1/(1+0)=1\\); \\(B(t_0,T)=1\\) → \\(\\tilde p_i=Q_i=\\tilde p^T_i\\). Fark faiz (ve faizin stokastik olması) yüzünden doğar; kısa vadede ve düşük faizde ölçüler neredeyse aynı."),
    dict(id="c11-029", t="uygulama", src=S + "342 (Alıştırma 1)",
         q="Alıştırma: 4 durum; Libor (6,6,4,4)%, B(1,3) = 1, B(1,4) = (.9,.92,.95,.96), B(1,5) = (.8,.84,.85,.88); güncel fiyatlar 1, .91, .86, .77; güncel Libor %5. Durum fiyatlarını bul, pozitif mi, 1×2 FRA ve ATM caplet değeri?",
         a="Matris denklemini (birikim/Libor yatırımı satırı + üç tahvil satırı) çöz → q₁..q₄; hepsi pozitifse arbitraj yok. FRA: Libor'a karşı payoff'u sıfır değerli yapan sabit oran. Caplet: durumlarda \\(\\max(L-5\\%,0)\\) payoff'unu q'larla topla (t = 3'te ödeme).",
         ex="Sayısal çözümü Python/numpy ile yap ve sonucu kartın arkasına not et."),
    dict(id="c11-030", t="uygulama", src=S + "322–326",
         q="Haftalık uygulama: VİOP BIST30 endeks opsiyonlarında (ya da USD/TRY opsiyonlarında) en likit 3 OTM put ve 3 OTM call'u seç. Strike'larla durumları tanımla, üçgen sistemi çözerek elementer kontrat fiyatlarını bul; hepsi pozitif mi? Risk-nötr olasılıkları çiz.",
         a="Açık uçlu. Negatif bir Q çıkarsa: uç noktaları yeniden kalibre et ya da kotasyonlarda arbitraj/hatalı fiyat var mı bak (alış-satış farkı, eski fiyat). Olasılık dağılımının sola çarpıklığı (ayı senaryolarına fazla ağırlık) smile ile ilgilidir (Bölüm 15)."),
]
