from transports import Auto, Moto, Camion, Bicicleta, Autobus

class TransportFactory:
    @staticmethod
    def create_transport(tipo, **kwargs):
        if tipo == 1:
            return Auto(kwargs['color'], kwargs['capacidad'], kwargs['tipo_motor'])
        elif tipo == 2:
            return Moto(kwargs['color'], kwargs['capacidad'], kwargs['tipo_motor'])
        elif tipo == 3:
            return Camion(kwargs['color'], kwargs['capacidad'], kwargs['toneladas'])
        elif tipo == 4:
            return Bicicleta(kwargs['color'], kwargs['capacidad'], kwargs['tipo_bicicleta'])
        elif tipo == 5:
            return Autobus(kwargs['color'], kwargs['capacidad'], kwargs['asientos'])
        else:
            raise ValueError("Tipo de transporte inválido")
