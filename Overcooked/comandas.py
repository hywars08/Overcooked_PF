import pyxel
from pedido import Pedido

# Gestiona los pedidos, la puntuación y el reloj de los dos chefs.
class Comandas:
    DURACION = 180

    def __init__(self, fps: int):
        # Los puntos y fallos se conservan entre niveles.
        self.__fps = fps
        self.puntos = 0
        self.fallos = 0
        self.nivel = 1
        self.iniciar_servicio()

    # Propiedad de solo lectura (sin setter) para consultar los fotogramas por segundo
    @property
    def fps(self) -> int:
        return self.__fps

    @property
    def puntos(self) -> int:
        return self.__puntos

    @puntos.setter
    def puntos(self, puntos: int):
        if not isinstance(puntos, int) or puntos < 0:
            raise ValueError("Los puntos deben ser un entero >= 0")
        self.__puntos = puntos

    @property
    def fallos(self) -> int:
        return self.__fallos

    @fallos.setter
    def fallos(self, fallos: int):
        if not isinstance(fallos, int) or fallos < 0:
            raise ValueError("Los fallos deben ser un entero >= 0")
        self.__fallos = fallos

    @property
    def nivel(self) -> int:
        return self.__nivel

    @nivel.setter
    def nivel(self, nivel: int):
        if not isinstance(nivel, int) or nivel < 1:
            raise ValueError("El nivel debe ser un entero >= 1")
        self.__nivel = nivel

    # Propiedad de solo lectura (sin setter) que devuelve una copia de los pedidos activos
    @property
    def pedidos(self) -> list:
        return list(self.__pedidos)

    # Método que reinicia la lista de pedidos y el contador de tiempo al comenzar un nivel
    def iniciar_servicio(self):
        # El primer nivel tiene cuatro pedidos.
        self.__pedidos = []
        self.__generados = 0
        self.__total = 3 + self.nivel
        self.__tiempo = 0

    # Método que comprueba si se ha acabado la partida (dos posibilidades, el número de fallos sea 3 o mayor (perdido) o que se haya acabado el tiempo)
    def terminado(self):
        # El servicio termina al llegar a tres fallos o a los tres minutos.
        return self.fallos >= 3 or self.__tiempo >= self.DURACION * self.__fps

    # Método que genera los pedidos siempre y cuando se hayan generado menos de 3 pedídos, la cantidad de pedídos generados sea menor que el total posible por nivel
    def _generar_pedidos(self):
        while (len(self.__pedidos) < 3 and self.__generados < self.__total and self.__tiempo >= 3 * self.__fps + self.__generados * (self.DURACION - 3) * self.__fps // self.__total):
            self.__pedidos.append(Pedido(self.__fps))
            self.__generados += 1

    # Método que actualiza el tiempo de ronda, descuenta el tiempo de los pedidos y genera nuevos
    def actualizar(self):
        # Si acaba el servicio, los pedidos pendientes no cuentan como fallos.
        if self.terminado():
            return
        self.__tiempo += 1
        if self.terminado():
            return

        # Recorremos una copia para poder retirar los pedidos caducados.
        for pedido in self.__pedidos.copy():
            pedido.restante -= 1
            if pedido.restante == 0:
                self.__pedidos.remove(pedido)
                self.puntos = max(0, self.puntos - pedido.puntos // 2)
                self.fallos += 1
                if self.terminado():
                    return
        self._generar_pedidos()

    # Método que comprueba si la receta entregada coincide con algún pedido activo
    def entregar(self, receta):
        # Solo completamos el primer pedido que coincida.
        if self.terminado():
            return
        for pedido in self.__pedidos:
            if pedido.receta == receta:
                self.puntos += pedido.puntos
                self.__pedidos.remove(pedido)
                self._generar_pedidos()
                return
        self.fallos += 1

    # Método que dibuja el tablero superior de comandas, puntuación, fallos y reloj
    def dibujar(self):
        # Imprimir el fondo de las comandas (rectángulo)
        pyxel.rect(0, 0, 192, 32, 1)
        # Recorrer todos los pedídos e ir dibujandolos
        for i in range(len(self.__pedidos)):
            self.__pedidos[i].dibujar(i * 48, self.__fps) # Se multiplica por 48 para dejar espacio entre los pedidos y que no se solapen

        segundos = self.DURACION - self.__tiempo // self.__fps # Cálculo de la duración de la ronda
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