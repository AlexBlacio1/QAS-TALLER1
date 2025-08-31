class TransporteManager:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.transportes = []
        return cls._instance

    def agregar_transporte(self, transporte):
        self.transportes.append(transporte)

    def mostrar_transportes(self):
        if not self.transportes:
            print("No hay transportes registrados.")
        for i, t in enumerate(self.transportes, 1):
            print(f"{i}. {t.mostrar_info()}")
