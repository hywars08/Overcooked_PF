from objeto import Objeto

class Ingrediente(Objeto):
    def __init__(self, x: int, y: int):
        super().__init__(x, y)
        self.estado = "crudo" # Por defecto esta crudo / sin cortar
