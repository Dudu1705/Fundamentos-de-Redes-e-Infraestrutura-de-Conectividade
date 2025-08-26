import random
def sorteiaAluno(qtd):
    alunos = []
    for _ in range(qtd):
        nome = input("Digite um nome: ")
        alunos.append(nome)
    escolhido = random.choice(alunos)
    print("O primeiro aluno(a) a apresentar será:", escolhido)