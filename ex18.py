n = int(input("Digite um número inteiro maior que zero: "))
if n > 0:
    soma = sum(int(d) for d in str(n))
    print("Soma dos algarismos:", soma)
else:
    print("Número inválido")

nota1 = float(input("Digite a primeira nota: "))
nota2 = float(input("Digite a segunda nota: "))
nota3 = float(input("Digite a terceira nota: "))
media = (nota1*1 + nota2*1 + nota3*2) / 4
print("Média:", media)
if media >= 60:
    print("Aprovado")
else:
    print("Reprovado")