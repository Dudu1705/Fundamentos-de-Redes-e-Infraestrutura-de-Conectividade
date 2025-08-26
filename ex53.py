class Aluno:
    def __init__(self, nome, ra, n1, n2, n3, n4):
        self.nome = nome
        self.ra = ra
        self.notas = [n1, n2, n3, n4]

    def Mostrar_situacao(self):
        media = sum(self.notas) / len(self.notas)
        if media >= 7:
            return f"Aprovado (Média: {media:.1f})"
        elif 5 <= media < 7:
            return f"Exame (Média: {media:.1f})"
        else:
            return f"Reprovado (Média: {media:.1f})"
        
a = Aluno("João", "12345", 7.5, 8.0, 6.0, 5.5)
print(a.Mostrar_situacao())