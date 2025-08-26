preco = float(input("Digite o valor de aquisição: "))
if preco < 50:
    print("Preço de venda:", preco * 1.45)
else:
    print("Preço de venda:", preco * 1.30)