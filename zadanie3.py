wyniki = (45, 67, 82, 90, 55, 74, 100, 61)
srednia = sum(wyniki) / len(wyniki)
print(f"Średnia ocen: {srednia:.2f}")


powyzej_sredniej = [w for w in wyniki if w > srednia]
print(f"Wyniki powyżej średniej: {powyzej_sredniej}")


zdali = len([w for w in wyniki if w >= 60])
print(f"Liczba osób, które zdały test: {zdali}")

if 100 in wyniki:
    print("Gratulacje dla najlepszego uczestnika!")
