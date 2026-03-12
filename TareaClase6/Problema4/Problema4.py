# Sistema de optimización de producción en una fábrica

# Función para monitorear el estado de las máquinas
def monitorear_maquinas():
    
    print("\n--- Monitoreo de máquinas")
    
    # Solicita al usuario que ingrese el estado de la máquina y las horas de trabajo
    # El usuario debe presionar 1 para operativa, 2 para falla, o 3 para mantenimiento
    opcion_estado = int(input("Estado de la máquina (1. operativa / 2. falla / 3. mantenimiento): "))
    
    # Dependiendo de la opción seleccionada, se asigna el estado y se solicitan las horas de trabajo
    # Si la máquina está operativa o en falla, se solicitan las horas de trabajo. 
    if opcion_estado == 1:
        estado = "operativa"
        horas_trabajo = int(input("Horas de trabajo de la máquina: "))
        
    elif opcion_estado == 2:
        estado = "falla"
        horas_trabajo = int(input("Horas de trabajo antes de la falla: "))
    
    # Si la máquina está en mantenimiento, se asignan 0 horas de trabajo porque no está operativa
    else:
        estado = "mantenimiento"
        horas_trabajo = 0  # valor preestablecido porque no está trabajando
        print("La máquina está en mantenimiento, horas de trabajo establecidas en 0.")
    
    return estado, horas_trabajo


# Procedimiento para planificar mantenimiento preventivo
def planificar_mantenimiento(estado, horas_trabajo):
    
    print("\n--- Planificación de mantenimiento")
    
    # Si la máquina está en falla, se recomienda mantenimiento inmediato. 
    if estado == "falla":
        print("La máquina necesita mantenimiento inmediato.")
    
    # Si está en mantenimiento, se informa al usuario.
    if estado == "mantenimiento":
        print("La máquina está en mantenimiento programado.")

    # Si la máquina está operativa pero ha trabajado más de 100 horas, 
    # se recomienda mantenimiento preventivo.
    elif horas_trabajo > 100:
        print("Se recomienda mantenimiento preventivo.")
    
    else:
        print("La máquina está funcionando correctamente.")


# Función para analizar el rendimiento de la producción
def analizar_rendimiento():
    
    print("\n--- Análisis de producción")
    
    # Solicita al usuario que ingrese la cantidad de productos fabricados y el tiempo de producción
    producidos = int(input("Ingrese la cantidad de productos fabricados: "))
    tiempo = int(input("Ingrese el tiempo de producción (horas): "))
    
    # Calcula la eficiencia como productos por hora
    eficiencia = producidos / tiempo

    # Muestra la eficiencia calculada al usuario
    print("Eficiencia de producción:", eficiencia, "productos por hora")
    
    return eficiencia


# Procedimiento para ajustar la programación según demanda
def ajustar_produccion(eficiencia):
    
    print("\n--- Ajuste de programación ---")
    # Solicita al usuario que ingrese la demanda del mercado
    demanda = int(input("Ingrese la demanda del mercado: "))
    
    # Compara la demanda con la eficiencia multiplicada por un factor 
    # para determinar si se debe aumentar, reducir o mantener la producción

    # Si la demanda es significativamente mayor que la capacidad de producción actual, 
    # se recomienda aumentar la producción.
    if demanda > eficiencia * 10:
        print("Se debe aumentar la producción. INMEDIATAMENTE!")
    
    # Si la demanda es moderadamente mayor que la capacidad de producción, 
    # se recomienda reducir un aumento.
    elif demanda < eficiencia * 5:
        print("Se recomienda reducir la producción. CONSIDERELO.")
    
    # Si la demanda está dentro de un rango razonable en comparación con la capacidad de producción,
    # se informa al usuario que la producción actual es adecuada.
    else:
        print("La producción actual es adecuada. VAMOS BIEN!")


# ---------------------------
# Programa principal


print("Sistema de Optimización de Producción")

estado, horas = monitorear_maquinas()

eficiencia = analizar_rendimiento()

print("\nResultados del análisis:")
planificar_mantenimiento(estado, horas)
ajustar_produccion(eficiencia)