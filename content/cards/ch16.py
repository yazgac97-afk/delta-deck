CHAPTER = {"no": 16, "title": "Kredi piyasaları: CDS mühendisliği", "pages": "479–511"}

T4 = [(0, "$t_0$"), (1, "$t_1$"), (2, "$t_2$"), (3, "$t_3$")]

DIAGRAMS = {
    "c16_cds": {"title": "CDS (koruma satıcısı): c al; temerrütte N öde, tahvili teslim al", "dates": T4, "flows": [
        (1, +0.4, r"$+c\delta N$"), (2, +0.4, r"$+c\delta N$"), (3, +0.4, r"$+c\delta N$"),
        (3, -0.8, r"temerrüt: $-N$ (+teslim alınan tahvil)", True, 0.2)]},
    "c16_decomp": ("eq", [
        {"title": "Riskli par tahvil (R = 0; t3'te temerrüt olursa son akış 0)", "dates": T4, "flows": [
            (0, -0.7, "−100"), (1, +0.3, "+Co"), (2, +0.3, "+Co"), (3, +0.8, "+100(1+Co) ya da 0", True)]},
        {"title": "Alıcı faiz swapı: s al, Libor öde", "dates": T4, "flows": [
            (1, +0.3, "+s"), (1, -0.3, r"$-L_{t_0}$", False, 0.2), (2, +0.3, "+s"), (2, -0.3, r"$-L_{t_1}$", True, 0.2),
            (3, +0.3, "+s"), (3, -0.3, r"$-L_{t_2}$", True, 0.2)]},
        {"title": "Temerrütsüz mevduat (FRN)", "dates": T4, "flows": [
            (0, -0.7, "−100"), (1, +0.3, r"$+L_{t_0}$"), (2, +0.3, r"$+L_{t_1}$", True), (3, +0.7, r"$+100+L_{t_2}$", True)]},
        {"title": "CDS sat: c = Co − s al; temerrütte (1+Co)100 öde", "dates": T4, "flows": [
            (1, +0.3, "+c"), (2, +0.3, "+c"), (3, +0.3, "+c"), (3, -0.7, "−100(1+Co)", True, 0.25)]},
    ], ["=", "+", "+"]),
    "c16_trs": ("eq", [
        {"title": "TRS (koruma satıcısı = varlığı fonlayarak almış gibi)", "dates": T4, "flows": [
            (1, +0.5, r"$\Delta S+c$", True), (1, -0.4, r"$-(L+d)S_0\delta$", False, 0.22),
            (2, +0.5, r"$\Delta S+c$", True), (2, -0.4, r"$-(L+d)S_0\delta$", True, 0.22),
            (3, +0.5, r"$\Delta S+c$", True), (3, -0.4, r"$-(L+d)S_0\delta$", True, 0.22)]},
    ], []),
}

S = "s. "
CARDS = [
    dict(id="c16-001", t="atom", src=S + "479–480",
         q="Kredi türevleri finansal mühendislikte hangi iki açıdan devrim yarattı?",
         a="(1) Likit kredi türevleri finansal enstrümanlardaki <b>son büyük bileşen</b> olan kredi riskini ayrıştırmayı, fiyatlamayı ve işlemeyi mümkün kıldı → hemen her enstrüman için sentetik kurulabilir; temerrüt korelasyonu da fiyatlanıp işlenebilir. "
           "(2) Kredi piyasaları opsiyon, swap, CMS ve swaption bilgisi oturduktan sonra kuruldu → yeni yeniliklerin çoğu kredi ve yapılandırılmış kredide. Geleneksel yaklaşım ise kredi eğrilerini ad hoc tahmin edip spread dinamiklerini modellemeye çalışır.",
         ex="Kitap: kredi türevi olmadan AAA olmayan enstrümanlar için sentetik kurmak mümkün ama kusurlu olur (spread modellemesi). İlke: fiyatlama, hedge ve risk yönetimi mümkün olduğunca likit, işlem gören fiyatlara dayanmalı."),
    dict(id="c16-002", t="atom", src=S + "480",
         q="Kredi terminolojisi: reference name, reference asset, credit event (hard/soft), protection buyer/seller, recovery value, credit index, tranche.",
         a="<b>Reference name</b>: temerrüt sigortası alınan/satılan borcun ihraççısı. <b>Reference asset</b>: kredi riskinin işlendiği enstrüman (baz riski geniş tanımlı: kredi işleyen, aynı ismin tahviliyle hedge edebilir). "
           "<b>Credit event</b>: temerrüt/not düşürme gibi kesikli olaylar; <b>hard</b> (iflas) vs <b>soft</b> (yeniden yapılandırma). <b>Protection buyer</b> CDS alır, periyodik öder; <b>seller</b> satar. <b>Recovery</b>: temerrütte geri kazanılan (nadiren sıfır; Moody's/S&P tabloları). "
           "<b>Credit index</b>: isim havuzunun CDS oranlarının aritmetik ortalaması (iTraxx: Avrupa/Asya, CDX: ABD; en likit kısım). <b>Tranche</b>: ör. 100 isimde ilk %0–3 temerrüt riski (ilk 3 temerrüt) başka yatırımcıya satılır, %3–6 vb."),
    dict(id="c16-003", t="atom", src=S + "481",
         q="Kredi türevlerinin üç kategorisi ve kredi riskinin iki türü nedir? Yeni temerrüt ürünlerinin üç özelliği?",
         a="Kategoriler: (1) kredi olayına bağlı ürünler (CDS), (2) kredi <b>endeksi</b> ürünleri (ör. iTraxx opsiyonu), (3) yapılandırılmış kredi ve endeks tranşları. "
           "Risk türleri: <b>kredi bozulması</b> (spread genişlemesi) ve <b>temerrüt riski</b> (korelasyonlu ama ayrı). Akreditif, banker's acceptance ve garantiler sadece temerrüt riskini transfer eder. "
           "Yeni özellikler: (1) ödeme fiyata değil <b>olaya</b> bağlı (sigorta gibi), (2) <b>recovery</b> değeri sorunu (bölümde sabit ve bilinen R), (3) <b>settlement</b> karmaşık: fiziki teslimde satıcı tahvilin sahibi olur ve hukuki yola gidebilir; nakit settle'da kimse borçluya başvuramaz → sektör fiziki teslimi tercih eder.",
         ex="Endeks forward'ları işlem görmüyor; Eurex'in denemesini büyük Avrupa bankaları kullanmadı."),
    dict(id="c16-004", t="diyagram", src=S + "482 (Şekil 16-1)", img="c16_cds",
         q="CDS'in nakit akışlarını koruma satıcısı açısından çiz. Teslim sepeti ve CTD?",
         a="Satıcı her \\(t_i\\)'de \\(c^j_{t_0}\\delta N\\) (CDS oranı, t0'da belirlenir) alır; T'ye kadar temerrüt yoksa başka ödeme yok. j ismi \\([t_0,T]\\)'de temerrüde düşerse satıcı N öder, alıcı par değeri N olan uygun borç enstrümanlarını teslim eder. "
           "Teslim edilebilecekler t0'da kontratta belirlenmiş bir <b>deliverable basket</b>tan; temerrütte biri genelde <b>cheapest-to-deliver</b> olur ve herkes onu teslim etmek ister."),
    dict(id="c16-005", t="atom", src=S + "483–484 (Şekil 16-2, 16-3)",
         q="Riskli tahvili ayrıştırmanın varsayımları ve 'ekle-çıkar' hilesi nedir?",
         a="Par'dan satılmış, opsiyonsuz, yıllık \\(Co_{t_0}\\) kuponlu 3 yıllık riskli tahvil. Varsayımlar: recovery bilinen sabit R; temerrüt sadece settlement tarihlerinde (grafikte R = 0). "
           "Hile: temerrüt durumunda \\(t_i\\)'lerde \\((1+Co)N\\)'yi <b>ekle ve çıkar</b> (akışlar değişmez). Pozitif parçalarla temerrütsüz kuponlar ve temerrütsüz 100 ayrıştırılır; negatif \\((1+Co)100\\) temerrüt akışı geride kalır.",
         ex="Par varsayımı kolaylık için; iskontolu/primli tahviller önemli (çoğu teknik) düzeltmeler ister."),
    dict(id="c16-006", t="formul", src=S + "484–486 (Şekil 16-4, denklem 1–3)",
         q="Temerrütsüz kuponları likit bir swap'a nasıl çevirirsin? Kredi spread'i neye göre tanımlanır?",
         a="Kuponlara Libor ödemeleri ekle → sabit alıcı swap'a benzer. Ama swap oranı par tahvil kuponundan küçüktür (tahvil temerrüde düşebilir, swap sadece karşı taraf riski taşır):"
           "\\[s_{t_0}\\le Co_{t_0},\\quad c_{t_0}=Co_{t_0}-s_{t_0}\\]"
           "Kuponlardan \\(c_{t_0}\\) çıkar → \\(Co-c=s\\): gerçek faiz swapı. \\(c_{t_0}\\): <b>swap oranı üzerinden</b> kredi spread'i (hazine üzerinden değil; nakit akışı ayrıştırmasından doğal çıkar).",
         ex="AAA krediler Libor altı fonlama maliyetine sahiptir."),
    dict(id="c16-007", t="diyagram", src=S + "487–488 (Şekil 16-5, denklem 4)", img="c16_decomp",
         q="Riskli tahvili üç likit enstrümana ayrıştırarak kontrat denklemini yaz.",
         a="Libor akışlarının karşılığı + başlangıç/son 100 → <b>temerrütsüz para piyasası mevduatı</b> (FRN, δ tenorlu, Libor'la yenilenir). Kuponlardan düşülen \\(c_{t_0}\\)'lar geride kalan temerrüt akışına eklenir → <b>CDS satışı</b>: temerrüde kadar \\(c\\) al, temerrütte \\((1+Co)100\\) öde."
           "\\[\\text{Riskli tahvil}=\\text{Alıcı swap}+\\text{Temerrütsüz mevduat}+\\text{CDS (satış)}\\]"
           "Dikey toplam orijinal tahvil akışlarını verir; CDS ayrıştırmadan <b>doğal olarak</b> düşer (popülerliğinin bir nedeni).",
         ex="Temerrütte net ödeme \\((1+Co)100-c\\cdot100\\)."),
    dict(id="c16-008", t="denklem", src=S + "488–489 (denklem 5–6)",
         q="CDS satan piyasa yapıcı pozisyonunu nasıl hedge eder? Sentetiği (4)'ten türet.",
         a="(4)'ten: \\[\\text{CDS sat}=\\text{Riskli tahvil (uzun)}-\\text{Alıcı swap}-\\text{Mevduat}=\\text{Tahvil al}+\\text{Ödeyici swap}+\\text{100 borç al}\\]"
           "Satılmış CDS'i dengelemek için sağ tarafın <b>tersi</b>: riskli tahvili <b>açığa sat</b>, gelen 100'ü temerrütsüz <b>mevduata yatır</b>, <b>alıcı swap</b>'a gir. Bu paket ile satılmış CDS birbirini götürür; piyasa yapıcı alış-satış farkını kazanır.",
         ex="Kitabın (6)'sı sağ tarafı 'tahvili açığa sat + ödeyici swap + kredi ver' yazıyor; (5) ile işaretler tutmuyor. Kitabın metnindeki hedge (açığa sat, mevduata yatır, alıcı swap) ise yukarıdaki doğru türetmeyle aynı."),
    dict(id="c16-009", t="formul", src=S + "489–490 (denklem 7, IFR 2006)",
         q="Negatif baz işlemi nedir? Baz normalde neden pozitif, ne zaman negatife döner?",
         a="Par getirili tahvili al + aynı tahvile CDS koruması al → temerrüt riski yok; anlamlı olması için \\(s_{t_0}+c_{t_0}\\lt Co_{t_0}\\) (c: CDS primi) → <b>negatif baz</b> (mükemmel arbitraj). "
           "Normalde CDS primi tahvil spread'inden biraz yüksek (pozitif baz): CDS ile açığa geçmek tahvilden kolay; CTD opsiyonu. "
           "Negatife dönüş: Ocak 2006'da \\$60 milyar+ IG ihraç tahvil spread'lerini açtı, sentetik CDO'lar (dealer koruma satar) CDS spread'lerini daralttı. LBO: hedef şirketin tahvilleri düşer, getiriler sıçrar ama CDS daha az hareket eder (LBO temerrüt olasılığını mutlaka artırmaz)."),
    dict(id="c16-010", t="atom", src=S + "490",
         q="Tahvil getirisinden CDS eşdeğerini çıkarmak için 'par getiri − swap oranı' ne zaman yeterlidir? Değilse iki yöntem?",
         a="Sadece tüm basitleştirici varsayımlar sağlanır ve tahvil <b>par</b>'dan işlem görürse (asset swap kurup spread'i ayırmak kolay; gün sayımı ayarları ayrıca). Par değilse: (1) <b>asset swap spread</b>, (2) <b>Z-spread</b>. Nakit ile sentetik arası arbitrajda (nakit tahvil CDS'e göre pahalı mı?) bu soru kritik."),
    dict(id="c16-011", t="formul", src=S + "490–492 (denklem 8–15)",
         q="Asset swap spread'ini adım adım hesapla ve upfront yorumunu yap.",
         a="Koruma satmaya eşdeğer pozisyon: riskli tahvili al + ödeyici IRS (par swap; tahvil iskontolu/primli olabilir). "
           "Sıfır kupon swap eğrisi: \\((1+s^i\\delta)^i=\\prod(1+f_j\\delta)\\), \\(B(t_0,t_i)=1/(1+s^i\\delta)^i\\), annuity \\(A=\\sum B(t_0,t_i)\\delta\\). Risksiz fiyat \\(\\tilde P=\\sum\\frac{Co}{(1+s^i\\delta)^i}\\) (anapara dahil)."
           "\\[\\tilde P_{t_0}-P_{t_0}=\\tilde a_{t_0}\\sum B(t_0,t_i)\\delta\\]"
           "Par swap \\(100=\\sum Bs\\delta+B_n100\\) ile: \\(\\tilde P-(P-100)=(s+\\tilde a)\\sum B\\delta+B_n100\\); \\(upf=P-100\\) (iskontoda negatif). Par swap oranı temerrüt riski için \\(\\tilde a\\) kadar artırılmalı. Risksiz iskonto faktörleri.",
         ex="Asset swap'ta IRS ve tahvil ayrı biletlerde; temerrütte swap ayrıca kapatılmalı → kâr/zararda olabilir, ek maruziyet."),
    dict(id="c16-012", t="formul", src=S + "492 (denklem 16)",
         q="Z-spread nedir? Asset swap spread'inden farkı ve piyasa neden asset swap'ı tercih eder?",
         a="\\[P_{t_0}=\\sum_i\\frac{cf_i}{(1+(s^i_{t_0}+z_{t_0})\\delta)^i}\\]"
           "Sıfır kupon swap eğrisini <b>paralel</b> kaydırıp PV'yi piyasa fiyatına eşitleyen z → <b>riskli</b> iskonto faktörleri (tüm riskli eğri). Asset swap risksiz sıfır kupon swap oranlarıyla iskontolar, tek vadeli swap oranı üzerinden ölçer. "
           "Z-spread riskli iskontoya daha uygun ama piyasa kredi spread'ini <b>par swap</b> oranına göre kote eder (par swap'lar sıfır kupon swap'lardan çok daha likit) → asset swap."),
    dict(id="c16-013", t="atom", src=S + "493",
         q="CDS kontrat denklemi neden pratikte 'teorik' kalır? Beş neden.",
         a="(1) O vadede (ör. 3 yıl) ihraç edilmiş tahvil olmayabilir. (2) Benzer vadeli tahviller özellikle volatil dönemlerde likit olmayabilir. (3) Kurumsal tahvil ve CDS'in <b>vergi</b> muamelesi farklı. "
           "(4) Teslim sepeti → CDS'te denklemde olmayan bir <b>teslim opsiyonu</b> var. (5) Sentetikteki para piyasası hesabı risksiz değil: mevduat alan kurumun temerrüt riski var (prensipte o kurum için CDS alarak giderilebilir)."),
    dict(id="c16-014", t="atom", src=S + "493–494",
         q="Restructuring maddeleri: No R, Mod R, Mod Mod R. CDS spread'ine etkisi neden büyük?",
         a="Kredi olayları normalde <b>failure to pay</b> ve <b>bankruptcy</b>; çoğu tek isim CDS'i restructuring'i de sayar. <b>No R</b>: yeniden yapılandırma olay değil (HY CDS'ler, ABD CDX endeksleri). <b>Mod R</b>: yapılandırmada teslim edilen tahvilin vadesi olaydan sonra en fazla 30 ay (istisnalarla). <b>Mod Mod R</b>: 30–60 ay vadeliler teslim edilebilir. "
           "Restructuring'li CDS spread'i daha yüksek: iflasta teslim edilebilir tahvillerin fiyat farkı küçük, yapılandırmada vadeye göre çok farklı olabilir → alıcının CTD opsiyonu çok değerli."),
    dict(id="c16-015", t="formul", src=S + "494 (denklem 17–18)",
         q="Pratikte neden \\(Co-s\\lt c\\) gözlenir? Müşteri neden tahvil açığa + alıcı swap yerine CDS alır?",
         a="(1) CDS koruması almak <b>kolay</b>; tahvili açığa satmak repo gerektirir, MTM'li ve maliyetli. (2) Açığa satış <b>short squeeze</b> riski taşır. (3) Ani koruma ihtiyacında tahvil bulmak zor. (4) CDS oranında <b>teslim opsiyonu</b> primi var. "
           "Temerrüt olasılığı büyüyünce dealer'lar fiyatları açar/işlemi keser; piyasa temerrüdü değil <b>recovery</b>'yi işlemeye geçer: spread yerine implied <b>upfront</b> (UPF) kote edilir."),
    dict(id="c16-016", t="formul", src=S + "495–496 (denklem 19–30)",
         q="Temerrüt zamanını üstel dağılımla modelle. Intensity λ ve yıllık temerrüt olasılığı ilişkisi?",
         a="\\(f(\\tau)=\\lambda e^{-\\lambda\\tau}\\) (bekleme süresi dağılımı); λ büyüdükçe temerrüt erken. \\(f(\\tau_{t_0})\\Delta\\cong\\lambda\\Delta\\). "
           "\\[P(\\tau\\lt T)=1-e^{-\\lambda T}\\approx\\lambda T,\\quad P(\\tau\\le1)\\cong\\lambda\\]"
           "Zamana bağlı: \\(\\text{Prob}(d_t=1)\\cong p_t\\Delta\\), \\(\\text{Prob}(\\tau\\lt t)=1-e^{-\\int_0^tp_sds}\\). Piyasa vadeler boyunca sabit varsayılan <b>yıllık</b> temerrüt olasılıklarını işler; kontratta \\(p_{t_0}\\cong\\lambda_{t_0}\\).",
         ex="Kitabın (23)'ü \\(1-e^{\\lambda\\tau}\\) yazıyor; işaret eksi olmalı: \\(1-e^{-\\lambda\\tau}\\cong\\lambda\\tau\\)."),
    dict(id="c16-017", t="formul", src=S + "496–497 (denklem 31–36)",
         q="3 yıllık CDS'in başlangıç değeri: temerrüt yokken prim PV'si, birikmiş prim PV'si ve temerrüt ödemesi PV'si. Denge denklemi?",
         a="\\(PV_{ND}=\\sum B(t_0,t_i)(1-p)^i\\delta_ic\\,N\\). Temerrütte birikmiş prim (temerrüt ortalama dönem ortasında → ½): \\(PV_{AP}=\\frac12\\sum B(t_0,t_{i-1}+\\tfrac12\\delta_i)(1-p)^{i-1}p\\,\\delta_ic\\,N\\). "
           "Temerrüt ödemesi: \\(PV_D=\\sum B(t_0,t_{i-1}+\\tfrac12\\delta_i)(1-p)^{i-1}p(1-R)N\\). Risk-ayarlı olasılıkla beklenen ödemeler = beklenen alımlar:"
           "\\[PV_{ND}+PV_{AP}=PV_D\\]",
         ex="Kitabın (31)'inde üçüncü terim B(t0,t2) yazıyor (t3 olmalı), (34)'te son terimde p eksik; (35)'te AP işareti tutarsız. (36) doğru genel hal."),
    dict(id="c16-018", t="formul", src=S + "497–498 (denklem 37–39)",
         q="Risky annuity \\(\\tilde A\\) ve risky DV01 nedir? Neden tam eşit değiller?",
         a="\\[\\tilde A=\\sum B(t_0,t_i)(1-p)^i\\delta_i+\\tfrac12\\sum B(t_0,t_{i-1}+\\tfrac12\\delta_i)(1-p)^{i-1}p\\,\\delta_i\\]"
           "(her \\(t_i\\)'de \\$1, temerrütte durur, o dönem için orantılı prim). <b>Risky DV01</b>: c 1 bp artınca CDS değerinin değişimi. Trader'lar çoğu zaman \\(\\tilde A\\)'yı DV01 sayar, ama \\((1-R)p=c\\) yüzünden c değişince p de değişir (\\(dp=dc/(1-R)\\)) → \\(\\tilde A\\) iki kanaldan değişir, DV01 c'nin doğrusal olmayan fonksiyonu → <b>konveksite</b>; volatil spread ortamında farklılaşır.",
         ex="DV01 kotası dc = 1 sanki 1 bp gibi; gerçekte .0001, trader'lar 10,000 ile çarpıp ondalıktan kaçınır."),
    dict(id="c16-019", t="atom", src=S + "498",
         q="CDS pozisyonu çözmenin üç yolu ve pratikteki 'haircut' sorunu?",
         a="(1) Ters CDS ya da dayanakta ters pozisyon (en yaygın). (2) Kontratı feshet, kalan akışların PV'sini öde/al — temerrütte akışlar erken biter, PV bunu hesaba katmalı (risky annuity/DV01). (3) Kontratı başka bir dealer'a <b>devret</b>. "
           "Pratikte: CDS çok kârdaysa (ITM), aynı pozisyon upfront'suz kurulabilirken büyük upfront ödeyecek karşı taraf bulmak zor → teorik PV'den düşük kabul etmek gerekir (haircut)."),
    dict(id="c16-020", t="formul", src=S + "498–499 (denklem 40–47)",
         q="Örnek: 3 yıllık ABC koruması 122 bp'den alındı (\\$100M); 3 gün sonra spread 140 bp. Yıllık kâr akışı, p (R = %40) ve riskli iskontolar .92/.86/.79 ile PV?",
         a="Temerrüt yoksa yıllık \\((140-122)/10{,}000\\times100M=\\$180{,}000\\). Yollar {180,180,180}, {180,180}, {180} (temerrüt sadece yıl sonunda; temerrütteki ödemeler aynı CTD ile yaklaşık birbirini götürür). "
           "\\(p=\\frac{142}{10{,}000(1-.4)}\\approx.023\\). Hayatta kalma ağırlıklı: \\(\\sum\\tilde B_i(1-p)^i\\times180k=(.899+.821+.737)\\times180k\\approx\\$442\\)k. Riskli iskonto ve olasılıklar gerekir çünkü temerrüt akışların zamanlamasını değiştirir.",
         ex="Kitap (42)'de 140 yerine 142 kullanıyor ve (46)'daki formül yol olasılıklarını (1−p)³, (1−p)², (1−p) ile topluyor (toplamları 1'i aşar), sonucu 89.9 veriyor. Tutarlı yol olasılıkları (1−p)³, (1−p)²p, (1−p)p ile beklenen PV ≈ \\$442k (hayatta kalma ağırlıklı hesapla aynı)."),
    dict(id="c16-021", t="atom", src=S + "499–500",
         q="Kredi eğrisi stratejileri: Hutchison Whampoa flattener ve iTraxx butterfly örnekleri.",
         a="<b>Flattener</b> (bond-basis): ucuz uzun uç Hutch 2027 tahvilini al (asset swap spread 131 bp), 5 yıllık CDS koruması al (49 bp) → spread 82 bp; hedef 65 bp, 90'da çık. Kısa uçta koruma kötü habere karşı hedge; repo likiditesi olmadığından kısa tahvili satmak yerine CDS; asset swap kısa uçta sabit faiz riskini önler. "
           "<b>Butterfly</b>: sentetik CDO'lar 7 yıla odaklanırsa 5s-7s dik, 7s-10s düz. 5y koruma al (EUR28.43, 36 bp) + 10y al (EUR21.57, 58.5 bp), 7y sat (46.75 bp) → durasyon ve temerrüt nötr, pozitif carry ve slide.",
         ex="Kontrol: 28.43 + 21.57 = 50 (7y satış nominali); carry ≈ −28.43×36 − 21.57×58.5 + 50×46.75 ≈ +52 (EUR×bp, pozitif)."),
    dict(id="c16-022", t="atom", src=S + "500",
         q="Digital CDS nedir, avantajları?",
         a="<b>Sabit recovery</b>'li CDS. Düşük maliyet, kredi riskine daha kesin odak, şeffaflık; temerrüt sonrası müzayede sürecinin zorluklarından etkilenmez; rassal recovery'yi ortadan kaldırır. CDS/sentetik CDO recovery'leri kurumsal tahvil temerrütlerinden daha volatil olabilir → digital CDS bu baz riskine bağışık."),
    dict(id="c16-023", t="atom", src=S + "500–501",
         q="Kredi endeksi opsiyonlarının üç sorunu nedir? Kredi opsiyonlarında vade neden korelasyonu öne çıkarır?",
         a="(1) Kredi sektörü para politikasından çok etkilenir, uzun kredi döngüsü → <b>uzun vadeli</b> opsiyon gerekir. (2) Kurumsal tahvillerin çoğu illikit. (3) Ana sorun <b>endeks roll</b>'u: endeksler 6 ayda bir değişir → istikrarsız benchmark'a uzun opsiyon fiyatlanamaz; trader en kısa vadelerde ve roll tarihlerine bağlı vadelerde kalır (oysa yapılandırılmış krediyi arbitraj için 5 yıllık opsiyon lazım). "
           "Uzun vadeli kredi opsiyonu giderek <b>korelasyon</b> ürünü (isimler birlikte ne kadar hareket eder?), kısa vadeli olan volatilite ürünü.",
         ex="Uzun vadeli opsiyon vekili: endeks [Lmin, Lmax] aralığında kaldığı gün sayısına göre kupon biriktiren range accrual; aralık her roll'da yeniden ayarlanır."),
    dict(id="c16-024", t="atom", src=S + "501",
         q="Forward start CDO nasıl kurulur? Ne zaman popüler olur?",
         a="Uzak gelecekteki (ör. 2010–2015) kredi spread'leri için kaldıraçlı pozisyon: 10 yıllık CDS <b>sat</b> + 5 yıllık CDS <b>al</b> = 5 yıl sonra başlayan 5 yıllık koruma satışı. iTraxx/CDX üzerine bespoke; en yaygın referans mezzanine (%3–6) tranşı. Pozitif carry → iTraxx eğrisi dikken popüler."),
    dict(id="c16-025", t="atom", src=S + "501–502",
         q="CMDS (constant maturity default swap) nedir? Kullanımları ve en büyük pratik engeli?",
         a="Sabit vade (ör. 5 yıl); t, t+1, …, t+5'te başlayan 5 yıllık CDS'lerin gelecekteki spread'leri \\(c_{t+i}\\); CMDS bu <b>değişken</b> spread'leri öder → CMS'in temerrüt riskli hali. Bugün koruma satıp gelecekteki spread genişlemesinden yararlanma; IAS 39 kaynaklı MTM oynaklığını azaltma (CM-CDO'lar); eğri pozisyonu (dikleşme bekleniyorsa 10y CDS'e referanslı CMDS'te koruma al, 3y'ye referanslıda sat). "
           "Engel: <b>fixing</b>'ler — faizden çok daha fazla bilgi (çok sayıda isim, tüm eğri mi?); ~18 dealer Creditex ve Markit ile endeks fixing'lerini standartlaştırıyor; kupon sıklığı ve T+1/T+2 belgeleme sorunları."),
    dict(id="c16-026", t="formul", src=S + "502–503",
         q="Leveraged super senior (LSS) note nedir? \\$1 milyar portföy, %12–30 tranş, kaldıraç 10, 8 bp örneği.",
         a="Super senior spread'leri çok dar (7–9 bp) → talep az; bankalar mezzanine'i satıp senior ve equity'yi bilançoda tuttu. LSS: yatırımcıdan N toplanır, λN (λ > 1) super senior'a yatırılır → getiri λ katı; tranşın <b>piyasa değeri</b>ne bağlı bir <b>tetik</b> (trigger): ulaşılırsa ihraççı pozisyonu çözer ve MTM değeri iade eder (kayıp > yatırım riskini sınırlar). "
           "Örnek: kalınlık \\$180M; kaldıraç 10 → \\$18M ihraç, 180M notional; tetik ör. 18M'nin %70'i — MTM 12'ye düşerse 18 yerine 12 iade. Risk temerrütten çok spread ve korelasyona bağlı MTM'de (çoğu işlem korelasyon yerine ortalama spread tetiği kullanır). Dealer için senior koruma <b>alma</b> yolu.",
         ex="Kitap notun Libor + 100 ödediğini yazıyor; 8 bp × 10 kaldıraç = 80 bp eder, aradaki fark yapıya özgü olabilir."),
    dict(id="c16-027", t="atom", src=S + "503–504",
         q="Equity default swap (EDS) nedir? CDS ve derin OTM put'la karşılaştır.",
         a="Hisse fiyatı genelde %30–40 aşağıdaki bir H bariyerinin altına inince 'equity event' gerçekleşir. Uzak da olsa bir hisse bariyerine çarpmak kredi olayından <b>daha olası</b> (hisse iflassız çökebilir). EDS CDO'ları A'nın üstünde not almakta zorlanır (crash senaryosu stres testi). "
           "Derin OTM put'a çok benzer (strike = bariyer, nakit ödeme); ana fark EDS vadesinin çok daha uzun olabilmesi."),
    dict(id="c16-028", t="diyagram", src=S + "504–505 (denklem 48)", img="c16_trs",
         q="Total return swap (TRS) CDS'ten nasıl farklı? Fonlanmış pozisyon eşdeğerliğini yaz.",
         a="CDS sadece <b>temerrüdü</b> işler. TRS temerrüdü, kredi bozulmasını ve piyasa riskini <b>birlikte</b> işler: koruma satıcısı varlıktaki her değer kaybını (temerrüt dahil) öder + Libor + spread öder; koruma alıcısı değer artışını ve kuponu öder. "
           "Eşdeğer: A− ratingli katılımcı \\(S_t\\)'yi Libor borcuyla (spread \\(d_{t_0}\\)) alır; \\(t_{i+1}\\)'de net"
           "\\[(\\Delta S_{t_{i+1}}+c)-(L_{t_i}+d_{t_0})S_{t_0}\\Delta\\]"
           "TRS ile bu işlemi yapmadan aynı pozisyona girer → <b>koruma satıcısı</b> (varlığı fonlayarak almış gibi). Bankalar bunu krediye tercih edebilir; TRS bir fonlama aracı.",
         ex="Diyagramda yönler kitabın tanımına göre koruma satıcısı = varlıkta uzun taraf (getiriyi alır, fonlama öder)."),
    dict(id="c16-029", t="atom", src=S + "505 (IFR 2001)",
         q="Arjantin 2001 örneği: temerrüde saatler kala CDS nasıl fiyatlandı?",
         a="1 yıllık mid 4,000 bp'ye çıktı (en yüksek işlem 2,350 bp); çok geniş bid/offer. Trader'lar Arjantin FRB'lerinin 63.5 kapanışından (Libor + 3,060 bp asset swap eşdeğeri) başlayıp temerrüt swapı yazmanın teorik riski için %30–40 baz eklediler (yıl boyunca Latin Amerika devletlerinde baz toplam spread'in ~%10'u). \\$1 milyar+ koruma işlem görmüş; yapılandırmanın şekline göre ödeme koşulları tartışmalı. 'Bilim değil sanat.'"),
    dict(id="c16-030", t="zorlayici", src=S + "479–505",
         q="Bölüm 16'yı tek kontrat denklemi ve iki fiyatlama ilişkisine indir.",
         a="Riskli tahvil = alıcı swap + temerrütsüz mevduat + CDS satışı; \\(c\\approx Co-s\\) (par'da) ve \\(c\\approx(1-R)p\\). "
           "Cümle: <b>CDS riskli tahvilden faiz ve fonlama çıkarılınca kalan saf temerrüt bacağıdır; pratikte baz (vergi, CTD, repo, likidite, restructuring) ve risky annuity konveksitesi teorik eşitliği bozar.</b>"),
    dict(id="c16-031", t="varyasyon", src=S + "497 (denklem 38)",
         q="Varyasyon: CDS 200 bp, recovery %40 → yıllık risk-nötr temerrüt olasılığı? Recovery %20 olsaydı? 5 yılda temerrüt olasılığı (sabit intensity)?",
         a="\\(p=c/(1-R)=.02/.6\\approx\\)<b>%3.33</b>; R = %20 → \\(.02/.8=\\)<b>%2.5</b>. 5 yıl: \\(1-e^{-5p}\\approx1-e^{-.167}\\approx\\)<b>%15.4</b> (R = %40). Aynı spread, düşük recovery → daha düşük olasılık."),
    dict(id="c16-032", t="uygulama", src=S + "485–492",
         q="Haftalık uygulama: Türkiye 5 yıllık CDS'ini ve benzer vadeli Türkiye USD Eurobond'unun getirisini al. Bond getirisi − USD swap oranı ile CDS'i karşılaştır: baz pozitif mi negatif mi? Tahvil par'dan uzaksa asset swap spread'ini hesapla.",
         a="Açık uçlu. Negatif baz: tahvil al + CDS al (temerrüt riski hedge'li carry), ama repo, karşı taraf, CTD ve restructuring şartlarını (sovereign CDS'ler genelde restructuring içerir) kontrol et. Verileri kaynağı ve tarihiyle not et."),
]
