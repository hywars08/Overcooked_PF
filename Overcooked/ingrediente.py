import pyxel
from objeto import Objeto

# Clase base para todos los ingredientes. Unifica estados y el método dibujar
class Ingrediente(Objeto):
    ESTADOS_VALIDOS = ("crudo", "cortado", "triturado", "cocinado")
    TIEMPO_CORTAR = 24 # 24 fps = 3 segundos

    def __init__(self, x: int, y: int):
        super().__init__(x, y)
        self.estado = "crudo"  # Por defecto está crudo / sin cortar
        # Semiprivado (_): cada subclase rellena su diccionario de sprites
        # Estructura: {"mesa": {"crudo": (banco, u, v, w, h), ...}, "mano": {...}}
        self._sprites = {
            "mesa": {},
            "mano": {},
            "tabla": {},
            "plato": {}
        }
        self.tiempo_cortado = 0

    @property
    def estado(self) -> str:
        return self.__estado

    @estado.setter
    def estado(self, nuevo_estado: str):
        if nuevo_estado not in Ingrediente.ESTADOS_VALIDOS:
            raise ValueError(f"Estado '{nuevo_estado}' no válido para un ingrediente")
        self.__estado = nuevo_estado

    @property
    def tiempo_cortado(self) -> int:
        return self.__tiempo_cortado

    @tiempo_cortado.setter
    def tiempo_cortado(self, tiempo: int):
        if not isinstance(tiempo, int) or tiempo < 0:
            raise ValueError("El tiempo_cortado debe ser un entero >= 0")
        self.__tiempo_cortado = tiempo

    # Dibuja el ingrediente según si está en mano o en mesa y según su estado actual
    def dibujar(self, x: int, y: int, posicion: str):
        # Si no está en la mano del chef, forzamos el centrado de "mesa"
        if posicion != "mano":
            self.modificar_centrado("mesa")
        sprite = self._sprites[posicion][self.estado]
        pyxel.blt(x + self.centrado_x, y + self.centrado_y, *sprite, 0)

    # Método que avanza el contador de corte y cambia el estado a cortado al completarse
    def cortar(self):
        # La tabla corta el ingrediente si todavía está crudo
        if self.estado == "crudo":
            self.tiempo_cortado += 1
            # Comprobar si se ha superado el tiempo de cortar o no
            if self.tiempo_cortado >= Ingrediente.TIEMPO_CORTAR:
                self.estado = "cortado"
                self.tiempo_cortado = 0 # Reiniciar el tiempo de cortado