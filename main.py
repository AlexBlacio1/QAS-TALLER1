from factory import TransportFactory
from singleton import TransporteManager

def menu_principal():
    print("\n************* Menú Principal **************")
    print("1. Crear Transporte")
    print("2. Clonar Transporte")
    print("3. Mostrar Transportes")
    print("4. Salir")
    print("\n*******************************************")

def menu_crear_transporte():
    print("\n**************Crear Transporte*************")
    print("1. Auto")
    print("2. Moto")
    print("3. Camión")
    print("4. Bicicleta")
    print("5. Autobús")
    print("\n*******************************************")

def main():
    manager = TransporteManager()
    while True:
        menu_principal()
        opcion = int(input("Seleccione una opción: "))

        if opcion == 1:
            menu_crear_transporte()
            tipo = int(input("Seleccione el tipo de transporte: "))
            color = input("Color: ")
            capacidad = input("Capacidad: ")

            if tipo in [1, 2]: 
                tipo_motor = input("Tipo de motor: ")
                transporte = TransportFactory.create_transport(tipo, color=color, capacidad=capacidad, tipo_motor=tipo_motor)
            elif tipo == 3:
                toneladas = input("Toneladas: ")
                transporte = TransportFactory.create_transport(tipo, color=color, capacidad=capacidad, toneladas=toneladas)
            elif tipo == 4:
                tipo_bicicleta = input("Tipo de bicicleta: ")
                transporte = TransportFactory.create_transport(tipo, color=color, capacidad=capacidad, tipo_bicicleta=tipo_bicicleta)
            elif tipo == 5: 
                asientos = input("Cantidad de asientos: ")
                transporte = TransportFactory.create_transport(tipo, color=color, capacidad=capacidad, asientos=asientos)
            else:
                print("Opción inválida.")
                continue

            manager.agregar_transporte(transporte)
            print("Transporte creado exitosamente.")

        elif opcion == 2:
            manager.mostrar_transportes()
            idx = int(input("Seleccione el número del transporte a clonar: ")) - 1
            if 0 <= idx < len(manager.transportes):
                clon = manager.transportes[idx].clone()
                manager.agregar_transporte(clon)
                print("Transporte clonado exitosamente.")
            else:
                print("Número inválido.")

        elif opcion == 3:
            manager.mostrar_transportes()

        elif opcion == 4:
            print("Saliendo del programa...")
            break

        else:
            print("Opción inválida.")

if __name__ == "__main__":
    main()
