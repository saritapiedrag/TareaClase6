# Sistema de Control de Temperatura en un Edificio Inteligente

Este programa simula el control de temperatura de un edificio inteligente utilizando modularidad mediante funciones y procedimientos.

1. Primero el sistema ingresa los datos obtenidos: hora actual, Número de personas y temperatura externa.
2. Luego sistema hace su calculo para saber la temperatura optima a la que debe estar el sitio.
3. Obtiene la información de la temperatura actual
4. Analiza la tempertura actual para ver si está al nivel de la temperatura optima
5. En caso de no estarlo, activara el calefactor y el aire acondicionado.
6. Esto obviamente da un consumo de energía, así que el sistema obtiene el resultado de consumo, avisando si fue alto o normal.


---------------------------------------------------------------------------

Funciones y Procedimientos implementados:

1 leer_datos_sensores()
Lee la temperatura actual de los sensores de una zona del edificio.

2 calcular_temperatura_optima()
Luego de que el sistema ingrese los datos de la hora, ocupacion y clima, comienza el calculo.
La temperatura 22 es considerada la confort en interiores, asi que se la usa para el calculo.
Calcula la temperatura ideal considerando:
- Hora del día
- Ocupación del área (Es decir el numero de personas)
- Clima externo

Esto permite optimizar el consumo energético ajustando la temperatura según las condiciones reales.

3 ajustar_sistema()
Procedimiento que envía señales al sistema de calefacción o refrigeración dependiendo de la diferencia entre la temperatura actual y la óptima (obtenida de la funcion calcular_temperatura_optima())

4 registrar_consumo()
Registra el consumo energético del sistema en kWh.

5 analizar_consumo()
Evalúa el consumo energético para determinar si es eficiente o elevado.
En este caso, debe estar menor de 50 para ser eficiente.

