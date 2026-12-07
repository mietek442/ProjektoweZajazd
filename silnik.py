import random
from ocena import ocen_ruch

kolory = ["czerwony", "żółty", "zielony", "pomarańczowy", "niebieski", "czarny", "fioletowy"]


def zajazd(x):
    wynik = random.sample(kolory, 4)

    if len(x) != 4:
        print("Podano złą liczbę kolorów!")
    else:
        kod = wynik
        trafienia = ocen_ruch(kod, x)
        return trafienia