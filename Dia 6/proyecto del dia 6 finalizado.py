import os
from pathlib import Path
from os import system

mi_ruta = Path(Path.home(), 'Recetas')

if not mi_ruta.exists():
    mi_ruta.mkdir()


# Funciones

def contar_recetas(ruta):
    contador = 0
    for txt in Path(ruta).glob('**/*.txt'):
        contador += 1
    return contador  # ← faltaba esto

def menuinicio():
    system('cls' if os.name == 'nt' else 'clear')
    print('''
    -----------------------------
             Bienvenido
    -----------------------------
    ''')
    print(f'Las recetas se encuentran en {mi_ruta}')
    print(f'Total de recetas: {contar_recetas(mi_ruta)}')

    eleccion_menu = 'x'
    while not eleccion_menu.isnumeric() or int(eleccion_menu) not in range(1, 7):
        print('''Elige una opción:
        [1] - Leer Receta
        [2] - Crear Receta nueva
        [3] - Crear Categoría nueva
        [4] - Eliminar Receta
        [5] - Eliminar Categoría
        [6] - Salir del Programa
        ''')
        eleccion_menu = input()
    return eleccion_menu

def mostrar_categorias(ruta):
    print('Categorías: ')
    lista_categorias = []
    for contador, carpeta in enumerate(Path(ruta).iterdir(), 1):
        print(f'[{contador}] - {carpeta.name}')
        lista_categorias.append(carpeta)
    return lista_categorias

def elegir_categoria(lista):
    eleccion_correcta = 'x'
    while not eleccion_correcta.isnumeric() or int(eleccion_correcta) not in range(1, len(lista) + 1):
        eleccion_correcta = input('\nElige una categoría: ')
    return lista[int(eleccion_correcta) - 1]

def mostrar_recetas(ruta):
    print('Recetas: ')
    lista_recetas = []
    for contador, receta in enumerate(Path(ruta).glob('*.txt'), 1):
        print(f'[{contador}] - {receta.name}')
        lista_recetas.append(receta)
    return lista_recetas

def elegir_recetas(lista):
    eleccion_receta = 'x'
    while not eleccion_receta.isnumeric() or int(eleccion_receta) not in range(1, len(lista) + 1):
        eleccion_receta = input('\nElige una receta: ')
    return lista[int(eleccion_receta) - 1]

def leer_receta(receta):
    print(receta.read_text())  # ← corregido

def crear_receta(ruta):
    existe = False
    while not existe:
        print('Escribe el nombre de tu receta:')
        nombre_receta = input() + '.txt'
        print('Escribe tu nueva receta:')
        contenido_receta = input()
        ruta_nueva = Path(ruta, nombre_receta)

        if not ruta_nueva.exists():
            ruta_nueva.write_text(contenido_receta)  # ← corregido
            print(f'Tu receta {nombre_receta} ha sido creada')
            existe = True
        else:
            print('Lo siento, la receta ya existe.')

def crear_categoria(ruta):
    existe = False
    while not existe:
        print('Escribe el nombre de la nueva categoría:')
        nombre_categoria = input()
        ruta_nueva = Path(ruta, nombre_categoria)

        if not ruta_nueva.exists():
            ruta_nueva.mkdir()  # ← corregido
            print(f'Tu nueva categoría {nombre_categoria} ha sido creada')
            existe = True
        else:
            print('Lo siento, la categoría ya existe.')

def eliminar_receta(receta):
    Path(receta).unlink()  # ← corregido
    print(f'La receta {receta.name} fue eliminada')

def eliminar_categoria(categoria):
    Path(categoria).rmdir()
    print(f'La categoría {categoria.name} fue eliminada')

def volver_inicio():
    eleccion_regresar = 'x'
    while eleccion_regresar.lower() != 'v':
        eleccion_regresar = input('\nPresiona V para volver al menú: ')

# Programa principal

finalizar_programa = False

while not finalizar_programa:
    menu = menuinicio()

    if menu == "1":
        mis_categorias = mostrar_categorias(mi_ruta)
        mi_categoria = elegir_categoria(mis_categorias)
        mis_recetas = mostrar_recetas(mi_categoria)
        mi_receta = elegir_recetas(mis_recetas)
        leer_receta(mi_receta)
        volver_inicio()

    elif menu == "2":
        mis_categorias = mostrar_categorias(mi_ruta)
        mi_categoria = elegir_categoria(mis_categorias)
        crear_receta(mi_categoria)
        volver_inicio()

    elif menu == "3":
        crear_categoria(mi_ruta)
        volver_inicio()

    elif menu == "4":
        mis_categorias = mostrar_categorias(mi_ruta)
        mi_categoria = elegir_categoria(mis_categorias)
        mis_recetas = mostrar_recetas(mi_categoria)
        mi_receta = elegir_recetas(mis_recetas)
        eliminar_receta(mi_receta)
        volver_inicio()

    elif menu == "5":
        mis_categorias = mostrar_categorias(mi_ruta)
        mi_categoria = elegir_categoria(mis_categorias)
        eliminar_categoria(mi_categoria)
        volver_inicio()

    elif menu == "6":
        finalizar_programa = True
