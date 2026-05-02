class Coche:
    def __init__(self, marca, modelo, año):
        self.marca = marca
        self.modelo = modelo
        self.año = año

    def describir(self):
        print("Marca:", self.marca)
        print("Modelo:", self.modelo)
        print("Año:", self.año)
        print("-------------------")

# Crear varios objetos
coche1 = Coche("Toyota", "Corolla", 2020)
coche2 = Coche("Chevrolet", "Spark", 2018)
coche3 = Coche("Mazda", "CX-5", 2022)

# Usar el método en cada uno
coche1.describir()
coche2.describir()
coche3.describir()