class BinarniCislo:

    # Konstruktor
    def __init__(self, binarni_cislo):
        self.binarni_cislo = str(binarni_cislo)

    # Metoda pro prevod na desitkovou soustavu
    def preved_na_desitkove(self):

        vysledek = 0
        mocnina = 0

        # Prochazime binarni cislo zprava doleva
        for cislice in reversed(self.binarni_cislo):

            vysledek = vysledek + int(cislice) * (2 ** mocnina)

            mocnina = mocnina + 1

        return vysledek


# Funkce podle puvodniho zadani
def bin_to_dec(binarni_cislo):

    cislo = BinarniCislo(binarni_cislo)

    return cislo.preved_na_desitkove()


# Testovaci funkce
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

# Vyzkouseni dalsiho prikladu
print(bin_to_dec("10011101"))