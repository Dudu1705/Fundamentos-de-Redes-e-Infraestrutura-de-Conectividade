valor = float(input("Digite o valor do produto: "))
estado = input("Digite o estado (MG, SP, RJ, MS): ").upper()
if estado == "MG":
    print("Preço final:", valor * 1.07)
elif estado == "SP":
    print("Preço final:", valor * 1.12)
elif estado == "RJ":
    print("Preço final:", valor * 1.15)
elif estado == "MS":
    print("Preço final:", valor * 1.08)
else:
    print("Estado inválido")