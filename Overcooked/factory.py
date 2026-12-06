from cebolla import Cebolla
from huevo import Huevo
from chorizo import Chorizo
from tomate import Tomate
from patata import Patata
from plato import Plato

class Factory:
    # Relaciona el tipo_casilla de las cajas con la clase que debe instanciar
    CATALOGO_CASILLAS = {
        3: Cebolla,
        4: Huevo,
        5: Chorizo,
        6: Tomate,
        7: Patata,
        8: Plato,
    }

    def crear_objeto(self, tipo_casilla: int, x: int, y: int):
        if Factory.CATALOGO_CASILLAS[tipo_casilla] is not None:
            return Factory.CATALOGO_CASILLAS[tipo_casilla](x, y)

    def es_plato(self, objeto):
        return isinstance(objeto, Plato)

