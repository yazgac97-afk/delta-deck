CHAPTER = {"no": 6, "title": "Repo piyasası stratejileri", "pages": "157–176"}

T4 = [(0, "$t_0$"), (1, "$t_1$"), (2, "$t_2$"), (3, "$t_3$")]

DIAGRAMS = {
    "c06_repo": ("eq", [
        {"title": "Repo (dealer gözünden): menkul ver, nakit al", "dates": [(0, "bugün"), (1, "vade")], "flows": [
            (0, +0.7, "+nakit"), (0, -0.5, "−menkul (teminat)", False, 0.18), (1, -0.9, "−nakit − repo faizi"), (1, +0.5, "+menkul geri", False, 0.18)]},
        {"title": "Reverse repo: nakit ver, menkul ödünç al", "dates": [(0, "bugün"), (1, "vade")], "flows": [
            (0, -0.7, "−nakit"), (0, +0.5, "+menkul", False, 0.18), (1, +0.9, "+nakit + repo faizi"), (1, -0.5, "−menkul iade", False, 0.18)]},
    ], ["vs"]),
    "c06_sgd": ("eq", [
        {"title": "SGD devlet tahvili al (%3.58)", "dates": T4, "flows": [
            (0, -0.8, "−100"), (1, +0.35, "+3.58%"), (2, +0.35, "+3.58%"), (3, +0.8, "+100+3.58%")]},
        {"title": "Swap: %3.715 öde, Sibor al", "dates": T4, "flows": [
            (1, +0.35, "+2.31%"), (1, -0.35, "−3.715%", False, 0.18), (2, +0.35, "Sibor", True), (2, -0.35, "−3.715%", False, 0.18),
            (3, +0.35, "Sibor", True), (3, -0.35, "−3.715%", False, 0.18)]},
        {"title": "Tahvili repoya ver (R0 = %2.05, sonra yenile)", "dates": T4, "flows": [
            (0, +0.8, "+100"), (1, -0.35, "−2.05%"), (2, -0.35, r"$-R_{t_1}$", True), (3, -0.8, r"$-100-R_{t_2}$", True)]},
        {"title": "Net: Sibor − repo − 13.5 bp (ilk yıl +12.5 bp)", "dates": T4, "flows": [
            (1, +0.35, "+12.5 bp"), (2, +0.35, r"$S_{t_1}-R_{t_1}-13.5$", True), (3, +0.35, r"$S_{t_2}-R_{t_2}-13.5$", True)]},
    ], ["+", "+", "="]),
    "c06_synth_fwd": ("eq", [
        {"title": "t'de T+U−t vadeli tahvil al", "dates": [(0, "t"), (1, "T"), (2, "T+U")], "flows": [
            (0, -0.7, "−fiyat"), (2, +0.9, "tahvil akışları")]},
        {"title": "Tahvili T'ye kadar repoya ver", "dates": [(0, "t"), (1, "T"), (2, "T+U")], "flows": [
            (0, +0.7, "+nakit"), (1, -0.9, "−nakit(1+Rδ)")]},
        {"title": "U yıllık tahvilin T'de forward alımı", "dates": [(0, "t"), (1, "T"), (2, "T+U")], "flows": [
            (1, -0.9, r"$-F_t$"), (2, +0.9, "tahvil akışları")]},
    ], ["+", "="]),
}

S = "s. "
CARDS = [
    dict(id="c06-001", t="atom", src=S + "157",
         q="Repo swaplardan hangi iki temel noktada ayrılır? Swapın işe yaramadığı, repo'nun yaradığı durum nedir?",
         a="Swapta nakit kullanımı minimum ve dayanak varlığın <b>mülkiyeti değişmez</b>. Repoda hem nakit hem (geçici) <b>mülkiyet</b> el değiştirir. "
           "Nakde ya da bir menkulün sahipliğine gerçekten ihtiyaç var ama mülkiyeti kalıcı vermek/almak istemiyorsan swap yardım etmez, repo eder: "
           "'gerçekten almadan almak, gerçekten satmadan satmak'."),
    dict(id="c06-002", t="atom", src=S + "158",
         q="Repo ve reverse repo'yu tanımla.",
         a="<b>Repo:</b> repo dealer'ı bir menkulü karşı tarafa satar ve <b>aynı anda</b> önceden belirlenmiş fiyattan ve tarihte geri almayı taahhüt eder; satış ve geri alım aynı fişte. Dealer önce menkulü verir, nakit alır. "
           "<b>Reverse repo:</b> tersi; dealer önce menkulü alır, aynı anda ileri tarihte geri satar."),
    dict(id="c06-003", t="atom", src=S + "158",
         q="Bir tahvili kısa vadeli fonlamayla almak isteyen yatırımcı için repo neden bankadan kredi almaktan ucuz? İşlem sırası nasıl değişir?",
         a="Banka kredisi <b>teminatsız</b> → yüksek faiz. Repoda arkada teminat var → düşük faiz ve düşük işlem maliyeti, işlemler tek fişte. "
           "Klasik: fon bul → öde → menkulü al. Repoyla: <b>tahvili al → hemen repoya ver → fonu sağla → tahvili öde</b>."),
    dict(id="c06-004", t="atom", src=S + "158",
         q="Repo piyasasıyla açığa satış nasıl yapılır? Pratikte ne kazanılır?",
         a="Nakit ver, tahvili ödünç al (sat) → vadede tahvili iade et, nakit + faizi geri al. Tahvil ödünç alındığı sürece <b>repo faizi</b> kazanılır; kısa vadeli bir tahvil pozisyonu tutmaya eşdeğer. Tahvil satın alınmadı, 'kiralandı'."),
    dict(id="c06-005", t="atom", src=S + "158–159",
         q="Repo terminolojisinde 'borç veren' ve 'borç alan' neye göre belirlenir? Kimin gözünden?",
         a="<b>Repo dealer'ının</b> gözünden ve el değiştiren <b>menkule</b> göre (nakde göre değil). Menkulü verip nakit alan dealer 'lender'dır (menkul ödünç verdi, nakit topladı). "
           "Aynı işlemi müşteri başlatıp dealer menkulü ödünç alıyorsa reverse repo."),
    dict(id="c06-006", t="atom", src=S + "159",
         q="Special repo ile general collateral (GC) farkı nedir? Hangisinin repo faizi düşük, neden?",
         a="<b>Special:</b> belirli bir menkul tanımlanır (ör. CTD tahvil, piyasada aranıyor). <b>GC:</b> benzer risk sınıfından herhangi bir menkul verilebilir (ör. herhangi bir hazine tahvili). "
           "Special'in fiyatı yüksek → onu ödünç almak için nakdini <b>daha düşük repo faiziyle</b> vermeye razı olursun. GC faizine 'repo rate' denir; special'ler belirgin şekilde düşük."),
    dict(id="c06-007", t="formul", src=S + "159",
         q="Repo kotasyonları 4.5–4.6. Elindeki 100'lük tahvil ertesi gün special oluyor, 1 haftalık repo %2.5. Nasıl ekstra getiri sağlarsın?",
         a="Tahvili 100'e karşılık 1 hafta repoya ver, nakde sadece %2.5 öde; bu 100'ü hemen GC karşılığı reverse repo ile %4.5'ten borç ver → yıllık ~%2 fark kazanılır. "
           "Special olan bir şeye sahip olmanın getirisi.",
         ex="Araştırmada special ve GC verisi karıştırılırsa veri tuhaf ve yanıltıcı olur; repo işlemlerinin ~%20'si special."),
    dict(id="c06-008", t="atom", src=S + "159–160",
         q="Tahviller neden sistematik olarak special olur? (iki neden) Paradoks nedir?",
         a="(1) Tahvil vadelisinde <b>en ucuz teslim edilebilir (CTD)</b> olması; kısalar o tahvili ister. (2) <b>On-the-run</b> ihraçlar daha likit, hedge ve pozisyon için talep görür (ör. 2-5-10 yıl butterfly işlemlerinde kullanılan benchmark'lar). "
           "Paradoks: tahvil ne kadar likitse ödünç almak o kadar pahalı."),
    dict(id="c06-009", t="atom", src=S + "160",
         q="Repo işlemlerinin dört avantajı nedir?",
         a="(1) Nakit verirken <b>çift güvence</b>: repo dealer'ının yüksek kredi notu + teminat. (2) Special repo getiri artırmanın benzersiz yolu. "
           "(3) Açığa satış ve verimli fonlama → piyasa verimliliği. (4) Strateji ve ürün yapılandırmasında düşük işlem ve fonlama maliyeti, zaman verimliliği."),
    dict(id="c06-010", t="diyagram", src=S + "160–161 (Şekil 6-1)", img="c06_repo",
         q="Çiz: klasik repo ve reverse repo akışları (nakit + menkul).",
         a="Repo: bugün menkul ver/nakit al; vadede nakit + faiz öde, menkulü geri al. Reverse: tam tersi."),
    dict(id="c06-011", t="formul", src=S + "160–161",
         q="Klasik repo: 50m EUR, 7 gün, %4.05, teminat 6¾% 4/2003 Bund (nominal 47.407m). Bitiş tutarı ve faiz? Nominal neden 50m'den az?",
         a="\\(50m+50m\\times0.0405\\times7/360=\\)<b>EUR 50,039,375</b>; faiz 39,375. Valör: işlem + 2 gün. "
           "Nominal 50m'den az çünkü hesap <b>kirli fiyatla</b> (birikmiş faiz eklenmiş) yapılır."),
    dict(id="c06-012", t="atom", src=S + "161–162 (Şekil 6-2)",
         q="Sell and buy-back klasik repodan nasıl ayrılır? Faiz nerede saklıdır?",
         a="Sonuç (kazanılan faiz) aynı; fark <b>hukuki</b> ve dolayısıyla kredi riski. Belgesiz versiyonda iki ayrı kontrat (spot satış + forward geri alım); belgeli versiyonda tek kontrat ama iki ayrı işlem. "
           "Faiz alış ve satış fiyatı farkında: örnekte başlangıç 101.971 + 3.05625 birikmiş = 105.02725; bitiş 101.922459 + 3.1875 = 105.109959 → faiz yine 39,375. "
           "MtM yok (kayda geçmesi kolay), belgesizde düşük hukuk maliyeti, ama temerrütte <b>mahsup (offset) hakkı yok</b> → kredi riski daha yüksek."),
    dict(id="c06-013", t="atom", src=S + "162–163 (Şekil 6-3)",
         q="Menkul kıymet ödünç verme (securities lending) repodan nasıl farklıdır? Nasıl kote edilir?",
         a="Ödünç veren nakde ihtiyaç duymuyor ama getiri istiyor → menkulü bir <b>ücret</b> karşılığı verir; teminat nakit değil başka menkul ya da akreditif bile olabilir. "
           "Euroclear/Cedel teslim edemeyen üyeye otomatik ödünç verebilir (failure to deliver önlenir). Repo faizi yerine <b>ücret</b> kote edilir: ör. GBP 10m, 2 hafta, 50 bp → \\(50bp\\times14/360\\times10m\\); teminat ≥ ödünç değeri (10.62m)."),
    dict(id="c06-014", t="atom", src=S + "163",
         q="Teminatın tutulma biçimine göre üç repo türü nedir? Triparty'nin avantajı?",
         a="<b>Delivery repo:</b> menkul fiziken ya da kaydi olarak karşı tarafa teslim edilir. <b>Hold-in-custody:</b> satıcı menkulü alıcı adına kendinde tutar (transfer imkânsız ya da değmez). "
           "<b>Triparty:</b> üçüncü taraf (saklamacı) teminatı alıcı adına tutar; aynı saklamacıda hesap varsa sadece hesaplar arası transfer → ucuz; saklamacı DVP ve teminat MtM'ini de yönetir."),
    dict(id="c06-015", t="atom", src=S + "163–164",
         q="Matched-book repo dealer'ı nedir? Nasıl kâr eder?",
         a="GC ve special için sürekli bid/ask repo faizi kote eder, her an menkul ödünç almaya ve vermeye hazırdır → defterler 'eşleşir'. "
           "Kâr: alış-satış farkı + uygun gördüğünde aldığı tek yönlü piyasa pozisyonu (defter tamamen eşleşik olmak zorunda değil)."),
    dict(id="c06-016", t="atom", src=S + "164",
         q="Repo'da mülkiyet ve risk kimde? Kupon kime gider? Teminat değeri düşerse ne olur?",
         a="Menkulü ödünç alan <b>geçici mülkiyete</b> sahip, satabilir (açığa satış için kullanılır); iade edilenin aynı değil 'eşdeğer' olması yeter. "
           "Ama <b>risk ve getiri asıl sahipte</b> kalır: dönemdeki kuponlar asıl sahibe geçer (<b>manufactured dividend</b>). Teminat değeri düşerse nakit veren ek teminat ister; artarsa bir kısmı iade edilir."),
    dict(id="c06-017", t="atom", src=S + "164",
         q="Haircut nedir? Müşteri %2 haircut ile borçlanırken dealer nasıl kazanır?",
         a="Vadeli işlemlerdeki initial margin benzeri: menkul değeri 100 ise nakit veren sadece 98 öder. "
           "Müşteri %2 haircut'a maruzken dealer aynı menkulü <b>sıfır haircut</b>'la tekrar repoya verirse aradaki 2'yi fonlama avantajı olarak kazanır."),
    dict(id="c06-018", t="atom", src=S + "164",
         q="Standart repo sözleşmesi, teminat ikamesi, temerrütte mülkiyet ve takas türleri hakkında kitap ne der?",
         a="ABD/İngiltere'de standart: <b>PSA/ISMA global repo agreement</b>. Menkul veren isterse teminatı başka menkulle <b>ikame</b> edebilir. "
           "Klasik repoda yasal mülkiyet alıcıya geçer → temerrütte menkul otomatik alıcının, mülkiyet ispatı gerekmez. Takas DVP; üç tür: <b>cash</b> (aynı gün), <b>regular</b> (ertesi iş günü), <b>skip</b> (2 iş günü)."),
    dict(id="c06-019", t="atom", src=S + "165",
         q="Devlet tahvili dışındaki repo teminatları nelerdir? 2007 krizinde repo neden ek kredi riski getirdi?",
         a="MBS/ABS (hedge fonlar repo fonlamasıyla taşır), gelişmekte olan piyasa repo, hisse repo. "
           "Kriz: bankaların kurduğu araçlar AAA notlu CDO senior tranşlarını repoya vererek fonlanıyordu. Repo, senior tranştan bile <b>kıdemli</b>: margin call'da ek teminat yatırılmazsa repo dealer'ının teminata ilk hakkı var."),
    dict(id="c06-020", t="atom", src=S + "165",
         q="Hisse repolarının dört teknik zorluğu nedir?",
         a="(1) Temettü, bedelli, birleşme/satın alma gibi homojen olmayan olaylar (kupon kolay, bunlar zor). (2) 100m$'lık tek bir tahvil bulmak kolay; hissede portföy kurmak gerekir → likit kontrat tasarımı zor. "
           "(3) Standart hisse repo sözleşmesi yok (İngiltere'de standart repo sözleşmesine hisse eki). (4) Yüksek volatilite → daha sık MtM."),
    # ---------- strategies ----------
    dict(id="c06-021", t="denklem", src=S + "165–168 (Şekil 6-4, 6-5)", img="c06_sgd",
         q="Singapur işlemi: 10 yıllık SGD tahvili %3.58 al, repoda %2.05 fonla, swapta %3.715 öde/Sibor (2.31) al. Net akış ve beklenti nedir?",
         a="Tahvil + swap: Sibor − 13.5 bp alınır (3.58 − 3.715). Repo fonlama: −2.05. Net ilk yıl: 2.31 − 2.05 − 0.135 = <b>+12.5 bp</b> (Sibor − repo = 26 bp). "
           "Sonrası: <b>Sibor − repo − 13.5 bp</b> alan, forward değişken faizli bir tahvile uzun pozisyon → kâr için \\(S_{t_i}\\gt R_{t_i}+13.5\\) bp olmalı. Repo-Sibor spread'i açılırsa kazanır."),
    dict(id="c06-022", t="atom", src=S + "167–169",
         q="Singapur 'arb' pozisyonunun riskleri nelerdir? (üç risk)",
         a="(1) Gelecek Sibor − repo spread'i 13.5 bp'nin altına daralırsa zarar (6 aylık Sibor uzun vadeli olduğu için pozitif eğimli eğride genelde pozitif, ama garanti değil). "
           "(2) <b>Swap spread riski:</b> \\(S_t\\) sabitken tahvil faizi \\(C_t\\) yükselirse (swap spread daralırsa) swap değeri aynı, tahvil değeri düşer → zarar + repo dealer'ı ek teminat ister. "
           "(3) <b>Kredi riski farkı:</b> repo devlet tahvili teminatlı (%2.05), Sibor ise yüksek kaliteli özel sektör kredisi. Akademik değil, pratik anlamda arbitraj."),
    dict(id="c06-023", t="atom", src=S + "168–169 (denklem 7)",
         q="Singapur pozisyonu hangi tek enstrümana denktir ve bu, 12.5 bp'nin değerlendirilmesini nasıl sağlar?",
         a="Repo faizi ile swap değişken oranı arasında bir <b>basis swap</b>: her ödeme gününde \\((L_{t_{i-1}}+12.5bp-R_{t_{i-1}})\\delta N\\). "
           "Piyasada likit basis swap varsa spread'i 12.5 bp ile karşılaştır: eşitse aynı pozisyon doğrudan basis swap'la alınabilir; farklıysa ucuzu al, pahalıyı sat → gerçek arbitraj. "
           "Bu yapının güncel adı: repo'yla fonlanmış <b>asset swap</b>."),
    dict(id="c06-024", t="formul", src=S + "169–170 (denklem 8–9)",
         q="İma edilen repo oranı (implied repo rate) nedir? Türet.",
         a="30 gün sonra T vadeli tahvili \\(P_{t_0}\\)'dan alma vadelisi = bugün T+30 vadeli tahvili al + hemen repoya ver: "
           "\\[P_{t_0}=B(t_0,T+30)\\left(1+R_{t_0}\\tfrac{30}{360}\\right)\\Rightarrow R_{t_0}=\\left[\\frac{P_{t_0}}{B(t_0,T+30)}-1\\right]\\frac{360}{30}\\]"
           "Saf bir arbitraj kavramı; sabit getirili dealer'ların taşıma maliyetini gösterir."),
    dict(id="c06-025", t="kullanim", src=S + "170",
         q="Dealer 2 yıllık swap'ta (Treasury + 30 bp = %5.95) sabit ödüyor. Pozisyonu repo ile nasıl hedge eder? Hangi risklere açık kalır?",
         a="2 yıllık hazine tahvili alır ve <b>gecelik repoya</b> vererek fonlar (repo %5.61). Birkaç gün içinde başka müşteriyle ask tarafında (+33 bp) sabit <b>alan</b> swap yaparak alış-satış farkını yakalamayı bekler. "
           "Bu sürede risk: (1) <b>swap spread</b> değişimi, (2) <b>repo faizi</b> değişimi."),
    dict(id="c06-026", t="kullanim", src=S + "170–171",
         q="Coupon washing nedir? Tayland, Endonezya ve Japonya örnekleri neyi gösterir?",
         a="Yerli tahvil sahibi stopaj öderken yabancı ödemiyorsa, tahvil kupon tarihinden hemen önce vergiden muaf (yabancı) bir dealer'a repoya verilir; kupon brüt 'manufactured dividend' olarak geri gelir. "
           "Endonezya: birikmiş faizden stopaj kesen yeni düzenleme washing'i durdurdu. Tayland: etkili bir yol bulunamamıştı. Japonya: transfer vergisinden kaçmak için JGB'nin kendisi değil <b>isim kayıt formları (NRF)</b> işlem görür; 'no-fail' kuralı var. "
           "Manufactured dividend vadede ödenirse kupon ertesi vergi yılına aktarılabilir (dipnot 4)."),
    # ---------- contractual equations ----------
    dict(id="c06-027", t="denklem", src=S + "172 (denklem 10)", img="c06_synth_fwd",
         q="Kontrat denklemi: T'de teslim edilecek U yıllık tahvilin forward alımı = ?",
         a="\\[\\text{Forward alım (U yıllık, T'de)}=\\text{t'de }T+U-t\\text{ yıllık tahvil al}+\\text{tahvili }T-t\\text{ vadeyle repoya ver}\\]"
           "Vadeli pozisyonlar sağ taraftaki işlemlerle tam hedge edilebilir (cash and carry)."),
    dict(id="c06-028", t="denklem", src=S + "172 (denklem 11)",
         q="(10)'dan sentetik repo'yu türet.",
         a="\\[\\text{Repo (vade }T-t)=\\text{forward alım}-\\text{t'de tahvil alımı}\\]"
           "Yani tahvili <b>spot sat</b> + aynı tahvili <b>forward al</b> = sentetik repo (eksi işaret işlemi ters çevirir)."),
    dict(id="c06-029", t="denklem", src=S + "172–173 (denklem 12)",
         q="(10)'dan sentetik spot (outright) tahvil alımını türet.",
         a="\\[\\text{Spot alım}=-\\text{repo}+\\text{forward alım}\\]"
           "Yani <b>reverse repo</b> (nakit ver, tahvil ödünç al) + forward alım = tahvilin spot alımı."),
    dict(id="c06-030", t="atom", src=S + "173",
         q="Strips, repo ve swap spread arasında (bazı trader'lara göre) nasıl bir bağlantı var?",
         a="Strips vadeye kadar tutulursa bütün kuponlu tahvil sayısı azalır → special olma ihtimali artar → ortalama repo faizi düşer. Ucuz fonlama <b>sabit ödemeyi</b> (sabit almaya göre) çekici kılar → ortalama swap spread'i artabilir. "
           "Karşı görüş: çoğunlukla off-the-run tahviller strip'lenir ve onlar genelde special olmaz."),
    # ---------- forcing / variation ----------
    dict(id="c06-031", t="zorlayici", src=S + "157–173",
         q="Bölüm 6'yı tek cümleye ve tek denkleme indir.",
         a="Cümle: <b>Repo, mülkiyeti ve nakdi geçici olarak değiştiren teminatlı bir 'al-geri sat'tır; risk ve getiri asıl sahipte kalır, bu yüzden fonlama, açığa satış ve vergi/düzenleme mühendisliğinin temel aracıdır.</b> "
           "Denklem: <b>Forward tahvil = spot tahvil + repo</b> (oradan sentetik repo ve sentetik spot)."),
    dict(id="c06-032", t="varyasyon", src=S + "159, 169–170",
         q="Varyasyon: Bir tahvil special olunca (repo faizi düşünce) vadeli fiyatı ve ima edilen repo oranı ne olur?",
         a="\\(P=B(1+R\\delta)\\): ilgili tahvilin taşıma maliyeti düşer → vadeli fiyatı GC repo ile hesaplanandan daha düşük olmalı. Piyasa vadelisi GC'ye göre fiyatlanmışsa ima edilen repo oranı special oranının üstünde kalır → cash-and-carry (tahvili al, special'den repoya ver, vadeli sat) çekici hale gelir."),
    # ---------- applications ----------
    dict(id="c06-033", t="uygulama", src=S + "174 (Alıştırma 1)",
         q="Alıştırma: EUR 30m borçlanmak için %4.3 Bund (12 Haziran kupon), temiz fiyat 100.50, başlangıç 10 Eylül, 7 gün, %2.7, haircut 0. Teminat ve faiz?",
         a="Kirli fiyat = temiz + birikmiş faiz. 30E/360'ta 12 Haz → 10 Eyl = 88 gün → birikmiş \\(4.3\\times88/360\\approx1.0511\\) → kirli ≈ 101.551. Gerekli nominal ≈ \\(30m/1.01551\\approx\\)<b>29.54m</b>. "
           "Faiz: \\(30m\\times0.027\\times7/360=\\)<b>EUR 15,750</b>. Bund 101'e çıkarsa teminat değeri arttığı için fazlası nakit borçlanana (teminat verene) iade edilir.",
         ex="Gün sayımı varsayımı kitabın tablosundaki Bund konvansiyonuna göre; kendin doğrula."),
    dict(id="c06-034", t="uygulama", src=S + "174 (Alıştırma 2)",
         q="Alıştırma: $10m (nominal) T-bill repoya veriliyor; getiri %2 (iskonto bazı), 90 gün; haircut %5; repo %2.5, 1 hafta. Alınan nakit ve faiz?",
         a="Fiyat (iskonto konvansiyonu): \\(10m(1-0.02\\times90/360)=9.95m\\). Haircut sonrası nakit: \\(9.95m\\times0.95=\\)<b>$9,452,500</b>. "
           "Faiz: \\(9{,}452{,}500\\times0.025\\times7/360\\approx\\)<b>$4,595</b>."),
    dict(id="c06-035", t="uygulama", src=S + "175–176 (Vaka)",
         q="Vaka (2001 BOBL squeeze): Banka Mart BOBL vadelisini alıp Haziran'ı sattı (calendar spread) ve CTD olan Ekim 2005 Bund'u repoyla büyük miktarda ödünç aldı. Strateji neydi, neden işe yaradı?",
         a="Kısaların teslim için ihtiyaç duyduğu CTD tahvili (ihraç sadece €10.2 milyar; kısaların %82'sini bulması gerekiyordu, normalde ~%25 bulunabilir) repoyla topladı ve vadesinde iade etmedi. "
           "Kısalar ya daha pahalı tahvil teslim etmek ya da pahalanan vadeliyi geri almak zorunda kaldı. Çünkü repoda teslim edememe cezası (~1.33 bp/gün) vadelideki cezadan (40 bp/gün + borsanın tahvili kısa adına alması) çok düşüktü. "
           "Eurex sonra CTD ihraç büyüklüğüne bağlı pozisyon limitleri getirdi."),
    dict(id="c06-036", t="uygulama", src=S + "158, 165–168",
         q="Haftalık uygulama: Bir TL devlet tahvili (DİBS) seç. Repo ile fonlanmış bir asset swap kur: tahvili al, TL repoda fonla, aynı vadeli TL faiz swapında sabit öde/değişken al. Net taşıma (carry) ve riskleri yaz.",
         a="Net ≈ (tahvil getirisi − swap sabit oranı) + (swap değişken oranı − repo faizi). Riskler: repo-değişken oran spread'inin daralması, swap spread'i (tahvil-swap) değişimi ve teminat çağrısı, haircut, repo yenileme riski. "
           "Bunu Singapur örneğinin kontrat denklemiyle karşılaştır; denk basis swap varsa fiyatını kontrol et.",
         ex="Açık uçlu; kullandığın oranların kaynağını ve gün sayım konvansiyonunu not et."),
]
