import pyxel
from chef import Chef
from casilla import Casilla
from comandas import Comandas

# Clase principal del juego que coordina el mapa, los chefs, las estaciones y las comandas
class Tablero:
    TAMANO_CASILLA = 16  # Son 16 píxeles
    FPS = 8  # Fotogramas por segundo

    def __init__(self, ancho: int, alto: int):
        # Atributos que guardan el ancho y el alto del tablero
        self.ancho = ancho
        self.alto = alto

        # Matriz del mapa que controla que es cada casilla. (cada número es un tipo distinto de casilla)
        self.__mapa = [
            [ 3,  4,  5,  1,  9,  1, 11,  1,  1,  1,  1, 14],  # Fila 0
            [ 0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0],  # Fila 1
            [ 0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0],  # Fila 2
            [ 0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0],  # Fila 3
            [ 2,  1,  2,  1,  2, 13,  2,  1,  2, 12,  1,  2],  # Fila 4
            [ 0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0],  # Fila 5
            [ 0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0],  # Fila 6
            [ 0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0],  # Fila 7
            [ 6,  7,  1,  1,  1,  9,  1, 10,  1,  8,  1,  1]   # Fila 8
        ]

        # Transformamos la matriz de números en una matriz de objetos Casilla
        self.__casillas = []
        for y in range(len(self.__mapa)):
            fila_objetos = []
            for x in range(len(self.__mapa[y])):
                tipo_casilla = self.__mapa[y][x]
                nueva_casilla = Casilla(x, y, tipo_casilla)
                fila_objetos.append(nueva_casilla)
            self.__casillas.append(fila_objetos)

        # Creación de los objetos "chef"
        self.__chef1 = Chef(1, 2, "jugador1")
        self.__chef2 = Chef(1, 6, "jugador2")
        self.__chefs = [self.__chef1, self.__chef2]

        # Creación del objeto "comandas" 
        self.__comandas = Comandas(self.FPS)

        # Inicializar pyxel
        pyxel.init(self.ancho * Tablero.TAMANO_CASILLA, self.alto * Tablero.TAMANO_CASILLA, title="Overcooked en pyxel", display_scale=4, fps=8)

        # Cargando el archivo pyxres con las imágenes
        pyxel.load("assets/my_resource.pyxres")

        # Llamar al método actualizar y dibujar en cada fotograma
        pyxel.run(self._actualizar, self._dibujar)

    @property
    def ancho(self) -> int:
        return self.__ancho

    @ancho.setter
    def ancho(self, ancho: int):
        if not isinstance(ancho, int):
            raise TypeError("El ancho debe ser un número entero")
        if ancho < 1:
            raise ValueError("El ancho debe ser un número entero positivo")
        self.__ancho = ancho

    @property
    def alto(self) -> int:
        return self.__alto

    @alto.setter
    def alto(self, alto: int):
        if not isinstance(alto, int):
            raise TypeError("El alto debe ser un número entero")
        if alto < 1:
            raise ValueError("El alto debe ser un número entero positivo")
        self.__alto = alto

    # Propiedad de solo lectura (sin setter) para consultar la matriz de casillas
    @property
    def casillas(self) -> list:
        return self.__casillas

    # Propiedad de solo lectura (sin setter) para consultar el primer chef
    @property
    def chef1(self) -> Chef:
        return self.__chef1

    # Propiedad de solo lectura (sin setter) para consultar el segundo chef
    @property
    def chef2(self) -> Chef:
        return self.__chef2

    # Propiedad de solo lectura (sin setter) para consultar el gestor de comandas
    @property
    def comandas(self) -> Comandas:
        return self.__comandas

    # Método que reinicia el nivel para cuando pases de nivel (resetear todo al inicio)
    def _reiniciar_cocina(self):
        # Eliminar los objetos que haya en las casillas
        for fila in self.__casillas:
            for casilla in fila:
                casilla.objeto_encima = None
                casilla.limpiar_estacion()

        # Devolver a los chefs a sus posiciones iniciales
        self.__chef1.x = 1
        self.__chef1.y = 2
        self.__chef2.x = 1
        self.__chef2.y = 6

        # Vaciar las manos de los chefs y reiniciar su dirección
        for chef in self.__chefs:
            chef.objeto = None
            chef.direccion = "abajo"

    # Método de pyxel que se llama cada fotograma
    def _actualizar(self):
        if pyxel.btn(pyxel.KEY_ESCAPE):
            pyxel.quit()

        # Comprobar si se ha terminado el nivel o no (3 fallos o se acaba el tiempo de la ronda)
        if self.__comandas.terminado():
            # Si no se han cometido tres fallos, pasar al siguiente nivel (tienes que pulsar la tecla enter para ir al próximo nivel)
            if self.__comandas.fallos < 3 and pyxel.btnp(pyxel.KEY_RETURN):
                self.__comandas.nivel += 1 # Sumar uno al contador del nivel
                self.__comandas.iniciar_servicio() # # Establecer el inicio del nivel
                self._reiniciar_cocina() # Reiniciar el nivel (posición del chef, limpiar las mesas, etc)
            return

        # Actualizar las comandas 
        self.__comandas.actualizar()

        # Bucle que recorre toda la matriz y actualiza las estaciones 10 = Sartén ; 11 = Batidora
        for fila in self.__casillas:
            for casilla in fila:
                # Si es una estación
                if casilla.tipo_casilla == 10 or casilla.tipo_casilla == 11:
                    casilla.procesar_estacion() # Procesar la estación

        # Bucle que recorre la lista donde están los dos chef y gestiona las teclas que han pulsado
        for chef in self.__chefs:
            # Movimiento del chef
            if (pyxel.btn(chef.controles["arriba"]) or pyxel.btn(chef.controles["abajo"]) or pyxel.btn(chef.controles["izquierda"]) or pyxel.btn(chef.controles["derecha"])):
                chef.direccion_chef() # Modificar la dirección del chef
                casilla_delante = self._casilla_delante_chef(chef) # Pillar la casilla de enfrente del chef
                if casilla_delante is not None and casilla_delante.tipo_casilla == 0: # Si la casilla existe (controlar los bordes) y es 0 (suelo) mover al chef
                    chef.mover(len(self.__casillas[0]), len(self.__casillas))

            # Interacción del chef
            casilla_delante = self._casilla_delante_chef(chef)
            # Comprueba si la casilla existe
            if casilla_delante is not None:
                # Comprueba si se ha pulsado el boton de interacción y realizar la interacción en cuestión (controla las interacciones (pulsar))
                if pyxel.btnp(chef.controles["interactuar"]):
                    # Guardar en la variable plato si se ha realizado una entrega para luego comprobar si la entrega es correcta o no
                    plato = chef.interactuar(casilla_delante)

                    # Filtro que solo comprueba cuando se ha entregado un plato
                    if plato is not None:
                        self.__comandas.entregar(plato.receta)

                        # Detener el juego si se alcanzan tres fallos
                        if self.__comandas.terminado():
                            return

                # Controla las acciones (mantener)
                if pyxel.btn(chef.controles["accion"]):
                    chef.procesar_en_estacion(casilla_delante)

    # Método de píxel que dibuja en cada fotograma
    def _dibujar(self):
        pyxel.cls(0) # Borrar pantalla

        # Bucle que recorre toda la matriz y dibuja cada casilla
        for fila in self.__casillas:
            for casilla in fila:
                casilla.dibujar()

        # Dibujar los chef encima de las casillas
        for chef in self.__chefs:
            chef.dibujar()

        # Dibuajar el tablero de comandas
        self.__comandas.dibujar()

    # Metodo que recibe el objeto chef y calcula su casilla de enfrente
    def _casilla_delante_chef(self, chef: Chef):
        x_delante = chef.x
        y_delante = chef.y

        if chef.direccion == "arriba":
            y_delante -= 1
        elif chef.direccion == "abajo":
            y_delante += 1
        elif chef.direccion == "derecha":
            x_delante += 1
        else:
            x_delante -= 1

        # Si es una casill dentro de los límites del mapa devolver el tipo
        if 0 <= y_delante < len(self.__mapa) and 0 <= x_delante < len(self.__mapa[0]):
            return self.__casillas[y_delante][x_delante]

        # Si esta fuera de los límites devolver None
        return None