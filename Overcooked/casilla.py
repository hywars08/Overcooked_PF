import pyxel
from objeto import Objeto

class Casilla(Objeto):
    SPRITES = {
        0: (1, 0, 0, Objeto.TAMANO, Objeto.TAMANO),    # Suelo normal
        1: (1, 0, 16, Objeto.TAMANO, Objeto.TAMANO),   # Encimera
        2: (1, 0, 32, Objeto.TAMANO, Objeto.TAMANO),   # Muro
        3: (1, 16, 0, Objeto.TAMANO, Objeto.TAMANO),   # Caja Cebolla
        4: (1, 16, 16, Objeto.TAMANO, Objeto.TAMANO),  # Caja Huevo
        5: (1, 16, 32, Objeto.TAMANO, Objeto.TAMANO),  # Caja Chorizo
        6: (1, 16, 48, Objeto.TAMANO, Objeto.TAMANO),  # Caja Tomate
        7: (1, 16, 64, Objeto.TAMANO, Objeto.TAMANO),  # Caja Patata
        8: (1, 16, 80, Objeto.TAMANO, Objeto.TAMANO),  # Platos
        9: (1, 48, 0, Objeto.TAMANO, Objeto.TAMANO),   # Tabla de cortar
        10: (1, 48, 16, Objeto.TAMANO, Objeto.TAMANO), # Sartén
        11: (1, 48, 32, Objeto.TAMANO, Objeto.TAMANO), # Batidora
        12: (1, 48, 48, Objeto.TAMANO, Objeto.TAMANO), # Fregadero
        13: (1, 48, 64, Objeto.TAMANO, Objeto.TAMANO), # Cubo de basura
        14: (1, 48, 80, Objeto.TAMANO, Objeto.TAMANO), # Entrega
    }
    def __init__(self, x: int, y: int, tipo_casilla: int):
        super().__init__(x, y)
        self.tipo_casilla = tipo_casilla    
        self.objeto_encima = None # Comprobar si tiene un objeto encima o no

    def tiene_objeto(self):
        return self.objeto_encima is not None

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
        pyxel.blt(self.x * self.TAMANO, (self.y * self.TAMANO) + self.ESPACIO_COMANDAS, *self.SPRITES[self.tipo_casilla])
        
    
