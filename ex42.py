def calcularTempo(minutos):
    if minutos < 15:
        return 0
    horas = minutos // 60
    if minutos % 60 != 0:
        horas += 1
    if horas <= 1:
        return 9
    else:
        return 9 + (horas-1)*1.5