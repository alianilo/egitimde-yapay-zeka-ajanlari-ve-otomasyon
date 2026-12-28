"""Çalıştırma komutu: python -m unittest discover -s python -v"""
import unittest

from akis import denetle, ornekler
from kurallar import Denemeler, puan_degeri, sinav_karari
from ses_sirasi import SozSirasi, prova


class AjanTesti(unittest.TestCase):
    def test_dort_senaryo(self):
        self.assertEqual([v["izin"] for v in ornekler().values()], [True, True, True, False])

    def test_anlamsiz_kod(self):
        self.assertEqual(denetle("?", "hint", "different"), ("değerlendirme", False))

    def test_gozlemle_uyumsuz_yontem(self):
        self.assertEqual(denetle("independent", "hint", "explain"), ("öğretim", False))

    def test_ajan_gecis_veremez(self):
        self.assertEqual(denetle("independent", "why", "pass"), ("uygulama", False))

    def test_bicim(self):
        with self.assertRaises(ValueError):
            denetle(None, "why", "different")


class SinavTesti(unittest.TestCase):
    def test_esik(self):
        for puan, beklenen in [(0, "tekrar"), ("59,99", "tekrar"), (60, "tekrar"),
                               ("60.01", "ilerle"), (100, "ilerle")]:
            with self.subTest(puan=puan):
                self.assertEqual(sinav_karari([80, puan]), beklenen)

    def test_ortalama_yetmez(self):
        self.assertEqual(sinav_karari([60, 100]), "tekrar")

    def test_eksik_kayit(self):
        for v in ([], [80], [100, None], [20, None], [80, 80, 80]):
            self.assertEqual(sinav_karari(v), "bekle")

    def test_kotuye_kullanim(self):
        for v in (True, False, -1, 101, "NaN", "1e2", " ", {}, "∞", "1.5.7"):
            with self.subTest(puan=v), self.assertRaises(ValueError):
                puan_degeri(v)

    def test_farkli_sayida_zorunlu_sinav(self):
        self.assertEqual(sinav_karari([70, 85, 91], 3), "ilerle")

    def test_tekrarlanan_istek(self):
        d = Denemeler()
        self.assertEqual(d.isle("a", [80, None]), ("bekle", False))
        self.assertEqual(d.isle("a", [80, 61]), ("ilerle", True))
        self.assertEqual(d.isle("a", ["80.00", 61]), ("ilerle", False))
        with self.assertRaises(ValueError):
            d.isle("a", [80, 60])


class SesTesti(unittest.TestCase):
    def test_elle_izin(self):
        self.assertEqual(prova()[2][1], "izin bekleniyor")

    def test_otomatik_izin(self):
        self.assertEqual(prova(True)[2][1], "yanıt sırası")

    def test_erken_izin_ve_yanlis_soru(self):
        tur = SozSirasi()
        tur.isle("ses", "1")
        tur.isle("izin", "1")
        tur.isle("sessizlik", "2")
        self.assertEqual(tur.durum, "dinliyor")
        self.assertEqual(tur.izin_sayisi, 0)

    def test_ayni_soru_ikinci_yaniti_baslatamaz(self):
        tur = SozSirasi()
        for olay in ("ses", "sessizlik", "metin", "izin", "izin", "ses bitti", "ses"):
            tur.isle(olay, "tek")
        self.assertEqual((tur.durum, tur.izin_sayisi), ("hazır", 1))

    def test_uc_turdan_sonra_dur(self):
        tur = SozSirasi(True)
        for soru in ("1", "2", "3", "4"):
            for olay in ("ses", "sessizlik", "metin", "ses bitti"):
                tur.isle(olay, soru)
        self.assertEqual((tur.durum, tur.izin_sayisi), ("kapalı", 3))

    def test_kapatma_kalici(self):
        tur = SozSirasi()
        tur.isle("ses", "1")
        tur.isle("kapat", "1")
        self.assertEqual(tur.isle("metin", "1"), "kapalı")


if __name__ == "__main__":
    unittest.main()

