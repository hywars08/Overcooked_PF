import pyxel
from objeto import Objeto

class BarraProgreso(Objeto):
    """Barra visual que muestra el progreso de corte o cocinado. Hereda de Objeto."""
    ANCHO = 12
    ALTO = 2

    def __init__(self, x: int, y: int, tiempo_total: int):
        super().__init__(x, y)
        self.tiempo_total = tiempo_total
        self.tiempo_actual = 0

    def actualizar(self, tiempo_actual: int):
        """Actualiza el progreso actual."""
        self.tiempo_actual = tiempo_actual

    def reiniciar(self):
        """Pone la barra a cero."""
        self.tiempo_actual = 0

    def dibujar(self, x: int, y: int, posicion: str = ""):
        """Dibuja la barra en las coordenadas de pantalla (x, y) si hay progreso."""
        if self.tiempo_actual > 0 and self.tiempo_total > 0:
            ancho_relleno = int((self.tiempo_actual / self.tiempo_total) * self.ANCHO)
            if ancho_relleno > self.ANCHO:
                ancho_relleno = self.ANCHO

            # Si está en la fila 0 (pegada a las comandas), dibujarla en y + 1 para que no la tape el panel
            pos_barra_y = y - 3
            if pos_barra_y < 32:
                pos_barra_y = y + 1

            pyxel.rect(x + 2, pos_barra_y, self.ANCHO, self.ALTO, 1)
            pyxel.rect(x + 2, pos_barra_y, ancho_relleno, self.ALTO, 11)