# Sistema de Control de Temperatura en un Edificio Inteligente
Este programa implementa un sistema básico de gestión de inventario para un almacén. Permite registrar entradas y salidas de productos, calcular el nivel óptimo de inventario y generar alertas cuando el inventario es demasiado bajo o demasiado alto.

1. El sistema pregunta la cantidad en almacen actualmente
2. Presenta un menu donde permite: registrar entrada, registrar salida, revision y calculo de inventario,
3. Si se selecciona revision, entonces el sistema debe:
  - Calcular el nivel optimo, preguntando el promedio vendido y en cuantos dias de recompone el almacen.
  - Despues de obtener el nivel optimo, el sistema calcula en que nivel esta el almacen, dando advetencias en caso de estar bajo.

4. Si selecciona entrada, entonces el sistema permite al usuario ingresar la cantidad entregada, revisando primero que no se pase el nivel del almacen
5. Si presiona salida, el sistema permite retirar productos, sin olvidar revisar la cantidad actual.


---------------------------------------------------------------------------

Funciones y Procedimientos implementados:

1 registrar_entrada(inventario, nivel_optimo)

Esta función permite registrar la entrada de nuevos productos al inventario.

Se añadió una validación para evitar que el inventario supere el nivel óptimo, lo cual ayuda a prevenir el exceso de stock.
PERO, si el nivel óptimo aún no ha sido calculado, el sistema permite registrar entradas normalmente.


2 registrar_salida(inventario)

Esta función registra la salida de productos del inventario.

Sin embargo, antes de realizar la operación, el sistema verifica si existe hay una cantidad adecuada.
Si la cantidad solicitada es mayor que el inventario actual, la operación se cancela.


3 calcular_nivel_optimo()
Esta función calcula el nivel óptimo de inventario utilizando dos datos importantes:
 - demanda diaria de productos
 - días que tarda el reabastecimiento (importante!!!)

El cálculo se realiza con la fórmula:
nivel_optimo = demanda_diaria × dias_reposicion

Esto permite estimar cuántos productos deberían mantenerse en el almacén para cubrir la demanda mientras llega nuevo stock.


4 alerta_reabastecimiento(inventario, nivel_optimo)
Luego de obetner el nivel_optimo de calcular_nivel_optimo, pasamos aquí.
Esta función analiza el estado actual del inventario y muestra alertas según la situación:
 - Si el inventario es menor al nivel óptimo, se recomienda reabastecer.
 - Si el inventario es mayor al nivel óptimo, se advierte sobre un posible exceso de stock.
 - Si el inventario coincide con el nivel óptimo, se considera un estado adecuado.
