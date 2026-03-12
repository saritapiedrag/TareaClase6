# Sistema de Navegación para un Vehículo Autónomo

Este programa simula un sistema de riego automatizado que optimiza el uso del agua en función de las condiciones del suelo, el clima y las necesidades del cultivo.
1. El sistema pregunta por la humedad actual de los terrenos del campo.
2. El sistema pregunta si hay una posible prevención de lluvias.
3. Dependiendo de la humedad del campo y si habrá lluvias, el sistema avisará si es necesario el riego o la cantidad de agua.
4. Además de avisar cuantas secciones iniciaron o no el riego. 

---------------------------------------------------------------------------

Funciones y Procedimientos implementados:

1 leer_humedad_suelo()
Obtiene el nivel de humedad del suelo mediante un valor ingresado por el usuario, simulando un sensor de humedad.
Le pedirá al usuario que ingrese  del 0 al 100.

2 consultar_clima()
Permite consultar la previsión meteorológica para determinar si se espera lluvia.
En este caso, preguntara con S o N.

3 controlar_valvulas(cantidad)
Controla las válvulas de riego en diferentes secciones del campo dependiendo de la cantidad de agua necesaria.
- En caso de que el riego sea necesario y no haya lluvias, el sistema de riego se prende y calculará la cantidad de agua dependiendo de la humedad actual del suelo.
- Sin embargo, si habrá lluvias, el sistema permanecerá apagado.

4 calcular_riego(humedad, clima)
Determina la cantidad óptima de riego según el nivel de humedad del suelo y las previsiones meteorológicas.
El usuario ingresa el número de secciones del terreno, y se abrirán o cerrarán las válvulas. 