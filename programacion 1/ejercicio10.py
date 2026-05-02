from abc import ABC, abstractmethod

# =========================
# EXCEPCIÓN PERSONALIZADA
# =========================

class ExcesoVelocidadException(Exception):
    pass


# =========================
# CLASE MOTOR
# =========================

class Motor:
    def __init__(self, potencia, tipo):
        self.potencia = potencia
        self.tipo = tipo

    def describirMotor(self):
        return f"Motor: {self.potencia} HP, Tipo: {self.tipo}"


# =========================
# CLASE PADRE
# =========================

class Vehiculo:
    def __init__(self, velocidad):
        self.velocidad = velocidad

    def acelerar(self):
        print("El vehículo está acelerando")


# =========================
# CLASE COCHE (CON TODO)
# =========================

class Coche(Vehiculo):
    def __init__(self, marca, modelo, año, velocidad, motor):
        super().__init__(velocidad)
        self.__marca = marca
        self.__modelo = modelo
        self.__año = año
        self.motor = motor

    def acelerar(self):
        print("El coche acelera rápidamente a", self.velocidad, "km/h 🚗")

    def incrementarVelocidad(self, incremento):
        nueva_velocidad = self.velocidad + incremento
        if nueva_velocidad > 200:
            raise ExcesoVelocidadException("⚠️ Exceso de velocidad permitido (200 km/h)")
        self.velocidad = nueva_velocidad

    def describir(self):
        print("Coche:", self.__marca, self.__modelo, self.__año)
        print("Velocidad:", self.velocidad)
        print(self.motor.describirMotor())
        print("-------------------")


# =========================
# CLASE BICICLETA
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
# OBJETOS
# =========================

motor1 = Motor(150, "Gasolina")
motor2 = Motor(100, "Gasolina")
motor3 = Motor(200, "Diésel")
motor4 = Motor(120, "Gasolina")
motor5 = Motor(180, "Híbrido")

coche1 = Coche("Toyota", "Corolla", 2020, 120, motor1)
coche2 = Coche("Chevrolet", "Spark", 2018, 100, motor2)
coche3 = Coche("Mazda", "CX-5", 2022, 150, motor3)
coche4 = Coche("Renault", "Logan", 2019, 110, motor4)
coche5 = Coche("Kia", "Rio", 2021, 130, motor5)

bici1 = Bicicleta("Montaña", 40)
bici2 = Bicicleta("Ruta", 35)

print("\n--- VEHÍCULOS ---")
for v in [coche1, coche2, coche3, coche4, coche5, bici1, bici2]:
    v.describir()

# =========================
# POLIMORFISMO
# =========================

print("\n--- ACELERANDO ---")
for v in [coche1, coche2, coche3, coche4, coche5, bici1, bici2]:
    v.acelerar()

# =========================
# MANEJO DE EXCEPCIONES 🔥
# =========================

print("\n--- PRUEBA DE VELOCIDAD ---")
try:
    coche1.incrementarVelocidad(50)   # OK
    coche1.incrementarVelocidad(40)   # Aquí puede fallar
except ExcesoVelocidadException as e:
    print(e)

coche1.describir()


# =========================
# CLASE ABSTRACTA
# =========================

class Animal(ABC):
    @abstractmethod
    def hacerSonido(self):
        pass


class Perro(Animal):
    def hacerSonido(self):
        print("🐶 Guau guau")


class Gato(Animal):
    def hacerSonido(self):
        print("🐱 Miau")


print("\n--- ANIMALES ---")
for a in [Perro(), Gato()]:
    a.hacerSonido()


# =========================
# INTERFAZ VOLADOR
# =========================

class Volador(ABC):
    @abstractmethod
    def volar(self):
        pass


class Pajaro(Volador):
    def volar(self):
        print("🐦 Volando con alas")


class Avion(Volador):
    def volar(self):
        print("✈️ Volando con motores")


print("\n--- VOLADORES ---")
for v in [Pajaro(), Avion()]:
    v.volar()