from abc import ABC, abstractmethod

# =========================
# CLASES DE VEHICULOS
# =========================

class Vehiculo:
    def __init__(self, velocidad):
        self.velocidad = velocidad

    def acelerar(self):
        print("El vehículo está acelerando")


class Coche(Vehiculo):
    def __init__(self, marca, modelo, año, velocidad):
        super().__init__(velocidad)
        self.__marca = marca
        self.__modelo = modelo
        self.__año = año

    def acelerar(self):
        print("El coche acelera rápidamente a", self.velocidad, "km/h 🚗")

    def describir(self):
        print("Coche:", self.__marca, self.__modelo, self.__año, "- Velocidad:", self.velocidad)
        print("-------------------")


class Bicicleta(Vehiculo):
    def __init__(self, tipo, velocidad):
        super().__init__(velocidad)
        self.tipo = tipo

    def acelerar(self):
        print("La bicicleta acelera pedaleando hasta", self.velocidad, "km/h 🚴")

    def describir(self):
        print("Bicicleta tipo:", self.tipo, "- Velocidad:", self.velocidad)
        print("-------------------")


# Objetos Coche
coche1 = Coche("Toyota", "Corolla", 2020, 120)
coche2 = Coche("Chevrolet", "Spark", 2018, 100)
coche3 = Coche("Mazda", "CX-5", 2022, 150)
coche4 = Coche("Renault", "Logan", 2019, 110)
coche5 = Coche("Kia", "Rio", 2021, 130)

# Objetos Bicicleta
bici1 = Bicicleta("Montaña", 40)
bici2 = Bicicleta("Ruta", 35)

# Mostrar info
coche1.describir()
coche2.describir()
coche3.describir()
coche4.describir()
coche5.describir()

bici1.describir()
bici2.describir()

# Polimorfismo vehículos
vehiculos = [coche1, coche2, coche3, coche4, coche5, bici1, bici2]

print("\n--- ACELERANDO VEHÍCULOS ---")
for v in vehiculos:
    v.acelerar()


# CLASES ABSTRACTAS


class Animal(ABC):
    @abstractmethod
    def hacerSonido(self):
        pass


class Perro(Animal):
    def hacerSonido(self):
        print("🐶 El perro ladra: ¡Guau guau!")


class Gato(Animal):
    def hacerSonido(self):
        print("🐱 El gato maúlla: ¡Miau!")


# Crear varios animales
perro1 = Perro()
perro2 = Perro()
gato1 = Gato()
gato2 = Gato()

# Lista de animales
animales = [perro1, gato1, perro2, gato2]

print("\n--- SONIDOS DE ANIMALES ---")
for animal in animales:
    animal.hacerSonido()