def consumo_kwh(potencia, horas):
    return (potencia * horas) / 1000

def conta_energia(consumo, valor_kwh):
    return consumo * valor_kwh