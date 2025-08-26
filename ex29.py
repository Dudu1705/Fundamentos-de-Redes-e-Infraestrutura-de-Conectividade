dist = float(input("Digite a distância percorrida (Km): "))
litros = float(input("Digite os litros consumidos: "))
consumo = dist / litros
print("Consumo:", consumo, "Km/l")
if consumo < 8:
    print("Venda o carro!")
elif 8 <= consumo <= 14:
    print("Econômico!")
else:
    print("Super econômico!")