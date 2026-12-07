from silnik import losuj_kod, zajazd, kolory
from ocena import ocen_ruch

kod = losuj_kod()
proby=0
wygrana = False

print("Mastermind")
print("dostepne kolory :", kolory)

while wygrana == False:
    x = input("Wpisz 4 rozne kolory po spacji: ")
    x=x.lower()
    tablicagracza = x.split()

    if zajazd(tablicagracza):
        proby = proby + 1
        wynik=ocen_ruch(kod, tablicagracza)
        print("trafienia:", wynik)

        if wynik == 0:
            print("nic nie trafiles")
        else:
            for i in range(4):
                if tablicagracza[i] == kod[i]:
                    pozycja = i + 1
                    print("trafiona pozycja :", pozycja)

        if wynik == 4:
            wygrana=True
        else:
            print("liczba prob:", proby)

print("wygałes")
print("Liczba prób :", proby)