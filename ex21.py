mes = int(input("Digite um número entre 1 e 12: "))
meses = ["Janeiro","Fevereiro","Março","Abril","Maio","Junho","Julho","Agosto","Setembro","Outubro","Novembro","Dezembro"]
if 1 <= mes <= 12:
    print(meses[mes-1])
else:
    print("Número inválido")