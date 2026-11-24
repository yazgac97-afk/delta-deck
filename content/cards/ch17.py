CHAPTER = {"no": 17, "title": "Yapılandırılmış ürün mühendisliğinin temelleri", "pages": "513–545"}

_S = [60 + i for i in range(81)]

DIAGRAMS = {
    "c17_pp": ("payoff", {"title": "Anapara korumalı not: sıfır kupon + call (vade getirisi)",
        "xlabel": r"$S_T$", "ylabel": "Vade ödemesi",
        "lines": [(_S, [100 + 0.6 * max(x - 100, 0) for x in _S], "100 + λ·(S−K)⁺ (koruma + katılım)"),
                  (_S, [100 for _ in _S], "Sıfır kuponun vade değeri = 100", "dashed")],
        "marks": [(100, "K")]}),
    "c17_capped": ("payoff", {"title": "Tavanlı not: sıfır kupon + K_L call al − K_U call sat",
        "xlabel": r"$S_T$", "ylabel": "Vade ödemesi",
        "lines": [(_S, [100 + 0.9 * (max(x - 100, 0) - max(x - 125, 0)) for x in _S], "kazanç K_U'da tavanlanır, katılım artar"),
                  (_S, [100 + 0.6 * max(x - 100, 0) for x in _S], "tavansız (düşük katılım)", "dashed")],
        "marks": [(100, "K_L"), (125, "K_U")]}),
    "c17_cliquet": {"title": "5 yıllık cliquet: yıllık ATM call'lar, strike her yıl sıfırlanır",
        "dates": [(0, "$t_0$"), (1, "$t_1$"), (2, "$t_2$"), (3, "$t_3$"), (4, "$t_4$"), (5, "$t_5$")],
        "flows": [(0, -0.6, "−prim (t0'da bilinir)"), (1, +0.45, r"$(S_1-S_0)^+$", True), (2, +0.45, r"$(S_2-S_1)^+$", True),
                  (3, +0.45, r"$(S_3-S_2)^+$", True), (4, +0.45, r"$(S_4-S_3)^+$", True), (5, +0.45, r"$(S_5-S_4)^+$", True)]},
    "c17_cms": ("eq", [
        {"title": "Alıcı CMS swap: her yıl o günün 10y swap oranını al, Libor öde", "dates": [(0, "$t_0$"), (1, "$t_1$"), (2, "$t_2$"), (3, "$t_3$")],
         "flows": [(1, +0.45, r"$cms^{10}_{t_0}$"), (1, -0.4, r"$-L_{t_0}$", False, 0.2), (2, +0.45, r"$cms^{10}_{t_1}$", True), (2, -0.4, r"$-L_{t_1}$", True, 0.2),
                   (3, +0.45, r"$cms^{10}_{t_2}$", True), (3, -0.4, r"$-L_{t_2}$", True, 0.2)]},
        {"title": "Libor mevduatı (anapara 100)", "dates": [(0, "$t_0$"), (1, "$t_1$"), (2, "$t_2$"), (3, "$t_3$")],
         "flows": [(0, -0.6, "−100"), (1, +0.4, r"$L_{t_0}$"), (2, +0.4, r"$L_{t_1}$", True), (3, +0.7, r"$100+L_{t_2}$", True)]},
        {"title": "= CMS'e bağlı not (callable ise + kısa Bermudan swaption)", "dates": [(0, "$t_0$"), (1, "$t_1$"), (2, "$t_2$"), (3, "$t_3$")],
         "flows": [(0, -0.6, "−100"), (1, +0.45, r"$cms_{t_0}+\alpha$"), (2, +0.45, r"$cms_{t_1}+\alpha$", True), (3, +0.75, r"$100+cms_{t_2}+\alpha$", True)]},
    ], ["+", "="]),
}

S = "s. "
CARDS = [
    dict(id="c17-001", t="atom", src=S + "513",
         q="Yapılandırılmış ürün nedir? Dört olası amacı/özelliği?",
         a="Hisse, tahvil, döviz gibi temel varlıkları türevlerle paketlemek. Ürüne göre: (1) <b>artırılmış getiri</b> ya da <b>iyileştirilmiş kredi kalitesi</b>, (2) şirketler için daha <b>düşük aktif-pasif yönetimi maliyeti</b>, (3) müşterinin <b>görüşlerini</b> içerir, (4) çoğu zaman <b>anapara korumalı</b>. "
           "Benzetme: hane halkı araba/buzdolabını kendisi yapmaz; 'yapılandırıcı' (structurer) ürünü üretip fonlara, emeklilik fonlarına, sigortacılara ve bireylere satar; görüşler ve risk iştahı değiştikçe ürün de yenilenir."),
    dict(id="c17-002", t="atom", src=S + "514",
         q="Yapılandırılmış ürünlerin 'üretici' (banka) gözünden ikinci yorumu nedir? Örnek?",
         a="Bankalar envanter tutar, maruziyet temin eder/devreder, defter yönetir; bazı pozisyonlar pahalı/riskli olur ya da daha iyi alternatif çıkar → bu maruziyetleri 'başkalarına' satmak. Yapılandırılmış ürün, mevcut riskleri müşteriye <b>dolaylı satma</b> ya da istenen riskleri müşteriden <b>dolaylı alma</b> aracı (bilanço/envanter yönetimi). "
           "Örnek: banka makul fiyattan <b>volatilite almak</b> istiyor ama interbankta yeterli satıcı yok → bireysel yatırımcıdan volatilite alan bir ürün tasarla. Bankaların bilançosunda faiz ve kredi riski çok → ürünlerin önemli kısmı bunlarla ilgili."),
    dict(id="c17-003", t="atom", src=S + "514–515",
         q="Yapılandırılmış ürünlerin dört spesifik amacını örnekleriyle say.",
         a="(1) <b>Getiri artırımı</b>: ek risk ya da vazgeçilen kazanç karşılığı (ör. hisse %12'ye kadar artışta artırılmış getiri, üstü tavanlı; tavanın değeri getiriyi finanse eder). "
           "(2) <b>Kredi iyileştirme</b>: ortalama BBB 100 tahvillik portföy + ilk temerrüde sigorta → ~BBB+. "
           "(3) Müşterinin <b>görüşü</b>ne göre payoff (ör. eğri dikleşecek). (4) <b>Aktif/pasif yönetimi</b> (ör. fonlama maliyeti artacak diyen hazinedara daha ucuz modifiye ödeyici swap)."),
    dict(id="c17-004", t="diyagram", src=S + "515–516 (Şekil 17-1, denklem 1)", img="c17_pp",
         q="Anapara korumalı 'sıfır kupon + call' yapısını kur (N = 100, 5 yıl, faiz r).",
         a="\\(\\frac{100}{(1+r_t)^5}\\)'i 5 yıllık iskonto bonosuna yatır → vadede 100 garanti. Kalanı \\(100-\\frac{100}{(1+r_t)^5}\\) uygun bir call (ya da put) almaya → yükselişe katılım. 1980'lerin sonu ilk anapara korumalı ürünler."),
    dict(id="c17-005", t="diyagram", src=S + "515–517 (Şekil 17-2)", img="c17_capped",
         q="1990'ların başında 'tavanlı' yapı nasıl kuruldu ve neden? Sonra gelen Asya, worst-of ve best-of yapıları?",
         a="İskonto bonosu + \\(K_L\\) call al + \\(K_U\\) call sat (\\(K_L\\lt K_U\\)): ikinci call'un primi daha fazla opsiyon almaya gider → <b>katılım oranı</b> artar, getiri \\(K_U\\)'da tavanlanır. "
           "Asya: endeks kazancı ömür boyunca <b>ortalama</b> olarak. 1990'ların sonu <b>korelasyon</b> ürünleri: <b>worst-of</b> (ör. vadede %170 + 10 hisse/emtianın en kötü getirisi; negatif olabilir ama anapara korumalı), <b>best-of</b> (en iyinin getirisi; yıllık gözlemle her yıl en iyinin kazancı kilitlenir).",
         ex="Yapıların tarihçesi: 1970'lerin sonu stop-loss stratejileri (CPPI ve bariyer opsiyonların öncülleri)."),
    dict(id="c17-006", t="atom", src=S + "515–518",
         q="Hisse yapılandırılmış ürünlerinin dört aracı nedir?",
         a="(1) <b>Vanilya</b> call/put. (2) <b>Touch / dijital</b> opsiyonlar: belli <b>seviyeler</b> geçilirse nakit/varlık öder (çoğu ürün seviye içerir). (3) <b>Rainbow</b> opsiyonlar: bir sepetin maksimum/minimumu üzerine (çoğu ürün birden fazla hisseye bağlı). (4) <b>Cliquet</b>: forward başlangıçlı opsiyonlar → <b>forward volatilite</b>ye bağlı (hem hisse hem sabit getiri ürünlerinde kritik)."),
    dict(id="c17-007", t="formul", src=S + "517–518 (Şekil 17-3, denklem 2)",
         q="Avrupa dijital call ve one-touch opsiyonu tanımla.",
         a="Dijital call (BS, sabit r, payoff \\$R): \\[C_t=e^{-r(T-t)}\\tilde P(S_T\\gt K)R\\]"
           "Vadede ITM biterse önceden belirli nakit (ya da varlık). <b>One-touch</b> call (kitaptaki tanım): \\(S_{t_0}\\lt K\\); vadede \\(K\\lt S_T\\) <b>ve</b> K seviyesi yalnızca <b>bir kez</b> aşıldıysa \\$1 öder. Double-no-touch (DNT) portföyü → FX'te 'wedding cake' yapıları.",
         ex="Piyasadaki standart one-touch, ömür boyunca seviyeye bir kez dokunulursa öder; kitabın tanımı daha dar."),
    dict(id="c17-008", t="formul", src=S + "518 (denklem 3–4)",
         q="Rainbow opsiyon nedir? n = 2 için iki örnek payoff yaz.",
         a="Payoff'u birden fazla varlık fiyatının yollarına bağlı opsiyonlar; ana sınıf <b>worst-of / best-of</b>."
           "\\[\\min[S^1_T-K_1,\\ S^2_T-K_2],\\qquad\\max[0,\\ S^1_T-K_1,\\ S^2_T-K_2]\\]"
           "n daha büyük olabilir ama kalibrasyon ve sayısal yük çok büyük n'i pratik dışı yapar."),
    dict(id="c17-009", t="diyagram", src=S + "518–520 (Şekil 17-4)", img="c17_cliquet",
         q="Cliquet nedir? 5 yıllık S&P cliquet'i her yıl yeni ATM call almaktan ayıran ne? Neden vanilya 5 yıllık ATM call'dan pahalı?",
         a="Önceden satın alınmış, strike'ları <b>ileriye doğru sıfırlanan</b> opsiyonlar serisi: ilk strike biliniyor (ör. 1,419), sonrakiler her dönem sonundaki kapanışa göre (1. yıl 1,450 → 2. yıl strike 1,450). Ödeme genelde her dönem sonunda. "
           "Fark: cliquet'in maliyeti t0'da <b>bilinir</b>; gelecekte alınacak call'ların primi bilinmez → yapılandırıcı maliyetini ancak cliquet'le bilir. "
           "Piyasanın 5 yıl üst üste düşme olasılığı, 5 yıl sonunda aşağıda olma olasılığından düşük; aşağıda bitse bile en az bir yıl yükselmiş olabilir → cliquet daha pahalı. <b>Forward volatilite yüzeyi</b> ile fiyatlanır.",
         ex="Strike'lar k% OTM olarak da sıfırlanabilir."),
    dict(id="c17-010", t="formul", src=S + "520 (denklem 5–6)",
         q="Forward başlangıçlı call'u tanımla. Fiyatı neye indirgenir?",
         a="t1'de başlar, t2'de biter, strike t0'da bilinmiyor: \\(K_{t_1}=\\alpha S_{t_1}\\), \\(0\\lt\\alpha\\le1\\) (α = 1: t1'de ATM)."
           "\\[C(S_{t_0},K_{t_1},\\sigma(t_0,t_1,t_2))=e^{-r(t_2-t_0)}E^{\\tilde P}_{t_0}[(S_{t_2}-\\alpha S_{t_1})^+]\\]"
           "\\(\\sigma(t_0,t_1,t_2)\\): t0'da hesaplanan, [t1,t2]'ye uygulanan <b>forward BS volatilitesi</b>. K yerine αS konunca fiyat sadece \\(S_{t_0}\\)'a ve forward volatiliteye bağlı → sorun likit vanilyalardan forward vol'ü bulmak.",
         ex="Kitapta iskonto \\(e^{r(t_2-t_0)}\\) yazıyor; bugünkü değer için üs negatif olmalı."),
    dict(id="c17-011", t="formul", src=S + "520–521 (denklem 7–12)",
         q="Deterministik (sadece zamana bağlı) anlık volatilitede forward BS volatilitesini türet.",
         a="\\(\\sigma^{T_1}_{BS}=\\sqrt{\\frac{1}{T_1-t_0}\\int_{t_0}^{T_1}\\sigma^2_tdt}\\) (dönemin ortalama volatilitesi). Forward varyans \\((\\sigma^{T_2}_{BS})^2(T_2-t_0)-(\\sigma^{T_1}_{BS})^2(T_1-t_0)\\) →"
           "\\[\\sigma^f_{BS}(T_1,T_2)=\\sqrt{\\frac{1}{T_2-T_1}\\int_{T_1}^{T_2}\\sigma^2_tdt}\\]"
           "Volatilite deterministikse forward BS volatilitesi = forward volatilite; sezgi doğru, volatilite yüzeyinden doğrudan hesaplanır."),
    dict(id="c17-012", t="atom", src=S + "521 (denklem 13–15)",
         q="Stokastik volatilitede forward BS volatilitesi neden basit değildir? Kitabın örneği?",
         a="Örnek: \\(\\sigma(I_t)\\), S'den bağımsız olarak ½ olasılıkla .30, ½ olasılıkla .10. Dönemlerin ortalama varyansından bir 'forward volatilite' hesaplanabilir ama <b>forward implied BS volatilitesi</b> buna eşit olmaz. "
           "Çözüm: stokastik volatiliteyi modelle, vanilyaları Monte Carlo ile fiyatla, sonra implied BS forward volatilitesini geri çıkar. Kaynak: Gatheral (2006).",
         ex="Kitabın (15)'i karışık yazılmış ('(.3)²' ve 'forward vol .2'); ½–½ karışımla beklenen anlık varyans .5(.09) + .5(.01) = .05 → √.05 ≈ .224. Ana mesaj değişmez: stokastik vol'de forward BS vol ≠ forward vol."),
    dict(id="c17-013", t="formul", src=S + "522–523 (Şekil 17-5, denklem 16–20)",
         q="Durum I: yıllık getirinin λ katını (tabanı sıfır) ödeyen 5 yıllık anapara korumalı notu cliquet'le kur.",
         a="\\(g_{t_i}=\\frac{s_{t_i}-s_{t_{i-1}}}{s_{t_{i-1}}}\\), \\(P_{t_i}=\\max[\\lambda g_{t_i}N,0]\\); λ = <b>katılım oranı</b>. Bu bir vanilya + dört forward başlangıçlı opsiyondan oluşan cliquet. "
           "\\(PV=\\frac{100}{(1+r)^5}\\) Hazine'ye; <b>cushion</b> \\(Cu=100-PV\\gt0\\) ile 5 yıllık cliquet al (herhangi bir opsiyon değil, çünkü bilinmeyen yıllık getiriler vaat ediliyor). Forward vol kalibre edilip BS'ye konur. Uzun vadede düşen piyasada bile bazı yıllar pozitif getiri alınabilir."),
    dict(id="c17-014", t="atom", src=S + "523–524 (Şekil 17-6)",
         q="Altiplano (mountain) yapısı nedir? Kitaptaki 5 hisselik örneği engineer et.",
         a="Sepetteki hiçbir hisse bir dönemde K seviyesine (ör. başlangıcın %70'i) inmezse 'büyük' kupon; daha çok hisse bariyere değdikçe kupon düşer (3–4 hissede sıfır). "
           "Örnek (EUR, %100 sermaye garantisi, 2008–2013; Pepsico, JP Morgan, GM, Time Warner, Seven-Eleven): hiçbiri %70 altında settle etmezse %15, biri ederse %7, birden fazlaysa %0.5. "
           "Mühendislik: yatırımcı sıfır kupon tahvil alır + <b>5 dijital put satar</b>; kuponlar dijital primlerinden. Bileşenlerin volatilitesi yüksekse daha yüksek kupon verilebilir."),
    dict(id="c17-015", t="formul", src=S + "524–525 (denklem 21–22)",
         q="Altiplano yatırımcısı korelasyonda uzun mu kısa mı? İki uç durumla göster.",
         a="Her hisse için yıl içinde \\(KS_{t_0}\\)'ın altına inmeme olasılığı \\(1-p\\). Bağımsızsa yüksek kupon olasılığı \\((1-p)^k\\) (k arttıkça düşer). Korelasyon 1 ise tüm hisseler aynı → \\(1-p\\). "
           "\\[(1-p)^k\\lt(1-p)\\quad(k\\gt1)\\]"
           "Korelasyon artınca yüksek kupon olasılığı artar → yatırımcı <b>uzun korelasyon</b>, ihraççı kısa (CDO equity tranşı fiyatlamasına benzer)."),
    dict(id="c17-016", t="atom", src=S + "525",
         q="Himalaya yapısı nedir?",
         a="Sepetteki <b>en iyi</b> hisselerin ortalama performansı üzerine call. Bir versiyon: önceden belirli gözlem tarihlerinde en iyi performans gösteren sırayla sepetten çıkarılır ve getirisi kaydedilir; vadede tüm kaydedilen en iyi getirilerin toplamı ödenir. "
           "Örnek (EUR, 2007–2012, ABD/Avrupa'dan 20 hisse): sepet yükseldiyse kalan menkullerin değerlendirme tarihlerinden birindeki maksimumu; düştüyse son değerlendirme tarihindeki getiri. Rainbow opsiyonlar yazmayı gerektirir."),
    dict(id="c17-017", t="atom", src=S + "525–526",
         q="Napoleon nedir ve neden 'volatility gamma' maliyeti doğurur? 10 hisseli örnekle açıkla.",
         a="Sermaye garantili; her yıl yüksek sabit kupon (ör. %10) <b>artı</b> k hisselik sepetteki en kötü <b>aylık</b> performans (k büyükse muhtemelen negatif). Statik hedge edilemez; dinamik hedge edilen şey dayanak değil <b>volatilite</b>. "
           "Vol çok yüksekken (aylık %50) 1 puan vol değişimi satıcıyı az etkiler (zaten bir hisse negatif olacak) → vol maruziyeti ~0. Vol düşükken (%9) 1 puan çok önemli → satıcı uzun vol. Nötr kalmak için vol düşünce <b>sat</b>, artınca <b>geri al</b> → pahalıyken al, ucuzken sat → hedge maliyeti (vanilya gamma'sının volatilite üzerindeki hali). Beklenen maliyet başlangıç fiyatına katılmazsa ürün yanlış fiyatlanır."),
    dict(id="c17-018", t="atom", src=S + "526–527",
         q="Sabit getiri yapılandırılmış ürünleri hisse ürünlerinden neden daha karmaşıktır? Dört neden.",
         a="(1) Ana itici güç <b>getiri eğrisi</b>: k boyutlu stokastik süreç (hisse endeksi skaler; sepetlerde bile arbitraj koşulları daha basit). (2) Temel <b>Libor referans sistemi</b> → Libor piyasa modeli ya da swap modelleri gerekir. "
           "(3) Sabit getiri piyasaları hisse + emtianın toplamından büyük; vade ve kredi çeşitliliği bazı vadeleri <b>illikit</b> yapar. (4) Vadeler <b>uzun</b> (hisse/emtia türevleri görece kısa)."),
    dict(id="c17-019", t="atom", src=S + "527 (IFR 2000)",
         q="Üç getiri eğrisi hareketi nedir? Yapılandırıcı bunları nasıl kullanır? Sterlin CMS notu örneği.",
         a="(1) Paralel kayma (<b>seviye</b>), (2) <b>eğim</b> (para politikası/enflasyon beklentisi; MB kısa faizi düşürünce dikleşir, artırınca düzleşir), (3) 'göbeğin' hareketi (<b>konveksite</b>, faiz volatilitesi). Bu hareketler kısmen öngörülebilir (MB'ler politikalarını duyurur) → CMS'e bağlı ürünler; getiriyi artırmak için callability. "
           "Örnek: 20 yıllık not, ilk 5 yıl %8, sonra 10 yıllık sterlin swap oranı (%8 tavanlı); 10y oran ~%6.77. Ters eğimli sterlin eğrisinin uzun ucu sabitlenmiş görünüyor (garantili rant hedge'i yapan İngiliz hayat sigortacıları uzun gilt alımını bıraktı); eğrinin bir gün düzeleceğine inanan yatırımcılar için cazip.",
         ex="Bireysel yatırımcıların çoğu ürünün call edilip yüksek ilk kuponu almayı tercih edebilir; getiri için durasyon belirsizliğine katlanırlar."),
    dict(id="c17-020", t="atom", src=S + "528",
         q="Sabit getiri ürünlerinin araçları: dijital caplet, Bermudan swaption.",
         a="<b>Dijital caplet</b>: referans Libor cap seviyesini aşarsa, aşım ne kadar olursa olsun <b>sabit</b> ödeme. "
           "<b>Bermudan swaption</b>: swap oranı üzerine, sadece belirli tarihlerde \\(t_1,t_2,\\dots\\) kullanılabilen; kullanılınca alıcı önceden belirli κ oranından ödeyici (alıcı) swap'a girer, satıcı karşı tarafı alır. Kullanım tarihine göre farklı vadeli swap alınır."),
    dict(id="c17-021", t="formul", src=S + "528–530 (Şekil 17-7, 17-8, denklem 23–24)",
         q="CMS swap neden konveksite düzeltmesi gerektirir?",
         a="Değişken bacak Libor değil, başka bir vanilya swap oranı (2, 3, … 30 yıllık) → uzun faizler için görüş ifade edilebilir. Her reset'te ör. 10 yıllık swap oranı fixlenir; normalde 10 yıl için geçerli ama CMS'te sadece sonraki 6 ay için kullanılır → dönemin <b>doğal oranı değil</b>:"
           "\\[\\frac{1+s^{10}_{t_i}\\delta}{1+L_{t_i}\\delta}\\ne1\\quad\\text{(vanilyada }\\tfrac{1+L\\delta}{1+L\\delta}=1)\\]"
           "(Eğri pozitif eğimliyse oran > 1.) Bilinmeyen gelecek swap oranı forward swap oranıyla değiştirilemez; <b>konveksite düzeltilmiş</b> forward swap oranı kullanılır."),
    dict(id="c17-022", t="denklem", src=S + "529–530 (denklem 25)",
         q="Sabit getiride getiri artırımının genel kontrat denklemi nedir?",
         a="\\[\\text{Standart varlık al}+\\text{Bir ya da daha fazla opsiyon sat}=\\text{Artırılmış getirili varlık}\\]"
           "Müşteri riskleri anlayıp taşımaya razıysa, opsiyonlar ne kadar pahalı ve çok ise getiri o kadar yüksek. Şirket daha ucuz hedge istiyorsa opsiyon satmak maliyeti düşürür. İki standart yol: cap volatilitesi satmak, swaption volatilitesi satmak."),
    dict(id="c17-023", t="formul", src=S + "530–532 (denklem 26–29)",
         q="Yöntem 1 — Range accrual note (RAN): yatırımcı neyi satar? Getiri nasıl hesaplanır?",
         a="Libor günlük fixlenir; gün içinde aralıkta (ör. [0, %7]) kalırsa o gün faiz işler, aşarsa işlemez → yatırımcı m günlük <b>dijital caplet</b> (bir m dönemlik dijital cap) satar; Libor'un çok dalgalanmayacağını düşünen müşteriye uygun. "
           "Günlük payoff (kısa taraf): \\(L_{t_i+j}\\ge L_{max}\\) ise \\(L_{t_i}\\frac{1}{360}N\\), değilse 0. Değer \\(C_{t_0}=\\sum_jB(t_0,t_i+j)c_{t_i+j}\\); artırılmış getiri \\(L_{t_i}+c\\) ya da sabit karşılığı"
           "\\[R_{t_0}=s_{t_0}+c\\]"
           "Faizin işleyip işlemeyeceği ve ödenen miktar <b>farklı</b> Libor'lara bağlı; hafta sonu önceki gözlem.",
         ex="Örnek EURIBOR accrual: kupon (n/m) × %7, n = 6M Euribor'un L_max ve altında fixlendiği gün sayısı. 6 aylık Libor 1 günlük ödeme için doğal oran değil → CMS gibi konveksite düzeltmesi gerekir."),
    dict(id="c17-024", t="atom", src=S + "532–533",
         q="Yöntem 2 — callable tahvil: yatırımcı neyi satar? Neden Bermudan daha fazla getiri artırır?",
         a="Yatırımcı <b>swaption volatilitesi</b> satar. Cap'ten farkı: cap'te tek bir nakit akışına (caplet) bir dizi opsiyon; callable'da <b>tüm</b> akışlara aynı anda opsiyon (call edilirse 100 geri) → farklı Libor'lara bağlı akış sepeti. Bermudan birbirine bağlı birkaç opsiyonu birden satmak gibi → daha pahalı → daha fazla getiri. Tek call tarihli (Avrupa) notun getirisi çok call tarihliden düşük. Call edilip edilmeyeceği varsayılan forward Libor dinamiği ile gerçekleşen dinamik ve volatilitelere bağlı."),
    dict(id="c17-025", t="formul", src=S + "533 (denklem 30)",
         q="Sabit getiri ürünlerini üretmek için gereken beş bileşen nedir? Bu ürünler neden 'egzotik'?",
         a="(1) <b>İskonto eğrisi</b> \\(B(t_0,t_i)\\). (2) <b>Forward eğri</b>: \\(1+F(t_0,t_i,t_k)\\delta=B(t_0,t_i)/B(t_0,t_k)\\) — işlem gören swap eğrisi. (3) <b>CMS swap</b> piyasası (CMS oranı vanilya swap oranına spread olarak kote edilir). (4) Callable ise (Bermudan) <b>swaption</b> piyasası. (5) Range accrual ise <b>cap/floor</b> piyasası. "
           "Egzotik: piyasanın bir tarafı yok; toptan piyasadan alıp satılamaz, yapılandırıcı <b>üretmeli</b> ve şirket içinde fiyatlayıp hedge etmeli."),
    dict(id="c17-026", t="diyagram", src=S + "533–536 (Şekil 17-9, 17-10, denklem 31–33)", img="c17_cms",
         q="Callable CMS'e bağlı notu (1. yıl %7, 2–5. yıl CMS10 + α, her kupon tarihinde callable) engineer et ve kontrat denklemini yaz.",
         a="Alıcı 5 yıllık CMS swap: her \\(t_i\\)'de \\(cms^{10}_{t_i}\\) al, Libor öde → yatırımcıya aktar. Anapara 100 Libor mevduatına → Libor ödemeleri karşılanır. α: 4 yıllık, yılda bir kullanılabilen CMS Bermudan swaption'un primi \\(C_{t_0}\\)'ı yıllara dağıtır: \\(C_{t_0}=\\sum B(t_0,t_i)\\alpha_{t_i}\\)."
           "\\[\\text{Callable CMS notu}=\\text{Libor mevduatı}+\\text{10y CMS al}+\\text{Kısa Bermudan swaption}\\]"
           "İlk kupon sabit (değişken enstrümanlarda bile ilk kupon bilinir). Yapılandırıcı müşteriden <b>swaption volatilitesi alır</b>, interbankta daha yüksek fiyattan satabilir; CMS market maker'sa riskleri zaten defterinde olabilir."),
    dict(id="c17-027", t="formul", src=S + "537–539 (denklem 34–38)",
         q="CMS spread notu (17 × (CMS30 − CMS10), max %22, min %0) neden alınır? Kuponu nasıl engineer edersin?",
         a="Eğrinin dikleşeceği görüşü: sabit enflasyonda kısa faizler düşer (gevşeme) ya da kısa faizler sabitken enflasyon/büyüme ile uzun faizler yükselir. Paralel kaymalardan etkilenmez, <b>eğim</b>den etkilenir; birden fazla CMS'e bağlı → <b>korelasyon</b> açık risk; negatif kupon olmasın diye <b>sıfır tabanı</b>. "
           "\\[c_{t_i}=\\max[\\lambda(cms^m_{t_i}-cms^h_{t_i})+\\alpha_{t_i},0]\\]"
           "λ adet 10y CMS al, λ adet 2y CMS sat. Piyasa CMS'i vanilya swap oranına spread olarak kote eder: \\(cms^{10}=s^5_{t_0,t_i}+sp^{10,5}\\), \\(cms^2=s^5_{t_0,t_i}+sp^{2,5}\\) → değişken oranlar düşer, \\(\\max[\\lambda(sp^{10,5}-sp^{2,5})+\\alpha,0]\\); tek bilinmeyen λ."),
    dict(id="c17-028", t="formul", src=S + "539–541 (denklem 39–44)",
         q="Katılım oranı λ nasıl belirlenir? Örnek: \\(sp^{10,5}\\) = 50 bp, \\(sp^{2,5}\\) = 20 bp, 5y swap %4.5. Kontrat denklemi?",
         a="Anapara Libor mevduatına + 5y alıcı swap → her \\(t_i\\)'de bilinen \\(s^5_{t_0}\\). \\[\\lambda(sp^{10,5}-sp^{2,5})=s^5_{t_0}\\Rightarrow\\lambda=\\frac{450}{30}=15\\]"
           "Yüksek katılım oranlarının açıklaması: eğri sadece 30 bp dikleşse yatırımcı %10 üstü kupon alabilir (α + 450 bp). "
           "\\[\\text{Callable CMS spread notu}=\\text{6a Libor mevduatı}+\\text{Alıcı swap}+\\lambda\\cdot\\text{10y CMS al}+\\lambda\\cdot\\text{2y CMS öde}+\\text{Kısa Bermudan swaption}+\\text{Uzun CMS spread floor}\\]"
           "Yapılandırıcıya spread risk değil (\\(sp^{10,5}-sp^{2,5}\\) maliyetle hedge edilir). Görüş doğru çıkarsa sentetik değer kazanır → yapılandırıcı notu <b>call eder</b>, hedge'i kârla kapatır; yatırımcı yüksek ilk kuponu alır."),
    dict(id="c17-029", t="atom", src=S + "541–543",
         q="TARN, inverse floater ve trigger swap nedir?",
         a="<b>TARN</b> (target redemption note): kuponlar bir <b>hedef</b> toplama ulaşınca not erken biter; faizler düşükken/düşerken popüler. Ek risk: bitiş tarihi belirsiz; callable'dan farkı sonlanma koşulunun <b>açıkça</b> yazılı olması (Libor piyasa modeliyle kolay fiyatlanır, gömülü Bermudan'ın ne zaman kullanılacağını bilmek zor) → şeffaflık. Yola bağlı. "
           "<b>Inverse floater</b>: ilk kupon sabit, sonra Libor'a ters bağlı (Libor düşünce kupon artar); birikimli kupon hedefe ulaşırsa par'dan erken itfa. "
           "<b>Trigger swap</b>: şirket için T yıl borçlanma maliyetini piyasanın altında sabitleyen aktif-pasif aracı (yatırımcıya pazarlanmaz)."),
    dict(id="c17-030", t="atom", src=S + "543–544",
         q="Yapılandırılmış ürünlerde model seçimi neden kritik? Hangi modeller yaygın?",
         a="Ürün toptan piyasadan alınamaz, şirket içinde üretilir → kapsamlı fiyatlama ve hedge, sonuçlar modele bağlı. Hisse ürünlerinde <b>stokastik volatilite</b> modelinin versiyonları etkili ve yaygın; sabit getiride smile'ı içeren (volatiliteli) <b>forward Libor modeli</b> versiyonları."),
    dict(id="c17-031", t="zorlayici", src=S + "513–544",
         q="Bölüm 17'yi tek kontrat denklemi ve tek cümleye indir.",
         a="Yapılandırılmış not = sıfır kupon (ya da Libor mevduatı + swap) + müşterinin <b>sattığı</b> opsiyonlar (cap/swaption/dijital/korelasyon) + müşterinin <b>aldığı</b> opsiyonlar (call/cliquet/floor). "
           "Cümle: <b>Getiri, müşterinin sattığı volatiliteden (cap, Bermudan swaption, dijital put) ya da korelasyondan gelir; yapılandırıcı bunları müşteriden ucuza alıp piyasada satar, fiyatın anahtarı forward volatilite, korelasyon ve volatility gamma maliyetidir.</b>"),
    dict(id="c17-032", t="varyasyon", src=S + "541 (denklem 41–43)",
         q="Varyasyon: CMS spread örneğinde 5y swap %3'e düşer ve spread farkı 30 bp'den 20 bp'ye inerse λ? Eğri 10 bp dikleşince kupon ne kadar artar?",
         a="\\(\\lambda=300/20=\\)<b>15</b> (aynı). 10 bp dikleşme → kupon \\(15\\times10=150\\) bp artar. Spread farkı daralırsa aynı swap oranı için λ büyür; faiz düşükse λ küçülür."),
    dict(id="c17-033", t="uygulama", src=S + "515–523",
         q="Haftalık uygulama: Türkiye'de bir bankanın son 'anapara korumalı' ya da 'BIST30'a endeksli' yapılandırılmış mevduat/tahvil ürününün izahnamesini bul. Kontrat denklemini yaz: sıfır kupon + hangi opsiyon (call, call spread, dijital, cliquet)? Katılım oranı ve tavanı TL faizleri ve ATM vol ile kabaca kontrol et.",
         a="Açık uçlu. Kontrol: cushion = 100 − 100/(1+r)^T; katılım ≈ cushion / opsiyon primi (marj düşülmüş). Yüksek TL faizleri cushion'ı büyütür → yüksek katılım ya da tavansız yapılar mümkün. İzahnamedeki rakamları güncel belgeden al."),
]
