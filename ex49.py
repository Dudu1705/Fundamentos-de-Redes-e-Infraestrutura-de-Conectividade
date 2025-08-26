def consumo_carro(dist, litros):
    consumo = dist/litros
    if consumo < 8:
        return "Gasta muito!"
    elif 8 <= consumo <= 15:
        return "Econômico!"
    else:
        return "Super econômico!"