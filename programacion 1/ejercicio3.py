class Coche:
    def __init__(self, marca, modelo, año):
        self.__marca = marca
        self.__modelo = modelo
        self.__año = año

    def describir(self):
        print("Marca:", self.__marca)
        print("Modelo:", self.__modelo)
        print("Año:", self.__año)
        print("-------------------")


# Crear varios objetos con diferentes parámetros
coche1 = Coche("Toyota", "Corolla", 2020)
coche2 = Coche("Chevrolet", "Spark", 2018)
coche3 = Coche("Mazda", "CX-5", 2022)
coche4 = Coche("Renault", "Logan", 2019)
coche5 = Coche("Kia", "Rio", 2021)

# Mostrar información
coche1.describir()
coche2.describir()
coche3.describir()
coche4.describir()
coche5.describir()