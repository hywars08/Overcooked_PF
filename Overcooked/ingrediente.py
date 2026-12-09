import pyxel
from objeto import Objeto

class Ingrediente(Objeto):
    """Clase base para todos los ingredientes. Unifica estados y el método dibujar."""
    ESTADOS_VALIDOS = ("crudo", "cortado", "triturado", "cocinado")

    def __init__(self, x: int, y: int):
        super().__init__(x, y)
        self.estado = "crudo"  # Por defecto está crudo / sin cortar
        # Semiprivado (_): cada subclase rellena su diccionario de sprites
        # Estructura: {"mesa": {"crudo": (banco, u, v, w, h), ...}, "mano": {...}}
        self._sprites = {
            "mesa": {},
            "mano": {}
        }

    @property
    def estado(self) -> str:
        return self.__estado

    @estado.setter
    def estado(self, nuevo_estado: str):
        if nuevo_estado not in Ingrediente.ESTADOS_VALIDOS:
            raise ValueError(f"Estado '{nuevo_estado}' no válido para un ingrediente")
        self.__estado = nuevo_estado

    def dibujar(self, x: int, y: int, en_mano: bool):
        """Dibuja el ingrediente según si está en mano o en mesa y según su estado actual."""
        lugar = "mano" if en_mano else "mesa"
        sprite = self._sprites[lugar][self.estado]
        pyxel.blt(x + self.centrado_x, y + self.centrado_y, *sprite, 0)