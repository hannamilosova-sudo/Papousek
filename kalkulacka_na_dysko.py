ucet = float(input("Kolik stal celý nákup/večeře KČ?"))
dysko = ucet * 0.1

print(f"Měla bys nechat dysko: {dysko}KČ")
if dysko > 100:
    print("To byl ale pořadný nakup! Čišnik bude mít radost.")
else:
    print("DIky za zadaní!")