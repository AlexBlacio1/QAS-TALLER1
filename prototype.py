import copy

class Prototype:
    def clonar(self, **atributos):
        return copy.deepcopy(self)
