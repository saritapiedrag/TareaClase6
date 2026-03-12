
###### Sistema de Gestión de Inventario


# Función para registrar entrada de productos
def registrar_entrada(inventario, nivel_optimo):

    cantidad = int(input("Ingrese la cantidad de productos que ingresan: "))

    # Si aún no se ha calculado el nivel óptimo, permitir la entrada
    if nivel_optimo == 0:
        inventario = inventario + cantidad
        print("Entrada registrada (nivel óptimo aún no definido).")

    # Si ya existe un nivel óptimo, validar que no se supere
    elif inventario + cantidad > nivel_optimo:
        print("No se puede registrar la entrada.")
        print("La cantidad supera el nivel óptimo de inventario.")

    else:
        inventario = inventario + cantidad
        print("Entrada registrada.")

    return inventario


# Función para registrar salida de productos
def registrar_salida(inventario):
    cantidad = int(input("Ingrese la cantidad de productos que salen: "))

    # Verificamos si hay suficiente inventario para registrar la salida
    # Si la cantidad solicitada para salida es mayor que el inventario actual, no se registra la salida.
    if cantidad > inventario:
        print("No hay suficiente inventario.")
        
    # Si no, se registra la salida
    else:
        inventario = inventario - cantidad
        print("Salida registrada.")

    return inventario


# Procedimiento para calcular nivel óptimo de inventario
def calcular_nivel_optimo():
    demanda_diaria = int(input("Ingrese la demanda diaria promedio: "))
    dias_reposicion = int(input("Ingrese los días que tarda el reabastecimiento: "))

    nivel_optimo = demanda_diaria * dias_reposicion

    print("Nivel óptimo de inventario:", nivel_optimo)
    return nivel_optimo


# Función para generar alerta de reabastecimiento
def alerta_reabastecimiento(inventario, nivel_optimo):

    if inventario < nivel_optimo:
        print("ALERTA: Inventario bajo, se necesita reabastecer.")
    elif inventario > nivel_optimo:
        print("ALERTA: Inventario alto, considerar reducir el stock.")
    else:
        print("El inventario está en un nivel adecuado.")


# -------------------------
# Programa principal

inventario = int(input("Ingrese la cantidad inicial de productos: "))
nivel_optimo = 0

while True:

    print("\n--- MENÚ DE INVENTARIO ---")
    print("1. Registrar entrada de productos")
    print("2. Registrar salida de productos")
    print("3. Revisión de inventario")
    print("4. Salir")

    opcion = int(input("Seleccione una opción: "))

    if opcion == 1:
        inventario = registrar_entrada(inventario, nivel_optimo)

    elif opcion == 2:
        inventario = registrar_salida(inventario)

    elif opcion == 3:
        nivel_optimo = calcular_nivel_optimo()
        alerta_reabastecimiento(inventario, nivel_optimo)

    elif opcion == 4:
        print("Saliendo del sistema...")
        break

    else:
        print("Opción no válida.")

    print("Inventario actual:", inventario)