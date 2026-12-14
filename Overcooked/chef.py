import pyxel
from casilla import Casilla
from factory import Factory
from objeto import Objeto
from ingrediente import Ingrediente  # NUEVO
from barra_progreso import BarraProgreso  # NUEVO

class Chef:
    """Representa al jugador. No hereda de Objeto, sino que sostiene uno en self.objeto."""
    TAMANO = 16
    ESPACIO_COMANDAS = 32
    VELOCIDAD = 1

    def __init__(self, x: int, y: int, jugador: str):
        # Índices donde se ubica el chef
        self.x = x
        self.y = y
        self.jugador = jugador

        if self.jugador == "jugador1":
            self.controles = {
                "arriba": pyxel.KEY_W,
                "abajo": pyxel.KEY_S,
                "izquierda": pyxel.KEY_A,
                "derecha": pyxel.KEY_D,
                "interactuar": pyxel.KEY_SPACE,
                "accion": pyxel.KEY_E
            }
            self._sprite_x = 0
        else:  # jugador2
            self.controles = {
                "arriba": pyxel.KEY_UP,
                "abajo": pyxel.KEY_DOWN,
                "izquierda": pyxel.KEY_LEFT,
                "derecha": pyxel.KEY_RIGHT,
                "interactuar": pyxel.KEY_RCTRL,
                "accion": pyxel.KEY_RSHIFT
            }
            self._sprite_x = 0

        # Atributo que controla qué objeto lleva en las manos
        self.objeto = None

        # Dirección del chef (por defecto mira hacia abajo)
        self.direccion = "abajo"

        # Imagen por defecto del chef
        self.imagen = (0, 0, 0, 16, 16)

        # Semiprivado (_): fábrica interna para generar objetos de las cajas
        self._factory = Factory()
        # Barra de progreso
        self.barra_corte = BarraProgreso(x, y, Ingrediente.TIEMPO_CORTAR)
    @property
    def x(self) -> int:
        return self.__x

    @x.setter
    def x(self, x: int):
        if not isinstance(x, int):
            raise TypeError("La posición x debe ser un entero")
        if x < 0:
            raise ValueError("La posición x no puede ser negativa")
        self.__x = x

    @property
    def y(self) -> int:
        return self.__y

    @y.setter
    def y(self, y: int):
        if not isinstance(y, int):
            raise TypeError("La posición y debe ser un entero")
        if y < 0:
            raise ValueError("La posición y no puede ser negativa")
        self.__y = y

    @property
    def jugador(self) -> str:
        return self.__jugador

    @jugador.setter
    def jugador(self, jugador: str):
        if not isinstance(jugador, str):
            raise TypeError("El jugador debe ser un string")
        if jugador not in ("jugador1", "jugador2"):
            raise ValueError("El jugador debe ser 'jugador1' o 'jugador2'")
        self.__jugador = jugador

    @property
    def imagen(self) -> tuple:
        return self.__imagen

    @imagen.setter
    def imagen(self, imagen: tuple):
        if not isinstance(imagen, tuple):
            raise TypeError("La imagen debe ser una tupla")
        if len(imagen) != 5:
            raise ValueError("La imagen debe ser una tupla con 5 elementos")
        self.__imagen = imagen

    @property
    def objeto(self):
        return self.__objeto

    @objeto.setter
    def objeto(self, obj):
        if obj is not None and not isinstance(obj, Objeto):
            raise TypeError("El chef solo puede llevar un Objeto o None")
        self.__objeto = obj

    def mover(self, ancho_tablero: int, alto_tablero: int):
        """Mueve al chef una casilla en la dirección a la que mira."""
        self.barra_corte.reiniciar()  # NUEVO: Ocultar barra si el chef se mueve
        if self.direccion == "arriba":
            self.y = max(0, self.y - Chef.VELOCIDAD)
        elif self.direccion == "abajo":
            self.y = min(alto_tablero - 1, self.y + Chef.VELOCIDAD)
        elif self.direccion == "derecha":
            self.x = min(ancho_tablero - 1, self.x + Chef.VELOCIDAD)
        else:
            self.x = max(0, self.x - Chef.VELOCIDAD)

    def direccion_chef(self):
        """Actualiza la dirección hacia la que mira el chef según las teclas pulsadas."""
        if pyxel.btn(self.controles["izquierda"]):
            self.direccion = "izquierda"
        if pyxel.btn(self.controles["derecha"]):
            self.direccion = "derecha"
        if pyxel.btn(self.controles["arriba"]):
            self.direccion = "arriba"
        if pyxel.btn(self.controles["abajo"]):
            self.direccion = "abajo"

    def dibujar(self):
        """Dibuja al chef y, si lleva un objeto y no mira hacia arriba, lo dibuja en sus manos."""
        if self.direccion == "arriba":
            self.imagen = (0, self._sprite_x, 16, 16, 16)
        elif self.direccion == "abajo":
            self.imagen = (0, self._sprite_x, 0, 16, 16)
        elif self.direccion == "derecha":
            self.imagen = (0, self._sprite_x, 48, 16, 16)
        else:  # izquierda
            self.imagen = (0, self._sprite_x, 32, 16, 16)

        pos_x = self.x * self.TAMANO
        pos_y = (self.y * self.TAMANO) + self.ESPACIO_COMANDAS

        # Imprimir el chef
        pyxel.blt(pos_x, pos_y, *self.imagen, 8)

        # Si tiene un objeto y no está mirando arriba, pintarlo en sus manos
        if self.objeto is not None and self.direccion != "arriba":
            self.objeto.modificar_centrado(self.direccion)
            self.objeto.dibujar(pos_x, pos_y, "mano")

        #Dibujar la barra de proceso
        self.barra_corte.dibujar(pos_x, pos_y)
    def interactuar(self, casilla_delante: Casilla):
        """Acciones que solo requieren de pulsar una vez a la tecla de acción"""
        # 1. EL CHEF TIENE LAS MANOS VACÍAS
        if self.objeto is None:
            # Cajas de ingredientes y pila de platos (tipos 3 al 8)
            if casilla_delante.tipo_casilla >= 3 and casilla_delante.tipo_casilla <= 8:
                self.objeto = self._factory.crear_objeto(casilla_delante.tipo_casilla, self.x, self.y) # Crear el objeto correspondiete

            # Recoger algo que ya esté apoyado en encimera (1), tabla (9), sartén (10) o batidora (11)
            elif (casilla_delante.tipo_casilla == 1 or casilla_delante.tipo_casilla == 9 or casilla_delante == 10 or casilla_delante == 11) and casilla_delante.objeto_encima != None:
                self.objeto = casilla_delante.quitar_objeto()

        # 2. EL CHEF LLEVA UN OBJETO EN LA MANO
        else:
            # Dejar el objeto (plato o ingrediente) en una encimera vacía (1)
            if casilla_delante.tipo_casilla == 1 and casilla_delante.objeto_encima == None:
                casilla_delante.poner_objeto(self.objeto)
                self.objeto = None # Quitar el objeto del chef
                if self._factory.se_puede_cortar(self.objeto):
                    casilla_delante.poner_objeto(self.objeto)
                    self.objeto = None # Quitar el objeto del chef

            # Si la casilla de delante tiene un plato y el chef no lleva un plato, meter el ingrediente en el plato
            elif casilla_delante.tipo_casilla == 1 and self._factory.es_plato(casilla_delante.objeto_encima) and not self._factory.es_plato(self.objeto):
                casilla_delante.objeto_encima.agregar_ingrediente(self.objeto) # Añadir el objeto del chef al plato
                self.objeto = None # Quitar el objeto al chef

            # Si llevas un plato en la mano, poder coger ingredientes directamente de la encimera
            elif casilla_delante.tipo_casilla == 1 and self._factory.es_ingrediente(casilla_delante.objeto_encima) and self._factory.es_plato(self.objeto):
                self.objeto.agregar_ingrediente(casilla_delante.objeto_encima) # Meter en el plato el ingrediente de la mesa
                casilla_delante.objeto_encima = None # Quitar el objeto de la mesa

            # Poneer el objeto en la tabla de cortar, comprobando si se puede cortar o no
            elif (casilla_delante.tipo_casilla == 9 and casilla_delante.objeto_encima == None and self._factory.se_puede_cortar(self.objeto)):
                casilla_delante.poner_objeto(self.objeto)
                self.objeto = None

            # Cubo de basura (13): vaciar las manos (o vaciar el plato si lleva uno)
            elif casilla_delante.tipo_casilla == 13:
                # SI tiene un plato, vaciar el plato
                if self._factory.es_plato(self.objeto):
                    self.objeto.vaciar()
                # Si no tiene plato quitar eliminar el objeto del chef
                else:
                    self.objeto = None

            # NUEVO: Sartén (10) y Batidora (11)
            elif casilla_delante.tipo_casilla in (10, 11) and self._factory.es_plato(self.objeto):
                # Si el plato está vacío y hay una receta terminada, recogerla en el plato
                if self.objeto.comprobar_esta_vacio() and casilla_delante.receta_lista is not None:
                    self.objeto.servir_receta(casilla_delante.receta_lista)
                    casilla_delante.limpiar_estacion()
                # Si el plato tiene ingredientes, volcarlos en la sartén o batidora
                elif len(self.objeto.contenido) > 0:
                    casilla_delante.cargar_desde_plato(self.objeto)

            # NUEVO: Zona de entrega (14)
            elif casilla_delante.tipo_casilla == 14 and self._factory.es_plato(self.objeto):

                # Comprobar que el plato no está vacío
                if not self.objeto.comprobar_esta_vacio():

                    # Guardar el plato que se va a entregar
                    plato = self.objeto

                    # Quitar el plato de las manos del chef
                    self.objeto = None

                    # Devolver el plato al tablero para comprobar la comanda
                    return plato

    def procesar_en_estacion(self, casilla_delante: Casilla):
        if casilla_delante.tipo_casilla == 9 and casilla_delante.objeto_encima != None and self.objeto == None: # Tabla de cortar
            casilla_delante.objeto_encima.cortar()
            # Actualizar la barra con el tiempo_cortado del ingrediente
            self.barra_corte.actualizar(casilla_delante.objeto_encima.tiempo_cortado)