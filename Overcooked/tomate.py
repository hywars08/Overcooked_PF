from ingrediente import Ingrediente

# Representa un tomate entero, cortado o triturado.
class Tomate(Ingrediente):
    def __init__(self, x: int, y: int):
        super().__init__(x, y)
        self.cortado = False
        self.triturado = False

    def cortar(self):
        # La tabla corta el tomate si todavía no está triturado.
        if not self.triturado:
            self.cortado = True

    def triturar(self):
        # La batidora puede triturar un tomate entero o cortado.
        self.triturado = True

    def dibujar_tomate(
        self, casilla_pyxeles: int, imagen_entero: tuple, imagen_cortado: tuple, imagen_triturado: tuple):
        # El estado triturado tiene prioridad al elegir la imagen.
        if self.triturado:
            imagen = imagen_triturado
        elif self.cortado:
            imagen = imagen_cortado
        else:
            imagen = imagen_entero

        self.dibujar_item(casilla_pyxeles, imagen)

    


