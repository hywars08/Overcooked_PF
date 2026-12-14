import pyxel
from objeto import Objeto
from ingrediente import Ingrediente

# Clase que representa un plato que contiene ingredientes o una receta terminada
class Plato(Objeto):
    # Guardar el sprite de cada receta
    SPRITES_RECETAS = {
        "gazpacho": (2, 0, 96, 16, 16),
        "tortilla": (2, 0, 112, 16, 16),
        "huevos_rotos": (2, 0, 128, 16, 16),
        "basura": (2, 0, 144, 16, 16),
    }

    def __init__(self, x: int, y: int):
        super().__init__(x, y)
        # Semiprivado (_): diccionario de sprites propio del plato
        self._sprites = {
            "mesa": (2, 0, 80, 16, 16),
            "mano": (0, 16, 0, 16, 16)
        }
        # Valores del centrado de la imagen en función de donde esté el objeto
        self._ajustes_centrado = {
            "abajo": (0, 0),
            "derecha": (2, 0),
            "izquierda": (-2, 0),
        }
        # Privado (__): la lista interna solo se modifica mediante los métodos del plato
        self.__contenido = []

        # Atributo privado que guarda la receta que lleva el plato (solo lectura desde fuera)
        self.__receta = None

    @property
    def contenido(self) -> list:
        # Devolvemos una copia para evitar que modifiquen la lista directamente desde fuera
        return list(self.__contenido)

    @property
    def receta(self):
        return self.__receta

    # Método que agrega el ingrediente al plato
    def agregar_ingrediente(self, ingrediente: Ingrediente):
        if not isinstance(ingrediente, Ingrediente):
            raise TypeError("Solo se pueden añadir ingredientes al plato")

        # Cuando se agrega un nuevo ingrediente se reinicia la receta que tiene
        self.__receta = None

        self.__contenido.append(ingrediente)

    # Devuelve el contenido del plato y elimina todo el contenido del plato
    def vaciar(self):
        comida = self.__contenido
        self.__contenido = []

        # Eliminar la receta que contenía el plato
        self.__receta = None

        return comida

    # Método que comprueba si está o no vacío el plato
    def comprobar_esta_vacio(self):
        # Si contiene una receta terminada (o basura), el plato no está vacío
        if self.__receta is not None:
            return False

        return len(self.__contenido) == 0

    # Añadir al plato todos los elementos de la lista
    def cargar(self, comida: list):
        # Al añadir comida se pierde la receta anterior
        if comida:
            self.__receta = None

        self.__contenido.extend(comida) # Mete cada elemento de la lista como un elemento individual

    # Poner una receta terminada (o "basura") en el plato
    def servir_receta(self, receta: str):
        if receta is not None and receta not in Plato.SPRITES_RECETAS:
            raise ValueError(f"Receta no válida para servir en plato: {receta}")
        self.__contenido = []
        self.__receta = receta

    # Método que dibuja el plato
    def dibujar(self, x: int, y: int, posicion: str):
        # Utilizar el sprite de mesa cuando el plato está apoyado
        if posicion == "plato":
            posicion = "mesa"

        # 1. Dibujamos el plato
        if posicion == "mano":
            pyxel.blt(x + self.centrado_x, y + self.centrado_y, *self._sprites[posicion], 0)
        else: # Mano
            pyxel.blt(x, y, *self._sprites[posicion], 0)

        # Si el plato contiene una receta terminada o basura, dibujarla encima
        if self.__receta is not None and self.__receta in self.SPRITES_RECETAS:
            if posicion == "mano":
                pyxel.blt(x + self.centrado_x, y + self.centrado_y - 2, *self.SPRITES_RECETAS[self.__receta], 0)
            else:
                pyxel.blt(x, y - 2, *self.SPRITES_RECETAS[self.__receta], 0)
            return

        # 2. Dibujamos encima cada ingrediente que contenga el plato
        mover_posicion_objeto = 0
        for ingrediente in self.__contenido:
            ingrediente.dibujar(x + mover_posicion_objeto, y - 2, posicion)
            mover_posicion_objeto += 2 # Mover dos píxeles hacia la derecha del plato, para que se vean todos

    # Método que identifica si el objeto es un plato
    def es_plato(self):
        return True