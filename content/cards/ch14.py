from math import log, sqrt, exp, pi

CHAPTER = {"no": 14, "title": "Volatilite mühendisliği: varyans swapları ve volatilite işlemleri", "pages": "415–437"}


def _vv(S, K, s=0.2, T=0.1):
    d1 = (log(S / K) + 0.5 * s * s * T) / (s * sqrt(T))
    return S * sqrt(T) * exp(-0.5 * d1 * d1) / sqrt(2 * pi) / (2 * s)


_S = [70 + 0.5 * i for i in range(141)]

DIAGRAMS = {
    "c14_vega1": ("payoff", {"title": "ATM call'un varyans vega'sı S'ye göre (K=100, σ=20%, T=0.1)",
        "xlabel": r"$S_t$", "ylabel": r"$\partial C/\partial\sigma^2$", "ticks": True, "hline0": False,
        "lines": [(_S, [_vv(x, 100) for x in _S], "K=100 call")], "marks": [(100, "K")]}),
    "c14_vegaport": ("payoff", {"title": "1/K² ağırlıklı 5 call (K=80…120): vega yaklaşık sabit",
        "xlabel": r"$S_t$", "ylabel": "Varyans vega", "ticks": True, "hline0": False,
        "lines": [(_S, [sum(_vv(x, K) / K ** 2 for K in (80, 90, 100, 110, 120)) for x in _S], "Σ C(K)/K²"),
                  (_S, [_vv(x, 100) / 100 ** 2 for x in _S], "sadece C(100)/100²", "dashed")],
        "marks": [(80, "80"), (120, "120")]}),
    "c14_varswap": {"title": "Varyans swapı (uzun): gerçekleşeni al, sabiti öde",
        "dates": [(0, "$t_0$ başlangıç"), (1, "$T_1$ start"), (2.6, "$T_2$ settlement")],
        "flows": [(2.6, +0.7, r"$+\sigma^2_{T_1,T_2}(T_2-T_1)N$", True), (2.6, -0.55, r"$-F^2_{t_0}(T_2-T_1)N$", False, 0.25)],
        "note": "t0'da nakit akışı yok"},
}

S = "s. "
CARDS = [
    dict(id="c14-001", t="atom", src=S + "415",
         q="Klasik volatilite stratejileri (straddle, strangle, delta-hedge'li opsiyonlar) neden volatilite riskini izole etmekte kusurludur?",
         a="Pozisyon alan ya da hedge eden, dayanağın rassal hareketlerinin pozisyona <b>bilinen</b> bir etkisi olmasını bekler: dayanak rassal ama payoff fonksiyonu bilinmeli. "
           "Klasik volatilite stratejilerinin payoff fonksiyonları diğer risklere karşı <b>değişmez (invariant) değil</b>; beklenti gerçekleşse bile diğer değişkenler yüzünden payoff değişmiş olabilir → tatmin edici hedge değiller. Çözüm: payoff'u sadece volatiliteye bağlı <b>varyans/volatilite swapları</b>."),
    dict(id="c14-002", t="atom", src=S + "415–416",
         q="Bölüm neden volatilite değil varyans ile çalışır? 'Vega' burada ne demek?",
         a="Varyans (ikinci merkezi moment) formüllerden daha doğal çıkar; volatilite (standart sapma) enstrümanları <b>konveksite düzeltmesi</b> gerektirir, varyans enstrümanları genelde gerektirmez. "
           "Vega = <b>varyans vega</b>: fiyatın \\(\\sigma^2\\)'ye duyarlılığı (σ'ya değil). Metinde volatilite ve varyans sezgisel olarak birbirinin yerine kullanılır."),
    dict(id="c14-003", t="atom", src=S + "416",
         q="Volatilite vade yapısı işlemi örneği: dealer ne yapıyor, ne bekliyor?",
         a="Kısa vadeli 25-delta euro put/dolar call'ları <b>satıp</b> daha uzun vadeli straddle <b>alıyor</b>: 3 aylık straddle, iki adet 1 aylık 25-delta put satışıyla finanse ediliyor (dünkü maliyet %3.9 prim). "
           "Beklenti: kısa vadeli euro volatilitesinin uzun vadeliye <b>göre</b> düşmesi (kısa vol uzun vadeliden pahalı satılıyor). Sorun: beklenti gerçekleşse bile payoff EUR/USD kuruna göre değişmez değil."),
    dict(id="c14-004", t="atom", src=S + "416–417",
         q="Enstrümanlar arası volatilite işlemi örneği: cap-floor straddle vs swaption straddle. Pozisyon ve riski?",
         a="7 yıl bölgesinde: 6 yıl sonra başlayan 2 yıllık cap-floor straddle'ı ~%15 vol'den <b>sat</b> (kısa faiz volatilitesi), 5 yıllık swaption straddle'ı %10'dan <b>al</b> (uzun). ~%5 spread, tarihsel ~%2 → daralmasından kâr. "
           "Risk: payoff faiz yollarına göre değişmez değil; volatiliteler beklendiği gibi davransa bile faiz seviyesinin izlediği yol beklenmedik volatilite yaratabilir.",
         ex="Kitap: cap-floor ve swaption volatiliteleri arasında yapısal farklar var, spread'in bir kısmı bundan olabilir; smile varsa daha da karmaşık. 'Arbitraj' burada piyasa anlamında: risksiz değil."),
    dict(id="c14-005", t="atom", src=S + "417–418 (Şekil 14-1)",
         q="Hisse/swap/FRA pozisyonu ile straddle üzerinden alınmış volatilite pozisyonu arasındaki temel fark nedir?",
         a="Borçla finanse edilmiş hisse: kazanç \\(S_{t_1}-S_{t_0}\\), sadece \\(S_{t_1}\\)'e ve <b>doğrusal</b> bağlı; kısa vadeli iskonto bonosu: getiri düşerse kazanır (konveksite ihmal) — payoff bilinir. "
           "Straddle'la volatilite pozisyonu: payoff diyagramı volatilite dışındaki değişkenlerin yoluna göre <b>kayar</b>: (1) faizler, (2) dayanak fiyat, (3) implied volatilite seviyesi, aynı gerçekleşen volatilitede farklı payoff'lar verebilir. Varyans swapında kazanç/kayıp <b>sadece</b> gerçekleşen volatiliteye bağlı."),
    dict(id="c14-006", t="formul", src=S + "418–420 (denklem 1–13)",
         q="Delta-hedge'li 100 ATM call (S = K = 100, σ = %20, T − t = 0.1, r = 0). Prim, delta, gamma, varyans vega ve vol %20 → %30 olursa beklenen kazanç?",
         a="C = <b>2.52</b> (pozisyon \\$252, borçla). Delta: \\(100\\,\\partial C/\\partial S=51.2\\) → 51 birim dayanak açığa sat. Gamma: \\(100\\,\\partial^2C/\\partial S^2=6.3\\). Varyans vega: \\(100\\,\\partial C/\\partial\\sigma^2=3{,}152\\). "
           "\\[100\\,\\partial C\\cong3{,}152(.09-.04)=157.6\\]"
           "Diğer her şey sabitse ~\\$158 kazanç.",
         ex="Bu doğrusal (vega) yaklaşım. σ = %30 ile tam yeniden fiyatlama 100 × (3.78 − 2.52) ≈ \\$126 verir; σ²'ye göre de fiyat tam doğrusal değil."),
    dict(id="c14-007", t="diyagram", src=S + "420–421 (tablo, Şekil 14-3, denklem 14–16)", img="c14_vega1",
         q="Vol gerçekten %20'den %30'a çıksa da trader neden \\$157.6 kazanmayabilir? S = 80 olursa?",
         a="Varyans vega \\(S_t,t,r,\\sigma^2\\)'nin fonksiyonu; S değişince vega değişir. Vega (×100): S = 80 → 0.0558, 90 → 7.47, 100 → 31.52, 110 → 10.62, 120 → 0.54. "
           "S = 80'e giderse \\(5.6(.09-.04)=0.28\\): neredeyse sıfır kazanç; pozisyonu taşıma maliyeti varsa <b>zarar</b>. S strike civarından ayrılınca volatilite maruziyeti keskin düşer."),
    dict(id="c14-008", t="atom", src=S + "422",
         q="Volatilite hedge'i neden zamanla 'kayar' (slippage)? S dışındaki üç neden?",
         a="Sabit bir volatilite maruziyetine karşı tutulan delta-nötr opsiyon hedge'i, S hareket edince neredeyse tamamen <b>kaybolabilir</b>, kurum çıplak volatilite pozisyonuyla kalır. "
           "Diğer nedenler: (1) <b>smile</b> etkileri, (2) <b>faiz</b> etkileri, (3) bazı enstrümanlarda <b>korelasyon</b> parametrelerindeki kaymalar."),
    dict(id="c14-009", t="formul", src=S + "422–423 (Şekil 14-4, 14-5, denklem 17–22)",
         q="Statik pozisyon: 100 ATM straddle (aynı parametreler). Vega tablosu, kazanç ve dinamik pozisyondan farkı?",
         a="Straddle vega (×100, put + call): S = 80 → 11, 90 → 1,493, 100 → <b>6,304</b>, 110 → 2,124, 120 → 108. S = 100'de kalırsa \\(6{,}304(.05)=315.2\\) (dinamik pozisyonun yaklaşık iki katı); S = 80'e giderse ~0.56. "
           "Büyük fark: delta-hedge'siz statik straddle <b>gerçekleşen</b> S hareketinden de kazanır: S vadeye kadar 80'de kalırsa put bacağı 20 öder, vega ne olursa olsun pozisyon kazanır."),
    dict(id="c14-010", t="atom", src=S + "424",
         q="Saf volatilite pozisyonu kurmanın anahtarı nedir? Neden opsiyon portföyüyle mümkün olmalı?",
         a="Volatiliteyi likit enstrümanlarla tamamen izole eden, değeri <b>sadece</b> volatilite değişince değişen bir <b>sentetik</b> kurmak (maruziyet invariant). "
           "(1) Bölüm 11–12: geniş strike aralığında opsiyonlar ve tam piyasa varsa her payoff kurulabilir. (2) Tek opsiyonun vega'sı strike'tan uzaklaşınca düşüyorsa, farklı strike'lardaki opsiyonları uygun birleştirerek vega'sı S'ye duyarsız bir portföy elde edilebilir: küçük düzgün eğri parçalarından yatay bir çizgi."),
    dict(id="c14-011", t="diyagram", src=S + "424–426 (Şekil 14-6, 14-7, denklem 23–28)", img="c14_vegaport",
         q="Sabit vega'lı portföyü nasıl kurarsın? Ağırlıklar neden \\(1/K^2\\)?",
         a="Üç call'u eşit ağırlıkla toplamak vega'nın S'ye duyarlılığını azaltır ama optimal değil: daha OTM (yüksek strike) opsiyon daha fazla ağırlık almalı. "
           "\\[V=\\sum_K\\frac{1}{K^2}C(S_t,t,K),\\quad K=80,90,100,110,120\\]"
           "Vega \\(80-\\epsilon\\lt S_t\\lt120+\\epsilon\\) aralığında yaklaşık sabit; daha fazla strike eklenerek aralık uzatılabilir.",
         ex="Python kontrolü (σ = %20, T = 0.1): Σ vega/K² ≈ 0.0050, S = 90–105 arası neredeyse sabit; 80 ve 120 uçlarında düşüyor (0.0045, 0.0038)."),
    dict(id="c14-012", t="formul", src=S + "426 (denklem 29–31)",
         q="Sabit vega'lı portföyün payoff'u \\(\\sigma^2\\)'nin hangi fonksiyonu olur? Bu yaklaşım hangi genel stratejinin uzantısı?",
         a="\\[V(\\sigma^2)=a_0+a_1\\sigma^2+\\text{küçük},\\quad a_1=\\frac{\\partial V}{\\partial\\sigma^2}\\]"
           "\\(S_{min}=K_0\\lt S_t\\lt K_n=S_{max}\\) iken → volatilite pozisyonu pozitif eğimli sıradan bir uzun pozisyon gibi. "
           "Yine bir <b>sentetik</b>, ama nakit akışlarını değil bir <b>duyarlılık faktörünü</b> (sabit vega) eşleştiriyor. Pratikte call ve put'larla, likit olanlarla."),
    dict(id="c14-013", t="atom", src=S + "427",
         q="Sabit vega'lı statik portföyün iki pratik sorunu nedir?",
         a="(1) <b>Smile</b>: portföy farklı moneyness'lı opsiyonlardan oluşur; σ K'ya bağlıysa (K düştükçe σ(K) genelde artar) smile önceden doğru belirlenip modellenmeli. "
           "(2) <b>Likidite</b>: OTM opsiyonlar likit diye seçilir; zamanla moneyness değişir, ITM olanlar illikitleşir, dışarıda kalanlar likitleşir → statik portföyün çözülmesi gerekirse sorun."),
    dict(id="c14-014", t="diyagram", src=S + "427–428 (Şekil 14-8, denklem 33–34)", img="c14_varswap",
         q="Varyans swapının T2 payoff'unu yaz ve nakit akışını çiz.",
         a="\\[V(T_1,T_2)=[\\sigma^2_{T_1,T_2}-F^2_{t_0}](T_2-T_1)N\\]"
           "\\(\\sigma_{T_1,T_2}\\): \\([T_1,T_2]\\)'de gerçekleşen volatilite oranı ('değişken', T2'de gözlenir); \\(F_{t_0}\\): t0'da kote edilen 'sabit' volatilite oranı. t0'da değer sıfır, nakit el değiştirmez: \\(V(t_0,T_1,T_2)=0\\). "
           "Volatilite oranı faiz oranı gibi belli bir aralık için tanımlanır."),
    dict(id="c14-015", t="formul", src=S + "428–429 (denklem 35–40)",
         q="Değişken bacak: gerçekleşen varyansı tanımla (kesikli ve sürekli). μ nasıl seçilir?",
         a="\\([T_1,T_2]\\)'yi δ aralıklarına (ör. gün) böl: \\(\\sigma^2_{t_i}\\delta=\\left[\\frac{S_{t_i}-S_{t_{i-1}}}{S_{t_{i-1}}}-\\mu\\delta\\right]^2\\)."
           "\\[\\sigma^2_{T_1,T_2}(T_2-T_1)=\\sum_{i=1}^n[\\cdot]^2\\xrightarrow{\\delta\\to0}\\int_{T_1}^{T_2}\\left[\\frac{dS_t}{S_t}-\\mu dt\\right]^2=\\int_{T_1}^{T_2}\\sigma^2_tdt\\]"
           "μ: yıllık beklenen değişim; sıfır ya da tahmin edilmiş bir ortalama olabilir ama kontratta <b>açıkça</b> tanımlanmalı (μ = 0 → kare getiriler toplamı).",
         ex="Kitabın (38)'inde payda \\(S_{t_i}\\) yazıyor, (37)'de \\(S_{t_{i-1}}\\); getiri tanımı olarak (37) doğru. Kısa dönem varyansının başka tanımları da var (ör. gün içi fiyat değişimlerinin tahmini varyansı)."),
    dict(id="c14-016", t="formul", src=S + "429–430 (denklem 41–45)",
         q="Sabit volatiliteyi \\(F_{t_0}\\) nasıl belirlersin?",
         a="Swap t0'da sıfır değerli tasarlanır. Tam piyasa, sabit r, \\(\\tilde P\\) risk-nötr (para piyasası normalleştirmesi; settlement T2'de):"
           "\\[F^2_{t_0}=E^{\\tilde P}_{t_0}[\\sigma^2_{T_1,T_2}]=\\frac{1}{T_2-T_1}E^{\\tilde P}_{t_0}\\left[\\int_{T_1}^{T_2}\\left[\\frac{dS_t}{S_t}-\\mu dt\\right]^2\\right]\\]"
           "Kesikli: kare getiriler toplamının beklentisi. Arbitrajsız dinamik belirlenince Monte Carlo ya da ağaçla hesaplanır."),
    dict(id="c14-017", t="formul", src=S + "430–431 (denklem 46–54)",
         q="Itô ile varyans swapı için replike eden ifadeyi türet.",
         a="\\(dS_t=\\mu S_tdt+\\sigma(S_t,t)S_tdW_t\\) (σ(S,t): <b>local volatility</b>). \\(Z_t=\\log S_t\\): \\(d\\log S_t=[\\mu-\\frac12\\sigma^2]dt+\\sigma dW_t\\). Çıkar: \\(\\frac{dS_t}{S_t}-d\\log S_t=\\frac12\\sigma^2dt\\) → volatilite izole. İntegre et:"
           "\\[2\\int_{T_1}^{T_2}\\frac{1}{S_t}dS_t-2\\log\\frac{S_{T_2}}{S_{T_1}}=\\int_{T_1}^{T_2}\\sigma(S_t,t)^2dt\\]"
           "S işlem gören bir varlık → sol taraf toplam yüzde varyansı replike eder."),
    dict(id="c14-018", t="atom", src=S + "431–432 (denklem 55–58)",
         q="Replikasyon formülündeki iki terimin finansal mühendislik yorumu nedir? Varyans swapında kısa olan trader nasıl hedge eder?",
         a="\\(\\int\\frac{1}{S_t}dS_t\\): her dt'de \\(1/S_t\\) adet dayanak tut (S = 100 → 0.01 adet = \\$1), sürekli yeniden ayarla → <b>dinamik portföyün alım-satım kâr/zararı</b> (genel olarak \\(\\int f(S_t)dS_t\\) = f(S_t) adet tutmanın kazancı). "
           "\\(\\int d\\log S_t=\\log S_{T_2}-\\log S_{T_1}\\): <b>statik</b> pozisyon, T1'de yazılıp T2'de bu farkı ödeyen <b>log kontrat</b>. "
           "Varyans swapında kısa: dinamik olarak \\(S_t\\)'de <b>uzun</b> (2/S_t adet) + statik <b>log kontratta kısa</b> (2 adet). Tam piyasa varsayılır."),
    dict(id="c14-019", t="atom", src=S + "432",
         q="Varyans swapının sabit bacağı \\(F^2_t\\) için üç uyarı/kullanım nedir?",
         a="(1) Yeni ürünler için <b>benchmark</b>; volatilite opsiyonları bunun üzerine yazılmalı. Ama risk-nötr ölçüyle elde edildi → gelecek varyansın <b>yansız tahmini değil</b>, FRA fiyatları gibi <b>risk primi</b> içerir. "
           "(2) Aynı dönemin implied volatilitesine eşit olmak zorunda değil; <b>smile</b> \\(F_t\\) ile ATM vol arasına başka bir kama sokar. (3) Volatilite maruziyetlerini ve opsiyon defterlerini risk yönetimi için iyi bir gösterge."),
    dict(id="c14-020", t="atom", src=S + "432–433 (IFR 1998)",
         q="IFR (1998) okuması: hedge fonlar neden volatilite swaplarına yöneldi? Ürün nasıl çalışır?",
         a="Saf volatilite fonları doğdu; yönlü fonlar ve convertible arbitraj fonları vega'yı yönetmek istiyor. Volatilite swapı: nakit settle edilen forward volatilite bahsi. Müşteri vol satarsa dealer notional üzerinden sabit vol öder, yatırımcı S&P 500'ün yıllıklandırılmış gerçekleşen volatilitesini öder; vadede netleşir. "
           "Klasik işlemler (cap/floor gibi) fiyat riskine açık; fiyat strike'a yaklaşınca hedge'in gamma etkisi vol kazancından fazla kaybettirebilir. Swap 'vega'yı kolay kavranır ve yönetilir yapar'."),
    dict(id="c14-021", t="atom", src=S + "433–434 (denklem 59–63)",
         q="Bölümdeki dört volatilite kavramını ayırt et.",
         a="<b>Gerçekleşen (realized/historical)</b>: gerçek dünya P altında ikinci moment, örneklemden tahmin: \\(\\hat\\sigma_t=\\sqrt{\\sum(x_{t-i}-\\bar x)^2/m}\\); varyans swapının değişken bacağı. "
           "<b>Implied</b>: gözlenen fiyatı formülden (BS) geri veren σ — <b>formüle bağlı</b> (faizde 'Black volatility'); stokastik vol, risk primi ve BS ihlalleri yüzünden gerçekleşenden sistematik farklı olabilir. "
           "<b>Local</b>: SDE'deki σ(S,t); tüm K ve T'lerdeki fiyatları replike eden fonksiyon → kalibrasyon kavramı, tek sayı değil <b>volatilite yüzeyi</b>. "
           "<b>Varyans swap volatilitesi</b>: gelecek ortalama kare sapmaların risk-nötr beklentisi → gerçek dünya volatilitesinden farklı.",
         ex="Kitap: bugün çoğu trader volatiliteyi doğrudan kote edip opsiyon fiyatını ondan hesaplıyor."),
    dict(id="c14-022", t="atom", src=S + "434–435",
         q="Bölümün yöntemleri hangi volatilite tanımıyla sınırlı?",
         a="Volatilite parametresinin yalnızca <b>zaman ve dayanak fiyatın</b> fonksiyonu olduğu durum (local vol). Daha karmaşık volatilite spesifikasyonları (ör. stokastik vol) için yöntemler değiştirilmeli."),
    dict(id="c14-023", t="zorlayici", src=S + "415–435",
         q="Bölüm 14'ü tek denklem ve tek cümleye indir.",
         a="\\(\\int_{T_1}^{T_2}\\sigma^2dt=2\\int\\frac{dS}{S}-2\\log\\frac{S_{T_2}}{S_{T_1}}\\) ve statik karşılığı \\(\\sum\\frac{1}{K^2}\\)·opsiyon. "
           "Cümle: <b>Straddle/delta-hedge vega'sı S ile kayar; 1/K² ağırlıklı opsiyon şeridi (≈ log kontrat) + dinamik delta, gerçekleşen varyansı saf olarak replike eder, varyans swapının adil fiyatı onun risk-nötr beklentisidir.</b>"),
    dict(id="c14-024", t="varyasyon", src=S + "420–423",
         q="Varyasyon: Aynı ATM call pozisyonunda vol %20 → %25'e çıkarsa vega yaklaşımıyla kazanç? S = 110'a kaymışsa?",
         a="\\(\\Delta\\sigma^2=.0625-.04=.0225\\). S = 100: \\(3{,}152\\times.0225\\approx\\$71\\). S = 110: vega 1,062 → \\(\\approx\\$24\\). Volatilite σ'da 5 puan arttı ama varyansta kazanç S'nin nerede olduğuna çok bağlı."),
    dict(id="c14-025", t="uygulama", src=S + "424–432",
         q="Haftalık uygulama: BIST30 (VİOP) endeks opsiyonlarında likit strike'lardan 1/K² ağırlıklı OTM put + call şeridi kur, Black-Scholes ile toplam varyans vega'sını S'ye göre çiz. Yaklaşık sabit vega bölgesi ne kadar geniş? Smile'ı hesaba katınca ne değişiyor?",
         a="Açık uçlu. Kontrol: tek ATM opsiyonun vega'sı strike'tan uzaklaştıkça hızla düşer; şerit düz bir bölge vermeli. Likit strike sayısı ve aralıkları bölgenin genişliğini belirler. Kontrat şartları ve likit strike'ları güncel VİOP verisinden doğrula."),
    dict(id="c14-026", t="uygulama", src=S + "428–430",
         q="Haftalık uygulama: USD/TRY ya da BIST100 için son 3 ayın günlük kapanışlarıyla gerçekleşen varyansı (μ = 0) hesapla; aynı vadenin ATM implied volatilitesiyle karşılaştır. Fark neyi söyler?",
         a="Açık uçlu. Formül: \\(\\sigma^2=\\frac{252}{n}\\sum r_i^2\\). Implied > realized ise piyasa volatilite risk primi ödüyor olabilir ya da gelecek için daha yüksek volatilite bekliyor; varyans swap fiyatı ayrıca smile'dan etkilenir."),
]
