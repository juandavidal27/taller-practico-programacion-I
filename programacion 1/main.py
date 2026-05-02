from abc import ABC, abstractmethod

# ✅ EXCEPCIÓN
class ExcesoVelocidadException(Exception):
    pass

# ✅ MOTOR (DEBE IR ANTES DEL MAIN)
class Motor:
    def __init__(self, potencia, tipo):
        self.potencia = potencia
        self.tipo = tipo

    def describirMotor(self):
        return f"Motor: {self.potencia} HP, Tipo: {self.tipo}"


# ✅ VEHICULO
class Vehiculo:
    def __init__(self, velocidad):
        self.velocidad = velocidad


# ✅ COCHE
class Coche(Vehiculo):
    def __init__(self, marca, modelo, año, velocidad, motor):
        super().__init__(velocidad)
        self.motor = motor


# ✅ MAIN (SIEMPRE AL FINAL)
def main():
    motor1 = Motor(150, "Gasolina")  # ✔ ahora sí funciona
    coche1 = Coche("Toyota", "Corolla", 2020, 120, motor1)
    print("Todo bien")


if __name__ == "__main__":
    main()