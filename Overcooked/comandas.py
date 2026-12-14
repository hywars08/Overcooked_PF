import pyxel
from pedido import Pedido


# Gestiona los pedidos, la puntuación y el reloj de los dos chefs.
class Comandas:
    DURACION = 180

    def __init__(self, fps: int):
        # Los puntos y fallos se conservan entre niveles.
        self.fps = fps
        self.puntos = 0
        self.fallos = 0
        self.nivel = 1
        self.iniciar_servicio()

    def iniciar_servicio(self):
        # El primer nivel tiene cuatro pedidos.
        self.pedidos = []
        self._generados = 0
        self._total = 3 + self.nivel
        self._tiempo = 0

    # Método que comprueba si se ha acabado la partida (dos posibilidades, el número de fallos sea 3 o mayor (perdido) o que se haya acabado el tiempo)
    def terminado(self):
        # El servicio termina al llegar a tres fallos o a los tres minutos.
        return self.fallos >= 3 or self._tiempo >= self.DURACION * self.fps

    # Método que genera los pedidos siempre y cuando se hayan generado menos de 3 pedídos, la cantidad de pedídos generados sea menor que  el total posible por nivel
    def _generar_pedidos(self):
        while (len(self.pedidos) < 3 and self._generados < self._total and self._tiempo >= 3 * self.fps + self._generados * (self.DURACION - 3) * self.fps // self._total):
            self.pedidos.append(Pedido(self.fps))
            self._generados += 1

    def actualizar(self):
        # Si acaba el servicio, los pedidos pendientes no cuentan como fallos.
        if self.terminado():
            return
        self._tiempo += 1
        if self.terminado():
            return

        # Recorremos una copia para poder retirar los pedidos caducados.
        for pedido in self.pedidos.copy():
            pedido.restante -= 1
            if pedido.restante == 0:
                self.pedidos.remove(pedido)
                self.puntos = max(0, self.puntos - pedido.puntos // 2)
                self.fallos += 1
                if self.terminado():
                    return
        self._generar_pedidos()

    def entregar(self, receta):
        # Solo completamos el primer pedido que coincida.
        if self.terminado():
            return
        for pedido in self.pedidos:
            if pedido.receta == receta:
                self.puntos += pedido.puntos
                self.pedidos.remove(pedido)
                self._generar_pedidos()
                return
        self.fallos += 1

    def dibujar(self):
        # Imprimir el fondo de las comandas (rectángulo)
        pyxel.rect(0, 0, 192, 32, 1)
        # Recorrer todos los pedídos e ir dibujandolos
        for i in range(len(self.pedidos)):
            self.pedidos[i].dibujar(i * 48, self.fps) # Se multiplica por 48 para dejar espacio entre los pedidos y que no se solapen

        segundos = self.DURACION - self._tiempo // self.fps # Cálculo de la duración de la ronda
        reloj = f"{segundos // 60:02d}:{segundos % 60:02d}" # Variable que guarda el formato de como se muestra el tiempo de la ronda
        pyxel.text(147, 3, f"Pts {self.puntos}", 10) # Imprimir los puntos
        pyxel.text(147, 13, f"Fallos {self.fallos}/3", 7) # Imprimir los fallos cometidos
        pyxel.text(140, 23, reloj, 11) # Imprimir el tiempo de duración de la ronda
        pyxel.text(164, 23, f"Nivel {self.nivel}", 6) # Imprimir el nivel

        # Comprueba si se ha terminado el nivel
        if self.terminado():
            # Imprimir el mensaje de partida perdida
            pyxel.rect(22, 92, 148, 18, 1)

            # Imprimir el mensaje de nivel completado o - Game Over - en función de si has cometido 3 fallos
            if self.fallos >= 3:
                pyxel.text(78, 98, "Game over", 8)
            else:
                pyxel.text(24, 98, "Ronda completada - ENTER para seguir", 7)