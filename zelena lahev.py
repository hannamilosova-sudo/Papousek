def sklonuj_lahve(pocet):
    if pocet == 1:
        return "1 zelená láhev"
    elif 2 <= pocet <= 4:
        return f"{pocet} zelené láhve"
    else:
        return f"{pocet} zelených láhví"

for i in range(10, 0, -1):
    print(f"{sklonuj_lahve(i)} stojí na stole a jedna spadne")
