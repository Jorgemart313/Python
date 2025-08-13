class Persona:
    def __init__(self,nombre, apellido):
        self.nombre = nombre
        self.apellido = apellido

class Cliente(Persona):
    def __init__(self, nombre, apellido, numero_cuenta, balance):
        super().__init__(nombre, apellido)
        self.numero_cuenta = numero_cuenta
        self.balance = balance

    def __str__(self):
        return f'{self.nombre} {self.apellido} - Cuenta Nº {self.numero_cuenta} - Saldo: ${self.balance:.2f}'

    def depositar(self):
        cantidad_dinero = float(input("Cuanto quieres depositar en tu cuenta?"))
        print(f'Has agregado {cantidad_dinero} a tu cuenta nro {self.numero_cuenta}')
        self.balance = self.balance + cantidad_dinero
        print(f'Se depositaron ${cantidad_dinero}. Saldo actual: ${self.balance:.2f}')

    def retirar(self):
        cantidad = float(input("Cuanto quieres re   tirar de tu cuenta?"))

        if cantidad <= self.balance:
            self.balance -= cantidad
            print(f'Se retiraron ${cantidad}. Saldo actual: ${self.balance:.2f}')
        else:
            print("❌ Fondos insuficientes.")

# Parte grafica

def crear_cliente():
    nombre = input("Ingresa tu nombre: ")
    apellido = input("Ingresa tu apellido: ")
    cuenta = input("Ingresa tu número de cuenta: ")
    saldo = float(input("Ingresa tu saldo inicial: "))
    return Cliente(nombre, apellido, cuenta, saldo)

def inicio():
    cliente = crear_cliente()
    print(f'\n¡Bienvenido/a {cliente.nombre} {cliente.apellido} a TuBanco!')

    while True:
        print("""
                ---------------------------
                       TU BANCO
                ---------------------------
                ¿Qué deseas hacer?
                1 - Depositar dinero
                2 - Retirar dinero
                3 - Ver estado de cuenta
                4 - Salir
                """)
        opcion = input("Selecciona una opción: ")

        if opcion == '1':
            cliente.depositar()
        elif opcion == '2':
            cliente.retirar()
        elif opcion == '3':
            print(cliente)
        elif opcion == "4":
            print("Gracias por usar TuBanco. ¡Hasta luego!")
            break
        else:
            print("Opción inválida. Intenta de nuevo.")

# iniciar programa
inicio()