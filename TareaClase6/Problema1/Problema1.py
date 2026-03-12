# ---------------------------------------------
# Sistema de control de temperatura inteligente
# ---------------------------------------------

# Función para leer datos de sensores de temperatura
def leer_datos_sensores():
    
    #El sistema solicita al usuario que ingrese la temperatura actual de la zona
    temperatura = float(input("Ingrese la temperatura actual de la zona: "))
    return temperatura


# Función para calcular la temperatura óptima
def calcular_temperatura_optima(hora, ocupacion, clima_externo):

    # temperatura base
    temperatura_optima = 22  

    # Ajuste según la hora
    #Se calcula si la hora indica que es de noche
    if hora >= 18 or hora <= 6:
        temperatura_optima -= 1  # Por la noche se baja un poco

    # Ajuste según ocupación
    #Se calcula dependiendo de la cantidad de personas en la zona, 
    # si hay más de 5 personas
    if ocupacion > 5:
        temperatura_optima -= 1  # Si muchas personas generan calor, baja un poco

    # Ajuste según clima externo
    if clima_externo < 10:
        temperatura_optima += 2  # SI hace frío afuera, aumenta 2 grados
    elif clima_externo > 30:
        temperatura_optima -= 2  # SI hace mucho calor afuera, disminuye 2 grados

    #Se obtiene la temperatura óptima ajustada según las condiciones actuales
    return temperatura_optima


# Procedimiento para enviar señal al sistema de climatización
def ajustar_sistema(temperatura_actual, temperatura_optima):
    
    ##Compara la temperatura actual con la óptima
    ##y envía la acción correspondiente al sistema.
    
    #Si la temperatura actual es menor que la óptima, se activa la calefacción.
    #Si la temperatura actual es mayor que la óptima, se activa el aire acondicionado.
    if temperatura_actual < temperatura_optima:
        print("Activando calefacción...")
    elif temperatura_actual > temperatura_optima:
        print("Activando aire acondicionado...")
    else:
        print("Temperatura ideal. No se requiere ajuste.")


# Función para registrar consumo de energía
def registrar_consumo():

    ##Registra el consumo energético del sistema
    ##y devuelve el valor ingresado.

    consumo = float(input("Ingrese el consumo de energía (kWh): "))
    return consumo


# Función para analizar consumo energético
def analizar_consumo(consumo):

    ##Analiza el consumo de energía y muestra un mensaje
    ##dependiendo si es alto o eficiente.

    if consumo > 50:
        print("Consumo energético alto.")
    else:
        print("Consumo energético dentro de los límites eficientes.")




# -------------------------
# Programa principal

print("Sistema de Control de Temperatura del Edificio")

hora = int(input("Ingrese la hora actual (0-23): "))
ocupacion = int(input("Ingrese el número de personas en la zona: "))
clima_externo = float(input("Ingrese la temperatura externa: "))

# Leer sensores
temperatura_actual = leer_datos_sensores()

# Calcular temperatura ideal
temperatura_optima = calcular_temperatura_optima(hora, ocupacion, clima_externo)

print("Temperatura óptima:", temperatura_optima)

# Ajustar sistema
ajustar_sistema(temperatura_actual, temperatura_optima)

# Registrar consumo
consumo = registrar_consumo()

# Analizar consumo
analizar_consumo(consumo)