a = int(input("Digite o primeiro número: "))
b = int(input("Digite o segundo número: "))
if a == b:
    print("Números iguais")
else:
    print("Maior:", max(a, b))
    print("Diferença:", abs(a-b))