from ingrediente import Ingrediente

class Chorizo(Ingrediente):
    """Representa un chorizo entero o cortado."""
    def __init__(self, x: int, y: int):
        super().__init__(x, y)
        # Ajusta las coordenadas (u, v) según tu archivo my_resource.pyxres
        self._sprites = {
            "mesa": {
                "crudo": (2, 0, 32, 16, 16),
                "cortado": (2, 16, 32, 16, 16),
            },
            "mano": {
                "crudo": (0, 80, 0, 16, 16),
                "cortado": (0, 80, 16, 16, 16),
            }
        }
        # Valores del centrado de la imagen en función de donde esté el objeto
        self._ajustes_centrado = {
            "mesa": (0, 0),
            "abajo": (0, 0),
            "derecha": (0, 0),
            "izquierda": (0, 0),
            "arriba": (0, 0),
        }
    def cortar(self):
        # La tabla llama a este método para cortar el chorizo.
        if self.estado == "crudo":
            self.estado = "cortado"