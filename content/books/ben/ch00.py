CHAPTER = {"no": 0, "pages": "i–ii", "short": "Ö",
           "label": {"tr": "Önsöz", "en": "Preface"},
           "title": {"tr": "Önsöz ve içerik notu", "en": "Preface and note on contents"}}

def C(id, t, src, q, a, d, ex=None, img=None):
    out = dict(id=id, t=t, src=src, q=q, a=a, d=d)
    if ex: out["ex"] = ex
    if img: out["img"] = img
    return out

def dd(tr, en):
    return {"tr": tr, "en": en}

CARDS = [
    C("ben-00-001", "atom", "i",
      ("Bennett bu kitabı neden yazdı ve hangi boşluğu doldurmayı hedefliyor? Okuyucudan ne kadar ön bilgi bekliyor?",
       "Why did Bennett write this book and what gap does it aim to fill? How much prior knowledge does it assume?"),
      ("Türevlerin <b>pratik</b> kullanım sorunlarını ele alan yayın eksikliği yüzünden. Kitap, türevlere giriş kitapları ile hedef kitlesi <b>kantitatif modelleme</b> topluluğu olan ileri kitaplar arasındaki boşluğu doldurmayı amaçlıyor. "
       "En geniş kitleye hitap etmek için mümkün olan en az ön bilgiyi varsayıyor, ama daha pratik ve ileri konulara yoğunlaşmak için hızla ileri konulara geçiyor.",
       "Because of the lack of publications dealing with the <b>practical</b> issues of using derivatives. It aims to fill the void between introductory derivatives books and advanced books aimed at the <b>quantitative modelling</b> community. "
       "To reach the widest audience it assumes the least prior knowledge, but quickly moves to more advanced subjects to concentrate on practical and advanced topics."),
      dd({"intu": "Giriş kitabı ile kant kitabı arasında, masada kullanılan bilginin kitabı.", "simple": "Pratik, az ön bilgi, hızla ileri konular.",
          "use": "Kitabı formül türetmek için değil, masadaki gerçek kararlar için okumak.", "hook": "'Giriş ile kant arasındaki köprü.'"},
         {"intu": "Between the intro book and the quant book: the book of what's used on the desk.", "simple": "Practical, little prior knowledge, quickly advanced.",
          "use": "To read it for real desk decisions, not derivations.", "hook": "'The bridge between intro and quant.'"})),
    C("ben-00-002", "atom", "ii (İçerik notu)",
      ("Kitap kaç bölüme ayrılmış ve bölümler hangi okuyucu gruplarına göre sıralanmış? Ek (Appendix) ne içerir?",
       "How many chapters does the book have and how are they ordered by reader type? What does the Appendix contain?"),
      ("Volatilite trading'in birçok yönü var ama hepsi her yatırımcıya uygun değil; kolay gezinme için bölümler, equity türev müşteri tabanının farklı kesimlerine hitap edecek <b>yedi bölümde</b> toplanmış. "
       "<b>Erken bölümler</b> en çok equity yatırımcılarına, <b>sonraki bölümler</b> hedge fonlara ve proprietary trading masalarına uygun. "
       "Ek, okunabilirliği artırmak için önceki bölümlerden çıkarılan referans materyali ve matematiksel ayrıntıları içeriyor. Bölümler: 1 Opsiyonlar, 2 Volatilite trading, 3 Volatilite hakkında bildiğini sandığın her şey neden yanlış, 4 İleri başlangıçlı ürünler ve vol endeksleri, 5 Hafif egzotikler, 6 Göreli değer ve korelasyon trading, 7 Skew ve vade yapısı trading.",
       "Volatility trading has many aspects, not all suitable for every investor; for easy navigation the sections are grouped into <b>seven chapters</b> appealing to different parts of the equity derivatives client base. "
       "<b>Earlier chapters</b> suit equity investors most, <b>later chapters</b> hedge funds and proprietary trading desks. "
       "The Appendix holds reference material and mathematical detail removed from earlier chapters for readability. Chapters: 1 Options, 2 Volatility trading, 3 Why everything you think you know about volatility is wrong, 4 Forward starting products and volatility indices, 5 Light exotics, 6 Relative value and correlation trading, 7 Skew and term structure trading."),
      dd({"intu": "Kitap basitten (yön yatırımcısı) karmaşığa (vol arbitrajcısı) doğru bir merdiven.", "simple": "7 bölüm: önce yatırımcı, sonra hedge fon; matematik ekte.",
          "use": "Kendi ihtiyacına göre (yatırımcı mı vol trader'ı mı) hangi bölümlere yoğunlaşacağını seçmek için.", "hook": "'Yatırımcıdan prop masaya.'"},
         {"intu": "The book is a ladder from simple (directional investor) to complex (vol arbitrageur).", "simple": "7 chapters: investors first, then hedge funds; maths in the appendix.",
          "use": "To choose which chapters to focus on (investor vs vol trader).", "hook": "'From investor to prop desk.'"})),
]
