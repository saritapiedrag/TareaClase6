# Sistema de riego automatizado para agricultura

# Función para leer datos de sensores de humedad del suelo
def leer_humedad_suelo():
    
    print("\n--- Sensor de humedad del suelo ---")
    
    # Solicita al usuario que ingrese el porcentaje de humedad del suelo
    humedad = float(input("Ingrese el porcentaje de humedad del suelo (0-100): "))
    
    return humedad


# Función para consultar previsiones meteorológicas
def consultar_clima():
    
    print("\n--- Previsión meteorológica")

    # Solicita al usuario que ingrese si se espera lluvia o no (S/N)
    clima = input("¿Se espera lluvia? (s/ n): ").lower()
    
    return clima


# Procedimiento para calcular la cantidad óptima de riego
def calcular_riego(humedad, clima):
    
    print("\n--- Cálculo de riego ---")
    
    # Si se espera lluvia, no es necesario regar, independientemente de la humedad del suelo.
    if clima == "s":
        cantidad = 0
        print("Se espera lluvia. No es necesario regar.")
    
    # Si no se espera lluvia, la cantidad de riego se determina 
    # en función del nivel de humedad del suelo.
    else:
        if humedad < 30:
            cantidad = 20
        elif humedad < 60:
            cantidad = 10
        else:
            cantidad = 0
        
        print("Cantidad de riego recomendada:", cantidad, "litros")
    
    return cantidad


# Función para controlar las válvulas de riego
def controlar_valvulas(cantidad):
    
    print("\n--- Control de válvulas")

    # Solicita al usuario que ingrese el número de secciones del campo
    secciones = int(input("Ingrese el número de secciones del campo: "))
    
    # Controla las válvulas de riego para cada sección del campo en función de la cantidad recomendada
    for i in range(secciones):
        
        if cantidad > 0:
            print("Sección", i+1, ": válvula ABIERTA")
        else:
            print("Sección", i+1, ": válvula CERRADA")


# ---------------------------
# Programa principal


print("Sistema de Riego Automatizado")

humedad = leer_humedad_suelo()

clima = consultar_clima()

cantidad_riego = calcular_riego(humedad, clima)

controlar_valvulas(cantidad_riego)