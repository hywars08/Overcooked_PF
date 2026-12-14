# Clase base para cualquier elemento manipulable (Plato e Ingrediente)
class Objeto:
    TAMANO = 16
    ESPACIO_COMANDAS = 32

    def __init__(self, x: int, y: int):
        # Usamos los setters para validar desde el inicio
        self.x = x
        self.y = y
        self.centrado_x = 0
        self.centrado_y = 0

        # Ajuste (dx, dy) según dónde esté el objeto o hacia dónde mire el chef
        self._ajustes_centrado = {
            "mesa": (0, 0),
            "abajo": (0, 0),
            "derecha": (0, 0),
            "izquierda": (0, 0),
            "arriba": (0, 0),
        }

    @property
    def x(self) -> int:
        return self.__x

    @x.setter
    def x(self, x: int):
        if not isinstance(x, int):
            raise TypeError("La posición x debe ser un entero")
        if x < 0:
            raise ValueError("La posición x no puede ser negativa")
        self.__x = x

    @property
    def y(self) -> int:
        return self.__y

    @y.setter
    def y(self, y: int):
        if not isinstance(y, int):
            raise TypeError("La posición y debe ser un entero")
        if y < 0:
            raise ValueError("La posición y no puede ser negativa")
        self.__y = y

    @property
    def centrado_x(self) -> int:
        return self.__centrado_x

    @centrado_x.setter
    def centrado_x(self, centrado_x: int):
        if not isinstance(centrado_x, int):
            raise TypeError("El centrado_x debe ser un entero")
        self.__centrado_x = centrado_x

    @property
    def centrado_y(self) -> int:
        return self.__centrado_y

    @centrado_y.setter
    def centrado_y(self, centrado_y: int):
        if not isinstance(centrado_y, int):
            raise TypeError("El centrado_y debe ser un entero")
        self.__centrado_y = centrado_y

    # Actualiza centrado_x y centrado_y según 'mesa' o la dirección del chef
    def modificar_centrado(self, posicion: str):
        if posicion == "mesa":
            self.centrado_x = self._ajustes_centrado["mesa"][0]
            self.centrado_y = self._ajustes_centrado["mesa"][1]
        elif posicion == "abajo":
            self.centrado_x = self._ajustes_centrado["abajo"][0]
            self.centrado_y = self._ajustes_centrado["abajo"][1]
        elif posicion == "derecha":
            self.centrado_x = self._ajustes_centrado["derecha"][0]
            self.centrado_y = self._ajustes_centrado["derecha"][1]
        elif posicion == "izquierda":
            self.centrado_x = self._ajustes_centrado["izquierda"][0]
            self.centrado_y = self._ajustes_centrado["izquierda"][1]
        else: # posicion == "arriba"
            self.centrado_x = self._ajustes_centrado["arriba"][0]
            self.centrado_y = self._ajustes_centrado["arriba"][1]

    # Método que obliga a las subclases a implementar el dibujado
    def dibujar(self, x: int, y: int, posicion: str):
        raise NotImplementedError("Las subclases de Objeto deben implementar dibujar()")

    # Método del que van a heredar todos los objetos que solo devolvera -> true si es un plato (polimorfismo)
    def es_plato(self):
        return False