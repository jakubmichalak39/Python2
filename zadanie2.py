
kilometry = float(input("Podaj kilometry:"))
spalanie = float(input("Podaj średnie spalanie:"))
cena_paliwa = float(input("Podaj cenę paliwa:"))
paliwo = (kilometry / 100) * spalanie
koszt = paliwo * cena_paliwa

print(f"\nZużyjesz około {paliwo:.2f} litrów paliwa.")
print(f"Koszt podróży wyniesie około {koszt:.2f} zł.")



pasazerowie = input("Podaj liczbę pasażerow: ")

if pasazerowie:
    pasazerowie = int(pasazerowie)
    koszt_na_osobe = koszt / pasazerowie
    print(f"Cena podróży na osobę: {koszt_na_osobe:.2f} zł")

if kilometry > 500:
    print("Długa tras,  zaplanuj przerwy na odpoczynek!")
