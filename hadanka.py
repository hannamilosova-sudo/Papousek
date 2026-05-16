tajne_cislo = 7
tip = 0
print("Myslim si číslo od 1 do 10. Zkus ho uhodnout!")
while tip != tajne_cislo:
    tip = int(input("Zadej svuj tip: "))

    if tip < tajne_cislo:
        print("To je málo! Zkus větší.")
    elif tip > tajne_cislo:
        print("To je moc! Zkus menší.")


print("Gratuluji! Uhodla jsi to!")

