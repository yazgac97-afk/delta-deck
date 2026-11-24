CHAPTER = {"no": 19, "title": "Temerrüt korelasyonu fiyatlama ve işlem", "pages": "571–593"}

DIAGRAMS = {
    "c19_dist3": ("payoff", {"title": "n = 3, p = %5: temerrüt sayısı dağılımı, ρ = 0 vs ρ = 1",
        "xlabel": "D", "ylabel": "P(D)", "ticks": True,
        "lines": [([0, 1, 2, 3], [0.857375, 0.135375, 0.007125, 0.000125], "ρ = 0 (binom)"),
                  ([0, 1, 2, 3], [0.95, 0, 0, 0.05], "ρ = 1 (ya hiç ya hepsi)", "dashed")]}),
    "c19_hedge": ("payoff", {"title": "Delta-hedge'li uzun korelasyon: index hedge'i I ile değişir",
        "xlabel": "iTraxx I (bp)", "ylabel": "Net endeks koruma alımı (×100)", "ticks": True, "hline0": False,
        "lines": [([30, 35, 40], [9.6, 8.2, 5.0], "Δe − Δ(0–6)")]}),
}

S = "s. "
CARDS = [
    dict(id="c19-001", t="atom", src=S + "571",
         q="Kredi sektörünün üç ana boyutu nedir? Kredi modellemesindeki 'yeni' bileşen?",
         a="(1) Kredi riskinin kendisini anlamak ve mühendisliği: temerrüt bileşenini ayırıp ayrı işlemek (CDS). (2) <b>Modelleme</b>: risk bir <b>olay</b> (0–1 değişken), faiz/hisse gibi sürekli durumlu süreçlerle yaklaşılamaz. (3) Temerrüt risklerinin <b>tranşlanması</b> → temerrüt korelasyonunu ayrıştırma; bu bölüm onu modelleme, hedge ve işlem.",
         ex="Gerçek göstergeler de sürekli değil: EUR/USD 4 ondalıkla kote edilir (pip .0001); tipik bir günde makul gerçek durum sayısı 200–300'ü geçmez."),
    dict(id="c19-002", t="atom", src=S + "572",
         q="Bankaların korelasyon defterleri nasıl oluştu? Hangi tranşlarda uzun/kısa kaldılar?",
         a="1990'lar: krediyi originator'dan al, nakit akışları otururken bankada depola (warehouse), bu sürede hedge et, ABS olarak sat; sonra CDO/CLO. Bankalar <b>equity</b> (ilk kayıp, ör. ilk %3) tranşını tuttu → subordination; mezzanine (3–6%, ör. BBB) yatırım yapılabilir notla satıldı (spekülatif dereceli tutamayan kurumlar dolaylı aldı); senior/super senior getirisi çok düşük olduğu için (6–40 bp) bilançoda kaldı. "
           "Sonuç: bankalar <b>uzun equity</b> + <b>uzun senior/super senior</b>, <b>kısa mezzanine</b> → equity korelasyonla değer kazanır, super senior kaybeder → korelasyon işlemi, hedge ve fiyatlama öğrenilmek zorunda kaldı.",
         ex="Örnek: 100 adet B ratingli tahvilde ilk %10 temerrüt riskini hedge fona satınca kalan risk A olabilir → kredi iyileştirme. CDX mezzanine 3–7%; iTraxx 6–9% senior mezz, 9–12% senior, 12–22% super senior."),
    dict(id="c19-003", t="formul", src=S + "572–574 (denklem 1–14)",
         q="n = 3, p = %5, bağımsız temerrütler: D'nin dağılımı ve tranşların beklenen kayıpları?",
         a="\\(P(D=k)=\\binom nkp^k(1-p)^{n-k}\\) (ρ parametresi yok). \\(P(D=0)=.95^3=.857375\\); \\(P(D=1)=3(.05)(.95)^2=.135375\\); \\(P(D=2)=3(.05)^2(.95)=.007125\\); \\(P(D=3)=.000125\\). "
           "Beklenen kayıp (1 yıl, temerrüt yıl sonunda): Equity (ilk temerrüt, 0–33%) <b>.142625</b>; Mezz (ikinci, 33–66%) <b>.00725</b>; Senior (üçüncü, 66–100%) <b>.000125</b>.",
         img="c19_dist3"),
    dict(id="c19-004", t="formul", src=S + "574 (denklem 15–20)",
         q="Tek dönemli tranş spread'lerini türet (N = 1). Tek isim CDS ile benzerlik?",
         a="Equity: \\(0=B(t_0,T)[c^eP(D=0)-((1-R)-c^e)P(D\\ge1)]\\) →"
           "\\[c^e=(1-R)P(D\\ge1),\\quad c^m=(1-R)P(D\\ge2),\\quad c^s=(1-R)P(D=3)\\]"
           "Her tranşın spread'i ile ödeme yapma olasılığı arasındaki ilişki tek isim CDS'teki \\(c=p(1-R)\\) ile aynı. p = %5, R = %40: \\(c^e\\approx.6\\times.1426=\\)<b>%8.56</b>.",
         ex="n > 3 ve tranş sayısı n'den azsa her tranş için birden çok olası kayıp düzeyi olur."),
    dict(id="c19-005", t="atom", src=S + "575 (denklem 21–28)",
         q="Mükemmel korelasyonda (ρ = 1) dağılım ve tranş spread'leri ne olur? İki uç durumdan üç genel sonuç?",
         a="Tüm isimler aynı: \\(P(D=0)=.95\\), \\(P(D=1),P(D=2)\\to0\\), \\(P(D=3)=.05\\) → üç tranşın spread'i <b>aynı</b> (ya kimse ya herkes temerrüde düşer; tranşlanacak tek risk). "
           "Sonuçlar: (1) ρ → 1'de tranş spread'leri birbirine yaklaşır. (2) Korelasyon 0'dan 1'e çıkınca equity'nin beklenen kaybı <b>düşer</b>, senior'ınki <b>artar</b>, mezzanine arada (artar ama daha az). (3) Dağılım daha çarpık, <b>iki kuyruk</b> kalınlaşır."),
    dict(id="c19-006", t="formul", src=S + "575–577 (denklem 29–39)",
         q="Piyasa standardı tek faktörlü (Gauss kopula) latent değişken modelini yaz. Korelasyonu nasıl üretir?",
         a="\\[S_j=\\rho_jF+\\sqrt{1-\\rho_j^2}\\,\\epsilon_j,\\quad F,\\epsilon_j\\sim N(0,1),\\ E[\\epsilon_jF]=0\\]"
           "F ortak, \\(\\epsilon_j\\) idiyosenkratik. \\(E[S_j]=0\\), \\(E[S_j^2]=\\rho^2+1-\\rho^2=1\\), \\(\\text{Corr}(S_i,S_j)=\\rho_i\\rho_j\\). Hepsi aynı ρ → <b>compound correlation</b> (piyasa konvansiyonu), korelasyon \\(\\rho^2\\). "
           "j. isim \\(S_j\\) ilk kez \\(L_\\alpha\\) eşiğinin altına düşünce temerrüde düşer: \\(p_i=P(\\rho F+\\sqrt{1-\\rho^2}\\epsilon_i\\le L_\\alpha)\\). Kapalı formlu yoğunluğu olan bağımlı 0–1 değişken modeli yok → Monte Carlo.",
         ex="Normal yerine başka dağılımlar da olabilir (ör. Student-t; toplamın kapalı formu olmayabilir). Merton (1976) yapısal modeline benzese de S'nin yapısal yorumu yok; korelasyonlu binom değişken üretme aracı."),
    dict(id="c19-007", t="atom", src=S + "577–578 (denklem 40–41)",
         q="Implied korelasyonu Monte Carlo ile bulmanın adımları nedir?",
         a="(1) Her ismin CDS oranı \\(c^i_t\\)'yi gözle, risk-ayarlı \\(p_i\\)'yi hesapla, karşılık gelen eşik \\(L^i_\\alpha\\)'yı bul. (2) F ve \\(\\epsilon_i\\) için rassal sayılar üret. (3) Bir ρ varsay, \\(S_i\\)'leri hesapla; \\(S_i\\lt L_\\alpha\\) ise \\(d_i=1\\). (4) \\(D=\\sum d_i\\). (5) m kez tekrarla → D'nin histogramı = kayıp dağılımı → tranş spread'leri. "
           "<b>Implied korelasyon</b>: hesaplanan tranş spread'ini piyasada gözlenen spread'e eşitleyen ρ."),
    dict(id="c19-008", t="formul", src=S + "577–578 (denklem 42–51)",
         q="Örnek: n = 3, p = %1, \\(\\rho^2=.36\\); F = −1.12615, ε = (−2.17236, 0.64374, −0.326163). Bu Monte Carlo çekilişinde D kaç?",
         a="ρ = .6, \\(\\sqrt{1-.36}=.8\\): \\(S_1=-2.41358\\), \\(S_2=-0.160698\\), \\(S_3=-0.936621\\). Eşik \\(L_{.01}=-2.32\\) (standart normalde %1 kuyruk). Sadece \\(S_1\\lt-2.32\\) → \\(d=(1,0,0)\\), <b>D = 1</b>.",
         ex="Kitap katsayıları '.25F + √64 ε' yazıyor; verilen S değerleri .6F + .8ε ile tutuyor (Python kontrolü: −2.41358, −0.160698, −0.93662)."),
    dict(id="c19-009", t="atom", src=S + "578",
         q="Korelasyon değiştikçe tranş değerleri nasıl değişir (n = 100, m = 1,000 örnekten çıkan eğriler)?",
         a="Her \\(\\rho^2\\in[0,1]\\) için tekrarlayınca üç eğri: <b>equity</b> değeri korelasyonla <b>artar</b> (monoton), <b>mezzanine</b> <b>U-şekilli</b>, <b>senior</b> yine monoton (korelasyonla değer kaybı).",
         ex="Kitabın (53)'teki equity spread hesabı dizgi olarak karışık; mantık: 0 temerrütte kayıp yok, 1'de 1/3, 2'de 2/3, 3+'da tamamı."),
    dict(id="c19-010", t="formul", src=S + "578–579 (denklem 54–56)",
         q="Kayıp dağılımı neden korelasyona bu kadar bağlı? Merkezi limit teoremi bağlantısı.",
         a="\\(z_j=1\\{S_j\\le L_\\alpha\\}\\), \\(Z_n=\\sum z_j\\). MLT: \\(z_j\\) tek tek normal değilse ve korelasyonluysa bile, sonlu ortalama/varyansla n → ∞'da \\(\\frac{\\sum z_i-\\sum\\mu_i}{\\sqrt{\\sum\\sigma_i^2}}\\) normale yaklaşır. "
           "Ama sonlu n ve <b>yüksek korelasyon</b>la yakınsama yavaş; ρ arttıkça daha yavaş. n ≈ 100'de D'nin dağılımı ρ'ya çok bağlı ve normalden uzak; mükemmel korelasyonda toplam aynı \\(z_j\\)'lerin toplamı."),
    dict(id="c19-011", t="atom", src=S + "579–580",
         q="Equity tranşı neden korelasyon artınca daha az riskli? 2004–2005'in popüler korelasyon işlemi ve riskleri?",
         a="Yüksek korelasyon 'çok az temerrüt' uç durumlarını daha olası yapar (p sabitken) → equity riski düşer, değeri artar, primi azalır. Senior: yüksek korelasyon equity ve mezzanine'i silip senior'a da vuracak kayıp olasılığını artırır. "
           "İşlem: <b>equity tranşında koruma sat</b>, temerrüt olasılığı hareketlerini <b>mezzanine</b> koruması alarak hedge et → <b>uzun korelasyon</b>, büyük pozitif carry (2005–2007 ortalama ~300 bp), pozitif konveksite. "
           "Riskler: (1) tek isim kredi olayı → ~%5–15 kayıp (recovery'ye bağlı); (2) korelasyon düşüşü → MTM kaybı (100 bp korelasyon düşüşü delta-hedge'li equity'yi ~%1 değiştirir); pozisyonlar bazen tasfiye edilmek zorunda kalır."),
    dict(id="c19-012", t="formul", src=S + "580–581 (denklem 57–63)",
         q="Tranş delta'ları ve korelasyon duyarlılıklarının işaretleri nedir?",
         a="\\(c^i=f^i(p_t,\\rho_t)\\). p artınca <b>tüm</b> tranş spread'leri artar: \\(\\Delta_i=\\partial c^i/\\partial I_t\\gt0\\), subordination yüzünden"
           "\\[\\Delta_e\\gt\\Delta_m\\gt\\Delta_s\\gt\\Delta_{sup}\\]"
           "Korelasyon duyarlılığının işareti değişir: \\(\\partial c^e/\\partial\\rho\\lt0\\), \\(\\partial c^m/\\partial\\rho\\cong0\\), \\(\\partial c^s/\\partial\\rho\\gt0\\), \\(\\partial c^{sup}/\\partial\\rho\\gt0\\). Delta'lar endekse göre raporlanır (pozisyonlar endeksle hedge edilir)."),
    dict(id="c19-013", t="formul", src=S + "581 (denklem 64–69, Şekil 19-1, 19-2)",
         q="Endeks hareketlerine nötr, korelasyona uzun pozisyonu nasıl kurarsın? Hedge oranı?",
         a="\\(N^e\\) equity koruması sat, \\(N^m=\\lambda N^e\\) mezzanine koruması al:"
           "\\[\\lambda_t=\\frac{\\Delta^e_t}{\\Delta^m_t},\\quad\\frac{\\partial P_t}{\\partial I_t}=\\Delta^e-\\frac{\\Delta^e}{\\Delta^m}\\Delta^m=0\\]"
           "Birinci dereceden delta-nötr; piyasa hareket ettikçe \\(\\lambda_t\\) değişir, hedge ayarlanır → gamma kazancı/kaybı. Kontrat denklemi: 0–3% + 3–6% = 0–6% equity."),
    dict(id="c19-014", t="atom", src=S + "582–584",
         q="Tranş delta'ları nasıl hesaplanır? Kredideki üç gamma türü ve uzun korelasyon pozisyonunun gamma profili?",
         a="Delta: Black-Scholes'taki gibi türev alınamaz; Monte Carlo ile endeksi (ya da temerrüt olasılığını) \\(\\Delta I\\) kadar değiştir, tranş spread'ini yeniden hesapla, farkı \\(\\Delta I\\)'ya böl. "
           "<b>Gamma</b>: tüm CDS spread'lerinde tekdüze göreli kaymaya karşı konveksite. <b>iGamma</b>: tek bir CDS spread'i bağımsız hareket ederken (diğerleri sabit). <b>nGamma</b>: isimlerin yarısı genişler yarısı daralır. "
           "Delta-hedge'li uzun korelasyon: <b>uzun gamma</b>, <b>kısa iGamma ve nGamma</b>. Gamma etkisi equity ve senior'da en belirgin."),
    dict(id="c19-015", t="formul", src=S + "584–585 (denklem 70–71)", img="c19_hedge",
         q="Örnek: I = 30 → 40 → 30 bp; equity delta 18.5 / 15.1, 0–6 delta 8.9 / 10.1. 100 equity koruması satılmış uzun korelasyon pozisyonunun dinamik endeks hedge'i ve gamma kazancı?",
         a="Gün 1 (I = 30): mezzanine koruması \\(\\frac{18.5}{8.9}100\\approx208\\). Endeks hedge'i: equity için 18.5 × 100 koruma al, mezzanine için 8.9 × 100 sat → net <b>960</b> birim koruma alımı. "
           "Gün 2 (I = 40): doğru net (15.1 − 10.1) × 100 = 500 → <b>460</b> birim koruma sat. Gün 3 (I = 30): 960'a dön → 460 al. "
           "Endeks genişlerken koruma sattın, daralırken geri aldın → opsiyon ya da uzun tahvildeki gibi <b>konveksite kazancı</b>.",
         ex="Kitap tablo başlığında '0–6 tranche', metinde mezzanine diyor; [X] boşluğu 460."),
    dict(id="c19-016", t="atom", src=S + "585–586 (Şekil 19-3)",
         q="Correlation smile nedir? Base correlation neden icat edildi?",
         a="Beş standart tranş spread'inden beş <b>compound</b> implied korelasyon çıkarınca aynı değil, genelde <b>skew</b>'lu; mezzanine'de çoğu zaman <b>tek değil</b> ya da hiç <b>yok</b>. "
           "<b>Base correlation</b>: ardışık equity tranşları (0–3%, 0–6%, 0–9% …) için implied korelasyon; 0–3% ve 3–6%'dan arbitrajsız 0–6% spread'i hesaplanır. Base correlation da skew verir ama <b>her zaman var ve tek</b>."),
    dict(id="c19-017", t="atom", src=S + "585–586",
         q="Dispersiyon ve zaman etkileri tranş spread'lerini nasıl etkiler?",
         a="<b>Dispersiyon</b>: tek isim spread'lerinin endeks spread'inden ne kadar farklı olduğu. Equity: dispersiyon arttıkça spread artar (risk artar). Mezzanine: dispersiyon <b>düştükçe</b> spread artar; senior/super senior da mezzanine'e benzer. "
           "<b>Zaman</b>: vadeye kalan süre kısaldıkça tranş değerleri düşer → tranş spread eğrileri genelde pozitif eğimli."),
    dict(id="c19-018", t="atom", src=S + "586–587",
         q="Tranş büyüklüğüyle ağırlıklandırılmış delta'lar neden 1'e toplanmayabilir?",
         a="Endekste koruma sattıysan bir temerrütten sonra gelecekte aldığın endeks spread'i aynı kalır; ama tranş spread'lerinin ağırlıklı ortalaması ciddi etkilenir: ilk temerrütte equity koruma satıcısı artık prim almaz ve equity spread'i en yüksek olandır. Tranş spread'leri eşitsiz dağılmış, endeksin tek spread'i var → ilk temerrüt yüksek spread'li tranşı tetikler, kalan tranş portföyünün ortalama spread'i düşer. Hepsi upfront ile işlem görseydi etki kaybolurdu."),
    dict(id="c19-019", t="formul", src=S + "588–589 (Ek 19-1, denklem 72–82)",
         q="İki isim A, B: \\(p_A\\) = .03, \\(p_B\\) = .05, ortak temerrüt olasılığı \\(p_{11}\\) = .02. Bağımsız mı? Temerrüt korelasyonu?",
         a="Bağımsız olsaydı \\(p_{11}=p_Ap_B=.0015\\); gerçekte .02 (10 katından fazla) → korelasyonlu. "
           "\\(E[d_A]=p_A\\), \\(\\text{Var}(d_A)=p_A(1-p_A)\\). \\(\\text{Cov}=p_{11}-p_Ap_B=.02-.0015=.0185\\)"
           "\\[\\rho=\\frac{.0185}{\\sqrt{(.03)(.97)(.05)(.95)}}\\approx\\mathbf{0.50}\\]",
         ex="Kitap tabloda indeksleri karışık kullanıyor (p₁₁ hem 'ikisi de temerrüt' hem bağımsızlıkta (1−pA)(1−pB)); burada p₁₁ = ortak temerrüt."),
    dict(id="c19-020", t="atom", src=S + "591–593 (Vaka: Mayıs 2005)",
         q="Mayıs 2005 olayı: ne oldu, modelin öngördüğünün tersi neden gerçekleşti?",
         a="GM ve Ford yatırım dereceli olmaktan çıkarıldı; birçok fon/banka uzun korelasyondaydı (equity koruması sat, \\(N^M=\\lambda N^E\\) mezzanine koruması al). Equity spread'leri fırladı, mezzanine spread'leri <b>düştü</b> → iki bacak da kaybettirdi; implied korelasyon çöktü. iTraxx Crossover 5y 330 → 475 bp, sonra 380'e geri. "
           "Yapısal açıklama: bankalar 1990'ların ortasından beri cash CDO mezzanine tranşları satmıştı (kısa mezzanine, bir kısmı hedge'siz); GM/Ford cash CDO'larda yaygın → bu açığı endekste mezzanine koruması <b>satarak</b> kapatmaya çalıştılar → mezzanine daha da daraldı; hedge fonlar equity'den çıkmak için equity koruması <b>aldı</b> → equity genişledi.",
         ex="Gauss kopula yapısal bir model değil, kalibrasyon aracı → açıklama sezgisel. Asya'da endeks tranşlama gelişmediği için etki sınırlı kaldı."),
    dict(id="c19-021", t="zorlayici", src=S + "571–593",
         q="Bölüm 19'u tek model denklemi ve tek cümleye indir.",
         a="\\(S_j=\\rho F+\\sqrt{1-\\rho^2}\\epsilon_j\\), \\(d_j=1\\{S_j\\lt\\Phi^{-1}(p_j)\\}\\), \\(D=\\sum d_j\\) → tranş spread'i \\(=(1-R)\\times\\)(tranşın vurulma olasılığı) genellemesi. "
           "Cümle: <b>Ortak faktör temerrütleri kümeler; implied korelasyon tranş fiyatlarını eşleyen ρ'dur; equity/mezz delta-nötr uzun korelasyon pozitif carry ve gamma kazandırır ama iGamma (tek isim şoku) ve korelasyon çöküşüne (Mayıs 2005) kısadır.</b>"),
    dict(id="c19-022", t="varyasyon", src=S + "573–575",
         q="Varyasyon: n = 3, p = %2, R = %40, bağımsız. Equity, mezzanine ve senior tranş spread'leri? ρ = 1'de?",
         a="\\(P(D\\ge1)=1-.98^3=.0588\\) → \\(c^e=.6\\times.0588\\approx\\)<b>%3.53</b>. \\(P(D\\ge2)=3(.0004)(.98)+.000008=.001184\\) → \\(c^m\\approx\\)<b>7.1 bp</b>. \\(P(D=3)=.000008\\) → \\(c^s\\approx\\)<b>0.05 bp</b>. ρ = 1: hepsi \\(.6\\times.02=\\)<b>%1.2</b>."),
    dict(id="c19-023", t="uygulama", src=S + "575–578",
         q="Haftalık uygulama: Python'da tek faktörlü Gauss kopula ile 125 isimlik homojen portföy (p = %2, R = %40) için 0–3%, 3–6%, 6–9%, 9–12% tranşlarının 1 yıllık beklenen kayıplarını ρ = 0.1, 0.3, 0.6 için hesapla. Equity ve senior'ın korelasyonla zıt hareketini ve mezzanine'in U-şeklini doğrula.",
         a="Açık uçlu. İpucu: koşullu temerrüt olasılığı \\(p(F)=\\Phi\\left(\\frac{\\Phi^{-1}(p)-\\rho F}{\\sqrt{1-\\rho^2}}\\right)\\), koşullu binom, F üzerinden sayısal integral; tranş kaybı \\(\\min(\\max(L-a,0),d-a)/(d-a)\\)."),
]
