from abc import ABC, abstractmethod

# Clase abstracta vehiculo
class Vehiculo(ABC):
    def __init__(self, velocidad=0):
        self.velocidad = velocidad

    @abstractmethod
    def acelerar(self, incremento):
        pass

    @abstractmethod
    def frenar(self, decremento):
        pass



class Coche(Vehiculo):
    def acelerar(self, incremento):
        self.velocidad += incremento
        print(f"Coche acelera a {self.velocidad} km/h")

    def frenar(self, decremento):
        self.velocidad = max(0, self.velocidad - decremento)
        print(f"Coche frena a {self.velocidad} km/h")


class Bicicleta(Vehiculo):
    def acelerar(self, incremento):
        self.velocidad += incremento / 2  # Bicicleta acelera más lentamente
        print(f"Bicicleta acelera a {self.velocidad} km/h")

    def frenar(self, decremento):
        self.velocidad = max(0, self.velocidad - decremento / 2)
        print(f"Bicicleta frena a {self.velocidad} km/h")


class Camion(Vehiculo):
    def acelerar(self, incremento):
        self.velocidad += incremento * 0.8  # Camión acelera con más inercia
        print(f"Camión acelera a {self.velocidad} km/h")

    def frenar(self, decremento):
        self.velocidad = max(0, self.velocidad - decremento * 0.8)
        print(f"Camión frena a {self.velocidad} km/h")



def probar_vehiculo(vehiculo: Vehiculo):
    """
    Esta función no necesita saber qué tipo de vehículo recibe.
    Si todas las subclases cumplen el LSP, funcionará sin errores.
    """
    vehiculo.acelerar(20)
    vehiculo.frenar(10)
    print("---")


# Ejecución 
if __name__ == "__main__":
    vehiculos = [Coche(), Bicicleta(), Camion()]

    for v in vehiculos:
        probar_vehiculo(v)
