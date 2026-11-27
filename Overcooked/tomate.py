
from item import Item


# Representa un tomate entero o cortado.
class Tomate(Item):

    def __init__(self, x: int, y: int):
        super().__init__(x, y)
        self.cortado = False  # El tomate empieza entero.

    def cortar(self):
        # La tabla de cortar llama a este método.
        self.cortado = True

    def dibujar_tomate(
        self, casilla_pyxeles: int, imagen_entero: tuple, imagen_cortado: tuple
    ):
        # Elige la imagen según el estado del tomate.
        if self.cortado:
            imagen = imagen_cortado
        else:
            imagen = imagen_entero

        # Usa el método heredado de Item para dibujarlo.
        self.dibujar_item(casilla_pyxeles, imagen)
