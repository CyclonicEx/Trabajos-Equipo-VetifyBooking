import os
from fundicion import Vehiculo, Pilas, pilas
def limpiar_pantalla():
    os.system("cls")
vehiculo = Vehiculo
vehiculo.agregar_vehiculo("compactos",  "C001", "Sedán rojo",   "Motor 1.6, 2015")
vehiculo.agregar_vehiculo("compactos",  "C002", "Hatchback gris", "Motor 1.4, 2012")
vehiculo.agregar_vehiculo("camionetas", "T001", "Pickup negra", "Doble cabina, 2010")
vehiculo.agregar_vehiculo("autobuses",  "B001", "Bus escolar",  "45 pasajeros, 2008")

def menu():
    categorias = list(pilas.keys())

    while True:
        limpiar_pantalla()
        print("\n--- MENÚ ---")
        print("1. Agregar vehiculo")
        print("2. Fundir vehículo")
        print("3. Ver categorias")
        print("2. Ver reporte del día")
        print("6. Salir")
        opc = int(input("Opción: "))

        match opc:
            case 1:
                print("\nCategorías disponibles:")
                for i, cat in enumerate(categorias, 1):
                    print(f"  {i}. {cat} ({len(pilas[cat])} vehículos)\n")
                    opc1 = int(input("Seleccione una opcion"))

                categoria = input("")
                codigo = input("")
                nombre = input("")
                descripcion = input("")
                vehiculo.agregar_vehiculo(categoria, nombre, codigo, descripcion)

            case 2:
                print("\nCategorías disponibles:")
                for i, cat in enumerate(categorias, 1):
                    print(f"  {i}. {cat} ({len(pilas[cat])} vehículos)")

                eleccion = input("Elige número de categoría: ")
                if eleccion.isdigit() and 1 <= int(eleccion) <= 5:
                    categoria = categorias[int(eleccion) - 1]
                    vehiculo.fundir_vehiculo(categoria)
                else:
                    print("  Opción inválida.")

            case 3:
                vehiculo.mostrar_categorias()

            case 4:
                pass

            case 5:
                pass

            case 6:
                break

            case _:
                print("Opocion no disponible")

menu()

