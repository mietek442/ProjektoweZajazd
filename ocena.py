def ocen_ruch(tab, tab2):
    wynik = 0
    i = 0
    #int i 
    while i < 4:

        if tab[i] == tab2[i]:
            wynik = wynik + 1

        i = i + 1

    return wynik