import random
import pyxel


# Un pedido tiene su propio tiempo, aunque haya dos de la misma receta.
class Pedido:
    # Cada lista contiene las coordenadas Y de los ingredientes en el banco 2.
    RECETAS = {
        "gazpacho": [0, 48],
        "tortilla": [16, 48, 32],
        "huevos_rotos": [16, 32, 64]
    }

    # Diccionario que guarda el sprite de cada plato terminado
    SPRITES_PLATOS = {
        "gazpacho": (2, 0, 96, 16, 16),      
        "tortilla": (2, 0, 112, 16, 16),     
        "huevos_rotos": (2, 0, 128, 16, 16)  
    }
    def __init__(self, fps: int):
        # Elegimos una receta y convertimos su tiempo a fotogramas.
        self.receta = random.choice(list(self.RECETAS))
        if self.receta == "gazpacho":
            self.restante = 48 * fps
            self.puntos = 10
        else:
            self.restante = 60 * fps
            self.puntos = 12

    def dibujar(self, x: int, fps: int):
        # Fondo de la tarjeta del pedido
        pyxel.rect(x, 1, 47, 30, 5)
        # Dibujar el sprite del plato
        if self.receta == "gazpacho":
            sprite = self.SPRITES_PLATOS["gazpacho"]
        elif self.receta == "tortilla":
            sprite = self.SPRITES_PLATOS["tortilla"]
        else: # Huevos rotos
            sprite = self.SPRITES_PLATOS["huevos_rotos"]
        pyxel.blt(x, 0, *sprite, 0)
        segundos = (self.restante + fps - 1) // fps
        color = 7
        if segundos <= 10:
            color = 8
        pyxel.text(x + 17, 5, self.receta[:3].upper(), 6)
        pyxel.text(x + 33, 5, str(segundos) + "s", color) # Imprimir los segundos restantes del pedido
        pyxel.rect(x + 2, 14, 43, 1, 1) # Imprimir una barra que separe el plato de los ingredientes necesarios
        ingredientes = self.RECETAS[self.receta] # Varible que guarda en una lista la posicion y de donde están los ingredientes para dibujarlosD
        inicio = x + (48 - len(ingredientes) * 16) // 2
        for i in range(len(ingredientes)):
            pyxel.blt(inicio + i * 16, 15, 2, 16, ingredientes[i], 16, 16, 0)