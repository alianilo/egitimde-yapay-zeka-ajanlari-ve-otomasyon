"""Sunumdaki Ada deneyinin çevrimdışı durum makinesi. Ses kaydetmez."""


class SozSirasi:
    def __init__(self, otomatik=False):
        self.otomatik = otomatik
        self.durum = "hazır"
        self.soru = None
        self.izin_sayisi = 0
        self.bitenler = set()

    def isle(self, olay, soru):
        if not soru or not isinstance(soru, str):
            raise ValueError("Soru kimliği gerekli")
        if self.durum == "kapalı":
            return self.durum
        if olay == "kapat":
            self.durum = "kapalı"
        elif olay == "ses" and self.durum == "hazır" and soru not in self.bitenler:
            self.soru = soru
            self.durum = "dinliyor"
        elif soru != self.soru:
            return self.durum
        elif olay == "sessizlik" and self.durum == "dinliyor":
            self.durum = "metin bekleniyor"
        elif olay == "metin" and self.durum == "metin bekleniyor":
            self.durum = "izin bekleniyor"
            if self.otomatik:
                return self.isle("izin", soru)
        elif olay == "izin" and self.durum == "izin bekleniyor":
            self.izin_sayisi += 1
            self.durum = "yanıt sırası"
        elif olay == "ses bitti" and self.durum == "yanıt sırası":
            self.bitenler.add(soru)
            self.soru = None
            self.durum = "kapalı" if self.izin_sayisi >= 3 else "hazır"
        return self.durum


def prova(otomatik=False):
    akis = SozSirasi(otomatik)
    olaylar = ["ses", "sessizlik", "metin"]
    if not otomatik:
        olaylar.append("izin")
    olaylar.append("ses bitti")
    return [(o, akis.isle(o, "soru-1")) for o in olaylar]


if __name__ == "__main__":
    for kip in (False, True):
        print("Otomatik" if kip else "Elle izin")
        for olay, sonuc in prova(kip):
            print(f"  {olay:14} → {sonuc}")

