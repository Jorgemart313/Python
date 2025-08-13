class Animal:

    def __init__(self,edad,color):
        self.edad = edad
        self.color = color

    def nacer(self):
        print('Este animal ha nacido')

    def hablar(self):
        print('Este animal emite un sonido')

class Pajaro(Animal):

    def __init__(self,edad, color, alturavuelo):
        self.edad = edad
        self.color = color
        self.alturavuelo = alturavuelo

    def hablar(self):
        print('pio')

    def volar(self,metros):
        print(f'El Pajaro ha volado {metros} Metros')

piolin = Pajaro(3,'amarillo', 60)

mianimal = Animal(5,'rojo')


piolin 
