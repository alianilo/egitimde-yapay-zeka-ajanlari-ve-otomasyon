puanlar = [80, 60]
sonuç = "ilerle"

for puan in puanlar:
    if puan <= 60:
        sonuç = "tekrar"
        break

print(sonuç)
