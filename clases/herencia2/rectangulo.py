from clases.herencia1.figura import Figuras

class Rectangulo(Figuras):
    def __init__(self, nombre, punto1, punto2):
        super().__init__(nombre)
        self.punto1 = punto1
        self.punto2 = punto2


    def Dibujar(self):
        print("Dibujando círculo")

    def EstablecerColor(self):
        print("Estableciendo color")
        
    def ObtenerColor(self):
        print("obteniendo color")

    def __str__(self):
        return super().__str__() + " Punto1: " + str(self.punto1) + " " + str(self.punto2)