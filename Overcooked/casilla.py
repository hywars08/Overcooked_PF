import pyxel
from objeto import Objeto

class Casilla:
    """Representa cada celda del mapa. No hereda de Objeto, sino que puede contener uno encima."""
    TAMANO = 16
    ESPACIO_COMANDAS = 32

    SPRITES = {
        0: (1, 0, 0, TAMANO, TAMANO),    # Suelo normal
        1: (1, 0, 16, TAMANO, TAMANO),   # Encimera
        2: (1, 0, 32, TAMANO, TAMANO),   # Muro
        3: (1, 16, 0, TAMANO, TAMANO),   # Caja Cebolla
        4: (1, 16, 16, TAMANO, TAMANO),  # Caja Huevo
        5: (1, 16, 32, TAMANO, TAMANO),  # Caja Chorizo
        6: (1, 16, 48, TAMANO, TAMANO),  # Caja Tomate
        7: (1, 16, 64, TAMANO, TAMANO),  # Caja Patata
        8: (1, 16, 80, TAMANO, TAMANO),  # Platos
        9: (1, 48, 0, TAMANO, TAMANO),   # Tabla de cortar
        10: (1, 48, 16, TAMANO, TAMANO), # Sartén
        11: (1, 48, 32, TAMANO, TAMANO), # Batidora
        12: (1, 48, 48, TAMANO, TAMANO), # Fregadero
        13: (1, 48, 64, TAMANO, TAMANO), # Cubo de basura
        14: (1, 48, 80, TAMANO, TAMANO), # Entrega
    }

    def __init__(self, x: int, y: int, tipo_casilla: int):
        self.x = x
        self.y = y
        self.tipo_casilla = tipo_casilla
        self.objeto_encima = None  # Guarda un Objeto (Plato/Ingrediente) o None

    @property
    def x(self) -> int:
        return self.__x

    @x.setter
    def x(self, x: int):
        if not isinstance(x, int) or x < 0:
            raise ValueError("La coordenada x de la casilla debe ser un entero >= 0")
        self.__x = x

    @property
    def y(self) -> int:
        return self.__y

    @y.setter
    def y(self, y: int):
        if not isinstance(y, int) or y < 0:
            raise ValueError("La coordenada y de la casilla debe ser un entero >= 0")
        self.__y = y

    @property
    def tipo_casilla(self) -> int:
        return self.__tipo_casilla

    @tipo_casilla.setter
    def tipo_casilla(self, tipo: int):
        if tipo not in Casilla.SPRITES:
            raise ValueError(f"Tipo de casilla no válido: {tipo}")
        self.__tipo_casilla = tipo

    @property
    def objeto_encima(self):
        return self.__objeto_encima

    @objeto_encima.setter
    def objeto_encima(self, objeto):
        if objeto is not None and not isinstance(objeto, Objeto):
            raise TypeError("Encima de una casilla solo puede ir un Objeto o None")
        self.__objeto_encima = objeto

    def poner_objeto(self, objeto: Objeto):
        self.objeto_encima = objeto
        # Actualizamos las coordenadas del objeto a las de la encimera  
        self.objeto_encima.x = self.x
        self.objeto_encima.y = self.y

    def quitar_objeto(self):
        objeto = self.objeto_encima
        self.objeto_encima = None
        return objeto

    def dibujar(self):
        pos_x = self.x * self.TAMANO
        pos_y = (self.y * self.TAMANO) + self.ESPACIO_COMANDAS
        clave_sprite = ""
        # 1. Imprimir la casilla
        pyxel.blt(pos_x, pos_y, *self.SPRITES[self.tipo_casilla])
        # 2. Imprimir encima el objeto si tuviera uno
        if self.objeto_encima != None:
            if self.tipo_casilla == 1: # Si es una encimera pintar la encimera
                # Si tiene plato cambiar el sprite que se imprime en el objeto
                if self.objeto_encima.es_plato():
                    clave_sprite = "plato"
                else:
                    clave_sprite = "mesa"
            elif self.tipo_casilla == 9 and "tabla" in self.objeto_encima._sprites: # Tabla de cortar y comprueba si tiene o no sprite de "tabla"
                clave_sprite = "tabla"
                
            self.objeto_encima.dibujar(pos_x, pos_y, clave_sprite)
            
        
    
