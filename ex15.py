horas = float(input("Digite o número de horas trabalhadas: "))
salario = horas * 40.5
if salario > 2500:
    salario -= salario * 0.11
print("Salário líquido:", salario)