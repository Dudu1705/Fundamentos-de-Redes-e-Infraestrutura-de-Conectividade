print("1 - Soma\n2 - Subtração\n3 - Multiplicação\n4 - Divisão")
op = int(input("Escolha a operação: "))
x = float(input("Digite o primeiro valor: "))
y = float(input("Digite o segundo valor: "))
if op == 1:
    print("Resultado:", x + y)
elif op == 2:
    print("Resultado:", x - y)
elif op == 3:
    print("Resultado:", x * y)
elif op == 4:
    if y != 0:
        print("Resultado:", x / y)
    else:
        print("Divisão por zero não permitida")
else:
    print("Opção inválida")
