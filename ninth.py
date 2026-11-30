def dec_to_bin(cislo):
    # funkce prevede cislo na binarni reprezentaci (cislo muze byt str i int!!!)
    # 7 -> "111"
    # 5 -> "101"

    # Prevedeme vstup na cele cislo
    cislo = int(cislo)

    # Vysledny binarni retezec
    vysledek = ""

    # Nula je specialni pripad
    if cislo == 0:
        return "0"

    # Prevod pomoci deleni dvema
    while cislo > 0:
        zbytek = cislo % 2

        vysledek = str(zbytek) + vysledek

        cislo = cislo // 2

    return vysledek


# Testovaci funkce
def test_dec_to_bin():
    assert dec_to_bin("0") == "0"
    assert dec_to_bin(1) == "1"
    assert dec_to_bin("100") == "1100100"
    assert dec_to_bin(101) == "1100101"
    assert dec_to_bin(127) == "1111111"
    assert dec_to_bin("128") == "10000000"

    print("Všechny testy proběhly úspěšně.")


# Spusteni testu pomoci pytest
# Samostatne vyzkouseni funkce:
print(dec_to_bin(167))