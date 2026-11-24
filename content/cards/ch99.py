CHAPTER = {"no": 99, "title": "Zorlayıcı ve karıştırmalı sorular", "pages": "1–661"}

DIAGRAMS = {}

S = "kitap geneli, "
CARDS = [
    dict(id="c99-001", t="zorlayici", src=S + "Bölüm 1, 5",
         q="Kitabın 'sıfır'ı nedir ve neredeyse her swap'ı nasıl üretir? Üç örnekle göster.",
         a="Sıfır: değeri her zaman sıfır olan forward Libor kredisi (\\(\\frac{(1+L\\delta)100}{1+L\\delta}=100\\)). Bir varlığa eklenince risk aynı kalır, nakit akışı/bilanço/vergi özelliği değişir. "
           "(1) Par tahvil + Libor kredisi = <b>faiz swapı</b> (Bölüm 1, 5). (2) Hisse yatırımı + Libor kredisi = <b>equity swap</b> (5). (3) Riskli tahvil + Libor kredisi + ödeyici IRS = <b>CDS</b> (5, 16). Ortak kural: varlığı Libor'la fonla, anaparalar sadeleşir, geriye 'varlığın getirisini al, Libor öde' kalır."),
    dict(id="c99-002", t="zorlayici", src=S + "Bölüm 3, 5, 6, 10, 16, 21, 22",
         q="Kitabın en önemli kontrat denklemlerinden yedisini ezberden yaz.",
         a="(1) Forward = spot + fonlama (repo) (Bölüm 3, 6). (2) Payer swap = kısa par tahvil + uzun FRN (5). (3) Riskli tahvil = alıcı swap + temerrütsüz mevduat + CDS satışı (16). "
           "(4) Uzun call − uzun put = uzun forward (10). (5) Vanilya = knock-in + knock-out (10). (6) Forward payer swap = payer swaption − receiver swaption = cap − floor (21). (7) Riskli convertible = alıcı swap + FRN + CDS satışı + n call (22)."),
    dict(id="c99-003", t="zorlayici", src=S + "Bölüm 5–7, 10–12",
         q="Kitaptaki üç replikasyon türünü karşılaştır: statik, dinamik, durum fiyatlarıyla. Hangisi ne zaman çalışmaz?",
         a="<b>Statik</b> (Bölüm 5–6, 10): sabit ağırlıklar, nakit akış diyagramı + kontrat denklemi; bileşenlerin likit piyasası yoksa ya da hedef çok doğrusal değilse çalışmaz. "
           "<b>Dinamik</b> (7–8): ağırlıklar zamanla değişir, self-financing; işlem maliyeti, sıçramalar, volatilite değişimi ve model riski bozar. "
           "<b>Durum fiyatları / martingale</b> (11–12): likit opsiyonlardan Q'lar → her payoff; eksik piyasada (stokastik vol, sıçrama) ve illikit strike'larda zayıflar. Hepsinin özü: <b>arbitrajsız fiyat = replike eden portföyün maliyeti</b>."),
    dict(id="c99-004", t="zorlayici", src=S + "Bölüm 8, 9, 14, 15, 17, 19, 20, 21",
         q="Volatilite kitapta hangi kılıklarda karşına çıkar? Her biri için 'kim uzun gamma/vol' sorusunu cevapla.",
         a="(1) Delta-hedge'li opsiyon: alıcı uzun gamma, theta öder (8). (2) Uzun vadeli tahvil/receiver swap: konveksite = uzun vol (9). (3) Varyans swapı: alıcı gerçekleşen varyansa uzun (14). (4) Smile: OTM put satıcısı kısa kuyruk vol'ü (15). "
           "(5) Range accrual/callable not alıcısı: vol satıcısı (17). (6) Napoleon satıcısı: volatility gamma maliyeti (17). (7) Delta-hedge'li uzun korelasyon tranş pozisyonu: uzun gamma, kısa iGamma (19). (8) CPPI: uzun opsiyon benzeri, gap'te kısa sıçrama (20). (9) Mortgage sahibi: kısa swaption = kısa vol (21)."),
    dict(id="c99-005", t="zorlayici", src=S + "Bölüm 11, 12, 13, 21",
         q="Hangi ürün için hangi numéraire/ölçü? Dört ölçüyü ürünlerle eşleştir.",
         a="<b>Risk-nötr (birikim hesabı)</b>: hisse ve FX opsiyonları, Monte Carlo, quanto (yerli/yabancı) (Bölüm 11–12). <b>T-forward (B(t,T))</b>: caplet, FRA, tek bir forward'a bağlı payoff'lar; forward Libor kendi ölçüsünde martingale (13, 21). "
           "<b>Terminal forward</b>: birden çok forward'a doğrusal olmayan biçimde bağlı ürünler (CMS, in-arrears) — drift düzeltmeleriyle (13). <b>Swap (annuity) ölçüsü</b>: swaption'lar; forward swap oranı martingale, fiyat = annuity × Black (21). Kural: ödemenin tarihine ve yapısına uyan numéraire'i seç ki ilgili oran driftsiz olsun."),
    dict(id="c99-006", t="zorlayici", src=S + "Bölüm 4, 9, 12, 13, 17",
         q="Kitaptaki konveksite düzeltmelerini listele: hangi iki fiyat arasındaki fark, işareti ve nedeni?",
         a="(1) <b>Futures vs forward</b> (ED): futures oranı forward'dan yüksek; günlük MTM ve faizle korelasyon (Bölüm 4, 9, 13). (2) <b>Libor-in-arrears</b>: in-arrears oran vanilyadan yüksek; \\(\\delta F^2e^{\\sigma^2\\tau}\\) terimi, caplet vol'üne bağlı (9, 13). "
           "(3) <b>CMS</b>: CMS oranı forward swap oranından yüksek (pozitif eğimli eğri); swap oranı o dönemin doğal oranı değil (13, 17). (4) <b>Quanto</b>: drift \\(r^*-\\rho\\sigma_x\\sigma_s\\); ρ > 0 ise quanto forward daha düşük (9, 12). Ortak neden: ödeme, oranın 'doğal' numéraire'inden farklı bir tarih/para biriminde."),
    dict(id="c99-007", t="zorlayici", src=S + "Bölüm 9, 12, 17, 18, 19",
         q="Korelasyon kitapta nerelerde fiyatlanır ve her birinde kim uzun korelasyon?",
         a="(1) Quanto: FX ile yabancı varlık korelasyonu; ρ > 0'da quanto alıcısı ucuz alır (9, 12). (2) Altiplano: yatırımcı uzun korelasyon (17). (3) CMS spread notu: iki CMS arası korelasyon açık risk (17). "
           "(4) CDO equity tranşı koruma satıcısı: uzun korelasyon; super senior koruma satıcısı: kısa (18, 19). (5) Uzun vadeli kredi endeksi opsiyonları giderek korelasyon ürünü (16). Mayıs 2005: korelasyon çöküşü uzun korelasyon pozisyonlarını iki bacaktan vurdu (19)."),
    dict(id="c99-008", t="zorlayici", src=S + "Bölüm 5, 16, 18, 19, 22",
         q="Kredi zincirini baştan sona anlat: CDS → endeks → tranş → korelasyon → convertible.",
         a="CDS: riskli tahvilden faiz ve fonlama çıkarılınca kalan temerrüt bacağı, \\(c\\approx(1-R)p\\) (Bölüm 5, 16). Endeks: isimlerin DV01-ağırlıklı fonlanmamış CDO'su (18). Tranş: aynı kayıp dağılımının dilimleri, \\(\\min(\\max(L-a,0),d-a)\\) (18). "
           "Korelasyon: tek faktörlü kopula ile tranş fiyatından implied ρ; equity ve senior zıt yönlü (19). Convertible: riskli tahvil içinde örtük CDS + hisse call'u; call'u izole etmek için CDS koruması al (22)."),
    dict(id="c99-009", t="varyasyon", src=S + "Bölüm 3, 5, 10, 13",
         q="Karıştırma: Aynı 'uzun USD/TRY' maruziyetini üç farklı yolla kur ve her birinin nakit, kredi ve konveksite farkını yaz.",
         a="(1) <b>FX forward</b>: \\(f=e\\frac{1+r_{TRY}\\delta}{1+r_{USD}\\delta}\\); peşin nakit yok, karşı taraf riski, doğrusal (Bölüm 3). (2) <b>Spot al + TL borçlan/USD yatır</b> (ya da FX swap): aynı payoff, bilanço ve fonlama kullanır (3, 5). "
           "(3) <b>Opsiyonlarla sentetik</b>: aynı strike ve vadeli USD call al + USD put sat = forward (put-call parity) (10). Doğrusal payoff aynı; farklar likidite, teminat, vergi ve smile'ın bileşen fiyatlarına etkisi."),
    dict(id="c99-010", t="varyasyon", src=S + "Bölüm 9, 17, 21",
         q="Karıştırma: Mortgage erken ödeme hakkı, callable tahvil, Bermudan swaption ve negatif konveksite arasındaki bağı tek zincirde kur.",
         a="Erken ödeme hakkı = ev alıcısının uzun (Amerikan/Bermudan) receiver swaption'ı → mortgage sahibi kısa swaption, <b>negatif konveksite</b> (Bölüm 9, 21). Ajans bunu hedge etmek için konveksite satın alır: swaption alır ya da <b>callable tahvil</b> ihraç eder (yatırımcıdan opsiyon alır) (21). "
           "Yatırımcı tarafında callable not = getiri artırımı için Bermudan swaption <b>satışı</b> (17). Aynı opsiyon zincirin bir ucundan diğerine el değiştirir; piyasa volatilitesi bu akışlarla şekillenir."),
    dict(id="c99-011", t="zorlayici", src=S + "Bölüm 8, 13, 17, 21",
         q="Black formülü kitapta nerelerde ve hangi ortak reçeteyle kullanılır?",
         a="Reçete: (1) dayanak oranı/fiyatı uygun numéraire altında <b>martingale</b> yap, (2) lognormal varsay, (3) Black'i uygula, (4) numéraire'in bugünkü değeriyle çarp. "
           "Örnekler: vadeli üzerine opsiyon \\(e^{-rT}[FN(d_1)-KN(d_2)]\\) (Bölüm 8); caplet \\(B(t_0,t_{i+1})[FN(h_1)-\\kappa N(h_2)]\\delta N\\) (21); swaption annuity × \\([fN(d_1)-\\kappa N(d_2)]\\) (21); forward-start/cliquet için forward vol ile (17). Smile ve Bermudan yapı bu reçeteyi bozan iki ana etken."),
    dict(id="c99-012", t="zorlayici", src=S + "Bölüm 6, 10, 16, 21",
         q="Kitaptaki dört 'arbitraj' örneğini al ve her birinde gerçekten kalan riski yaz.",
         a="(1) <b>Singapur repo-asset swap</b> (Bölüm 6): Sibor − repo spread daralması, swap spread riski, kredi farkı. (2) <b>Conversion/reversal</b> (10): pin riski, eşzamanlı işlem yapamama, maliyet. "
           "(3) <b>Negatif baz</b> (16): repo, karşı taraf, CTD, restructuring, MTM. (4) <b>Danimarka mortgage + Bermudan swaption</b> (21): Bermudan model riski, hane halkı erken ödeme davranışı, kredi. Ortak ders: piyasanın 'arb'ı akademik arbitraj değildir."),
    dict(id="c99-013", t="zorlayici", src=S + "Bölüm 7, 8, 10, 15, 18, 20",
         q="Fiyat sıçramaları (jumps) kitaptaki hangi sonuçları bozar?",
         a="(1) BS ve delta hedge: sürekli yeniden dengeleme varsayımı çöker, model riski (Bölüm 7–8). (2) Stop-loss hedge ve smile: sıçrama riski OTM put'lara daha yüksek vol koydurur (15). "
           "(3) Pin ve bariyer: delta kesikli sıçrar, hedge maliyeti patlar (10). (4) CPPI: sıçrama yastığı negatife iter → <b>gap riski</b>, λ'yı sınırlar (20). (5) Kredi: 'jump to default' (18). Ders: sürekli zaman formüllerinin 'garanti'leri sıçramalı dünyada garanti değildir."),
    dict(id="c99-014", t="zorlayici", src=S + "Bölüm 7, 13, 16, 20",
         q="Likidite kitapta neden sürekli geri gelir? Dört örnek.",
         a="Replikasyon likit bileşen ister. (1) Dinamik replikasyonda bid-ask ve likidite değişimi bilinmeyen ek risk (Bölüm 7). (2) Swap/FRA/bono arası geçişte likit vade bölgeleri farklı (13). "
           "(3) CDS kontrat denklemi illikit tahviller yüzünden 'teorik' kalır (16). (4) CPPI'de illikit dayanak hem çıkışı zorlaştırır hem gap riskinin opsiyonla hedge'ini imkânsız kılar (20). Kitabın ilkesi: fiyatlama ve hedge mümkün olduğunca likit, işlem gören fiyatlara dayanmalı."),
    dict(id="c99-015", t="zorlayici", src=S + "Bölüm 1–22",
         q="Herhangi yeni bir ürünle karşılaşınca uygulayacağın beş adımlı 'Neftci rutini' nedir?",
         a="(1) <b>Nakit akış diyagramını</b> çiz (kim, ne zaman, bilinen/rassal). (2) Akışları bilinen yapı taşlarına <b>ayrıştır</b> (sıfır kupon, FRN, swap, FRA, opsiyon, CDS) → <b>kontrat denklemi</b>. (3) Sağ taraftakilerin <b>likit</b> olup olmadığını kontrol et; değilse dinamik replikasyon/model. "
           "(4) Uygun <b>numéraire/ölçüyü</b> seç, fiyatla; konveksite ve korelasyon düzeltmelerini ekle. (5) <b>Kim kullanır, neden</b> (fonlama, hedge, vergi, düzenleme, görüş) ve kalan riskleri (smile, sıçrama, likidite, kredi) yaz."),
    dict(id="c99-016", t="uygulama", src=S + "Bölüm 1–22",
         q="Türkiye uygulaması (kitap geneli): Son ay içinde gördüğün bir Türk finansal ürününü (yapılandırılmış mevduat, Eurobond, VİOP opsiyonu, repo, TLREF swap, VDMK) seç ve beş adımlı Neftci rutinini baştan sona uygula.",
         a="Açık uçlu. Kontrol listesi: diyagram, kontrat denklemi, bileşenlerin TL piyasasında likiditesi (VİOP, TLREF OIS, DİBS, repo), numéraire ve fiyat, kullanıcı ve amaç, kalan riskler. Kullandığın her veriyi kaynağı ve tarihiyle not et; tahmine dayanma."),
    dict(id="c99-017", t="zorlayici", src=S + "Bölüm 1–22",
         q="Kitabın tamamını tek cümleye indir.",
         a="<b>Her finansal enstrüman, likit yapı taşlarının (sıfır kupon, Libor 'sıfırı', swap, opsiyon, CDS) statik ya da dinamik bir toplamıdır; arbitrajsız fiyat bu toplamın maliyetidir, uygun numéraire'de oranlar martingale olur, ve geriye kalan gerçek riskler volatilite, korelasyon, sıçrama, likidite ve kredidir.</b>"),
    dict(id="c99-018", t="varyasyon", src=S + "Bölüm 10, 15, 17, 21, 22",
         q="Karıştırma: 'Volatilite satarak getiri artırma' kitapta hangi ürünlerde karşına çıktı? Her biri hangi senaryoda patlar?",
         a="(1) Call overwriting (10): sert yükselişte kazanç tavanlanır. (2) Kısa strangle (10): büyük hareketlerde sınırsız kayıp. (3) Range accrual / corridor (17, 21): oran banttan çıkınca kupon gider. (4) Callable not (17): faizler düşünce call edilir, yeniden yatırım riski. "
           "(5) Reverse convertible (22): hisse çökünce anapara yerine fiziki hisse. (6) Volatiliteyle fonlama (15): gerçekleşen vol implied'ı aşınca gamma ödemeleri. Ortak nokta: yüksek kupon = satılan opsiyonun primi."),
]
