from objeto import Objeto

# Representa una cebolla entera, cortada o triturada.
class Cebolla(Objeto):

    def __init__(self, x: int, y: int):
        super().__init__(x, y)
        self.cortado = False
        self.triturado = False

    def cortar(self):
        # La tabla corta la cebolla si todavía no está triturada.
        if not self.triturado:
            self.cortado = True

    def triturar(self):
        # La batidora tritura la cebolla tal como llega.
        self.triturado = True

    def dibujar_cebolla(
        self, casilla_pyxeles: int, imagen_entera: tuple,
        imagen_cortada: tuple, imagen_triturada: tuple
    ):
        # Si se cortó y después se trituró, se muestra triturada.
        if self.triturado:
            imagen = imagen_triturada
        elif self.cortado:
            imagen = imagen_cortada
        else:
            imagen = imagen_entera

        self.dibujar_item(casilla_pyxeles, imagen)