import pyxel 
from objeto import Objeto
from casilla import Casilla
from factory import Factory

class Chef(Objeto):
    def __init__(self, x: int, y: int, jugador: str):
        # Índices donde se ubica el chef 
        super().__init__(x, y)

        # Diferenciar los controles en función del jugador que sea.
        self.jugador = jugador

        if self.jugador == "jugador1":
            self.controles = {
                "arriba": pyxel.KEY_W,
                "abajo": pyxel.KEY_S,
                "izquierda": pyxel.KEY_A,
                "derecha": pyxel.KEY_D,
                "interactuar": pyxel.KEY_SPACE
            }
            self.sprite_x = 0
        else: # jugador == 2:
            self.controles = {
                "arriba": pyxel.KEY_UP,
                "abajo": pyxel.KEY_DOWN,
                "izquierda": pyxel.KEY_LEFT,
                "derecha": pyxel.KEY_RIGHT,
                "interactuar": pyxel.KEY_RSHIFT
            }
            self.sprite_x = 16

        # Atributo que controla que objeto lleva
        self.objeto = "ninguno"

        # Dirección del chef
        self.direccion = "abajo" # Por defecto mira hacia abajo el chef

        # Imagen por defecto del chef
        self.imagen = (0, 0, 0, 16, 16)

        self.factory = Factory()
    @property
    def x(self) -> int:
        return self.__x

    @property
    def y(self) -> int:
        return self.__y

    @property
    def jugador(self) -> int:
        return self.__jugador
    
    @property
    def imagen(self) -> tuple:
        return self.__imagen

    @x.setter
    def x(self, x: int):
        if not isinstance(x, int):
            raise TypeError("La posición x debe ser un entero")
        elif x < 0:
            raise ValueError("La posición x no puede ser negativa")
        else:
            self.__x = x

    @y.setter
    def y(self, y: int):
        if not isinstance(y, int):
            raise TypeError("La posición y debe ser un entero")
        elif y < 0:
            raise ValueError("La posición y no puede ser negativa")
        else:
            self.__y = y

    @imagen.setter
    def imagen(self, imagen: tuple):
        if not isinstance(imagen, tuple):
            raise TypeError("La imagen debe ser una tupla")
        elif len(imagen) != 5:
            raise ValueError("La imagen debe ser una tupla con 5 elementos")
        self.__imagen = imagen

    @jugador.setter
    def jugador(self, jugador: str):
        if not isinstance(jugador, str):
            raise TypeError("El jugador debe ser un string")
        elif jugador != "jugador1" and jugador != "jugador2":
            raise ValueError("El jugador debe ser 1 o 2")
        else:
            self.__jugador = jugador

    # Método que controla el movimiento del chef
    def mover(self, ancho_tablero: int, alto_tablero: int):
        # Declaración de constantes 
        VELOCIDAD = 1 

        # Ancho del tablero
        self.ancho_tablero = ancho_tablero
        self.alto_tablero = alto_tablero

        # Calculamos la posición a la que intenta ir
        if self.direccion == "arriba":
            self.y = max(0, self.y - VELOCIDAD)

        elif self.direccion == "abajo": 
            self.y = min(alto_tablero - 1, self.y + VELOCIDAD) # Restarle 1, ya que la posicion de la matriz empieza en 0 
        
        elif self.direccion == "derecha":
            self.x = min(ancho_tablero - 1, self.x + VELOCIDAD) # Restarle 1, ya que la posicion de la matriz empieza en 0
        else:
            self.x = max(0, self.x - VELOCIDAD)

    # Método que modifica la dirección que esta mirando el chef
    def direccion_chef(self):
        if pyxel.btn(self.controles["izquierda"]): 
            self.direccion = "izquierda"
        if pyxel.btn(self.controles["derecha"]): 
            self.direccion = "derecha"
        if pyxel.btn(self.controles["arriba"]):
            self.direccion = "arriba"
        if pyxel.btn(self.controles["abajo"]): 
            self.direccion = "abajo"

    # Método que en función de la acción que este haciendo el chef, devuelve el sprite
    def dibujar_chef(self, casilla_pyxeles: int):
        # Comprobación de si tiene objeto
        if self.tiene_objeto():
            # El objeto es un plato
             if self.factory.es_plato(self.objeto):
                # Filtrar el sprite del chef con el plato dependiendo de la dirección
                if self.direccion == "arriba":
                    self.imagen = (0, 0, 16, 16, 16) # La imagen no cambia porque no se ve el plato desde atras
                elif self.direccion == "abajo": 
                    self.imagen = (0, 16, 0, 16, 16)
                elif self.direccion == "derecha":
                    self.imagen = (0, 16, 48, 16, 16)
                else: # izquierda
                    self.imagen = (0, 16, 32, 16, 16)
                

        else: # No tiene objeto
            if self.direccion == "arriba":
                self.imagen = (0, 0, 16, 16, 16)
            elif self.direccion == "abajo": 
                self.imagen = (0, 0, 0, 16, 16)
            elif self.direccion == "derecha":
                self.imagen = (0, 0, 48, 16, 16)
            else: # izquierda
                self.imagen = (0, 0, 32, 16, 16)

        pyxel.blt(self.x * casilla_pyxeles, 32 + self.y * casilla_pyxeles, *self.imagen, 8) # Sumar 32 píxeles superiores (hueco para el HUD)
    
    def tiene_objeto(self):
        
        return self.objeto is not None

    def que_objeto(self):
        return self.objeto

    def interactuar(self, casilla_delante: Casilla):
        if casilla_delante is None:
            pass
    # 1. EL CHEF TIENE LAS MANOS VACÍAS
        if not self.tiene_objeto():
            # Cajas de ingredientes y pila de platos (tipos 3 al 8)
            if 3 <= casilla_delante.tipo_casilla <= 8:
                self.objeto = self.factory.crear_objeto(casilla_delante.tipo_casilla, self.x, self.y)

            # Recoger algo que ya esté apoyado en una encimera (1), tabla (9), sartén (10) o batidora (11)
            elif casilla_delante.tipo_casilla in (1, 9, 10, 11) and casilla_delante.tiene_objeto():
                self.objeto = casilla_delante.quitar_objeto()

        # 2. EL CHEF LLEVA UN OBJETO EN LA MANO
        else:
            # Dejar el objeto (plato o ingrediente) en una encimera vacía (1)
            if casilla_delante.tipo_casilla == 1 and not casilla_delante.tiene_objeto():
                casilla_delante.poner_objeto(self.objeto)
                self.objeto = None

            # Cubo de basura (13): vaciar las manos (o vaciar el plato si lleva uno)
            elif casilla_delante.tipo_casilla == 13:
                if self.factory.es_plato(self.objeto):
                    self.objeto.vaciar()  # Si quieres conservar el plato limpio
                else:
                    self.objeto = None

            # Zona de entrega (14): entregar si lleva un plato
            elif casilla_delante.tipo_casilla == 14 and self.factory.es_plato(self.objeto):
                # Aquí luego llamarás a la lógica de comprobar comanda
                self.objeto = None
                    
            

            