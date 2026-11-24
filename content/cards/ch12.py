CHAPTER = {"no": 12, "title": "Temel teoremin uygulamaları: Monte Carlo, kalibrasyon, quanto", "pages": "345–371"}

_D = [0, 1, 2, 3, 4, 5]
_P1 = [1.09, 1.0937, 1.0965, 1.0981, 1.1085, 1.1060]
_P2 = [1.09, 1.0893, 1.0875, 1.0780, 1.0850, 1.092]
_P3 = [1.09, 1.0927, 1.08946, 1.0917, 1.086, 1.0710]
_LK = [i / 10 for i in range(0, 151)]

DIAGRAMS = {
    "c12_mc": ("payoff", {"title": "EUR/USD: 3 Monte Carlo yolu (dijital, K=1.091, H=1.08)",
        "xlabel": "Gün", "ylabel": r"$S_t$", "hline0": False, "ticks": True, "ylim": (1.035, 1.112), "legend": "lower left",
        "lines": [(_D, _P1, "Yol 1 → ITM, bariyere değmez"), (_D, _P2, "Yol 2 → ITM", "dashed"), (_D, _P3, "Yol 3 → OTM", "dotted"),
                  (_D, [1.091] * 6, "K = 1.091", "dashdot"), (_D, [1.08] * 6, "H = 1.08", "dashdot")]}),
    "c12_bdt": ("tree", {"title": "BDT Libor ağacı (kitap sonucu, p = ½)",
        "nodes": {"": "L0=5.26%", "u": "6.39%", "d": "4.73%", "uu": "11.8%", "ud": "7.9%", "du": "7.9%", "dd": "5.3%"},
        "cols": ["t0", "t1 (σ1=15%)", "t2 (σ2=20%)"]}),
    "c12_caplet": ("payoff", {"title": "Caplet ve floorlet payoff'u (ATM strike = forward oran)",
        "xlabel": "Libor (%)", "ylabel": "Payoff",
        "lines": [(_LK, [max(x - 6.5, 0) for x in _LK], "Caplet: N·max(L−K,0)·δ"), (_LK, [max(6.5 - x, 0) for x in _LK], "Floorlet: N·max(K−L,0)·δ", "dashed")],
        "marks": [(6.5, "K")]}),
}

S = "s. "
CARDS = [
    dict(id="c12-001", t="formul", src=S + "345 (denklem 1)",
         q="Bölüm 12'nin başlangıç denklemi nedir ve normalleştirici \\(Z_t\\) için neden T vadeli bono iyi bir adaydır?",
         a="\\[\\frac{C(S_t,t)}{Z_t}=E^{\\tilde P}_t\\left[\\frac{C(S_T,T)}{Z_T}\\right]\\]"
           "Pozitif durum fiyatları varken <b>birçok</b> \\(\\tilde P\\) bulunur, her biri bir normalleştirmeye bağlı; seçim kolaylık ve veri meselesi. "
           "\\(Z_T\\)'nin <b>sabit</b> olması istenir: T vadeli temerrütsüz bono \\(Z_T=1\\)."),
    dict(id="c12-002", t="atom", src=S + "345–346",
         q="Bölüm 12'de temel teoremin hangi üç uygulaması var? Kitap hangi uyarıyı yapar?",
         a="(1) <b>Monte Carlo</b>: (1)'deki beklentiyi büyük sayılar yasasıyla hesaplama (Avrupa tipi için doğrudan). "
           "(2) <b>Kalibrasyon</b>: model parametrelerini likit arbitrajsız fiyatlardan seçme (BDT). (3) <b>Quanto</b>: yerli ve yabancı risk-nötr ölçüler arası geçiş (kavramsal). "
           "Uyarı: bu bir genel bakış; Monte Carlo ve kalibrasyon karmaşık sayısal prosedürler, düz uygulama tatmin edici sonuç vermeyebilir."),
    dict(id="c12-003", t="formul", src=S + "346 (denklem 3–4)",
         q="Analitik yolla \\(C(S_t,t)\\) neden iki değişkenli bir integral gerektirir ve bu nasıl basitleşir?",
         a="\\[C(S_t,t)=Z_t\\int\\int\\frac{C(S_T,T)}{Z_T}\\tilde f(S_T,Z_T)\\,dS_TdZ_T\\]"
           "\\(Z_T\\) rassal ve \\(S_T\\) ile korelasyonlu olabilir → <b>ortak</b> yoğunluk. \\(Z_t\\) T vadeli bono seçilirse \\(Z_T=1\\) ve \\(\\tilde f\\) tek değişkenli olur. Yine de çoğu zaman kapalı form yok → sayısal (Monte Carlo ya da PDE)."),
    dict(id="c12-004", t="formul", src=S + "347 (denklem 5–7)",
         q="Monte Carlo'nun temel fikri: \\(X\\sim N(\\mu,\\sigma)\\) için \\(E^P[g(X)]\\) nasıl hesaplanır?",
         a="Analitik: \\(\\int g(x)\\frac{1}{\\sqrt{2\\pi\\sigma^2}}e^{-\\frac{(x-\\mu)^2}{2\\sigma^2}}dx\\) (kapalı form varsa). "
           "Kolay yol: doğru dağılımdan bağımsız \\(N\\) replika çek, <b>büyük sayılar yasası</b>: \\[\\frac1N\\sum_{i=1}^Ng(x_i)\\to E^P[g(X)]\\] Yeter koşul \\(E^P[g(X)]\\lt\\infty\\)."),
    dict(id="c12-005", t="formul", src=S + "347–348 (denklem 8–9)",
         q="Monte Carlo fiyatlamasında kullanılan normalleştirici nedir? \\(r\\) rassalsa ne değişir?",
         a="Birikim hesabı \\(B_t=e^{\\int_0^tr_udu\\,}\\): \\(\\frac{S_t}{B_t}=E^{\\tilde P}_t[\\frac{S_T}{B_T}]\\). "
           "\\(r_t\\) rassalsa \\(S_T,B_T\\) için <b>ortak</b> dinamikleri tanımlayan bir model kurup ikisinin replikalarını birlikte çekmek gerekir; basit durumda r sabit."),
    dict(id="c12-006", t="formul", src=S + "348 (denklem 10–16)",
         q="Sabit faizle Avrupa call'unu Monte Carlo ile fiyatlamanın dört adımını yaz.",
         a="\\(C(t)=e^{-r(T-t)}E^{\\tilde P}_t[\\max(S_T-K,0)]\\). Ayrıklaştırılmış risk-nötr dinamik: \\(S_{t+\\Delta}=(1+r\\Delta)S_t+\\sigma S_t\\Delta W_t\\), \\(\\Delta W\\sim N(0,\\Delta)\\). "
           "(1) Δ seç, normal rassal sayılar üret. (2) Dinamikle N terminal değer \\(S^j_T\\) bul. (3) \\(C(T)^j=\\max(S^j_T-K,0)\\). (4) \\[C(t)=e^{-r(T-t)}\\frac1N\\sum_jC(T)^j\\]"
           "Drift'te r, \\(\\tilde P\\) kullanıldığı için."),
    dict(id="c12-007", t="formul", src=S + "349 (denklem 17–25)", img="c12_mc",
         q="Örnek: EUR/USD call, K = 1.095, S0 = 1.09, σ = %10, r = %2, r_f = %3, T = 5 gün, Δ = 1 gün, N = 3 yol. Sadece 1. yol ITM (payoff .011). Prim?",
         a="\\[C=e^{-.02\\cdot5/365}\\cdot\\tfrac13(.011+0+0)=.0037\\]"
           "Dikkat: drift \\((r-r_f)S\\Delta\\), hisse gibi \\(rS\\Delta\\) değil; döviz yabancı faiz kazanır. Bu kadar az yol gerçek hayatta kullanılmaz.",
         ex="Kitaptaki rassal sayılar (19)–(21) ile (22)'yi koşunca yollar tablodakiyle tutmuyor (ör. 1. yol 5. gün 1.1129 çıkıyor, tabloda 1.1060). Sonuç tablodaki yollarla tutarlı; hesaplanan .00367 ≈ .0037."),
    dict(id="c12-008", t="formul", src=S + "350–351 (denklem 26–34)",
         q="Döviz kuru için risk-nötr drift neden \\(r-r_f\\)? Durum fiyatlarıyla türet.",
         a="Yabancı para bir interbank mevduattır ve yabancı faiz kazanır (hisse temettüsü gibi). \\(S_t=\\sum(1+r_f\\Delta)S^i_TQ_i\\); \\(\\tilde p_i=(1+r\\Delta)Q_i\\) ile"
           "\\[\\frac{1+r\\Delta}{1+r_f\\Delta}=E^{\\tilde P}_t\\left[\\frac{S_T}{S_t}\\right]\\approx1+(r-r_f)\\Delta\\]"
           "→ \\(dS_t=(r-r_f)S_tdt+\\sigma S_tdW_t\\). r, r_f stokastikse faiz dinamikleri de modellenmeli."),
    dict(id="c12-009", t="formul", src=S + "351–352 (denklem 35–42)",
         q="Dijital (binary) FX call'u (S_T > K ise yerli para cinsinden R öder) Monte Carlo ile nasıl fiyatlanır?",
         a="\\[C(t)=Re^{-r(T-t)}E^{\\tilde P}_t[I_{\\{S_T\\gt K\\}}]=Re^{-r(T-t)}\\text{Prob}(S_T\\gt K)\\approx e^{-r(T-t)}R\\frac mN\\]"
           "m = K'nın üstünde biten yol sayısı. Monte Carlo burada risk-nötr bir <b>olasılığı</b> hesaplar. Drift faiz farkı, ama <b>iskonto sadece yerli faizle</b>."),
    dict(id="c12-010", t="atom", src=S + "352–354 (denklem 43–47)",
         q="Örnek: aynı parametreler, dijital call K = 1.091, \\$100 öder; sonra H = 1.08 knock-out bariyeri eklenir. İki fiyat?",
         a="Vanilya dijital: 3 yoldan 2'si 1.091'in üstünde → \\(e^{-.02\\cdot5/365}\\cdot\\frac23\\cdot100\\)=<b>\\$66.6</b>. "
           "Knock-out: ayrıca yol hiç 1.08'in altına düşmemeli → sadece 1 yol → <b>\\$33.3</b>. Bariyerli daha ucuz; vanilyada yalnız terminal değer, bariyerde <b>tüm yol</b> gerekir."),
    dict(id="c12-011", t="atom", src=S + "352–353",
         q="Path dependency Monte Carlo'yu nasıl değiştirir?",
         a="Vanilyada yolun sadece T değeri kullanılır. Ara ödemeler ya da bariyer gibi kısıtlar varsa (ör. down-and-out call: \\(S_u\\lt H\\) oldu mu?) <b>tüm yol</b> kontrol edilmeli; bu varlıklar path-dependent."),
    dict(id="c12-012", t="formul", src=S + "354 (denklem 48–50)",
         q="Ayrıklaştırma yanlılığı (discretization bias) nedir? Geometrik süreçte nasıl önlenir?",
         a="\\(S_{t+\\Delta}=(1+r\\Delta)S_t+\\sigma S_t\\Delta W_t\\) sürekli zaman dinamiğinin yalnızca yaklaşımıdır. Geometrik SDE'nin kapalı çözümü var:"
           "\\[S_T=S_{t_0}e^{r(T-t_0)-\\frac12\\sigma^2(T-t_0)+\\sigma(W_T-W_{t_0})}\\]"
           "\\(W_T-W_{t_0}\\sim N(0,T-t_0)\\) çekerek <b>tam</b> replikalar elde edilir. Ortalamaya dönen modelde de kapalı form var; genelde ayrıklaştırma yanlılık içerebilir."),
    dict(id="c12-013", t="atom", src=S + "354",
         q="Gerçek hayatta Monte Carlo'nun üç geliştirme alanı nedir?",
         a="(1) Bilgisayarla rassal sayıların nasıl seçileceği. (2) En kısa sürede en yüksek doğruluk için sistemi 'kandırma'. (3) Verilen çekiliş sayısında hesaplanan fiyatların <b>varyansını azaltma</b>."),
    # ---------- calibration ----------
    dict(id="c12-014", t="atom", src=S + "354–355",
         q="Kalibrasyon nedir? BDT modeli hangi üç adımı izler?",
         a="Model parametrelerini, gözlenen arbitrajsız benchmark fiyatları model tarafından <b>yeniden üretilecek</b> şekilde seçmek. "
           "BDT (spot oran \\(r_t\\) yollarını kalibre eder): (1) Benchmark sıfır kuponlu bono fiyatları ve volatiliteler (cap/floor ya da swaption'dan) alınır. (2) Bunlardan ilgili değişkenin arbitrajsız dinamikleri çıkarılır. (3) <b>Diğer</b> faize duyarlı menkuller bu dinamiklerle fiyatlanır."),
    dict(id="c12-015", t="formul", src=S + "355–356 (denklem 56–64)",
         q="Temel teoremden BDT için bono fiyatlama fonksiyonlarını türet.",
         a="1 yıllık Libor mevduatının \\(t_3\\) getirisi \\([(1+L_{t_0})(1+L_{t_1})(1+L_{t_2})]_i\\); ikinci satır \\(B(t_0,t_3)=\\sum Q_i\\). \\(\\tilde p_i=[\\cdots]_iQ_i\\) ile"
           "\\[B(t_0,t_3)=E^{\\tilde P}_{t_0}\\left[\\frac{1}{(1+L_{t_0})(1+L_{t_1})(1+L_{t_2})}\\right]\\]"
           "benzer şekilde \\(B(t_0,t_1)=\\frac{1}{1+L_{t_0}}\\) (zaten bilinir), \\(B(t_0,t_2)=E^{\\tilde P}[\\frac{1}{(1+L_{t_0})(1+L_{t_1})}]\\)."),
    dict(id="c12-016", t="atom", src=S + "357 (denklem 65–70)",
         q="3 dönemli BDT ağacında kaç denklem ve kaç bilinmeyen var? Fark nasıl kapatılır?",
         a="Denklem: 3 bono fiyatı + 2 volatilite (\\(\\sigma_0=0\\), \\(L_{t_0}\\) zaten gözlenmiş) = <b>5</b>. Bilinmeyen: \\(L_0,L^u_1,L^d_1,L^{uu}_2,L^{ud}_2,L^{du}_2,L^{dd}_2\\) = <b>7</b>. "
           "İki ek kısıt: volatilite sadece zamana bağlı → \\(L^{uu}_2L^{dd}_2=L^{ud}_2L^{du}_2\\); ağaç birleşir → \\(L^{uu}_2L^{dd}_2=(L^{ud}_2)^2\\)."),
    dict(id="c12-017", t="formul", src=S + "357–358 (denklem 71–80)",
         q="p = ½ binom ağacında Libor'un yüzde volatilitesini düğüm değerlerinden türet.",
         a="\\(\\text{Var}(L_i|u)=E[(\\ln L_i-\\overline{\\ln L_i})^2]\\), \\(\\overline{\\ln L}=\\frac12[\\ln L^{uu}+\\ln L^{ud}]\\) →"
           "\\[\\sigma^u_i=\\frac12\\ln\\frac{L^{uu}_i}{L^{ud}_i},\\quad\\sigma^d_i=\\frac12\\ln\\frac{L^{du}_i}{L^{dd}_i}\\]"
           "Yüzde volatilite, çünkü cap/floor piyasası volatiliteyi böyle kote eder. p = ½ ilk bakışta güçlü görünse de kısıt değil."),
    dict(id="c12-018", t="formul", src=S + "359–360 (denklem 81–94, Şekil 12-1)", img="c12_bdt",
         q="BDT örneği: B(t0,t1) = .95, B(t0,t2) = .90, B(t0,t3) = .83, σ1 = %15, σ2 = %20. Ağacı nasıl çözersin, sonuç?",
         a="Sistem özyinelemeli ama doğrusal değil → ileri doğru, nonlinear (hill-climbing) çözüm: önce \\(L_0=1/.95-1\\), sonra \\(B_2\\) ve \\(\\frac12\\ln(L^u_1/L^d_1)=.15\\) ile \\(L^u_1,L^d_1\\), sonra son üç bilinmeyen. "
           "Sonuç: \\(L_0\\)=5.26%, \\(L^u_1\\)=6.39%, \\(L^d_1\\)=4.73%, \\(L^{uu}_2\\)=11.8%, \\(L^{ud}_2=L^{du}_2\\)=7.9%, \\(L^{dd}_2\\)=5.3%. Her dört yol eşit olasılıklı (¼).",
         ex="Metinde (53)–(55) .95/.87/.79 yazıyor ama sonuç Şekil 12-1'deki .95/.90/.83 ile tutuyor (.87/.79 ile L1u ≈ 10.6% çıkar). B3 = .83 ile tam çözüm t2'de ≈ 12.2/8.2/5.5%; kitabın ağacı B3 ≈ .832'ye karşılık geliyor."),
    dict(id="c12-019", t="atom", src=S + "360",
         q="Arbitrajsız BDT ağacının üç kullanımı nedir?",
         a="(1) Libor üzerine opsiyon sepetleri: <b>cap ve floor</b>'lar (çok likit). (2) <b>Swap</b> ve ilgili türevler. (3) <b>Forward</b> cap, floor ve swap'lar."),
    dict(id="c12-020", t="diyagram", src=S + "361 (Şekil 12-2, 12-3)", img="c12_caplet",
         q="Caplet ve floorlet payoff'larını çiz. Cap nedir? ATM strike nedir?",
         a="Caplet: belirli bir \\(L_{t_i}\\) üzerine opsiyon; Libor cap oranı \\(L_K\\)'nın üstüne çıkarsa alıcı tazmin edilir, eğim \\(N\\delta\\). Vade \\(t_i\\), ödeme \\(t_{i+1}\\); alıcının faiz maliyetini 'tavanlar'. "
           "Ardışık caplet'ler \\(L_{t_i},\\dots,L_{t_{i+\\tau}}\\) → τ dönemli <b>cap</b>. ATM caplet/floorlet strike = o dönemin forward oranı."),
    dict(id="c12-021", t="formul", src=S + "362 (denklem 95–98)",
         q="BDT ağacıyla caplet'i fiyatla: N = \\$1M, L_K = %6.5, L_{t2} gözlenir, ödeme t3. Neden iskonto faktörleri beklentinin dışına alınamaz?",
         a="\\[C(t_0)=E^{\\tilde P}_{t_0}\\left[\\frac{N\\max(L_{t_2}-L_K,0)}{(1+L_{t_0})(1+L_{t_1})(1+L_{t_2})}\\right]\\]"
           "4 yoldan 3'ü ITM: \\(.25[\\frac{53000}{1.0526\\cdot1.0639\\cdot1.118}+\\frac{14000}{1.0526\\cdot1.0473\\cdot1.079}+\\frac{14000}{1.0526\\cdot1.0639\\cdot1.079}]\\) ≈ <b>\\$16,4–16,6 bin</b>. "
           "İskonto faktörleri <b>rassal</b>; birleşen orta düğüm aynı \\(L_2\\)'yi verse de iki orta yolun ortalama faizi farklı → farklı iskonto.",
         ex="Kitap orta yollar için 14,400 kullanıp \\$16,587 buluyor; 7.9% − 6.5% = 1.4% → 14,000 olmalı, bu durumda ≈ \\$16,422."),
    dict(id="c12-022", t="atom", src=S + "362–363",
         q="BDT modelinin varsayımları ve neden basit olmasına rağmen tercih edildiği?",
         a="Varsayımlar: <b>tek faktör</b> (kısa oran tek belirleyici → bono fiyatları tam korelasyonlu); limitte lognormal faizler; vergi ve işlem maliyeti yok; veri arbitrajsız. "
           "Forward Libor Modeli'ne kadar tercih edildi: (1) az parametre → az hata; (2) trader zayıflıklara göre ayar yapmayı öğrenir; (3) zayıflıkları bilinen, denenmiş basit model, geçmişi olmayan karmaşık modelden iyi olabilir (Black-Scholes da öyle)."),
    dict(id="c12-023", t="atom", src=S + "363",
         q="Gerçek dünyada BDT örneğine hangi üç ekleme gerekir?",
         a="(1) <b>Gün sayımı</b> kuralları düzeltilmeli. (2) <b>Settlement</b> t = 2'de yapılıyorsa t = 3'ten t = 2'ye ek iskonto. (3) Piyasada tek caplet değil, birden çok caplet'ten oluşan <b>cap</b>'ler fiyatlanır."),
    # ---------- quantos ----------
    dict(id="c12-024", t="formul", src=S + "363–364 (denklem 99–106)",
         q="Quanto forward'ın problemi nedir? Üç varlıklı durum fiyatı sistemini kur.",
         a="\\(V(t_0)=e^{-r(T-t_0)}E^{\\tilde P}_{t_0}x_{t_0}[S^*_T-F_{t_0}]=0\\) → \\(F_{t_0}=E^{\\tilde P}_{t_0}[S^*_T]\\): yabancı para cinsinden \\(S^*\\)'ın <b>yerli</b> ölçü altında beklentisi (Q'lar yerli para cinsinden). "
           "Satırlar: yerli birikim (1 → \\(1+r(T-t_0)\\)), yabancı birikim (\\(x_{t_0}\\) → \\(x^i_T[1+r^*(T-t_0)]\\)), yabancı hisse (\\(x_{t_0}S^*_{t_0}\\) → \\(x^i_TS^{*i}_T\\)). "
           "Buradan \\(x_{t_0}S^*_{t_0}=\\frac{E^{\\tilde P}[x_TS^*_T]}{1+r(T-t_0)}\\) ve \\(x_{t_0}=\\frac{1+r^*(T-t_0)}{1+r(T-t_0)}E^{\\tilde P}[x_T]\\)."),
    dict(id="c12-025", t="formul", src=S + "365 (denklem 107–115)",
         q="Kovaryans özdeşliğiyle quanto forward fiyatını türet. Quanto özelliğinin değeri korelasyona nasıl bağlı?",
         a="\\(E[S^*_T]=\\frac{E[S^*_Tx_T]-\\text{Cov}(S^*_T,x_T)}{E[x_T]}\\), \\(\\text{Cov}=\\rho\\sigma_x\\sigma_s x_{t_0}S^*_{t_0}(T-t_0)\\) →"
           "\\[F_{t_0}\\cong[1+(r^*-\\rho\\sigma_x\\sigma_s)(T-t_0)]S^*_{t_0},\\quad V_{t_0}=e^{-r(T-t_0)}e^{(r^*-\\rho\\sigma_x\\sigma_s)(T-t_0)}x_{t_0}S^*_{t_0}\\]"
           "ρ > 0: quanto özelliği <b>negatif</b> değerli (hisse yükselince döviz de yükselir; quanto bu fırsatı yok eder → quanto varlık ucuz). ρ < 0: pozitif. ρ = 0: sıfır."),
    dict(id="c12-026", t="formul", src=S + "366 (denklem 116–123)",
         q="\\(B_t\\) normalleştirmesi altında döviz kurunun risk-nötr drift'ini martingale koşulundan türet.",
         a="Yabancı birikim hesabı işlem gören bir varlık; yerli değeri \\(x_tB^*_t\\). \\(\\frac{x_tB^*_t}{B_t}\\) martingale → drift sıfır:"
           "\\(\\frac{x_tB^*_t}{B_t}[\\mu_x+r^*-r]dt=0\\) → \\(\\mu_x=r-r^*\\):"
           "\\[dx_t=(r-r^*)x_tdt+\\sigma_xx_tdW^1_t\\]"
           "(x doğrusal girdiği için Itô'nun ikinci derece terimleri sıfır; \\(B_t\\) deterministik.)"),
    dict(id="c12-027", t="formul", src=S + "367 (denklem 124–129)",
         q="Yabancı hissenin yerli risk-nötr ölçü altındaki drift'ini türet.",
         a="\\(\\frac{x_tS^*_t}{B_t}\\) martingale; Itô ile çapraz terim \\(dx_tdS^*_t=\\rho\\sigma_x\\sigma_sx_tS^*_tdt\\):"
           "\\(\\frac{x_tS^*_t}{B_t}[(r-r^*)+\\mu_s-r+\\rho\\sigma_x\\sigma_s]=0\\) → \\(\\mu_s=r^*-\\rho\\sigma_x\\sigma_s\\):"
           "\\[dS^*_t=(r^*-\\rho\\sigma_x\\sigma_s)S^*_tdt+\\sigma_sS^*_tdW^2_t,\\quad E^{\\tilde P}_t[S^*_T]=e^{(r^*-\\rho\\sigma_x\\sigma_s)(T-t)}S^*_t\\]"
           "Burada faizler sürekli bileşik; önceki bölümde dönemsel."),
    dict(id="c12-028", t="formul", src=S + "367–368 (denklem 130–140)",
         q="Quanto PDE'sini yaz ve quanto forward \\(V=q(t)S^*_t\\) için çöz.",
         a="\\(V(t)=x_tV(S^*_t,t)\\) (\\(x_t\\) kontratta sabitlenen kur), \\(V/B_t\\) martingale:"
           "\\[V_t+(r^*-\\rho\\sigma_x\\sigma_s)S^*V_s+\\tfrac12V_{ss}\\sigma_s^2S^{*2}-rV=0,\\quad V(T)=x_tV(S^*_T,T)\\]"
           "\\(V_t=\\dot qS^*\\), \\(V_s=q\\), \\(V_{ss}=0\\) → ODE \\(\\dot q+(r^*-\\rho\\sigma_x\\sigma_s-r)q=0\\), \\(V(T)=x_tS^*_T\\) → \\(q(t)=x_te^{(r^*-\\rho\\sigma_x\\sigma_s)(T-t)}\\).",
         ex="ODE'yi çözünce \\(q(t)=x_te^{(r^*-\\rho\\sigma_x\\sigma_s-r)(T-t)}\\) çıkıyor; kitabın (140)'ı −r'yi atlıyor. −r'li hali (115)'teki bugünkü değerle tutarlı; −r'siz hali forward fiyatı (113)."),
    dict(id="c12-029", t="formul", src=S + "368–369 (denklem 141–149)",
         q="Quanto call formülünü yaz. Hangi 'hile' ile Black-Scholes'tan elde edilir?",
         a="\\(V_T=x_t\\max[S^*_T-K^*,0]\\):"
           "\\[C(t)=x_t[S^*_te^{(r^*-r-\\rho\\sigma_x\\sigma_s)(T-t)}N(b_1)-K^*e^{-r(T-t)}N(b_2)]\\]"
           "\\(b_1=\\frac{\\ln(S^*/K^*)+(r^*-\\rho\\sigma_x\\sigma_s+.5\\sigma_s^2)(T-t)}{\\sigma_s\\sqrt{T-t}}\\), \\(b_2=b_1-\\sigma_s\\sqrt{T-t}\\). "
           "Hile: PDE'yi sabit temettü getirili BS PDE'si \\(V_t+(r-Q)SV_s+\\dots-rV=0\\) gibi yaz, \\(Q=r-r^*+\\rho\\sigma_x\\sigma_s\\) temettü getirisi say. Değer yerli para cinsinden."),
    dict(id="c12-030", t="atom", src=S + "369",
         q="Quanto nasıl hedge edilir? Modelin gerçek hayattaki üç zayıf varsayımı?",
         a="Dinamik hedge: dayanak yabancı varlık + yabancı para (daha iyisi FX forward) + yerli borç/alacak; ağırlıklar quanto değer değişimini replike edecek şekilde ayarlanır; hedge ayarlamalarının kâr/zararı quanto prim/iskontosunun temeli. "
           "Varsayımlar: (1) lognormal (geometrik) süreçler, (2) sabit korelasyon ve volatilite, (3) kur stokastikken sabit faizler. Kur-risk faktörü korelasyonları özellikle <b>istikrarsız</b> → model kavramsal, gerçek quanto fiyatlama algoritması değil."),
    dict(id="c12-031", t="zorlayici", src=S + "345–370",
         q="Bölüm 12'yi tek cümleye indir: bu yöntemlere ne zaman ihtiyaç duyulur?",
         a="<b>Statik replikasyon mümkün olmadığında</b> (mark-to-market ya da yeni ürün), arbitrajsız fiyat şirket içinde hesaplanmalı: \\(C/Z=E^{\\tilde P}[C_T/Z_T]\\) beklentisini Monte Carlo ile hesapla, \\(\\tilde P\\)'yi likit fiyatlara kalibre et (BDT), ölçü değişimiyle drift'leri bul (quanto: \\(r^*-\\rho\\sigma_x\\sigma_s\\))."),
    dict(id="c12-032", t="varyasyon", src=S + "352–354",
         q="Varyasyon: Dijital örnekte bariyeri H = 1.085'e çıkarırsan knock-out dijital fiyatı ne olur? (Yollar: 1. yol min 1.09, 2. yol min 1.078, 3. yol OTM.)",
         a="1. yol 1.085'in altına hiç düşmüyor ve 1.091 üstünde bitiyor; 2. yol zaten 1.08'in altına inmiş → knock-out. Yine 1/3 → \\$33.3. Bariyer, 1. yolun minimumu (1.09) üstüne çıkarsa (H = 1.0905 gibi) fiyat sıfır."),
    dict(id="c12-033", t="uygulama", src=S + "348–352",
         q="Haftalık uygulama: USD/TRY için 10.000 yollu bir Monte Carlo yaz (Python). Drift \\(r_{TRY}-r_{USD}\\), iskonto TRY faiziyle. Bir ATM vanilya call ve bir dijital call fiyatla; kapalı form BS (Garman-Kohlhagen) ile karşılaştır.",
         a="Açık uçlu. Kontrol: dijital ≈ \\(e^{-r(T-t)}N(d_2)\\). TRY faizi USD'den çok yüksekse risk-nötr drift güçlü pozitif → forward kur spotun belirgin üstünde. Faiz ve volatiliteyi güncel TCMB/piyasa verisinden al."),
    dict(id="c12-034", t="uygulama", src=S + "354–362",
         q="Haftalık uygulama: TL sıfır kupon eğrisinden (DİBS getirileri) 3 noktalı bono fiyatı ve varsayımsal cap volatiliteleriyle mini BDT ağacı kalibre et; TLREF'e endeksli bir caplet'i fiyatla.",
         a="Açık uçlu. Adımlar: B(0,1), B(0,2), B(0,3) → L0, sonra (L1u, L1d), sonra t2 düğümleri (scipy fsolve). Gerçek dünya düzeltmeleri: gün sayımı, settlement gecikmesi. Cap volatilitesi kotası yoksa varsayımı açıkça yaz."),
]
