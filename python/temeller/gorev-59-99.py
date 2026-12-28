def karar(puan):
    if puan > 60:
        return "ilerle"
    return "tekrar"

kayıt = {"puan": 59.99}
puan = kayıt["puan"]
sonuç = karar(puan)
print(sonuç)
