def bin_to_dec(binarni_cislo):
    # funkce spocita hodnotu predavaneho binarniho cisla (binarni_cislo muze byt str i int!!!)
    # 111 -> 7
    # "101" -> 5

    # Prevedeme vstup na text
    binarni_cislo = str(binarni_cislo)

    vysledek = 0
    mocnina = 0

    # Prochazime jednotlive cislice binarniho cisla
    for cislice in reversed(binarni_cislo):
        vysledek = vysledek + int(cislice) * (2 ** mocnina)
        mocnina = mocnina + 1

    return vysledek


def test_bin_to_dec():
    assert bin_to_dec("0") == 0
    assert bin_to_dec(1) == 1
    assert bin_to_dec("100") == 4
    assert bin_to_dec(101) == 5
    assert bin_to_dec("010101") == 21
    assert bin_to_dec(10000000) == 128

    print("Vsechny testy probehly uspesne.")


# Spusteni testu
test_bin_to_dec()

# Ověření příkladu ze zadání
print(bin_to_dec("10011101"))

# V zadání byla chyba (číslo 10011101 je 157, ne 167)