DEEP = {
    "c99-001": {
        "tr": {"intu": "Kitabın sihirli tuğlası: her dönem piyasa faiziyle yenilenen ve bu yüzden değeri hep sıfır olan Libor kredisi. Herhangi bir varlığa ekle: swap çıkar.",
               "steps": ["Varlık al.", "Libor kredisiyle fonla (değeri sıfır).", "Anaparaları sil.", "Kalan: 'varlık getirisi al, Libor öde' = swap."],
               "hook": "'Varlık + sıfır = swap'."},
        "en": {"intu": "The book's magic brick: a Libor loan reset each period to market rates and therefore always worth zero. Add it to any asset: out comes a swap.",
               "steps": ["Buy the asset.", "Fund with a Libor loan (worth zero).", "Erase the principals.", "Left: 'receive asset return, pay Libor' = swap."],
               "hook": "'Asset + zero = swap'."}},
    "c99-002": {
        "tr": {"intu": "Yedi denklem tüm kitabın iskeleti: forward, swap, CDS, parity, bariyer, swaption, convertible.",
               "hook": "'Yedi denklem, bir kitap'."},
        "en": {"intu": "Seven equations form the whole book's skeleton: forward, swap, CDS, parity, barrier, swaption, convertible.",
               "hook": "'Seven equations, one book'."}},
    "c99-003": {
        "tr": {"intu": "Statik: bir kere kur. Dinamik: sürekli ayarla. Durum fiyatları: her olasılık için bilet. Sırasıyla likidite, sıçrama ve tam piyasa eksikliğinde bozulurlar.",
               "hook": "'Kur-unut, ayarla, bilet al'."},
        "en": {"intu": "Static: build once. Dynamic: keep adjusting. State prices: a ticket for each state. They break down, respectively, with illiquidity, jumps and incomplete markets.",
               "hook": "'Set-and-forget, adjust, buy tickets'."}},
    "c99-004": {
        "tr": {"intu": "Volatilite kitabın her yerinde kılık değiştirir: opsiyon, uzun tahvil, varyans swapı, smile, callable not, mortgage, CPPI. Hep aynı soru: kim kıvrımda uzun?",
               "hook": "'Kılık değişir, soru aynı: kim uzun gamma?'"},
        "en": {"intu": "Volatility wears disguises throughout the book: options, long bonds, variance swaps, the smile, callable notes, mortgages, CPPI. Always the same question: who's long curvature?",
               "hook": "'The disguise changes, the question doesn't: who's long gamma?'"}},
    "c99-005": {
        "tr": {"intu": "Ürüne göre numéraire seç: hisse ve FX için birikim hesabı, caplet için ödeme tarihi bonosu, CMS için terminal ölçü, swaption için annuite.",
               "hook": "'Ürüne göre birim: hesap, bono, terminal, annuite'."},
        "en": {"intu": "Pick the numéraire by product: savings account for equity and FX, payment-date bond for caplets, terminal measure for CMS, annuity for swaptions.",
               "hook": "'Unit by product: account, bond, terminal, annuity'."}},
    "c99-006": {
        "tr": {"intu": "Konveksite düzeltmesi hep aynı kaynaktan doğar: ödeme ile iskontonun aynı belirsizliğe bağlı olması ya da 'doğal' ödeme zamanının bozulması.",
               "hook": "'Zamanlama bozulursa konveksite doğar'."},
        "en": {"intu": "Convexity adjustments always come from the same source: payment and discount tied to the same uncertainty, or a broken 'natural' payment timing.",
               "hook": "'Break the timing, convexity appears'."}},
    "c99-007": {
        "tr": {"intu": "Korelasyon quanto'da, sepet ürünlerinde, CMS spread'lerinde ve CDO dilimlerinde fiyatlanır; her birinde kimin 'birlikte hareketten' kazandığına bak.",
               "hook": "'Kim birlikte hareketten kazanıyor?'"},
        "en": {"intu": "Correlation is priced in quantos, basket products, CMS spreads and CDO slices; in each, check who gains from 'moving together'.",
               "hook": "'Who gains from moving together?'"}},
    "c99-008": {
        "tr": {"intu": "Kredi zinciri: tahvilden faiz ve fonu çıkar → CDS; CDS'leri sepetle → endeks; endeksi dilimle → tranş; dilim fiyatları → korelasyon; hisse opsiyonu ekle → convertible.",
               "hook": "'CDS → endeks → dilim → korelasyon → convertible'."},
        "en": {"intu": "The credit chain: strip rates and funding from a bond → CDS; basket the CDS → index; slice the index → tranches; tranche prices → correlation; add an equity option → convertible.",
               "hook": "'CDS → index → slice → correlation → convertible'."}},
    "c99-009": {
        "tr": {"intu": "Aynı yön maruziyeti üç ambalajda: forward (nakitsiz), spot + fonlama (bilanço kullanır), opsiyonlarla sentetik (vol riski). Ambalaj nakit, kredi ve konveksiteyi değiştirir.",
               "real": "USD/TRY forward kuru, TL ve USD faiz farkı nedeniyle spotun belirgin üstünde işlem görür; bu kur beklentisi değil taşıma maliyetidir.",
               "hook": "'Aynı yön, üç ambalaj'."},
        "en": {"intu": "The same directional exposure in three wrappers: forward (cashless), spot + funding (uses balance sheet), synthetic with options (vol risk). The wrapper changes cash, credit and convexity.",
               "real": "The USD/TRY forward trades well above spot because of the TL-USD rate gap; that's carry, not an FX forecast.",
               "hook": "'Same direction, three wrappers'."}},
    "c99-010": {
        "tr": {"intu": "Ev sahibinin erken ödeme hakkı = receiver swaption → kredi veren negatif konveksite → swaption alır ya da callable ihraç eder → swaption vol'ü bu akışla fiyatlanır.",
               "hook": "'Ev kredisinden swaption piyasasına tek zincir'."},
        "en": {"intu": "The homeowner's prepayment right = a receiver swaption → the lender is negatively convex → buys swaptions or issues callables → swaption vol is priced by this flow.",
               "hook": "'One chain from mortgage to swaption market'."}},
    "c99-011": {
        "tr": {"intu": "Black reçetesi her yerde aynı: doğru numéraire'i seç, dayanak martingale olsun, lognormal varsay, Black uygula, numéraire'le çarp.",
               "hook": "'Numéraire seç, Black uygula, çarp'."},
        "en": {"intu": "The Black recipe is the same everywhere: pick the right numéraire, make the underlying a martingale, assume lognormal, apply Black, multiply by the numéraire.",
               "hook": "'Pick a numéraire, apply Black, multiply'."}},
    "c99-012": {
        "tr": {"intu": "Kitaptaki her 'arbitraj' aslında küçük ama gerçek bir risk taşır: spread, pin, repo, model.",
               "hook": "'Bedava öğle yemeğinin faturası küçük puntoyla'."},
        "en": {"intu": "Every 'arbitrage' in the book actually carries a small but real risk: spread, pin, repo, model.",
               "hook": "'The free lunch's bill is in small print'."}},
    "c99-013": {
        "tr": {"intu": "Sıçramalar sürekli ayar varsayımını öldürür: delta hedge, stop-loss, bariyer, CPPI ve korelasyon işlemleri hep sıçramada bozulur.",
               "real": "Ocak 2015'te İsviçre frangının sabit tabanının kaldırılması, sıçramanın hedge'leri nasıl bir anda işlevsiz bıraktığının klasik örneği.",
               "hook": "'Sıçrama ayara izin vermez'."},
        "en": {"intu": "Jumps kill the continuous-adjustment assumption: delta hedging, stop-loss, barriers, CPPI and correlation trades all break on jumps.",
               "real": "The January 2015 removal of the Swiss franc floor is the classic example of a jump instantly disabling hedges.",
               "hook": "'A jump allows no adjustment'."}},
    "c99-014": {
        "tr": {"intu": "Her replikasyon likit bileşen ister; likidite gidince denklem kâğıt üstünde kalır.",
               "hook": "'Likidite yoksa denklem teorik'."},
        "en": {"intu": "Every replication needs liquid components; when liquidity goes, the equation stays on paper.",
               "hook": "'No liquidity, a theoretical equation'."}},
    "c99-015": {
        "tr": {"intu": "Yeni bir ürün: çiz, ayrıştır, likiditeyi kontrol et, fiyatla, kalan riskleri yaz.",
               "steps": ["Nakit akış diyagramı.", "Yapı taşlarına ayrıştır → kontrat denklemi.", "Bileşenler likit mi? Değilse dinamik/model.", "Uygun numéraire ile fiyatla.", "Kalan riskleri listele (vol, korelasyon, kredi, likidite, sıçrama)."],
               "hook": "'Çiz, ayır, kontrol et, fiyatla, riskleri yaz'."},
        "en": {"intu": "A new product: draw, decompose, check liquidity, price, list residual risks.",
               "steps": ["Cash flow diagram.", "Decompose into building blocks → contract equation.", "Are components liquid? If not, dynamic/model.", "Price with the right numéraire.", "List residual risks (vol, correlation, credit, liquidity, jumps)."],
               "hook": "'Draw, split, check, price, list risks'."}},
    "c99-016": {
        "tr": {"intu": "Kitabın tüm yöntemini gerçek bir Türk ürününe uygula: rutini baştan sona yürüt ve her veriyi kaynağıyla not et.",
               "hook": "'Kitap Türkiye'de nasıl çalışır?'"},
        "en": {"intu": "Apply the book's whole method to a real local product: run the routine end to end and note every data source.",
               "hook": "'How does the book work at home?'"}},
    "c99-017": {
        "tr": {"intu": "Her enstrüman likit tuğlaların toplamı; fiyat bu toplamın maliyeti; geriye volatilite, korelasyon, kredi, likidite ve sıçrama riskleri kalır.",
               "hook": "'Tuğla, toplam, maliyet, kalan risk'."},
        "en": {"intu": "Every instrument is a sum of liquid bricks; the price is the cost of that sum; volatility, correlation, credit, liquidity and jump risks remain.",
               "hook": "'Bricks, sum, cost, residual risk'."}},
    "c99-018": {
        "tr": {"intu": "Ekstra getirinin çoğu satılan volatiliteden gelir; her biri belirli bir senaryoda patlar: sert hareket, bant dışına çıkış, faiz düşüşü, hisse çöküşü.",
               "real": "Şubat 2018'deki 'Volmageddon' ve 2008'deki reverse convertible zararları, sakin dönemlerde toplanan vol priminin tek bir şokla geri verilebileceğini gösterdi.",
               "hook": "'Sakinlikte kira topla, fırtınada evi kaybet'."},
        "en": {"intu": "Most extra yield comes from selling volatility; each blows up in a specific scenario: a sharp move, leaving the band, falling rates, a stock crash.",
               "real": "The February 2018 'Volmageddon' and reverse convertible losses in 2008 showed that vol premium collected in calm times can be given back in one shock.",
               "hook": "'Collect rent in the calm, lose the house in the storm'."}},
}
