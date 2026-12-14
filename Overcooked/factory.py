from cebolla import Cebolla
from huevo import Huevo
from chorizo import Chorizo
from tomate import Tomate
from patata import Patata
from plato import Plato

# Crea instancias de platos e ingredientes según el tipo de casilla y valida recetas
class Factory:
    CATALOGO_CASILLAS = {
        3: Cebolla,
        4: Huevo,
        5: Chorizo,
        6: Tomate,
        7: Patata,
        8: Plato,
    }

    # Método que crea una instancia de plato o ingrediente según la casilla
    def crear_objeto(self, tipo_casilla: int, x: int, y: int):
        if tipo_casilla in Factory.CATALOGO_CASILLAS:
            return Factory.CATALOGO_CASILLAS[tipo_casilla](x, y)
        return None

    # Método que comprueba si el objeto recibido es un plato
    def es_plato(self, objeto) -> bool:
        return isinstance(objeto, Plato)

    # Método que comprueba si el objeto recibido es un ingrediente
    def es_ingrediente(self, objeto):
        return isinstance(objeto, (Tomate, Cebolla, Patata, Chorizo, Huevo))

    # Método que comprueba si el objeto recibido es un ingrediente cortable
    def se_puede_cortar(self, objeto):
        return isinstance(objeto, (Tomate, Cebolla, Patata, Chorizo))

    # Método que comprueba si la receta existe o no al meterla en una estación
    def obtener_receta(self, tipo_casilla: int, ingredientes: list):
        tiene_tomate = False
        tiene_cebolla = False
        tiene_huevo = False
        tiene_patata = False
        tiene_chorizo = False

        # Recorrer la todos los ingredientes introducidos y guardar en booleanos si está o no el ingrediente en el estado correcto
        for ingrediente in ingredientes:
            # Batidora (11): tomate y cebolla deben estar cortados
            if tipo_casilla == 11:
                if isinstance(ingrediente, Tomate) and ingrediente.estado == "cortado":
                    tiene_tomate = True
                elif isinstance(ingrediente, Cebolla) and ingrediente.estado == "cortado":
                    tiene_cebolla = True

            # Sartén (10): huevo crudo; patata, cebolla y chorizo cortados
            elif tipo_casilla == 10:
                if isinstance(ingrediente, Huevo) and ingrediente.estado == "crudo":
                    tiene_huevo = True
                elif isinstance(ingrediente, Patata) and ingrediente.estado == "cortado":
                    tiene_patata = True
                elif isinstance(ingrediente, Cebolla) and ingrediente.estado == "cortado":
                    tiene_cebolla = True
                elif isinstance(ingrediente, Chorizo) and ingrediente.estado == "cortado":
                    tiene_chorizo = True

        # Devolver la receta "gazpacho", solo si esta en la batidora, hay solo dos ingredientes y los ingredientes son tomate y cebolla
        if tipo_casilla == 11 and len(ingredientes) == 2:
            if tiene_tomate and tiene_cebolla:
                return "gazpacho"

        # Comprobar que recetas devuelve (las recetas de la sarten tienen 3 ingredientes)
        elif tipo_casilla == 10 and len(ingredientes) == 3:
            # Si los ingredientes son huevo, patata y cebolla -> Devolver tortilla
            if tiene_huevo and tiene_patata and tiene_cebolla:
                return "tortilla"
            # Si los ingredientes son huevo, patata y chorizo -> Devolver huevos rotos
            if tiene_huevo and tiene_patata and tiene_chorizo:
                return "huevos_rotos"

        return None # Devolver