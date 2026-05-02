# Clase padre
class Vehiculo:
    def __init__(self, velocidad):
        self.velocidad = velocidad

    def acelerar(self):
        print("El vehículo está acelerando")


# Clase hija Coche
class Coche(Vehiculo):
    def __init__(self, marca, modelo, año, velocidad):
        super().__init__(velocidad)
        self.__marca = marca
        self.__modelo = modelo
        self.__año = año

    # Sobreescritura del método acelerar
    def acelerar(self):
        print("El coche acelera rápidamente a", self.velocidad, "km/h")

    # Método describir
    def describir(self):
        print("Coche:", self.__marca, self.__modelo, self.__año, "- Velocidad:", self.velocidad)
        print("-------------------")


# Clase hija Bicicleta
class Bicicleta(Vehiculo):
    def __init__(self, tipo, velocidad):
        super().__init__(velocidad)
        self.tipo = tipo

    # Sobreescritura del método acelerar
    def acelerar(self):
        print("La bicicleta acelera pedaleando hasta", self.velocidad, "km/h")

    def describir(self):
        print("Bicicleta tipo:", self.tipo, "- Velocidad:", self.velocidad)
        print("-------------------")


# 🔥 TODOS los objetos de Coche
coche1 = Coche("Toyota", "Corolla", 2020, 120)
coche2 = Coche("Chevrolet", "Spark", 2018, 100)
coche3 = Coche("Mazda", "CX-5", 2022, 150)
coche4 = Coche("Renault", "Logan", 2019, 110)
coche5 = Coche("Kia", "Rio", 2021, 130)

# Objetos Bicicleta
bici1 = Bicicleta("Montaña", 40)
bici2 = Bicicleta("Ruta", 35)

# Mostrar información
coche1.describir()
coche2.describir()
coche3.describir()
coche4.describir()
coche5.describir()

bici1.describir()
bici2.describir()

# 🔥 Mostrar comportamiento diferente (sobreescritura)
coche1.acelerar()
coche2.acelerar()
coche3.acelerar()
coche4.acelerar()
coche5.acelerar()

bici1.acelerar()
bici2.acelerar()