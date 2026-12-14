import pyxel

# Clase que representa la barra visual de progreso
class BarraProgreso:
    ANCHO = 12
    ALTO = 2

    def __init__(self, x: int, y: int, tiempo_total: int):
        self.x = x
        self.y = y
        self.tiempo_total = tiempo_total
        self.tiempo_actual = 0

    @property
    def x(self) -> int:
        return self.__x

    @x.setter
    def x(self, x: int):
        if not isinstance(x, int) or x < 0:
            raise ValueError("La posición x debe ser un entero >= 0")
        self.__x = x

    @property
    def y(self) -> int:
        return self.__y

    @y.setter
    def y(self, y: int):
        if not isinstance(y, int) or y < 0:
            raise ValueError("La posición y debe ser un entero >= 0")
        self.__y = y

    @property
    def tiempo_total(self) -> int:
        return self.__tiempo_total

    @tiempo_total.setter
    def tiempo_total(self, tiempo_total: int):
        if not isinstance(tiempo_total, int) or tiempo_total <= 0:
            raise ValueError("El tiempo_total debe ser un entero positivo")
        self.__tiempo_total = tiempo_total

    @property
    def tiempo_actual(self) -> int:
        return self.__tiempo_actual

    @tiempo_actual.setter
    def tiempo_actual(self, tiempo_actual: int):
        if not isinstance(tiempo_actual, int) or tiempo_actual < 0:
            raise ValueError("El tiempo_actual debe ser un entero >= 0")
        self.__tiempo_actual = tiempo_actual

    # Actualizar la barra (tiempo)
    def actualizar(self, tiempo_actual: int):
        self.tiempo_actual = tiempo_actual

    # Poner la barra de progreso a 0
    def reiniciar(self):
        self.tiempo_actual = 0

    # Dibujar la barra de progreso
    def dibujar(self, x: int, y: int):
        if self.tiempo_actual > 0 and self.tiempo_total > 0:
            # Calcular el relleno en función del tiempo que pasa
            ancho_relleno = int((self.tiempo_actual / self.tiempo_total) * self.ANCHO)
            # Para cuando llegue al final, fijar el ancho a lo mismo que el ancho para que no se pase el ancho de la barra
            if ancho_relleno > self.ANCHO:
                ancho_relleno = self.ANCHO

            # Si está en la fila 0 (pegada a las comandas), dibujarla en y + 1 para que no la tape el panel
            pos_barra_y = y - 3 # Para que la barra salga un poco por encima de la posicion del objeto donde se dibuje
            if pos_barra_y < 32: # Si la barra esta en el espacio de comandas
                pos_barra_y = y + 1 # Bajar donde se dibuja la barra

            # Dibujar dos rectángulos (superpuestos)
            # Grande que marca el contorno de la barra
            pyxel.rect(x + 2, pos_barra_y, self.ANCHO, self.ALTO, 1)
            # Pequeño que marca el progreso de la barra 
            pyxel.rect(x + 2, pos_barra_y, ancho_relleno, self.ALTO, 11)