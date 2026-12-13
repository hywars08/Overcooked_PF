import pyxel
from objeto import Objeto
from ingrediente import Ingrediente

class Plato(Objeto):
    """Representa un plato y los ingredientes que contiene."""
    def __init__(self, x: int, y: int):
        super().__init__(x, y)
        # Semiprivado (_): diccionario de sprites propio del plato
        self._sprites = {
            "mesa": (2, 0, 80, 16, 16),
            "mano": (0, 16, 0, 16, 16)
        }
        # Valores del centrado de la imagen en función de donde esté el objeto
        self._ajustes_centrado = {
            # "mesa": (0, 0),
            "abajo": (0, 0),
            "derecha": (2, 0),
            "izquierda": (-2, 0),
        }
        # Privado (__): la lista interna solo se modifica mediante los métodos del plato
        self.__contenido = []

        # NUEVO: Receta terminada que contiene el plato
        self.receta = None

    @property
    def contenido(self) -> list:
        # Devolvemos una copia para evitar que modifiquen la lista directamente desde fuera
        return list(self.__contenido)

    def agregar_ingrediente(self, ingrediente: Ingrediente):
        """Añade un ingrediente al plato."""
        if not isinstance(ingrediente, Ingrediente):
            raise TypeError("Solo se pueden añadir ingredientes al plato")

        # NUEVO: Al añadir un ingrediente se pierde la receta anterior
        self.receta = None

        self.__contenido.append(ingrediente)

    def vaciar(self) -> list:
        """Devuelve la comida que llevaba el plato y lo deja vacío."""
        comida = self.__contenido
        self.__contenido = []

        # NUEVO: Eliminar la receta que contenía el plato
        self.receta = None

        return comida

    def comprobar_esta_vacio(self) -> bool:
        """Indica si el plato está vacío."""

        # NUEVO: Si contiene una receta terminada, el plato no está vacío
        if self.receta is not None:
            return False

        return len(self.__contenido) == 0

    def cargar(self, comida: list):
        """Añade al plato todos los elementos de la lista."""

        # NUEVO: Al añadir comida se pierde la receta anterior
        if comida:
            self.receta = None

        self.__contenido.extend(comida)

    def dibujar(self, x: int, y: int, posicion: str):

        # NUEVO: Utilizar el sprite de mesa cuando el plato está apoyado
        if posicion == "plato":
            posicion = "mesa"

        # 1. Dibujamos el plato
        if posicion == "mano":
            pyxel.blt(x + self.centrado_x, y + self.centrado_y, *self._sprites[posicion], 0)
        else: # Mano
            pyxel.blt(x, y, *self._sprites[posicion], 0)

        # 2. Dibujamos encima cada ingrediente que contenga el plato
        mover_posicion_objeto = 0
        for ingrediente in self.__contenido:
            ingrediente.dibujar(x + mover_posicion_objeto, y - 2, posicion)
            mover_posicion_objeto += 2 # Mover dos píxeles hacia la derecha del plato, para que se vean todos

    def es_plato(self):
        return True
    
