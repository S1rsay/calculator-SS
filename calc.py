def calc(chislo, osn):
    ost = chislo
    ot = []
    otvet = ''
    for i in range(len(str(chislo))):
        ot.append(ost % osn)
        ost = ost // osn
    ot = ot[::-1]
    for j in ot:
        otvet += str(j)
    return int(otvet)