trab = float(input("Digite a nota do trabalho de laboratório: "))
aval = float(input("Digite a nota da avaliação semestral: "))
exame = float(input("Digite a nota do exame final: "))
media = (trab*2 + aval*3 + exame*5) / 10
print("Média final:", media)
if 0 <= media <= 2.9:
    print("Reprovado")
elif 3 <= media <= 5.9:
    print("Recuperação")
else:
    print("Aprovado")