from cebolla import Cebolla
from huevo import Huevo
from chorizo import Chorizo
from tomate import Tomate
from patata import Patata
from plato import Plato

class Factory:
    """Crea instancias de platos e ingredientes según el tipo de casilla."""
    CATALOGO_CASILLAS = {
        3: Cebolla,
        4: Huevo,
        5: Chorizo,
        6: Tomate,
        7: Patata,
        8: Plato,
    }

    def crear_objeto(self, tipo_casilla: int, x: int, y: int):
        if tipo_casilla in Factory.CATALOGO_CASILLAS:
            return Factory.CATALOGO_CASILLAS[tipo_casilla](x, y)
        return None

    def es_plato(self, objeto) -> bool:
        return isinstance(objeto, Plato)
    
    def es_ingrediente(self, objeto):
        return isinstance(objeto, (Tomate, Cebolla, Patata, Chorizo, Huevo))
    
    def se_puede_cortar(self, objeto):
        return isinstance(objeto, (Tomate, Cebolla, Patata, Chorizo))

