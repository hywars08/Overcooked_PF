import random
import pyxel


# Un pedido tiene su propio tiempo, aunque haya dos de la misma receta.
class Pedido:
    # Cada lista contiene las coordenadas Y de los ingredientes en el banco 2.
    INGREDIENTES = {
        "gazpacho": [0, 48],
        "tortilla": [16, 48, 32],
        "huevos rotos": [16, 32, 64]
    }

    def __init__(self, fps: int):
        # Elegimos una receta y convertimos su tiempo a fotogramas.
        self.receta = random.choice(list(self.INGREDIENTES))
        if self.receta == "gazpacho":
            self.restante = 48 * fps
            self.puntos = 10
        else:
            self.restante = 60 * fps
            self.puntos = 12

    def _dibujar_icono(self, x: int):
        # Dibujamos un plato pequeño con la comida encima.
        pyxel.elli(x, 3, 14, 10, 7)
        if self.receta == "gazpacho":
            pyxel.elli(x + 2, 4, 10, 6, 8)
            pyxel.rect(x + 6, 5, 3, 2, 11)
        elif self.receta == "tortilla":
            pyxel.elli(x + 1, 5, 12, 7, 4)
            pyxel.elli(x + 1, 3, 12, 7, 10)
            pyxel.pset(x + 5, 5, 9)
            pyxel.pset(x + 8, 7, 9)
        else:
            pyxel.circ(x + 4, 7, 2, 10)
            pyxel.circ(x + 9, 6, 2, 10)
            pyxel.rect(x + 8, 9, 3, 2, 8)

    def dibujar(self, x: int, fps: int):
        # Arriba van el plato y el tiempo. Abajo van los ingredientes.
        pyxel.rect(x, 1, 47, 30, 5)
        self._dibujar_icono(x + 2)
        segundos = (self.restante + fps - 1) // fps
        color = 7
        if segundos <= 10:
            color = 8
        pyxel.text(x + 17, 5, self.receta[:3].upper(), 6)
        pyxel.text(x + 33, 5, str(segundos) + "s", color)
        pyxel.rect(x + 2, 14, 43, 1, 1)
        ingredientes = self.INGREDIENTES[self.receta]
        inicio = x + (48 - len(ingredientes) * 16) // 2
        for i in range(len(ingredientes)):
            pyxel.blt(inicio + i * 16, 15, 2, 0, ingredientes[i], 16, 16, 0)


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

    def terminado(self):
        # El servicio termina al llegar a tres fallos o a los tres minutos.
        return self.fallos >= 3 or self._tiempo >= self.DURACION * self.fps

    def _generar_pedidos(self):
        # Repartimos las llegadas desde el segundo 3 hasta el final del servicio.
        while len(self.pedidos) < 3 and self._generados < self._total:
            llegada = 3 * self.fps + self._generados * (self.DURACION - 3) * self.fps // self._total
            if self._tiempo < llegada:
                break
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
        # Reservamos 48 píxeles por pedido y 48 para el marcador.
        pyxel.rect(0, 0, 192, 32, 1)
        for i in range(len(self.pedidos)):
            self.pedidos[i].dibujar(i * 48, self.fps)

        segundos = self.DURACION - self._tiempo // self.fps
        reloj = f"{segundos // 60:02d}:{segundos % 60:02d}"
        pyxel.text(147, 3, f"Pts {self.puntos}", 10)
        pyxel.text(147, 13, f"Fallos {self.fallos}/3", 7)
        pyxel.text(147, 23, reloj, 11)
        pyxel.text(172, 23, f"N{self.nivel}", 6)

        if self.terminado():
            pyxel.rect(22, 92, 148, 18, 1)
            if self.fallos >= 3:
                pyxel.text(78, 98, "Game over", 8)
            else:
                pyxel.text(34, 98, "Fin de servicio - ENTER para seguir", 7)