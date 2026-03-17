from clases.herencia1.figura import Figuras

class Circulo(Figuras):
    def __init__(self, nombre, radio):
        super().__init__(nombre)
        self.radio = radio

    def Dibujar(self):
        print("Dibujando círculo")

    def EstablecerColor(self):
        print("Estableciendo color")
        
    def ObtenerColor(self):
        print("obteniendo color")

    def __str__(self):
        return super().__str__() + " " + str(self.radio)