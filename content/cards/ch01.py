CHAPTER = {"no": 1, "title": "Giriş: sıfır enstrüman, sentetikler, volatilite", "pages": "1–21"}

T3 = [(0, "$t_0$"), (1, "$t_1$"), (2, "$t_2$")]

DIAGRAMS = {
    "c01_zero": {"title": "Forward Libor kredisi (finansın 'sıfır'ı)", "dates": T3, "flows": [
        (1, +0.7, "+100"),
        (2, -0.95, r"$-100(1+L_{t_1}\delta)$", True)],
        "note": "kesikli = t0'da bilinmiyor"},
    "c01_bond": {"title": "Risksiz par tahvili forward almak", "dates": T3, "flows": [
        (1, -0.7, "−100"),
        (2, +0.95, r"$+100(1+r_{t_0}\delta)$")]},
    "c01_bond_irs": ("eq", [
        {"title": "Tahvil (forward, par)", "dates": T3, "flows": [
            (1, -0.7, "−100"), (2, +0.95, r"$+100(1+r_{t_0}\delta)$")]},
        {"title": "Forward Libor kredisi ('sıfır')", "dates": T3, "flows": [
            (1, +0.7, "+100"), (2, -0.95, r"$-100(1+L_{t_1}\delta)$", True)]},
        {"title": "Faiz swapı: sabit al, değişken öde", "dates": T3, "flows": [
            (2, +0.55, r"$+r_{t_0}\delta 100$"), (2, -0.55, r"$-L_{t_1}\delta 100$", True, 0.18)]},
    ], ["+", "="]),
    "c01_equity": ("eq", [
        {"title": "Hisseyi forward almak", "dates": T3, "flows": [
            (1, -0.7, "−100"), (2, +0.95, r"$+100+\Delta S_{t_2}$", True)]},
        {"title": "Forward Libor kredisi", "dates": T3, "flows": [
            (1, +0.7, "+100"), (2, -0.95, r"$-100(1+L_{t_1}\delta)$", True)]},
        {"title": "Hisse (equity) swapı", "dates": T3, "flows": [
            (2, +0.55, r"kazanç $\Delta S>0$ ise al", True),
            (2, -0.55, r"$-L_{t_1}\delta 100$ (+ zarar varsa öde)", True, 0.18)]},
    ], ["+", "="]),
    "c01_cds": ("eq", [
        {"title": "Temerrüt riskli par tahvil (geri kazanım = 0)", "dates": T3, "flows": [
            (1, -0.7, "−100"), (2, +0.95, r"$+100(1+c_{t_0}\delta)$ temerrüt yoksa")],
            "note": "temerrütte t2'de 0"},
        {"title": "+ Forward Libor kredisi  + faiz swapı (sabit s öde, L al)", "dates": T3, "flows": [
            (1, +0.7, "+100"), (2, -0.6, r"$-100-s_{t_0}\delta 100$")],
            "note": "L ayakları birbirini götürür"},
        {"title": "CDS satıcısı (koruma satan)", "dates": T3, "flows": [
            (2, +0.55, r"$+(c_{t_0}-s_{t_0})\delta 100$ prim"),
            (2, -0.95, "−100 sadece temerrütte", True, 0.18)]},
    ], ["+", "="]),
    "c01_synth_usd": ("eq", [
        {"title": "(a) Yurtiçinde yen borçlan", "dates": [(0, "$t_0$"), (1, r"$t_0+\delta$")], "flows": [
            (0, +0.7, "+yen"), (1, -0.9, r"$-$yen$(1+L^Y_{t_0}\delta)$")]},
        {"title": "(b) Yen'i spot sat, dolar al", "dates": [(0, "$t_0$"), (1, r"$t_0+\delta$")], "flows": [
            (0, -0.7, "−yen"), (0, +0.7, "+USD 100", False, 0.18)]},
        {"title": "(c) Forward: yen al, dolar öde", "dates": [(0, "$t_0$"), (1, r"$t_0+\delta$")], "flows": [
            (1, +0.9, "+yen (borcu kapatır)"), (1, -0.9, r"$-$USD $100(1+L_{t_0}\delta)$", False, 0.18)]},
        {"title": "(d) Toplam = sentetik USD kredisi", "dates": [(0, "$t_0$"), (1, r"$t_0+\delta$")], "flows": [
            (0, +0.7, "+USD 100"), (1, -0.9, r"$-$USD $100(1+L_{t_0}\delta)$")]},
    ], ["+", "+", "="]),
}

S = "s. "
CARDS = [
    # ---------- 1.1 the unique instrument ----------
    dict(id="c01-001", t="atom", src=S + "1",
         q="Neftci'ye göre finansta cebirdeki <b>sıfır</b> sayısının karşılığı olan enstrüman hangisi?",
         a="<b>Forward Libor kredisi:</b> t<sub>0</sub>'da anlaşılır; t<sub>1</sub>'de 100 borç alınır, "
           "faiz o gün belirlenen \\(L_{t_1}\\) ile; t<sub>2</sub>'de anapara + faiz ödenir. "
           "Temerrüt riski yok varsayılır."),
    dict(id="c01-002", t="diyagram", src=S + "1–2 (Şekil 1-1)", img="c01_zero",
         q="Boş kâğıda çiz: t<sub>0</sub>'da yapılan, t<sub>1</sub>'de başlayıp t<sub>2</sub>'de biten forward Libor kredisinin nakit akışları."),
    dict(id="c01-003", t="formul", src=S + "2 (denklem 1–3)",
         q="Forward Libor kredisinin t<sub>1</sub> değerini yaz ve neden \\(L_{t_1}\\)'i bilmeye gerek olmadığını göster.",
         a="\\[PV_{t_1}=\\frac{L_{t_1}\\delta 100}{1+L_{t_1}\\delta}+\\frac{100}{1+L_{t_1}\\delta}=\\frac{(1+L_{t_1}\\delta)100}{1+L_{t_1}\\delta}=100\\]"
           "Bilinmeyen terim pay ve paydada sadeleşir. t<sub>1</sub>'de alınan 100 ile ödenecek akışların değeri (100) eşit → net değer 0.",
         ex="İskonto için en doğru oran \\(L_{t_1}\\)'in kendisi; forward oranı yerine koymaya gerek kalmıyor."),
    dict(id="c01-004", t="atom", src=S + "2",
         q="Forward Libor kredisinin değeri \\(t\\in[t_0,t_1]\\) aralığında neden faiz beklentileri ne olursa olsun <b>hep sıfır</b>dır? Bunun risk açısından anlamı ne?",
         a="Çünkü t<sub>1</sub>'deki değeri her durumda 100'e eşit ve t<sub>1</sub>'de alınan 100 ile birebir dengeleniyor. "
           "Fiyat oynaklığı özdeş olarak sıfır → herhangi bir pozisyona eklenip çıkarıldığında o pozisyonun piyasa riskini değiştirmez."),
    dict(id="c01-005", t="atom", src=S + "1 (dipnot 1)",
         q="\\(\\delta\\) neyi ölçer? 30/360 varsayımıyla 3 aylık kredide değeri kaç?",
         a="Faiz döneminin yıl cinsinden payı. Yıl 360, ay 30 gün → 3 ay: \\(\\delta=90/360=1/4\\)."),
    # ---------- bond -> IRS ----------
    dict(id="c01-006", t="formul", src=S + "3 (denklem 4)",
         q="Kuponu \\(r_{t_0}\\), vadesi t<sub>2</sub> olan par tahvil için fiyat eşitliğini yaz.",
         a="\\[100=\\frac{r_{t_0}\\delta 100}{1+r_{t_0}\\delta}+\\frac{100}{1+r_{t_0}\\delta}\\]"
           "Alıcı t<sub>0</sub>'da bu akışlar için 100 öder; par tahvil olduğu için eşitlik sağlanır."),
    dict(id="c01-007", t="atom", src=S + "3",
         q="Neftci'ye göre bir tahvili nakit (outright) almanın <b>dört</b> sakıncası nedir?",
         a="<ol><li><b>Fonlama / nakit yönetimi:</b> nakit gerekir; açığa satışta da gelen nakit yönetilmeli.</li>"
           "<li><b>Nama yazılı menkul:</b> alıcı anonim kalmak isteyebilir.</li>"
           "<li><b>Bilanço:</b> aktif ve pasif büyür → düzenleyici etkiler (ör. ek sermaye).</li>"
           "<li><b>Kredi riski:</b> fonlama bir kredidir, karşı taraf temerrüt primi ister.</li></ol>",
         ex="Hazine kâğıdı teminat bırakılırsa kredi riski kısmı büyük ölçüde ortadan kalkar (dipnot 4)."),
    dict(id="c01-008", t="denklem", src=S + "3–4 (Şekil 1-3)", img="c01_bond_irs",
         q="Kontrat denklemi: forward par tahvil + forward Libor kredisi = ?",
         a="<b>Faiz swapı (IRS):</b> sabit \\(r_{t_0}\\) alınır, değişken \\(L_{t_1}\\) ödenir. "
           "t<sub>1</sub>'deki ±100'ler ve t<sub>2</sub>'deki anaparalar birbirini götürür; sadece faiz farkı kalır."),
    dict(id="c01-009", t="kullanim", src=S + "3–4",
         q="Tahvil yerine (sabit alan) faiz swapı kullanmak hangi sakıncaları ortadan kaldırır, ne aynı kalır?",
         a="Peşin nakit yok, nama yazılı menkul alınmıyor, bilanço etkilenmiyor. "
           "Ama piyasa riski <b>birebir aynı</b>, çünkü eklenen şey 'sıfır'."),
    # ---------- equity swap ----------
    dict(id="c01-010", t="denklem", src=S + "4–6 (Şekil 1-4)", img="c01_equity",
         q="Kontrat denklemi: hisseyi forward almak + forward Libor kredisi = ?",
         a="<b>Hisse (equity) swapı:</b> hisse kazancını al; Libor + (varsa) hisse zararını öde. Piyasa riski hisseyle aynı. "
           "\\(S_t\\) bir emtia fiyatıysa aynı mantık <b>emtia swapını</b> verir."),
    dict(id="c01-011", t="atom", src=S + "5",
         q="Hisseyi nakit almanın tahvildeki sakıncalara ek olarak getirdiği iki engel nedir?",
         a="(1) Alıcının o hisseye sahip olması yasak olabilir (ör. Şanghay'da işlem gören Çin A hisselerini sadece özel yabancı kurumlar alabilir). "
           "(2) Yüksek kaldıraçlı hisse alımını kısıtlayan düzenlemeler var. "
           "Nama yazılı işlem ve vergi etkisi de cabası."),
    dict(id="c01-012", t="atom", src=S + "6 (dipnot 7)",
         q="Emtia swapı türetiminin hisse swapıyla birebir aynı olması için emtia hangi varsayımları sağlamalı?",
         a="Başka getirisi, depolama maliyeti ve <b>convenience yield</b>'i olmamalı (temettüsüz hisseye denk). "
           "Aksi halde swap yapısı biraz değişir (Bölüm 3)."),
    # ---------- CDS ----------
    dict(id="c01-013", t="denklem", src=S + "6–7 (Şekil 1-5, 1-6)", img="c01_cds",
         q="Kontrat denklemi: temerrüt riskli par tahvil + forward Libor kredisi + (sabit öde/Libor al) faiz swapı = ?",
         a="<b>Kredi temerrüt swapı (CDS), koruma satan taraf:</b> dönemsel bilinen prim \\(c_{t_0}-s_{t_0}\\) alınır; "
           "temerrütte 100 ödenir. Swap, bilinmeyen \\(L_{t_i}\\)'leri bilinen \\(s_{t_0}\\) ile değiştirir."),
    dict(id="c01-014", t="formul", src=S + "7 (denklem 7–8)",
         q="Basitleştirilmiş çerçevede CDS spread'i neye eşit ve neden pozitif?",
         a="\\[cds_{t_0}=c_{t_0}-s_{t_0}\\]"
           "Riskli tahvilin kuponu \\(c_{t_0}\\) bir temerrüt risk primi içerir (\\(r_{t_0}<c_{t_0}\\)); risksiz tarafta bu prim yok.",
         ex="Gerçekte CDS ile \\(c-s\\) farkı arasındaki ilişki daha karmaşık (dipnot 9)."),
    dict(id="c01-015", t="atom", src=S + "7",
         q="Temerrüt riskli tahvili nakit almanın, risksiz tahvildekilere ek iki sakıncası nedir?",
         a="(1) <b>Likidite:</b> pek çok kurumsal tahvil ikincil piyasada hiç işlem görmez. "
           "(2) <b>Sermaye yükü:</b> bilançoda taşınırsa düzenleyici ek sermaye ister."),
    dict(id="c01-016", t="atom", src=S + "8",
         q="Bölüm 1.4'ün ilk sonucu: nakit işlem yerine swap kullanmanın avantajları neler? Ters mühendislik nasıl yapılır?",
         a="Swaplar daha verimli, ucuz ve likittir; düzenleyici ve vergisel etkileri daha iyidir; alınıp satılabilirler. "
           "<b>Ters yönde:</b> swap + Libor mevduatı → tahvil / hisse / emtia geri elde edilir."),
    # ---------- 2. money market problem ----------
    dict(id="c01-017", t="atom", src=S + "8–9",
         q="Japon banka problemi: banka neden Euromarket'te 3 aylık USD kredisi bulamıyor?",
         a="Karşı taraflar yeterli <b>kredi limiti</b> (credit line) açmıyor; USD fon vermek istemiyorlar."),
    dict(id="c01-018", t="denklem", src=S + "9–10 (Şekil 1-8)", img="c01_synth_usd",
         q="Japon banka USD kredisini <b>sentetik</b> olarak hangi üç işlemle kurar? Toplam neden USD kredisi verir?",
         a="(a) Yurtiçinde yen borçlan → (b) yenleri spot satıp USD 100 al → (c) yen borcu + faizi kadar yeni forward'dan al (USD öde). "
           "Dikey topladığında t<sub>0</sub>'daki yenler eşit ve zıt; vadedeki yenler de forward tutarı öyle seçildiği için sıfırlanır. "
           "Geriye +USD 100 ve −USD 100(1+Lδ) kalır."),
    dict(id="c01-019", t="atom", src=S + "9–10",
         q="Sentetik USD kredisinde Euromarket bankasının kredi riski gerçek krediye göre nasıl farklıdır?",
         a="Gerçek kredide 100 USD anapara riski var (sermaye ayrılmalı). Sentetikte risk sadece forward'daki "
           "<b>karşı taraf riski</b>; anapara yok ve sınırlı. Japon banka batarsa yük yurtiçi bankacılık sistemine düşer."),
    dict(id="c01-020", t="atom", src=S + "10–11",
         q="Gerçek USD kredisi ile sentetik arasındaki diğer dört fark/sonuç nedir (kredi riski dışında)?",
         a="<ol><li><b>Onshore/offshore:</b> Eurodollar kredisi offshore; yen kredisi yurtiçi denetimde ve sıkıntıda merkez bankası desteği olabilir.</li>"
           "<li><b>Fiyatlama:</b> akışlar aynıysa değerler de aynı olmalı (kredi riski hariç); fark varsa pahalı satılıp ucuz alınır → sentetik fiyatlamada kullanılır.</li>"
           "<li><b>Hedge:</b> ikisi birbirinin hedge'i olabilir.</li>"
           "<li><b>Hukuk:</b> farklı piyasalar ve kontratlar → hukuki/düzenleyici farklar büyük olabilir.</li></ol>"),
    # ---------- 3. taxation ----------
    dict(id="c01-021", t="atom", src=S + "11–12",
         q="Wash-sale nedir? Zarardaki Z varlığını satıp ertesi gün geri almak neden işe yaramaz?",
         a="Vergi otoritesi, sırf yıl içi kazancı 'yıkamak' için yapılan sat-geri al işlemine <b>wash-sale</b> der ve zarar indirimini kabul etmez. "
           "Bu ve <b>straddle</b> kuralları vergiyi ertesi yıla erteleme stratejilerini engeller."),
    dict(id="c01-022", t="denklem", src=S + "12–13 (Şekil 1-10)",
         q="Kontrat denklemi (opsiyonlarla): kısa ATM call + uzun ATM put (aynı strike, aynı vade) = ?",
         a="<b>Sentetik kısa hisse (Z) pozisyonu.</b> İkinci kez alınan Z ile toplanınca piyasa riski sıfırlanır."),
    dict(id="c01-023", t="atom", src=S + "12–13",
         q="Vergi örneği: Z 100'den alınmış, şimdi 50. Z'yi normal yoldan satmadan $50 zarar nasıl realize edilir? Zamanlama neden önemli?",
         a="26 Kasım'da 50'den ikinci bir Z al; strike 50, vadesi 30 Aralık olan call sat + put al. Z yükselirse call kullanılır → maliyeti 100 olan ilk Z 50'ye teslim edilir. "
           "Düşerse put kullanılır → ilk Z 50'ye satılır. Her iki durumda 50 zarar realize olur, ikinci Z portföyde kalır. "
           "ABD'de aynı/benzer varlık 31 gün içinde alınıp satılırsa wash-sale kuralları devreye girer; iki işlem arasında 31 günden fazla var.",
         ex="Vade tarihi esnek olduğu için OTC opsiyonlar bu zamanlamaya daha kolay uyar (dipnot 13). Örnek vergi tavsiyesi değil, sadece mühendislik."),
    dict(id="c01-024", t="atom", src=S + "13–14",
         q="Vergi stratejisinin üç sonucu nedir?",
         a="(1) Risksiz ve komisyonlar dışında maliyetsiz; piyasa riski yok ama karşı taraf/operasyonel risk olabilir. "
           "(2) Çözüm yine bir <b>sentetik</b> kurmaktan geçti. (3) Hukuki ve düzenleyici çerçeve stratejiyi belirliyor."),
    # ---------- 4. caveats ----------
    dict(id="c01-025", t="atom", src=S + "14–15",
         q="Neftci'nin kitap boyunca hatırlanmasını istediği dört 'oyun kuralı' nedir?",
         a="<ol><li>Bakış açısı <b>üreticinin</b> (trader/broker/dealer); yatırımcı, fon, sigorta, devlet her zaman <b>müşteri</b>, karşı tarafta.</li>"
           "<li>Her enstrümanın <b>iki fiyatı</b> var (alış/satış); tek fiyat yasası market maker için geçerli değil.</li>"
           "<li>Piyasa katılımcısının <b>parası yoktur</b>: her alımı fonlamalı, her satışın nakdini plase etmeli → başlangıç değeri sıfır enstrümanlar tercih edilir (daha likit de olurlar).</li>"
           "<li><b>Düzenleyici, meslek kuruluşu ve hukuk</b> yatırımcıya göre çok daha önemli; birçok strateji sırf bunlar için kurulur.</li></ol>"),
    dict(id="c01-026", t="atom", src=S + "15",
         q="Piyasa profesyoneli neden başlangıç değeri sıfır olan enstrümanlarla çalışmayı tercih eder?",
         a="Çünkü elinde para yoktur; sıfır değerli enstrüman <b>fonlama gerektirmez</b>, daha pratiktir ve genelde daha <b>likittir</b> "
           "(alış-satış farkı ve komisyon hariç)."),
    # ---------- 5. trading volatility ----------
    dict(id="c01-027", t="atom", src=S + "15–16",
         q="Volatilite işlemi için aynı riske bağlı hangi iki enstrüman aynı anda gerekir?",
         a="Biri <b>doğrusal</b> (ör. forward, sabit eğimli payoff), diğeri <b>dışbükey</b> (convex) \\(C(F_t)\\): türevlenebilir, düzgün ve vadeye yaklaştıkça "
           "parçalı doğruya dönüşen (opsiyon fiyat eğrisi gibi)."),
    dict(id="c01-028", t="atom", src=S + "17–18",
         q="Volatiliteyi paraya çevirme algoritmasını adım adım anlat.",
         a="1) t<sub>0</sub>'da 1 birim \\(C(F)\\) al (nakit gerekir, \\(C>0\\)). "
           "2) Teğet eğimi \\(D_0\\) kadar forward sat (nakit gerekmez). "
           "3) F değiştikçe eğimi yeniden hesapla: eğim arttıysa \\(D_i-D_{i-1}\\) kadar daha sat, azaldıysa o kadar geri al. "
           "4) Bu yeniden dengelemeyi F salındıkça sürdür."),
    dict(id="c01-029", t="formul", src=S + "18 (denklem 15)",
         q="F, \\(F^0\\to F^1\\to F^0\\) salındığında (\\(F^0<F^1\\)) tek salınımın kazancı nedir ve neden pozitif?",
         a="\\[\\text{kazanç}=(D_1-D_0)(F^1-F^0)\\]"
           "\\(F^1\\)'de ek \\(D_1-D_0\\) birim satılır, \\(F^0\\)'da geri alınır. Dışbükeylik yüzünden \\(D_0<D_1\\) ve \\(F^0<F^1\\) → çarpım pozitif."),
    dict(id="c01-030", t="atom", src=S + "18",
         q="Delta-hedge'li dışbükey pozisyonun kazancı neye bağlıdır? Fiyatın yönü önemli mi?",
         a="Salınımlar ve eğim değişimleri büyüdükçe kazanç büyür; kazanç <b>gerçekleşen volatiliteyle orantılı</b>. "
           "Fiyat yukarı da gitse aşağı da gitse kazanılır. Bu kazançlar paketlenip satılabilir → opsiyonlar ve volatilite swapları."),
    dict(id="c01-031", t="atom", src=S + "1–18",
         q="Bölüm 1 hangi <b>üç</b> temel finans mühendisliği yöntemini tanıtır?",
         a="(1) <b>Swap mühendisliği:</b> bir pozisyona 'sıfır'ı (forward Libor kredisi) ekleyip swap'a çevirmek. "
           "(2) <b>Sentetik / replikasyon:</b> aynı nakit akışlarını farklı enstrümanlarla kurmak (sentetik USD kredisi, sentetik short). "
           "(3) <b>Volatilite işlemi:</b> dışbükey enstrümana karşı doğrusal enstrümanla işlem yapıp salınımları paraya çevirmek."),
    # ---------- Nielsen forcing + variations ----------
    dict(id="c01-032", t="zorlayici", src=S + "1–8",
         q="Bölüm 1.1'i tek cümleye indir: bir tahvili, hisseyi, emtiayı ya da riskli tahvili swap'a nasıl çevirirsin?",
         a="Pozisyona değeri hep sıfır olan forward Libor kredisini ekle; piyasa riski aynı kalır, anaparalar sıfırlanır ve geriye "
           "'varlığın getirisini al, Libor öde' akışı kalır (gerekirse Libor'u faiz swapıyla sabite çevir → CDS)."),
    dict(id="c01-033", t="varyasyon", src=S + "3–8",
         q="Varyasyon: Tahvili forward <b>açığa satıp</b> forward Libor <b>mevduatı</b> eklersen ne elde edersin?",
         a="Sabit öde, Libor al faiz swapı (payer swap). Kitap da swapların satılabileceğini ve swap + Libor mevduatıyla "
           "alttaki varlığın geri elde edilebileceğini söylüyor."),
    dict(id="c01-034", t="varyasyon", src=S + "9–10",
         q="Varyasyon: Bir Türk bankası USD bulamıyor ama TL'de rahatça borçlanabiliyor. Japon banka çözümünü TL için kur.",
         a="TL borçlan → TL'yi spot satıp USD al → vadedeki TL borcu + faizi kadar TL'yi forward'dan al (USD öde). "
           "Toplam = sentetik USD kredisi. Karşı tarafın riski yalnızca forward'daki karşı taraf riski.",
         ex="Bu, kitabın mantığının TL'ye uyarlanmasıdır; piyasa detayları (vade, kotasyon, likidite) ayrıca kontrol edilmeli."),
    dict(id="c01-035", t="uygulama", src=S + "20–21 (Vaka)",
         q="Haftalık uygulama: Japon bankalar 1998 vakası. Batılı bankalar spot-forward işlemlerden kalan yenleri neden zararına (negatif faizle) tutmaya razıydı?",
         a="Yeni nostro hesapta tutmak düzenleyici sermaye gerektiriyordu ve Japon bankalara kredi limitleri dolmuştu; bu yüzden yenleri ne pahasına olursa olsun elden çıkardılar. "
           "Talep çok yüksek olduğu için spot-forward işleminden 7–10 baz puan kazanıyorlardı; bu, negatif getirili kâğıt tutmanın zararını fazlasıyla karşılıyordu.",
         ex="Alıştırma: Bu dengeyi bir formülle göster (vaka sorusu 5). İpucu: forward puanları = faiz farkı."),
    dict(id="c01-036", t="uygulama", src=S + "15–18",
         q="Haftalık uygulama: VİOP'ta işlem gören bir opsiyon (dışbükey) ve vadeli (doğrusal) ile Neftci'nin volatilite algoritmasını kağıt üstünde 3 salınımla simüle et. Kazancı \\((D_1-D_0)(F^1-F^0)\\) ile kontrol et.",
         a="Açık uçlu. Kontrol: her salınımda yüksek fiyatta eğim farkı kadar sat, düşük fiyatta geri al; kazanç pozitif ve salınım büyüklüğüyle artmalı. "
           "Opsiyon primindeki zaman değeri kaybı (theta) bu kazanca karşı ödenen bedeldir (Bölüm 8)."),
]
