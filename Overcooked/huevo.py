from objeto import Objeto

# Representa una patata entera o cortada.
class Huevo(Objeto):

    def __init__(self, x: int, y: int):
        super().__init__(x, y)
        self.cocinado = False

    def cocinar(self):
        # La tabla llama a este método para freir/cocinar el huevo
        self.cocinado = True

    def dibujar_huevo(
        self, casilla_pyxeles: int, imagen_entera: tuple, imagen_cocinado: tuple
    ):
        # Elige el dibujo según si el huevo está cocinado o no.
        if self.cocinado:
            imagen = imagen_cocinado
        else:
            imagen = imagen_entera

        self.dibujar_item(casilla_pyxeles, imagen)
