"""Giriş denetimi ve geçiş kararı. Herhangi bir dış hizmet gerektirmez."""
from decimal import Decimal, InvalidOperation


def puan_degeri(girdi):
    """Geçerli puanı 0 ile 100 arasında ondalık sayıya dönüştür."""
    if girdi is None:
        return None
    if isinstance(girdi, bool) or not isinstance(girdi, (int, float, str, Decimal)):
        raise ValueError("Geçersiz puan türü")
    yazi = str(girdi).strip().replace(",", ".")
    if len(yazi) > 22 or not yazi or yazi.count(".") > 1 or not yazi.replace(".", "").isdecimal():
        raise ValueError("Puan sayı olmalı")
    try:
        deger = Decimal(yazi)
    except InvalidOperation as hata:
        raise ValueError("Puan okunamadı") from hata
    if not deger.is_finite() or not 0 <= deger <= 100:
        raise ValueError("Puan 0–100 aralığında olmalı")
    return deger


def sinav_karari(puanlar, zorunlu=2):
    """Sonuçların adedi ve geçerliliği, eşik kontrolünden önce doğrulanır."""
    if type(zorunlu) is not int or zorunlu < 1:
        raise ValueError("Zorunlu sınav sayısı geçersiz")
    if not isinstance(puanlar, (list, tuple)) or len(puanlar) != zorunlu:
        return "bekle"
    sonuclar = [puan_degeri(p) for p in puanlar]
    if any(p is None for p in sonuclar):
        return "bekle"
    return "ilerle" if all(p > 60 for p in sonuclar) else "tekrar"


class Denemeler:
    """Aynı işlem iki kez geldiğinde, bellekteki ilk sonucu koru."""

    def __init__(self):
        self.sonuclar = {}

    def isle(self, deneme, puanlar):
        if not deneme or not isinstance(deneme, str):
            raise ValueError("Deneme kimliği eksik")
        sayilar = tuple(puan_degeri(p) for p in puanlar)
        if deneme in self.sonuclar:
            once, sonuc = self.sonuclar[deneme]
            if once != sayilar:
                raise ValueError("Aynı denemedeki sonuç değişti. İnceleme gerekli.")
            return sonuc, False
        karar = sinav_karari(sayilar)
        if karar != "bekle":
            self.sonuclar[deneme] = (sayilar, karar)
        return karar, karar != "bekle"

