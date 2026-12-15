# Especificación de NF3. Programación en T-SQL

## Alcance y fuentes

Redactar el RA5 en los ocho archivos existentes. Conservar los títulos del plan docente de M0484. Usar el castellano técnico de RA1 y el formato de resultados de 3.3. Excluir ejercicios y tarjetas.

- El plan docente fija los apartados 5.1 a 5.8.
- El tema 1 de NF03 y la videoconferencia 1 fijan la sintaxis de SQL Server y el alcance de las rutinas.
- El tema 2 y la videoconferencia 2 fijan el tratamiento de los disparadores.
- El enunciado de la práctica de NF3 sirve para comprobar las operaciones. Usar datos propios de Tienda. Conservar los casos de error y los límites sin reproducir las soluciones.

## Caso y conocimientos previos

El resumen presenta el saldo de un pedido. Si Tienda ya está cargada en SQL Server desde 4.4, basta con seleccionarla. Para una base vacía, indicar el orden de los archivos de NF3. Mantener el enlace a 2.11 para consultar los datos. El lector debe poder ejecutar los ejemplos en orden en SQL Server Management Studio (SSMS).

| Pedido | Importe (€) | Pagos (€) | Saldo (€) |
|---:|---:|---:|---:|
| 101 | 40 | 25 + 15 | 0 |
| 102 | 60 | 60 | 0 |
| 103 | 20 | Sin filas | 20 |

Distinguir un pedido sin pagos de un número de pedido inexistente. Evitar que la combinación de líneas con pagos duplique los importes. Conservar las cinco tablas originales.

Antes de redactar, generar el registro con `python3 tools/build.py BD --md-only`. En cada tema enlazar la primera mención de cada concepto previo a su definición. Usar la ruta relativa al archivo y la clave exacta de `build/BD.definitions.json`. Comprobar el contexto en la línea registrada. Aplicar el mismo criterio entre temas del RA5. No enlazar identificadores de los ejemplos.

| Origen | Anclas que se deben reutilizar cuando corresponda | Qué se da por aprendido |
|---|---|---|
| 1.2 y 1.3 | `def-clave-primaria`, `def-clave-foranea`, `def-transaccion`, `def-integridad-referencial` | Identificación de filas y cambios que se confirman juntos |
| 6.4 y 2.5 | `def-restriccion-semantica`, `def-restriccion` | Reglas de negocio y comprobaciones del gestor |
| 2.3 y 2.7 | `def-tipo-de-datos`, `def-null` | Tipos y ausencia de valor |
| 3.1 a 3.4 | `def-consulta`, `def-ordenacion`, `def-funcion-resumen`, `def-agrupacion` | Selección y cálculo por grupo |
| 3.5 a 3.7 | `def-join`, `def-join-externo`, `def-subconsulta`, `def-coalesce` | Combinación de filas y sustitución de valores nulos |
| 4.1 a 4.5 | `def-dml`, `def-concurrencia`, `def-bloqueo` | Modificación de datos y uso de sesiones |

No repetir el diseño de NF1 ni los manuales de consulta de NF2. En 4.4 ya se explica la anulación de una transacción. En 5.7 explicar cómo decidir si queda una transacción abierta tras el error.

## Contenido por tema

- **5.1.** Definir Transact-SQL y lote. Distinguir las órdenes de SSMS de las instrucciones del servidor. Mostrar GO y separar los mensajes de PRINT de las filas de SELECT.
- **5.2.** Declarar una variable local. Asignar un valor con SET y con SELECT. Mostrar qué pasa si la búsqueda no devuelve filas o devuelve varias. Explicar el alcance del lote. Leer @@ROWCOUNT inmediatamente. Distinguir las funciones de sistema con doble arroba de las variables locales.
- **5.3.** Aplicar funciones integradas a texto y fechas. Mostrar la sintaxis de DATEDIFF en SQL Server con los tres días de retraso del 101. Calcular un porcentaje con decimales. Controlar el divisor cero y mostrar dos decimales. Reservar la creación de funciones para 5.5.
- **5.4.** Separar IF y ELSE de la expresión CASE. Mostrar bloques, tramos y límites. Cubrir la selección con TOP y desempate explícito. Calcular la siguiente posición con MAX y un valor inicial. Explicar la condición de salida de WHILE.
- **5.5.** Comparar una función definida por el usuario con un procedimiento almacenado. Crear y llamar a ambos. Mostrar una función escalar de saldo, las dos formas de función de tabla y CROSS APPLY. Distinguir parámetros de entrada, valor predeterminado, OUTPUT, RETURN y filas de salida. Validar existencia y formato antes de escribir. Cubrir duplicados, campos vacíos, intervalos y parámetros omitidos o nulos. Mostrar una consulta por grupo y un mensaje calculado.
- **5.6.** Distinguir el evento del disparador. Comparar AFTER e INSTEAD OF. Identificar las filas de inserted y deleted para cada operación. Detectar cambios de estado por clave. Incluir el paso de nulo a valor y el cruce de un límite. Mostrar una actualización acumulada y explicar cómo puede activar otro disparador. Comprobar varias filas y una actualización sin cambio de estado. Aplicar las reglas de selección y sustitución de 5.4 a una asignación con alternativa.
- **5.7.** Provocar un error controlado. Mostrar TRY y CATCH. Interpretar el número y el mensaje. Comprobar el estado de la transacción antes de deshacer cambios. Explicar THROW y verificar las filas tras el error.
- **5.8.** Definir cursor. Recorrer pedidos en orden con apertura, primera lectura, comprobación de @@FETCH_STATUS, avance, cierre y liberación. Comparar el recorrido con una consulta que devuelva los mismos saldos. Indicar cuándo hace falta una acción por fila.

## Criterios de entrega

- Definir cada término nuevo una vez con ancla única y negrita. Seleccionar entradas de consulta independiente en `tools/BD.index.json`.
- Presentar el problema antes de cada bloque SQL. Mostrar el resultado debajo. Alinear las cantidades a la derecha. Explicar las líneas auxiliares dentro del bloque.
- Separar los lotes de creación. Indicar las dependencias entre ejemplos. Revertir los cambios de prueba. Verificar los tres saldos al final.
- Revisar la prosa con el catálogo local de Claudisms. Comprobar los casos de la práctica contra los ejemplos. Ejecutar solo el código nuevo o modificado en una base de pruebas.
- Generar BD con `python3 tools/build.py BD`. Revisar índice, enlaces, cortes de página y anchura de tablas y bloques. Registrar cualquier comprobación pendiente.
