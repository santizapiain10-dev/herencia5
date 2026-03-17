from clases.herencia1.figura import Figuras

class Triangulo(Figuras):
    def __init__(self, nombre, base, altura):
        super().__init__(nombre)
        self.base = base
        self.altura = altura

    def Dibujar(self):
        print("Dibujando círculo")

    def EstablecerColor(self):
        print("Estableciendo color")
        
    def ObtenerColor(self):
        print("obteniendo color")

    def __str__(self):
        return super().__str__() + " " + str(self.base) + " " + str(self.altura)