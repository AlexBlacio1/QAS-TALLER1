from copy import deepcopy
from abc import ABC, abstractmethod

class Prototype(ABC):
    @abstractmethod
    def clone(self):
        pass

    @abstractmethod
    def mostrar_info(self):
        pass

class Transporte(Prototype):
    def __init__(self, color, capacidad):
        self.color = color
        self.capacidad = capacidad

    def clone(self):
        return deepcopy(self)

    def mostrar_info(self):
        return f"Transporte genérico - Color: {self.color}, Capacidad: {self.capacidad}"

class Auto(Transporte):
    def __init__(self, color, capacidad, tipo_motor):
        super().__init__(color, capacidad)
        self.tipo_motor = tipo_motor

    def mostrar_info(self):
        return f"Auto - Color: {self.color}, Capacidad: {self.capacidad}, Motor: {self.tipo_motor}"

class Moto(Transporte):
    def __init__(self, color, capacidad, tipo_motor):
        super().__init__(color, capacidad)
        self.tipo_motor = tipo_motor

    def mostrar_info(self):
        return f"Moto - Color: {self.color}, Capacidad: {self.capacidad}, Motor: {self.tipo_motor}"

class Camion(Transporte):
    def __init__(self, color, capacidad, toneladas):
        super().__init__(color, capacidad)
        self.toneladas = toneladas

    def mostrar_info(self):
        return f"Camion - Color: {self.color}, Capacidad: {self.capacidad}, Toneladas: {self.toneladas}"

class Bicicleta(Transporte):
    def __init__(self, color, capacidad, tipo_bicicleta):
        super().__init__(color, capacidad)
        self.tipo_bicicleta = tipo_bicicleta

    def mostrar_info(self):
        return f"Bicicleta - Color: {self.color}, Capacidad: {self.capacidad}, Tipo: {self.tipo_bicicleta}"

class Autobus(Transporte):
    def __init__(self, color, capacidad, asientos):
        super().__init__(color, capacidad)
        self.asientos = asientos

    def mostrar_info(self):
        return f"Autobus - Color: {self.color}, Capacidad: {self.capacidad}, Asientos: {self.asientos}"
