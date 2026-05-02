from abc import ABC, abstractmethod

# =========================
# CLASE PADRE: VEHICULO
# =========================

class Vehiculo:
    def __init__(self, velocidad):
        self.velocidad = velocidad

    def acelerar(self):
        print("El vehículo está acelerando")


# =========================
# CLASE HIJA: COCHE
# =========================

class Coche(Vehiculo):
    def __init__(self, marca, modelo, año, velocidad):
        super().__init__(velocidad)
        self.__marca = marca
        self.__modelo = modelo
        self.__año = año

    # Getters
    def getMarca(self):
        return self.__marca

    def getModelo(self):
        return self.__modelo

    def getAño(self):
        return self.__año

    # Setters
    def setMarca(self, nueva_marca):
        self.__marca = nueva_marca

    def setModelo(self, nuevo_modelo):
        self.__modelo = nuevo_modelo

    def setAño(self, nuevo_año):
        self.__año = nuevo_año

    # Sobreescritura
    def acelerar(self):
        print("El coche acelera rápidamente a", self.velocidad, "km/h 🚗")

    def describir(self):
        print("Coche:", self.__marca, self.__modelo, self.__año, "- Velocidad:", self.velocidad)
        print("-------------------")


# =========================
# CLASE HIJA: BICICLETA
# =========================

class Bicicleta(Vehiculo):
    def __init__(self, tipo, velocidad):
        super().__init__(velocidad)
        self.tipo = tipo

    def acelerar(self):
        print("La bicicleta acelera pedaleando hasta", self.velocidad, "km/h 🚴")

    def describir(self):
        print("Bicicleta tipo:", self.tipo, "- Velocidad:", self.velocidad)
        print("-------------------")


# =========================
# OBJETOS VEHICULOS
# =========================

coche1 = Coche("Toyota", "Corolla", 2020, 120)
coche2 = Coche("Chevrolet", "Spark", 2018, 100)
coche3 = Coche("Mazda", "CX-5", 2022, 150)
coche4 = Coche("Renault", "Logan", 2019, 110)
coche5 = Coche("Kia", "Rio", 2021, 130)

bici1 = Bicicleta("Montaña", 40)
bici2 = Bicicleta("Ruta", 35)

print("\n--- INFORMACIÓN DE VEHÍCULOS ---")
coche1.describir()
coche2.describir()
coche3.describir()
coche4.describir()
coche5.describir()

bici1.describir()
bici2.describir()

# =========================
# POLIMORFISMO VEHICULOS
# =========================

vehiculos = [coche1, coche2, coche3, coche4, coche5, bici1, bici2]

print("\n--- ACELERANDO VEHÍCULOS ---")
for v in vehiculos:
    v.acelerar()


# =========================
# CLASE ABSTRACTA: ANIMAL
# =========================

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


# Objetos animales
animales = [Perro(), Gato(), Perro(), Gato()]

print("\n--- SONIDOS DE ANIMALES ---")
for a in animales:
    a.hacerSonido()


# =========================
# INTERFAZ: VOLADOR
# =========================

class Volador(ABC):
    @abstractmethod
    def volar(self):
        pass


class Pajaro(Volador):
    def volar(self):
        print("🐦 El pájaro vuela batiendo sus alas en el cielo")


class Avion(Volador):
    def volar(self):
        print("✈️ El avión vuela a gran velocidad con sus motores")


# Objetos voladores
voladores = [Pajaro(), Avion(), Pajaro()]

print("\n--- OBJETOS VOLANDO ---")
for v in voladores:
    v.volar()