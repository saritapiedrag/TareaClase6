# Sistema de Navegación para un Vehículo Autónomo

Este programa simula un sistema de optimización del proceso de producción en una fábrica mediante el uso de funciones y procedimientos. Revisando en secciones separadas el estado de producción y el estado de la máquina.

1. Primero el sistema pregunta sobre el estado de la maquina, es decir el estado y las horas.
2. Luego, preguntara sore el análisis de producción, en base a la demanda de mercado y el tiempo de producción.
3. En base a esos datos dará el resultado sobre el estado actual de la fábrica.

---------------------------------------------------------------------------

Funciones y Procedimientos implementados:
1 monitorear_maquinas()
Permite verificar el estado de las máquinas y registrar las horas de trabajo. Esta información es necesaria para detectar posibles fallas o necesidades de mantenimiento.
- En caso de que la máquina está en mantenimiento, las horas de trabajo será 0.


2 analizar_rendimiento()
Calcula la eficiencia de producción en función de la cantidad de productos fabricados y el tiempo utilizado.
- El sistema pedirá la cantidad de productos fabricados y el tiempo de producción en horas.
- Calcula la eficiencia: eficiencia = producidos / tiempo.


3 planificar_mantenimiento(estado, horas_trabajo)
Evalúa el estado de la máquina y determina si es necesario realizar mantenimiento preventivo o correctivo.
- Si se encuentra en falla y/o con horas altas (mayor a 100) en producción, el sistema alertará que necesita mantenimiento.
- Si se encuentra en mantenimiento, simplemente avisará que no se encuentra en producción.

ajustar_produccion(eficiencia)
Permite modificar la programación de producción dependiendo de la demanda del mercado, optimizando así el uso de recursos.
- Después del resultado de analizar_rendimiento(), se hará una comparación con ña demanda de mercado ingresada por el usuario.
- El sistema avisará si la producción buen o mala.


