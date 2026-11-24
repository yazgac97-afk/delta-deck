import numpy as np

CHAPTER = {"no": 20, "title": "Anapara koruma teknikleri: CPPI ve DPPI", "pages": "595–606"}


def _cppi(seed=7, lam=4.0, r=0.04, mu=0.07, sig=0.25, T=5.0, n=260 * 5, jump_day=None):
    rng = np.random.default_rng(seed)
    dt = T / n
    S, V = 100.0, 100.0
    ts, Ss, Vs, Fs = [], [], [], []
    for i in range(n + 1):
        t = i * dt
        F = 100 * np.exp(-r * (T - t))
        ts.append(t); Ss.append(S); Vs.append(V); Fs.append(F)
        if i == n:
            break
        cu = max(V - F, 0.0)
        R = lam * cu
        ret = mu * dt + sig * np.sqrt(dt) * rng.standard_normal()
        if jump_day is not None and i == jump_day:
            ret = -0.35
        S *= 1 + ret
        V = (V - R) * (1 + r * dt) + R * (1 + ret)
    return ts, Ss, Vs, Fs


_t, _S, _V, _F = _cppi()
_tj, _Sj, _Vj, _Fj = _cppi(seed=11, jump_day=400)
_k = slice(0, None, 10)

DIAGRAMS = {
    "c20_cppi": ("payoff", {"title": "CPPI (λ = 4): değer tabanın üstünde kalır, risky pay yastığa orantılı",
        "xlabel": "Yıl", "ylabel": "Değer", "ticks": True, "hline0": False, "ylim": (60, 200), "legend": "upper left",
        "lines": [(_t[_k], _V[_k], "CPPI değeri V"), (_t[_k], _F[_k], "Taban F = 100·e^{−r(T−t)}", "dashed"),
                  (_t[_k], _S[_k], "Riskli varlık S", "dotted")]}),
    "c20_gap": ("payoff", {"title": "Gap riski: ani %35 düşüş yastığı negatife iter (V < F)",
        "xlabel": "Yıl", "ylabel": "Değer", "ticks": True, "hline0": False, "ylim": (40, 160), "legend": "upper left",
        "lines": [(_tj[_k], _Vj[_k], "CPPI değeri V"), (_tj[_k], _Fj[_k], "Taban F", "dashed"), (_tj[_k], _Sj[_k], "S (sıçramalı)", "dotted")]}),
}

S = "s. "
CARDS = [
    dict(id="c20-001", t="atom", src=S + "595",
         q="Anapara korumalı ürünler nasıl evrildi? Garantili ürün sektörünün popülerliğinin iki düzenleyici nedeni?",
         a="Önce <b>statik</b> koruma: temerrütsüz tahvil + opsiyon sepeti. Dinamik replikasyon anlaşılınca, işlem gören opsiyonu olmayan riskler için sentetik opsiyon → <b>CPPI</b> (constant proportion portfolio insurance); kredi endeksleri/tranşlara uygulandı; sonra <b>DPPI</b>. "
           "Düzenleme: (1) birçok ülke 'egzotik' risk içeren yapılandırılmış ürünleri anapara koruması olmadan satmaya izin vermez (CPPI korumalı not); (2) birçok fon yasal olarak spekülatif dereceli menkule yatıramaz — bazı dinamik oranlı teknikler anapara korumalı olmasa da anapara ve kuponu AAA alabilir.",
         ex="'Garanti' başlangıçta piyasa riskine karşıydı; klasik garantili ürünler kredi riski taşıyabilir."),
    dict(id="c20-002", t="denklem", src=S + "596 (denklem 1–4)",
         q="Klasik anapara korumanın kontrat denklemi ve 5 yıllık %4.75 örneği?",
         a="\\[\\text{Garantili ürün (}S_t\\text{ maruziyetli)}=\\text{Sıfır kupon tahvil}+\\text{Uzun opsiyon (}S_t\\text{ maruziyetli)}\\]"
           "\\(PV_{t_0}(1+r)^T=N\\). N = 100, 5 yıllık sıfır kupon getirisi %4.75: tahvile \\(100/1.0475^5\\approx\\)<b>79.29</b>, opsiyonlara <b>20.71</b>. Maruziyet \\(\\lambda g_{t_i}S_{t_0}\\) (λ: katılım oranı, \\(g_{t_i}\\): dönem getirisi). Gerçekte yapılandırıcı ücretleri de bu kalandan çıkar (peşin).",
         ex="Kitap tahvil tutarını 79.21 yazıyor ama kalan 20.7079 veriyor; 100/1.0475⁵ = 79.29 ile tutarlı olan 20.71."),
    dict(id="c20-003", t="atom", src=S + "597",
         q="Klasik anapara korumanın üç pratik sorunu nedir?",
         a="(1) T vadeli sıfır kupon faizleri <b>çok düşük</b> → tahvil pahalı, opsiyona az para kalır (2002–2004'te 5y USD ~%2: \\(100-100/1.02^5\\approx9.4\\); ücretler — Avrupa'da 30–100 bp, ABD'de 60–150 bp — düşülünce daha az). "
           "(2) Maruziyet istenen dayanakta <b>opsiyon yok</b> (ör. hedge fonlar, kredi tranşları). (3) Volatiliteye bağlı olarak opsiyonlar çok <b>pahalı</b> → anlamlı katılım oranı yok."),
    dict(id="c20-004", t="atom", src=S + "597–598",
         q="CPPI'nin klasik yönteme göre temel fikri ve avantajları nedir?",
         a="Klasik: sıfır kupon al, kalanla opsiyon. CPPI: portföy değeri yatırım boyunca sıfır kupon tahvilin değerinin <b>üstünde kaldığı sürece</b> riskli varlığa <b>her</b> tutar yatırılabilir; gerekirse riskli pozisyon tasfiye edilip tahvil alınır → anapara yine korunur. Sadece 'artan' fonlarla sınırlı değil. "
           "Avantaj: daha yüksek katılım; faizler düşükken ya da dayanakta opsiyon yokken de uygulanabilir. <b>Sabit kaldıraç</b> (DPPI'de değişken). Kredi örneği: tranşlar sınırlı yukarı/sınırsız aşağı; CPPI sınırlı aşağı/sınırsız yukarı ama CDS'lerin piyasa riskine açık; kuponlarının rating'i Basel II sermaye muamelesini iyileştirir."),
    dict(id="c20-005", t="formul", src=S + "598–599 (denklem 6–10)",
         q="CPPI algoritmasını yaz: floor, cushion, riskli yatırım, nakit ve yeniden dengeleme kuralları.",
         a="\\(V_{t_0}=N\\). <b>Floor</b> \\(F_{t_0}=\\frac{N}{(1+r)^T}\\) (ücretler varsa ondan düşülür). <b>Cushion</b> \\(Cu_{t_0}=V_{t_0}-F_{t_0}\\). Sabit kaldıraç \\(\\lambda\\gt1\\):"
           "\\[R_{t_0}=\\lambda[V_{t_0}-F_{t_0}],\\quad D_{t_0}=V_{t_0}-R_{t_0}\\]"
           "(R > V ise fark borçlanılır.) Her \\(t_i\\)'de (\\(t_i-t_{i-1}=\\delta_i\\)) \\(F_{t_i}\\lt V_{t_i}\\) oldukça tekrarla: işler iyi giderse riskli payı artır, kötü giderse azalt. \\(V_{\\tau^*}=F_{\\tau^*}\\) olursa riskli pozisyonu tasfiye et, tamamen nakde geç → T'de N garanti.",
         img="c20_cppi"),
    dict(id="c20-006", t="atom", src=S + "598",
         q="CPPI'de 'gap riski' nedir ve neden ortaya çıkar?",
         a="Nakit \\(D_{t_0}\\) T vadeli temerrütsüz sıfır kuponun değerinden \\(B(t_0,T)N\\) <b>azdır</b>. S'de ani ve büyük bir aşağı <b>sıçrama</b> olursa not sıfır kupona geçmek için yeterli nakde sahip olmaz; sıçrama güvenliğe kaçışla \\(B(t_i,T)\\)'yi de yükseltirse daha da kötü. Portföy değeri tabanın altına düşer: \\(V_t\\lt F_t\\).",
         img="c20_gap"),
    dict(id="c20-007", t="formul", src=S + "599–600 (denklem 11–20)",
         q="Black-Scholes ortamında cushion'ın dinamiğini türet.",
         a="\\(dS=\\mu Sdt+\\sigma SdW\\), \\(R_t=\\lambda Cu_t\\), \\(dCu=(V-R)\\frac{dB}{B}+R\\frac{dS}{S}-dF\\), \\(dF=F\\frac{dB}{B}\\) →"
           "\\[dCu_t=(1-\\lambda)Cu_t\\frac{dB_t}{B_t}+\\lambda Cu_t\\frac{dS_t}{S_t}=(\\lambda(\\mu-r)+r)Cu_tdt+\\lambda\\sigma Cu_tdW_t\\]"
           "Geometrik SDE: \\(Cu_t=Cu_{t_0}e^{(\\lambda(\\mu-r)+r-\\frac{\\lambda^2\\sigma^2}{2})(t-t_0)+\\lambda\\sigma W_t}\\); \\(V_t=F_{t_0}e^{r(t-t_0)}+Cu_t\\).",
         ex="Kitabın (18)'inde vol teriminde 'λσc dW' yazıyor; doğrusu λσCu dW."),
    dict(id="c20-008", t="formul", src=S + "600–601 (denklem 21–24)",
         q="Sürekli (sıçramasız) modelde CPPI'nin iki 'gerçek dışı' sonucu nedir? Gerçekte neden yüksek λ ihtiyatsızdır?",
         a="(1) Cushion asla negatif olmaz: Cu → 0 iken \\(\\lambda Cu_t\\) katsayısı da 0'a gider, Wiener sürekli → en kötü durumda Cu = 0, sıfır kupon 100'e vade eder → anapara 'hep' korunur. "
           "(2) Gerçek ölçüde \\(E^P[V_t]=F_t+Cu_{t_0}e^{(r+\\lambda(\\mu-r))(t-t_0)}\\): \\(r\\lt\\mu\\) iken λ büyüdükçe beklenen değer sınırsız artar → hep en yüksek kaldıraç. "
           "Gerçekte: (a) <b>borçlanma limitleri</b>, (b) S sıçrayabilir → Cu → 0 iken aşağı sıçrama Cu'yu negatif yapar (\\(V_t\\lt F_t\\), gap riski) ve λ > 1 sıçramayı büyütür.",
         ex="Kitabın (21)/(23)'ü dizgi olarak karışık; yukarıdaki, (19)–(20)'den doğrudan çıkan beklenti."),
    dict(id="c20-009", t="atom", src=S + "601",
         q="Kaldıraç λ nasıl seçilir?",
         a="Önce yatırımcının risk tercihlerinden kabul edilebilir bir <b>gap olasılığı</b> eşiği belirle; gözlenen volatilite ve <b>sıçrama</b> parametreleriyle geriye doğru çalışıp gap olasılığını bu eşiğe eşitleyen λ'yı bul (Monte Carlo ya da Cont ve Tankov 2007'deki yarı-parametrik yöntemler). Seçim <b>modele bağlı</b>."),
    dict(id="c20-010", t="atom", src=S + "601–602",
         q="CPPI'yi iTraxx equity tranşına uygulamanın algoritması ve ABN AMRO/AXA örneği?",
         a="(1) Yatırımcıdan N = 100 al. (2) Cushion = par − sıfır kupon maliyeti. (3) \\(\\lambda Cu_t\\) riskli varlığa = iTraxx 0–3% equity tranşı (fonlanmamış); kalan nakit mevduatta/teminatta. (4) Equity fiyatı hareket ettikçe kaldıracı λ'da sabit tutacak şekilde yeniden dağıt. "
           "ABN AMRO + AXA: perakendeye yönelik ilk anapara korumalı kredi türevi fonu (Fransa regülatörü izin verdi); aktif yönetilen sentetik CDO gibi, en az 100 CDS referansı (~120 isimle başladı); CPPI binary bazda: CDS sepeti çok kötü giderse sıfır kupon alınır, fon fiilen kapanır."),
    dict(id="c20-011", t="formul", src=S + "602–603 (denklem 25–32)",
         q="Equity tranşı upfront q ile kote ediliyorsa riskli tutar ile tranş nominali ilişkisi? Örnek: q = %20, swap eğrisi %5.095, λ = 2, 5 yıl.",
         a="\\[N^{Eq}_{t_i}=\\frac{R_{t_i}}{1-q_t}\\]"
           "Floor \\(=100/1.05095^5\\approx\\)<b>78</b>; cushion <b>22</b>; riskli \\(2\\times22=\\)<b>44</b>; \\(N^{Eq}=44/0.8=\\)<b>55</b> (equity koruması sat; upfront \\(0.2\\times55=11\\)). "
           "Teminat: \\(q_tN^{Eq}+(100-\\lambda Cu)=11+44=55\\); 100'ün kalan 56'sı Libor'lu mevduatta. Net riskli maruziyet 55 − 11 = 44. q artarsa (tranş değer kaybı) riskli payı azalt, düşerse artır.",
         ex="Örnek: q = 12%/12.5% kotasında satıcı 100 koruma için peşin \\$12 alır ve tutar."),
    dict(id="c20-012", t="formul", src=S + "603–604 (denklem 33–37)",
         q="q %20'den %15'e düşerse riskli varlığın değeri ve portföy değeri nasıl değişir?",
         a="Riskli değer \\(55(1-0.15)=46.75\\) → artış <b>2.75</b> (= 55 × .05; %15'ten koruma alıp kapatarak 44 teminatı geri alır, 2.75 kâr realize edersin; pozisyon kapatılmaz, ayarlanır). "
           "\\(V_{t_1}=100(1.05095)+2.75+11(.05)+55(.05)\\approx\\)<b>111.15</b>: 100'ün faizi, q hareketinden sermaye kazancı, upfront'un Libor getirisi, 55 üzerinden 500 bp running.",
         ex="Kitap günlük yeniden dengelemeden bahsederken bu hesapta 1 yıllık faiz ve running kullanıyor; mantık örnek amaçlı."),
    dict(id="c20-013", t="atom", src=S + "604",
         q="CPPI neden bir uzun opsiyon pozisyonunu dinamik olarak replike ediyor sayılabilir?",
         a="Yükselişte riskli payı artırır, düşüşte azaltır → konveks, uzun opsiyon benzeri payoff; uzun opsiyon <b>uzun volatilite</b>dir, yüksek volatilite opsiyon sahibi için iyidir. Opsiyon, anlık volatiliteyi artıran bir dinamik ayarlama tekniğiyle replike edilebilir.",
         ex="Ama sıçrama riskinde (gap) bu replikasyon başarısız olur; CPPI ayrıca piyasa yönünü güçlendirir (düşerken satar)."),
    dict(id="c20-014", t="atom", src=S + "604–605",
         q="DPPI (dynamic/variable proportion portfolio insurance) nedir? Kaldıraç hangi değişkenlere bağlanabilir?",
         a="CPPI'deki sabit λ, <b>değişken</b> \\(\\lambda_{t_i}\\) olur ve algoritmayla belirlenir (ör. Goldman'ın Variable Proportion Portfolio Protection'ı, PIMCO ile). Bağlanabilecekler: (1) getirilerin geçmiş davranışı, (2) getirilerin volatilitesi, (3) dayanak piyasadaki <b>likidite</b>, (4) gap riski; ayrıca swap eğrisi parametreleri. "
           "Ör. yüksek volatilitede λ düşer, düşük volatilitede artar; getiri eğrisi ortamındaki değişimlere klasik CPPI'den daha iyi uyum sağlayabilir."),
    dict(id="c20-015", t="atom", src=S + "605",
         q="Gap riski pratikte nasıl yönetilir/devredilir?",
         a="(1) Başka yapılandırılmış ürünlerle yatırımcılara satmak: <b>autocallable</b>'larda yüksek kupon ödenir, dayanak seçilen seviyeye çarpınca otomatik call; yatırımcı sepetteki büyük düşüş riskini üstlenir → ek kupon gap riskinin sigorta maliyeti. (2) <b>Derin OTM put</b>'lar (dayanak likitse). CPPI dayanakları çoğu zaman illikit → ama stres dönemlerinde korelasyonlar 1'e gider, likit endekslerdeki derin OTM opsiyonlar gap riskini hedge edebilir. (3) Reasürans şirketiyle sigortalamak."),
    dict(id="c20-016", t="atom", src=S + "605–606",
         q="Dayanağın likiditesi CPPI için neden üç açıdan kritik? Roll ne getirir?",
         a="(1) Cushion sıfıra yaklaşınca riskli pozisyonu kapatmak gerekir; illikit piyasada, özellikle sert düşüşte zor (CPPI piyasa yönünü güçlendirir; diğer CPPI'lar da aynı anda satıyor olabilir). (2) Dayanak illikitse opsiyonları da yok → gap riski OTM opsiyonlarla hedge edilemez. (3) Gap riskini modelleyen sıçrama parametreleri likit opsiyon fiyatlarıyla kalibre edilir; yoksa λ keyfi varsayımlara/tarihsel veriye dayanır. "
           "Kredide: <b>roll</b>'da on-the-run'da kalmak için MTM ayarlamaları sıçrama gibi olabilir; λ'nın optimal seçimi Monte Carlo ile ama optimizasyon zor."),
    dict(id="c20-017", t="zorlayici", src=S + "595–606",
         q="Bölüm 20'yi iki denklem ve tek cümleye indir.",
         a="\\(R_t=\\lambda(V_t-F_t)\\), \\(dCu=(r+\\lambda(\\mu-r))Cu\\,dt+\\lambda\\sigma Cu\\,dW\\). "
           "Cümle: <b>CPPI, değeri tabanın (sıfır kuponun) üstünde tutarak yastığın λ katını riskli varlığa koyar; sürekli piyasada anapara hep korunur ve λ beklenen getiriyi büyütür, ama sıçramalar, illikidite ve eğri hareketleri (gap riski) λ'yı sınırlayan gerçek risktir.</b>"),
    dict(id="c20-018", t="varyasyon", src=S + "598, 602–603",
         q="Varyasyon: Equity tranşı CPPI örneğinde λ = 3 ve faiz %3 olsaydı (5 yıl, q = %20): floor, cushion, riskli tutar ve tranş nominali? Gap için tranş değerinin ne kadar düşüşü cushion'ı sıfırlar (yaklaşık)?",
         a="Floor \\(=100/1.03^5\\approx86.26\\); cushion ≈ 13.74; riskli \\(3\\times13.74\\approx41.2\\); \\(N^{Eq}=41.2/0.8\\approx51.5\\). Riskli değer \\(41.2\\) iken cushion'ı silen düşüş ≈ 13.74/41.2 ≈ <b>%33</b> (= 1/λ) — yeniden dengelemeye fırsat kalmadan olursa gap. Düşük faiz cushion'ı küçültür, aynı riskli tutar için daha yüksek λ gerektirir."),
    dict(id="c20-019", t="uygulama", src=S + "598–601",
         q="Haftalık uygulama: BIST100 üzerine 3 yıllık TL CPPI simüle et (TL faiz güncel DİBS'ten, λ = 3, günlük dengeleme). Tarihsel bir günlük şoku (ör. sert bir günlük düşüş) içeren bir yol ekle: gap oluşuyor mu? λ'yı gap olasılığı ≤ %1 olacak şekilde Monte Carlo ile seç.",
         a="Açık uçlu. İpucu: cushion'ı sıfırlayan tek günlük düşüş ≈ 1/λ; λ = 3 için ~%33. Sıçrama dağılımını tarihsel günlük getirilerden ya da jump-diffusion ile modelle. Yüksek TL faizi floor'u düşürür, cushion'ı büyütür."),
]
