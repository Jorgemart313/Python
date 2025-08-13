import pygame
import random

# Inicializamos pygame
pygame.init()

# Dimensiones de la ventana
ANCHO = 800
ALTO = 600
pantalla = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("DVD Bounce")

# Cargamos el logo del DVD
logo_original = pygame.image.load("dvd.png")  # Usá una imagen PNG con fondo transparente
# Escalamos el logo

# Creamos una función para cambiarle el color al logo
def cambiar_color(logo):
    nuevo_logo = logo.copy()
    color = (
        random.randint(50, 255),
        random.randint(50, 255),
        random.randint(50, 255)
    )
    # Cambiamos el color de cada píxel no transparente
    for x in range(nuevo_logo.get_width()):
        for y in range(nuevo_logo.get_height()):
            r, g, b, a = nuevo_logo.get_at((x, y))
            if a > 0:  # Si no es transparente
                nuevo_logo.set_at((x, y), color + (a,))
    return nuevo_logo

# Variables del logo
logo = cambiar_color(logo_original)
x = random.randint(0, ANCHO - logo.get_width())
y = random.randint(0, 600 - logo.get_height())
vel_x = 3
vel_y = 3

# Reloj para controlar FPS
reloj = pygame.time.Clock()

# Bucle principal del juego
ejecutando = True
while ejecutando:
    pantalla.fill((0, 0, 0))  # Fondo negro

    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            ejecutando = False

    # Actualizamos posición
    x += vel_x
    y += vel_y

    # Rebotar en bordes
    reboto = False
    if x <= 0 or x + logo.get_width() >= ANCHO:
        vel_x *= -1
        reboto = True
    if y <= 0 or y + logo.get_height() >= 621:
        vel_y *= -1
        reboto = True

    # Cambiar color si rebotó
    if reboto:
        logo = cambiar_color(logo_original)

    # Dibujar logo
    pantalla.blit(logo, (x, y))

    pygame.display.update()
    reloj.tick(60)  # Limitamos a 60 FPS

# Salimos del juego
pygame.quit()