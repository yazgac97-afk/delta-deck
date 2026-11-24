CHAPTER = {"no": 2, "title": "Kavramlar, piyasalar ve konvansiyonlar", "pages": "23–46"}

_P = [80, 120]
DIAGRAMS = {
    "c02_long_pro": ("payoff", {"title": "Profesyonelin uzun pozisyonu (fonlanmış)",
        "xlabel": "Fiyat P", "ylabel": "Net değer",
        "lines": [(_P, [-20, 20], "Varlık − borç (eğim +1)")], "marks": [(100, "P0=100")]}),
    "c02_short": ("payoff", {"title": "Kısa pozisyon (ödünç menkul satılmış)",
        "xlabel": "Fiyat P", "ylabel": "Kazanç / zarar",
        "lines": [(_P, [20, -20], "eğim −1")], "marks": [(100, "P0=100")]}),
    "c02_hedge": ("payoff", {"title": "Hedge: kısa tahvil + vadeli/benzer tahvil alımı",
        "xlabel": "Tahvil fiyatı", "ylabel": "Kazanç / zarar",
        "lines": [(_P, [20, -20], "kısa tahvil"), (_P, [-19, 19], "uzun (benzer/vadeli)", "dashed"),
                  (_P, [1, -1], "net ≈ 0 (baz riski)", "dotted")], "marks": [(100, "P0")]}),
}

S = "s. "
CARDS = [
    # ---------- markets ----------
    dict(id="c02-001", t="atom", src=S + "23",
         q="Onshore (yerel) piyasaları tanımlayan iki özellik nedir?",
         a="(1) Mevduata uygulanan <b>zorunlu karşılıklar</b> (reserve requirements). "
           "(2) Yeni ihraç edilen menkullerin resmi <b>kayıt (registration) süreci</b>. İkisinin de maliyet, likidite ve vergi sonuçları var."),
    dict(id="c02-002", t="atom", src=S + "23–24",
         q="%10 zorunlu karşılık örneğinde banka neden kredi faizini yaklaşık %10 daha yüksek tutmak zorunda kalır?",
         a="Mevduatın tamamı (100) için faiz öder ama sadece 90'ını kredi/interbank'ta kullanıp faiz kazanır; 10 faizsiz olarak merkez bankasında durur. "
           "Bu ek maliyet büyük tutarların döndüğü likit bir toptan para piyasasını engeller."),
    dict(id="c02-003", t="atom", src=S + "24",
         q="Kayıt (registration) süreci finans mühendisliği açısından hangi iki sonucu doğurur?",
         a="(1) Kayıtlı menkullerde ihraç maliyeti, hamiline (bearer) menkullere göre yüksek. "
           "(2) Kaydı gerekmeyen ihraç daha az bilgi açıklar."),
    dict(id="c02-004", t="atom", src=S + "24",
         q="'Euromarket'teki <b>Euro</b> öneki ne anlama gelir?",
         a="Avrupa ya da Euro para birimi değil. Zorunlu karşılık ve kayıt açısından düzenleyicilerin ve merkez bankalarının resmi kontrolü <b>dışında</b> kalan piyasa demek. "
           "En önemli ikisi: Eurocurrency ve Eurobond piyasaları."),
    dict(id="c02-005", t="atom", src=S + "24",
         q="New York'taki bir Eurodollar mevduatı, onshore perakende mevduattan nasıl ayrılır?",
         a="Sadece bankalar arası bir piyasa; para ABD'den hiç çıkmaz. Mevduat <b>2 günde</b> valörlenir (onshore'da aynı gün). "
           "Zorunlu karşılık olmadığından 100 milyonun <b>tamamı</b> tekrar kredi olarak verilebilir."),
    dict(id="c02-006", t="atom", src=S + "24–25",
         q="Eurobond'un özellikleri nelerdir (kitaba göre)?",
         a="Resmi kayıt olmadan, <b>hamiline</b> olarak satılır; daha az düzenleyici denetim; (kitap yazıldığında) stopaj yok. "
           "Birincil piyasa Londra; ikincil piyasa/kotasyon Brüksel, Lüksemburg vb. Takas Euroclear veya Cedel üzerinden."),
    dict(id="c02-007", t="atom", src=S + "25",
         q="Tahvil ve döviz dışında offshore pazarlanan enstrümanlara örnek ver. Türevlerde onshore/offshore karşılığı ne?",
         a="Euro-equity, Euro-commercial paper (ECP), Euro medium-term note (EMTN). "
           "Türevlerde: onshore forward ve swaplara karşılık offshore <b>teslimatsız (non-deliverable) forward ve swaplar</b>."),
    dict(id="c02-008", t="atom", src=S + "25",
         q="OTC piyasa ile organize borsa arasındaki temel fark nedir? Örnek bir dev OTC piyasası?",
         a="OTC kendiliğinden gelişmiştir, resmi organizasyonu yoktur (yine de denetlenir ve ISDA, ICMA gibi kuruluşların standart dokümanları kullanılır); kontratlar esnektir. "
           "Borsa resmidir; ürünler homojen, kontrat özellikleri daha katıdır. "
           "Örnek: <b>faiz swapı piyasası</b>, en yüksek nominal hacimli ve çok dar alış-satış farklı."),
    dict(id="c02-009", t="atom", src=S + "25",
         q="Geleneksel açık artırma (open-outcry) borsasında bir işlemin 4 adımı nedir?",
         a="1) Müşteri brokeri arar, emir yazılır. 2) Emir borsa salonuna, <b>booth</b>'a iletilir. "
           "3) Booth'tan işlemin yapıldığı <b>pit</b>'e gider. 4) Gerçekleşince sözlü teyit zinciri müşteriye kadar geri döner."),
    dict(id="c02-010", t="atom", src=S + "25–26",
         q="Spot işlem ile vadeli (futures) işlem takas açısından nasıl farklıdır?",
         a="Spot: işlem yapılır, teyit edilir, birkaç gün içinde (takas süresi) para ve menkul el değiştirir. "
           "Futures: pozisyon alınır, küçük bir teminat (<b>initial margin</b>) yatırılır; takas kontrat vadesinde daha sonra olur."),
    dict(id="c02-011", t="atom", src=S + "26",
         q="Vadeli/opsiyon borsasının sağladığı 3 temel hizmet nedir?",
         a="(1) Fiziksel işlem salonu ve pitler ya da elektronik platform. "
           "(2) İşlem fişi damgalandıktan sonra her alıcı ve satıcının gerçek karşı tarafı olan <b>takas odası (clearinghouse)</b>. "
           "(3) Gereken kontratları tasarlamak ve şeffaf, güvenilir bir işlem ortamı sunmak."),
    dict(id="c02-012", t="atom", src=S + "26",
         q="Takas odası karşı taraf riskini nasıl düşürür?",
         a="Fiş damgalanana kadar iki pit trader birbirinin karşı tarafıdır; sonra takas odası <b>tüm</b> uzun ve kısa pozisyonların tek karşı tarafı olur. "
           "Ayrıca trader'larla değil <b>takas üyeleriyle</b> (clearing members) çalışarak riski daha da azaltır."),
    dict(id="c02-013", t="formul", src=S + "26",
         q="Eurodollar vadelisi T günü 98.75, T+1 uzlaşma fiyatı 98.10. Uzun pozisyon ne olur?",
         a="Fiyat 0.65 düştü → uzun pozisyonun <b>zararı</b>. Pozisyon piyasaya göre değerlenir (mark-to-market), takas firması müşteri bakiyesini bu tutar kadar düşürür.",
         ex="Uzlaşma fiyatını borsa belirler, son işlem fiyatı olmak zorunda değil (dipnot 5)."),
    dict(id="c02-014", t="atom", src=S + "26",
         q="Günlük mark-to-market neden var?",
         a="Futures alımında nakit ödenmez, sadece teminat ayrılır. Bu kaldıraç likiditeyi artırır ama risklidir; borsa, taraflar kazanç/zararını <b>her gün</b> realize etsin diye pozisyonları gün sonu uzlaşma fiyatıyla yeniden değerler."),
    dict(id="c02-015", t="atom", src=S + "27",
         q="Açık pozisyon (open interest) nedir?",
         a="Henüz teslimat, nakdi uzlaşma veya ters pozisyonla kapatılmamış vadeli kontratların sayısı."),
    # ---------- players ----------
    dict(id="c02-016", t="atom", src=S + "27",
         q="Market maker, trader, broker ve dealer arasındaki farkları sırala.",
         a="<b>Market maker:</b> kotasyon verdiği fiyattan alıp satmak zorunda (bid ve ask); büyük stok tutmaz, uzun süre de tutmaz. "
           "<b>Trader:</b> müşteri emirlerini ve şirket hesabına işlemleri pozisyon limitleri içinde yapar; piyasa yapmaz. "
           "<b>Broker:</b> stok tutmaz, alıcı ile satıcıyı buluşturur; daha <b>gizli</b> (trader müşterinin kimliğini öğrenir). "
           "<b>Dealer:</b> iki yönlü fiyat verir ve market maker'dan daha uzun süre büyük stok tutar."),
    dict(id="c02-017", t="atom", src=S + "27",
         q="Trading book ile yatırım portföyü (investment portfolio) arasındaki fark nedir?",
         a="Trading book, müşteri için alım satım yaparken ürünleri kısa süre stokta tutmak zorunda kalındığı için vardır ve periyodik olarak hedge edilir. "
           "Yatırım portföyü yatırım amacıyla tutulur."),
    dict(id="c02-018", t="atom", src=S + "27",
         q="Risk yöneticisi, düzenleyici ve araştırmacı/analist oyuncularının rolü nedir?",
         a="<b>Risk yöneticisi:</b> işlemleri önceden belirlenmiş sınırlar içinde mi diye değerlendirip onaylar. "
           "<b>Düzenleyici:</b> önemli oyuncu; uygulayıcılar <b>vergi arbitrajı</b> ve <b>düzenleyici arbitraj</b> pozisyonları alır, mühendisliğin büyük kısmı bu ihtiyaçlara yöneliktir. "
           "<b>Analist/araştırmacı:</b> işlem yapmaz, bilgi sağlar; analist şirket bazında al/sat/tut önerir, araştırmacı makro tahmin yapar."),
    # ---------- mechanics ----------
    dict(id="c02-019", t="atom", src=S + "28",
         q="OTC bir işlemin front, middle ve back office'teki yolculuğunu anlat.",
         a="Trader işlem fişini yazar ve front office sistemine girer → <b>middle office</b> (aynı katta) ilk doğrulamayı yapar → "
           "<b>back office</b> (başka kat/bina) son doğrulama, takas talimatları, ödemeler, gelen nakit kontrolü, SWIFT mesajlaşması, nostro ve saklama hesabı mutabakatı."),
    dict(id="c02-020", t="atom", src=S + "28",
         q="Piyasa emri, limit emir ve stop-loss emrinin farkı nedir?",
         a="<b>Piyasa emri:</b> o anki kotasyon fiyatı. <b>Limit emir:</b> belirtilen fiyat ya da daha iyisi gelirse gerçekleşir; geçerlilik süresi de belirtilmeli. "
           "<b>Stop-loss:</b> hedef fiyata gelince pozisyon otomatik kapatılır."),
    dict(id="c02-021", t="atom", src=S + "29",
         q="Price out, quantity out ve time out nedir?",
         a="Açık artırma borsasındaki <b>out-trade</b> hataları: alıcı ve satıcının farklı fiyat (price out), farklı miktar (quantity out; ör. biri '100 aldım', diğeri '50 sattım' der) "
           "veya opsiyonda farklı vade (time out) kaydetmesi. Seans sonrası düzeltilir; kayıp işlemler (missing trades) de pazarlıkla çözülür."),
    dict(id="c02-022", t="atom", src=S + "29",
         q="Takas (settlement), klering ve saklama (custody) arasındaki fark nedir?",
         a="<b>Takas:</b> menkulü alıp parayı ödemek. <b>Klering:</b> iki tarafın emirlerinin eşleştirilip işlemin sonlandırılması; işlem ancak kleringle tamamlanır. "
           "<b>Saklama:</b> menkullerin seçilmiş depolarda güvenle tutulması (custodian). FedWire, Euroclear, Cedel menkul kıymet klering firmaları; CHIPS (ABD) ve CHAPS (İngiltere) çok taraflı netleştirmeli ödeme sistemleri."),
    dict(id="c02-023", t="atom", src=S + "29",
         q="DVP nedir? SWIFT'in avantajı nedir?",
         a="<b>DVP (delivery versus payment):</b> spot işlemlerde önce menkul teslim edilir, sonra nakit ödenir. "
           "<b>SWIFT:</b> uluslararası bankalara ait kâğıtsız mesajlaşma ağı; avantajı müşteri/banka transferi, FX, kredi, mevduat mesajlarının <b>standartlaşması</b>."),
    dict(id="c02-024", t="atom", src=S + "29–30",
         q="Kitaba göre (2008) 'regular way' takas süreleri: ABD hazine, kurumsal/uluslararası tahvil, CP, ABD hisse, Euro mevduat, FX?",
         a="ABD hazine T+1 (verimli firmalarda aynı gün nakit takası da yaygın); kurumsal ve uluslararası tahvil T+3; CP aynı gün; ABD hisse spot T+3; "
           "Euromarket mevduatı T+2; FX T+2 (<b>spot date</b>). Gece borçlanmada nakit takası seçilebilir.",
         ex="Bunlar kitabın yazıldığı dönemin kuralları; güncel takas sürelerini ilgili piyasadan kontrol et."),
    dict(id="c02-025", t="atom", src=S + "30",
         q="T+2'yi doğru yorumlamak için ne gerekir? Value date, deal date ve effective date ne demek?",
         a="Takas günü iş günü cinsindendir → hangi <b>tatil konvansiyonu</b> geçerli, bilinmeli. "
           "<b>Value date:</b> takas günü, nakdin el değiştirdiği gün. <b>Deal date:</b> swap sözleşmesinin imzalandığı gün. "
           "<b>Effective date:</b> swapın fiilen başladığı, sonradan belirlenen gün."),
    # ---------- conventions ----------
    dict(id="c02-026", t="atom", src=S + "30–31",
         q="Londra para ve döviz piyasalarında faiz nasıl kote edilir, diğer merkezlerde nasıl? Örnek ver.",
         a="Londra'da önce <b>offer (ask)</b>, sonra bid: 5¼ – 5⅛. Diğer merkezlerde önce bid sonra ask: 5⅛ – 5¼. "
           "Londra Eurodollar faizleri 1/16 ya da 1/32'ye yuvarlanır; birçok merkez iki ondalık kullanır."),
    dict(id="c02-027", t="atom", src=S + "31",
         q="Ondalık kotasyon (decimalization) broker/dealer için neden sorun olabilir?",
         a="Minimum alış-satış farkı kalkar; spread sıfıra kadar daralabilir → diğer her şey sabitken daha düşük işlem kârı."),
    dict(id="c02-028", t="atom", src=S + "31",
         q="Ne kote edilir? Hisse, tahvil, T-bill, cap/floor/swaption ve USD vs EUR swapları için.",
         a="Hisse: fiyat. Tahvil: çoğunlukla fiyat (100 nominal üzerinden iki ondalık), kısa vadeli T-bill hariç. "
           "Cap/floor/swaption: doğrudan <b>volatilite</b>. Swap: USD'de <b>spread</b>, EUR'da swap oranının kendisi. "
           "Neyin kote edildiği fiyatlamayı ve risk yönetimini etkiler."),
    dict(id="c02-029", t="formul", src=S + "31–32 (denklem 1–3)",
         q="Sıfır kuponlu \\(B(t,T)\\) için üç getiri konvansiyonunun formüllerini yaz (yıl = 365).",
         a="(1) Bileşik / bond equivalent: \\(B=\\dfrac{100}{(1+R)^{(T-t)/365}}\\)<br>"
           "(2) Money market: \\(B=\\dfrac{100}{1+R\\frac{T-t}{365}}\\)<br>"
           "(3) İskonto oranı: \\(B=100-R\\frac{T-t}{365}100\\)"),
    dict(id="c02-030", t="formul", src=S + "32",
         q="B = 95, T−t = 180 gün, yıl 365 gün. Üç konvansiyonda R kaçtır? Hangisi 'doğru'?",
         a="(1) %10.9613, (2) %10.6725, (3) %10.1389. Üçü de aynı fiyatı verir; hangisinin kullanılacağına <b>piyasa konvansiyonu</b> karar verir. "
           "Konvansiyon kontratta açıkça yazar; yeni gelen biri bunu atlarsa ciddi hata yapar.",
         ex="Sıralama: bileşik > basit > iskonto. Kendin hesaplayarak doğrula."),
    dict(id="c02-031", t="atom", src=S + "33",
         q="ABD'de hangi piyasa hangi getiri konvansiyonunu kullanır?",
         a="Tahvil piyasaları formül (1): <b>bond equivalent yield</b>. Bankalar arası mevduat/kredi piyasaları formül (2): <b>money-market yield</b>. "
           "CP ve T-bill formül (3): <b>discount rate</b>."),
    dict(id="c02-032", t="atom", src=S + "33",
         q="Sürekli bileşik getiri nasıl tanımlanır ve piyasada ne kadar kullanılır?",
         a="\\(B(t,T)=100e^{-r(T-t)}\\). Piyasalar kote etmeyi sevmez (istisna: bazı perakende mevduatlar); teorik modellerde ve akademide yaygın."),
    dict(id="c02-033", t="atom", src=S + "33",
         q="Libor faizi ne zaman ödenir? Kuponlu tahvilden farkı ne?",
         a="Libor kredi döneminin sonunda tek seferde ödenir: <b>in-arrears</b>. Tahviller ise vadeden önceki tarihlerde periyodik kupon öder."),
    dict(id="c02-034", t="formul", src=S + "33",
         q="30/360'ta 1 Mayıs'tan 13 Temmuz'a kaç gün faiz işler? 28 Şubat 2003'ten 1 Mart 2003'e?",
         a="30 + 30 + 12 = <b>72 gün</b> (takvimde 73). 28 Şubat → 1 Mart: 30/360'ta <b>3 gün</b>; ACT/360 kullanan bankalar arası mevduatta sadece 1 gün."),
    dict(id="c02-035", t="atom", src=S + "33–34",
         q="30/360 ile 30E/360 arasındaki fark nedir? 1 Mart → 31 Mart örneği?",
         a="Ay sonundaki küçük fark. 1–30 Mart: ikisi de 29 gün. <b>1–31 Mart: 30/360 = 30 gün, 30E/360 = 29 gün.</b> 1 Mart–1 Nisan: ikisi de 30. "
           "Yani 30E/360'ta ekstra günün faizi için ayın başına kadar tutmak gerekir. 30E/360 esas olarak Eurobond piyasasında."),
    dict(id="c02-036", t="atom", src=S + "34",
         q="ACT/360, ACT/365 ve ACT/ACT nerelerde kullanılır (kitaba göre)?",
         a="ACT/360: çoğu para piyasası (1 Mayıs–13 Temmuz = 73 gün). ACT/365: ör. Eurosterling para piyasaları. ACT/ACT: birçok tahvil piyasası."),
    dict(id="c02-037", t="atom", src=S + "34",
         q="Libor 5.01, swap 6.23/6.27. Sabit alıp Libor ödeyen için '6.23 − 5.01' neden doğrudan karşılaştırılamaz?",
         a="Libor ACT/360 kote edilir, swap oranı ACT/365 (ya da 30/360) ve yıllık veya 6 aylık olabilir. "
           "Gün sayımı ve ödeme sıklığı farklı → oranlar aynı birimde değil. Teyit fişini kontrol et."),
    dict(id="c02-038", t="atom", src=S + "34",
         q="Kitaba göre USD, JPY, GBP ve EUR swaplarının gün sayımı ve referansı nedir?",
         a="USD: 3a ve 6a Libor'a karşı likit; <b>yıllık, ACT/360</b>. JPY: 6a Libor; <b>6 aylık, ACT/365</b>. "
           "GBP: <b>6 aylık, ACT/365</b>, 6a Libor'a karşı. EUR: 6a Libor <b>ve</b> 6a Euribor'a karşı; <b>yıllık 30/360</b>.",
         ex="Kitap 2008 tarihli; Libor sonrası referans oranlar (SOFR, €STR, SONIA, TONA) bu tabloyu değiştirdi."),
    dict(id="c02-039", t="atom", src=S + "35 (Tablo 2-1)",
         q="Tablo 2-1'den: ABD hazine tahvili, ABD T-bill, Eurobond, İngiliz gilt ve Alman Bund konvansiyonları?",
         a="ABD Treasuries: ACT/ACT, 6 aylık, B-E yield. ABD T-bill/CP/BA: ACT/360, discount. Eurobond: 30E/360, yield. "
           "Gilt: ACT/365 (6 aylık), B-E yield. Bund: 30E/360 (yıllık), B-E yield.",
         ex="Day-count zamanı ölçme konvansiyonu; 6 aylık, 3 aylık gibi bileşim sıklığı ise getiri kotasyonu konvansiyonunun parçası (dipnot 10)."),
    dict(id="c02-040", t="atom", src=S + "35",
         q="Tatil konvansiyonu neden kontrata yazılır, hangi seçenekler var?",
         a="Ülkelerin tatilleri farklı; karşı tarafın piyasası kapalıysa beklenen nakit gelmeyebilir. Kontrat hangi takvimin (Londra, New York vb.) geçerli olduğunu ve "
           "ödeme tatile denk gelirse <b>bir sonraki</b> ya da <b>bir önceki iş günü</b> (veya başka bir düzenleme) uygulanacağını belirtir."),
    dict(id="c02-041", t="formul", src=S + "36",
         q="Eurodollar mevduatı: 100,000$, takas 7 Haziran, vade 5 Temmuz 2002, offer %4.789. Faiz nasıl hesaplanır, üç önemli nokta?",
         a="Faiz \\(=100{,}000\\times0.04789\\times30/360\\). "
           "(1) Takas gününde faiz işler, vade gününde işlemez → 30 gün. (2) Offer oranı → bankanın mevduat <b>sattığı</b> taraftan bakıyoruz. "
           "(3) \\((1+r\\delta)100{,}000-100{,}000\\) kullanılır, \\((1+r)^\\delta\\) değil."),
    dict(id="c02-042", t="atom", src=S + "36",
         q="Eurobond örneğinden (EIB %5) iki konvansiyon dersi nedir?",
         a="Eurobondlar kuponu <b>yıllık</b> öder (ABD hazinesi gibi 6 aylık değil) ve Eurobond yılı 360 gündür. Birikmiş faiz para piyasasındaki gibi hesaplanır."),
    dict(id="c02-043", t="atom", src=S + "37",
         q="Piyasa konvansiyonuna göre enstrümanlar hangi 6 sektöre ayrılır?",
         a="(1) Sabit getirili: para piyasası (CD, depo, CP, banker's acceptance, T-bill) ve tahvil piyasası (bond, note, FRN). (2) Hisse. (3) Döviz ve emtia. "
           "(4) Türevler (faiz, hisse, döviz, emtia). (5) Kredi enstrümanları (yüksek getirili ve kurumsal tahvil, kredi türevleri, CDS, garantiler). (6) Yapılandırılmış ürünler (MBS, CDO, ABS)."),
    # ---------- positions ----------
    dict(id="c02-044", t="atom", src=S + "37",
         q="Kısa pozisyon sadece bir enstrümanda mı olur? Örnek ver.",
         a="Hayır; bir <b>riske</b> de kısa/uzun olunabilir. Volatilitede kısa: volatilite artarsa kaybedersin. Spread'de kısa: spread açılırsa kaybedersin."),
    dict(id="c02-045", t="diyagram", src=S + "37–38 (Şekil 2-2b)", img="c02_long_pro",
         q="Çiz: Fiyatı 100 olan varlığı alan <b>piyasa profesyonelinin</b> payoff diyagramı. Yatırımcınınkinden farkı ne?",
         a="Yatırımcı kendi 100'üyle alır, başlangıç net değeri 100. Profesyonelin parası yok: 100'ü <b>borçlanıp</b> alır (fonlama) → "
           "başlangıçta net değer <b>sıfır</b>. Sahip olduğu şey varlığın kendisi değil, ona maruz kalma (exposure)."),
    dict(id="c02-046", t="diyagram", src=S + "39 (Şekil 2-3)", img="c02_short",
         q="Çiz: kısa pozisyonun payoff diyagramı. Başlangıçta değer neden kendiliğinden sıfır?",
         a="Ödünç alınan menkul 100'den satılır; elde edilen nakit ödünç alınan varlığın değerine eşit → başlangıç değeri 0. Fiyat yükselirse daha değerli bir menkul iade edilecek (zarar), düşerse ucuza alınıp iade edilir (kâr). Eğim −1."),
    dict(id="c02-047", t="atom", src=S + "39",
         q="Delta nedir? Uzun ve kısa pozisyonun deltası kaçtır? Diyagramlara alış-satış farkı eklenirse ne değişir?",
         a="Pozisyonun fiyat değişimine duyarlılığı. Uzun: +1, kısa: −1. Diğer kısmi türevler 'Greeks'. "
           "Alış-satış farkı katılırsa başlangıç noktası sıfır değil, (bid−ask) olur (dipnot 11)."),
    dict(id="c02-048", t="diyagram", src=S + "39–40 (Şekil 2-4)", img="c02_hedge",
         q="Hedge nedir? Kısa tahvil pozisyonunu iki yolla nasıl hedge edersin? Çiz.",
         a="Hedge: pozisyonu kapatmadan maruziyetini yok etmek. (1) Spot piyasada benzer bir tahvil al → geriye <b>baz riski</b> kalır. "
           "(2) Forward/vadeli tahvil al → nakit gerekmez; vadeli fiyat spot ile aynı değil ama kâr/zarar benzer. "
           "Temel ilke: mümkün olduğunca <b>yeni fonlama gerektirmeyen</b> pozisyonlarla çalış."),
    dict(id="c02-049", t="atom", src=S + "40–41",
         q="Arbitrajın teorideki ve piyasa pratiğindeki anlamı nasıl farklı?",
         a="<b>Teori:</b> bugün maliyeti sıfır olup gelecekte negatif olmayan getiri veren portföy (ya da negatif fiyatlı, gelecek getirisi sıfır portföy) yoksa fiyatlar <b>arbitrajsızdır</b> (fair value). "
           "<b>Pratik ('arb'):</b> riski olan, para kaybedebilen ama yüksek kâr getirme olasılığı yüksek pozisyon."),
    dict(id="c02-050", t="atom", src=S + "41",
         q="A varlığının B'yi 'outperform' etmesi tam olarak ne demek?",
         a="A'da uzun ve aynı anda B'de kısa pozisyon para kazandırıyorsa A, B'yi outperform eder. Göreli performanstır, spread işlemleri için önemli."),
    # ---------- syndication ----------
    dict(id="c02-051", t="atom", src=S + "41",
         q="Eurobond sendikasyonunun örnek takvimi nedir (D-14'ten D+24'e)?",
         a="D-14: lider seçilir, <b>mandate</b> verilir, ihraç stratejisi, dokümantasyon başlar. D-7: dokümantasyon biter, eş-yöneticiler belirlenir. "
           "D: <b>launch</b>, underwriter ve satış grubuna bildirim, basında duyuru. D+8: ön tahsis. D+9: <b>fiyatlama</b>. D+10: arz, tahsis bildirimleri. D+24: <b>ödeme</b>."),
    dict(id="c02-052", t="atom", src=S + "42",
         q="Tahvil ihracı ile sendikasyon kredisi arasındaki farklar nelerdir?",
         a="Sendikasyon kredisi bankacılık defterinde/kredi departmanında, standart kredi gibi izlenir; izahname bilgisi o kadar önemli değil; ajan aracılığıyla banka-müşteri ilişkisi sürer. "
           "Tahvil yatırım/trading defterinde; izahname ciddiye alınır; borç veren ile alan arasındaki ilişki çok daha uzak → sadece kredi notu iyi isimlere açık. Vadeler de çok farklı olabilir."),
    # ---------- hedge funds ----------
    dict(id="c02-053", t="atom", src=S + "42–43",
         q="Hedge fonları yatırım fonlarından ayıran 3 özellik nedir?",
         a="(1) Başta sadece yüksek servetli kişilere açık ve kayıt/düzenleme dışı. (2) Piyasada <b>açığa satış</b> yapabilir (adı 'hedge' buradan). "
           "(3) Benchmark'a göre göreli değil <b>mutlak getiri</b> hedefler. Türev, kaldıraç ve açığa satış kullanabilir."),
    dict(id="c02-054", t="atom", src=S + "43",
         q="Hedge fon ücret yapısı nedir (kitap, ~2006)? High-water mark ne işe yarar?",
         a="Yatırım fonu: yıllık 30–50 bp. Hedge fon: yıllık %1–2 yönetim + fazla getirinin %20'sine kadar performans ücreti. Fon sepeti fonları ek %1–1.5 yönetim + ortalama %10 performans. "
           "<b>High-water mark:</b> portföy değeri önceki zirvenin altına düşerse, o seviye aşılana kadar performans ücreti alınmaz → sert düşüşten sonra fonlar kapatılıp başka yapıyla yeniden kurulabilir."),
    dict(id="c02-055", t="atom", src=S + "43–44",
         q="Hedge fon strateji sınıflarını say ve her birini bir cümleyle tanımla.",
         a="<b>Global macro:</b> makro trendlere türevle kaldıraçlı bahis. <b>Managed futures:</b> teknik analizle vadeli trend takibi. "
           "<b>Long/short:</b> ucuzu al, pahalıyı aç sat; net uzun/kısa olabilir (short bias alt sınıfı). <b>Emerging markets:</b> çoğunlukla al-sat, açığa satış sınırlı. "
           "<b>Event driven:</b> birleşme/risk arbitrajı ve sıkıntılı borç. <b>Relative value.</b> <b>Equity neutral:</b> nakit ve/veya piyasa nötr. "
           "<b>Fixed income:</b> kurumsal vs devlet, nakit vs vadeli, eğri. <b>Convertible arbitrage.</b> <b>Kredi türevleri / sermaye yapısı arbitrajı:</b> tahvil vs hisse."),
    dict(id="c02-056", t="atom", src=S + "44–45",
         q="Prime broker hedge fonlara ne sağlar, nasıl para kazanır?",
         a="Takas, saklama, menkul ödünç verme, işlem gerçekleştirme, kaldıraçlı finansman (10 kat ve üstü), açığa satış için ödünç bulma, pozisyon tutma ve risk yönetimi sistemleri. "
           "Gelir: komisyonlar ve para piyasası oranının üstünde kredi primi."),
    # ---------- application ----------
    dict(id="c02-057", t="uygulama", src=S + "46 (Alıştırma 2)",
         q="Haftalık uygulama: HON 27.80, GE 53.98; GE'nin HON hissesi başına 1.055 GE teklif edeceğini 'biliyorsun'. Hangi pozisyonu alırsın? Fon gerekir mi? Akademik anlamda arbitraj mı? Riskler?",
         a="Birleşme arbitrajı: HON al, hisse başına 1.055 GE açığa sat. 1.055 × 53.98 ≈ 56.95 > 27.80 → spread büyük. "
           "Açığa satış geliri alımı kısmen fonlar (kalanı borç/teminat ile). Akademik anlamda arbitraj <b>değil</b>: anlaşmanın gerçekleşmeme, oranın değişme, ödünç bulma ve fonlama riskleri var (pratikteki 'arb').",
         ex="Kendi rakamlarınla yeniden hesapla. Türkiye uyarlaması: BİST'te bir birleşme/pay değişim oranı açıklandığında aynı yapıyı kur."),
    dict(id="c02-058", t="uygulama", src=S + "46 (Alıştırma 3)",
         q="Haftalık uygulama: Prop dealer'lar Liffe Euromark vadelisini alıp Matif Pibor vadelisini satıyor (Euribor > Euro BBA Libor bahsi). Pozisyonu çiz. Yatay ve dikey eksende ne var? Ani resesyonda tüm faizler düşerse ne olur?",
         a="Eurodollar tipi vadelilerde fiyat = 100 − faiz. Libor'a bağlı kontratta uzun, Euribor'a bağlı kontratta kısa → fiilen <b>Euribor al, Libor öde</b>. "
           "Yatay eksen: iki fixing arasındaki spread (Euribor − Libor); dikey eksen: kâr/zarar. Pozisyon (yaklaşık) paralel faiz hareketine karşı korunmalı, kâr <b>spread</b>'e bağlı; "
           "faizler paralel düşerse etki küçük, ama spread daralırsa kaybedilir.",
         ex="Gerekçe: Euribor 57 bankadan (bazıları düşük notlu), BBA Libor 16 bankadan derleniyordu."),
    dict(id="c02-059", t="uygulama", src=S + "46 (Alıştırma 1)",
         q="Haftalık uygulama: Swap 5.06/5.10, nominal 100 milyon. USD ve EUR'da sabit ödeyen; JPY ve GBP'de sabit alan için sabit ödemeleri hesapla.",
         a="Sabit ödeyen offer'dan öder (5.10), sabit alan bid'den alır (5.06). USD: yıllık ACT/360 → 100mn × 5.10% × gün/360. EUR: yıllık 30/360 → 100mn × 5.10% × 360/360 = 5.1mn. "
           "JPY ve GBP: 6 aylık ACT/365 → 100mn × 5.06% × gün/365 (≈ yarım yıl).",
         ex="Gün sayısını gerçek takvimden hesapla; kitap konvansiyonları 2008 itibarıyla."),
    # ---------- forcing ----------
    dict(id="c02-060", t="zorlayici", src=S + "23–46",
         q="Bölüm 2'yi tek cümleye indir: neden bir finans mühendisi konvansiyonları kontrol etmeden hiçbir formülü kullanmamalı?",
         a="Aynı fiyat farklı konvansiyonlarla farklı oranlara karşılık gelir (95 → %10.96 / %10.67 / %10.14). Neyin, hangi formül, gün sayımı, takas ve tatil kuralıyla kote edildiği "
           "hem fiyatlamayı hem riski belirler; ve profesyonelin parası olmadığı için her pozisyon fonlanmış, başlangıç değeri sıfır bir maruziyettir."),
    dict(id="c02-061", t="varyasyon", src=S + "31–33",
         q="Varyasyon: Aynı 180 günlük kâğıt için fiyat 95 yerine 97.5 olsaydı, üç konvansiyonun R sıralaması değişir mi? Neden?",
         a="Değişmez: bileşik > money-market > iskonto. İskonto oranı fiyatın kendisine, money-market oranı fiyata göre faize bakar; bileşik üs nedeniyle en yüksek çıkar. "
           "Rakamları kendin hesapla (R3 = 2.5×365/180/100 ≈ %5.07)."),
]
