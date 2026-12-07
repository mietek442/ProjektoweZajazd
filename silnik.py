import random
# kolory = ["czerwony", "żółty", "zielony", "pomarańczowy", "niebieski", "czarny", "fioletowy"]
kolory = ["czerwony", "żółty", "zielony", "pomarańczowy", "niebieski", "czarny", "fioletowy"]


def losuj_kod():
    wynik = random.sample(kolory, 4)
    return wynik


def zajazd(x):
    if len(x) != 4:

        print("podaj 4 kolory!")
        return False
    
    tabwynik = []
    for kolor in x:

        if kolor not in kolory:
            print("Nie ma koloru:", kolor)
            return False

        if kolor in tabwynik:
            print("kolory nie mogą się powtarzać")
            return False
        tabwynik.append(kolor)

    return True
