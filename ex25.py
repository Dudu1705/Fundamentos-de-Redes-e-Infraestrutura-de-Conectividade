print("1- Soma de 2 números")
print("2- Diferença entre 2 números (maior pelo menor)")
print("3- Produto entre 2 números")
print("4- Divisão entre 2 números (denominador não pode ser zero)")
op = int(input("Escolha a opção: "))
a = float(input("Digite o primeiro número: "))
b = float(input("Digite o segundo número: "))
if op == 1:
    print("Resultado:", a + b)
elif op == 2:
    print("Resultado:", abs(a - b))
elif op == 3:
    print("Resultado:", a * b)
elif op == 4:
    if b != 0:
        print("Resultado:", a / b)
    else:
        print("Erro: denominador zero")
else:
    print("Opção inválida")