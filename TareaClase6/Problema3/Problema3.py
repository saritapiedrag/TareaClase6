###### Sistema de Navegación para Vehículo Autónomo

# Función para leer datos de sensores
# Retorna la distancia al obstáculo y el nivel de tráfico
def leer_sensores():
    print("--- Lectura de sensores ")
    # Solicita al usuario que ingrese la distancia al obstáculo y el nivel de tráfico
    distancia = float(input("Ingrese la distancia al obstáculo (en metros): "))
    trafico = input("Ingrese el nivel de tráfico (bajo / medio / alto): ")
    
    return distancia, trafico


# Función para detectar y evitar obstáculos
# Analiza la distancia y decide si debe evitar el obstáculo
def detectar_obstaculo(distancia):
    
    # Analiza la distancia al obstáculo y proporciona recomendaciones
    # Si el obstáculo está muy cerca, se recomienda cambiar de dirección
    if distancia < 5:
        print("ADVERTENCIA: Obstáculo muy cercano. Cambiando de dirección.")
        return True
    
    # Si el obstáculo está a una distancia moderada, se recomienda reducir la velocidad
    elif distancia < 10:
        print("ADVERTENCIA: Obstáculo detectado. Reduciendo velocidad.")
        return True
    
    # Si el obstáculo está a una distancia segura, se continúa con la ruta planificada
    else:
        print("Ruta libre. No hay obstáculos cercanos.")
        return False


# Procedimiento para calcular la ruta óptima
# Simula el cálculo de una ruta
def calcular_ruta():
    
    print("\nCalculando la ruta óptima...")
    print("Ruta seleccionada: N. Avenida principal → N. Calle secundaria → N. Destino")
    

# Procedimiento para ajustar la velocidad según el tráfico
def ajustar_velocidad(trafico):
    
    if trafico == "alto":
        velocidad = 30
    elif trafico == "medio":
        velocidad = 50
    else:
        velocidad = 70
    
    print("Velocidad recomendada:", velocidad, "km/h")


# ---------------------------
# Programa principal
# ---------------------------

print("Sistema de Navegación del Vehículo Autónomo")

# Leer sensores
distancia, trafico = leer_sensores()

# Calcular ruta
calcular_ruta()

# Detectar obstáculos
detectar_obstaculo(distancia)

# Ajustar velocidad
ajustar_velocidad(trafico)