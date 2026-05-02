class Coche:
    def __init__(self, marca, modelo, año):
        self.__marca = marca
        self.__modelo = modelo
        self.__año = año

    # Getter marca
    def getMarca(self):
        return self.__marca

    # Setter marca
    def setMarca(self, nueva_marca):
        self.__marca = nueva_marca

    # Getter modelo
    def getModelo(self):
        return self.__modelo

    # Setter modelo
    def setModelo(self, nuevo_modelo):
        self.__modelo = nuevo_modelo

    # Getter año
    def getAño(self):
        return self.__año

    # Setter año
    def setAño(self, nuevo_año):
        self.__año = nuevo_año

    # Método para mostrar info
    def describir(self):
        print("Marca:", self.__marca)
        print("Modelo:", self.__modelo)
        print("Año:", self.__año)
        print("-------------------")


# Crear objeto
coche1 = Coche("Toyota", "Corolla", 2020)

# Usar getters
print("Marca actual:", coche1.getMarca())

# Usar setters (modificar datos)
coche1.setMarca("Mazda")
coche1.setModelo("CX-5")
coche1.setAño(2022)

# Mostrar cambios
coche1.describir()