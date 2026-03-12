# Sistema de Navegación para un Vehículo Autónomo
Este programa simula un sistema básico de navegación para un vehículo autónomo mediante el uso de funciones y procedimientos modulares.

1. El sistema le pregunta al sistema la distancia en metros y el nivel de tráfico
2. Dependiendo de los datos recibidos, el sistema da la dirección (una simulación al no tener datos reales).
3. Además, la dirección o velocidad pueden cambiar dependiendo de los datos ingresados.

---------------------------------------------------------------------------

Funciones y Procedimientos implementados:

1 leer_sensores()
Esta función simula la lectura de sensores de proximidad y cámaras. Solicita al usuario ingresar la distancia al obstáculo y el nivel de tráfico. Devuelve estos valores para que el sistema pueda analizarlos.

2 detectar_obstaculo(distancia)
Esta función analiza la distancia recibida de los sensores y determina si existe un obstáculo cercano. Dependiendo de la distancia, el sistema puede reducir la velocidad o cambiar de dirección.
- En caso de que el obstáculo esta a menos de 5m entonces avisará para cambiar la dirección.
- En caso de que el obstáculo esta a menos de 10m entonces avisará para reducir la velocidad.

3 calcular_ruta()
Este procedimiento simula el cálculo de la ruta óptima hacia el destino. En un sistema real, este proceso utilizaría algoritmos de navegación y mapas, posiblemente librerías en caso de ser una app como googlemaps.

4 ajustar_velocidad(trafico)
Este procedimiento ajusta la velocidad del vehículo según el nivel de tráfico detectado. Esto permite optimizar el tiempo de viaje y mantener la seguridad.
- Si el tráfico es alto. para que baje la velocidad a 30.
- Si el tráfico es medio. para que la velocidad esté a 50.
- Si el tráfico es bajo. para que suba la velocidad a 70.