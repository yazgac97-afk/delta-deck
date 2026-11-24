import math

CHAPTER = {"no": 8, "title": "Opsiyonların mekaniği", "pages": "203–247"}


def _N(x):
    return 0.5 * (1 + math.erf(x / math.sqrt(2)))


def _n(x):
    return math.exp(-0.5 * x * x) / math.sqrt(2 * math.pi)


def _bs(S, K=100, r=0.03, sig=0.3, T=0.5):
    d1 = (math.log(S / K) + (r + sig * sig / 2) * T) / (sig * math.sqrt(T))
    d2 = d1 - sig * math.sqrt(T)
    c = S * _N(d1) - K * math.exp(-r * T) * _N(d2)
    return c, _N(d1), _n(d1) / (S * sig * math.sqrt(T)), S * _n(d1) * math.sqrt(T)


_S = [60 + i for i in range(81)]
_C = [_bs(s)[0] for s in _S]
_P = [c - s + 100 * math.exp(-0.03 * 0.5) for c, s in zip(_C, _S)]
_D = [_bs(s)[1] for s in _S]
_G = [_bs(s)[2] for s in _S]
_V = [_bs(s)[3] for s in _S]
_Tleft = [1 - i / 100 for i in range(100)]
_TH = [_bs(100, T=max(t, 0.004))[0] for t in _Tleft]

DIAGRAMS = {
    "c08_callput": ("payoff", {"title": "Call ve put: vade payoff'u ve t anındaki değer",
        "xlabel": r"$S_t$", "ylabel": "Değer",
        "lines": [(_S, [max(s - 100, 0) for s in _S], "call payoff (T)", "dashed"), (_S, _C, "call değeri C(S,t)"),
                  (_S, [max(100 - s, 0) for s in _S], "put payoff (T)", "dotted"), (_S, _P, "put değeri P(S,t)")],
        "marks": [(100, "K")]}),
    "c08_funded": ("payoff", {"title": "Borçla fonlanmış call ≈ uzun hisse; tam hisse açığı ≈ uzun put",
        "xlabel": r"$S_t$", "ylabel": "Net değer",
        "lines": [(_S, [c - _bs(100)[0] for c in _C], "call − C(t) borç"),
                  (_S, [c - _bs(100)[0] - (s - 100) for c, s in zip(_C, _S)], "− 1 birim S (aşırı hedge)", "dashed"),
                  (_S, [c - _bs(100)[0] - _bs(100)[1] * (s - 100) for c, s in zip(_C, _S)], "− delta birim S (delta-nötr)", "dotted")],
        "marks": [(100, "K=S")]}),
    "c08_delta": ("payoff", {"title": "Delta = N(d1): S-şekilli (CDF gibi)", "xlabel": r"$S_t$", "ylabel": "delta",
        "lines": [(_S, _D, "call delta")], "marks": [(100, "K")]}),
    "c08_gamma_vega": ("payoff", {"title": "Gamma ve vega: ATM'de en yüksek (yoğunluk şekli)", "xlabel": r"$S_t$", "ylabel": "ölçekli",
        "lines": [(_S, [g / max(_G) for g in _G], "gamma"), (_S, [v / max(_V) for v in _V], "vega", "dashed")], "marks": [(100, "K")]}),
    "c08_theta": ("payoff", {"title": "ATM call'un zaman değeri: vadeye yaklaştıkça hızlanan erime",
        "xlabel": "Kalan süre (yıl) → 0", "ylabel": "Prim",
        "lines": [([1 - t for t in _Tleft], _TH, "ATM call primi")]}),
    "c08_hedge_osc": ("payoff", {"title": "Salınımda hedge ayarı: yüksekten sat, düşükten al",
        "xlabel": r"$S_t$", "ylabel": "C(S,t)",
        "lines": [(_S, _C, "call değeri"),
                  ([90, 110], [_bs(100)[0] - 10 * _bs(100)[1], _bs(100)[0] + 10 * _bs(100)[1]], r"teğet $C^0_s$ (S0)", "dashed"),
                  ([100, 120], [_bs(110)[0] - 10 * _bs(110)[1], _bs(110)[0] + 10 * _bs(110)[1]], r"teğet $C^+_s$ (S+)", "dotted")],
        "marks": [(100, "S0"), (110, "S+")]}),
}

S = "s. "
CARDS = [
    # ---------- volatility view ----------
    dict(id="c08-001", t="atom", src=S + "203",
         q="Bölüm 8 opsiyonlara klasik ders kitaplarından hangi açıdan farklı bakar?",
         a="Opsiyonlar <b>yön</b> (boğa/ayı) aracı olarak değil, <b>volatilite</b> aracı olarak, opsiyon market maker'ının gözünden ele alınır. Net uzun opsiyon = volatilitenin artmasını bekleyen; net kısa = azalmasını bekleyen. "
           "Bu tam olarak 'saf olmayan' bir volatilite pozisyonudur; bazen fonlama aracı olarak da alınır."),
    dict(id="c08-002", t="atom", src=S + "203–204",
         q="Market maker için call almak ile put almak arasında neden fark yoktur?",
         a="İkisi de sonuçta aynı getiriyi verir: dayanak ne kadar sık ve sert salınırsa uzun opsiyon (delta-hedge'li) o kadar kazanır, call ya da put olması fark etmez. "
           "Trader için soru 'hangi opsiyon' değil, '<b>alayım mı satayım mı</b>'."),
    dict(id="c08-003", t="atom", src=S + "204–205",
         q="Bilanço dönemi öncesi 'long single-stock vol' örneğinden üç ders nedir?",
         a="(1) Call ve put benzer araç; mesele almak ya da almamak. (2) Yön değil volatilite: <b>gerçekleşen</b> günlük volatilite (son ay ~%3) ile opsiyonların <b>ima ettiği</b> volatilite (%43 → günlük ~%2.75) karşılaştırılıyor → opsiyon 'ucuz'. "
           "(3) İki kazanç türü: dayanaktaki büyük hareketlerden <b>gamma</b> kazancı, ima edilen volatilite değişiminden <b>vega</b> kazancı.",
         ex="Gerçekleşen ve ima edilen volatilitenin farklı olması tek başına arbitraj demek değil (dipnot 1)."),
    dict(id="c08-004", t="formul", src=S + "205 (dipnot 2)",
         q="Yıllık %43 ima edilen volatilite günlük kaç yüzdeye karşılık gelir? Neden 246'ya değil karekökünə bölünür?",
         a="\\(0.43/\\sqrt{246}\\approx2.75\\%\\) (yılda 246 işlem günü). <b>Karekök kuralı:</b> Wiener süreci artışlarının <b>varyansı</b> geçen süreyle orantılı → standart sapma (volatilite) sürenin karekökü ile orantılı."),
    # ---------- definitions ----------
    dict(id="c08-005", t="atom", src=S + "205–206",
         q="Avrupa, Amerikan ve Bermuda opsiyonu farkı nedir? Call ve put alıcısı ne satın alır?",
         a="Alıcı dayanağı değil bir <b>hak</b> satın alır. Avrupa: sadece vadede kullanılır. Amerikan: vadeye kadar her an (erken kullanım primi → daha pahalı olabilir). Bermuda: arada, birden fazla belirli tarihte. "
           "Call: strike'tan <b>alma</b> hakkı; put: <b>satma</b> hakkı. Vadede opsiyon sona erer."),
    dict(id="c08-006", t="atom", src=S + "206–207 (denklem 1–8)",
         q="Call fiyat fonksiyonunun kısmi türevleri için hangi işaretler/sınırlar bilinir?",
         a="\\(C(t)=C(S_t,t\\,|\\,r,K,\\sigma,T)\\). \\(0\\lt C_s\\lt1\\) (call S ile artar ama S'den fazla değişmez). \\(C_t\\lt0\\) (ömür kısaldıkça zaman değeri azalır). "
           "\\(C_{ss}\\gt0\\) (payoff dışbükey, fiyat da dışbükey). Klasik Black-Scholes sadece \\(\\{C_s,C_{ss},C_t\\}\\) kullanır; varsayımlar gevşedikçe üst türevler girer.",
         ex="Notasyon: fiyat C(t), zaman türevi Cₜ (dipnot 3)."),
    dict(id="c08-007", t="diyagram", src=S + "207 (Şekil 8-2)", img="c08_callput",
         q="Çiz: uzun call ve uzun put için vade payoff'u ve vadeden önceki değer. İçsel değer ve zaman değeri nerede?",
         a="Payoff kırık doğru; t anındaki değer onun üstünde düzgün dışbükey eğri (Black-Scholes). Payoff çizgisi ile yatay eksen arası <b>içsel değer</b>, eğri ile payoff arası <b>zaman değeri</b>."),
    dict(id="c08-008", t="formul", src=S + "208",
         q="MSFT 61.15; Kasım 55 put 0.90/1.05. 100 put almak ve satmak kaç dolar? Spread'in değeri?",
         a="CBOE fiyatları \\(\\$100\\) ile çarpılır: alım \\(1.05\\times100\\times100=\\$10{,}500\\), satış \\(0.90\\times100\\times100=\\$9{,}000\\) → bir 'lot'ta alış-satış farkı <b>$1,500</b>. "
           "CBOE hisse opsiyonları Amerikan tipi; vade ayın üçüncü cuması."),
    dict(id="c08-009", t="atom", src=S + "209",
         q="Perakende müşterinin call'a 'yön/sigorta' bakışı nedir? ATM ne demek, neden bazıları ATM'de kullanır?",
         a="Girdi fiyatını T'de K ile tavanlamak isteyen şirket call alır; \\(S_T\\lt K\\) ise kullanmaz. Put düşüşe karşı koruma. Bu bakışta call ve put temelde farklı görünür. "
           "\\(S_T=K\\): <b>ATM</b>; teslim maliyeti genelde açık piyasadan almaktan düşük olduğu için bazı sahipler ATM'de de kullanır. Zaman değeri sabit t'de ATM'de en yüksek görünür."),
    dict(id="c08-010", t="atom", src=S + "209–211 (Şekil 8-3)",
         q="Derin OTM (A), derin ITM (B) ve ATM (C) noktalarında eğim, eğrilik ve zaman değeri nasıl? Bu neyi düşündürür?",
         a="A: eğim ≈ 0, eğrilik ≈ 0, zaman değeri ≈ 0. B: eğim ≈ 1, eğrilik ≈ 0, zaman değeri ≈ 0. C: eğim ≈ 0.5, eğrilik <b>en yüksek</b>, değerin tamamı zaman değeri; S biraz değişince eğim çok değişir. "
           "→ Eğrilik ne kadar büyükse zaman değeri o kadar büyük; S salınırken eğrilik nakde çevrilebiliyor olabilir (Bölüm 8.4'te gösterilir)."),
    # ---------- options as volatility instruments ----------
    dict(id="c08-011", t="atom", src=S + "211",
         q="Müşteriden call alan market maker hangi iki mekanik adımı atar?",
         a="(1) <b>Fonla:</b> parası yok; ya uygun bir varlığı açığa satar ya da (seçilen yol) C(t) kadar parayı para piyasası masasından r faizle borçlanır. "
           "(2) <b>Hedge et:</b> fonlanmış call, uzun hisseye benzer; S düşerse kaybeder."),
    dict(id="c08-012", t="diyagram", src=S + "212–214 (Şekil 8-4, 8-5, 8-6)", img="c08_funded",
         q="Çiz: borçla fonlanmış call, 1 birim S açığıyla 'hedge'lenmiş hali ve delta birim açıkla hedge'lenmiş hali. 1 birim açık neden yanlış?",
         a="Fonlanmış call ≈ uzun S. 1 birim S açığı: \\(\\Delta V\\approx(C_s-1)\\Delta S\\lt0\\) → riskler tersine döner, bu borçla fonlanmış <b>uzun put</b> gibi. "
           "Doğru: teğetin eğimi kadar, \\(h_t=C_s\\) birim aç sat → <b>delta-nötr</b>, küçük hareketlerde değer artar (dışbükeylik)."),
    dict(id="c08-013", t="formul", src=S + "214 (denklem 16–22)",
         q="Delta-hedge'li portföyün \\(\\{+C,\\ -C\\text{ borç},\\ -C_s S\\}\\) S'deki küçük değişime tepkisini Taylor açılımıyla göster.",
         a="\\(\\Delta V\\approx[C(S+\\Delta S)-C(S)]-C_s\\Delta S\\). Birinci derece Taylor: \\(C(S+\\Delta S)=C(S)+C_s\\Delta S+R\\) → \\(\\Delta V\\approx R\\). "
           "Kalanın en büyük terimi \\(\\frac12C_{ss}(\\Delta S)^2\\gt0\\) → küçük hareketler her iki yönde de portföyü <b>pozitif</b> etkiler. Bu Itô lemmasıyla ilişkili."),
    dict(id="c08-014", t="atom", src=S + "214",
         q="Delta hedge neden sürekli güncellenmeli?",
         a="Doğrusal olmayan bir enstrümanı doğrusal biriyle birinci derece Taylor yaklaşımıyla temsil ediyor; Taylor yaklaşımları <b>yereldir</b>. S değiştikçe (A'dan B'ye) eski teğet kötüleşir, yeni nokta için yeni teğet (yeni \\(h_t\\)) gerekir. Zaman da değişir."),
    dict(id="c08-015", t="diyagram", src=S + "215–217 (Şekil 8-7, denklem 23–29)", img="c08_hedge_osc",
         q="S, \\(S_0\\to S^+\\to S_0\\) salınırken delta-hedge'li uzun call nasıl nakit kazanır? Tek turun kazancı?",
         a="\\(S^+\\)'da eğim \\(C^+_s\\gt C^0_s\\) → ek \\(C^+_s-C^0_s\\) birim <b>aç sat</b> (yüksekten). \\(S_0\\)'a dönünce bunları <b>geri al</b> (düşükten). "
           "Market maker otomatik olarak yüksekten satıp düşükten alır: \\[(C^+_s-C^0_s)[(S_0+\\Delta S)-S_0]=(C^+_s-C^0_s)\\Delta S\\]"
           "\\(\\Delta S=\\sigma S_0\\sqrt\\Delta\\) alındı; salınım üç durumlu bir Markov zinciri gibi modellendi."),
    dict(id="c08-016", t="formul", src=S + "217 (denklem 30–34)",
         q="\\(\\Delta S\\to0\\) iken tur başına hedge kazancının limit formunu türet.",
         a="\\((C^+_s-C^0_s)\\Delta S=\\frac{C^+_s-C^0_s}{\\Delta S}(\\Delta S)^2\\approx\\frac{\\partial^2C}{\\partial S^2}(\\Delta S)^2\\). Bir tur iki dönem sürdüğü için <b>birim zamanda</b>: \\[\\tfrac12\\frac{\\partial^2C}{\\partial S^2}(\\Delta S)^2\\]"),
    dict(id="c08-017", t="atom", src=S + "218",
         q="Delta-hedge'li uzun call bedava nakit üretiyorsa neden arbitraj değil? Üç maliyet/akış nedir?",
         a="(1) Borçlanılan C için <b>faiz gideri</b>: \\(rC\\Delta\\). (2) Zaman değeri kaybı: opsiyon her Δ'da \\(C_t\\Delta\\) kadar erir. "
           "(3) Açığa satıştan gelen nakit <b>faiz geliri</b>: \\(rS_tC_s\\Delta\\) (dayanak vadeli ise bu kalem düşebilir). Pozisyon risksiz de değil."),
    dict(id="c08-018", t="formul", src=S + "218–219 (denklem 38–45)",
         q="Black-Scholes PDE'sini trader argümanıyla (hedge kazancı = zaman değeri kaybı) türet.",
         a="Geometrik süreçte \\(\\tfrac12C_{ss}(\\Delta S)^2=\\tfrac12C_{ss}\\sigma^2S^2\\Delta\\). Net nakit: \\(\\tfrac12C_{ss}\\sigma^2S^2\\Delta+rC_sS\\Delta-rC\\Delta\\). Arbitraj olmaması için bu, zaman değeri kaybına eşit: \\(=-C_t\\Delta\\)."
           "\\[\\tfrac12C_{ss}\\sigma^2S_t^2+rC_sS_t-rC+C_t=0,\\qquad C(S_T,T)=\\max(S_T-K,0)\\]"),
    dict(id="c08-019", t="atom", src=S + "219",
         q="Vadede delta-hedge'li uzun call'un nakit akışları ne olur? Başlangıçtaki borç nasıl ödenir?",
         a="Vadeye çok yakın hedge oranı ≈ 1 (\\(S\\gt K\\)) ya da ≈ 0 (\\(S\\lt K\\)) → opsiyon kazancı kısa S pozisyonunun kaybına eşit. Borcu ödemenin tek yolu: dönem boyunca biriken <b>net hedge ayarı kazançları</b>. "
           "PDE her an sağlanırsa bu yeter. Opsiyon fiyatı = <b>beklenen</b> volatiliteye dayalı, delta-hedge'li pozisyonun tüm kazanç/kayıplarının iskontolu toplamı."),
    dict(id="c08-020", t="formul", src=S + "219–221",
         q="Örnek: S = 100, σ = %45, r = %4, 5 günlük ATM call, 100 adet × 2.13 = $213. Yol 100, 105, 100, 105, 100. Net kâr ve nedeni?",
         a="Deltalar 51 → 89 → 51 → 98. Gün 2: 38 ek açık 105'ten; gün 3: 38'i 100'den kapat → $190; gün 4: 47 ek açık 105'ten; gün 5: 98 açığı 100'den kapat → 47 × 5 = $235. "
           "Faiz geliri ~$3.24, gideri ~$0.08; $213 borç ödenir. Net ≈ <b>$215.16</b> (faizin faizi hariç). "
           "Neden: günlük gerçekleşen volatilite <b>%5</b>, ima edilen günlük \\(0.45\\sqrt{1/365}=2.36\\%\\) → S ima edilenden fazla salındı, uzun dışbükeylik kazandı."),
    dict(id="c08-021", t="atom", src=S + "221",
         q="Bu basitleştirilmiş volatilite analizindeki dört varsayım (caveat) nedir?",
         a="(1) Salınımlar <b>sabit</b> bir \\(S_0\\) etrafında (gerçekte merkez de kayar; \\(C_s\\), \\(C_{ss}\\) daha karmaşık değişir). (2) \\(C_s\\), \\(C_{ss}\\) zamanın da fonksiyonu. "
           "(3) Salınım büyüklüğü sabit ΔS; gerçekte volatilite değişken ve rastgele → <b>vega riski</b>. (4) Dayanak ara ödeme (temettü/kupon) yapmıyor."),
    # ---------- tools: BS ----------
    dict(id="c08-022", t="atom", src=S + "221",
         q="Black-Scholes PDE'sinden çıkan üç araç seti nedir?",
         a="(1) Belirli varsayımlar altında arbitrajsız fiyatı veren <b>Black-Scholes formülü</b>. (2) Parametre/değişkenlere duyarlılıklar: <b>Greeks</b> (hedge, risk, fiyatlama, strateji). "
           "(3) Teorik araçları gerçek dünyaya uyduran pratisyen <b>ad hoc düzeltmeleri</b>."),
    dict(id="c08-023", t="atom", src=S + "222",
         q="Black-Scholes formülünün dört varsayımı nedir? Drift neden belirtilmeye gerek yok?",
         a="(1) Risksiz faiz r sabit. (2) \\(dS_t=\\mu(S_t)S_tdt+\\sigma S_tdW_t\\): kısa aralıklarda <b>sabit yüzde varyans</b>. (3) Temettü, bölünme vb. kurumsal işlem yok. (4) İşlem maliyeti, alış-satış farkı yok. "
           "Drift \\(\\mu(S_t)\\) genel kalabilir; arbitraj argümanı onu yok edip r ile değiştirir.",
         ex="Wiener: \\(E_t[dW_t]=0\\), \\(E_t[dW_t^2]=dt\\) (dipnot 16)."),
    dict(id="c08-024", t="formul", src=S + "223 (denklem 52–55)",
         q="Black-Scholes call formülünü yaz. Hangileri parametre, hangileri değişken?",
         a="\\[C(t)=S_tN(d_1)-Ke^{-r(T-t)}N(d_2)\\]\\[d_{1,2}=\\frac{\\log(S_t/K)+(r\\pm\\tfrac12\\sigma^2)(T-t)}{\\sigma\\sqrt{T-t}}\\]"
           "N standart normal birikimli dağılım. r, σ, T, K <b>parametre</b> (sabit tutulmalı); S ve t <b>değişken</b>. Greeks bunların hepsine göre kısmi türevler.",
         ex="Volatilite opsiyon ömrü boyunca sabit değilse formül geçerli olmaz, türetme mantığı geçerli kalır (dipnot 17)."),
    dict(id="c08-025", t="formul", src=S + "223–224 (denklem 57–63)",
         q="Dayanak forward/futures olunca PDE nasıl değişir? Black formülünü yaz ve nerede kullanılır?",
         a="Forward almak/satmak fonlama gerektirmez (sadece taahhüt) → \\(rC_sS\\) terimi düşer: \\(-rC+\\tfrac12C_{ss}\\sigma^2F_t^2=-C_t\\)."
           "\\[C^{Black}=e^{-r(T-t)}[F_tN(d_1)-KN(d_2)],\\quad d_1=\\frac{\\log\\frac{F_t}{K}+\\tfrac12\\sigma^2(T-t)}{\\sigma\\sqrt{T-t}},\\ d_2=d_1-\\sigma\\sqrt{T-t}\\]"
           "Cap/floor gibi gelecekteki Libor'a (forward faize) yazılmış opsiyonlarda kullanılır; bu versiyonda spot faiz sabit (Bölüm 15'te gevşetilir)."),
    dict(id="c08-026", t="formul", src=S + "224–225 (denklem 64–70)",
         q="Chooser opsiyonu nedir? Put-call parity ile payoff'unu nasıl ayrıştırırsın?",
         a="T<sub>0</sub>&lt;T'de aynı K ve T'li call ile put arasında seçme hakkı: \\(Ch(T_0)=\\max[C,P]\\). Parity: \\(P=-(S_{T_0}-Ke^{-r(T-T_0)})+C\\) →"
           "\\[Ch(T_0)=C(S_{T_0},T_0)+\\max[Ke^{-r(T-T_0)}-S_{T_0},0]\\]"
           "= T vadeli K strike'lı call + T<sub>0</sub> vadeli, \\(Ke^{-r(T-T_0)}\\) strike'lı <b>put</b>. Fiyat bu ikisinin BS fiyatlarının toplamı."),
    dict(id="c08-027", t="formul", src=S + "225–226 (denklem 73–78, Şekil 8-8)",
         q="Down-and-out call'u tanımla ve fiyatını 'vanilla − iskonto' olarak yaz. S bariyere değince ne olur?",
         a="\\(H\\lt S_t\\lt K\\); ömür boyunca S, H'nin altına düşerse opsiyon <b>ölür</b>. \\(C^b(t)=C(t)-J(t)\\) (\\(H\\le S_t\\)), aksi halde 0. "
           "\\(J(t)=S_t(H/S_t)^{2(r-\\sigma^2/2)/\\sigma^2+2}N(c_1)-Ke^{-r(T-t)}(H/S_t)^{2(r-\\sigma^2/2)/\\sigma^2}N(c_2)\\), \\(c_{1,2}=\\frac{\\log\\frac{H^2}{S_tK}+(r\\pm\\frac12\\sigma^2)(T-t)}{\\sigma\\sqrt{T-t}}\\). "
           "\\(S_t=H\\) olunca \\(J(t)=C(t)\\) → \\(C^b=0\\). 'Standart opsiyon ± iskonto' yapısı diğer bariyerler için kontrat denklemleri kurmaya yarar (Bölüm 9–10)."),
    dict(id="c08-028", t="atom", src=S + "226–227",
         q="Black-Scholes varsayımları açıkça yanlışken (ör. volatilite sabit değil) piyasa neden yine de kullanır?",
         a="Varsayımlar gevşetilince çoğu zaman kapalı form çözümlü bir PDE çıkmaz. Pratisyenler BS'yi kullanıp ad hoc ve pratik düzeltmeler yapmayı tercih eder (ör. <b>moneyness'a göre volatilite parametresini ayarlamak</b>). "
           "Varsayımlar tutmasa da 'tutuyormuş gibi' davranmak şaşırtıcı derecede sağlam sonuç verir (El-Karoui vd.). Faiz ve döviz dayanaklarda bazı varsayımlar zaten tutmaz (döviz yabancı faiz öder = temettü gibi)."),
    # ---------- Greeks ----------
    dict(id="c08-029", t="atom", src=S + "228",
         q="Greeks neden gereklidir? Volatilite örneği neyi gösterir?",
         a="BS varsayımları gerçekçi değil; trader/risk yöneticisi kitabın S, r, t, σ'ya duyarlılığını sürekli izlemeli. Delta-hedge'li opsiyonda \\(C_s\\) ve \\(C_{ss}\\) σ'ya bağlı → S'nin ne kadar salınacağını doğru tahmin etse bile uzun opsiyonda <b>para kaybedebilir</b>. "
           "Duyarlılıklar K ve T boyunca da tek tip değil → <b>smile</b> ve <b>vade yapısı</b> etkileri."),
    dict(id="c08-030", t="diyagram", src=S + "228–230 (denklem 79–82, Şekil 8-9, 8-10)", img="c08_delta",
         q="Delta nedir? Avrupa call için kapalı formu ve şekli? Hangi değişkenler deltayı artırır?",
         a="\\(\\text{delta}=\\partial C/\\partial S_t=N(d_1)\\); uzun call için 0–1 arası (put için negatif), ATM'de ≈ 0.5. Birikimli dağılım gibi <b>S şekilli</b>. "
           "\\(d_1\\)'i artıran her şey deltayı artırır: r artışı ↑; moneyness \\(S_t/K\\) düşüşü ↓; σ'nın etkisi moneyness'a bağlı (belirsiz).",
         ex="Bazı trader'lar deltayı ITM bitme olasılığı gibi kullanır; yanıltıcı olabilir (dipnot 20)."),
    dict(id="c08-031", t="atom", src=S + "229",
         q="Piyasa delta konvansiyonu nedir? '25-delta put' ne demek?",
         a="Ondalık yerine 100 opsiyon üzerinden düşünülür → delta 0–100 tam sayı. ATM ≈ 50; 25-delta OTM, 75-delta ITM. Özellikle FX'te opsiyonlar deltalarıyla anılır ve işlem görür. "
           "<b>Long delta:</b> dayanak yükselince kazanan pozisyon; short delta tersi."),
    dict(id="c08-032", t="atom", src=S + "230–232",
         q="MSFT Aralık deltaları örneği (σ = %30.7 ATM ima): hangi gözlemler ve hangi şüpheli varsayımlar var?",
         a="Call: 55→.82, 60→.59, 65→.34, 70→.16; put: −.17, −.40, −.65, −.84. Gözlem: ATM call ve put fiyatları aynı ama deltaları farklı; ATM'ye eşit uzaklıktaki call/put deltaları mutlak değerce biraz farklı (25-delta call ≠ 25-delta put). "
           "Şüpheli: tüm strike'lar için <b>aynı σ</b> (smile var olabilir); <b>sıfır temettü</b> (r'den yıllık temettü getirisi çıkarılabilir); spot yerine futures fiyatının daha uygun olabilmesi; opsiyonların Amerikan tipi olması."),
    dict(id="c08-033", t="diyagram", src=S + "232–233 (denklem 86–87, Şekil 8-11)", img="c08_gamma_vega",
         q="Gamma nedir, şekli neden yoğunluk fonksiyonuna benzer? Nerede en yüksek?",
         a="\\(\\text{gamma}=\\partial^2C/\\partial S^2\\); delta hedge'in S değişince ne kadar ayarlanacağını gösterir. "
           "\\(\\text{gamma}=\\frac{1}{S\\sigma\\sqrt{T-t}}\\cdot\\frac{1}{\\sqrt{2\\pi}}e^{-d_1^2/2}\\). Delta bir CDF olduğundan türevi çan şekilli (PDF). ATM'de en yüksek, derin ITM/OTM'de sıfıra yaklaşır. "
           "Uzun opsiyonda pozitif, kısa opsiyonda negatif. Zaman geçtikçe ATM gamma daha sivri olur."),
    dict(id="c08-034", t="kullanim", src=S + "234",
         q="Gamma riski neden hedge'i zor bir risktir? GBP/EUR örneği?",
         a="Delta dayanakla hedge edilir, ama gamma hedge'i zor; özellikle <b>çok kısa vadeli derin OTM</b> opsiyonlarda gamma birden sıfırdan çok yükseğe sıçrayabilir. "
           "Örnek: spot 0.6742'den 0.6973'e fırladı, 1 aylık volatilite %9.6'dan %13.3'e çıktı; 25-delta sterlin put satıp deltayı hedge eden market maker'lar <b>kısa gamma</b>'daydı, hedge ayarları beklenenden fazla nakit çıkışı yarattı → gamma'yı kapatmak (cover) zorunda kaldılar."),
    dict(id="c08-035", t="formul", src=S + "234–235 (denklem 89–90, Şekil 8-12)",
         q="Vega nedir, nerede en yüksek? MSFT Aralık 60 put'un vegası 9.4 ise ima edilen volatilite 2 puan artınca fiyat ne olur?",
         a="\\(\\text{vega}=\\partial C/\\partial\\sigma\\); şekli gammaya benzer, <b>ATM'de en yüksek</b>. ATM opsiyonu S salınımları için araç olarak kullanırsan ima edilen volatiliteye maruziyetin de maksimum. "
           "\\(9.4\\times0.02\\approx\\)<b>0.19</b> artış. Gözlem: ima edilen volatilite artarken ATM vega az değişir, ITM/OTM vegaları aynı yönde değişir."),
    dict(id="c08-036", t="kullanim", src=S + "236",
         q="Vega piyasada nasıl kullanılır? Vega hedge'i nasıl yapılır?",
         a="BS sabit volatiliteyle türetilmiş ama σ değişen ortamda kullanılıyor; market maker'lar çoğu zaman fiyat değil doğrudan σ kote eder → vega kitabın σ maruziyetini izler. "
           "Örnek: USD/JPY'de volatilite yüksekken opsiyon alanlar (uzun vol) vega riskiyle karşılaştı, volatilite satıp düşüşü hızlandırdı. "
           "<b>Vega hedge'i opsiyon alıp satmayı gerektirir</b>, çünkü sadece opsiyonlar dışbükeydir ve vegası vardır."),
    dict(id="c08-037", t="diyagram", src=S + "236–237 (denklem 91, Şekil 8-13)", img="c08_theta",
         q="Theta nedir, işareti ve vadeye yakın davranışı? Omega nedir?",
         a="\\(\\text{theta}=\\partial C/\\partial t\\lt0\\): zaman geçtikçe gelecek salınımlardan kazanma süresi azalır, zaman değeri erir; diğer her şey sabitken vadeye yaklaştıkça <b>daha hızlı</b>. "
           "<b>Omega:</b> sadece Amerikan opsiyonları için pratisyenlerin geliştirdiği, beklenen ömrü ölçen yaklaşık bir ölçü."),
    dict(id="c08-038", t="atom", src=S + "237 (denklem 92–93)",
         q="Speed, volga ve vanna (vega'nın S'ye türevi) nedir? Kime lazım?",
         a="\\(\\partial\\text{gamma}/\\partial S\\) = <b>speed</b>, \\(\\partial\\text{gamma}/\\partial\\sigma\\) (kitapta volga diye de anılır), \\(\\partial\\text{vega}/\\partial\\sigma\\) = <b>volga</b> (volatilite gamması), \\(\\partial\\text{vega}/\\partial S\\) (vanna). "
           "Gamma trader'ı için gamma kazançlarının S ve σ'ya bağımlılığı; vega trader'ı için vega'nın değişimi. Egzotiklerde delta/gamma süreksiz olabildiğinden üst türevler çok önemli."),
    dict(id="c08-039", t="formul", src=S + "238 (denklem 94–95)",
         q="Black-Scholes PDE'sini Greeks ile yeniden yaz. Uzun opsiyon ne kazanır, ne öder? Üst derece Greeks neden PDE'de yok?",
         a="\\[\\tfrac12\\,\\text{gamma}\\,\\sigma^2S_t^2+r\\,\\text{delta}\\,S_t-rC+\\text{theta}=0\\]"
           "Uzun opsiyon <b>gamma kazanır, theta öder</b>. Speed/volga gibi ikinci derece Greeks \\((\\Delta S\\Delta\\sigma)\\) gibi küçük çarpımlara karşılık gelir, Δ→0'da ihmal edilir; volatilite sıçradığında önemli olabilir."),
    dict(id="c08-040", t="atom", src=S + "238 (denklem 97)",
         q="Gamma trader'ı uzun ya da kısa gammaya nasıl karar verir?",
         a="Öznel olasılık \\(P^*\\) ile beklenen salınım kazancını \\(E^{P^*}_{t_0}[\\tfrac12\\,\\text{gamma}\\,(\\Delta S_t)^2]\\) hesaplar ve faiz gideri + zaman değeri kaybıyla karşılaştırır. "
           "Kazanç maliyetten büyükse <b>long gamma</b>, küçükse <b>short gamma</b>. Gamma S'ye bağlı olduğundan beklentinin içinde kalır."),
    dict(id="c08-041", t="atom", src=S + "238–239 (denklem 98–100)",
         q="Gamma trader'ı salınımları doğru tahmin etse bile neden kaybedebilir?",
         a="Gamma, ima edilen σ'ya bağlı ve ima edilen σ, trader'ın beklediği salınımla aynı olmak zorunda değil: \\(\\sigma^2S^2\\Delta E[\\text{gamma}]=E^{P^*}[\\text{gamma}(\\Delta S)^2]\\) garanti değil. "
           "Gerçek salınımlar artarken ima edilen volatilite aynı anda düşerse pozisyon değer kaybeder (\\(\\partial C_{ss}/\\partial\\sigma\\lt0\\) ise) → vega da faktör."),
    dict(id="c08-042", t="kullanim", src=S + "239",
         q="VOLX volatilite vadelileri (DAX, FT-SE, OMX) gamma ve vega hedge'i için ne vaat ediyordu?",
         a="Arbitraj edilebilir bir volatilite vade yapısı. Net kısa opsiyon yöneticileri VOLX alarak volatilite artışına karşı hedge olur. "
           "<b>Saf vega:</b> fixing dönemi öncesi her spot seviyesinde sabit, sonra doğrusal azalır. Gamma'sı zaman ve spottan bağımsız olarak düzgün dağılmış → farklı strike'lı karmaşık kitapların, özellikle OTM kanatların hedge'i."),
    dict(id="c08-043", t="atom", src=S + "240",
         q="Gamma trader'ının beklentisi hangi olasılıkla, piyasa fiyatı hangi olasılıkla oluşur?",
         a="Trader'ın davranışı <b>öznel</b> olasılık \\(P^*\\)'a bağlı; ama piyasanın belirlediği arbitrajsız fiyat <b>nesnel</b> ve arbitrajsız olmalı → fiyatlama formülleri <b>risk-ayarlı</b> olasılıklara dayanır."),
    dict(id="c08-044", t="atom", src=S + "240",
         q="BS dünyasından iki büyük sapma ve opsiyon kitabı yönetiminin üç ek zorluğu nedir?",
         a="Sapmalar: (1) volatilite sabit değil, <b>smile</b> ve <b>vade yapısı</b> var; (2) faizler stokastik ve dayanak faiz enstrümanı. "
           "Kitap zorlukları: (1) korele olabilen farklı dayanaklar; (2) strike ve vadeye göre farklı ima edilen volatilite → delta/gamma/vega'yı portföye düz uygulamak imkânsızlaşabilir; (3) portföyde Greeks'in şekli ve zaman içindeki hareketi daha karmaşık. Egzotikler işi zorlaştırır."),
    dict(id="c08-045", t="kullanim", src=S + "240–241",
         q="Opsiyonları neden nakit dayanak yerine vadeli/forward üzerine yazmak akıllıca bir tasarımdır? Riski nedir?",
         a="Hedge için vadeli daha likit, peşin nakit gerektirmez; nakit dayanakla dinamik hedge binlerce varil petrolü sürekli alıp satmak/depolamak demek; vadelide teslim vadeye kadar yok; işlem maliyeti ve karşı taraf riski düşük. "
           "Not: vadelilerde günlük MtM var, forward'da olmayabilir. Risk: <b>teslim uyumsuzluğu</b> — opsiyon T'de vadeli teslim eder ama vadeli T+Δ'da nakit emtiaya döner."),
    dict(id="c08-046", t="formul", src=S + "244–245 (Ek 8-2)",
         q="SDE, geometrik süreç, ortalamaya dönen süreç ve Itô lemması (kitaptaki biçimleriyle).",
         a="SDE: \\(dS_t=a(S_t,t)dt+b(S_t,t)dW_t\\) (drift + difüzyon; sıçrama eklenirse jump-diffusion). Geometrik: \\(dS=\\mu Sdt+\\sigma SdW\\). "
           "Ortalamaya dönen: \\(dS=\\lambda(\\mu-S)dt+\\sigma SdW\\). <b>Itô:</b> \\(E[\\Delta S^2]\\approx b^2\\Delta\\) ihmal edilemez →"
           "\\[df(S_t)=f_sdS_t+\\tfrac12f_{ss}b(S_t,t)^2dt\\]"
           "<b>Girsanov:</b> olasılık dağılımını özel bir fonksiyonla çarparak yeni Wiener süreci: \\(d\\tilde W_t=dW_t-X_tdt\\); beklentiyi hesaplaması kolay ölçüye geçmek için."),
    # ---------- forcing / variations ----------
    dict(id="c08-047", t="zorlayici", src=S + "203–241",
         q="Bölüm 8'i tek cümleye ve tek denkleme indir.",
         a="Cümle: <b>Delta-hedge'li opsiyon, salınımlarda otomatik olarak yüksekten satıp düşükten alan bir makinedir; kazancı \\(\\tfrac12\\Gamma(\\Delta S)^2\\), bedeli theta + fonlama; ikisinin eşitliği Black-Scholes'tur.</b> "
           "Denklem: \\(\\tfrac12\\Gamma\\sigma^2S^2+r\\Delta S-rC+\\Theta=0\\)."),
    dict(id="c08-048", t="varyasyon", src=S + "211–219",
         q="Varyasyon: Market maker call'u <b>satıp</b> delta-hedge ederse salınımlarda ne olur? Kimden ne alır?",
         a="Kısa gamma: S yükselince deltası artar, hedge için daha fazla <b>almak</b> zorunda (yüksekten), düşünce satmak zorunda (düşükten) → her turda kaybeder. Karşılığında theta (zaman değeri) ve primin faizini kazanır. "
           "Gerçekleşen volatilite ima edilenden düşükse kâr eder."),
    dict(id="c08-049", t="varyasyon", src=S + "218–219",
         q="Varyasyon: Gerçekleşen günlük volatilite ima edilenle tam eşitse delta-hedge'li uzun ATM call'un beklenen kâr/zararı nedir?",
         a="Yaklaşık sıfır (işlem maliyetleri hariç): gamma kazançları \\(\\tfrac12\\Gamma\\sigma^2S^2\\) theta ve fonlama maliyetini tam karşılar. PDE'nin anlamı budur."),
    # ---------- applications ----------
    dict(id="c08-050", t="uygulama", src=S + "246 (Alıştırma 1)",
         q="Alıştırma: Trader'lar 1 yıllık, strike ~1.10 ITM EUR put satıp ATM EUR put alıyor. Vade payoff'larını çiz. Opsiyon hem alıp hem satıyorlarsa neden 'volatilite' pozisyonu diyoruz?",
         a="Pozisyon bir put spread (ATM uzun, daha yüksek strike'lı ITM kısa). EUR vadede 1.10'un üstündeyse ikisi de değersiz, net kazanç primler farkı. "
           "Strike'lar farklı olduğundan gamma/vega profilleri birbirini tam götürmez; ima edilen volatilitenin 'fazla yüksek' olduğu görüşüyle net kısa vega/gamma'ya yakın bir pozisyon. Profilleri çizip net vega işaretini bul."),
    dict(id="c08-051", t="uygulama", src=S + "247 (Alıştırma 4)",
         q="Alıştırma: Put (K = 20, σ = %30, r = %2.5, 100 gün) fiyatları: S = 10→10, 15→5, 20→1.3, 25→0.25, 30→0.14. Deltayı üç farklı sonlu farkla yaklaşık hesapla.",
         a="Geriye fark: (1.3 − 5)/(20 − 15) = −0.74; ileri fark: (0.25 − 1.3)/(25 − 20) = −0.21; merkezi fark: (0.25 − 5)/(25 − 15) = −0.475 (S = 20'de). "
           "ATM put deltası ≈ −0.5'e en yakın olanı merkezi fark. Sonra verilen yollarda borçla alınmış, hedge'lenmiş pozisyonun kazancını hesapla."),
    dict(id="c08-052", t="uygulama", src=S + "205, 219–221",
         q="Haftalık uygulama: Bir BIST30 hissesinin son 20 günlük gerçekleşen volatilitesini (günlük getirilerin standart sapması × √252) hesapla ve VİOP'taki ATM pay opsiyonunun ima ettiği volatiliteyle karşılaştır. Opsiyon 'ucuz' mu 'pahalı' mı? Hangi pozisyon gamma'dan kazanır?",
         a="Gerçekleşen > ima edilen ise uzun ATM opsiyon + delta hedge teorik olarak gamma kazancı sağlar (ama vega ve işlem maliyeti riski var); tersiyse kısa. Günlük ima edilen hareket ≈ σ/√252. "
           "Kitabın uyarısı: farklı volatilite ölçüleri farklı olabilir, bu tek başına arbitraj değildir.",
         ex="Açık uçlu; yıllıklaştırma için kullandığın gün sayısını yaz (kitap 246 ve 365 kullanıyor)."),
]
