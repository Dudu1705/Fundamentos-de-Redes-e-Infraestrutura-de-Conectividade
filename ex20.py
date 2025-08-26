dia = int(input("Digite um número entre 1 e 7: "))
dias = ["Domingo","Segunda-feira","Terça-feira","Quarta-feira","Quinta-feira","Sexta-feira","Sábado"]
if 1 <= dia <= 7:
    print(dias[dia-1])
else:
    print("Número inválido")