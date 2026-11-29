CHAPTER = {"no": 5, "pages": "63–88",
           "title": {"tr": "Black-Scholes-Merton denkleminin çözümü ve greek'ler", "en": "The solution of the BSM equation and the greeks"}}

XS = [40, 50, 60, 70, 80, 90, 100, 110, 120, 130, 140, 150, 160]
DIAGRAMS = {
    "callcurve": ("payoff", {"title": "BSM call value vs intrinsic (K=100, 100 days, σ=30%)",
        "xlabel": "Spot", "ylabel": "Value", "ticks": True,
        "lines": [(XS, [0.0, 0.0, 0.0, 0.05, 0.49, 2.23, 6.26, 12.74, 21.04, 30.35, 40.11, 50.03, 60.01], "BSM call"),
                  ([40, 100, 160], [0, 0, 60], "intrinsic", "dashed")]}),
    "gammacurve": ("payoff", {"title": "Gamma vs spot (same option)",
        "xlabel": "Spot", "ylabel": "Gamma", "ticks": True, "hline0": False,
        "lines": [(XS, [0.0, 0.0, 0.0003, 0.0033, 0.0129, 0.0237, 0.0253, 0.0183, 0.0098, 0.0042, 0.0015, 0.0005, 0.0001], "gamma")],
        "marks": [(96.37, "S_max = 96.37")]}),
}

def C(id, t, src, q, a, d, ex=None, img=None):
    out = dict(id=id, t=t, src=src, q=q, a=a, d=d)
    if ex: out["ex"] = ex
    if img: out["img"] = img
    return out

CARDS = [
    C("sot-05-001", "atom", "63–64",
      ("Sinclair üst düzey greek'leri neden pilotun gösterge panelini bilmesine benzetir? Bölümde neden Avrupa opsiyon çözümleri incelenir?",
       "Why does Sinclair compare knowing the higher-order greeks to a pilot knowing his instruments? Why does the chapter study European solutions?"),
      ("İyi pilot genelde camdan bakarak uçar, göstergelere nadiren bakar; ama buluta girince görsel yöntem işe yaramaz ve göstergelere güvenmek zorundadır; altimetrenin ne yaptığını öğrenmenin zamanı o an değildir. "
       "Benzer şekilde çoğu zaman delta, gamma, theta, vega yeter, ama kariyerde (belki bir iş görüşmesinde) ezoterik greek'leri anlaman gerekecek ve bakmaya vaktin olmayacak. "
       "Opsiyonların çoğu Amerikan ama Amerikan için kapalı form yok; sezgi için Avrupa çözümüne bakılır; farklar genelde küçük.",
       "A good pilot usually flies by looking out of the window and rarely glances at instruments; but in cloud the visual method fails and he must rely on them; that is not the time to learn what an altimeter does. "
       "Likewise delta, gamma, theta and vega usually suffice, but at some point in a career (possibly a job interview) you'll need the esoteric greeks with no time to look them up. "
       "Most options are American but have no closed form; for intuition we study the European solution; the differences are generally minor."),
      {"tr": {"intu": "Sıradan günlerde dört greek, kriz günlerinde hepsi.",
              "simple": "Üst düzey greek'ler = bulutta uçuş göstergeleri.",
              "use": "Vol şokları ve vade yaklaşımında beklenmedik delta değişimlerine hazırlıklı olmak için.",
              "hook": "'Bulutta altimetre öğrenilmez.'"},
       "en": {"intu": "Four greeks on normal days, all of them on crisis days.",
              "simple": "Higher-order greeks = instruments for flying in cloud.",
              "use": "To be ready for unexpected delta changes in vol shocks and near expiry.",
              "hook": "'You don't learn the altimeter in the cloud.'"}}),
    C("sot-05-002", "formul", "64",
      ("Genelleştirilmiş BSM call ve put formüllerini, \\(d_1\\) ve \\(d_2\\)'yi yaz. b taşıma parametresi hangi modelleri verir?",
       "Write the generalized BSM call and put formulas, \\(d_1\\) and \\(d_2\\). Which models does the carry parameter b give?"),
      ("\\[c = Se^{(b - r)t}N(d_1) - Xe^{-rt}N(d_2), \\qquad p = -Se^{(b - r)t}N(-d_1) + Xe^{-rt}N(-d_2)\\] "
       "\\[d_1 = \\frac{\\ln(S/X) + (b + \\sigma^2/2)t}{\\sigma\\sqrt{t}}, \\qquad d_2 = d_1 - \\sigma\\sqrt{t}\\] "
       "<b>b = r</b>: Black-Scholes hisse opsiyonu. <b>b = 0</b>: Black futures opsiyonu modeli. <b>b = r − q</b>: sürekli temettü getirili endeks opsiyonları; ödünç alması zor hisselerde efektif faiz ayarı. N(x) kümülatif normal dağılım.",
       "\\[c = Se^{(b - r)t}N(d_1) - Xe^{-rt}N(d_2), \\qquad p = -Se^{(b - r)t}N(-d_1) + Xe^{-rt}N(-d_2)\\] "
       "\\[d_1 = \\frac{\\ln(S/X) + (b + \\sigma^2/2)t}{\\sigma\\sqrt{t}}, \\qquad d_2 = d_1 - \\sigma\\sqrt{t}\\] "
       "<b>b = r</b>: Black-Scholes stock option. <b>b = 0</b>: Black futures option model. <b>b = r − q</b>: index options with a continuous dividend yield; also adjusts the effective rate for hard-to-borrow stocks. N(x) is the cumulative normal."),
      {"tr": {"intu": "Tek formül, taşıma maliyeti b'yi değiştirerek hisse, endeks ve futures opsiyonlarını kapsar.",
              "simple": "b = taşıma: r (hisse), 0 (futures), r − q (temettülü).",
              "sym": [["b", "taşıma maliyeti parametresi"], ["N(\\cdot)", "kümülatif standart normal"], ["Se^{(b - r)t}", "taşıma düzeltilmiş dayanak"]],
              "use": "VİOP endeks opsiyonlarını (dayanak vadeli → b = 0 Black) ya da pay opsiyonlarını aynı kodla fiyatlamak için.",
              "hook": "'b = r hisse, b = 0 futures, b = r − q temettü.'"},
       "en": {"intu": "One formula covers stock, index and futures options by changing the carry b.",
              "simple": "b = carry: r (stock), 0 (futures), r − q (dividend).",
              "sym": [["b", "cost-of-carry parameter"], ["N(\\cdot)", "cumulative standard normal"], ["Se^{(b - r)t}", "carry-adjusted underlying"]],
              "use": "To price futures-style options (b = 0, Black) and stock options with the same code.",
              "hook": "'b = r stock, b = 0 futures, b = r − q dividends.'"}}),
    C("sot-05-003", "diyagram", "64–65 (Şekil 5.1–5.2)",
      ("Çiz: 100 günlük, strike 100, σ = %30, faiz ve temettü sıfır call'un değeri dayanağa göre; içsel değerle birlikte. BSM'yi bu grafikle nasıl yorumlarsın? Formülü sezgisel nasıl okursun?",
       "Draw: the value of a 100-day, strike-100, σ = 30%, zero-rate call against spot, with intrinsic value. How do you read BSM from this chart? How do you read the formula intuitively?"),
      ("Eğri derin OTM'de 0'a, derin ITM'de içsel değere yapışır, arada düzgün ve içsel değerin üstündedir. BSM, opsiyonun derin ITM'deki değeri (içsel) ile çok OTM'deki değeri (sıfır) arasında <b>düzgün bir enterpolasyondur</b>. "
       "Formül okuması: call = \\(N(d_1)\\) adet (iskontolu) dayanak + \\(N(d_2)\\) adet nakit borcu; put = \\(N(-d_1)\\) short dayanak + \\(N(-d_2)\\) long nakit.",
       "The curve hugs 0 deep OTM and intrinsic deep ITM, smooth and above intrinsic in between. BSM is a <b>smooth interpolation</b> between the deep-ITM value (intrinsic) and the far-OTM value (zero). "
       "Reading the formula: a call = \\(N(d_1)\\) units of the (discounted) underlying + a cash borrowing of \\(N(d_2)\\) units; a put = \\(N(-d_1)\\) short underlying + \\(N(-d_2)\\) long cash."),
      {"tr": {"intu": "Opsiyon, içsel değerin keskin köşesini volatiliteyle yuvarlatılmış hali.",
              "simple": "Call = hisse × N(d1) − nakit × N(d2).",
              "sym": [["N(d_1)", "tutulan dayanak miktarı (delta)"], ["N(d_2)", "borçlanılan nakit oranı"]],
              "use": "Bir call'u 'kaldıraçlı hisse pozisyonu' olarak görmek ve replikasyonu anlamak için.",
              "hook": "'BSM köşeyi yuvarlar.'"},
       "en": {"intu": "An option is the sharp corner of intrinsic value rounded off by volatility.",
              "simple": "Call = stock × N(d1) − cash × N(d2).",
              "sym": [["N(d_1)", "units of underlying held (delta)"], ["N(d_2)", "fraction of cash borrowed"]],
              "use": "To see a call as a levered stock position and understand replication.",
              "hook": "'BSM rounds the corner.'"}}, img="callcurve"),
    C("sot-05-004", "formul", "66–67",
      ("ATM call ve put değeri için akılda hesaplanabilecek yaklaşık formül nedir? 1 yıl, σ = %30 için test et. ATM put ve call zamanla nasıl evrilir?",
       "What is the mental approximation for ATM call and put values? Test it for one year, σ = 30%. How do ATM puts and calls evolve with time?"),
      ("\\[c \\approx p \\approx 0{,}4\\,S\\,e^{(b - r)t}\\,\\sigma\\sqrt{t}\\] Taşıma ve faiz sıfırken 1 yıl, %30: yaklaşık dayanağın <b>%12</b>'si; doğrusu %11,92. Faiz etkisi yok sayılınca ATM put ve call'un zamanla evrimi <b>aynıdır</b> (Şekil 5.3 ve 5.4 özdeş).",
       "\\[c \\approx p \\approx 0.4\\,S\\,e^{(b - r)t}\\,\\sigma\\sqrt{t}\\] With zero carry and rates, one year at 30%: about <b>12%</b> of the underlying; true value 11.92%. Ignoring rates, ATM puts and calls evolve <b>identically</b> with time (Figures 5.3 and 5.4 are identical)."),
      ex=("Kontrol: \\(2N(0{,}15) - 1 = 0{,}11924\\) (Python). 0,4 sayısı \\(1/\\sqrt{2\\pi} \\approx 0{,}399\\)'dan gelir.",
          "Check: \\(2N(0.15) - 1 = 0.11924\\) (Python). The 0.4 comes from \\(1/\\sqrt{2\\pi} \\approx 0.399\\)."),
      d={"tr": {"intu": "ATM opsiyon, beklenen mutlak hareketin yaklaşık 0,4 katı eder: σ√t × S × 0,4.",
                "simple": "ATM ≈ 0,4 × S × σ × √t.",
                "sym": [["0{,}4", "\\(1/\\sqrt{2\\pi}\\) yaklaşığı"], ["\\sigma\\sqrt{t}", "vadeye kadar standart sapma"]],
                "steps": ["\\(\\sigma\\sqrt{t} = 0{,}3 \\times 1 = 0{,}3\\).", "\\(0{,}4 \\times 0{,}3 = 0{,}12\\) → %12.", "Gerçek %11,92."],
                "use": "Ekrandaki ATM fiyattan implied vol'ü kafadan tahmin etmek için: \\(\\sigma \\approx c/(0{,}4S\\sqrt{t})\\).",
                "hook": "'ATM = 0,4 σ √t S.'"},
         "en": {"intu": "An ATM option is worth about 0.4 times the expected absolute move: σ√t × S × 0.4.",
                "simple": "ATM ≈ 0.4 × S × σ × √t.",
                "sym": [["0.4", "approximately \\(1/\\sqrt{2\\pi}\\)"], ["\\sigma\\sqrt{t}", "standard deviation to expiry"]],
                "steps": ["\\(\\sigma\\sqrt{t} = 0.3 \\times 1 = 0.3\\).", "\\(0.4 \\times 0.3 = 0.12\\) → 12%.", "True 11.92%."],
                "use": "To back out implied vol in your head from an ATM price: \\(\\sigma \\approx c/(0.4S\\sqrt{t})\\).",
                "hook": "'ATM = 0.4 σ √t S.'"}}),
    C("sot-05-005", "formul", "67–68",
      ("Delta nedir? BSM call ve put deltası nedir? Put-call parity'den deltalar arasında hangi ilişki çıkar?",
       "What is delta? What are the BSM call and put deltas? What relation between them follows from put-call parity?"),
      ("Delta, opsiyon fiyatının dayanağa göre kısmi türevi ve <b>hedge oranı</b>; fiyat-dayanak grafiğindeki teğetin eğimi: \\(\\Delta \\approx (c(S_2) - c(S_1))/(S_2 - S_1)\\). "
       "\\[\\Delta_c = e^{(b - r)t}N(d_1) > 0, \\qquad \\Delta_p = -e^{(b - r)t}N(-d_1) < 0\\] Parity \\(c - p = Se^{(b - r)t} - Xe^{-rt}\\)'yi S'ye göre türetince \\(\\Delta_c - \\Delta_p = e^{(b - r)t}\\); temettüsüz hissede (b = r) \\(\\Delta_c - \\Delta_p = 1\\). Genel durumda (Amerikan dahil) çok faydalı bir yaklaşık.",
       "Delta is the partial derivative of the option price with respect to the underlying and the <b>hedge ratio</b>; the slope of the tangent on the price-spot chart: \\(\\Delta \\approx (c(S_2) - c(S_1))/(S_2 - S_1)\\). "
       "\\[\\Delta_c = e^{(b - r)t}N(d_1) > 0, \\qquad \\Delta_p = -e^{(b - r)t}N(-d_1) < 0\\] Differentiating parity \\(c - p = Se^{(b - r)t} - Xe^{-rt}\\) in S gives \\(\\Delta_c - \\Delta_p = e^{(b - r)t}\\); for a non-dividend stock (b = r) \\(\\Delta_c - \\Delta_p = 1\\). A very useful approximation in general (even for American)."),
      {"tr": {"intu": "Long call + short put = forward; forward'ın deltası 1, bu yüzden iki delta arasındaki fark 1.",
              "simple": "Call delta − put delta = 1.",
              "sym": [["\\Delta_c, \\Delta_p", "call ve put deltası"], ["e^{(b - r)t}", "taşıma düzeltmesi"]],
              "use": "Put deltasını call deltasından (ya da tersi) anında bulmak için: 0,30 delta call ↔ −0,70 delta put.",
              "hook": "'Δc − Δp = 1.'"},
       "en": {"intu": "Long call + short put = forward with delta 1, so the two deltas differ by 1.",
              "simple": "Call delta − put delta = 1.",
              "sym": [["\\Delta_c, \\Delta_p", "call and put delta"], ["e^{(b - r)t}", "carry adjustment"]],
              "use": "To get a put's delta from the call's instantly: a 0.30-delta call ↔ a −0.70-delta put.",
              "hook": "'Δc − Δp = 1.'"}}),
    C("sot-05-006", "atom", "68–70",
      ("Zaman ve volatilite arttıkça ATM call ve put deltası nasıl değişir? Limitte neden asimetri var? Delta neden en çok izlenmesi gereken greek'tir?",
       "How do ATM call and put deltas change as time and volatility rise? Why the asymmetry in the limit? Why is delta the greek to watch most?"),
      ("Faiz yok sayılınca volatilite ve \\(\\sqrt{t}\\) BSM'de hep aynı yerde: zamanı uzatmak volatiliteyi artırmakla aynı → ATM call deltası 0,5'in üstüne çıkar (100 gün ~0,53, 1 yıl ~0,56). "
       "Sonsuz zaman ya da volatilite limitinde call deltası 1'e, put deltası 0'a gider: yüksek volatilitede hisse çok yukarı gidebilir ama aşağıda <b>sıfırla sınırlı</b>; call dayanağa, put sabit strike'a benzer. "
       "Dayanak implied vol ve faizden çok daha hızlı hareket ettiği için delta en çok izlenmesi gereken greek: trader pozisyonunun deltasını sürekli izleyip hedge'i ayarlamalı; volatilite trading'inin temeli.",
       "Ignoring rates, volatility and \\(\\sqrt{t}\\) always appear together in BSM: extending time is the same as raising volatility → the ATM call delta rises above 0.5 (~0.53 at 100 days, ~0.56 at one year). "
       "In the limit of infinite time or volatility the call delta tends to 1 and the put delta to 0: at high volatility the stock can go much higher but is <b>bounded by zero</b> below; the call becomes like the underlying, the put like the fixed strike. "
       "The underlying moves much faster than implied vol or rates, so delta is the greek to watch most: a trader must constantly monitor his delta and adjust the hedge; this is the basis of volatility trading."),
      {"tr": {"intu": "Lognormal dağılım sağa çarpık: medyan forward'ın altında, bu yüzden ATM call'un ITM bitme 'ağırlığı' 0,5'ten fazla.",
              "simple": "Zaman/vol↑ → ATM call delta↑ (1'e), put delta → 0.",
              "use": "Uzun vadeli ATM opsiyonları 0,5 delta varsayıp yanlış hedge etmemek için.",
              "hook": "'Uzun vadede call hisseye, put strike'a döner.'"},
       "en": {"intu": "The lognormal is right-skewed: the median is below the forward, so the ATM call's 'weight' of finishing ITM exceeds 0.5.",
              "simple": "Time/vol↑ → ATM call delta↑ (towards 1), put delta → 0.",
              "use": "Not to mis-hedge long-dated ATM options by assuming 0.5 delta.",
              "hook": "'Long-dated, the call becomes the stock and the put the strike.'"}}),
    C("sot-05-007", "zorlayici", "70–71",
      ("Call deltası opsiyonun ITM bitme olasılığı mıdır? \\(N(d_2)\\) nedir? Neden \\(N(d_1) > N(d_2)\\) olmak zorunda?",
       "Is a call's delta the probability of finishing in the money? What is \\(N(d_2)\\)? Why must \\(N(d_1) > N(d_2)\\)?"),
      ("<b>Hayır.</b> Delta matematiksel olarak olasılık gibi davranır ama temiz bir finansal yorumu yok. \\(N(d_2)\\), opsiyonun <b>risk-nötr dünyada</b> ITM bitme olasılığıdır (\\(\\ln S_T > \\ln X\\)). Gerçek dünya olasılığı dayanağın drift'ini içerir; drift'i bu kadar iyi tahmin edebilseydik opsiyondan daha kolay yollarla para kazanırdık. "
       "Yüksek deltalı call'un ITM bitme şansı daha yüksektir ama sayılar bir şey söylemez. İndirgemeleri yok sayınca delta = \\(N(d_2)\\) olsaydı \\(c = \\text{olasılık} \\times (S - X)\\) yazılırdı → negatif değer çıkabilir, imkânsız. "
       "Bu formül tüm belirsizliğin kullanılıp kullanılmamakta olduğunu ve ne alacağımızı tam bildiğimizi varsayar (binary opsiyonlar için doğru). Genelde hem bir şey alıp almayacağımız (\\(N(d_2)\\)) hem ne alacağımız (\\(N(d_1)\\)) belirsiz.",
       "<b>No.</b> Delta behaves mathematically like a probability but has no clean financial interpretation. \\(N(d_2)\\) is the probability of finishing ITM <b>in the risk-neutral world</b> (\\(\\ln S_T > \\ln X\\)). The real-world probability involves the drift; if we were that good at forecasting drift we'd find easier ways to make money. "
       "A higher-delta call has a greater chance of finishing ITM, but the numbers tell us nothing. Ignoring discounting, if delta were \\(N(d_2)\\) we could write \\(c = \\text{probability} \\times (S - X)\\) → possibly negative, impossible. "
       "That formula assumes all uncertainty is in whether we exercise and that we know exactly what we get (true for binaries). In general we're uncertain both whether we get anything (\\(N(d_2)\\)) and what we get (\\(N(d_1)\\))."),
      {"tr": {"intu": "N(d2) 'ödeme olur mu?', N(d1) 'olursa ne kadar büyük?' sorusunu da içerir.",
              "simple": "Delta ≠ olasılık; N(d2) = risk-nötr ITM olasılığı; N(d1) > N(d2).",
              "use": "'30 delta = %30 olasılık' kısayolunun sınırını bilmek için; sadece kaba bir sıralama aracı.",
              "hook": "'Delta olasılık değil; N(d2) risk-nötr olasılık.'"},
       "en": {"intu": "N(d2) answers 'will it pay?'; N(d1) also includes 'how big if it does?'.",
              "simple": "Delta ≠ probability; N(d2) = risk-neutral ITM probability; N(d1) > N(d2).",
              "use": "To know the limits of the '30 delta = 30% chance' shortcut; it is only a rough ranking.",
              "hook": "'Delta isn't a probability; N(d2) is the risk-neutral one.'"}}),
    C("sot-05-008", "formul", "71",
      ("ATM delta için yaklaşık formül nedir? 1 yıl, %30 için test et. Daha da kaba yaklaşık nedir?",
       "What is the approximation for ATM deltas? Test it for one year at 30%. What is an even rougher approximation?"),
      ("ATM değer yaklaşığını türetince: \\[\\Delta_c \\approx e^{(b - r)t}(0{,}5 + 0{,}2\\sigma\\sqrt{t}), \\qquad \\Delta_p \\approx e^{(b - r)t}(0{,}2\\sigma\\sqrt{t} - 0{,}5)\\] "
       "1 yıl, %30: call 0,56, put −0,44; doğruları 0,5596 ve −0,4403. Daha kaba: ATM call 0,5, put −0,5.",
       "Differentiating the ATM value approximation: \\[\\Delta_c \\approx e^{(b - r)t}(0.5 + 0.2\\sigma\\sqrt{t}), \\qquad \\Delta_p \\approx e^{(b - r)t}(0.2\\sigma\\sqrt{t} - 0.5)\\] "
       "One year, 30%: call 0.56, put −0.44; true 0.5596 and −0.4403. Rougher: ATM call 0.5, put −0.5."),
      ex=("Kitap bu yaklaşığın kaynağını 'eşitlik 6.4' diye verir; kastedilen 5.4 (ATM değer yaklaşığı). Kitap put'un doğru değerini işaretsiz '0,44032' yazar; doğrusu −0,4403 (Python ile kontrol).",
          "The book cites 'equations 6.4'; it means 5.4 (the ATM value approximation). It writes the put's true value unsigned as '0.44032'; it is −0.4403 (checked in Python)."),
      d={"tr": {"intu": "ATM delta 0,5'ten volatilite ve zamanla orantılı olarak sapar.",
                "simple": "ATM call delta ≈ 0,5 + 0,2σ√t.",
                "steps": ["\\(0{,}2 \\times 0{,}3 \\times 1 = 0{,}06\\).", "Call: \\(0{,}5 + 0{,}06 = 0{,}56\\).", "Put: \\(0{,}06 - 0{,}5 = -0{,}44\\)."],
                "use": "Hedge miktarını ekrana bakmadan hızlı kontrol etmek için.",
                "hook": "'0,5 + 0,2σ√t.'"},
         "en": {"intu": "The ATM delta moves away from 0.5 in proportion to volatility and time.",
                "simple": "ATM call delta ≈ 0.5 + 0.2σ√t.",
                "steps": ["\\(0.2 \\times 0.3 \\times 1 = 0.06\\).", "Call: \\(0.5 + 0.06 = 0.56\\).", "Put: \\(0.06 - 0.5 = -0.44\\)."],
                "use": "To sanity-check hedge size without a screen.",
                "hook": "'0.5 + 0.2σ√t.'"}}),
    C("sot-05-009", "formul", "72 (Şekil 5.10)",
      ("Gamma nedir, BSM formülü nedir? Gamma'nın dayanağa göre şekli nasıldır ve neden simetrik değildir? Maksimumu nerede?",
       "What is gamma and its BSM formula? What shape does gamma have against spot, and why isn't it symmetric? Where is its maximum?"),
      ("Gamma deltanın dayanağa göre kısmi türevi; call ve put için aynı, her zaman pozitif: \\[\\Gamma = \\frac{e^{(b - r)t}\\,n(d_1)}{S\\sigma\\sqrt{t}}\\] ATM civarında yüksek, kabaca normal dağılım şeklinde; "
       "S ile ölçeklendiği için ATM'ye göre simetrik değil (gamma, dayanaktaki <b>mutlak</b> bir hareket için delta değişimi). Maksimum tam ATM'de değil: \\[S_{max} = X\\exp\\left[-\\left(b + \\tfrac{3\\sigma^2}{2}\\right)t\\right]\\] "
       "Şekil 5.10 parametrelerinde 96,37. Kısa vade ya da düşük volatilitede 'gamma ATM'de en yüksek' işe yarar bir yaklaşık.",
       "Gamma is the partial derivative of delta with respect to the underlying; the same for calls and puts and always positive: \\[\\Gamma = \\frac{e^{(b - r)t}\\,n(d_1)}{S\\sigma\\sqrt{t}}\\] High around ATM, roughly normally shaped; "
       "not symmetric about ATM because it is scaled by S (gamma is the delta change for an <b>absolute</b> move). The maximum is not exactly ATM: \\[S_{max} = X\\exp\\left[-\\left(b + \\tfrac{3\\sigma^2}{2}\\right)t\\right]\\] "
       "96.37 for Figure 5.10's parameters. For short times or low vols 'gamma peaks ATM' is a workable approximation."),
      ex=("Kontrol: \\(100\\exp(-1{,}5 \\times 0{,}09 \\times 100/365) = 96{,}37\\) (Python).", "Check: \\(100\\exp(-1.5 \\times 0.09 \\times 100/365) = 96.37\\) (Python)."),
      d={"tr": {"intu": "Gamma, deltanın en hızlı değiştiği yeri gösterir: strike civarı.",
                "simple": "Gamma = deltanın eğimi; ATM'nin biraz altında zirve.",
                "sym": [["n(\\cdot)", "standart normal yoğunluk"], ["S\\sigma\\sqrt{t}", "dolar cinsinden beklenen hareket ölçeği"]],
                "use": "Hedge ayarı sıklığını ve gamma riskinin hangi fiyat bölgesinde yoğunlaştığını bilmek için.",
                "hook": "'Gamma strike'ın biraz altında tepe yapar.'"},
         "en": {"intu": "Gamma shows where delta changes fastest: around the strike.",
                "simple": "Gamma = delta's slope; peaks slightly below ATM.",
                "sym": [["n(\\cdot)", "standard normal density"], ["S\\sigma\\sqrt{t}", "dollar scale of the expected move"]],
                "use": "To know hedge-rebalancing frequency and where gamma risk concentrates.",
                "hook": "'Gamma peaks just below the strike.'"}}, img="gammacurve"),
    C("sot-05-010", "atom", "72–74 (Şekil 5.11)",
      ("Çok uzun vadeli (10.000 gün) bir opsiyonda gamma'nın tepesi neden 2,48'e kayar ve bu neden yanıltıcı? Göreli (relative) gamma nedir?",
       "For a very long-dated option (10,000 days), why does gamma's peak move to 2.48, and why is that misleading? What is relative gamma?"),
      ("Uzun vade ya da yüksek volatilitede formüldeki üs büyür ve tepe sıfıra doğru çekilir: çok OTM bir opsiyonun gamma'sı sorun yaratabilir. Ama dayanak 2,48'de olsaydı gamma riski <b>abartırdı</b>: gamma 1$'lık mutlak harekete göre; "
       "2,48'de 1$ %40 hareket, 100'deki 1$'dan çok farklı büyüklükte bir olay. Çözüm <b>göreli gamma</b>: \\[\\Gamma_r = \\Gamma S = \\frac{e^{(b - r)t}\\,n(d_1)}{\\sigma\\sqrt{t}}\\] "
       "Farklı hisseler arasında gamma karşılaştırmak için de daha faydalı; yoksa fiyatı yüksek hisse, diğer her şey aynıyken hep daha az gammalı görünür.",
       "With long times or high vols the exponent grows and the peak is pulled towards zero: the gamma of far-OTM options can be problematic. But at an underlying of 2.48 gamma would <b>overstate</b> risk: it is per $1 absolute move; "
       "at 2.48 a $1 move is 40%, a very different event from $1 at 100. The fix is <b>relative gamma</b>: \\[\\Gamma_r = \\Gamma S = \\frac{e^{(b - r)t}\\,n(d_1)}{\\sigma\\sqrt{t}}\\] "
       "Also better for comparing gamma across stocks; otherwise the higher-priced stock always looks to have less gamma."),
      {"tr": {"intu": "Riski yüzde hareketle ölç, dolar hareketle değil.",
              "simple": "Göreli gamma = Γ × S: %1 hareketteki delta değişimi ölçeği.",
              "use": "Farklı fiyat seviyelerindeki VİOP pay opsiyonlarının gamma riskini aynı birimde toplamak için.",
              "hook": "'Gamma'yı S ile çarp, karşılaştırılabilir yap.'"},
       "en": {"intu": "Measure risk in percentage moves, not dollar moves.",
              "simple": "Relative gamma = Γ × S: delta change per percentage move scale.",
              "use": "To aggregate gamma risk across stock options at different price levels in one unit.",
              "hook": "'Multiply gamma by S to compare.'"}}),
    C("sot-05-011", "atom", "74",
      ("Gamma neden opsiyonun 'opsiyonalitesinin' ölçüsüdür? Vade yaklaşırken OTM, ITM ve ATM opsiyonların gamma'sı nasıl değişir?",
       "Why is gamma a measure of an option's 'optionality'? How does gamma change for OTM, ITM and ATM options as expiry nears?"),
      ("Opsiyonlar doğrusal olmayan araçlar; gamma deltanın değişim hızı olarak bu doğrusal olmamanın ölçüsü. Vadeye yakın: <b>çok OTM</b> opsiyon değersiz ve öyle kalması muhtemel → delta 0 ve sabit → gamma 0. "
       "<b>Derin ITM</b> dayanak gibi davranır → delta ≈ 1 ve sabit → gamma 0. <b>ATM</b>: strike geçildikçe delta 0 ile 1 arasında hızla değişir → gamma vadeye yaklaştıkça <b>çok büyür</b> (Şekil 5.12–5.13).",
       "Options are nonlinear; gamma, the rate of change of delta, measures that nonlinearity. Near expiry: a <b>far OTM</b> option is worthless and likely to stay so → delta 0 and stable → gamma 0. "
       "<b>Deep ITM</b> behaves like the underlying → delta ≈ 1 and stable → gamma 0. <b>ATM</b>: delta flips between 0 and 1 as the strike is crossed → gamma becomes <b>very large</b> near expiry (Figures 5.12–5.13)."),
      {"tr": {"intu": "Vadede ATM opsiyon bir 'ya hep ya hiç' anahtarına dönüşür; anahtarın eğimi sonsuza gider.",
              "simple": "Vadeye yakın: OTM/ITM gamma → 0, ATM gamma → çok büyük.",
              "use": "Vade haftasında ATM short opsiyon pozisyonlarının neden tehlikeli olduğunu anlamak için (Bölüm 12).",
              "hook": "'Vadede ATM gamma patlar.'"},
       "en": {"intu": "At expiry an ATM option becomes an all-or-nothing switch; the switch's slope goes to infinity.",
              "simple": "Near expiry: OTM/ITM gamma → 0, ATM gamma → huge.",
              "use": "To see why short ATM options are dangerous in expiry week (Ch. 12).",
              "hook": "'At expiry, ATM gamma explodes.'"}}),
    C("sot-05-012", "varyasyon", "74–76",
      ("Gamma scalping örneği: 1.000 adet 100 strike, 100 günlük ATM call (σ = %30, faiz 0), delta 0,531; 53.100 hisse açığa satılır. Dayanak 105'e çıkarsa (call 9,22) ve 95'e düşerse (call 3,92) K/Z nedir? Neden ikisi de kâr?",
       "Gamma-scalping example: 1,000 of the 100-strike, 100-day ATM calls (σ = 30%, zero rates), delta 0.531; short 53,100 shares. What is the P/L if spot goes to 105 (call 9.22) and to 95 (call 3.92)? Why are both profits?"),
      ("Yukarı: \\(100{.}000 \\times (9{,}22 - c_0) - 53{.}100 \\times 5\\); aşağı: \\(100{.}000 \\times (3{,}92 - c_0) + 53{.}100 \\times 5\\). Pozisyon hedge'li başladı ama gamma yüzünden hedge bozuldu: hangi yöne gidilirse gidilsin <b>yeterli hisse taşımıyorduk</b> "
       "(delta teğeti fiyatla değişir). 105'te delta 0,651 → yeniden nötr olmak için 12.000 hisse daha satılır. Aşağı harekette daha çok kazanılır çünkü gamma <b>strike'ın altında daha büyük</b>: delta daha çok değişir ve bu lehimize. Long gamma → dayanak hareketleri para kazandırır.",
       "Up: \\(100{,}000 \\times (9.22 - c_0) - 53{,}100 \\times 5\\); down: \\(100{,}000 \\times (3.92 - c_0) + 53{,}100 \\times 5\\). The position started hedged, but gamma unhedged it: whichever way the market moved we <b>weren't carrying enough stock</b> "
       "(the delta tangent changes with price). At 105 the delta is 0.651 → sell 12,000 more shares to be neutral again. We make more on the down move because gamma is <b>larger below the strike</b>: delta changes more, in our favor. Long gamma → moves make money."),
      ex=("Kitap başlangıç call fiyatını 6,53$ verir ve K/Z'yi 3.500$ (yukarı) ve 4.500$ (aşağı) bulur. Python ile BSM: aynı girdilerle call 6,26$ (105'te 9,22 ve 95'te 3,92 ile delta 0,531 doğru). 6,26 ile K/Z ≈ 30.700$ ve 31.700$; "
          "bu, \\(\\tfrac12\\Gamma(\\Delta S)^2 \\times 100{.}000 \\approx 31{.}600\\$\\) gamma yaklaşığıyla tutarlı. Sonuç (iki yönde kâr, aşağıda daha çok) değişmez.",
          "The book gives the initial call price as $6.53 and P/Ls of $3,500 (up) and $4,500 (down). BSM in Python: with the same inputs the call is $6.26 (9.22 at 105, 3.92 at 95 and delta 0.531 are right). With 6.26 the P/Ls are ≈ $30,700 and $31,700, "
          "consistent with the gamma approximation \\(\\tfrac12\\Gamma(\\Delta S)^2 \\times 100{,}000 \\approx \\$31,600\\). The conclusion (profit both ways, more on the downside) is unchanged."),
      d={"tr": {"intu": "Long gamma'da hedge'in her zaman 'geride kalır': yükselişte az short'sun, düşüşte fazla short'sun; ikisi de lehine.",
                "simple": "Hedge'li long call: yukarı da aşağı da kazanır.",
                "sym": [["c_0", "başlangıç call fiyatı"], ["53{.}100", "0,531 × 1.000 × 100 hisse"]],
                "steps": ["Yukarı opsiyon K/Z: \\(100{.}000 \\times (9{,}22 - 6{,}26) = 296{.}000\\).", "Hisse K/Z: \\(-53{.}100 \\times 5 = -265{.}500\\).", "Net ≈ +30.500 (yuvarlamayla ≈ 30.700).", "Aşağıda: \\(-234{.}000 + 265{.}500 = +31{.}500\\) (≈ 31.700)."],
                "use": "Gamma scalping'in mekanizmasını sayılarla görmek; yeniden hedge ile kâr kilitlemek için.",
                "hook": "'Long gamma: her hareket kazandırır.'"},
         "en": {"intu": "Long gamma, your hedge always lags: short too little on rallies, too much on drops; both in your favor.",
                "simple": "A hedged long call gains up and down.",
                "sym": [["c_0", "initial call price"], ["53{,}100", "0.531 × 1,000 × 100 shares"]],
                "steps": ["Option P/L up: \\(100{,}000 \\times (9.22 - 6.26) = 296{,}000\\).", "Stock P/L: \\(-53{,}100 \\times 5 = -265{,}500\\).", "Net ≈ +30,500 (≈ 30,700 unrounded).", "Down: \\(-234{,}000 + 265{,}500 = +31{,}500\\) (≈ 31,700)."],
                "use": "To see the mechanics of gamma scalping in numbers and lock gains by rehedging.",
                "hook": "'Long gamma: every move pays.'"}}),
    C("sot-05-013", "formul", "76–77",
      ("Herkes neden sürekli long gamma (opsiyon sahibi) olmuyor? Theta nedir, BSM formülü nedir, nasıl normalize edilir? Theta neden ATM'de en büyük?",
       "Why isn't everyone long gamma (owning options) all the time? What is theta, its BSM formula and normalization? Why is theta largest ATM?"),
      ("Çünkü gamma'nın bir maliyeti var: <b>theta</b>. Theta, opsiyon değerinin zamana göre türevinin negatifi: "
       "\\[\\theta_c = -\\frac{S\\sigma e^{(b - r)t}n(d_1)}{2\\sqrt{t}} - (b - r)Se^{(b - r)t}N(d_1) - rXe^{-rt}N(d_2)\\] "
       "\\[\\theta_p = -\\frac{S\\sigma e^{(b - r)t}n(d_1)}{2\\sqrt{t}} + (b - r)Se^{(b - r)t}N(-d_1) + rXe^{-rt}N(-d_2)\\] Günlük değişim için ham theta 365'e bölünür. "
       "ATM opsiyonların volatilite değeri hepsinden büyük, ama vadede hiçbirinin volatilite değeri kalmaz → tutarlı olması için ATM'ler kanatlardan <b>daha hızlı erimeli</b>. Hisse opsiyonlarında (b = r) minimum ATM'nin biraz üstünde: \\(S = X\\exp[(r + 3\\sigma^2/2)t]\\).",
       "Because gamma has a cost: <b>theta</b>. Theta is minus the partial derivative of option value with respect to time: "
       "\\[\\theta_c = -\\frac{S\\sigma e^{(b - r)t}n(d_1)}{2\\sqrt{t}} - (b - r)Se^{(b - r)t}N(d_1) - rXe^{-rt}N(d_2)\\] "
       "\\[\\theta_p = -\\frac{S\\sigma e^{(b - r)t}n(d_1)}{2\\sqrt{t}} + (b - r)Se^{(b - r)t}N(-d_1) + rXe^{-rt}N(-d_2)\\] Divide raw theta by 365 for a daily figure. "
       "ATM options have the most volatility value, but at expiry none has any → for consistency ATMs must <b>decay faster</b> than the wings. For stock options (b = r) the minimum is just above ATM: \\(S = X\\exp[(r + 3\\sigma^2/2)t]\\)."),
      {"tr": {"intu": "En çok zaman değeri olan, en hızlı kaybeder; vadede herkes sıfır zaman değerinde buluşur.",
              "simple": "Theta = zamanın bedeli; ATM'de en büyük.",
              "sym": [["\\theta", "zamana göre değer değişimi (negatif işaretle)"], ["365", "günlük theta için bölen"]],
              "use": "Günlük K/Z beklentisini ve 'gamma için ne kadar ödüyorum' sorusunu hesaplamak için.",
              "hook": "'Gamma ister misin? Theta öde.'"},
       "en": {"intu": "Whoever has the most time value loses it fastest; at expiry everyone meets at zero time value.",
              "simple": "Theta = the price of time; largest ATM.",
              "sym": [["\\theta", "value change with time (sign-flipped)"], ["365", "divisor for daily theta"]],
              "use": "To compute expected daily P/L and 'how much am I paying for gamma'.",
              "hook": "'Want gamma? Pay theta.'"}}),
    C("sot-05-014", "denklem", "77–78",
      ("Theta formüllerindeki ikinci ve üçüncü terimler ne anlama gelir? Put-call parity'den \\(\\theta_c - \\theta_p\\) nedir?",
       "What do the second and third terms of the theta formulas mean? From put-call parity, what is \\(\\theta_c - \\theta_p\\)?"),
      ("Parity'yi zamana göre türetince (ya da 5.16b'yi 5.16a'dan çıkarınca): \\[\\theta_c - \\theta_p = (b - r)Se^{(b - r)t} + rXe^{-rt}\\] Long call/short put'un volatilite riski yok ama zamana bağlılığı var ve bu tamamen <b>taşıma</b>: "
       "ilk terim dayanağın taşıması, ikincisi strike değerinin taşıması. Theta formüllerindeki ikinci terim bu taşımayı deltaya göre, üçüncü terim ITM bitme olasılığına göre call ve put'a <b>orantılı dağıtır</b>.",
       "Differentiating parity in time (or subtracting 5.16b from 5.16a): \\[\\theta_c - \\theta_p = (b - r)Se^{(b - r)t} + rXe^{-rt}\\] A long call/short put has no volatility exposure but does have time dependence, which is purely <b>carry</b>: "
       "the first term is carry on the underlying, the second carry on the strike. The second and third theta terms <b>allocate</b> this carry to the call and put in proportion to delta and to the probability of finishing ITM."),
      {"tr": {"intu": "Sentetik forward'ın 'theta'sı volatilite erimesi değil, faiz/taşıma.",
              "simple": "θc − θp = taşıma (dayanak + strike).",
              "use": "Theta'yı volatilite erimesi ve taşıma bileşenlerine ayırmak için.",
              "hook": "'Call − put theta = sadece taşıma.'"},
       "en": {"intu": "A synthetic forward's 'theta' is not volatility decay but interest/carry.",
              "simple": "θc − θp = carry (underlying + strike).",
              "use": "To split theta into volatility decay and carry components.",
              "hook": "'Call minus put theta = pure carry.'"}}),
    C("sot-05-015", "formul", "78",
      ("Trader'lar theta'yı neden yanlış yorumlar? 'Modified/volatility/driftless theta' nedir? Volatilite gamma'sı ile volatilite theta'sı arasındaki ilişki nedir?",
       "Why do traders misread theta? What is 'modified/volatility/driftless theta'? What is the relation between volatility gamma and volatility theta?"),
      ("Trader'lar theta'yı pozisyonun her gün 'kanadığı' para sanır; theta ne eksik ne fazla, sadece fiyatın zamana göre kısmi türevi. İki taşıma terimi ve iskonto faktörü çıkarılınca trader'ın aradığına uygun bir greek kalır: "
       "\\[\\theta_c = \\theta_p = -\\frac{S\\sigma\\,n(d_1)}{2\\sqrt{t}}\\] Minimumu \\(S = X\\exp[(\\sigma^2/2 - b)t]\\)'de. Gamma'daki taşıma terimleri de yok sayılınca: \\[\\Gamma = -\\frac{2\\theta}{S^2\\sigma^2}\\] "
       "Long gamma'nın faydası istiyorsan bedelini theta erimesiyle ödersin.",
       "Traders think of theta as what their position bleeds each day; it is no more and no less than the partial derivative with respect to time. Remove the two carry terms and the discount factor to get a greek closer to what traders want: "
       "\\[\\theta_c = \\theta_p = -\\frac{S\\sigma\\,n(d_1)}{2\\sqrt{t}}\\] Its minimum is at \\(S = X\\exp[(\\sigma^2/2 - b)t]\\). Ignoring carry in gamma too: \\[\\Gamma = -\\frac{2\\theta}{S^2\\sigma^2}\\] "
       "If you want the benefits of long gamma, you pay for it in theta decay."),
      ex=("Kitapta minimum noktası '\\(X\\exp(-b\\,\\sigma^2/2\\,t)\\)' biçiminde bozuk dizilmiş; \\(S\\,n(d_1)\\) ifadesinin maksimumundan çıkan doğru biçim \\(X\\exp[(\\sigma^2/2 - b)t]\\) (vega maksimumuyla aynı nokta).",
          "The book's minimum location is garbled as '\\(X\\exp(-b\\,\\sigma^2/2\\,t)\\)'; maximizing \\(S\\,n(d_1)\\) gives \\(X\\exp[(\\sigma^2/2 - b)t]\\) (the same point as vega's maximum)."),
      d={"tr": {"intu": "Gamma ve theta aynı paranın iki yüzü: biri oynaklıktan kazanç, diğeri o kazancın abonelik ücreti.",
                "simple": "Volatilite theta'sı = −½SσN'(d1)/√t; Γ = −2θ/(S²σ²).",
                "sym": [["\\theta", "taşımasız (volatilite) theta"], ["\\Gamma", "taşımasız gamma"]],
                "use": "Bir opsiyon pozisyonunun 'gamma/theta oranı'nı değerlendirmek için.",
                "hook": "'Γ = −2θ/(S²σ²).'"},
         "en": {"intu": "Gamma and theta are two sides of one coin: one is the gain from movement, the other its subscription fee.",
                "simple": "Volatility theta = −½SσN'(d1)/√t; Γ = −2θ/(S²σ²).",
                "sym": [["\\theta", "carry-free (volatility) theta"], ["\\Gamma", "carry-free gamma"]],
                "use": "To assess a position's gamma/theta ratio.",
                "hook": "'Γ = −2θ/(S²σ²).'"}}),
    C("sot-05-016", "formul", "78–80",
      ("Delta-hedge'li bir pozisyonun 'breakeven' hareketi nedir? Günlük K/Z'yi gamma ve theta ile yaz ve breakeven koşulunu türet.",
       "What is the 'breakeven' move of a delta-hedged position? Write daily P/L in terms of gamma and theta and derive the breakeven condition."),
      ("Breakeven: K/Z'nin sıfır olması için dayanağın ne kadar hareket etmesi gerektiği. Hedge'li ve volatilite değişmezken BSM'den: \\(\\tfrac12\\sigma^2S^2\\Gamma + \\theta = 0\\), ya da \\(\\tfrac12(\\delta S)^2\\Gamma + \\theta = 0\\): theta ve gamma birbirini götürür (ortalamada; her gün tam tutmaz). "
       "\\[P/L = \\tfrac12\\Gamma(\\delta S)^2 + \\theta\\,\\delta t = \\tfrac12\\Gamma S^2\\left[\\left(\\frac{\\delta S}{S}\\right)^2 - \\sigma^2_{implied}\\,\\delta t\\right]\\] "
       "Breakeven: günlük getirinin karesi = günlük implied varyans: \\[\\frac{\\delta S}{S} = \\sigma_{implied}\\sqrt{\\delta t}\\]",
       "Breakeven: how far the underlying must move for zero P/L. Hedged, with unchanged volatility, BSM gives \\(\\tfrac12\\sigma^2S^2\\Gamma + \\theta = 0\\), or \\(\\tfrac12(\\delta S)^2\\Gamma + \\theta = 0\\): theta and gamma cancel (on average; not exactly any given day). "
       "\\[P/L = \\tfrac12\\Gamma(\\delta S)^2 + \\theta\\,\\delta t = \\tfrac12\\Gamma S^2\\left[\\left(\\frac{\\delta S}{S}\\right)^2 - \\sigma^2_{implied}\\,\\delta t\\right]\\] "
       "Breakeven: squared daily return = daily implied variance: \\[\\frac{\\delta S}{S} = \\sigma_{implied}\\sqrt{\\delta t}\\]"),
      ex=("Kitapta 5.22 '\\(+r(C - \\Delta S)\\)' ile yazılmış; Bölüm 4'teki türetmeyle tutarlı işaret '\\(-r(C - \\Delta S)\\)'. Breakeven sonucu etkilenmez.",
          "The book writes 5.22 with '\\(+r(C - \\Delta S)\\)'; the sign consistent with Chapter 4's derivation is '\\(-r(C - \\Delta S)\\)'. The breakeven result is unaffected."),
      d={"tr": {"intu": "Günlük hareketin karesi implied varyansı geçerse long gamma kazanır, geçmezse theta kazanır.",
                "simple": "Breakeven günlük hareket = σ_implied × √(1/365) (ya da 1/252).",
                "sym": [["\\delta S/S", "günlük getiri"], ["\\sigma_{implied}\\sqrt{\\delta t}", "günlük implied standart sapma"]],
                "steps": ["\\(\\theta = -\\tfrac12\\Gamma S^2\\sigma^2\\) (gamma-theta ilişkisi).", "\\(P/L = \\tfrac12\\Gamma(\\delta S)^2 - \\tfrac12\\Gamma S^2\\sigma^2\\delta t\\).", "\\(P/L = 0\\) ⇔ \\((\\delta S/S)^2 = \\sigma^2\\delta t\\).", "Örnek: %32 implied → \\(0{,}32/16 = \\%2\\) günlük (252 gün)."],
                "use": "Bir opsiyon pozisyonu için 'bugün dayanak %kaç oynarsa başa baş?' sorusunu kafadan cevaplamak için.",
                "hook": "'Breakeven = σ√δt; vol/16 kuralı.'"},
         "en": {"intu": "If the squared daily move beats implied variance, long gamma wins; otherwise theta wins.",
                "simple": "Breakeven daily move = σ_implied × √(1/365) (or 1/252).",
                "sym": [["\\delta S/S", "daily return"], ["\\sigma_{implied}\\sqrt{\\delta t}", "daily implied std. dev."]],
                "steps": ["\\(\\theta = -\\tfrac12\\Gamma S^2\\sigma^2\\) (gamma-theta relation).", "\\(P/L = \\tfrac12\\Gamma(\\delta S)^2 - \\tfrac12\\Gamma S^2\\sigma^2\\delta t\\).", "\\(P/L = 0\\) ⇔ \\((\\delta S/S)^2 = \\sigma^2\\delta t\\).", "Example: 32% implied → \\(0.32/16 = 2\\%\\) daily (252 days)."],
                "use": "To answer 'how much must it move today to break even?' in your head.",
                "hook": "'Breakeven = σ√δt; the vol/16 rule.'"}}),
    C("sot-05-017", "formul", "80",
      ("Vega nedir, BSM formülü nedir ve diğer greek'lerden karakter olarak neden farklıdır? Nasıl ölçeklenir, maksimumu nerede?",
       "What is vega, its BSM formula, and why is it different in character from the other greeks? How is it scaled, and where is its maximum?"),
      ("Opsiyon değerinin <b>implied volatiliteye</b> göre kısmi türevi; call ve put için aynı: \\[\\text{Vega} = Se^{(b - r)t}\\,n(d_1)\\sqrt{t}\\] Diğer greek'ler <b>değişkenlere</b> göre türevdi; vega bir <b>parametreye</b> göre türev. "
       "BSM gerçekten doğru olsaydı implied volatilite sabit olurdu ve bu greek tanımlanamazdı bile; pratikte çok önemli bir risk sayısı. Genelde 1 vol puanı değişim için dolar değişimi: ham vega 100'e bölünür. Maksimum: \\(S = X\\exp[(-b + \\sigma^2/2)t]\\).",
       "The partial derivative of option value with respect to <b>implied volatility</b>; the same for calls and puts: \\[\\text{Vega} = Se^{(b - r)t}\\,n(d_1)\\sqrt{t}\\] The other greeks were derivatives with respect to <b>variables</b>; vega is with respect to a <b>parameter</b>. "
       "If BSM were correct, implied volatility would be constant and this greek couldn't even be defined; in practice it is a very important risk number. Usually scaled to the dollar change per one vol point: divide raw vega by 100. Maximum: \\(S = X\\exp[(-b + \\sigma^2/2)t]\\)."),
      {"tr": {"intu": "Modelde sabit olan şeyin değişmesine karşı duyarlılık: modelin kendi kusurunu ölçen greek.",
              "simple": "Vega = 1 vol puanı başına fiyat değişimi.",
              "sym": [["n(d_1)", "standart normal yoğunluk"], ["\\sqrt{t}", "vade etkisi"]],
              "use": "Implied vol değişimine karşı pozisyon riskini ölçmek ve vol trade'lerinin büyüklüğünü ayarlamak için.",
              "hook": "'Vega: modelin sabitinin hareketi.'"},
       "en": {"intu": "Sensitivity to a change in something the model holds constant: the greek that measures the model's own flaw.",
              "simple": "Vega = price change per vol point.",
              "sym": [["n(d_1)", "standard normal density"], ["\\sqrt{t}", "time effect"]],
              "use": "To measure position risk to implied vol moves and size vol trades.",
              "hook": "'Vega: the model's constant moving.'"}}),
    C("sot-05-018", "formul", "80–81",
      ("Vega ile gamma arasındaki ilişki nedir? Vega ve gamma vadeye göre nasıl davranır? Trader'lar 'gamma almak' ve 'vega almak' derken neyi kastediyor?",
       "What is the relationship between vega and gamma? How do vega and gamma behave with time to expiry? What do traders mean by 'buying gamma' and 'buying vega'?"),
      ("\\[\\text{Vega} = \\sigma S^2 t\\,\\Gamma\\] (volatilite trading'inin temeli; Bölüm 11). Volatilitenin ortaya çıkması için zaman gerektiğinden vega vadeyle <b>artar</b> (Şekil 5.16); ATM gamma ise vade yaklaştıkça artar (Şekil 5.13). "
       "Uzun vadeli opsiyonlar vegaya, kısa vadeliler gamma'ya daha duyarlı → kısa vadeli opsiyon alan 'gamma alıyor', uzun vadeli alan 'vega alıyor' der.",
       "\\[\\text{Vega} = \\sigma S^2 t\\,\\Gamma\\] (the basis of volatility trading; Ch. 11). Volatility needs time to act, so vega <b>increases</b> with time to expiry (Figure 5.16), while ATM gamma rises as expiry approaches (Figure 5.13). "
       "Long-dated options are more sensitive to vega, short-dated to gamma → buying short-dated options is 'buying gamma', long-dated is 'buying vega'."),
      {"tr": {"intu": "Gamma 'bugünkü hareketten' kazanç, vega 'gelecekteki vol beklentisinden' kazanç; zaman bu iki riski ayırır.",
              "simple": "Kısa vade = gamma ürünü, uzun vade = vega ürünü.",
              "sym": [["\\sigma S^2 t", "gamma'yı vegaya çeviren çarpan"]],
              "use": "Bir vol görüşünü doğru vadeyle ifade etmek için: gerçekleşen vol → kısa vade, implied vol seviyesi → uzun vade.",
              "hook": "'Kısa gamma, uzun vega.'"},
       "en": {"intu": "Gamma earns from today's movement, vega from the future vol expectation; time separates the two risks.",
              "simple": "Short-dated = gamma product, long-dated = vega product.",
              "sym": [["\\sigma S^2 t", "factor converting gamma into vega"]],
              "use": "To express a vol view with the right expiry: realized vol → short-dated, implied vol level → long-dated.",
              "hook": "'Short gamma, long vega.'"}}),
    C("sot-05-019", "formul", "81–82",
      ("Farklı vadelerdeki vegaları neden doğrudan toplamamak gerekir? İki ağırlıklandırma yöntemi nedir? 6 aylık bir opsiyonun 3 aylığa göre ağırlığı nedir?",
       "Why shouldn't vegas across expiries simply be added? What are the two weighting methods? What weight does a six-month option get relative to a three-month?"),
      ("Tüm implied volatiliteler aynı miktarda hareket etmez: uzun vadelilerin implied vol'leri kısa vadelilerden çok daha az oynaktır; değişken beklenen vol'deki belirli bir vega tutarı çok daha risklidir. "
       "(1) <b>Teorik</b>: baz vade seç (genelde 2. ya da 3. vade), diğer vegaları \\[w_i = \\sqrt{\\frac{T_{base}}{T_i}}\\] ile çarp; 6 aylık, 3 aylığa göre \\(\\sqrt{3/6} = 0{,}71\\). "
       "(2) <b>Ampirik</b>: implied vol'lerin gözlenen volatilitesine göre; daha iyi olabilir ama daha çok veri ve güncelleme ister, ağırlıkların örnekleme hatasının düşük ve kalıcı olduğunu varsayar. Sinclair çoğu durumda ilkini seçer.",
       "Implied vols don't all move by the same amount: long-dated implied vols are much less volatile than short-dated; a given dollar vega is far riskier where vol is changeable. "
       "(1) <b>Theoretical</b>: pick a base expiry (often the 2nd or 3rd) and multiply the other vegas by \\[w_i = \\sqrt{\\frac{T_{base}}{T_i}}\\] six-month vs three-month: \\(\\sqrt{3/6} = 0.71\\). "
       "(2) <b>Empirical</b>: by the observed volatility of implied vols; possibly better but needs more data and updating, and assumes the weights have low sampling error and persist. Sinclair would usually choose the first."),
      {"tr": {"intu": "Uzun vadeli vol 'ağır gemi': az döner; aynı vega tutarı daha az risk taşır.",
              "simple": "Ağırlıklı vega = vega × √(T_baz/T).",
              "sym": [["w_i", "i. vadenin vega ağırlığı"], ["T_{base}", "baz vade"]],
              "use": "Çok vadeli bir opsiyon kitabında toplam vega riskini anlamlı tek bir sayıya indirmek için.",
              "hook": "'Vegayı √(T_baz/T) ile tart.'"},
       "en": {"intu": "Long-dated vol is a heavy ship: it turns little, so the same vega carries less risk.",
              "simple": "Weighted vega = vega × √(T_base/T).",
              "sym": [["w_i", "vega weight of expiry i"], ["T_{base}", "base expiry"]],
              "use": "To reduce total vega risk in a multi-expiry book to one meaningful number.",
              "hook": "'Weigh vega by √(T_base/T).'"}}),
    C("sot-05-020", "formul", "82–83",
      ("Rho nedir, call ve put rho formülleri nedir? Neden ITM opsiyonlarda daha büyük? Futures opsiyonlarında rho nedir?",
       "What is rho and what are the call and put rho formulas? Why is it larger for ITM options? What is rho for futures options?"),
      ("Opsiyon değerinin faize göre kısmi türevi: \\[\\rho_c = tXe^{-rt}N(d_2), \\qquad \\rho_p = -tXe^{-rt}N(-d_2)\\] 1 puanlık faiz değişimi için ham rho 100'e bölünür. ITM opsiyonların daha çok primi var, iskonto faktöründeki değişim daha büyük tutarı etkiler. "
       "Dayanağın taşıma maliyeti sıfır olan futures opsiyonlarında: \\(\\rho_c = -tc\\), \\(\\rho_p = -tp\\) (sadece primin iskontosu).",
       "The partial derivative of option value with respect to the interest rate: \\[\\rho_c = tXe^{-rt}N(d_2), \\qquad \\rho_p = -tXe^{-rt}N(-d_2)\\] Divide raw rho by 100 for a one-point rate change. ITM options have more premium, so the discount-factor change affects a larger amount. "
       "For futures options, with zero carry on the underlying: \\(\\rho_c = -tc\\), \\(\\rho_p = -tp\\) (just discounting the premium)."),
      {"tr": {"intu": "Call: strike ödemesini erteleyen bir borç; faiz artınca borcun bugünkü değeri düşer.",
              "simple": "Call rho +, put rho −; futures opsiyonunda ikisi de −t × prim.",
              "sym": [["\\rho", "faize duyarlılık"], ["tXe^{-rt}", "strike'ın süre ağırlıklı bugünkü değeri"]],
              "use": "TL faiz şoklarında uzun vadeli VİOP opsiyon pozisyonlarının faiz riskini ölçmek için.",
              "hook": "'Rho: strike ne kadar uzaktaysa o kadar faiz riski.'"},
       "en": {"intu": "A call is a deferred strike payment; when rates rise, that debt's present value falls.",
              "simple": "Call rho +, put rho −; for futures options both −t × premium.",
              "sym": [["\\rho", "rate sensitivity"], ["tXe^{-rt}", "time-weighted PV of the strike"]],
              "use": "To measure rate risk of long-dated option positions under rate shocks.",
              "hook": "'Rho: the further off the strike payment, the more rate risk.'"}}),
    C("sot-05-021", "atom", "83–84",
      ("Carry rho nedir? Faiz ve taşıma oranları tahmin etmede nasıl farklıdır? Repo ve 'hard to borrow' opsiyon fiyatlamasını nasıl etkiler?",
       "What is carry rho? How do rates and carry rates differ in estimability? How do repo and 'hard to borrow' affect option pricing?"),
      ("Carry rho: değerin taşıma maliyetine göre türevi: \\(\\rho^{carry}_c = tSe^{(b - r)t}N(d_1)\\), \\(\\rho^{carry}_p = -tSe^{(b - r)t}N(-d_1)\\). Faiz kolay tahmin edilir (likit faiz piyasası; ideal olarak opsiyonla aynı vadeli sıfır kuponlu devlet tahvili). "
       "Taşıma oranları zor; en önemlisi temettü, genelde trade edilmez (temettü swapları çoğu üründe yok, olsa da likit değil); genelde geçmişle aynı varsayılır, bazen analist rehberliği. "
       "Hedge için açığa satmak bedava değil: ödünç verene ödeme yapılır → <b>repo</b> piyasası. Repo oranı \\(r = S_f/S_i - 1\\). Normal ödünç maliyeti ~10 bp (%0,1); çok açığa satılan hisselerde 'hard to borrow', İnternet balonunda repo sık sık %20'nin üstünde. "
       "Yüksek repo forward'ı düşürür: hisse sahibi için temettü gibi; modeldeki taşıma maliyeti buna göre ayarlanmalı.",
       "Carry rho: the derivative of value with respect to carry: \\(\\rho^{carry}_c = tSe^{(b - r)t}N(d_1)\\), \\(\\rho^{carry}_p = -tSe^{(b - r)t}N(-d_1)\\). Rates are easy to estimate (liquid rate markets; ideally the zero-coupon government yield matching the option's maturity). "
       "Carry rates are harder; the main element is the dividend yield, generally not traded (dividend swaps don't exist in most products and are illiquid when they do); usually assumed equal to the past, sometimes with analyst guidance. "
       "Shorting to hedge has a cost: the lender must be paid → the <b>repo</b> market. Repo rate \\(r = S_f/S_i - 1\\). Normal borrow cost ~10 bp (0.1%); heavily shorted stocks are 'hard to borrow', and in the Internet bubble repo was often over 20%. "
       "High repo lowers the forward: for the holder it is like a dividend; adjust the model's carry accordingly."),
      {"tr": {"intu": "Hisseyi ödünç vermek, sahibine ek bir 'temettü' kazandırır; forward ve put-call ilişkisi bunu yansıtır.",
              "simple": "Repo ↑ → forward ↓ → put ↑, call ↓.",
              "sym": [["S_i, S_f", "repo başı ve sonu fiyatı"], ["b", "taşıma (r − temettü − repo)"]],
              "use": "Açığa satışı zor bir BİST hissesinde opsiyon/vadeli fiyatlarının neden 'ucuz forward' ima ettiğini açıklamak için.",
              "hook": "'Repo = gizli temettü.'"},
       "en": {"intu": "Lending out stock earns the owner an extra 'dividend'; forwards and put-call relations reflect it.",
              "simple": "Repo ↑ → forward ↓ → puts ↑, calls ↓.",
              "sym": [["S_i, S_f", "repo start and end prices"], ["b", "carry (r − dividend − repo)"]],
              "use": "To explain why options/futures on a hard-to-borrow stock imply a 'cheap forward'.",
              "hook": "'Repo = a hidden dividend.'"}}),
    C("sot-05-022", "formul", "84–85",
      ("DdelV (vanna) nedir, formülü nedir? 30 delta endeks call'larında yükselişte delta neden beklenenden az artabilir, hatta düşebilir?",
       "What is DdelV (vanna) and its formula? Why can the delta of 30-delta index calls rise less than expected, or even fall, in a rally?"),
      ("Deltanın volatiliteye duyarlılığı = veganın dayanağa göre türevi (türev sırası değiştirilebilir); call ve put için aynı, genelde 1 vol puanı başına: \\[\\frac{\\partial^2 c}{\\partial\\sigma\\,\\partial S} = -\\frac{e^{(b - r)t}\\,d_2\\,n(d_1)}{\\sigma}\\] "
       "Yön ile implied vol arasındaki korelasyonu hesaba katmayan trader istemeden delta pozisyonu alır: endeks yükselince gamma deltayı artırır, ama implied vol düşer (hisse endekslerinde çok güçlü eğilim). "
       "Düşük vol, DdelV yoluyla OTM call deltasını azaltır (sezgisel: ITM bitme şansı düşer); etki bazen o kadar güçlü ki delta <b>gerçekten azalır</b>.",
       "Delta's sensitivity to volatility = vega's derivative with respect to spot (derivatives commute); the same for calls and puts, usually per vol point: \\[\\frac{\\partial^2 c}{\\partial\\sigma\\,\\partial S} = -\\frac{e^{(b - r)t}\\,d_2\\,n(d_1)}{\\sigma}\\] "
       "A trader ignoring the correlation between direction and implied vol picks up unintended delta: in an index rally gamma raises the delta, but implied vol drops (a very strong tendency in equity indices). "
       "Lower vol reduces an OTM call's delta via DdelV (informally, less chance of finishing ITM); sometimes so strongly that the delta <b>actually falls</b>."),
      {"tr": {"intu": "Spot ve vol birlikte hareket ediyorsa, deltanı sadece spota göre değil 'vol nereye gider?' sorusuyla birlikte düşün.",
              "simple": "Vanna = ∂Δ/∂σ = ∂Vega/∂S.",
              "sym": [["d_2", "OTM call'da negatif → vanna pozitif"], ["n(d_1)", "normal yoğunluk"]],
              "use": "Endeks opsiyonlarında 'skew'li delta (vol-spot korelasyonuna göre ayarlı delta) kullanmak için.",
              "hook": "'Ralli + vol düşüşü = delta erir.'"},
       "en": {"intu": "If spot and vol move together, think about your delta with 'where does vol go?', not spot alone.",
              "simple": "Vanna = ∂Δ/∂σ = ∂Vega/∂S.",
              "sym": [["d_2", "negative for OTM calls → positive vanna"], ["n(d_1)", "normal density"]],
              "use": "To use a 'skew-adjusted' delta (accounting for spot-vol correlation) on index options.",
              "hook": "'Rally + vol drop = delta melts.'"}}),
    C("sot-05-023", "formul", "86",
      ("DdelT (charm) nedir? Trader neden sayısal değerini bilmek zorundadır? 0,30 delta ve 0,03 DdelT'li opsiyon ertesi gün kaç delta olur?",
       "What is DdelT (charm)? Why must a trader know its numerical value? An option with 0.30 delta and 0.03 DdelT will have what delta tomorrow?"),
      ("Deltanın zamana göre duyarlılığı = theta'nın dayanağa göre türevi; genelde 1 gün için ifade edilir: "
       "\\[\\frac{\\partial^2 c}{\\partial t\\,\\partial S} = -e^{(b - r)t}\\left[n(d_1)\\left(\\frac{b}{\\sigma\\sqrt{t}} - \\frac{d_2}{2t}\\right) + (b - r)N(d_1)\\right]\\] "
       "Zaman geçtikçe opsiyonalite azalır: OTM deltası 0'a, ITM deltası dayanak eşdeğerine (call 1, put −1) gider. 0,30 delta + 0,03 DdelT → yarın <b>0,33</b>. Hesaba katılmazsa trader ertesi gün hedge'siz gelir. "
       "Dayanak da hareket eder, ama zaman tek <b>deterministik</b> değişim; sırf zaman geçti diye hedge'siz kalmak saçmadır.",
       "Delta's sensitivity to time = theta's derivative with respect to spot; usually per day: "
       "\\[\\frac{\\partial^2 c}{\\partial t\\,\\partial S} = -e^{(b - r)t}\\left[n(d_1)\\left(\\frac{b}{\\sigma\\sqrt{t}} - \\frac{d_2}{2t}\\right) + (b - r)N(d_1)\\right]\\] "
       "As time passes optionality fades: OTM deltas go to 0, ITM deltas to the underlying equivalent (calls 1, puts −1). 0.30 delta + 0.03 DdelT → <b>0.33</b> tomorrow. Ignore it and the trader arrives unhedged. "
       "Spot moves too, but time is the one <b>deterministic</b> change; becoming unhedged purely from time passing is ridiculous."),
      {"tr": {"intu": "Hafta sonu ve vade yaklaşımında delta, fiyat hiç oynamasa da kayar.",
              "simple": "Yarınki delta = bugünkü delta + DdelT.",
              "sym": [["DdelT", "günlük delta kayması (charm)"]],
              "use": "Cuma akşamı hedge'i, pazartesi deltasını öngörerek kurmak için.",
              "hook": "'Zaman da deltayı oynatır; bunu bilmemek affedilmez.'"},
       "en": {"intu": "Over weekends and near expiry delta drifts even if price doesn't move.",
              "simple": "Tomorrow's delta = today's delta + DdelT.",
              "sym": [["DdelT", "daily delta drift (charm)"]],
              "use": "To set Friday's hedge anticipating Monday's delta.",
              "hook": "'Time moves delta too; not knowing it is unforgivable.'"}}),
    C("sot-05-024", "formul", "87–88 (Şekil 5.20–5.21)",
      ("Alpha (volga) nedir, formülü nedir? ATM ve OTM opsiyonlarda nasıl davranır? Neden 'son derece önemli' bir büyüklük?",
       "What is alpha (volga) and its formula? How does it behave for ATM and OTM options? Why is it 'exceptionally important'?"),
      ("Veganın volatiliteye duyarlılığı; put için aynı; genelde 1 vol puanı için: \\[\\frac{\\partial^2 c}{\\partial\\sigma^2} = \\text{Vega}\\,\\frac{d_1 d_2}{\\sigma}\\] "
       "ATM'de çok az negatif: vega volatilite artınca biraz düşer; pratik kural: <b>ATM vega volatiliteye göre sabit</b>. OTM'de iki yerel maksimum (kapalı formu bilinmiyor); en yüksek alpha genelde <b>5–10 delta</b> arasında; delta'ya karşı alpha eğrisinin şekli geniş parametre aralığında sabit. "
       "Önemi: dayanak hareketlerinin etkisi risk tablolarında (risk slides) görülür; volatilite değişimlerinin etkisi dikkat edilmezse <b>sinsice</b> gelir.",
       "Vega's sensitivity to volatility; the same for puts; usually per vol point: \\[\\frac{\\partial^2 c}{\\partial\\sigma^2} = \\text{Vega}\\,\\frac{d_1 d_2}{\\sigma}\\] "
       "Very slightly negative ATM: vega falls a little as vol rises; rule of thumb: <b>ATM vega is constant in volatility</b>. Two local maxima OTM (no known closed form); the highest alpha is usually at <b>5–10 delta</b>; the shape of alpha vs delta is fairly constant across parameters. "
       "Importance: spot effects show up in risk slides; volatility effects can <b>sneak up</b> on you if you're not careful."),
      {"tr": {"intu": "OTM opsiyonlar vol yükseldikçe 'vega kazanır': vol şokunda kanatlar ATM'den daha çok değerlenir.",
              "simple": "Volga = ∂Vega/∂σ; ATM ≈ 0, 5–10 delta OTM'de zirve.",
              "sym": [["d_1 d_2", "ATM'de ≈ 0 (hafif negatif), kanatlarda pozitif"]],
              "use": "Kanat opsiyonu satan pozisyonun vol patlamasında neden beklenenden çok kaybettiğini anlamak için.",
              "hook": "'Volga kanatlarda yaşar.'"},
       "en": {"intu": "OTM options 'gain vega' as vol rises: in a vol shock the wings gain more than ATM.",
              "simple": "Volga = ∂Vega/∂σ; ≈ 0 ATM, peaks at 5–10 delta OTM.",
              "sym": [["d_1 d_2", "≈ 0 (slightly negative) ATM, positive in the wings"]],
              "use": "To see why a short-wings position loses more than expected in a vol spike.",
              "hook": "'Volga lives in the wings.'"}}),
    C("sot-05-025", "zorlayici", "84–88",
      ("Sinclair hangi ikinci mertebe greek'lerin gerçekten önemli olduğunu düşünür ve hangilerini gereksiz bulur? Neden?",
       "Which second-order greeks does Sinclair consider essential and which unnecessary? Why?"),
      ("Greek'ler sabit değil; bazı değişimler önemli: gamma'nın strike ve dayanağa göre nasıl değiştiği ikinci doğa olmalı. Ama tüm yüksek türevleri tartışmak gerekmez: örneğin veganın faize göre türevini hiç düşünmesi gerekmemiş. "
       "Delta, gamma, vega ve theta'nın spot ve zamana bağlılığının yanında detaylı ele aldığı temel üç ikinci mertebe greek: <b>DdelV</b> (vanna), <b>DdelT</b> (charm), <b>Alpha</b> (volga).",
       "Greeks aren't constant and some changes matter: how gamma changes with strike and spot must become second nature. But not all higher derivatives need discussing: he has never needed vega's derivative with respect to rates. "
       "Beyond how delta, gamma, vega and theta depend on spot and time, the three essential second-order greeks he treats in detail are <b>DdelV</b> (vanna), <b>DdelT</b> (charm) and <b>Alpha</b> (volga)."),
      {"tr": {"intu": "Riskin para ettiği yerde greek takibi; geri kalanı gürültü.",
              "simple": "Önemli üç: vanna, charm, volga.",
              "use": "Risk raporunu sade tutmak ve doğru üç ek sütunu eklemek için.",
              "hook": "'Vanna, charm, volga: üç bulut göstergesi.'"},
       "en": {"intu": "Track the greeks where risk costs money; the rest is noise.",
              "simple": "The essential three: vanna, charm, volga.",
              "use": "To keep the risk report lean and add the right three extra columns.",
              "hook": "'Vanna, charm, volga: three cloud instruments.'"}}),
    C("sot-05-026", "zorlayici", "88",
      ("Bölüm 5'in özetini yaz (dokuz madde).", "Write Chapter 5's summary (nine points)."),
      ("(1) Vade yaklaştıkça opsiyon değeri içsel değere yakınsar: ITM dayanağa benzer, OTM değersizleşir. (2) Delta: fiyatın dayanağa göre türevi, hedge oranı. (3) Gamma: deltanın dayanağa göre türevi, opsiyonalitenin ölçüsü; kısa vadeli ATM'de en büyük. "
       "(4) Theta: fiyatın zamana göre türevi; kısa vadeli ATM'de en büyük. (5) Opsiyon adil fiyatlıysa theta erimesi gamma kârıyla telafi edilir. (6) Vega: fiyatın implied volatiliteye göre türevi; uzun vadeli ATM'de en büyük. "
       "(7) Opsiyonlar baskın greek'leriyle anılır: kısa vadeli 'gamma opsiyonu', uzun vadeli 'vega opsiyonu'. (8) Rho: fiyatın faize göre türevi. (9) Greek'ler de dayanak, zaman ve volatilitenin fonksiyonu; trader sadece bugünkü greek'leri değil nasıl değişeceklerini de bilmeli.",
       "(1) Near expiry option value converges to intrinsic: ITM resembles the underlying, OTM becomes worthless. (2) Delta: the price derivative with respect to the underlying; the hedge ratio. (3) Gamma: delta's derivative with respect to the underlying; a measure of optionality; largest for short-dated ATM. "
       "(4) Theta: the price derivative with respect to time; largest for short-dated ATM. (5) If fairly priced, theta decay is compensated by gamma profit. (6) Vega: the price derivative with respect to implied vol; largest for long-dated ATM. "
       "(7) Options are named by their dominant greek: short-dated 'gamma options', long-dated 'vega options'. (8) Rho: the price derivative with respect to rates. (9) The greeks are functions of spot, time and vol; know how they will change, not only their current values."),
      ex=("Kitabın özetinde vega ve rho 'deltanın' türevi diye yazılmış; doğrusu opsiyon fiyatının implied volatiliteye ve faize göre türevi (metindeki tanımlar böyle).",
          "The book's summary calls vega and rho derivatives 'of the delta'; they are derivatives of the option price with respect to implied vol and rates (as defined in the text)."),
      d={"tr": {"intu": "Delta yönü, gamma eğriliği, theta zamanı, vega belirsizliği, rho faizi ölçer.",
                "simple": "Dört ana greek + gamma–theta takası + vade'ye göre baskın greek.",
                "use": "Bölümü bir risk raporunun sütunlarına çevirmek için.",
                "hook": "'Kısa vade gamma, uzun vade vega; theta hep fatura.'"},
         "en": {"intu": "Delta measures direction, gamma curvature, theta time, vega uncertainty, rho rates.",
                "simple": "Four main greeks + the gamma–theta trade-off + dominant greek by expiry.",
                "use": "To turn the chapter into the columns of a risk report.",
                "hook": "'Short-dated gamma, long-dated vega; theta is always the bill.'"}}),
    C("sot-05-027", "uygulama", "63–88",
      ("Haftalık uygulama: Bir VİOP endeks opsiyonu için (resmi kaynaktan dayanak, strike, vade, kapanış prim) implied volatiliteyi Black (b = 0) modeliyle bul; delta, gamma, theta (günlük), vega (vol puanı başına) hesapla. "
       "Breakeven günlük hareketi (σ√δt) bul ve son 20 günün gerçekleşen günlük hareketleriyle karşılaştır.",
       "Weekly exercise: for a VİOP index option (underlying, strike, expiry, closing premium from official sources) solve for implied vol with Black (b = 0); compute delta, gamma, daily theta and vega per vol point. "
       "Find the breakeven daily move (σ√δt) and compare with the last 20 days' realized daily moves."),
      ("Açık uçlu. Not et: girdiler (tarihli), implied vol, greek'ler, breakeven. Sorular: Son 20 günde kaç gün hareket breakeven'ı geçti? Long gamma bu dönemde kazanır mıydı? "
       "ATM yaklaşık formülleri (0,4σ√t, 0,5 + 0,2σ√t) sonuçlara ne kadar yakın?",
       "Open-ended. Note: dated inputs, implied vol, greeks, breakeven. Questions: on how many of the last 20 days did the move beat breakeven? Would long gamma have won? "
       "How close are the ATM approximations (0.4σ√t, 0.5 + 0.2σ√t)?"),
      {"tr": {"intu": "Greek'ler ancak kendi piyasandaki sayılarla 'his' kazanır.",
              "simple": "Implied vol → greek'ler → breakeven → gerçekleşenle kıyas.",
              "use": "Bir vol pozisyonu açmadan önce yapılacak ön analiz kalıbı.",
              "hook": "'Breakeven'ı geçen gün sayısını say.'"},
       "en": {"intu": "Greeks only become intuitive with your own market's numbers.",
              "simple": "Implied vol → greeks → breakeven → compare with realized.",
              "use": "A template for pre-trade analysis of a vol position.",
              "hook": "'Count the days that beat breakeven.'"}}),
]
