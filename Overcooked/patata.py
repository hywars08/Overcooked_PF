from ingrediente import Ingrediente

class Patata(Ingrediente):
    """Representa una patata entera o cortada."""
    def __init__(self, x: int, y: int):
        super().__init__(x, y)
        # Ajusta las coordenadas (u, v) según tu archivo my_resource.pyxres
        self._sprites = {
            "mesa": {
                "crudo": (2, 0, 64, 16, 16),
                "cortado": (2, 16, 64, 16, 16),
            },
            "mano": {
                "crudo": (0, 64, 0, 16, 16),
                "cortado": (0, 64, 16, 16, 16),
            }
        }

    def cortar(self):
        # La tabla llama a este método para cortar la patata.
        if self.estado == "crudo":
            self.estado = "cortado"
