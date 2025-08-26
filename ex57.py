class Triangulo:
    def __init__(self, ladoA, ladoB, ladoC):
        self.ladoA = ladoA
        self.ladoB = ladoB
        self.ladoC = ladoC

    def calcular_perimetro(self):
        return self.ladoA + self.ladoB + self.ladoC

    def get_maior_lado(self):
        return max(self.ladoA, self.ladoB, self.ladoC)

    def equilatero(self):
        return self.ladoA == self.ladoB == self.ladoC

    def isosceles(self):
        return (self.ladoA == self.ladoB != self.ladoC) or \
               (self.ladoA == self.ladoC != self.ladoB) or \
               (self.ladoB == self.ladoC != self.ladoA)

    def escaleno(self):
        return self.ladoA != self.ladoB and self.ladoA != self.ladoC and self.ladoB != self.ladoC