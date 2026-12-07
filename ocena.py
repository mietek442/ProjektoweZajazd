def ocen_ruch(tab, tab2):
    trafienia = 0

    for i in range(4):
        if tab[i] == tab2[i]:
            trafienia = trafienia + 1

    return trafienia
