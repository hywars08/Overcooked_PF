import pyxel
from chef import Chef
from casilla import Casilla
from comandas import Comandas

class Tablero:
    TAMANO_CASILLA = 16  # Son 16 píxeles
    FPS = 8  # Fotogramas por segundo

    def __init__(self, ancho: int, alto: int):
        self.ancho = ancho
        self.alto = alto

        # Matriz del mapa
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
        self.casillas = []
        for y in range(len(self.__mapa)):
            fila_objetos = []
            for x in range(len(self.__mapa[y])):
                tipo_casilla = self.__mapa[y][x]
                nueva_casilla = Casilla(x, y, tipo_casilla)
                fila_objetos.append(nueva_casilla)
            self.casillas.append(fila_objetos)

        self.chef1 = Chef(1, 2, "jugador1")
        self.chef2 = Chef(1, 6, "jugador2")
        self.chefs = [self.chef1, self.chef2]

        # NUEVO: Crear el tablero de comandas
        self.comandas = Comandas(self.FPS)

        # Inicializar pyxel
        pyxel.init(
            self.ancho * Tablero.TAMANO_CASILLA,
            self.alto * Tablero.TAMANO_CASILLA,
            title="Overcooked en pyxel",
            display_scale=4,
            fps=8
        )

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

    # NUEVO: Limpiar la cocina al pasar al siguiente nivel
    def _reiniciar_cocina(self):

        # Eliminar los objetos que haya en las casillas
        for fila in self.casillas:
            for casilla in fila:
                casilla.objeto_encima = None

        # Devolver a los chefs a sus posiciones iniciales
        self.chef1.x = 1
        self.chef1.y = 2
        self.chef2.x = 1
        self.chef2.y = 6

        # Vaciar las manos de los chefs y reiniciar su dirección
        for chef in self.chefs:
            chef.objeto = None
            chef.direccion = "abajo"

        # Eliminar los objetos que haya en las casillas
            for fila in self.casillas:
                for casilla in fila:
                    casilla.objeto_encima = None
                    casilla.limpiar_estacion()  # NUEVO
    def _actualizar(self):
        """Método interno ejecutado en cada fotograma por Pyxel."""
        if pyxel.btn(pyxel.KEY_ESCAPE):
            pyxel.quit()

        # NUEVO: Comprobar si ha terminado el servicio
        if self.comandas.terminado():

            # Si no se han cometido tres fallos, pasar al siguiente nivel
            if self.comandas.fallos < 3 and pyxel.btnp(pyxel.KEY_RETURN):
                self.comandas.nivel += 1
                self.comandas.iniciar_servicio()
                self._reiniciar_cocina()
            return
        # NUEVO: Actualizar los pedidos y el tiempo
        self.comandas.actualizar()

        # Detener el juego si se acaba el tiempo o se alcanzan tres fallos
        if self.comandas.terminado():
            return
        
        # NUEVO: Actualizar automáticamente el cocinado de sartenes (10) y batidoras (11)
        for fila in self.casillas:
            for casilla in fila:
                if casilla.tipo_casilla in (10, 11):
                    casilla.procesar_estacion()
        for chef in self.chefs:
            # Movimiento del chef
            if (pyxel.btn(chef.controles["arriba"]) or pyxel.btn(chef.controles["abajo"]) or
                    pyxel.btn(chef.controles["izquierda"]) or pyxel.btn(chef.controles["derecha"])):
                chef.direccion_chef()
                casilla_delante = self._casilla_delante_chef(chef)
                if casilla_delante is not None and casilla_delante.tipo_casilla == 0:
                    chef.mover(len(self.casillas[0]), len(self.casillas))

            # Interacción del chef
            casilla_delante = self._casilla_delante_chef(chef)
            if casilla_delante is not None:
                if pyxel.btnp(chef.controles["interactuar"]):

                    # NUEVO: Recoger el plato si el chef lo ha entregado
                    plato = chef.interactuar(casilla_delante)

                    # Comprobar si coincide con alguna comanda
                    if plato is not None:
                        self.comandas.entregar(plato.receta)

                        # Detener el juego si se alcanzan tres fallos
                        if self.comandas.terminado():
                            return

                if pyxel.btn(chef.controles["accion"]):
                    chef.procesar_en_estacion(casilla_delante)

    def _dibujar(self):
        """Método interno de renderizado ejecutado en cada fotograma por Pyxel."""
        pyxel.cls(0)
        for fila in self.casillas:
            for casilla in fila:
                casilla.dibujar()

        for chef in self.chefs:
            chef.dibujar()

        # NUEVO: Dibujar el tablero de comandas
        self.comandas.dibujar()

    def _casilla_delante_chef(self, chef: Chef):
        """Calcula y devuelve la Casilla que tiene enfrente el chef."""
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

        if 0 <= y_delante < len(self.__mapa) and 0 <= x_delante < len(self.__mapa[0]):
            return self.casillas[y_delante][x_delante]
        return None
        
            