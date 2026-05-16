cisla = list(range(10, 0, -1))
for cislo in cisla:
    print(cislo)

    zelenina = ["zelí", "okurka", "rajče", "paprika", "ředkev", "mrkev", "brokolice"]
    ovoce = ["jablko", "hruška", "pomeranč", "jahoda", "banán", "kiwi", "malina"]
    pocet = 0
    pokracovat = "ano"

    while pokracovat == "ano":
        slovo = input("Zadej název libovolného ovoce nebo zeleniny: ")
        pocet += 1

        if slovo in ovoce:
            print("Zadal jsi ovoce")
        elif slovo in zelenina:
            print("Zadal jsi zeleninu")
        else:
            print("Tvoje slovo nemám v seznamu")

        pokracovat = input("Přeješ si zadat další slovo? (ano/ne) ")

    print("Zadal jsi", pocet, "slov")