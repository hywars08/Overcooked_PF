import pyxel
from objeto import Objeto
from factory import Factory
from barra_progreso import BarraProgreso

# Clase que representa cada casilla del escenario (suelo, encimera o estación)
class Casilla:
    # Tamaño por defecto de los sprites (16x16)
    TAMANO = 16

    # Espacio superior para las comandas (32+píxeles)
    ESPACIO_COMANDAS = 32
    # Tiempo que tarda en cocinar en las diferentes estaciones que hay en el juego
    TIEMPO_BATIDORA = 24
    TIEMPO_SARTEN = 40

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

    # Sprites de las recetas terminadas para dibujar en sartén y batidora
    SPRITES_RECETAS = {
        "gazpacho": (2, 0, 96, TAMANO, TAMANO),
        "tortilla": (2, 0, 112, TAMANO, TAMANO),
        "huevos_rotos": (2, 0, 128, TAMANO, TAMANO),
    }

    def __init__(self, x: int, y: int, tipo_casilla: int):
        self.x = x
        self.y = y
        self.tipo_casilla = tipo_casilla
        self.objeto_encima = None  # Guarda un Objeto (Plato/Ingrediente) o None

        # Atributos privados que controlan el estado de la batidora / sarten
        self._factory = Factory()
        self.__receta_cocinando = None
        self.__receta_lista = None
        self.__tiempo_cocinado = 0

        # En función de si estas haciendo una receta en la batidora o la estás haciendo en la sarten se imprime una barra de progreso diferente (cambia el tiempo de utilización)
        if self.tipo_casilla == 11:
            self._barra = BarraProgreso(x, y, Casilla.TIEMPO_BATIDORA)
        else:
            self._barra = BarraProgreso(x, y, Casilla.TIEMPO_SARTEN)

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

    # Propiedad de solo lectura (sin setter) para consultar si hay una receta cocinándose
    @property
    def receta_cocinando(self):
        return self.__receta_cocinando

    # Propiedad de solo lectura (sin setter) para consultar la receta terminada en la estación
    @property
    def receta_lista(self):
        return self.__receta_lista

    # Propiedad de solo lectura (sin setter) para consultar el tiempo actual de cocinado
    @property
    def tiempo_cocinado(self) -> int:
        return self.__tiempo_cocinado

    # Método que coloca un objeto sobre la casilla y actualiza sus coordenadas
    def poner_objeto(self, objeto: Objeto):
        self.objeto_encima = objeto
        # Actualizamos las coordenadas del objeto a las de la encimera  
        self.objeto_encima.x = self.x
        self.objeto_encima.y = self.y

    # Método que retira y devuelve el objeto que hay encima de la casilla
    def quitar_objeto(self):
        objeto = self.objeto_encima
        self.objeto_encima = None
        return objeto

    # Método que limpia la estación (batidora o sartén) = reiniciar todos los atributos al estado inicial
    def limpiar_estacion(self):
        self.__receta_cocinando = None
        self.__receta_lista = None
        self.__tiempo_cocinado = 0
        self._barra.reiniciar()

    # Recibir los ingredientes desde un plato
    def cargar_desde_plato(self, plato):
        # Comprobacion de que la acción es posible
        # Salir del método si ya tiene una receta creada o esta cocinandose algo
        if self.__receta_cocinando is not None or self.__receta_lista is not None:
            return
        # Salir del método si el plato esta vacío
        if len(plato.contenido) == 0:
            return

        # Comprobar si la receta es válida o no
        receta = self._factory.obtener_receta(self.tipo_casilla, plato.contenido)

        # Vaciar el plato
        plato.vaciar()

        # Si la receta existe 
        if receta is not None:
            self.__receta_cocinando = receta # Guardar el nombre de la receta

            # Reiniciar los valores iniciales para comenzar a realizarse la receta
            self.__tiempo_cocinado = 0
            self._barra.reiniciar()
        # Si la receta no existe
        else:
            plato.servir_receta("basura")

    # Método que controla el procesamiento de las recetas en las estaciones (batidora o sartén)
    def procesar_estacion(self):
        # Comprobar si hay alguna receta cocinandose
        if self.__receta_cocinando is not None:
            self.__tiempo_cocinado += 1 # Sumar un frame al tiempo de cocción de la receta
            self._barra.actualizar(self.__tiempo_cocinado) # Actualizar la barra de progreso

            # En función de en que casilla este (batidora o sarten) fijar un tiempo de cocción diferente para cada estación
            if self.tipo_casilla == 11:
                tiempo_necesario = Casilla.TIEMPO_BATIDORA
            else:
                tiempo_necesario = Casilla.TIEMPO_SARTEN

            # Comprobar si se ha acabado la receta o no
            if self.__tiempo_cocinado >= tiempo_necesario:
                self.__receta_lista = self.__receta_cocinando
                self.__receta_cocinando = None
                self.__tiempo_cocinado = 0
                self._barra.reiniciar()

    # Método que dibuja la casilla, su objeto encima o el progreso de cocinado
    def dibujar(self):
        pos_x = self.x * self.TAMANO
        pos_y = (self.y * self.TAMANO) + self.ESPACIO_COMANDAS
        clave_sprite = ""

        # Imprimir la casilla
        pyxel.blt(pos_x, pos_y, *self.SPRITES[self.tipo_casilla])
        # Imprimir encima el objeto si tuviera uno
        if self.objeto_encima != None:
            if self.tipo_casilla == 1: # Si es una encimera pintar la encimera
                # Si tiene plato cambiar el sprite que se imprime en el objeto
                clave_sprite = "mesa"
            elif self.tipo_casilla == 9 and "tabla" in self.objeto_encima._sprites: # Tabla de cortar y comprueba si tiene o no sprite de "tabla"
                clave_sprite = "tabla"

            self.objeto_encima.dibujar(pos_x, pos_y, clave_sprite)

        # En caso de que se este cocinando una receta, mostrar la barra de progreso
        # Comprobar si es la batidora o la sartén
        elif self.tipo_casilla == 10 or self.tipo_casilla == 11:
            # Si la receta está lista
            if self.__receta_lista is not None:
                # Imprimir el sprite de las recetas
                pyxel.blt(pos_x, pos_y - 2, *self.SPRITES_RECETAS[self.__receta_lista], 0)
            # Si la receta se esta cocinando
            elif self.__receta_cocinando is not None:
                # Imprimir la barra de progreso
                self._barra.dibujar(pos_x, pos_y)