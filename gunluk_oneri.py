# -*- coding: utf-8 -*-
import random


UYKUSUZLUK_SECENEKLERI = {
    "1": ("yuksek", "Çok uykusuzum / Yorgunum"),
    "2": ("orta", "Biraz uykusuzum"),
    "3": ("dusuk", "Dinçim / Uykumu aldım"),
}

MORAL_SECENEKLERI = {
    "1": ("kotu", "Kötü / Stresli"),
    "2": ("normal", "Normal / Nötr"),
    "3": ("iyi", "İyi / Keyifli"),
}

TUR_SECENEKLERI = {
    "1": ("ev_sakin", "Evde sakin bir şey"),
    "2": ("disari", "Dışarıda / Hareketli"),
    "3": ("sosyal", "Sosyal / Arkadaşlarla"),
    "4": ("uretken", "Üretken / Kendini geliştirme"),
    "5": ("fark_etmez", "Fark etmez, sen seç"),
}

TUR_ETIKETLERI = {
    "ev_sakin": "Evde sakin",
    "disari": "Dışarıda / Hareketli",
    "sosyal": "Sosyal",
    "uretken": "Üretken",
}

UYKU_IPUCLARI = {
    "yuksek": "Bugün uykusuz olduğun için kendini zorlama; bol su iç ve mümkünse 20 dakikalık kısa bir şekerleme yap.",
    "orta": "Enerjini dengeli kullan; öğleden sonra ağır kafein tüketmeyip akşam biraz daha erken yatmayı dene.",
    "dusuk": "Dinç olmanı fırsata çevir! Uzun zamandır ertelediğin bir şeye bugün başlamak için harika bir gün.",
}

AKTIVITELER = [
    # --- Evde sakin ---
    {
        "ad": "Ilık bir duş ve sakin bir dizi/belgesel bölümü",
        "tur": "ev_sakin",
        "uykusuzluk": {"yuksek", "orta"},
        "moral": {"kotu", "normal"},
        "sure": "45-60 dk",
        "neden": "Zihni yormadan gevşemene ve günün stresini atmana yardımcı olur.",
    },
    {
        "ad": "20 dakikalık güç uykusu (power nap) ve bitki çayı",
        "tur": "ev_sakin",
        "uykusuzluk": {"yuksek"},
        "moral": {"kotu", "normal", "iyi"},
        "sure": "30-40 dk",
        "neden": "Uykusuzluk belirgin olduğunda en iyi yatırım kısa bir dinlenmedir.",
    },
    {
        "ad": "Favori rahatlatıcı müziğini açıp hafif esneme hareketleri yapmak",
        "tur": "ev_sakin",
        "uykusuzluk": {"yuksek", "orta"},
        "moral": {"kotu", "normal"},
        "sure": "15-25 dk",
        "neden": "Vücuttaki gerginliği alır ve yormadan moralini biraz yükseltir.",
    },
    {
        "ad": "Sevdiğin bir kitaptan birkaç bölüm okumak veya sesli kitap dinlemek",
        "tur": "ev_sakin",
        "uykusuzluk": {"orta", "dusuk"},
        "moral": {"normal", "iyi"},
        "sure": "30-60 dk",
        "neden": "Ekran molası verip huzurlu ve keyifli bir zaman geçirmeni sağlar.",
    },
    {
        "ad": "Güzel bir yemek ya da tatlı tarifini evde denemek",
        "tur": "ev_sakin",
        "uykusuzluk": {"orta", "dusuk"},
        "moral": {"normal", "iyi"},
        "sure": "45-90 dk",
        "neden": "Hem keyifli hem de sonunda lezzetli bir ödülü olan sakin bir aktivite.",
    },
    {
        "ad": "Film gecesi: Uzun zamandır izlemek istediğin bir filmi açmak",
        "tur": "ev_sakin",
        "uykusuzluk": {"yuksek", "orta", "dusuk"},
        "moral": {"iyi", "normal"},
        "sure": "2 saat",
        "neden": "Keyfini koruyarak evde rahat ve eğlenceli bir akşam geçirebilirsin.",
    },
    {
        "ad": "Kısa bir günlük yazmak (aklındakileri kâğıda dökmek)",
        "tur": "ev_sakin",
        "uykusuzluk": {"yuksek", "orta", "dusuk"},
        "moral": {"kotu"},
        "sure": "15-20 dk",
        "neden": "Stresi ve karmaşık düşünceleri zihninden çıkarıp hafiflemene yarar.",
    },

    # --- Dışarıda / Hareketli ---
    {
        "ad": "Kulaklığını takıp yavaş tempolu 20 dakikalık yürüyüş yapmak",
        "tur": "disari",
        "uykusuzluk": {"yuksek", "orta"},
        "moral": {"kotu", "normal"},
        "sure": "20-30 dk",
        "neden": "Ağır spor yerine temiz hava ve hafif yürüyüş hem uykunu açar hem kafanı dağıtır.",
    },
    {
        "ad": "Parkta veya sahilde oturup kahve/çay eşliğinde gün ışığı almak",
        "tur": "disari",
        "uykusuzluk": {"yuksek", "orta"},
        "moral": {"kotu", "normal", "iyi"},
        "sure": "30-45 dk",
        "neden": "Yorulmadan ortam değiştirmenin ve ruh halini tazelemenin en kolay yolu.",
    },
    {
        "ad": "Orta-yüksek tempolu koşu, bisiklet veya tempolu yürüyüş",
        "tur": "disari",
        "uykusuzluk": {"dusuk"},
        "moral": {"normal", "iyi", "kotu"},
        "sure": "40-60 dk",
        "neden": "Dinç enerjini harekete dökerek endorfin salgılamanı ve çok iyi hissetmeni sağlar.",
    },
    {
        "ad": "Şehrinde daha önce gitmediğin bir sokağı veya müzeyi gezmek",
        "tur": "disari",
        "uykusuzluk": {"orta", "dusuk"},
        "moral": {"iyi", "normal"},
        "sure": "1-3 saat",
        "neden": "Rutinden çıkıp yeni şeyler keşfetmek keyfini daha da artırır.",
    },
    {
        "ad": "Gün batımını izleyip fotoğraf çekmek için kısa bir gezi",
        "tur": "disari",
        "uykusuzluk": {"orta", "dusuk"},
        "moral": {"kotu", "normal", "iyi"},
        "sure": "45-60 dk",
        "neden": "Anda kalmanı sağlar; düşük enerjide bile keyifli bir hedef sunar.",
    },

    # --- Sosyal / Arkadaşlarla ---
    {
        "ad": "Güvendiğin bir arkadaşını veya aile üyesini arayıp kısa bir sohbet etmek",
        "tur": "sosyal",
        "uykusuzluk": {"yuksek", "orta"},
        "moral": {"kotu", "normal"},
        "sure": "15-30 dk",
        "neden": "Dışarı çıkacak enerjin olmasa bile samimi bir ses moralini toparlar.",
    },
    {
        "ad": "Bir arkadaşını eve çağırıp çay/kahve eşliğinde muhabbet veya hafif bir oyun oynamak",
        "tur": "sosyal",
        "uykusuzluk": {"yuksek", "orta"},
        "moral": {"normal", "iyi"},
        "sure": "1-2 saat",
        "neden": "Ev konforundan ayrılmadan güzel vakit geçirmeni sağlar.",
    },
    {
        "ad": "Arkadaşlarınla bir kafede buluşmak veya akşam yemeğine çıkmak",
        "tur": "sosyal",
        "uykusuzluk": {"orta", "dusuk"},
        "moral": {"iyi", "normal"},
        "sure": "2-3 saat",
        "neden": "Sosyal enerjiyle günün tadını çıkarabilirsin.",
    },
    {
        "ad": "Arkadaşlarla kutu oyunu, bowling veya halı saha gibi eğlenceli bir etkinlik",
        "tur": "sosyal",
        "uykusuzluk": {"dusuk"},
        "moral": {"iyi", "normal", "kotu"},
        "sure": "2-3 saat",
        "neden": "Bol kahkaha ve hareket hem stresi unutturur hem de enerjini harika değerlendirir.",
    },
    {
        "ad": "Yakın bir arkadaşınla 'kafa dağıtma' yürüyüşüne çıkmak",
        "tur": "sosyal",
        "uykusuzluk": {"yuksek", "orta", "dusuk"},
        "moral": {"kotu"},
        "sure": "30-45 dk",
        "neden": "Hem hareket hem paylaşım bir arada olunca moral bozukluğu çok daha hızlı hafifler.",
    },

    # --- Üretken / Kendini geliştirme ---
    {
        "ad": "Çalışma masanı veya odanın küçük bir köşesini düzenlemek",
        "tur": "uretken",
        "uykusuzluk": {"yuksek", "orta"},
        "moral": {"kotu", "normal"},
        "sure": "15-25 dk",
        "neden": "Küçük ama somut bir başarı hissi verir; zihnini yormadan toparlar.",
    },
    {
        "ad": "İlgi duyduğun bir konuda 20 dakikalık kısa bir video veya podcast izlemek",
        "tur": "uretken",
        "uykusuzluk": {"yuksek", "orta"},
        "moral": {"normal", "iyi"},
        "sure": "20-30 dk",
        "neden": "Yorgunken bile zahmetsizce yeni bir şey öğrenmeni sağlar.",
    },
    {
        "ad": "Ertelenen küçük bir işi (e-posta, not düzeni, liste) tamamlamak",
        "tur": "uretken",
        "uykusuzluk": {"orta"},
        "moral": {"normal", "kotu"},
        "sure": "25-35 dk",
        "neden": "Üzerindeki zihinsel yükü azaltıp günün geri kalanını rahatlatır.",
    },
    {
        "ad": "Mini bir proje, kodlama alıştırması veya çizim/yazı çalışması yapmak",
        "tur": "uretken",
        "uykusuzluk": {"dusuk"},
        "moral": {"iyi", "normal"},
        "sure": "1-2 saat",
        "neden": "Yüksek odak ve iyi moralle üretkenlikten maksimum keyif alırsın.",
    },
    {
        "ad": "Gelecek haftayı planlamak ve kendine küçük hedefler belirlemek",
        "tur": "uretken",
        "uykusuzluk": {"orta", "dusuk"},
        "moral": {"kotu", "normal", "iyi"},
        "sure": "20-30 dk",
        "neden": "Kontrol duygusunu geri kazandırır ve stresi azaltmaya yardımcı olur.",
    },
]


def soru_sor(baslik, secenekler):
    print("\n{}".format(baslik))
    for anahtar in sorted(secenekler.keys()):
        print("  {}) {}".format(anahtar, secenekler[anahtar][1]))

    while True:
        secim = input("Seçiminiz: ").strip()
        if secim in secenekler:
            return secenekler[secim][0]
        print("Lütfen geçerli bir numara girin ({}).".format(", ".join(sorted(secenekler.keys()))))


def uygunluk_puani(aktivite, uykusuzluk, moral, istenen_tur):
    puan = 0

    if istenen_tur == "fark_etmez":
        puan += 3
    elif aktivite["tur"] == istenen_tur:
        puan += 5

    if uykusuzluk in aktivite["uykusuzluk"]:
        puan += 3
    else:
        # Uyumsuz seviyelerde küçük ceza, özellikle çok uykusuzsa ağır aktiviteden kaçın
        if uykusuzluk == "yuksek" and "dusuk" in aktivite["uykusuzluk"] and "orta" not in aktivite["uykusuzluk"]:
            puan -= 4
        else:
            puan -= 1

    if moral in aktivite["moral"]:
        puan += 2

    return puan


def onerileri_sirala(uykusuzluk, moral, istenen_tur):
    skorlu = []
    for aktivite in AKTIVITELER:
        puan = uygunluk_puani(aktivite, uykusuzluk, moral, istenen_tur)
        # Aynı puanlı önerilerin her seferinde farklı sırada gelmesi için küçük rastgelelik
        skorlu.append((puan, random.random(), aktivite))

    skorlu.sort(key=lambda item: (item[0], item[1]), reverse=True)
    return [item[2] for item in skorlu]


def oneriyi_goster(oneri, uykusuzluk, sira, toplam):
    print("\n" + "=" * 52)
    print("BUGÜNÜN ÖNERİSİ ({}/{})".format(sira, toplam))
    print("=" * 52)
    print("Aktivite : {}".format(oneri["ad"]))
    print("Kategori : {}".format(TUR_ETIKETLERI[oneri["tur"]]))
    print("Süre     : {}".format(oneri["sure"]))
    print("Neden?   : {}".format(oneri["neden"]))
    print("-" * 52)
    print("İpucu    : {}".format(UYKU_IPUCLARI[uykusuzluk]))
    print("=" * 52)


def main():
    print("=== GÜNLÜK AKTİVİTE ÖNERİ UYGULAMASI ===")
    print("Bugünkü durumuna göre sana en uygun aktiviteyi seçelim.")

    while True:
        uykusuzluk = soru_sor("1) Bugün ne kadar uykusuz / yorgunsun?", UYKUSUZLUK_SECENEKLERI)
        moral = soru_sor("2) Bugün moralin nasıl?", MORAL_SECENEKLERI)
        istenen_tur = soru_sor("3) Nasıl bir aktivite yapmak istersin?", TUR_SECENEKLERI)

        oneriler = onerileri_sirala(uykusuzluk, moral, istenen_tur)
        gosterilen_indeks = 0
        max_oneri = min(5, len(oneriler))

        while True:
            oneriyi_goster(oneriler[gosterilen_indeks], uykusuzluk, gosterilen_indeks + 1, max_oneri)

            print("\nNe yapmak istersin?")
            print("  1) Başka bir öneri göster")
            print("  2) Cevapları değiştir (yeni değerlendirme)")
            print("  3) Çıkış")

            devam = input("Seçiminiz: ").strip()
            if devam == "1":
                gosterilen_indeks += 1
                if gosterilen_indeks >= max_oneri:
                    print("\nEn uygun önerilerin hepsini gördün, başa dönülüyor.")
                    gosterilen_indeks = 0
            elif devam == "2":
                break
            elif devam == "3":
                print("\nGüzel bir gün geçirmeni dilerim!")
                return
            else:
                print("Lütfen 1, 2 veya 3 girin.")


if __name__ == "__main__":
    main()
