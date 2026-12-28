def karar(puan):
    if puan > 60:
        return "ilerle"
    return "tekrar"

kayıt = {"puan": 60.00}
puan = kayıt["puan"]
sonuç = karar(puan)
print(sonuç)
