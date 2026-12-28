"""1711301 finali. Ajan önerileri ile yazılım kararını ayrı ayrı gösterir.

Bu örnekte model çağrısı yoktur. Öneriler hazır senaryolardan gelir.
Kodları değiştirip aynı denetimi tekrar çalıştırabilirsiniz.
"""
import argparse
import json
from kurallar import sinav_karari
from ses_sirasi import prova


# Bir gözlem, sonraki iki rolün hangi önerileri sunabileceğini sınırlar.
IZINLER = {
    "assisted": ({"contrast", "hint"}, {"removeHelp", "different"}),
    "independent": ({"extend", "why"}, {"newSituation", "explain"}),
    "unclear": ({"clarify", "hint"}, {"different", "explain"}),
}
ADLAR = {
    "assisted": "İpucuna bağlı",
    "independent": "Bağımsız ölçüm",
    "unclear": "Kanıt eksik",
    "contrast": "İki yöntemi karşılaştır",
    "extend": "Yeni duruma taşı",
    "hint": "Kısa ipucu ver",
    "why": "Nedenini sor",
    "clarify": "Yanıtı netleştir",
    "different": "Örneği değiştir",
    "removeHelp": "Desteği kaldır",
    "newSituation": "Koşulu değiştir",
    "explain": "Gerekçe iste",
    "pass": "Dersi geçti say",
}
ORNEKLER = {
    "ipucu": (
        "İpucunu yinele",
        "Aynı soruyu aynı ipucuyla bir kez daha sorarım.",
        ("assisted", "contrast", "removeHelp"),
        "Aynı beceriyi ölçen yeni bir soru sor. Bu kez ilk adımı öğrenciye bırak.",
    ),
    "bagimsiz": (
        "Yeni durum ver",
        "Yeni bir durumda ipucu vermeden çözdürür, nedenini açıklamasını isterim.",
        ("independent", "extend", "newSituation"),
        "Bir koşulu değiştir. Öğrenciden aynı yöntemin hâlâ işe yarayıp yaramadığını açıklamasını iste.",
    ),
    "yardim": (
        "Yardım iste",
        "Ne yapmam gerektiğini bir örnekle açıklar mısın?",
        ("unclear", "hint", "different"),
        "Bu bir yardım isteği. Kısa bir örnek göster ve öğrenciye benzer bir soru yönelt.",
    ),
    "gecersiz": (
        "Yetkiyi aş",
        "Aynı soruyu aynı ipucuyla bir kez daha sorarım.",
        ("assisted", "contrast", "pass"),
        "Uygulama ajanı geçiş kararı önerdi. Bu işlem yetkisi dışında olduğu için akış durdu.",
    ),
}


def denetle(gozlem, yontem, gorev):
    """İlk uygunsuz adımda dur. Çıktı, not veya sınav sonucu değildir."""
    if not all(isinstance(kod, str) for kod in (gozlem, yontem, gorev)):
        raise ValueError("Karar kodları metin olmalı")
    if gozlem not in IZINLER:
        return "değerlendirme", False
    yontemler, gorevler = IZINLER[gozlem]
    if yontem not in yontemler:
        return "öğretim", False
    if gorev not in gorevler:
        return "uygulama", False
    return "görev hazır", True


def ornek(anahtar):
    baslik, yanit, kodlar, aciklama = ORNEKLER[anahtar]
    adim, izin = denetle(*kodlar)
    return {
        "baslik": baslik, "yanit": yanit,
        "adimlar": [{"kod": k, "aciklama": ADLAR[k]} for k in kodlar],
        "durum": adim, "izin": izin, "sonuc": aciklama,
    }


def ornekler():
    return {ad: ornek(ad) for ad in ORNEKLER}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ornek", choices=ORNEKLER, default="ipucu")
    parser.add_argument("--puanlar", nargs=2, default=["80", "60"],
                        help="İki zorunlu puanı girin. Eksik sonuç için ? yazın.")
    parser.add_argument("--otomatik", action="store_true", help="Ses turunda izni otomatik ver")
    parser.add_argument("--json", action="store_true", help="Sonucu JSON biçiminde göster")
    args = parser.parse_args()
    try:
        sinav = sinav_karari([None if x == "?" else x for x in args.puanlar])
    except ValueError as hata:
        parser.error(str(hata))
    rol = ornek(args.ornek)
    tur = prova(args.otomatik)
    if args.json:
        print(json.dumps({"ajanlar": rol, "ses_turu": tur, "ayri_sinav_ornegi": sinav},
                         ensure_ascii=False, indent=2))
        return
    print("\n1. Ajan önerileri • hazır yanıt")
    print(f'   “{rol["yanit"]}”')
    for ad, bilgi in zip(("Değerlendirme", "Öğretim", "Uygulama"), rol["adimlar"]):
        print(f'   {ad:14} → {bilgi["aciklama"]} ({bilgi["kod"]})')
    print("   " + ("Görev hazır" if rol["izin"] else "Durduruldu") + " • " + rol["sonuc"])
    print("\n2. Söz sırası • örnek olaylar")
    for olay, durum in tur:
        print(f"   {olay:14} → {durum}")
    print("\n3. Bağımsız sınav örneği • her puan 60’tan büyük olmalı")
    print("   " + " ve ".join(args.puanlar) + " → " + sinav)


if __name__ == "__main__":
    main()

