from ingrediente import Ingrediente

class Chorizo(Ingrediente):
    """Representa un chorizo entero o cortado."""
    def __init__(self, x: int, y: int):
        super().__init__(x, y)
        # Ajusta las coordenadas (u, v) según tu archivo my_resource.pyxres
        self._sprites = {
            "mesa": {
                "crudo": (2, 0, 64, 16, 16),
                "cortado": (2, 16, 64, 16, 16)
            },
            "mano": {
                "crudo": (0, 16, 64, 16, 16),
                "cortado": (0, 32, 64, 16, 16)
            },
            "tabla": {
                "crudo": (1, 80, 0, 16, 16),
                "cortado": (1, 144, 0, 16, 16)
            },
            "plato": {
                "crudo": (1, 64, 0, 16, 16),
                "cortado": (1, 128, 0, 16, 16)
            }
        }
        # Valores del centrado de la imagen en función de donde esté el objeto
        self._ajustes_centrado = {
            "mesa": (0, 0),
            "abajo": (0, 0),
            "derecha": (7, 0),
            "izquierda": (-1, 0)
        }