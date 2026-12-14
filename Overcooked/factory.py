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

    # NUEVO: Comprueba si los ingredientes de un plato forman una receta válida
    # Todos los ingredientes deben estar "cortado" excepto el Huevo, que va "crudo"
    def obtener_receta(self, tipo_casilla: int, ingredientes: list):
        tiene_tomate = False
        tiene_cebolla = False
        tiene_huevo = False
        tiene_patata = False
        tiene_chorizo = False

        for ing in ingredientes:
            # Batidora (11): tomate y cebolla deben estar cortados
            if tipo_casilla == 11:
                if isinstance(ing, Tomate) and ing.estado == "cortado":
                    tiene_tomate = True
                elif isinstance(ing, Cebolla) and ing.estado == "cortado":
                    tiene_cebolla = True

            # Sartén (10): huevo crudo; patata, cebolla y chorizo cortados
            elif tipo_casilla == 10:
                if isinstance(ing, Huevo) and ing.estado == "crudo":
                    tiene_huevo = True
                elif isinstance(ing, Patata) and ing.estado == "cortado":
                    tiene_patata = True
                elif isinstance(ing, Cebolla) and ing.estado == "cortado":
                    tiene_cebolla = True
                elif isinstance(ing, Chorizo) and ing.estado == "cortado":
                    tiene_chorizo = True

        # Batidora (11): gazpacho = tomate cortado + cebolla cortada (2 ingredientes)
        if tipo_casilla == 11 and len(ingredientes) == 2:
            if tiene_tomate and tiene_cebolla:
                return "gazpacho"

        # Sartén (10): tortilla o huevos rotos (3 ingredientes)
        elif tipo_casilla == 10 and len(ingredientes) == 3:
            if tiene_huevo and tiene_patata and tiene_cebolla:
                return "tortilla"
            if tiene_huevo and tiene_patata and tiene_chorizo:
                return "huevos_rotos"

        return None