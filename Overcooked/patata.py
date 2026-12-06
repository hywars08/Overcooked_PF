from objeto import Objeto

# Representa una patata entera o cortada.
class Patata(Objeto):

    def __init__(self, x: int, y: int):
        super().__init__(x, y)
        self.cortado = False

    def cortar(self):
        # La tabla llama a este método para cortar la patata.
        self.cortado = True

    def dibujar_patata(
        self, casilla_pyxeles: int, imagen_entera: tuple, imagen_cortada: tuple
    ):
        # Elige el dibujo según si la patata está cortada.
        if self.cortado:
            imagen = imagen_cortada
        else:
            imagen = imagen_entera

        self.dibujar_item(casilla_pyxeles, imagen)
