from objeto import Objeto

# Representa un chorizo entero o cortado.
class Chorizo(Objeto):

    def __init__(self, x: int, y: int):
        super().__init__(x, y)
        self.cortado = False

    def cortar(self):
        # La tabla llama a este método para cortar el chorizo.
        self.cortado = True

    def dibujar_chorizo(
        self, casilla_pyxeles: int, imagen_entero: tuple, imagen_cortado: tuple
    ):
        # Elige el sprite según el estado del chorizo.
        if self.cortado:
            imagen = imagen_cortado
        else:
            imagen = imagen_entero

        self.dibujar_item(casilla_pyxeles, imagen)