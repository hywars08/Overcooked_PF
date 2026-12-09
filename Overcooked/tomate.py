from ingrediente import Ingrediente

class Tomate(Ingrediente):
    """Representa un tomate entero, cortado o triturado."""
    def __init__(self, x: int, y: int):
        super().__init__(x, y)
        # Ajusta las coordenadas (u, v) según tu archivo my_resource.pyxres
        self._sprites = {
            "mesa": {
                "crudo": (2, 0, 0 , 16, 16),
                "cortado": (2, 16, 48, 16, 16),
                "triturado": (2, 32, 48, 16, 16),
            },
            "mano": {
                "crudo": (0, 16, 16, 16, 16),
                "cortado": (0, 48, 16, 16, 16),
                "triturado": (0, 48, 32, 16, 16),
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
        # La tabla corta el tomate si todavía no está triturado.
        if self.estado == "crudo":
            self.estado = "cortado"

    def triturar(self):
        # La batidora puede triturar un tomate entero o cortado.
        if self.estado in ("crudo", "cortado"):
            self.estado = "triturado"

    


