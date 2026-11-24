from math import exp, sqrt, pi

CHAPTER = {"no": 15, "title": "Bir varlık sınıfı olarak volatilite ve smile", "pages": "439–477"}

_X = [-3 + 0.01 * i for i in range(601)]


def _n(x, b):
    return exp(-0.5 * x * x / (b * b)) / sqrt(2 * pi * b * b)


_SX = [80 + 0.5 * i for i in range(81)]

DIAGRAMS = {
    "c15_dirac": ("payoff", {"title": "β → 0: yoğunluk K'da bir 'spike'a döner (alan hep 1)",
        "xlabel": "x − K", "ylabel": "f(x)", "ticks": True,
        "lines": [(_X, [_n(x, 1) for x in _X], "β = 1"), (_X, [_n(x, .5) for x in _X], "β = 0.5", "dashed"),
                  (_X, [_n(x, .15) for x in _X], "β = 0.15", "dotted")]}),
    "c15_derivs": ("payoff", {"title": "Call payoff'u ve türevleri: kink → basamak → Dirac δ",
        "xlabel": r"$S_T$", "ylabel": "",
        "lines": [(_SX, [max(x - 100, 0) / 20 for x in _SX], "(S−K)⁺ (ölçekli)"),
                  (_SX, [1 if x > 100 else 0 for x in _SX], "∂/∂S = 1{S>K}", "dashed"),
                  ([99.5, 100, 100.5], [0, 2.2, 0], "∂²/∂S² = δ_K(S)", "dotted")],
        "marks": [(100, "K")]}),
    "c15_smile_eq": ("payoff", {"title": "OEX Haziran 2002 (kitap tablosu): equity skew",
        "xlabel": "K/S", "ylabel": "Implied vol", "ticks": True, "hline0": False, "ylim": (0.16, 0.28),
        "lines": [([0.74, 0.78, 0.81, 0.84, 0.88, 0.91, 0.95, 0.98, 1.01], [.26, .26, .26, .25, .25, .24, .23, .22, .21], "OTM put'lar"),
                  ([0.98, 1.01, 1.05, 1.08, 1.12, 1.15, 1.18], [.23, .22, .21, .20, .19, .19, .18], "OTM call'lar", "dashed")]}),
    "c15_rrbf": ("payoff", {"title": "FX smile, delta ekseninde: RR = eğiklik, BF = eğrilik",
        "xlabel": "Delta (25P … ATM … 25C)", "ylabel": "Implied vol", "hline0": False,
        "lines": [([0, 1, 2], [11.0, 10.0, 10.4], "smile"), ([0, 2], [11.0, 10.4], "25P–25C (RR = 0.6)", "dashed"),
                  ([0, 2], [10.7, 10.7], "ort. kanat − ATM = BF/2 = 0.7", "dotted")],
        "marks": [(0, "25P"), (1, "ATM"), (2, "25C")]}),
}

S = "s. "
CARDS = [
    dict(id="c15-001", t="atom", src=S + "439–440 (IFR 2004)",
         q="Implied volatilite neden bir varlık sınıfı olarak kabul görüyor? Ana oyuncular ve kurumsal yatırımcıların dört stratejisinden bahsedilenler?",
         a="Oyuncular: (1) kurumsal yatırımcılar, (2) hedge fonlar, (3) bankalar. Artan likidite, gömülü volatiliteli yapılandırılmış ürünleri ve volatilitenin volatilitesi ile skew'de standart işlemi mümkün kılar. "
           "Varyans swapı en popüler ve en likit yol (Bloomberg'den işlem). Volatilite hem aşağı yönlü bir çeşitlendirici hem hisse portföyü için global hedge; emeklilik fonları hisse maruziyetini azaltmadan uzun vadeli <b>strangle</b>'lara yöneliyor; özel bankalar forward volatilite stratejileri istiyor. CBOE'nin VIX opsiyonları volatilite işlemini kolaylaştırdı."),
    dict(id="c15-002", t="atom", src=S + "440–441 (Şekil 15-1)",
         q="Hedge fon Brezilya Eurobond'unu almak için Libor yerine hangi fonlamaları kullanabilir? Relative value işlemi nasıl kurulur?",
         a="Standart: N borç al, bondu al (faiz swapına benzer). <b>Relative value</b>: Venezuela Eurobond'unun değer kaybedeceğini hesapla, repo'da ödünç al, sat → N nakit, Brezilya bondunu al. Venezuela bondu düşerse açık pozisyon N'den ucuza kapatılır. "
           "Carry = \\(r_{t_0}-R_{t_0}\\) (pozitif carry'li pozisyonlar daha uzun taşınabilir). En iyi fonlama bazen negatif faizli olabilir: hem yatırımdan hem fonlamadan kazanmak."),
    dict(id="c15-003", t="atom", src=S + "440–442 (Şekil 15-2)",
         q="Volatiliteyle fonlama nedir? Kredi akışlarından farkı ve pratik sorunu?",
         a="N değerinde opsiyon sat ve delta-hedge et → pozisyon volatiliteyle fonlanır. Delta-hedge'li kısa opsiyon <b>gamma</b> öder: başta bilinmeyen, gözlenen volatiliteye göre nakit çıkışları — değişken para piyasası faizi ödemeye benzer. Risk primi = implied − realized. "
           "Fark: anapara vadede geri ödenmez; gamma kazançları olarak zamanla ödenir. Sorun: opsiyon piyasası büyük satışlar için derin olmayabilir; satış fiyatı (volatiliteyi) düşürürse fikir uygulanamaz. (2005 Merrill: en kalabalık işlemlerden biri vol satıp MBS ile carry kazanmak.)"),
    dict(id="c15-004", t="atom", src=S + "442",
         q="Bölüm 8'in 'opsiyon = volatilite enstrümanı' yorumunda eksik olan ne? Bu bölüm hangi yeni yorumu getirir?",
         a="Diğer her şey aynıyken OTM put/call'un implied volatilitesi ATM'den <b>yüksek</b>: volatilite smile. Bölüm 8'de opsiyon fiyatı beklenen gamma kazançlarıyla ilişkiliydi; burada bu kazançların <b>strike'a bağlı</b> olduğu gösterilir. "
           "Bedeli farklı matematik (<b>Dirac delta</b>, Tanaka); avantajı smile'ın <b>doğal</b> sonuç olması ve delta-hedge dışında bir dinamik hedge (stop-loss) tartışması.",
         ex="Kitap: ders kitabı yaklaşımı call'u yükseliş, put'u düşüş bahsi sayar; volatilite yorumu ise call ve put'un volatilite açısından aynı olduğunu gösterir."),
    dict(id="c15-005", t="diyagram", src=S + "442–443 (Şekil 15-3, denklem 1–6)", img="c15_dirac",
         q="Dirac delta fonksiyonunu tanımla. En kullanışlı özelliği nedir?",
         a="Ortalaması K, 'varyansı' β² olan normal yoğunluk \\(f(x)\\) bir <b>araç</b> olarak kullanılır; β → 0 iken K'da alanı 1 olan bir spike'a döner. "
           "\\[\\delta_K(x)=\\lim_{\\beta\\to0}f(x,K,\\beta),\\quad\\lim_{\\beta\\to0}\\int C(x)f(x)dx=C(K)\\]"
           "Bir fonksiyonla çarpılıp integre edilince fonksiyonun <b>x = K'daki değerini seçer</b>."),
    dict(id="c15-006", t="diyagram", src=S + "444–445 (Şekil 15-4, 15-5, denklem 7–12)", img="c15_derivs",
         q="Call payoff'unun birinci ve ikinci türevi nedir? Tanaka formülü neyi genişletir?",
         a="\\(r=0\\), risk-nötr \\(dS_t=\\sigma(S_t)S_tdW_t\\) (BS formunda değil). \\(f=(S-K)^+\\) K'da türevlenemez: \\(\\partial f/\\partial S=1_{S\\gt K}\\) (basamak), \\(\\partial^2f/\\partial S^2=\\delta_K(S)\\). "
           "<b>Tanaka formülü</b>: Itô lemmasını her noktada türevlenemeyen (kink'li) fonksiyonlara genişletir: \\(d(S_t-K)^+=1_{S_t\\gt K}dS_t+\\frac12\\delta_K(S_t)\\sigma(S_t)^2dt\\). Bariyerler de böyle noktalar."),
    dict(id="c15-007", t="formul", src=S + "445 (denklem 13–15)",
         q="Tanaka + Dirac delta ile opsiyon fiyatının karakterizasyonunu türet. Smile neden doğal sonuç?",
         a="İntegre et, \\(\\tilde P\\) altında beklenti al, \\(E[\\int1_{S\\gt K}dS]=0\\) (r = 0), Dirac özelliğini kullan:"
           "\\[C(S_{t_0})=(S_{t_0}-K)^++\\int_{t_0}^T\\tfrac12\\sigma(K)^2\\varphi_t(K)\\,dt\\]"
           "Zaman değeri (1) içsel değere, (2) opsiyon ömrü boyunca <b>K civarında geçirilen süreye</b> (\\(\\varphi_t(K)\\)), (3) <b>o strike'taki volatiliteye</b> \\(\\sigma(K)\\) bağlı. Fiyat genel volatiliteye değil, S'nin K civarındaki volatilitesine bağlı → smile tam olarak bu.",
         ex="Kitabın (15)'inde ½ çarpanı yazılmamış; (13)'teki ½ ve (47) ile tutarlı hali yukarıda."),
    dict(id="c15-008", t="atom", src=S + "445–446 (Şekil 15-6, 15-7, denklem 16)",
         q="Stop-loss dinamik hedge stratejisi nedir? Maliyeti neden sıfır değildir?",
         a="Long call'u replike etmek için \\(K\\lt S_t\\) iken <b>bir</b> birim S tut, değilse <b>hiç</b> tutma; S, K'yı soldan sağa geçince hemen al, sağdan sola geçince hemen sat. "
           "Geçişler anında ve bedava yapılamaz: trader Δ hızla hareket ederken Wiener süreci \\(\\sqrt\\Delta\\) hızla hareket eder → K'nın biraz üstünde alıp biraz altında satarsın. Bu kayıpların toplamı \\(\\frac12\\int\\delta_K(S_t)\\sigma^2dt\\) terimidir; hedge maliyeti = opsiyon değeri."),
    dict(id="c15-009", t="formul", src=S + "446–449 (denklem 17–34)",
         q="Basitleştirilmiş Breeden-Litzenberger: eşit aralıklı strike'lar (ΔK) ve 4 durum ile türet. Butterfly'ın anlamı?",
         a="\\(\\omega_i=K_i\\), \\(p_i=P(S_T=K_i)\\). \\(C^1=\\frac{p_2\\Delta K+p_3(2\\Delta K)+p_4(3\\Delta K)}{1+L\\delta}\\), \\(C^2=\\frac{p_3\\Delta K+p_4(2\\Delta K)}{1+L\\delta}\\), \\(C^3=\\frac{p_4\\Delta K}{1+L\\delta}\\). İkinci fark:"
           "\\[(C^1+C^3)-2C^2=\\frac{p_2\\Delta K}{1+L\\delta}\\ \\xrightarrow{\\Delta K\\to0}\\ \\frac{\\partial^2C}{\\partial K^2}=\\frac{\\varphi(S_T=K)}{1+L\\delta}\\]"
           "\\(K_2\\) merkezli <b>butterfly</b> (iki kanat uzun, merkez iki kez kısa) × \\((1+L\\delta)\\Delta K\\) = S'nin \\(K_2\\)'de biteceği risk-ayarlı olasılık → butterfly'lar bu yüzden vanilya gibi işlem görür. Dağılım varsayımı yok (vol stokastik olabilir)."),
    dict(id="c15-010", t="formul", src=S + "449–450 (denklem 35–40)",
         q="Breeden-Litzenberger teoremini Dirac delta ile ispatla. Koşulları neler?",
         a="Koşullar: (a) tüm \\(0\\le K\\) için Avrupa vanilya fiyatları mevcut, (b) \\(C(S_t,K)\\) K'ya göre iki kez türevlenebilir. "
           "\\(\\frac{\\partial^2C}{\\partial K^2}=\\frac{1}{1+L\\delta}\\int_0^\\infty\\frac{\\partial^2}{\\partial K^2}(S_T-K)^+\\varphi(S_T)dS_T\\), \\(\\frac{\\partial^2}{\\partial K^2}(S_T-K)^+=\\delta_K(S_T)\\) →"
           "\\[\\frac{\\partial^2C}{\\partial K^2}=\\frac{\\varphi(S_T=K)}{1+L\\delta}\\]"
           "Risk-ayarlı yoğunluk = vanilya fiyatlarının K'ya göre ikinci türevi."),
    dict(id="c15-011", t="formul", src=S + "450–451 (denklem 41–47)",
         q="Opsiyon fiyatını gamma kazançları olarak karakterize et. Trader gamma'yı nerede değerlendirir? Tanaka ile bağlantısı?",
         a="r = 0: \\(C(S_{t_0},T)=\\max[S_{t_0}-K,0]\\); BS PDE \\(\\partial C/\\partial t=\\frac12C_{SS}\\sigma^2\\) ile"
           "\\[C(S_{t_0},t_0)=\\max[S_{t_0}-K,0]+\\int_{t_0}^T\\tfrac12\\frac{\\partial^2C(S_{t_0},t)}{\\partial S^2}\\sigma^2_t(S_{t_0},t)dt\\]"
           "Gamma <b>başlangıç \\(S_{t_0}\\)'da</b> değerlendirilir (zamanla ayarlanır), rassal gelecek S'lerde değil → beklenti gerekmez. Breeden-Litzenberger ile bu integrand risk-ayarlı yoğunlukla ilişkilenir ve Tanaka/Dirac sonucu (ATM için <b>local time</b>) yeniden elde edilir."),
    dict(id="c15-012", t="atom", src=S + "451",
         q="Volatilite smile'ı (skew) tanımla. İlk bakışta neden olmaması gerekir gibi görünür?",
         a="Dayanak tek bir fiyat ve her an tek bir volatiliteye sahip → aynı vadeli, sadece strike'ı farklı opsiyonların implied vol'leri aynı olmalı gibi. "
           "Gerçekte <b>farklı</b>: genelde call (put) ne kadar OTM ise implied vol o kadar yüksek. Hedge, fiyatlama ve MTM için büyük önem taşır. Kitap tek taraflı skew için de 'smile' der."),
    dict(id="c15-013", t="atom", src=S + "452–453 (Derivatives Week)",
         q="Skew işlemi örneği: kim, neden, nasıl? Alternatif açıklama?",
         a="1990'lar balonunda hisseye yüklenmiş yatırımcılar <b>crash koruması</b> için put aldı; ATM put'lar pahalanınca %20 OTM (80) put'lara kaydılar → OTM vol ATM'ye göre anormal yükseldi (dik skew). "
           "Hedge fonlar OTM vol'ü <b>satıp</b> ATM vol'ü <b>aldı</b>: skew düzleşirse kazanır. "
           "Alternatif: 120'de alınmış korumayı çözüp K = 80'e <b>roll</b> etmek de aynı etkiyi verir; gerçek nedeni ayırmak zor.",
         ex="OTM put'lar parasal olarak yine ATM put'lardan ucuz; sadece içerdikleri volatilite daha yüksek."),
    dict(id="c15-014", t="atom", src=S + "453–454",
         q="Trader'lar varsayımları gerçekçi olmayan BS formülünü neden hâlâ kullanır? Dört nokta.",
         a="(1) <b>Basit</b>, tek ana parametre σ: nerede/ne zaman yanıldığını görmek ve σ'yı gayriresmî ayarlamak kolay (parsimony). "
           "(2) Bir <b>konvansiyon</b>: volatilite kotasyonunu dolar değerine bağlayan ortak standart (platformlar). "
           "(3) Kritik değişken artık fiyat değil <b>volatilite</b> → cap, floor, swaption'da vol doğrudan kote edilir; BS'nin kusurları σ ayarlanarak telafi edilir. "
           "(4) Konvansiyon yeni riskler getirir: kote vol'lere <b>risk primi</b> eklenebilir; smile ve volatilite yüzeyi arbitraj ilişkileri dahil çok bilgi taşır."),
    dict(id="c15-015", t="formul", src=S + "454–456 (Şekil 15-8, 15-9, denklem 48–57)",
         q="BS dünyasında smile neden olmamalı? Gerçekte implied vol'ler nasıl sıralanır?",
         a="BS: \\(\\sqrt{E[(\\Delta S-\\mu S\\Delta)^2]}/S\\cong\\sigma\\sqrt\\Delta\\): yüzde volatilite S'den bağımsız. Put formülü \\(P=-SN(-d_1)+Ke^{-r(T-t)}N(-d_2)\\). "
           "OTM put'lar \\(K_n\\lt\\dots\\lt K_1\\lt K_0=S_t\\) için BS doğruysa \\(\\sigma_{K_0}=\\sigma_{K_1}=\\dots=\\sigma\\). Gerçekte"
           "\\[\\sigma_{K_0}\\lt\\sigma_{K_1}\\lt\\dots\\lt\\sigma_{K_n}\\]"
           "Put daha OTM → vol daha yüksek; OTM call'lardan ikinci yarı → 'gülümseyen' eğri."),
    dict(id="c15-016", t="atom", src=S + "456",
         q="Üç piyasada smile'ın stilize gerçekleri nelerdir?",
         a="(1) <b>Hisse endeksleri</b>: simetrik olmayan, tek taraflı → <b>skew</b>. (2) <b>FX</b>: aşağı yukarı <b>simetrik</b> smile; ama nadiren tam simetrik, asimetri <b>risk reversal</b>'larla işlenir. (3) <b>Faizler</b>: hisseden daha monoton tek taraflı smile. Farklı piyasalar farklı açıklamalar ve farklı smile dinamikleri ima eder (swaption/cap defterleri için önemli)."),
    dict(id="c15-017", t="atom", src=S + "456–458 (Tablo 15-1, Şekil 15-11)",
         q="OEX örneği (S = 589.14, r = %1.98, T = 8/365): ATM ve %32 OTM put'un implied vol'leri? Hangi düzeltme yapılmalı?",
         a="Ocak 400 put (~%32 OTM) ≈ <b>%26</b>, ATM ≈ <b>%18.5</b> → belirgin smile. OEX opsiyonları <b>Amerikan</b> tipi; bu göz ardı edildi → hesaplanan vol'lerde yukarı yanlılık; gerçek işlemde düzeltilmeli (ör. Barone-Adesi ve Whaley 1987).",
         ex="Tablodaki 'Vol' sütunu işlem hacmi (volume); volatilite değil."),
    dict(id="c15-018", t="atom", src=S + "458–459 (Şekil 15-12)",
         q="Smile'ın yatay ekseni (moneyness) nasıl tanımlanır? Üç seçenek ve sorunları.",
         a="(1) \\(K_i/S_t\\): smile sadece OTM'liğe bağlıysa S değişince smile'ı sabitler (ama başka faktörler de var). "
           "(2) \\(K_ie^{-r(T-t)}/S_t\\): kalan ömrün etkisini gidermeye çalışır; kısa vadede fark küçük, uzun vadede önemli. "
           "(3) <b>Delta</b> (FX trader'ları): delta moneyness dışında implied vol'e de bağlı diye eleştirilebilir, ama FX'te belli delta'larda (25, 50) işlem çok likit. Smile belli bir t ve T'ye ait; bunlar değişince kayar."),
    dict(id="c15-019", t="diyagram", src=S + "460–461 (Şekil 15-13, 15-14, denklem 60–61)", img="c15_rrbf",
         q="Smile'ın simetrisi ve eğriliği hangi işlemlerle ölçülür? Formülleri yaz.",
         a="Simetrik smile: benzer OTM put ve call'un vol'ü aynı → aynı moneyness'ta call al/put sat sıfır değerli. Asimetri = <b>bias</b>, ölçüsü <b>risk reversal</b>:"
           "\\[\\sigma_{RR}=\\sigma_{25\\Delta put}-\\sigma_{25\\Delta call}\\]"
           "Eğrilik: ATM put + ATM call sat, 25Δ put + 25Δ call al → <b>butterfly</b>; smile yoksa net vol pozisyonu sıfır, smile belirginleştikçe pozitif:"
           "\\[\\sigma_{BF}=\\sigma_{25\\Delta put}+\\sigma_{25\\Delta call}-2\\sigma_{ATM}\\]",
         ex="Piyasa konvansiyonunda BF çoğu zaman ½(25P + 25C) − ATM olarak kote edilir; kitabın tanımı bunun iki katı. Kotasyonun tanımını her zaman kontrol et."),
    dict(id="c15-020", t="denklem", src=S + "461–462 (denklem 62–63)",
         q="25-delta put ve call volatiliteleri için kontrat denklemlerini yaz. Nerede çalışmaz?",
         a="\\[\\sigma_{25\\Delta P}=\\sigma_{ATM}+\\tfrac12RR+\\tfrac12BF,\\quad\\sigma_{25\\Delta C}=\\sigma_{ATM}-\\tfrac12RR+\\tfrac12BF\\]"
           "ATM, RR ve butterfly vol'leri likitse OTM vol'leri 'hesaplanır' (vanilyalar için). <b>Egzotik</b> opsiyonlarda volatilite parametresini bu şekilde ayarlamak işe yaramaz."),
    dict(id="c15-021", t="atom", src=S + "462",
         q="İki tür smile dinamiği nedir?",
         a="(1) t sabit, <b>vade T uzar</b>: aynı anda işlem gören, benzer strike'lı iki serinin (T1, T2) smile'ları nasıl karşılaştırılır? "
           "(2) T sabit, <b>t geçer</b>: S değişince aynı serinin smile'ı nasıl hareket eder; smile sadece \\(K_i/S_t\\)'nin fonksiyonu mu, yoksa S seviyesine de mi bağlı? Cevap dayanak varlığa göre değişir, çünkü farklı sektörlerde farklı açıklamalar geçerli."),
    dict(id="c15-022", t="formul", src=S + "462–463 (denklem 64–69)",
         q="'Yanlış' BS formülü 'doğru' fiyatı nasıl verebilir? Libor benzetmesini anlat.",
         a="3 aylık Libor PV'si piyasa konvansiyonuyla \\(\\frac{100}{1+L_t/4}\\); bir iktisatçı \\(\\frac{100}{(1+L_t)^{1/4}}\\) kullanırsa aynı \\(L_t\\) ile yanlış olur, ama \\(L^*_t\\)'yi \\(\\frac{100}{1+L_t/4}=\\frac{100}{(1+L^*_t)^{1/4}}\\) ile seçerse doğru PV'yi bulur. Hangi formülün doğru olduğu kotasyon konvansiyonuna bağlı. "
           "Opsiyonlarda: doğru fiyat \\(C(S_t,t,T,K,\\sigma^*_t,\\theta_t)\\) (θ: stokastik vol parametreleri vb., kapalı formu olmayabilir). Trader BS'ye öyle bir σ koyar ki \\(F(S_t,t,\\sigma)=C(\\dots)\\): σ gerçek anlık volatilite olmayabilir."),
    dict(id="c15-023", t="formul", src=S + "463–464 (denklem 70–71)",
         q="OTM opsiyonlar için volatilite ayarı nasıl yazılır? Hangi üç tutarsızlık bu ayarla düzeltilebilir?",
         a="Piyasalar ATM vol \\(\\sigma_0\\)'ı (BS ile kullanılmak kaydıyla) kote eder. OTM için \\[\\sigma(S/K_i,S)=\\sigma_0+f(S/K_i,S),\\quad F(S_t,t,K_i,\\sigma_0+f)=C(S_t,t,K_i,\\sigma^*_t,\\theta_t)\\]"
           "f genelde pozitif (smile), trader'ın deneyimi ve ortamla belirlenir; RR/BF ilişkileri kullanılabilir. Düzeltilen tutarsızlıklar: (1) <b>lognormal süreç</b> varsayımı, (2) sert düşüşlerin 'korku faktörü'yle volatiliteyi artırması (<b>crash</b>), (3) <b>organizasyonel/düzenleyici</b> varsayımlar."),
    dict(id="c15-024", t="formul", src=S + "464–465 (denklem 72–73)",
         q="Durum 1 (geometrik olmayan süreç): \\(dS=rSdt+\\sigma S^\\alpha dW\\) ile α < 1 neden skew üretir?",
         a="\\[\\frac{dS_t}{S_t}=rdt+\\sigma S_t^{\\alpha-1}dW_t\\]"
           "Yüzde volatilite \\(\\sigma S^{\\alpha-1}\\), α < 1 iken S'nin <b>azalan</b> fonksiyonu: S düştükçe yüzde volatilite artar → trader daha düşük strike'lı put'lar için BS'ye daha yüksek vol koymalı. (α = 1: lognormal, smile yok.)"),
    dict(id="c15-025", t="atom", src=S + "465",
         q="Durum 2 (crash olasılığı): 60-strike put neden 90-strike put'tan yüksek vol'le fiyatlanır? Equity ile FX smile şekli neden farklı?",
         a="S = 100, 2 aylık put'lar 90/80/70/60. 90 ITM biterse %10 düşüş (büyük ama felaket değil); 60 ITM biterse %40 düşüş (kriz) → büyük olasılıkla volatilite çok yüksekken ITM olur; başta ~0 olan gamma'sı yükselir → satıcının delta-hedge ödemeleri artar → daha OTM put'lara daha yüksek vol. "
           "FX'te ani düşüş <b>ve</b> ani yükseliş birer para biriminin çöküşü → yaklaşık simetrik. Hisselerde ani yükseliş kriz değil ('mutlu' sonuç) → tek taraflı; veriler destekliyor: OTM put'larda smile var, OTM call'larda neredeyse yok."),
    dict(id="c15-026", t="diyagram", src=S + "465–467 (Tablo 15-2, Şekil 15-15, denklem 74–75)", img="c15_smile_eq",
         q="OEX Haziran 2002 opsiyonları (S = 589.15, r = %1.90, T = 0.416): OTM put ve call implied vol'leri neyi gösterir?",
         a="Put'lar (ask): K/S 0.74 → %26, 0.84 → %25, 0.91 → %24, 0.95 → %23, 0.98 → %22, 1.01 → %21. Piyasa yapıcılar: 6 ayda %25 düşüş olursa korku vol'ü %21'den %26'ya çıkarır. "
           "Call'lar: 0.98 → %23 … 1.18 → %18: call daha OTM oldukça vol <b>düşer</b>; %20 yükselişte korku ve vol azalır.",
         ex="Python kontrolü (kitap parametreleri, temettüsüz, Avrupa tipi): call vol'leri kitapla tutuyor (≈ .23 → .19); put ask fiyatlarından ise ≈ .35 → .24 çıkıyor, kitabın .26 → .21'inden yüksek. Muhtemel nedenler: OEX temettüsü ve Amerikan tipi; skew yönü aynı."),
    dict(id="c15-027", t="formul", src=S + "467–468 (denklem 76–84)",
         q="Jump-diffusion modelini yaz. Sıçramalar smile'ı nasıl yaratır?",
         a="\\[dS_t=rS_tdt+\\sigma S_tdW_t+S_t[(e^j-1)dJ_t-\\lambda mdt]\\]"
           "j: rassal log-sıçrama boyutu (oluşumdan bağımsız); \\(dJ_t\\): Poisson, \\(\\lambda dt\\) olasılıkla 1; \\(m=E[e^j-1]\\) → \\(E[(e^j-1)dJ-\\lambda mdt]=0\\). PDE:"
           "\\[\\tfrac12C^*_{ss}\\sigma^2S^2+C^*_t+(r-\\lambda m)C^*_sS-rC^*+\\lambda E[C^*(Se^j,t)-C^*(S,t)]=0\\]"
           "BS'yi konvansiyon olarak kullanıp aynı fiyatı verecek \\(\\tilde\\sigma\\)'yı seçersen: OTM opsiyonların gamma'sı küçük → beklenen sıçrama negatifse daha OTM opsiyonlar için \\(\\tilde\\sigma\\) daha büyük. T arttıkça \\(C_{ss}\\) artar, smile <b>yumuşar</b>. (Crash, büyük temerrüt, 11 Eylül tipi olaylar, devalüasyon.)"),
    dict(id="c15-028", t="formul", src=S + "468–469 (denklem 85–87)",
         q="Stokastik volatilite modeli nedir, local volatility'den farkı ve hangi sorunu var?",
         a="\\(dS=\\mu Sdt+\\sigma S^\\alpha dW\\) (α < 1) de yüzde volatiliteyi rassal yapar ama kastedilen bu değil. Stokastik vol: ek bir Wiener \\(dB_t\\) (dW ile kısmen korelasyonlu) volatiliteyi sürer:"
           "\\[dS_t=\\mu S_tdt+\\sigma_tS_tdW_t,\\quad d\\sigma_t=a(\\sigma_t,S_t)dt+\\kappa\\sigma_tdB_t\\]"
           "κ: volatilitenin volatilitesi. Smile üretir (jump PDE'sine benzer analiz). Sorun: <b>eksik piyasa</b> — dW ve dB risklerini tam hedge edip risksiz, kendini finanse eden portföy kurmaya yetecek enstrüman olmayabilir (jump-diffusion da öyle).",
         ex="Ortalamaya dönen örnek (dipnot 14): \\(d\\sigma_t=\\lambda(\\sigma_0-\\sigma_t)dt+\\kappa\\sigma_tdW_t\\)."),
    dict(id="c15-029", t="atom", src=S + "469",
         q="Smile'ın yapısal/düzenleyici açıklamaları nedir?",
         a="Vergi etkileri (Merton 1976) ve OTM opsiyon taşımanın <b>sermaye gereksinimleri</b>. Negatif gamma (opsiyon satıp delta-hedge, gamma'yı rebalance ile ödemek) opsiyon ne kadar OTM ise o kadar riskli sayılır: derin OTM'de gamma ~0 ama aniden ITM olursa (özellikle vadeye yakın) sıçrar → büyük kayıp → daha fazla sermaye → piyasa yapıcı OTM'yi ATM vol'ünün gerektirdiğinden pahalı satar."),
    dict(id="c15-030", t="atom", src=S + "469–470",
         q="Smile finansal mühendislikte neden önemli? Üç neden.",
         a="(1) Risk faktörlerinin smile'ı zamanla rassal kayıyorsa <b>işlenebilir</b>, spread alınabilir, arbitraj yapılabilir. "
           "(2) Altta yatan gerçekleşen volatilite süreci hakkında <b>bilgi</b> içerir (sabit mi, stokastik mi, sıçramalı mı?) → egzotiklerde fiyatlama/hedge çok karmaşıklaşır. "
           "(3) Yeni ürün ve sentetik yaratırken smile'ın <b>nedenlerine</b> dikkat: volatilite süreçlerinden değil piyasa konvansiyonlarından kaynaklanıyorsa bunlar hesaba katılmalı."),
    dict(id="c15-031", t="atom", src=S + "470 (Derivatives Week 1998)",
         q="Smile hangi sektörlerde nasıl işlenir? Skew swap nedir ve neden hedge'lenmesi zor?",
         a="FX: günlük işin parçası, RR ve butterfly'lar kote edilir. Hisse: endeksler arası vol arbitrajı; dik skew'de derin OTM'yi sat, ATM'ye yakını al. Faiz: cap/floor ve swaption defterlerinin risk yönetimi. "
           "<b>Skew swap</b>: S&P'de gerçekleşen skew'i implied skew'e karşı takas. Skew 30'un üstünde: strike %10 kayınca vol 3 puan değişiyor (eğim .3; normalde 15–20, yani .15) → düzleşme beklentisi. Zorluk: implied skew'i yakalayan matematiksel formül yok; hedge için her gece vol swap'la kapatmak gerekir, her zaman mümkün değil."),
    dict(id="c15-032", t="atom", src=S + "470–471",
         q="Gerçekleşen volatilite değişmese bile smile, replike eden portföylerle fiyatlamayı nasıl etkiler?",
         a="Varyans swap hedge'i (Bölüm 14) ve statik replikasyon (Bölüm 11) gibi yöntemler farklı strike'lı opsiyon portföyleri kullanır. Implied vol moneyness'a bağlıysa, piyasa hareket edip opsiyonların moneyness'ı değiştikçe formüllerdeki vol parametreleri de <b>otomatik değişir</b> — dayanağın gerçekleşen volatilitesi aynı kalsa bile. Örnekler: cap/floor ve egzotikler."),
    dict(id="c15-033", t="formul", src=S + "471–472 (denklem 88–92)",
         q="Down-and-out call'u (bariyer H) vanilyalarla nasıl replike edersin? Smile yokken 'simetri' ilkesi.",
         a="{x adet \\(K^*\\)-put kısa, 1 adet K-call uzun} (\\(K^*\\lt K\\)), bir tür risk reversal. S, H'den uzaklaşınca put değersizleşir → vanilya call; S → H iken put değerlenir, H'de portföy sıfır olmalı; H altına düşünce tasfiye. "
           "Smile yoksa: \\(K^*K=H^2\\) seç; S = H'de \\(\\frac{K^*\\text{-put}}{K\\text{-call}}=\\sqrt{\\frac{K^*}{K}}\\) → \\(x=\\sqrt{K/K^*}\\) (= K/H).",
         ex="Kitabın (92)'si x = K/K* yazıyor; ama (91)'deki oranla x·put = call için x = √(K/K*) = K/H çıkar. Python kontrolü (S = H = 90, K = 100, K* = 81, r = 0): C/P = 1.111 = √(100/81); K/K* = 1.235."),
    dict(id="c15-034", t="atom", src=S + "472",
         q="Smile bariyer replikasyonunu iki şekilde nasıl etkiler?",
         a="(1) <b>Sabit</b> smile: her vanilyaya kendi vol'ü konur. \\([K^*,K]\\)'da aşağı eğimli smile → \\(K^*\\)-put düz smile'a göre daha değerli → knock-out daha <b>ucuz</b> satılabilir; yukarı eğimliyse daha pahalı. "
           "(2) <b>Kayan</b> smile: S → H iken call ve put'un göreli değerleri amaçlanan orandan sapar → replikasyon mantığı çöker; çoğu piyasada smile istikrarsız olduğundan hedge ve fiyat güvenilmez."),
    dict(id="c15-035", t="formul", src=S + "473 (denklem 93–95)",
         q="Down-and-out call formülü neden smile varken tek bir σ ile düzeltilemeyebilir?",
         a="\\(C_b=C-J\\), \\(J=S(H/S)^{\\frac{2(r-\\sigma^2/2)}{\\sigma^2}+2}N(c_1)-Ke^{-r(T-t)}(H/S)^{\\frac{2(r-\\sigma^2/2)}{\\sigma^2}}N(c_2)\\), \\(c_{1,2}=\\frac{\\log\\frac{H^2}{SK}+(r\\pm\\frac12\\sigma^2)(T-t)}{\\sigma\\sqrt{T-t}}\\). "
           "Vanilyada (ve cap/floor'da) tek σ manipüle edilip doğru fiyat bulunur. Smile stokastik olarak kayıyorsa bu formül için iyi davranan tek bir σ olmayabilir; realized ve ATM vol aynı kalsa bile smile eğimi değişirse fiyat değişir (smile daha az negatif eğimli → kısa put ucuzlar → down-and-out değeri artabilir)."),
    dict(id="c15-036", t="atom", src=S + "473–474",
         q="Smile ortamında egzotikler nasıl fiyatlanır? Dijital opsiyon replikasyonunda smile'ın etkisi?",
         a="Zaman geçtikçe egzotik defterinin vega hedge'i ayarlanmalı; net pozisyona göre nakit kazanç/kayıp → bunların beklenen bugünkü değeri fiyata katılır; piyasa fiyatı teorik (94)'ten yüksek ya da düşük olabilir. "
           "Dijital call ≈ 1/h adet K-call al, 1/h adet (K+h)-call sat. Smile → iki strike farklı vol; h küçükse fark küçük ama 1/h büyük → küçük vol farkları sonucu değiştirir (ayrıca vol bid-ask'ına maruz)."),
    dict(id="c15-037", t="atom", src=S + "474–475 (IFR 1997)",
         q="USD/JPY risk reversal örneği (1997) neyi öğretir?",
         a="Spotun düşmesi beklenince put talebi call'dan fazla → put'lar call'lardan yüksek vol'le işlem görür; 1 aylık USD/JPY RR ~3'e fırladı (1995 yazından beri görülmemiş). Gelişmiş evler, farklı delta'lara farklı vol giremeyen hazır yazılım kullanan 'naif' rakiplerin knock-out ve path-dependent ürünleri yanlış fiyatladığını gördü. "
           "Bazılarına göre bu da basitleştirme: çok yüksek RR'de 'üçüncü derece' etkiler var; bariyer BS kullanıcısınca aşırı değil, yanlış fiyatlanmış olabilir.",
         ex="Pratisyenler BS delta'sını 100 ile çarpıp kullanır (25, 50, 75-delta)."),
    dict(id="c15-038", t="zorlayici", src=S + "439–475",
         q="Bölüm 15'i iki denklem ve tek cümleye indir.",
         a="\\(C=(S_0-K)^++\\int\\frac12\\sigma(K)^2\\varphi_t(K)dt\\) ve \\(\\partial^2C/\\partial K^2=\\varphi(K)/(1+L\\delta)\\). "
           "Cümle: <b>Opsiyon fiyatı S'nin K civarında geçirdiği zaman ile oradaki volatiliteyi fiyatlar; bu yüzden her strike kendi vol'ünü taşır (smile), butterfly'lar risk-nötr olasılıkları, RR ve BF smile'ın eğikliğini ve eğriliğini verir; smile kaydıkça vanilya vol ayarı egzotikleri kurtarmaz.</b>"),
    dict(id="c15-039", t="varyasyon", src=S + "461",
         q="Varyasyon: ATM = %10, 25Δ RR = +0.6 (put lehine), 25Δ BF (kitap tanımı) = 1.4. 25Δ put ve call vol'leri? RR sıfır olsaydı?",
         a="\\(\\sigma_{25P}=10+0.3+0.7=\\)<b>%11.0</b>, \\(\\sigma_{25C}=10-0.3+0.7=\\)<b>%10.4</b>. RR = 0 → ikisi de %10.7 (simetrik smile); fark sadece eğrilikten."),
    dict(id="c15-040", t="uygulama", src=S + "456–461",
         q="Haftalık uygulama: USD/TRY 1 aylık ATM, 25Δ RR ve 25Δ BF kotalarını bul (banka/Bloomberg ekranı). Kontrat denklemleriyle 25Δ put ve call vol'lerini hesapla; RR'nin işareti hangi yöne korku olduğunu söylüyor?",
         a="Açık uçlu. USD/TRY'de RR genelde USD call (TRY zayıflaması) lehine: TL'nin ani değer kaybı korkusu. Önce kotasyonun BF tanımını (½ kanat toplamı − ATM mı?) ve delta konvansiyonunu (premium-adjusted mi?) doğrula."),
    dict(id="c15-041", t="uygulama", src=S + "446–450",
         q="Haftalık uygulama: VİOP BIST30 endeks opsiyonlarında ardışık 3 strike ile butterfly fiyatlarından (Breeden-Litzenberger) risk-nötr olasılık dağılımını çıkar ve çiz. Sol kuyruk normal dağılımdan kalın mı?",
         a="Açık uçlu. \\(p_i\\approx(1+L\\delta)\\frac{C_{i-1}+C_{i+1}-2C_i}{\\Delta K}\\). Negatif bir değer çıkarsa: bid-ask, eski fiyat ya da arbitraj; olasılıkların toplamını ve ortalamayı forward ile karşılaştırarak kontrol et."),
]
