import numpy as np
from scipy.stats import norm, binom

CHAPTER = {"no": 18, "title": "Kredi endeksleri ve tranşları", "pages": "547–570"}


def _dist(rho, n=100, p=0.05):
    z = np.linspace(-6, 6, 2001)
    w = norm.pdf(z) * (z[1] - z[0])
    pc = norm.cdf((norm.ppf(p) - np.sqrt(rho) * z) / np.sqrt(1 - rho))
    return [float((binom.pmf(k, n, pc) * w).sum()) for k in range(n + 1)]


_K = list(range(0, 26))
_D1, _D9 = _dist(0.1), _dist(0.9)

DIAGRAMS = {
    "c18_corr": ("payoff", {"title": "100 isim, p = %5: temerrüt sayısı dağılımı (ρ = .1 vs .9)",
        "xlabel": "Temerrüt sayısı D", "ylabel": "Olasılık", "ticks": True, "ylim": (0, 0.2),
        "lines": [(_K, [_D1[k] for k in _K], "ρ = 0.1"), (_K, [_D9[k] for k in _K], "ρ = 0.9 (P(D=0) ≈ .81, kuyruk kalın)", "dashed")],
        "marks": [(3, "3%"), (6, "6%"), (9, "9%"), (12, "12%"), (22, "22%")]}),
    "c18_tranche": ("payoff", {"title": "Tranş kaybı = min(max(L − a, 0), d − a)",
        "xlabel": "Portföy kaybı L (%)", "ylabel": "Tranş kaybı (%)",
        "lines": [([i * 0.25 for i in range(61)], [min(max(i * 0.25, 0), 3) for i in range(61)], "Equity 0–3%"),
                  ([i * 0.25 for i in range(61)], [min(max(i * 0.25 - 3, 0), 3) for i in range(61)], "Mezz 3–6%", "dashed"),
                  ([i * 0.25 for i in range(61)], [min(max(i * 0.25 - 6, 0), 3) for i in range(61)], "Senior 6–9%", "dotted")],
        "marks": [(3, "3"), (6, "6"), (9, "9")]}),
}

S = "s. "
CARDS = [
    dict(id="c18-001", t="atom", src=S + "547",
         q="Bir kredi sepetini tranşlamak neyi mümkün kılar? Teknik sadece krediye mi özgü?",
         a="Kredi <b>korelasyonunu</b> işlemeyi ve fiyatlamayı: korelasyon tranşlı ürünlerden ayrıştırılabilir, fiyatlanır, işlenir. Teknikler genel: korelasyon alıp satmak hisse ve FX yapılandırılmış ürünlerinde de rutin. Bölüm temerrüt korelasyonuna iTraxx/CDX üzerinden odaklanır; ABX ve LCDX de ele alınır."),
    dict(id="c18-002", t="atom", src=S + "547–548",
         q="iTraxx Europe nasıl oluşturulur? Hangi alt-yatırım dereceli endeksler en çok işlem görür?",
         a="IIC (International Index Company) dealer likidite anketinden sonra kurar: (1) Avrupa'da kurulmuş, son 6 ayda en yüksek CDS hacimli isimler (aynı ticker altındakiler toplanır, en likiti girer); (2) hacme göre sıralanır, S&P'de BBB− altı ve negatif görünümlüler çıkarılır; (3) <b>125</b> isim (10 otomotiv, 30 tüketici, 20 enerji, 20 sanayi, 20 TMT, 25 finans), eşit ağırlıklı. "
           "En çok işlem: <b>iTraxx Crossover (XO)</b> ve <b>CDX High Yield</b> (daha az isim, çok daha yüksek spread). ABD'de Dow Jones CDX, Avrupa/Asya/Avustralya'da iTraxx.",
         ex="Özel tranş = bespoke tranche; kredi sepetini hedge eden banka genelde bespoke alır/satar."),
    dict(id="c18-003", t="atom", src=S + "548–550 (Şekil 18-1, 18-2)",
         q="ABS ile (cash) CDO arasındaki temel fark nedir? CBO, CLO, CDO-squared?",
         a="<b>ABS</b>: borç havuzu ratinglerine göre alt sınıflara ayrılır, her sınıf ABS'nin farklı bir sınıfının 'arkasına' konur → sınıflar <b>farklı varlıklarla</b> desteklenir (genelde kredi kartı, oto, konut kredisi; mortgage ise MBS). "
           "<b>CDO</b>: tüm tranşlar <b>aynı</b> havuzla desteklenir; tranşları ayıran şey temerrüt riskinin <b>önceliği</b> (subordination): ilk temerrütler ilk tranşa vurur. ABS menkulleri sınıflar, CDO ödeme önceliğini. Tahvil havuzu → <b>CBO</b>, kredi → <b>CLO</b>; havuz başka CDO tranşları ise <b>CDO-squared</b>. Cash (funded) CDO'da yatırımcı 100 öder."),
    dict(id="c18-004", t="atom", src=S + "550 (Şekil 18-3)",
         q="Kredi endeksi neden 'sentetik, fonlanmamış CDO'dur? Cash CDO ile ilişkisi?",
         a="Referans portföy isimlerinin tahvilleri <b>satın alınmaz</b> → unfunded; endekste ve çoğu tranşta başlangıçta nakit akışı yok (sadece en riskli tranş upfront'la). Cash CDO Libor + spread öder, sentetik sadece spread. "
           "İlişki: endeks / fonlu CDO ≈ CDS / nakit tahvil. Standart iTraxx tranşları: Equity 0–3% (upfront + 500 bp), Mezz 3–6%, Senior 6–9%, Super senior 9–12%; tranşlanan şey <b>temerrüt riski</b>."),
    dict(id="c18-005", t="formul", src=S + "550–551 (Şekil 18-4, denklem 1)",
         q="Kredi endeksi kontratı nasıl tanımlanır? Endeks spread'i bileşen CDS'lerin basit ortalamasına neden eşit değildir?",
         a="n referans isim; endekste N koruma satmak her isimde \\(N/n\\) satmaya eşdeğer. Endeks spread'i \\(I_t\\) ayrı kote edilir (vade, kupon, belgeleme standart). "
           "\\[I_t\\le\\frac1n\\sum c^j_t\\]"
           "Genelde eşit değil (tüm CDS'ler ve volatiliteleri aynı değilse): bileşim eşit ağırlıklı ama spread <b>DV01-ağırlıklı</b> — hayatta kalma olasılıkları ve CDS seviyeleriyle ağırlıklandırılır.",
         ex="Endeksler CDS'ten farklı işlem görür: tek isimler 'first short coupon', endeksler accrued; sabit kontrat kuponu; recovery, restructuring, settlement farkları."),
    dict(id="c18-006", t="formul", src=S + "552 (denklem 2–4)",
         q="İki isimli endeks: c₁ = 20 bp, c₂ = 4,500 bp. Basit ortalama ve neden endeks ondan çok sapar?",
         a="\\(\\frac{4500+20}{2}=2260\\) bp. Her CDS'te 50 koruma satarsan: 2. isim neredeyse kesin temerrüde gider; hemen giderse kalan 50 sonraki 5 yıl sadece <b>20 bp</b> kazanır. Endeks 2260'tan işlem görseydi satıcı kalan \\$50'de 2260 almaya devam ederdi → tutarsız. "
           "Spread'ler ne kadar dağınıksa endeks basit ortalamadan o kadar sapar (DV01 ağırlığı). Hisse endekslerinden (S&P, Dow) farklı: orada fark arbitrajla sıfırlanır; kredide fark büyük ve adil değerden saparsa işlem görür."),
    dict(id="c18-007", t="formul", src=S + "552–553 (Şekil 18-5, 18-6, denklem 5)",
         q="Endeksteki bir isim temerrüde düşünce ne olur? n = 3, 1 yıllık örnekte olası durumlar?",
         a="Tek isim CDS gibi: satıcı alıcıya \\(N/n\\) (iTraxx'te \\(N/125\\)) öder, aynı nominal teslim edilebilir tahvil alır. Endeks işlemeye devam eder, nominal düşer:"
           "\\[N-\\frac1nN=\\frac{n-1}{n}N\\]"
           "n = 3, N = 3 (her isme \\$1): yıl sonunda 0, 1, 2 ya da 3 temerrüt; her adımda kayıp \\((1-R)\\) artar. Çok yıllıkta olasılık ağacı hızla büyür.",
         ex="Seri 9 iTraxx Europe 5 yıl: sabit kupon, üç ayda bir settlement (kitapta '1656' olarak geçen değer muhtemelen dizgi hatası)."),
    dict(id="c18-008", t="atom", src=S + "553–555",
         q="Kredi endeks arbitrajı hisse endeks arbitrajından neden zordur? İki ana neden.",
         a="Hisse: endeks futures'ı ile taşıma stratejisi (endeks pahalıysa endeksi sat, hisseleri al-taşı). Kredide endeks vs tek isim CDS'leri: "
           "(1) <b>Restructuring</b>: CDX restructuring'siz işlem görür, IG tek isim CDS'lerin çoğu restructuring'i kredi olayı sayar → tek isimlerden restructuring değeri çıkarılmalı ama ayrı gözlenmez, tahmin edilmeli. "
           "(2) <b>Konveksite</b>: CDS değeri hayatta kalma olasılığına bağlı iskontoyla c'nin doğrusal olmayan fonksiyonu; endeks tek kupon öder ve ortalamanın konveksitesi konvekslerin ortalamasına eşit değil. Adil değer için her ikisi açıkça çıkarılmalı.",
         ex="Ayrıca 125 ismin hepsi likit değil; geniş bid-ask'larla dayanakları işlemek pahalı."),
    dict(id="c18-009", t="atom", src=S + "555",
         q="Standart iTraxx tranşları: attachment noktaları, equity tranşının kotasyonu. Bespoke nedir?",
         a="<b>Equity</b> 0–3% (ilk kayıp, en yüksek risk ve endekse en yüksek delta): <b>upfront</b> (piyasa yapıcı kote eder, yatırımcı tutar) + <b>500 bp running</b> (olaylar arasında geçen süreye bağlı; ör. tüm %3 temerrüt 6 ayda olursa running sadece 6 ay ödenir). "
           "<b>Mezzanine</b> 3–6% (CDX'te 3–7%), <b>senior</b> 6–9%, <b>super senior</b> 9–12%. 0–3% gibi sayılar alt/üst <b>attachment</b> noktaları. Farklı noktalar ya da farklı referans portföy → <b>bespoke</b> (daha az likit). Endeks, tranşların temerrüt olasılığı duyarlılığını hedge etmek için kullanılır."),
    dict(id="c18-010", t="atom", src=S + "555–556",
         q="Tranş değerini belirleyen iki faktör nedir? Temerrüt korelasyonu neden bankalar için kritik ve neden stokastik?",
         a="(1) Ortalama temerrüt olasılığındaki değişim, (2) <b>temerrüt korelasyonu</b>ndaki değişim → korelasyon işlemleri. Bankalar 'beklenen' temerrütler için karşılık ayırır; tek tek temerrütler zarar vermez, müşterilerin <b>aynı anda</b> temerrüdü ölümcül olabilir. "
           "İyi koşullarda (bol likidite) korelasyon düşük, temerrütler <b>idiyosenkratik</b>; stres dönemlerinde ortak makro nedenlerle temerrütler <b>kümelenir</b> → korelasyonun kendisi stokastik süreç. Equity tranş değeri korelasyonla <b>artar</b> (spread düşer); senior/super senior değeri <b>azalır</b> (spread artar) → correlation smile (sonraki bölüm)."),
    dict(id="c18-011", t="formul", src=S + "556–558 (Şekil 18-7, denklem 6–9)",
         q="3 isim (A, B, C), 1 yıl, aynı p: equity, mezzanine ve senior tranşların ödeme yapma olasılıkları nedir? Neden equity çok daha riskli?",
         a="Equity: <b>herhangi</b> ilk temerrüt: \\(P(D=1)+P(D=2)+P(D=3)=1-P(D=0)\\). Mezzanine (ikinci temerrüt; subordination var): \\(P(D=2)+P(D=3)\\). Senior (üçüncü temerrüt, iki isim önce düşmeli): \\(P(D=3)\\). "
           "İlk temerrüde sigorta yazmak tek isme yazmaktan çok riskli. Benzetme: 50 kişilik sınıfta yarın senin nezle olma olasılığın düşük, <b>birinin</b> nezle olması kışın neredeyse kesin.",
         ex="Kitap şekildeki örnekte bu olasılığı %20, tek isim olasılığını %5 veriyor. Bağımsız isimler ve p = %5 ile 1 − 0.95³ ≈ %14.3 çıkar; %20 şekildeki varsayımlara bağlı."),
    dict(id="c18-012", t="diyagram", src=S + "558–560 (Şekil 18-8)", img="c18_corr",
         q="Korelasyon .1'den .9'a çıkarsa (p sabit) temerrüt sayısı dağılımı nasıl değişir? Equity, mezzanine ve super senior satıcıları korelasyonda uzun mu kısa mı?",
         a="Alt attachment = subordination (cushion); üst attachment'ın sağındaki alan = tranşın tüm yatırımı kaybetme olasılığı. Korelasyon artınca dağılım ortadan bastırılır, ağırlık <b>iki uca</b> gider: hiç temerrüt yok ve çok temerrüt olasılıkları artar. "
           "Equity'nin üst noktasının (3%) sağındaki alan küçülür → equity satıcısı <b>uzun korelasyon</b> (spread düşer, MTM kazanç). Super senior'ın cushion'ı incelir → satıcı <b>kısa korelasyon</b>. Mezzanine'de üst noktanın sağı pek değişmez → yaklaşık nötr. ρ → 1: D ya n ya 0 (binom uç).",
         ex="Python (tek faktörlü Gauss kopula, 100 isim, p = %5): P(D ≥ 3) ρ = .1'de ≈ .69, ρ = .9'da ≈ .14; P(D ≥ 12) ≈ .07 → .09."),
    dict(id="c18-013", t="diyagram", src=S + "558", img="c18_tranche",
         q="Bir tranşın kaybını portföy kaybı L ve attachment noktaları (a, d) cinsinden yaz.",
         a="\\[\\text{Tranş kaybı}=\\min(\\max(L-a,0),\\ d-a)\\]"
           "L < a: kayıp yok (cushion); a < L < d: doğrusal artar; L > d: tranş tamamen silinir (yatırım artık yok, daha fazla temerrüt bu tranşı etkilemez). Tranş bir <b>call spread</b>: L üzerine a strike'lı call al, d strike'lı call sat."),
    dict(id="c18-014", t="atom", src=S + "560–561",
         q="Endeks roll'u nedir? Roll'un yarattığı üç teknik etki?",
         a="Her 6 ayda bir (20 Mart, 20 Eylül) yeni <b>seri</b>: temerrüde düşen, sektör değiştiren, birleşen, not düşürülen ya da illikitleşen isimler en likit adayla değiştirilir; eski seri off-the-run olarak işlenmeye devam eder. "
           "(1) Kalitesizler çıkıp iyiler girdiği için yeni seri daha dar başlamalı, ama koruma <b>alıcıları</b> (çoğu tranş hedge eden hedge fonlar) roll öncesi pozisyon kapatıp (koruma satıp) spread'i daraltır, yeni seri başlayınca yeniden alıp genişletir. "
           "(2) <b>Roll down</b>: 6 ayda 5 yıllık endeks 4.5 yıllık olur; eğri pozitif eğimliyse spread kendiliğinden daralır (CPDO gibi ürünler buna dayanır). (3) Endeks ile bileşen CDS'lerin içsel değeri arasındaki <b>baz</b> roll'larda belirgin daraldı."),
    dict(id="c18-015", t="atom", src=S + "561",
         q="Roll yüzünden endeks pozisyonunun temerrüt riski nasıl değişir? 'Jump to default' nedir?",
         a="Her roll'da endeksin kredi kalitesi iyileşir; bir şirket temerrütten önce genelde bozulur ve muhtemelen önceki bir roll'da endeksten çıkarılmıştır. Aynı seride 5 yıl kalan pozisyon aynı isimlerin bozulma/temerrüt riskini taşır; her seferinde yeni seriye geçen pozisyon esas olarak <b>ani</b> temerrüde maruz: AA'dan rating ajansları düşürmeye ve roll gelmeye fırsat bulmadan temerrüt = <b>jump to default</b> (olasılığı çok daha düşük)."),
    dict(id="c18-016", t="atom", src=S + "562–563",
         q="Temerrüt kaybı dağılımı ile kredi (MTM) kaybı dağılımı farkı nedir? Hangisi ne zaman uygun?",
         a="<b>Temerrüt kaybı</b>: n isim, her birine \\$1, temerrütte \\((1-R)\\) kayıp; D'nin dağılımından beklenen kayıp ve \\(L_\\alpha\\) eşiği → banka \\(L_\\alpha\\)'ya kadar sermaye ayırır (vadeye kadar tutulan, MTM'nin önemsiz olduğu portföyler). "
           "<b>Kredi kaybı</b>: alım-satım portföyü/MTM önemliyse kredi kalitesi bozulunca temerrüt olmadan da kayıp (ör. repo ile fonlanan hedge fon). Gerekli: temerrüt olasılıkları ve korelasyonlarına ek olarak her ismin <b>rating geçiş (migration) olasılıkları</b> ve korelasyonları → çok daha zor. Basel II ile ilişkili."),
    dict(id="c18-017", t="formul", src=S + "563–565 (Şekil 18-9, denklem 10–16)",
         q="5 yıllık CDS (temerrüt sadece \\(t_i\\)'lerde, yıllık p): beklenen alımlar, defaultable discount factor, annuity, beklenen ödemeler.",
         a="\\(E[Rec]=[B_1+B_2(1-p)+B_3(1-p)^2+B_4(1-p)^3+B_5(1-p)^4]c\\delta N\\); \\(\\tilde B(t_0,t_i)=B(t_0,t_i)(1-p)^{i-1}\\); \\(A=\\sum\\tilde B\\delta\\) ≈ defaultable DV01 (\\(\\partial E[Rec]/\\partial c=A\\), ama c değişince p de değişir: \\(dE[Rec]/dc=\\)DV01). "
           "\\(E[Pay]=\\sum B(t_0,t_i)(1-p)^{i-1}p(1-R)N\\). 5 yıllık CDS = bir spot + dört forward başlangıçlı 1 yıllık CDS (birlikte işlem görür) →"
           "\\[p=\\frac{c}{1-R}\\]"
           "(p 5 yıllık spread'e bağlı; 3 yıllıkla farklı, swap oranları gibi.)"),
    dict(id="c18-018", t="formul", src=S + "565–566 (denklem 17–20)",
         q="2 isimli, 2 yıllık endeks ve tranş değerlemesi: CDS'ten iki fark nedir?",
         a="(1) Düğüm sayısı artar: t1'de 3 durum (0/1/2 temerrüt), t2'de 5. (2) CDS'te temerrütte primler durur; endekste <b>devam eder</b>, nominal \\(\\frac knN\\) azalır (t1'de bir temerrüt → t2 spread'i \\(\\frac12N\\) üzerinden). "
           "\\[E[Rec]=\\{B(t_0,t_1)+B(t_0,t_2)[(1-p)^2+\\tfrac12\\cdot2p(1-p)]\\}c\\delta N\\]"
           "Endeks için de defaultable iskonto faktörleri tanımlanır (CDS'tekinden karmaşık). İlk temerrüt tranşı: primler ilk temerrüde kadar, ödeme ilk temerrütte. 125 isimde hesaplama yükü çok ağır.",
         ex="Kitabın (19) ve (20)'sinde dizgi karışıklıkları var (B(t0,t−1), (1−(1−p)⁴)); mantık: her tarihte o noktaya temerrütsüz ulaşma olasılığıyla ağırlıklandırılmış iskonto."),
    dict(id="c18-019", t="atom", src=S + "566–567",
         q="ABX.HE endeksi nedir? Kimin işine yarar?",
         a="20 <b>konut</b> MBS ihraççısının yükümlülüklerinden; 5 alt endeks (her ihraççıdan bir menkul), AAA'dan BBB−'ye ratingler. Roll 19 Ocak ve 19 Temmuz; her seri yeni mortgage kredileriyle → iTraxx/CDX'ten farklı olarak <b>vintage</b>'lar var. "
           "Yatırımcı roll'da belirlenen sabit kuponu alır (öder), faiz/anapara açığında değişken ödeme yapar (alır). Mortgage borç maruziyetini hedge eden (ör. kısa mortgage borcu) ABX alır. 2006–2007'de başladı; fiyat bazlı kote edilir."),
    dict(id="c18-020", t="atom", src=S + "567–568",
         q="LCDS ve LCDX nedir? CDS'ten temel farkı (cancellability) ve kotasyon?",
         a="LCDS: teslim edilen borç tahvil değil, ABD'de sendikasyonla verilmiş <b>teminatlı</b> kredi (unfunded). LCDX: 100 eşit ağırlıklı LCDS; ikincil leveraged loan piyasası; sabit kupon (üç ayda bir), <b>temiz fiyat</b> bazlı (fiyat düşerse spread yükselir). Kredi olayında satıcı N öder, krediyi alır (müzayedeyle nakit settle de mümkün). "
           "<b>İptal edilebilir</b>: ihraççı krediyi geri öder ve yeni borç almazsa teslim edilecek yükümlülük kalmaz → 30 iş günü içinde yeni kredi yoksa dealer oyuyla endeksten çıkar; vade belirsiz → PV erken geri ödeme olasılığını hesaba katmalı (riskli DV01 gibi). iTraxx/CDX spread, LCDX/ABX fiyatla kote edilir (equity tranşı upfront + sabit 500 bp running).",
         ex="Upgrade alan ihraççı eski borcu ödeyip daha ucuz yeni borç alabilir. LevX: Avrupa leveraged loan endeksi."),
    dict(id="c18-021", t="atom", src=S + "568–569",
         q="2007–2008 krizi bu piyasaları nasıl etkiledi? Endekslerin kısa tarihçesi?",
         a="Kriz fonlu CDO piyasasını durma noktasına getirdi; endeksler ve tranşlar yapısal değişiklik olmadan işlenmeye devam etti, ABX, LCDX ve LevX'e ilgi arttı. "
           "Tarihçe: 2003'te JP Morgan ve Morgan Stanley <b>Trac-X</b>; birkaç ay sonra Deutsche Börse + 7 banka <b>iBoxx</b>. Rekabet piyasayı böldü; iBoxx baskın çıktı; birleşme → Avrupa/Asya'da <b>Dow Jones iTraxx</b> (International Index Co), Kuzey Amerika'da <b>Dow Jones CDX</b> (CDS IndexCo)."),
    dict(id="c18-022", t="zorlayici", src=S + "547–568",
         q="Bölüm 18'i tek cümleye ve tek ilişkiye indir.",
         a="İlişki: tranş kaybı = \\(\\min(\\max(L-a,0),d-a)\\); fiyatı L'nin dağılımına, o da ortalama p ve korelasyon ρ'ya bağlı. "
           "Cümle: <b>Endeks = DV01-ağırlıklı fonlanmamış CDO; tranşlar aynı kayıp dağılımının farklı dilimleri; korelasyon artınca olasılık kütlesi uçlara kaçar → equity satıcısı uzun, senior satıcısı kısa korelasyon; roll, restructuring ve konveksite endeks arbitrajını karmaşıklaştırır.</b>"),
    dict(id="c18-023", t="varyasyon", src=S + "557–558",
         q="Varyasyon: 3 bağımsız isim, p = %10. Equity (ilk temerrüt), mezzanine (ikinci) ve senior (üçüncü) tranşlarının ödeme olasılıkları? Korelasyon 1 olsaydı?",
         a="Bağımsız: \\(1-0.9^3=\\)<b>%27.1</b>; \\(P(D\\ge2)=3(.01)(.9)+.001=\\)<b>%2.8</b>; \\(P(D=3)=\\)<b>%0.1</b>. ρ = 1: üçü birlikte → hepsi <b>%10</b>. Equity'nin riski düşer (%27 → %10), senior'ınki artar (%0.1 → %10): korelasyon riski tranşlar arasında yeniden dağıtır."),
    dict(id="c18-024", t="uygulama", src=S + "550–561",
         q="Haftalık uygulama: iTraxx Europe Main ve Crossover'ın güncel serisini, kuponunu ve spread'ini Markit/haber kaynaklarından bul. Son roll'da kaç isim değişti? Crossover'da Türk şirketi var mı? Endeks spread'ini bileşenlerin basit ortalamasıyla karşılaştırmak için hangi veriye ihtiyacın olur?",
         a="Açık uçlu. Kontrol: roll tarihleri (Mart/Eylül 20), seri numarası, sabit kupon (Main genelde 100 bp, Crossover 500 bp kuponla işlem görür — güncel belgeden doğrula), upfront ↔ spread dönüşümü riskli annuity ile."),
]
