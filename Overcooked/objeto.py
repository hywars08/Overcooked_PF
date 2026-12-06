class Objeto:
    TAMANO = 16
    ESPACIO_COMANDAS = 32
    
    def __init__(self, x: int, y: int):
        self.x = x
        self.y = y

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

    def dibujar(self):
        raise NotImplementedError("Las subclases de Item deben implementar dibujar()") # Comprobar que las subclases tengan el método