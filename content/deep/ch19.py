LI_TR = "Tek faktörlü Gauss kopula kredi piyasasına David X. Li'nin 2000'deki makalesiyle girdi ve CDO fiyatlamasının standardı oldu; 2008 sonrası korelasyon riskini hafife aldığı için çok eleştirildi."
LI_EN = "The one-factor Gaussian copula entered credit markets with David X. Li's 2000 paper and became the CDO pricing standard; after 2008 it was heavily criticized for understating correlation risk."

DEEP = {
    "c19-001": {
        "tr": {"intu": "Kredi üç katmanlı: temerrüt riskini ayır (CDS), onu bir 0–1 olayı olarak modelle, sonra sepetleri dilimleyip korelasyonu işle.",
               "hook": "'Ayır, modelle, dilimle'."},
        "en": {"intu": "Credit has three layers: isolate default risk (CDS), model it as a 0–1 event, then slice baskets and trade correlation.",
               "hook": "'Isolate, model, slice'."}},
    "c19-002": {
        "tr": {"intu": "Bankalar CDO yaparken satamadıkları equity ve senior dilimleri bilançoda tuttu: farkında olmadan dev bir korelasyon pozisyonu biriktirdiler.",
               "real": "2007–08'de bankaların tuttuğu 'super senior' CDO dilimleri (ör. UBS ve Merrill Lynch'te) beklenmedik büyük zararlar yazdırdı.",
               "hook": "'Satılamayan dilim, birikmiş korelasyon'."},
        "en": {"intu": "When making CDOs, banks kept the equity and senior slices they couldn't sell: unknowingly piling up a huge correlation position.",
               "real": "In 2007–08 'super senior' CDO slices held by banks (e.g. at UBS and Merrill Lynch) produced unexpectedly large losses.",
               "hook": "'Unsold slices, accumulated correlation'."}},
    "c19-003": {
        "tr": {"intu": "Bağımsızsa temerrüt sayısı binom dağılır: biri batma olası, üçü birden batma neredeyse imkânsız.",
               "steps": ["P(D=0) = 0.95³ = 0.857.", "P(D=1) = 3(0.05)(0.95)² = 0.135.", "P(D=2) = 3(0.05)²(0.95) = 0.007.", "P(D=3) = 0.05³ = 0.000125."],
               "hook": "'Bağımsızlıkta toplu felaket nadir'."},
        "en": {"intu": "With independence the number of defaults is binomial: one default is plausible, all three nearly impossible.",
               "steps": ["P(D=0) = 0.95³ = 0.857.", "P(D=1) = 3(0.05)(0.95)² = 0.135.", "P(D=2) = 3(0.05)²(0.95) = 0.007.", "P(D=3) = 0.05³ = 0.000125."],
               "hook": "'With independence mass disaster is rare'."}},
    "c19-004": {
        "tr": {"intu": "Her dilimin spread'i = (1 − R) × o dilimin vurulma olasılığı: tek isim CDS formülünün dilimler için genellemesi.",
               "sym": [["c^e,c^m,c^s", "equity, mezzanine, senior spread'leri"], ["P(D\\ge k)", "en az k temerrüt olasılığı"]],
               "hook": "'Spread = kayıp oranı × vurulma olasılığı'."},
        "en": {"intu": "Each slice's spread = (1 − R) × that slice's probability of being hit: the single-name CDS formula generalized to slices.",
               "sym": [["c^e,c^m,c^s", "equity, mezzanine, senior spreads"], ["P(D\\ge k)", "probability of at least k defaults"]],
               "hook": "'Spread = loss rate × hit probability'."}},
    "c19-005": {
        "tr": {"intu": "Tam korelasyonda ya hepsi batar ya hiçbiri: dilimler arasında fark kalmaz, spread'ler eşitlenir.",
               "hook": "'Ya hep ya hiç: dilimler birleşir'."},
        "en": {"intu": "With perfect correlation either all default or none: slices become identical, spreads equalize.",
               "hook": "'All or nothing: slices merge'."}},
    "c19-006": {
        "tr": {"intu": "Her şirketin 'sağlık skoru' = ortak ekonomi faktörü + kendine özgü şok. Ortak faktörün ağırlığı (ρ) temerrütlerin ne kadar birlikte olduğunu belirler.",
               "sym": [["F", "ortak (makro) faktör"], ["\\epsilon_j", "şirkete özgü şok"], ["\\rho_j", "ortak faktöre yüklenme"]],
               "real": LI_TR,
               "hook": "'Ekonomi + şans = şirketin kaderi'."},
        "en": {"intu": "Each firm's 'health score' = common economy factor + its own shock. The weight on the common factor (ρ) sets how much defaults cluster.",
               "sym": [["F", "common (macro) factor"], ["\\epsilon_j", "firm-specific shock"], ["\\rho_j", "loading on the common factor"]],
               "real": LI_EN,
               "hook": "'Economy + luck = a firm's fate'."}},
    "c19-007": {
        "tr": {"intu": "Bir ρ seç, binlerce senaryo üret, dilim fiyatlarını hesapla; piyasa fiyatını tutturan ρ = implied korelasyon.",
               "steps": ["CDS'lerden p'leri ve eşikleri bul.", "F ve ε çek.", "S'leri hesapla, eşik altını temerrüt say.", "Dilim kayıplarını hesapla.", "Piyasa fiyatına eşitleyen ρ'yu ara."],
               "hook": "'ρ'yu çevir, fiyatı tuttur'."},
        "en": {"intu": "Pick a ρ, generate thousands of scenarios, compute slice prices; the ρ that matches the market price = implied correlation.",
               "steps": ["Get p's and thresholds from CDS.", "Draw F and ε.", "Compute S's, count those below the threshold as defaults.", "Compute slice losses.", "Search for the ρ matching the market price."],
               "hook": "'Turn the ρ knob until the price fits'."}},
    "c19-008": {
        "tr": {"intu": "Ortak faktör kötü (F < 0), ama sadece kendi şoku da çok kötü olan 1. şirket eşiğin altına iniyor.",
               "steps": ["\\(S_1=0.6(-1.126)+0.8(-2.172)=-2.414\\).", "\\(S_2=0.6(-1.126)+0.8(0.644)=-0.161\\).", "\\(S_3=0.6(-1.126)+0.8(-0.326)=-0.937\\).", "Eşik −2.32 → sadece S₁ altında → D = 1."],
               "hook": "'Kötü ekonomi + kötü şans = temerrüt'."},
        "en": {"intu": "The common factor is bad (F < 0), but only firm 1, whose own shock is also very bad, falls below the threshold.",
               "steps": ["\\(S_1=0.6(-1.126)+0.8(-2.172)=-2.414\\).", "\\(S_2=0.6(-1.126)+0.8(0.644)=-0.161\\).", "\\(S_3=0.6(-1.126)+0.8(-0.326)=-0.937\\).", "Threshold −2.32 → only S₁ below → D = 1."],
               "hook": "'Bad economy + bad luck = default'."}},
    "c19-009": {
        "tr": {"intu": "Korelasyon arttıkça equity değerlenir, senior değer kaybeder, mezzanine arada U çizer.",
               "hook": "'Equity yukarı, senior aşağı, mezzanine U'."},
        "en": {"intu": "As correlation rises equity gains value, senior loses, mezzanine traces a U in between.",
               "hook": "'Equity up, senior down, mezzanine a U'."}},
    "c19-010": {
        "tr": {"intu": "Bağımsız olaylar toplanınca normale yaklaşır (MLT); korelasyon bu yakınsamayı bozar ve kuyrukları kalınlaştırır.",
               "hook": "'Korelasyon merkezi limit teoremini yavaşlatır'."},
        "en": {"intu": "Independent events add up toward a normal (CLT); correlation breaks that convergence and fattens the tails.",
               "hook": "'Correlation slows the central limit theorem'."}},
    "c19-011": {
        "tr": {"intu": "Yüksek korelasyon 'hiç temerrüt' olasılığını artırır; bu equity'yi güvenli yapar. Popüler işlem: equity koruması sat, mezzanine koruması al.",
               "hook": "'Korelasyon equity'nin dostu'."},
        "en": {"intu": "High correlation raises the chance of 'no defaults'; that makes equity safer. The popular trade: sell equity protection, buy mezzanine protection.",
               "hook": "'Correlation is equity's friend'."}},
    "c19-012": {
        "tr": {"intu": "Ortalama risk artınca tüm dilimler pahalanır (equity en çok); korelasyon artınca equity ucuzlar, senior pahalanır.",
               "hook": "'Delta: equity en büyük. Korelasyon: işaret değişir'."},
        "en": {"intu": "As average risk rises all slices get dearer (equity most); as correlation rises equity gets cheaper, senior dearer.",
               "hook": "'Delta: equity biggest. Correlation: sign flips'."}},
    "c19-013": {
        "tr": {"intu": "Equity ve mezzanine'i deltaları oranında karşı yönlü al: endeks hareketine nötr, korelasyona açık bir pozisyon.",
               "sym": [["\\lambda=\\Delta^e/\\Delta^m", "hedge oranı"]],
               "hook": "'Delta oranıyla dengele, korelasyon kalsın'."},
        "en": {"intu": "Take equity and mezzanine in opposite directions in proportion to their deltas: neutral to index moves, exposed to correlation.",
               "sym": [["\\lambda=\\Delta^e/\\Delta^m", "hedge ratio"]],
               "hook": "'Balance by delta ratio, keep the correlation'."}},
    "c19-014": {
        "tr": {"intu": "Tranş deltası simülasyonla 'sars ve ölç' yöntemiyle bulunur; kredide üç tür gamma var: spread, dispersiyon ve ani temerrüt.",
               "hook": "'Kapalı formül yok: sars ve ölç'."},
        "en": {"intu": "Tranche deltas are found by 'bump and measure' in simulation; credit has three kinds of gamma: spread, dispersion and jump to default.",
               "hook": "'No closed form: bump and measure'."}},
    "c19-015": {
        "tr": {"intu": "Endeks 30 → 40 → 30 giderken deltalar değişiyor; hedge'i ayarlamak opsiyonlardaki gibi gamma kazancı/kaybı üretiyor.",
               "steps": ["Gün 1: net 960 birim koruma al.", "Gün 2 (I = 40): doğru net 500 → 460 sat.", "Gün 3 (I = 30): tekrar 960'a çık → 460 al.", "Fark × spread hareketi = gamma kazancı/kaybı."],
               "hook": "'Kredide de gamma var'."},
        "en": {"intu": "As the index goes 30 → 40 → 30 the deltas change; adjusting the hedge produces gamma gains/losses like in options.",
               "steps": ["Day 1: buy net 960 units of protection.", "Day 2 (I = 40): correct net is 500 → sell 460.", "Day 3 (I = 30): back to 960 → buy 460.", "Difference × spread move = gamma P&L."],
               "hook": "'Credit has gamma too'."}},
    "c19-016": {
        "tr": {"intu": "Her dilim farklı implied korelasyon veriyor (correlation smile); mezzanine'de bazen çözüm yok. Base correlation equity dilimlerini kümülatif kurarak bunu düzeltir.",
               "hook": "'Korelasyon da gülümser'."},
        "en": {"intu": "Each slice gives a different implied correlation (correlation smile); for mezzanine sometimes there's no solution. Base correlation fixes this by building cumulative equity slices.",
               "hook": "'Correlation smiles too'."}},
    "c19-017": {
        "tr": {"intu": "İsimler arasındaki spread farklılığı (dispersiyon) equity'yi riskli yapar; vade kısaldıkça dilim spread'leri farklı hızlarda değişir.",
               "hook": "'Dağınıklık equity'yi yakar'."},
        "en": {"intu": "Spread differences across names (dispersion) make equity risky; as maturity shortens slice spreads change at different speeds.",
               "hook": "'Dispersion burns equity'."}},
    "c19-018": {
        "tr": {"intu": "Bir temerrütten sonra endeks spread'i aynı kalır ama tranşların ağırlıklı spread'i değişir: equity primi kesilir. O yüzden ağırlıklı deltalar 1 etmeyebilir.",
               "hook": "'Endeks aynı, tranş karması değişti'."},
        "en": {"intu": "After a default the index spread is unchanged but the tranches' weighted spread changes: equity premiums stop. So weighted deltas may not sum to 1.",
               "hook": "'Same index, different tranche mix'."}},
    "c19-019": {
        "tr": {"intu": "Ortak temerrüt olasılığı bağımsızlıktaki çarpımdan çok büyükse temerrütler korelasyonlu; korelasyon katsayısını Bernoulli varyanslarıyla hesapla.",
               "steps": ["Bağımsız: 0.03 × 0.05 = 0.0015.", "Gerçek: 0.02 → Cov = 0.0185.", "Var_A = 0.03 × 0.97, Var_B = 0.05 × 0.95.", "ρ = 0.0185 / √(0.0291 × 0.0475) ≈ 0.50."],
               "hook": "'Birlikte batma ne kadar sık?'"},
        "en": {"intu": "If the joint default probability is far above the independent product, defaults are correlated; compute the coefficient with Bernoulli variances.",
               "steps": ["Independent: 0.03 × 0.05 = 0.0015.", "Actual: 0.02 → Cov = 0.0185.", "Var_A = 0.03 × 0.97, Var_B = 0.05 × 0.95.", "ρ = 0.0185 / √(0.0291 × 0.0475) ≈ 0.50."],
               "hook": "'How often do they fail together?'"}},
    "c19-020": {
        "tr": {"intu": "Model 'equity kaybederse mezzanine kazanır' diyordu; Mayıs 2005'te idiyosenkratik bir şok (GM/Ford) equity'yi vurdu ama mezzanine'i rahatlattı: iki bacak birden kaybettirdi.",
               "hook": "'Hedge iki taraftan birden kanadı'."},
        "en": {"intu": "The model said 'if equity loses, mezzanine gains'; in May 2005 an idiosyncratic shock (GM/Ford) hit equity but relieved mezzanine: both legs lost.",
               "hook": "'The hedge bled from both sides'."}},
    "c19-021": {
        "tr": {"intu": "Ortak faktör temerrütleri kümeler; piyasa fiyatını tutturan ρ implied korelasyon; dilim spread'i = (1 − R) × vurulma olasılığı.",
               "hook": "'Ortak faktör, kümelenme, dilim fiyatı'."},
        "en": {"intu": "A common factor clusters defaults; the ρ matching market prices is implied correlation; slice spread = (1 − R) × hit probability.",
               "hook": "'Common factor, clustering, slice price'."}},
    "c19-022": {
        "tr": {"intu": "Bağımsızlıkta equity spread'i yüksek, senior neredeyse sıfır; tam korelasyonda hepsi tek isim spread'ine eşit.",
               "steps": ["P(D≥1) = 1 − 0.98³ = 5.88% → c^e ≈ 3.53%.", "P(D≥2) ≈ 0.118% → c^m ≈ 7.1 bp.", "P(D=3) = 0.0008% → c^s ≈ 0.05 bp.", "ρ = 1: hepsi 0.6 × 2% = 1.2%."],
               "hook": "'Korelasyon spread'leri eşitler'."},
        "en": {"intu": "With independence equity's spread is high, senior near zero; with perfect correlation all equal the single-name spread.",
               "steps": ["P(D≥1) = 1 − 0.98³ = 5.88% → c^e ≈ 3.53%.", "P(D≥2) ≈ 0.118% → c^m ≈ 7.1 bp.", "P(D=3) = 0.0008% → c^s ≈ 0.05 bp.", "ρ = 1: all 0.6 × 2% = 1.2%."],
               "hook": "'Correlation equalizes spreads'."}},
    "c19-023": {
        "tr": {"intu": "Gauss kopulayı kendin kodla: koşullu temerrüt olasılığı → koşullu binom → F üzerinden integral → dilim kayıpları.",
               "steps": ["\\(p(F)=\\Phi\\big((\\Phi^{-1}(p)-\\rho F)/\\sqrt{1-\\rho^2}\\big)\\).", "Verilen F için kayıp dağılımı: binom(125, p(F)) × (1 − R)/125.", "F'yi normal yoğunlukla integre et.", "Her dilim için beklenen \\(\\min(\\max(L-a,0),d-a)/(d-a)\\)."],
               "hook": "'F'ye koşulla, binomla, integre et'."},
        "en": {"intu": "Code the Gaussian copula yourself: conditional default probability → conditional binomial → integrate over F → slice losses.",
               "steps": ["\\(p(F)=\\Phi\\big((\\Phi^{-1}(p)-\\rho F)/\\sqrt{1-\\rho^2}\\big)\\).", "Loss distribution given F: binomial(125, p(F)) × (1 − R)/125.", "Integrate F against the normal density.", "For each slice expected \\(\\min(\\max(L-a,0),d-a)/(d-a)\\)."],
               "hook": "'Condition on F, binomial, integrate'."}},
}
