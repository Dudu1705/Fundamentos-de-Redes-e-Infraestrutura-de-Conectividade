altura = float(input("Digite a altura: "))
sexo = input("Digite o sexo (M/F): ").upper()
if sexo == "M":
    print("Peso ideal:", (72.7 * altura) - 58)
elif sexo == "F":
    print("Peso ideal:", (62.1 * altura) - 44.7)