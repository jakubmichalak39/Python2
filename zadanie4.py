
produkty = ("mleko", "chleb", "masło", "ser", "jabłka", "banany", "kawa", "herbata", "cukier", "sól")
koszyk = []

for i in range(3):
    produkt = input(f"Podaj produkt {i+1}: ").lower()
    if produkt in produkty:
        koszyk.append(produkt)
    else:
        print(f"Produkt '{produkt}' jest niedostępny.")

koszyk.sort()

print("\nProdukty w koszyku:")
for p in koszyk:
    print("-", p)
