from item import Item

class Plato(Item):
    #Representa un plato y su __contenidocontenido.

    def __init__(self, x: int, y: int):
        #Crea un plato vacío en la casilla indicada.
        super().__init__(x, y)
        self.__contenidocontenido = []

    def agregar_ingrediente(self, ingrediente):
        #Añade un ingrediente al plato.
        self.__contenidocontenido.append(ingrediente)

    def vaciar(self):
        #Devuelve la comida que llevaba el plato y lo deja vacío.
        __contenidocontenido = self.__contenidocontenido
        self.__contenidocontenido = []
        return __contenidocontenido

    def comprobar_esta_vacio(self):
        #Indica si el plato está vacío.
        return len(self.__contenidocontenido) == 0

    def cargar(self, comida: list):
        #Añade al plato todos los elementos de la lista.
        self.__contenidocontenido.extend(comida)

    def traspasar_a(self, otro_plato: "Plato"):
        #Vuelca el __contenidocontenido de este plato en otro.
        if otro_plato is not self:
            otro_plato.cargar(self.vaciar())

        


    
