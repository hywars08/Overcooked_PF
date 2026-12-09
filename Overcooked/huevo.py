from ingrediente import Ingrediente

class Huevo(Ingrediente):
    """Representa un huevo crudo o cocinado."""
    def __init__(self, x: int, y: int):
        super().__init__(x, y)
        # Ajusta las coordenadas (u, v) según tu archivo my_resource.pyxres
        self._sprites = {
            "mesa": {
                "crudo": (2, 0, 16, 16, 16),
                "cocinado": (2, 16, 16, 16, 16),
            },
            "mano": {
                "crudo": (0, 96, 0, 16, 16),
                "cocinado": (0, 96, 16, 16, 16),
            }
        }

    def cocinar(self):
        # La sartén llama a este método para freír/cocinar el huevo.
        if self.estado == "crudo":
            self.estado = "cocinado"
