from ingrediente import Ingrediente

class Huevo(Ingrediente):
    """Representa un huevo crudo o cocinado."""
    def __init__(self, x: int, y: int):
        super().__init__(x, y)
        # Ajusta las coordenadas (u, v) según tu archivo my_resource.pyxres
        self._sprites = {
            "mesa": {
                "crudo": (2, 0, 32, 16, 16),
                "cocinado": (2, 16, 32, 16, 16),
            },
            "mano": {
                "crudo": (0, 16, 32, 16, 16),
                "cocinado": (0, 96, 16, 16, 16),
            }
        }
        # Valores del centrado de la imagen en función de donde esté el objeto
        self._ajustes_centrado = {
            "mesa": (0, 0),
            "abajo": (0, 0),
            "derecha": (7, 0),
            "izquierda": (-1, 0),
        }

