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

    # Método describir
    def describir(self):
        print("Coche:", self.__marca, self.__modelo, self.__año, "- Velocidad:", self.velocidad)
        print("-------------------")


# Clase hija Bicicleta
class Bicicleta(Vehiculo):
    def __init__(self, tipo, velocidad):
        super().__init__(velocidad)
        self.tipo = tipo

    def describir(self):
        print("Bicicleta tipo:", self.tipo, "- Velocidad:", self.velocidad)
        print("-------------------")


# 🔥 Varios objetos Coche (como pedían antes)
coche1 = Coche("Toyota", "Corolla", 2020, 120)
coche2 = Coche("Chevrolet", "Spark", 2018, 100)
coche3 = Coche("Mazda", "CX-5", 2022, 150)
coche4 = Coche("Renault", "Logan", 2019, 110)
coche5 = Coche("Kia", "Rio", 2021, 130)

# Objetos Bicicleta
bici1 = Bicicleta("Montaña", 40)
bici2 = Bicicleta("Ruta", 35)

# Usar métodos
coche1.describir()
coche2.describir()
coche3.describir()
coche4.describir()
coche5.describir()

bici1.describir()
bici2.describir()

# Probar herencia
coche1.acelerar()
bici1.acelerar()