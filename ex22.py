b_maior = float(input("Digite a base maior: "))
b_menor = float(input("Digite a base menor: "))
h = float(input("Digite a altura: "))
if b_maior > 0 and b_menor > 0 and h > 0:
    area = ((b_maior + b_menor) * h) / 2
    print("Área do trapézio:", area)
else:
    print("Valores inválidos")