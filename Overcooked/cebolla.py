from ingrediente import Ingrediente

class Cebolla(Ingrediente):
    """Representa una cebolla entera, cortada o triturada."""
    def __init__(self, x: int, y: int):
        super().__init__(x, y)
        # Ajusta las coordenadas (u, v) según tu archivo my_resource.pyxres
        self._sprites = {
            "mesa": {
                "crudo": (2, 0, 48, 16, 16),
                "cortado": (2, 16, 48, 16, 16),
                "triturado": (2, 32, 0, 16, 16),
            },
            "mano": {
                "crudo": (0, 16, 48, 16, 16),
                "cortado": (0, 32, 16, 16, 16),
                "triturado": (0, 32, 32, 16, 16),
            },
            "tabla": {
                "crudo": (1, 64, 0, 16, 16),
                "cortado": (1, 128, 0, 16, 16)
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

    def triturar(self):
        # La batidora tritura la cebolla tal como llega.
        if self.estado in ("crudo", "cortado"):
            self.estado = "triturado"