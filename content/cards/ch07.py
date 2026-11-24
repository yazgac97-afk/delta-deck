CHAPTER = {"no": 7, "title": "Dinamik replikasyon ve sentetikler", "pages": "177–201"}

T4 = [(0, "$t_0$"), (1, "$t_1$"), (2, "$t_2$"), (3, "$t_3$")]

DIAGRAMS = {
    "c07_fra_static": ("eq", [
        {"title": r"$(1+f_{t_0}\delta)$ adet 3 dönemlik tahvil al", "dates": T4, "flows": [
            (0, -0.6, r"$-B(t_0,t_3)(1+f\delta)$"), (3, +0.9, r"$+100(1+f\delta)$")]},
        {"title": "2×3 forward kredi: t2'de 100 borçlan", "dates": T4, "flows": [
            (2, +0.7, "+100"), (3, -0.9, r"$-100(1+f\delta)$")]},
        {"title": "Sentetik 2 dönemlik tahvil", "dates": T4, "flows": [
            (0, -0.6, r"$-B(t_0,t_2)$"), (2, +0.7, "+100")]},
    ], ["+", "="]),
    "c07_rate_tree": ("tree", {"title": "Spot faiz ağacı (birikim hesabı B_t)",
        "nodes": {"": "10%\n1.00", "u": "8%\n1.10", "d": "15%\n1.10", "uu": "6%\n1.188", "ud": "9%\n1.188", "du": "12%\n1.265", "dd": "18%\n1.265"},
        "cols": ["j=0", "j=1", "j=2"]}),
    "c07_bond3_tree": ("tree", {"title": "3 dönemlik tahvil B(j,3)",
        "nodes": {"": "72", "u": "85", "d": "75", "uu": "94.3", "ud": "91.7", "du": "89.3", "dd": "84.7"},
        "cols": ["j=0", "j=1", "j=2 (j=3'te 100)"]}),
    "c07_bond2_tree": ("tree", {"title": "Replike edilen 2 dönemlik tahvil B(j,2)",
        "nodes": {"": "81.14", "u": "92.6", "d": "86.9", "uu": "100", "ud": "100", "du": "100", "dd": "100"},
        "cols": ["j=0", "j=1", "j=2"]}),
    "c07_stock_tree": ("tree", {"title": "Hisse ve call (K=100) ağacı: S / C",
        "nodes": {"": "100 / 21.5*", "u": "140 / 47.4", "d": "80 / 0", "uu": "160 / 60", "ud": "142 / 42", "du": "100 / 0", "dd": "84 / 0"},
        "cols": ["j=0", "j=1", "j=2"]}),
}

S = "s. "
CARDS = [
    dict(id="c07-001", t="atom", src=S + "177",
         q="Statik replikasyon neden her zaman mümkün değildir? (dört neden)",
         a="(1) Kontrat denklemindeki sağ taraf enstrümanlarının piyasası <b>olmayabilir</b>. (2) Varsa bile <b>likit olmayabilir</b> → bileşen fiyatları toplanarak orijinal fiyat elde edilemez; benzer ama özdeş olmayan likit varlıklarla periyodik ayar gerekir. "
           "(3) Hedef varlık çok <b>doğrusal olmayabilir</b> (opsiyonlar dışbükey → dinamik hedge). (4) Değerlemeyi belirleyen <b>parametreler değişebilir</b>."),
    dict(id="c07-002", t="atom", src=S + "178",
         q="Dinamik replikasyon statik replikasyonla nasıl ilişkilidir? Ne zaman 'tam' çalışır?",
         a="Aynı genel ilkeler + periyodik yeniden dengeleme; statiğin genellemesi (statik, özel bir durum). Sadece sürekli zamanda, sonsuz küçük yeniden dengelemeyle tam çalışır; işlem maliyetleri ve fiyat sıçramalarıyla bozulur. "
           "Kesikli zamanda bir yaklaşım, ama birçok önemli enstrümanın fiyatlama ve hedge'inin temeli."),
    dict(id="c07-003", t="kullanim", src=S + "178",
         q="San Francisco'lu varlık yöneticisi örneği: neden opsiyonu dealer'dan almak yerine dinamik olarak replike ediyor?",
         a="Sentetik tahvil opsiyonlarıyla yatırımcıya garantili minimum getiri (anapara koruma) + sınırsız yukarı katılım sunuyor. Model her gün bir hedge oranı (delta) veriyor. "
           "Bir 'dealer yaklaşımı': opsiyonu piyasadan almak yerine kendisi <b>daha ucuza</b> üretiyor."),
    dict(id="c07-004", t="atom", src=S + "178–179",
         q="Statik sentetiklerin iki önemli özelliği nedir?",
         a="(1) Pozisyonlar t'de alındıktan sonra, piyasa riskleri değişse bile vadeye kadar <b>miktarlar hiç değiştirilmez</b> → ek nakit girişi/çıkışı yok. "
           "(2) Amaç vadedeki akışları eşlemek; ara nakit hareketi olmadığı için t anındaki değerler de eşleşir."),
    dict(id="c07-005", t="atom", src=S + "180",
         q="Bölümün basit ortamı nedir? Sadece hangi iki likit enstrüman var?",
         a="(1) Tek dönemlik borç verme/alma, birikim hesabı (savings account): \\(B_{t_n}=(1+L_{t_0}\\delta)\\cdots(1+L_{t_{n-1}}\\delta)\\). "
           "(2) Risksiz iskontolu tahvil \\(B(t,T)\\). FX, faiz forward'ı ve uzun vadeli mevduat piyasası yok. Gerçekçi değil (belki gecelik piyasası ve tek on-the-run tahvili olan bazı gelişmekte olan piyasalar hariç), ama yöntemi göstermek için ideal."),
    dict(id="c07-006", t="atom", src=S + "181–182 (denklem 4–5)",
         q="İki dönemlik tahvili sadece birikim hesabını roll ederek replike etmenin iki sorunu nedir?",
         a="(1) \\(L_{t_1}\\) t<sub>0</sub>'da bilinmiyor → t<sub>2</sub>'de 100 için yatırılacak tutar \\(\\frac{100}{(1+L_{t_0}\\delta)(1+L_{t_1}\\delta)}\\) bilinmiyor. "
           "(2) Tahminle yatırıp t<sub>1</sub>'de \\(\\Delta B\\) ekle/çıkar dersen <b>nakit girişi/çıkışı</b> gerekir → portföy self-financing değil, hedge için işe yaramaz ve gerçek maliyet t<sub>0</sub>'da bilinmez (fiyatlama kusurlu)."),
    dict(id="c07-007", t="denklem", src=S + "182–183 (Şekil 7-4)", img="c07_fra_static",
         q="Forward piyasası olsaydı 2 dönemlik tahvil 3 dönemlik tahvil ile <b>statik</b> olarak nasıl replike edilirdi? Uzun tahvil tek başına neden yetmez?",
         a="Uzun tahvilin T<sub>3</sub>'te 'fazladan' 100'lük bir akışı var. Çözüm: \\((1+f_{t_0}\\delta)\\) adet B(t<sub>0</sub>,T<sub>3</sub>) al + t<sub>2</sub>'de 100'lük 2×3 forward kredi → T<sub>3</sub> akışları götürür. "
           "Ama bu forward/FRA piyasasının varlığını ve likiditesini varsayar; yoksa tek yol dinamik replikasyon."),
    dict(id="c07-008", t="formul", src=S + "183–184 (denklem 9–11)",
         q="'Ad hoc' sentetik: hedef \\(S^1=f(x)\\), araçlar \\(S^2=g(x)\\), \\(S^3=h(x)\\). Ağırlıklar nasıl seçilir, eksiği ne?",
         a="\\[S^1=\\theta_2S^2+\\theta_3S^3,\\qquad \\frac{\\partial S^1}{\\partial x}=\\theta_2\\frac{\\partial S^2}{\\partial x}+\\theta_3\\frac{\\partial S^3}{\\partial x}\\]"
           "Değer ve birinci dereceden duyarlılık eşlenir. Eksik: zamanla genelde <b>nakit girişi/çıkışı</b> gerekir → sentetik şartını bozar; yine de pratikte işe yarayabilir."),
    dict(id="c07-009", t="formul", src=S + "184–185 (denklem 12–22)",
         q="İmmünizasyon örneği: eğri %8'de düz, paralel kayma. 2 yıllık tahvili (85.73) 3 yıllık (79.38) ve 6 aylık (96.23) ile fonla. Denklemler ve sonuç?",
         a="Türevler: \\(\\partial B_{.5}/\\partial y=-44.55\\), \\(\\partial B_2/\\partial y=-158.77\\), \\(\\partial B_3/\\partial y=-220.51\\). "
           "\\(\\theta_1 79.38+\\theta_2 96.23=85.73\\); \\(\\theta_1 220.51+\\theta_2 44.55=158.77\\) → \\(\\theta_1\\approx0.65\\) (3 yıllık), \\(\\theta_2\\approx0.36\\) (6 aylık). "
           "Bu miktarları <b>açığa satarak</b> 2 yıllık tahvil fonlanır ve pozisyon y'deki küçük değişimlere duyarsız ('immünize') olur.",
         ex="Kitabın metni 0.65'i 6 aylık, 0.36'yı 3 yıllık tahvile atfediyor; denklemlere göre θ₁ = 0.65 3 yıllık tahvilin ağırlığı. Kendin çöz."),
    dict(id="c07-010", t="atom", src=S + "185–186",
         q="İmmünizasyon neden sadece yaklaşık bir sentetiktir?",
         a="(1) İkinci ve üst derece duyarlılıklar eşlenmedi → y değiştikçe ağırlıklar yeniden hesaplanmalı. (2) Bu ayarlamalar normalde <b>nakit girişi/çıkışı</b> gerektirir, self-financing değil. "
           "(3) Eğri kaymaları nadiren paraleldir; üç tahvilin getirisi farklı değişince birinci derece eşitlik de bozulur."),
    dict(id="c07-011", t="atom", src=S + "186",
         q="İki dönemlik tahvili \\(B_t\\) ve \\(B(t,T_3)\\) ile dinamik replike etmenin fikri nedir? Neden çalışır?",
         a="t<sub>1</sub>'de bir enstrümanın ayarlaması için gereken nakit diğerinin ayarlamasından gelsin; <b>net nakit girişi/çıkışı olmasın</b>, T<sub>2</sub>'de değer 100 olsun. "
           "Çalışır çünkü \\(B_{t_1}\\) ve \\(B(t_0,T_3)\\) aynı bilinmeyen \\(L_{t_1}\\)'e bağlı ve değerleme formülleri biliniyor → korelasyonlar birbirine karşı kullanılır. Başlangıç maliyeti = arbitrajsız değer."),
    dict(id="c07-012", t="atom", src=S + "186",
         q="Dinamik replikasyonun üç ilkesi nedir?",
         a="(1) Menkulün ömrü boyunca temettü/ara ödeme olmamalı; replike eden portföy <b>son akışları</b> tam eşlemeli. "
           "(2) Süreç boyunca <b>net nakit girişi/çıkışı olmamalı</b>; başta yatırılan nakit stratejinin gerçek maliyeti. (3) Sentetik ile hedefin <b>kredi riskleri</b> aynı olmalı."),
    dict(id="c07-013", t="atom", src=S + "186–187 (Şekil 7-5)",
         q="Avrupa tipi call'ı tanımla; vadeden önceki değeri neden payoff'tan farklı? Hisse ile neden replike edilebilir?",
         a="Dayanağı K fiyatından T'de alma hakkı; payoff \\(\\max(S_T-K,0)\\). Vadeden önce ek bir <b>zaman değeri</b> var (eğri payoff'un üstünde). "
           "Hisse yükselince call da yükselir → yüksek <b>korelasyon</b>; \\(B_t\\) ve \\(S_t\\)'den bir portföy, bir varlığın ayarlamasındaki kazanç diğerinin kaybını karşılayacak şekilde kurulabilir."),
    dict(id="c07-014", t="atom", src=S + "188",
         q="Kesikli zamanda dinamik replikasyon için ortak hareket (joint dynamics) modellemenin üç yolu nedir?",
         a="(1) Binom/trinom ağaçlar. (2) Kısmi diferansiyel denklem (PDE) yöntemleri (trinom ağaçlara benzer ama daha genel). (3) Risk faktörlerini stokastik diferansiyel denklemlerle doğrudan modelleyip <b>Monte Carlo</b>."),
    dict(id="c07-015", t="atom", src=S + "188–189",
         q="Binom ağaç, trinom ağaç ve recombining olmayan ağaç nedir? j = n'de kaç durum olur?",
         a="Her düğümde iki durum (up/down) → binom; üç → trinom. 'Up/down' fiyatın gerçekten yükselmesi değil, trader'ın 'boğa/ayı' hareketleri için kısaltma. "
           "Recombining olmayan ağaçta yol önemli (düşüş sonrası artış ≠ artış sonrası düşüş); j = n'de \\(2^n\\) durum."),
    dict(id="c07-016", t="diyagram", src=S + "189–190 (Şekil 7-7)", img="c07_rate_tree",
         q="Ağaçtaki spot faiz yolları ve birikim hesabı değerleri nedir? 'Up' durumu burada ne demek?",
         a="Up = faizler <b>düştü</b>, tahvil fiyatları arttı. Yollar: {10, 8, 6}, {10, 8, 9}, {10, 15, 12}, {10, 15, 18} → B<sub>t</sub>: {1, 1.10, 1.188, 1.26}, {…, 1.29}, {1, 1.10, 1.265, 1.42}, {…, 1.49}. "
           "j = 0'daki %10 her durumda 1.10 verir (risksiz yatırım)."),
    dict(id="c07-017", t="formul", src=S + "191 (Şekil 7-7)", img="c07_bond3_tree",
         q="3 dönemlik tahvilin vadeden bir dönem önceki davranışı nedir? B düğümündeki 'iyi' ve 'kötü' getiriler?",
         a="Vadede her durumda 100 → vadeden bir önce tek dönemlik risksiz yatırım gibi (A noktasında 91.7 öde, her durumda 100 al). Köke yaklaştıkça riskli: "
           "B noktasında \\(R^{up}=94.3/85.0\\), \\(R^{down}=91.7/85.0\\)."),
    dict(id="c07-018", t="formul", src=S + "191–192 (denklem 35–39)",
         q="Self-financing koşulunu yaz ve sözle açıkla.",
         a="\\[\\theta^{lend}_jB^{up}_{j+1}+\\theta^{bond}_jB(j+1,3)^{up}=\\theta^{lend}_{j+1}B^{up}_{j+1}+\\theta^{bond}_{j+1}B(j+1,3)^{up}\\]"
           "(down için de aynı). Sol: j'de seçilmiş eski ağırlıkların yeni fiyatlarla değeri; sağ: j+1'de kurulan yeni portföyün maliyeti. Hangi durum gelirse gelsin eski portföy yenisini kurmaya <b>tam yeter</b>. "
           "Eşdeğer: \\((\\theta^{lend}_j-\\theta^{lend}_{j+1})B_{j+1}=-(\\theta^{bond}_j-\\theta^{bond}_{j+1})B(j+1,3)\\). Ağaçlar iki varlığın <b>tam korele</b> olduğunu varsayar."),
    dict(id="c07-019", t="formul", src=S + "193–194 (denklem 40–58)", img="c07_bond2_tree",
         q="İki dönemlik tahvilin j = 0 değerini ağaçla geriye doğru hesapla.",
         a="j=1 up: \\(1.188\\theta_l+94.3\\theta_b=100\\), \\(1.188\\theta_l+91.7\\theta_b=100\\) → \\(\\theta_b=0,\\ \\theta_l=84.18\\); maliyet \\(84.18\\times1.1=92.6\\). "
           "j=1 down: 1.265 ile \\(\\theta_l=79.05\\) → 86.9. j=0: \\(1.1\\theta_l+85\\theta_b=92.6\\), \\(1.1\\theta_l+75\\theta_b=86.9\\) → \\(\\theta_b=0.57,\\ \\theta_l=40.1\\). "
           "\\(B(0,2)=40.1+0.57\\times72=\\)<b>81.14</b>. Vadeden bir önce uzun tahvilin ağırlığı sıfır (dipnot 6: bir dönem kala tahvil risksiz yatırım gibidir; aksi halde denklemler tutarsız olur)."),
    dict(id="c07-020", t="formul", src=S + "195–197 (denklem 59–80)", img="c07_stock_tree",
         q="Call (K = 100, vade j = 2) ağaçla replike et: S = 100 → 140/80 → 160/142, 100/84.",
         a="Vade: C = 60, 42, 0, 0. j=1 up: \\(1.188\\theta_l+160\\theta_s=60\\), \\(1.188\\theta_l+142\\theta_s=42\\) → \\(\\theta_s=1,\\ \\theta_l=-84.18\\); \\(C^{up}_1=-84.18(1.1)+140=47.40\\). j=1 down: hepsi 0 → \\(C^{down}_1=0\\). "
           "j=0: \\(1.1\\theta_l+140\\theta_s=47.40\\), \\(1.1\\theta_l+80\\theta_s=0\\) → \\(\\theta_s=0.79\\), \\(\\theta_l\\approx-57.5\\) → <b>57.5 borçlan, 0.79 hisse al</b>. \\(C_0=-57.5+0.79(100)\\).",
         ex="Kitap C₀ = 21.3 yazıyor; −57.45 + 79 ≈ 21.5 çıkıyor. Hesabı kendin yap ve farkı not et."),
    dict(id="c07-021", t="atom", src=S + "197",
         q="Opsiyon replikasyonundaki dinamik stratejinin üç önemli özelliği nedir?",
         a="(1) Bugünkü değeri bulmak için <b>vadeden</b> başlanır, sınır koşulu kullanılır. (2) Ağırlıklar replike eden portföy sonunda opsiyonun son akışlarını eşleyecek şekilde sürekli ayarlanır. "
           "(3) Nakit girişi/çıkışı yok → başta yatırılan tutar sentetiğin maliyeti."),
    dict(id="c07-022", t="atom", src=S + "197–198 (denklem 81–82)",
         q="Dinamik replikasyonun doğru sonuç vermesi için ağaçlar hangi koşulu sağlamalı? Tahvil vadeden bir önce ne olmalı?",
         a="Başlangıç dinamikleri <b>arbitrajsız</b> olmalı; yoksa negatif tahvil/opsiyon fiyatı gibi yanlış sonuçlar çıkar. Her düğümde \\(R^{down}_j\\lt L_j\\lt R^{up}_j\\): risksiz oran riskli varlığın iki getirisinin arasında. "
           "Vadeden bir önce tahvilde \\(R^{down}=L=R^{up}\\); yoksa sınırsız arbitraj. Genel koşul: martingale dinamikleri (Bölüm 11)."),
    dict(id="c07-023", t="atom", src=S + "198",
         q="Binom yapının arkasındaki güçlü varsayım nedir? Gevşetilirse ne olur?",
         a="<b>Tek faktör:</b> kısa faiz düşünce uzun faiz de düşer; uzun tahvil getirisi ile kısa faiz (ve S ile C) <b>tam korele</b>. Bu sayede gelecek değerler eşleştirilebiliyor. "
           "Başka faktörler varsa aynı denklemler kurulamaz; trinom vb. ağaçlar ve ek temel varlıklar gerekir. Mantık değişmez, sayısal karmaşıklık artar."),
    dict(id="c07-024", t="atom", src=S + "198–199",
         q="Dinamik replikasyonun gerçek hayattaki dört komplikasyonu nedir?",
         a="(1) <b>Alış-satış farkı ve likidite:</b> pozisyon sürekli ayarlandığı için gelecekteki spread/likidite değişimleri bilinmeyen ek risk. "
           "(2) <b>Model ve sıçramalar:</b> kesikli zaman yaklaşımı → model riski. (3) <b>Bakım ve operasyon maliyetleri:</b> pozisyon/risk yazılımı ve insan becerisi. "
           "(4) <b>Volatilite değişimleri:</b> doğrusal olmayan enstrümanlar volatiliteye maruz bırakır; yönetmesi faiz/kur riskinden daha zor."),
    dict(id="c07-025", t="atom", src=S + "200",
         q="Bölüm 7'nin vardığı son gözlem nedir: dinamik sentetik aslında nedir?",
         a="Statik replikasyon nakit akış diyagramları ve <b>sabit</b> ağırlıklı kontrat denklemleriyle yapılır. Dinamik sentetikte ağırlıklar zamanla değişir (cebir, bilgisayar). "
           "Dinamik sentetik, finans mühendisinin t<sub>0</sub>'da belirlediği <b>ağırlıklar dizisi</b> \\(\\{\\theta^i_1,\\dots,\\theta^i_n\\}\\)'dir."),
    dict(id="c07-026", t="zorlayici", src=S + "177–200",
         q="Bölüm 7'yi tek cümleye indir.",
         a="<b>Statik denklem yoksa, aynı belirsizliğe bağlı iki likit varlıktan, her adımda bir bacağın ayar maliyetini diğerinin karşıladığı (self-financing) ve vadede hedefin akışını veren portföyü vadeden geriye doğru kur; başlangıç maliyeti arbitrajsız fiyattır.</b>"),
    dict(id="c07-027", t="varyasyon", src=S + "195–197",
         q="Varyasyon: Aynı ağaçta K = 100 olan Avrupa tipi <b>put</b>'u replike et. Put-call parity ile kontrol et.",
         a="Vade: P = 0, 0, 0, 16 (S = 160, 142, 100, 84). j=1 up: 0. j=1 down: \\(1.265\\theta_l+100\\theta_s=0\\), \\(1.265\\theta_l+84\\theta_s=16\\) → \\(\\theta_s=-1,\\ \\theta_l=79.05\\); \\(P^{down}_1=79.05(1.1)-80=6.96\\). "
           "j=0: \\(1.1\\theta_l+140\\theta_s=0\\), \\(1.1\\theta_l+80\\theta_s=6.96\\) → \\(\\theta_s=-0.116\\), \\(\\theta_l=14.76\\) → \\(P_0\\approx14.76-11.6=3.16\\). "
           "Parity kontrolü: C − P ≈ 21.5 − 3.2 = 18.4; S − K·B(0,2) = 100 − 81.14 = 18.9. Fark, dışarıdan verilen hisse, faiz ve tahvil ağaçlarının birbiriyle tam tutarlı (birlikte arbitrajsız) olmadığını gösterir; kitap da ağaçların arbitrajsızlığını sorgulamadan aldığını söylüyor."),
    dict(id="c07-028", t="uygulama", src=S + "201 (Alıştırma 1)",
         q="Alıştırma: r = %6, σ = %12, S = 100, temettü yok, K = 100, vade 200 gün. 5 adımlı binom ağaç kur, call fiyatını bul.",
         a="Δ = 200/365/5 ≈ 0.1096 yıl. CRR: \\(u=e^{\\sigma\\sqrt\\Delta}\\), \\(d=1/u\\), up olasılığı \\(p=\\frac{e^{r\\Delta}-d}{u-d}\\). Hisse ağacını kur, vadede \\(\\max(S-100,0)\\), geriye doğru iskontola. "
           "Sonucu Black-Scholes ile karşılaştır (≈ aynı olmalı, adım sayısı arttıkça yakınsar).",
         ex="CRR parametreleri kitabın bu bölümünde değil; alıştırma için standart seçim."),
    dict(id="c07-029", t="uygulama", src=S + "177–200",
         q="Haftalık uygulama: VİOP'ta işlem gören bir pay opsiyonu (ya da BIST30 endeks opsiyonu) seç. 3 adımlı bir binom ağaçla fiyatla ve her düğümde delta (hisse adedi) ile borçlanma tutarını yaz. Piyasa primiyle karşılaştır; fark varsa hangi varsayım (volatilite, temettü, faiz) farkı açıklıyor?",
         a="Açık uçlu. Kontrol: her düğümde \\(R^{down}\\lt\\) risksiz getiri \\(\\lt R^{up}\\) (arbitrajsızlık); vadeden geriye self-financing; deltanın 0 ile 1 arasında kalması (call)."),
]
