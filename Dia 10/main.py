import pygame
import random
import math
from pygame import mixer

#inicializar a pygame
pygame.init()

#crear pantalla
pantalla = pygame.display.set_mode((800,600))

#Titulo e icono
pygame.display.set_caption('Invasion espacial')
icono = pygame.image.load('ovni.png')
pygame.display.set_icon(icono)
fondo = pygame.image.load('Fondo.jpg')

#agg musica
mixer.music.load('MusicaFondo.mp3')



# variables del jugador
img_jugador = pygame.image.load("cohete.png")
jugador_x = 368
jugador_y = 500
jugador_x_cambio = 0

# variables del enemigo
img_enemigo = []
enemigo_x = []
enemigo_y = []
enemigo_x_cambio = []
enemigo_y_cambio = []
cantidad_enemigos = 8

for ene in range(cantidad_enemigos):

    img_enemigo.append(pygame.image.load("enemigo.png"))
    enemigo_x.append(random.randint(0,736))
    enemigo_y.append(random.randint(50,200))
    enemigo_x_cambio.append(0.5)
    enemigo_y_cambio.append(50)

# variables de la bala
img_bala = pygame.image.load("bala.png")
bala_x = 0
bala_y = 500
bala_x_cambio = 0
bala_y_cambio = 10
bala_visible = False

#puntaje
puntaje = 0
fuente = pygame.font.Font('freesansbold.ttf',32)
texto_x = 10
texto_y = 10

#texto final de juego
Fuente_final = pygame.font.Font('freesansbold.ttf',40)
def texto_final():
    mifuentefinal = Fuente_final.render('Juego Terminado',True, (255,255,255))
    recttexto = mifuentefinal.get_rect()
    recttexto.center = (400,300)
    pantalla.blit(mifuentefinal,recttexto)

#funcion mostrar puntaje
def mostrar_puntaje(x,y):
    texto = fuente.render(f'Puntaje: {puntaje}',True,(255,255,255))
    pantalla.blit(texto,(x,y))
#funcion disparar bala
def disparar_bala(x,y):
    global bala_visible
    bala_visible = True
    pantalla.blit(img_bala,(x + 16 ,y + 10))


#funcion jugador
def jugador(x,y):
    pantalla.blit(img_jugador,(x,y))

#funcion enemigo
def enemigo(x,y,ene):
    pantalla.blit(img_enemigo[ene],(x,y))

#funcion impacto
def hay_colision(x_1, y_1,x_2, y_2):
    distancia = math.sqrt(math.pow(x_1 - x_2,2) + math.pow(y_2- y_1, 2))
    if distancia < 27:
        return True
    else:
        return False

#loop del juego
se_ejecuta = True
while se_ejecuta:
    #imagen de fondo
    pantalla.blit(fondo,(0,0))

    #iterar eventos
    for evento in pygame.event.get():

        #evento cerrar
        if evento.type == pygame.QUIT:
            se_ejecuta = False

        #evento presionar teclas
        if evento.type == pygame.KEYDOWN:
            print('una tecla fue presionada')
            if evento.key == pygame.K_a:
                print('Letra izquierda presionada')
                jugador_x_cambio = -0.3
            if evento.key == pygame.K_d:
                print('Letra derecha presionada')
                jugador_x_cambio = +0.3
            if evento.key == pygame.K_SPACE:
                sonido_bala = mixer.Sound('disparo.mp3')
                sonido_bala.play()
                if bala_visible == False:
                    print('Disparo una bala')
                    bala_x = jugador_x
                    disparar_bala(bala_x,bala_y)

        #evento soltar tecla
        if evento.type == pygame.KEYUP:
            if evento.key == pygame.K_a or evento.key == pygame.K_d:
                print('Tecla soltada')
                jugador_x_cambio = 0

#modificar posicion del jugador
    jugador_x += jugador_x_cambio

    #mantener dentro de bordes al jugador
    if jugador_x <= 0:
        jugador_x = 0
    elif jugador_x >= 736:
        jugador_x = 736

    # modificar posicion del enemigo
    for e in range(cantidad_enemigos):
        # fin del juego
        if enemigo_y[e] > 500:
            for k in range(cantidad_enemigos):
                enemigo_y[e] = 1000
                texto_final()
        enemigo_x[e] += enemigo_x_cambio[e]



    # mantener dentro de bordes al enemigo
        if enemigo_x[e] <= 0:
            enemigo_x_cambio[e] = 0.3
            enemigo_y[e] += enemigo_y_cambio[e]
        elif enemigo_x[e] >= 736:
            enemigo_x_cambio[e] = -0.3
            enemigo_y[e] += enemigo_y_cambio[e]

        # colision
        colision = hay_colision(enemigo_x[e], enemigo_y[e], bala_x, bala_y)
        if colision:
            sonidocolicion = mixer.Sound('Golpe.mp3')
            sonidocolicion.play()
            bala_y = 500
            bala_visible = False
            puntaje = puntaje + 1
            print(puntaje)
            enemigo_x[e] = random.randint(0, 736)
            enemigo_y[e] = random.randint(50, 200)

        enemigo(enemigo_x[e], enemigo_y[e],e)


    #movimiento bala
    if bala_y <= -64:
        bala_y = 500
        bala_visible = False
    if bala_visible:
        disparar_bala(bala_x,bala_y)
        bala_y -= bala_y_cambio





    jugador(jugador_x,jugador_y)

    mostrar_puntaje(texto_x,texto_y)

#actualizar
    pygame.display.update()