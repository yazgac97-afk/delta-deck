CHAPTER = {"no": 22, "title": "Hisse enstrümanlarının mühendisliği: fiyatlama ve replikasyon", "pages": "637–661"}

T4 = [(0, "$t_0$"), (1, "$t_1$"), (2, "$t_2$"), (3, "$t_3$")]
_S = [40 + i for i in range(121)]

DIAGRAMS = {
    "c22_cb_payoff": ("payoff", {"title": "Convertible (vade) = tahvil 100 + n call (nK = 100)",
        "xlabel": r"$S_T$", "ylabel": "Vade değeri",
        "lines": [(_S, [100 for _ in _S], "sadece tahvil anaparası", "dashed"),
                  (_S, [100 + 1.25 * max(s - 80, 0) for s in _S], "convertible = max(100, n·S_T)")],
        "marks": [(80, "K")]}),
    "c22_cb_eq": ("eq", [
        {"title": "Alıcı swap (s al, Libor öde)", "dates": T4, "flows": [
            (1, +0.3, "+s"), (1, -0.3, r"$-L_{t_0}$", False, 0.2), (2, +0.3, "+s"), (2, -0.3, r"$-L_{t_1}$", True, 0.2),
            (3, +0.3, "+s"), (3, -0.3, r"$-L_{t_2}$", True, 0.2)]},
        {"title": "Risksiz değişken mevduat (FRN / repo)", "dates": T4, "flows": [
            (0, -0.7, "−100"), (1, +0.3, r"$+L_{t_0}$"), (2, +0.3, r"$+L_{t_1}$", True), (3, +0.7, r"$+100+L_{t_2}$", True)]},
        {"title": "CDS sat: spread al, temerrütte 100 öde", "dates": T4, "flows": [
            (1, +0.25, "+cds"), (2, +0.25, "+cds"), (3, +0.25, "+cds"), (3, -0.7, "−100 (temerrüt)", True, 0.25)]},
        {"title": "n call (K), sadece temerrüt yoksa", "dates": T4, "flows": [
            (0, -0.4, r"$-nC(t_0)$"), (3, +0.7, r"$n(S_T-K)^+$", True)]},
    ], ["+", "+", "+"]),
    "c22_revcb": ("payoff", {"title": "Reverse convertible = tahvil − n put (yüksek kupon, anapara korumasız)",
        "xlabel": r"$S_T$", "ylabel": "Vade değeri (kupon hariç)",
        "lines": [(_S, [100 for _ in _S], "vanilya tahvil", "dashed"),
                  (_S, [100 - 1.25 * max(80 - s, 0) for s in _S], "reverse convertible = min(100, n·S_T)")],
        "marks": [(80, "K")]}),
    "c22_abs": {"title": "Securitization: alacaklar SPV'ye 'true sale', SPV ABS ihraç eder",
        "dates": [(0, "ihraççı"), (1, "SPV 1"), (2, "SPV 2"), (3, "yat. bankası"), (4, "yatırımcı")],
        "flows": [(1, +0.5, "alacaklar →"), (2, +0.5, "alacaklar →"), (3, +0.5, "ABS"), (4, +0.5, "anapara+faiz"),
                  (0, -0.5, "← nakit"), (1, -0.5, "← nakit"), (2, -0.5, "← nakit"), (3, -0.5, "← nakit")],
        "note": "SPV iflastan uzak (bankruptcy remote)"},
}

S = "s. "
CARDS = [
    dict(id="c22-001", t="atom", src=S + "637",
         q="Hisse analizini sabit getiriden zorlaştıran şey nedir? (sabit getirinin dört 'lüksü')",
         a="Sabit getiride: (1) payoff'lar genelde bilinen ve 'sabit', (2) belirli <b>vade</b>, (3) az sayıda bilinen risk faktörüne bağlı basit akışlar, vade yapısı doğru hesaplanır, (4) replikasyonu kolaylaştıran likit türevler (swap, FRA, futures). "
           "Hissede: belirli vade yok; şeffaf olmayan idiyosenkratik riskler; gelecek akışların zamanlaması ve büyüklüğü bilinmez; büyüme, yatırım ve yönetim kararları; replikasyon için kullanılabilir likit türev az. Yine de ilkeler aynı olmalı: sabit getiride mümkün olan, <b>prensipte</b> hissede de mümkün; ama yaklaşım zorlaşır, başarı oranı düşebilir.",
         ex="Dipnot 1: hisseye yazılı opsiyonlarla bir miktar replikasyon mümkün, ama kuponlu tahvili sıfır kuponlara ayırmaktan çok farklı."),
    dict(id="c22-002", t="atom", src=S + "638",
         q="Hissedeki iki ek zorluk ve securitization ile hibrit varlıkların ortak noktası nedir?",
         a="(1) Hisse analizi temeldeki <b>kazançları</b> projekte etmeyi gerektirebilir (hissenin örtük akışları hiç tam bilinmez). (2) Temel teorem 'gerçek beklenen getiri'yi risksiz getiriyle değiştirerek bunu aşar, ama bu her zaman yapılamaz; bazı işlerde gerçek dünya olasılıklarıyla projeksiyon şart. "
           "Securitization ve hibrit varlık yaratma <b>benzer prosedürler, farklı amaçlar</b>: ihraççı için bilanço sorununa çözüm ve daha düşük fonlama maliyeti; yatırımcı için önceden erişemediği payoff'lar ve daha iyi çeşitlendirme; hibrit = hazır karmaşık portföy. Mühendislik bu sınıfa içkin; fiyatlama ve risk yönetimi sonra basittir."),
    dict(id="c22-003", t="atom", src=S + "638",
         q="Tahvil ile hisse arasındaki temel hukuki/ekonomik fark nedir? Euro-equity istisnası?",
         a="Tahvil: bilinen tarihlerde bilinen (bazen değişken) akış vaadi; sahibi <b>borç veren</b> → kovenantlar. Hisse: ihraççının <b>mülkiyetine</b> ortaklık; kârdan doğrudan yararlanır, zarardan etkilenir; şirketi hissedarların seçtikleri yönetir. Hisse, dayanak akışları şirketin gelecek kazançları olan işlem gören menkul. "
           "Euro-equity: hamiline, kayıtsız; sahibi anonim, oy hakkı yok ama kazançlara erişimi var → 'gerçek' sahip değil."),
    dict(id="c22-004", t="formul", src=S + "638–640 (denklem 1–7, Şekil 22-1)",
         q="3 dönemlik temerrütsüz kuponlu tahvili sıfır kuponlarla replike et ve risk-nötr fiyat gösterimini yaz.",
         a="\\(P(t_0,T)\\) dolarla: (a) kısa faizde yenile → \\(P(1+\\delta L_{t_0})(1+\\delta L_{t_1})(1+\\delta L_{t_2})\\); (b) tahvili al; (c) k adet hisse al. "
           "Portföy \\(\\{c\\ B(t_0,t_1),\\ c\\ B(t_0,t_2),\\ (c+100)\\ B(t_0,t_3)\\}\\) aynı akışı verir → \\(P=cB_1+cB_2+(c+100)B_3\\); \\(B(t_0,t_1)=\\frac{1}{1+\\delta L_{t_0}}\\), sonrakiler beklenti:"
           "\\[P(t_0,T)=E^{\\tilde P}_{t_0}\\left[\\frac{c}{1+\\delta L_{t_0}}+\\frac{c}{(1+\\delta L_{t_0})(1+\\delta L_{t_1})}+\\frac{c+100}{(1+\\delta L_{t_0})(1+\\delta L_{t_1})(1+\\delta L_{t_2})}\\right]\\]"
           "Henüz operasyonel formül değil, bir <b>gösterim</b> (beklenti operatörü içeriyor)."),
    dict(id="c22-005", t="atom", src=S + "640 (denklem 8)",
         q="Aynı yöntemi hisseye uygularken (\\(\\{e_{t_i}\\) adet \\(B(t_0,t_i)\\}\\)) iki sorun nedir?",
         a="Varsayımlar: temettü yok, bölünme/sermaye artırımı yok, piyasa endeksi var. (1) Şirketin kazançlarıyla vaat ettiği dolarlar ile sıfır kuponların vaat ettiği dolarların <b>kredi riski</b> aynı değil → \\(B(t_0,t_i)\\) \\(e_{t_i}\\) için uygun bugünkü değer olmayabilir (kredi riski yok varsayımıyla giderilir). "
           "(2) Kuponlar sabitti ve <b>sabit ağırlıklar</b> veriyordu; gelecek kazançlar \\(e_{t_i}\\) <b>rassal</b> → portföy ağırlıkları bilinmez, portföy replike eden portföy olamaz. Fiyatlama mantığı aynı değil; ek kısıtlayıcı varsayımlarla benzer bir yol: tek faktörlü hali <b>CAPM</b>."),
    dict(id="c22-006", t="formul", src=S + "640–641 (denklem 9–12)",
         q="İki faktörlü (biri çeşitlendirilebilir) model ve hissenin gerçek dünya değerleme gösterimi.",
         a="Risk-nötr: \\(\\Delta S_t=rS_t\\Delta+\\sigma_sS_t\\Delta W_{st}+\\sigma_mS_t\\Delta W_{mt}\\), \\(\\Delta Z_t=rZ_t\\Delta+\\sigma Z_t\\Delta W_{mt}\\). \\(W_{st}\\): hisseye özgü, <b>çeşitlendirilebilir</b>; \\(W_{mt}\\): endeksi etkileyen, çeşitlendirilemez. İki faktör var ama biri gerçek bir risk değil (yine de bir dalgalanma kaynağı). "
           "Gerçek dünya olasılığı P ve şirketin dolarına uygun iskonto oranı \\(d_t\\) ile:"
           "\\[S_t=E^P_t\\left[\\sum_{i=1}^\\infty\\frac{e_{t+i}}{\\prod_{j=1}^i(1+d_{t+j})}\\right],\\quad d_t\\ne r\\]"),
    dict(id="c22-007", t="formul", src=S + "641–642 (denklem 13–18)",
         q="Beta ve CAPM getirisini kitabın argümanıyla türet.",
         a="Denge koşulu: <b>çeşitlendirilebilir riskin fiyatı sıfır</b>. \\(\\Delta W_{mt}=\\frac{\\Delta Z_t-rZ_t\\Delta}{\\sigma Z_t}\\)'yi hisse denklemine koy, \\(\\sigma_mS_t\\)'ye böl: \\(\\frac{\\Delta S-rS\\Delta}{\\sigma_mS}=\\frac{\\sigma_s}{\\sigma_m}\\Delta W_s+\\frac{\\Delta Z-rZ\\Delta}{\\sigma Z}\\). Çeşitlendirilebilir terim beklentide düşer: \\(\\frac{R^s\\Delta-r\\Delta}{\\sigma_m}=\\frac{R^m\\Delta-r\\Delta}{\\sigma}\\). \\(\\sigma_m=\\beta\\sigma\\) ile:"
           "\\[R^s_t=r+\\beta(R^m_t-r)\\]"
           "Kazançları iskontolamak için oran. β = hisse ve endeks getirileri kovaryansı / endeks getirisinin varyansı (dipnot 5)."),
    dict(id="c22-008", t="formul", src=S + "642–643 (denklem 20–21, Şekil 22-2)",
         q="Tahvil gösterimi FRA'larla nasıl operasyonel formüle çevrilir?",
         a="FRA'lar piyasanın bilinmeyen \\(L_{t_1}\\), \\(L_{t_2}\\) karşılığında bilinen \\(F(t_0,t_1)\\), \\(F(t_0,t_2)\\) ödemeye razı olduğunu gösterir → risk primleri zaten forward'larda. Arbitrajsızlık rassal Libor'ları forward'larla 'değiştirmeye' izin verir:"
           "\\[P(t_0,T)=\\frac{c}{1+\\delta L_{t_0}}+\\frac{c}{(1+\\delta L_{t_0})(1+\\delta F(t_0,t_1))}+\\frac{c+100}{(1+\\delta L_{t_0})(1+\\delta F(t_0,t_1))(1+\\delta F(t_0,t_2))}\\]"
           "Tek gereken piyasadan spot ve forward Libor'ları alıp koymak."),
    dict(id="c22-009", t="formul", src=S + "643 (denklem 22–24)",
         q="Hisse için operasyonel formüle hangi varsayımlarla ulaşılır? Analistlerin kullandığı formül.",
         a="(1) Sonsuz toplamı büyük ama sonlu n'de kes. (2) Kazançlar sabit büyüme g ile: \\(e_{t+i}=e_t(1+g)^i\\). (3) Ekonometrik ya da yargısal olarak \\(e_t\\), β, \\(R^m_{t+i}\\)'yi tahmin et:"
           "\\[S_t=\\sum_{i=1}^n\\frac{e_t(1+g)^i}{\\prod_{j=1}^i[1+(r+\\beta(R^m_{t+j}-r))]}\\]"
           "Çoğu hisse analisti bu mantığın bir versiyonunu kullanır; varsayımlar sabit getiriden daha çok ve daha güçlü."),
    dict(id="c22-010", t="atom", src=S + "643–644",
         q="Sabit getiri değerlemesi neden basit, hisse değerlemesi hangi ek kısıtları gerektirir? (3 + 3)",
         a="Sabit getiri: (1) c bilinir → ağırlıkları kupona bağlı sıfır kuponlarla replike eden portföy kolay; (2) vade bilinen ve sonlu → sonlu sayıda enstrüman; (3) FRA'lar bilinmeyenleri piyasa-eşdeğeri bilinen dolar miktarlarıyla 'değiştirmeye' izin verir. "
           "Hisse: (1) piyasa getirisi için bir <b>model</b> benimsenmeli; (2) modelde <b>faktör sayısı</b> açıkça belirtilmeli; (3) çeşitlendirilebilir risklerin ödüllendirilmediği ve sadece çeşitlendirilemez volatilitenin 'önemli' olduğu <b>ekonomik denge</b> çağrılmalı."),
    dict(id="c22-011", t="atom", src=S + "644",
         q="Şirketlerin hisse bağlantılı mühendislikteki dört amacı nedir? Ürünlerin üç grubu?",
         a="Amaçlar: (1) hisse finansmanının <b>maliyetini düşürmek</b>, (2) <b>bilanço kompozisyonunu</b> değiştirmek, (3) faiz, borsa ve kur yönüne göre ihracı daha iyi <b>zamanlamak</b>, (4) <b>yatırımcı tabanını genişletmek</b>. "
           "Gruplar: (1) en eski ve bilinen hisse bağlantılılar: <b>convertible</b>'lar ve warrant'lı tahviller (tüm mühendislik meselelerini açıklar); (2) hisse yerine endeks kullanan <b>endeks bağlantılı</b> ürünler; (3) daha geniş uygulamalı yeni <b>hibrit</b> menkuller.",
         ex="Dipnot 6: borç ile hisse arasında bir de 'mezzanine finansman' var."),
    dict(id="c22-012", t="atom", src=S + "645 (Şekil 22-3, denklem 25)",
         q="Hisse bağlantılı ürünlerin üç temel yapı taşı ve iki tamamlayıcısı nedir?",
         a="(1) Şirketin <b>düz kuponlu tahvili</b> (temerrütsüz varsayım, kupon c, par'dan 100, örnekte 3 yıl). (2) Temettü ödeyen <b>hisse</b> (fiyat \\(S_t\\), rassal temettüler, iflas yok). (3) Hisseye yazılı Avrupa <b>call</b>: vade T, strike K, prim \\(C(t_0)\\), \\(C(T)=\\max[S_T-K,0]\\). "
           "Tamamlayıcılar: tahvil üzerine (Avrupa) <b>call</b> ve özel durumlarda <b>CDS</b>."),
    dict(id="c22-013", t="diyagram", src=S + "646–647 (Şekil 22-4, denklem 26–28)", img="c22_cb_payoff",
         q="Temerrütsüz convertible'ı engineer et: portföy, vade payoff'u ve getiri neden kupondan düşük?",
         a="\\[\\text{Portföy}=\\{1\\text{ tahvil},\\ n\\text{ adet hisse call'u},\\ nK=100\\}\\]"
           "ITM'de \\(n[S_T-K]\\): n hisseyi \\(nK=100\\)'e almak = anaparayla hisse almak → vadede \\(\\max(100,nS_T)\\). Yatırımcı \\(100+nC(t_0)\\) öder, c kuponları alır. Opsiyon OTM biterse (bond <b>fails to convert</b>) bu, par üstünden alınmış kuponlu tahvil:"
           "\\[100+nC(t_0)=\\frac{c}{1+y}+\\frac{c}{(1+y)^2}+\\frac{c+100}{(1+y)^3}\\Rightarrow y\\lt c\\]"
           "Fiyatlama: bileşenleri ayrı fiyatla, topla."),
    dict(id="c22-014", t="kullanim", src=S + "647–648 (Derivatives Week)",
         q="Convertible arbitraj hedge fonları neden CDS piyasasına yöneldi? Asset swap neden 'optimal' ama zorlaştı?",
         a="Yatırım dereceli convertible ihraçları arttı, ABD asset swap piyasası illikitleşti, portföylerin kredi duyarlılığı yükseldi. Fonlar CDS'le convertible'dan <b>kredi riskini soyup</b> örtük hisse türevi + faiz riski bırakıyor (faiz riski futures/hazine ile); convertible fiyatına göre bu çoğu zaman hisse opsiyonunu doğrudan almaktan ucuz. "
           "Asset swap (hisse türevini convertible'dan ayırma) optimal: pozisyonu ucuza fonlar, faiz ve kredi riskini tek hamlede alır; ama son 12–18 ayda ihraççı kredi kalitesi düştüğü için asset swap'ın karşı tarafını bulmak zorlaştı."),
    dict(id="c22-015", t="diyagram", src=S + "648–649 (Şekil 22-5, denklem 29)", img="c22_cb_eq",
         q="Kredi riskli convertible için kontrat denklemini yaz. Örtük call'u izole etmek için ne yapılır?",
         a="Varsayımlar: tahvil kredi riskli; tahvil sadece şirket temerrüde düşmezse convert eder (\\(S_T\\gt K\\)). Riskli tahvil = alıcı swap + mevduat + CDS (Bölüm 16):"
           "\\[\\text{Riskli convertible}=\\text{3 dönemlik alıcı swap}+\\text{3 dönemlik risksiz FRN (ya da repo)}+\\text{3 dönemlik CDS (satış)}+n\\text{ call (strike }K)\\]"
           "Call'u izole etmek için: (1) <b>payer swap</b>'a gir, (2) CDS ile temerrüt <b>koruması al</b>, (3) değişken Libor'la <b>borçlan</b>, (4) <b>convertible'ı al</b> — okumadaki fonların yaptığı tam olarak bu."),
    dict(id="c22-016", t="formul", src=S + "650–651 (denklem 30–32, Şekil 22-6)",
         q="İki para birimli convertible (USD tahvil, baht hisse): dönüşüm koşulu ve örtük kur opsiyonu.",
         a="Sadece \\(100\\$=Kn\\) değil, \\(e_t\\,100\\$=Kn\\) gerekir (\\(e_t\\): 1 USD'nin baht fiyatı, K baht, nominal USD; genelde cari kur). Dönüşüm sadece"
           "\\[nS_{t_3}\\gt100\\,e_{t_3}\\]"
           "ise olur. Hisseler yükselip kur sabitse dönüşür: Thai şirket yükümlülüğünü <b>kendi hisseleriyle</b> öder. Ama baht devalüe olursa (\\(e_t\\) artarsa) hisseler yükselse bile 100\\$'ın baht değeri \\(nS_T\\)'den büyük kalabilir → dönüşüm olmaz, şirket büyük bir <b>dolar nakit çıkışı</b>yla yüzleşir — tam da uluslararası piyasaların dolar borcunu çevirmeye gönüllü olmadığı kötü bir anda. Ana para birimiyle ihraç edilip yerli hisseye yazılan convertible <b>kur maruziyeti</b> taşır (kur üzerine örtük call/put).",
         ex="Kitap 'S·n/e_{t0}' yazıyor; dönüşüm karşılaştırması vadedeki kurla (e_{t3}) yapılır."),
    dict(id="c22-017", t="formul", src=S + "651–652 (denklem 33)",
         q="Callable convertible: ihraççıya ne hakkı verir ve hangi iki koşulda dönüşümü zorlar? Faydası?",
         a="Vade T ise U < T'de tahvili"
           "\\[\\max[\\$100,\\ nS_U]\\]"
           "fiyatından geri alma hakkı (tahvil üzerine call) → ihraççı dönüşümü <b>zorlayabilir</b>. Koşullar: (1) hisse dönüşüm fiyatının (K) üstünde işlem görüyor; (2) beklenen gelecek temettüler convertible'ın cari kuponundan düşük. "
           "Fayda: bilançodaki borç hisseye dönüşür (önemli oranları etkiler); şirketin anlık nakit akışı iyileşir."),
    dict(id="c22-018", t="atom", src=S + "652",
         q="Exchangeable nedir? Convertible'dan fiyatlama ve sulandırma (dilution) açısından farkı?",
         a="A şirketi B'de pay edinmişse, dönüşümü <b>B'nin</b> hisselerine olan tahvil satabilir. Mühendislik yapısı aynı; ama <b>iki kredi</b> fiyatı etkiler (ihraççı ve dönüşülen şirket). "
           "Dilution: convertible dönüşünce yeni hisse → sulandırma olabilir; exchangeable'da değişilen hisseler genelde <b>serbest dolaşımdan</b> gelir.",
         ex="Dipnot 11: LYON — dayanak kuponlu değil, uzun vadeli iskontolu tahvil."),
    dict(id="c22-019", t="atom", src=S + "652",
         q="İhraççı açısından convertible'ın dört kullanımı nedir? Yatırımcı açısından cazibesi?",
         a="Yatırımcı: hisse fiyatına maruziyet; S çok artarsa tahvil hisse portföyüne döner; dönüşmezse asgari gelir ve (temerrüt yoksa) anapara. "
           "İhraççı: (1) düz tahvilden <b>düşük kupon</b> → fon 'görünürde' daha ucuz; (2) <b>bilanço yönetimi</b>: hisse bağlantılı sermaye hisse sayılırsa borç/özkaynak gibi oranlara etkisi azalır (ama rating ajansları düz convertible'ı genelde borç sayar); (3) dönüşüm olursa hisseler ihraç anındakinden <b>yüksek fiyattan</b> satılmış olur; (4) Euro-convertible olarak satılıp <b>yeni yatırımcı tabanına</b> ulaşılır. Diğer enstrümanlarla birlikte önemli ve ince <b>vergi</b> avantajları olabilir."),
    dict(id="c22-020", t="kullanim", src=S + "653 (Derivatives Week 2000)",
         q="ABC Capital örneği: iki total return swap neden ve nasıl kuruldu? Convertible arbitrajın kendisi neydi?",
         a="Cox Communications'ın Sprint PCS'e değiştirilebilir imtiyazlı hissesi (154,000) üzerine TRS: fon 3 aylık Libor + 50 bp öder, imtiyazlının getirisini alır. Sprint PCS (225,000) üzerine TRS: fon hisse getirisini öder, Libor − 25 bp alır. ~13 ay. "
           "Neden: <b>vergi</b>. Pozisyonlar Cayman'da; ABD ile vergi anlaşması yok → bu menkullerin geliri %30 stopaja tabi; TRS ile fiziki sahiplik yok → stopaj yok. "
           "Arbitraj: exchangeable imtiyazlıyı al (USD76.50'den işlem görüyor, modele göre ~USD87), örtük hisse opsiyonunu nakit hisseyle <b>delta hedge</b> et. Model: dayanağın volatilitesi, ihraççının kredi kalitesi, convertible özellikleri; piyasa karmaşık özellikleri ve telekom sektöründeki genel durgunluğu fiyatlamıyor olabilir."),
    dict(id="c22-021", t="atom", src=S + "653",
         q="Warrant'ları convertible'lardan ayıran üç fark nedir? Hangisi hangi para birimli borçluya uygun?",
         a="(1) Warrant tahvilden <b>ayrılabilir</b> ve ayrı satılabilir → anapara her zaman vadede ödenmeli; warrant sayısı kullanım nakit girişinin anapara çıkışına eşit olacağı şekilde seçilmek zorunda değil → yatırımcı aynı ihraçtan hem borç hem hisseyle kalabilir. "
           "(2) Convertible'da kur sabit; warrant'ta öyle bir zorunluluk yok → <b>kur üzerine örtük opsiyon yok</b>. Bu yüzden warrant'lar <b>güçlü</b> para birimli borçlulara, convertible'lar <b>zayıf</b> para birimli borçlulara daha cazip. "
           "(3) Ayrılabilir olduğundan warrant'ın dönüşümü <b>zorlanamaz</b>; tahvil call edilebilir ama dönüşüm şart değil."),
    dict(id="c22-022", t="atom", src=S + "654",
         q="Securitization'ın temel fikri nedir? Neden fonlama maliyetini düşürür?",
         a="Şirket, farklı kredi notlarına sahip gelecek akışların alıcısı olarak görülebilir. Normal borç ihracı alacakların <b>ortalama</b> kalitesine dayanır (şirketin notu). Bunun yerine sadece alacakların <b>yüksek notlu alt kümesine</b> dayalı özel tahviller ihraç edilir → temerrüt olasılığı düşük → fonlama maliyeti belirgin düşer. "
           "Securitization, şirketin notundan <b>yüksek notlu</b> borç ihraç etmenin ve akışları yeniden paketlemenin yolu. Mühendislik: akışları analiz et, optimal sepeti seç, özel tahvillerle sat; ayrıca (1) hukuki, (2) bilanço, (3) vergi boyutları var."),
    dict(id="c22-023", t="formul", src=S + "654–655 (Şekil 22-7)",
         q="Üç akışlı banka örneği (BBB kredi kartı, B, A mortgage): şirket notu ne olur, hangi paketleme seçenekleri var?",
         a="Sadece bu üç akışı alacak ve benzer yükümlülükleri olan şirketin ortalama notu belki <b>~BBB+</b>; kurumsal tahvili BBB+ spread taşır. (İnsanlar mortgage'ı teminatsız kredi kartından daha düzenli öder → mortgage akışı A.) "
           "(1) Sadece akış 3'ü (A) 'sat' ve ihracı ona dayandır → çok daha düşük temerrüt olasılığı, düşük faiz. (2) Akış 1 + 3 → biraz daha düşük not, fonlama maliyeti yine genel ihraçtan düşük, ama daha büyük havuz → <b>daha fazla</b> borçlanılabilir."),
    dict(id="c22-024", t="diyagram", src=S + "655–656 (Şekil 22-8)", img="c22_abs",
         q="Kritik adım: alacakların ABS'yi gerçekten desteklemesi nasıl sağlanır? Bankruptcy-remote SPV ve 'true sale'.",
         a="ABS ihracından sonra yeni alacakları işleyen ve nakdi kullanan yine şirket → akışların başka amaçla kullanılmaması ve iflasta orada olması gerekir. "
           "(1) Şirket tek amacı ABS yapılandırma aracı olmak olan, çoğu zaman bağımsız bir kabuk şirket (<b>SPV</b>) kurar. (2) SPV <b>iflastan uzak</b> yapılır: anlamlı ekonomik faaliyeti olmadığından kendi temerrüt olasılığı sıfır; şirket batarsa akışlar SPV'de kalır. (3) Hukuken akışlar SPV'ye <b>satılır</b>: 'true sale at law' (saygın bir hukuk bürosunun görüş yazısıyla teyit). "
           "Birden çok SPV katmanlanabilir: vergi, bilanço, diğer düzenlemeler için. İlk SPV şirketin iştiraki (akışları 'satın alabilsin' diye) ama akışlar orada kalırsa hâlâ şirket bilançosunda. Yatırım bankası ABS'nin satışını yapar. Amaçlar: fonlama maliyeti, bilanço yönetimi, vergi/muhasebe kısıtları.",
         ex="Dipnot 13: iflastan uzak SPV bile akışların orada olacağını tam garanti etmez; iflas kaotik ve hukuken zor olabilir."),
    dict(id="c22-025", t="atom", src=S + "656–657",
         q="Securitization'ı kredi satışı (whole-loan sale) ve teminatlı borçlanmayla karşılaştır.",
         a="Genel: fonlama biçimi, kısıtsız, KOBİ'ler için <b>bilanço dışı</b> likidite, çeşitlendirilmiş fonlama kaynağı → kaldıracı düşürebilir; daha az kamuya açıklama. Ne teminatlı kurumsal finansman ne varlık satışı: ikisinin <b>hibriti</b>. "
           "<b>Kredi satışı</b>: securitization servis tutulur (service-retained), kredi satışı servis devredilir; kredi satışında kredi ve erken ödeme riskinin %100'ü transfer, securitization'da bir kısmı tutulabilir; kredi satışı genelde primle, securitization par civarında; securitization'da akışlar önce kısa vadede yatırılıp sonra tahvil sahiplerine aktarılır (yatırımcı servis kurumundan sonra alır); kredi iyileştirme kâğıdı daha likit yapar. "
           "<b>Teminatlı borçlanma</b>: ABS'de ihraççı şirket ABS'den <b>sorumlu değil</b>; ayrı tüzel kişi borçlanır ve varlığın hukuki sahibi olur → tahvil sahiplerinin <b>mülkiyet</b> hakkı var; teminatlı borçlanmada sadece <b>teminat (security) hakkı</b>."),
    dict(id="c22-026", t="diyagram", src=S + "658 (Alıştırma 1)", img="c22_revcb",
         q="Alıştırma (IFR 1998): reverse convertible'ı riskli tahvil + opsiyona ayrıştır. Getirisi neden yüksek, anapara neden korumasız? İtalya neden vergiyi tartışıyordu?",
         a="Reverse convertible = riskli tahvil + <b>kısa hisse put'u</b> (n adet, strike K): hisse vadede seviyenin üstündeyse yüksek kupon + normal itfa; altındaysa yatırımcı nakit yerine <b>fiziki hisse</b> alır → düşük seviyeden uzun hisse, anapara erozyonu. Satılan put'un primi kuponu yükseltir. "
           "Riskli tahvilde de anapara korumalı değildir (temerrüt), ama kayıp kredi olayına bağlı; reverse convertible'da <b>hisse düşüşüne</b> bağlı (piyasa riski). İtalya Merkez Bankası yatırımcıların bunları anapara korumalı sabit getirili sanabileceğinden endişeliydi; 'anormal menkul' sayılırsa kupon %27 (normal %12.5) vergilenecekti → lira ihraçları durdu."),
    dict(id="c22-027", t="kullanim", src=S + "659–661 (Vaka)",
         q="Vaka (IFR 1998): uzun vadeli implied vol neden squeeze oldu? Reverse convertible 'seli'nin nedeni ve yapısı?",
         a="Okuma 1: garantili hisse fonları patlayınca düzenleyiciler bankalardan uzun vadeli opsiyon aldı; doğal satıcı yok → <b>vol short squeeze</b>; kısa opsiyonlarını kapatan bankalar vol'ü daha da itti (zincirleme). Bazıları risk kontrolcülerin dar limitlerini suçladı; bazıları vol'ün <b>ortalamaya döneceğini</b> savundu (3 yıllık FTSE 100 tarihsel vol ~%11, implied çok yüksek) → hedge fonlar uzun vadeli vol sattı. Garantili ürünlerde taban (opsiyon) pahalanınca <b>katılım oranları düştü</b>. "
           "Okuma 2: Avrupa endeks vol'leri yılbaşından beri %20'lerin üst kısmında → reverse convertible yüksek vol'den yararlanmanın ideal yolu ('sel'); İsviçre ve Almanya'dan Avrupa'ya yayıldı. Yapı: hisseye referanslı gömülü <b>put</b>'lu kredi ürünü; örn. Credit Lyonnais: VW (%10 kupon), Telecom Italia (%11), ABN AMRO; son gün hisse başlangıcın %95'i ya da üstündeyse %100 nakit, altındaysa fiziki hisse.",
         ex="Vaka soruları: volatilite modelleri (ortalamaya dönen), conversion premium, dilution, sentetik convertible, Fransız düzenleyicilerin reverse convertible'a bakışı."),
    dict(id="c22-028", t="zorlayici", src=S + "637–657",
         q="Bölüm 22'yi iki kontrat denklemi ve tek cümleye indir.",
         a="Riskli convertible = alıcı swap + risksiz FRN + CDS (satış) + n call; reverse convertible = riskli tahvil − n put. Değerleme: \\(S_t=\\sum\\frac{e_t(1+g)^i}{\\prod[1+r+\\beta(R^m-r)]}\\). "
           "Cümle: <b>Hissede rassal kazançlar sabit ağırlıklı replikasyonu engeller, bu yüzden CAPM gibi model ve denge varsayımları gerekir; ama hisse bağlantılı ürünler (convertible, exchangeable, warrant, reverse convertible) ve securitization yine bilinen yapı taşlarının (tahvil, swap, CDS, opsiyon, SPV) toplamıdır.</b>"),
    dict(id="c22-029", t="varyasyon", src=S + "646–647",
         q="Varyasyon: Temerrütsüz 3 yıllık convertible, c = %3, n = 1.25 (K = 80), call primi 6 (hisse başına). Yatırımcının ödediği fiyat ve opsiyon OTM biterse getiri (yaklaşık)?",
         a="Fiyat \\(100+nC=100+1.25\\times6=\\)<b>107.5</b>. OTM biterse: \\(107.5=\\frac{3}{1+y}+\\frac{3}{(1+y)^2}+\\frac{103}{(1+y)^3}\\Rightarrow y\\approx\\)<b>%0.48</b> (kupon %3'ün çok altında). Bu, hisse yükselişine katılımın bedeli."),
    dict(id="c22-030", t="uygulama", src=S + "640–643",
         q="Haftalık uygulama: Bir BIST30 hissesinin son 2 yıllık haftalık getirileriyle BIST100'e göre β'sını hesapla; güncel DİBS faizi ve bir piyasa risk primi varsayımıyla CAPM getirisini bul; analist kazanç tahmini (EPS) ve büyüme varsayımıyla (24) formülünden değer çıkar. Hangi varsayım sonucu en çok değiştiriyor?",
         a="Açık uçlu. β = Cov(r_s, r_m)/Var(r_m). Duyarlılık: g ve risk primi küçük değişimlerde değeri büyük oynatır (kitabın uyarısı: hisse değerlemesi sabit getiriden çok daha fazla ve güçlü varsayıma dayanır). Veri kaynağını ve tarihini not et."),
    dict(id="c22-031", t="uygulama", src=S + "648–651",
         q="Haftalık uygulama: Bir Türk şirketinin döviz cinsi convertible ya da exchangeable tahvilini (izahname/KAP'tan) bul. Kontrat denklemini yaz: riskli tahvil (swap + FRN + CDS) + hisse call'u + (varsa) kur bileşeni. Dönüşüm koşulunu \\(nS_T\\gt100\\,e_T\\) biçiminde yaz; TL değer kaybı dönüşüm olasılığını nasıl etkiler?",
         a="Açık uçlu. TL değer kaybederse (e artarsa) aynı TL hisse fiyatında dönüşüm zorlaşır → şirket döviz anaparayı nakit ödemek zorunda kalabilir (Thai örneği). Kur sabitlenmiş mi, dönüşüm fiyatı hangi para biriminde, call özelliği var mı — belge üzerinden doğrula."),
    dict(id="c22-032", t="uygulama", src=S + "654–657",
         q="Haftalık uygulama: Türkiye'de varlığa dayalı menkul kıymet (VDMK) ya da varlık teminatlı menkul kıymet (VTMK) ihracı bul. Hangi alacaklar devredilmiş, yapı 'true sale' mi yoksa teminatlı mı, ihraççının notu ile ihracın notu arasında fark var mı?",
         a="Açık uçlu. Kitabın ayrımı: securitization'da tahvil sahiplerinin <b>mülkiyet</b> hakkı (SPV/fon varlığın sahibi), teminatlı borçlanmada <b>teminat</b> hakkı. Türkiye'deki yapının hukuki niteliğini SPK mevzuatı ve ihraç belgesinden kontrol et; tahmin etme."),
]
