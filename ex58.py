class AlunoAcademia:
    def __init__(self, nome, idade, peso, altura, mensalidade=120.0):
        self.nome = nome
        self.idade = idade
        self.peso = peso
        self.altura = altura
        self.mensalidade = mensalidade

    def calcular_imc(self):
        return self.peso / (self.altura ** 2)

    def obter_valor_mensalidade(self):
        if self.idade < 18:
            return self.mensalidade * 0.9  # 10% de desconto
        return self.mensalidade