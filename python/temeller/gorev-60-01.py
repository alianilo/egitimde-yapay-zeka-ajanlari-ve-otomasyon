def karar(puan):
    if puan > 60:
        return "ilerle"
    return "tekrar"

kayıt = {"puan": 60.01}
puan = kayıt["puan"]
sonuç = karar(puan)
print(sonuç)
