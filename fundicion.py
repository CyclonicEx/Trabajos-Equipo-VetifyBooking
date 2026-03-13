
pilas = {
    "compactos": [],
    "camionetas": [],
    "vagonetas": [],
    "camiones": [],
    "autobuses": []
}

registro_bajas = []

class Vehiculo:
    def __init__(self, codigo, nombre, descripcion):
        self.codigo = codigo
        self.nombre = nombre
        self.descripcion = descripcion

    def mostrar_categorias(self, categorias):
        print("\nCategorías disponibles:")
        for i, cat in enumerate(categorias, 1):
            print(f"  {i}. {cat} ({len(pilas[cat])} vehículos)")


    def agregar_vehiculo(categoria, codigo, nombre, descripcion):
        vehiculo = Vehiculo(codigo, nombre, descripcion)
        pilas[categoria].append(vehiculo)
        print(f"Vehiculo '{nombre}', '{codigo}', agregado a '{categoria}'.")

    def fundir_vehiculo(categoria):
        if len(pilas[categoria]) == 0:
            print(f"  La pila '{categoria}' está vacía.")
            return

        vehiculo = pilas[categoria].pop()
        registro_bajas.append({
            "categoria": categoria,
            "vehiculo": vehiculo
        })
        print(f"  FUNDIDO: '{vehiculo['nombre']}' (código: {vehiculo['codigo']}) dado de baja.")


class Pilas:
    def __init__(self,cantidad):
        self.cantidad = cantidad
        self





def mostrar_reporte():
    print("REPORTE DE BAJAS")
    if len(registro_bajas) == 0:
        print("  No se fundieron vehículos hoy.")
    else:
        for i, baja in enumerate(registro_bajas, 1):
            v = baja["vehiculo"]
            print(f"  {i}. [{baja['categoria']}] {v['nombre']}  Código: {v['codigo']}  {v['descripcion']}")