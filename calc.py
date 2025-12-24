def calc(chislo, osn):
    ost = chislo
    ot = []
    otvet = ''
    if chislo < osn:
        return chislo
    if chislo == osn:
        return 10
    while ost >= osn:
        ot.append(ost % osn)
        ost = ost // osn
    ot.append(ost)
    ot = ot[::-1]
    for j in ot:
        otvet += str(j)
    return int(otvet)
