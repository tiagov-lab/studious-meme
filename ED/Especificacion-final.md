# ED · Especificación para completar los apuntes del examen final

Corregir ocho explicaciones y añadir dos operaciones de Eclipse. Aplicar los cambios a los temas existentes. Mantener el ejemplo de la aplicación de vídeo.

La [lista de repaso](Revision-final.md) identifica las 34 competencias. Esta especificación desarrolla las diez pendientes. Las páginas corresponden al PDF de 70 páginas de la versión 0.0.252, commit `ed0516a`. P1 y P2 identifican preguntas del modelo. La clase de cierre también exige las diez competencias. La numeración de esta especificación es independiente de los temas de ED.

| Estado | Temas | Trabajo |
|---|---|---|
| Faltan dos operaciones | 4.1 | Insertar el cuerpo de un método y convertir una variable local en campo |
| Revisar una explicación | 4.1 | Distinguir las órdenes de traslado |
| Revisar tres explicaciones | 1.5 y 3.1 | Clasificar requisitos, resolver dudas entre roles y delimitar las pruebas |
| Revisar tres explicaciones | 1.1 a 1.3, 2.2 y 2.6 | Explicar los procesos, la distribución y el rendimiento |
| Revisar una explicación | 2.3 | Comparar el depurador con la traza manual |

## 1. Operaciones de Eclipse

**Ubicación** · 4.1, «Herramientas y límites», pp. 42–44. Conservar «Extraer un método en Eclipse». Usar los nombres del [menú Refactor de Eclipse](https://help.eclipse.org/latest/topic/org.eclipse.jdt.doc.user/reference/ref-menu-refactor.htm).

### 1.1. Insertar el cuerpo de un método con Inline

- [ ] Mostrar dos versiones de la misma operación. En la primera, un método privado de un solo uso calcula los segundos que quedan de un episodio. Recibe una posición ya validada. En la segunda, sustituir la llamada por la expresión del método con `Inline`.
- [ ] Indicar qué se selecciona y qué cambia en la vista previa. Si se elimina el método, comprobar que no quedan llamadas.
- [ ] Comparar el caso con `alcanza95`. Insertar su cuerpo en las dos subclases volvería a duplicar la regla que se acaba de reunir.

**Aceptación.** Las dos versiones devuelven 720 s para una posición de 480 s en un episodio de 1200 s. Devuelven 0 s en la última posición. El lector puede justificar por qué conserva el método compartido.

### 1.2. Convertir una variable local en campo con Convert Local Variable to Field

- [ ] Preparar un ejemplo independiente del anterior. Usar una clase que calcule la duración total de una lista de reproducción. Empezar con un acumulador local en segundos.
- [ ] Mostrar la declaración y la inicialización antes y después del cambio. Identificar qué valor pertenece a la llamada y qué valor conserva la instancia. Distinguir un campo privado de instancia de un parámetro.
- [ ] Comparar la inicialización al crear el objeto con la puesta a cero en cada llamada. Explicar por qué conviene mantener el acumulador local si ninguna otra operación necesita ese valor.
- [ ] Evitar añadir estado mutable a los registros Java de `ED/codigo/RA4/`. Guardar las variantes del ejemplo en archivos que se puedan compilar por separado.

Aplicar las dos llamadas al mismo objeto. La última columna identifica el defecto que se debe detectar.

| Llamada | Duraciones de entrada (s) | Total correcto (s) | Campo sin reiniciar (s) |
|---:|---|---:|---:|
| 1 | 1200 y 600 | 1800 | 1800 |
| 2 | 300 | 300 | 2100 |

**Aceptación.** Una prueba detecta el valor residual en la segunda llamada. La versión que se presenta como refactorización conserva los dos resultados originales. El lector distingue el cambio de alcance del cambio de duración del dato.

### 1.3. Distinguir Move de Pull Up

- [ ] Añadir `Rename` junto al atajo de Eclipse. Conservar el ejemplo que actualiza la declaración y sus usos.
- [ ] Mostrar con `Move` el traslado de un método a la clase que contiene los datos que utiliza. Identificar el receptor antes y después. Por ejemplo, trasladar el cálculo de segundos restantes desde un servicio al contenido que conoce su duración.
- [ ] Enlazar `Pull Up` con el traslado existente de `alcanza95` a `ContenidoReproducible`. Indicar qué subclases heredan la operación y cómo cambia el acceso a la duración.
- [ ] Conservar la revisión de referencias externas. Mostrar una llamada que Eclipse puede modificar y una referencia escrita como texto que requiere comprobación manual.

**Aceptación.** El lector elige la orden según el destino del método. La vista previa muestra el cambio de receptor cuando corresponde. Las pruebas existentes de episodio y película conservan sus resultados en el límite del 95 %.

## 2. Requisitos, colaboración y pruebas

### 2.1. Separar función y calidad

**Ubicación** · P1 y cierre. Tema 1.5, «De la petición al requisito», p. 12. Tema 3.1, «Del requisito al riesgo», p. 27.

- [ ] Clasificar como requisito funcional la elección del episodio al llegar al 95 % de su duración. En 3.1 cambiar el enlace de esa regla a `def-requisito-funcional`.
- [ ] Conservar `def-requisito-calidad` en 1.5. Usar un objetivo ilustrativo de rendimiento. Por ejemplo, cada consulta debe responder en un máximo de 2 s durante una prueba con 1000 consultas simultáneas. Medir desde el envío de la solicitud hasta la recepción de la respuesta en el cliente.
- [ ] En 3.1 distinguir el riesgo de ofrecer otro episodio del riesgo de responder tarde. Enlazar el segundo con la prueba de carga de 3.2. Conservar el almacenamiento en servidor como decisión de diseño.

**Aceptación.** Una respuesta correcta que tarda 3 s cumple la regla funcional e incumple el objetivo ilustrativo. Una respuesta rápida que ofrece el episodio equivocado incumple la regla funcional. El texto distingue el objetivo de una medición real.

### 2.2. Resolver una ambigüedad entre el analista y el programador

**Ubicación** · 1.5, «Cambio de un requisito y decisión técnica», p. 13. Usar la regla original antes de presentar la variante del 90 %.

- [ ] El programador detecta que «superar el 95 %» deja fuera la igualdad. Consulta qué debe ocurrir en el segundo 1140.
- [ ] El analista confirma la decisión con el cliente. Registra «al llegar al 95 %» en la especificación de requisitos del sistema.
- [ ] El programador aplica la condición inclusiva. El equipo comprueba el resultado a ambos lados del límite y en la igualdad.

**Aceptación.** Para T1E2 de 1200 s, la aplicación reanuda T1E2 en 1139 s. En 1140 s y 1141 s ofrece T2E1 desde el inicio. La explicación identifica el documento que cambia y quién valida la decisión.

### 2.3. Delimitar qué demuestran las pruebas y quién las ejecuta

**Ubicación** · 1.5, «Fases, rol y producto» y figura 6, pp. 12–13. Contrastar con 3.1–3.3, pp. 27–30.

- [ ] Sustituir la afirmación de que las pruebas demuestran la ausencia de errores. Una prueba compara el comportamiento observado con el esperado para los casos ejecutados.
- [ ] En la figura 6 sustituir «Personal de pruebas, distinto del programador» por «Equipo de desarrollo y personal de pruebas». Editar `figuras/fases-ciclo-vida.drawio` y exportar el SVG.
- [ ] Relacionar cada nivel con una decisión. El desarrollador comprueba la unidad durante la programación. El equipo comprueba el intercambio al integrar componentes. El personal de pruebas puede evaluar el sistema completo de forma independiente. El cliente decide la aceptación.
- [ ] Conservar la comprobación de la documentación por usuarios. Distinguir esta tarea de las pruebas de código.

**Aceptación.** La figura 6 concuerda con la figura 12. La explicación permite justificar por qué una prueba unitaria correcta puede coexistir con el fallo de integración de la página 29.

## 3. Ejecución y distribución

### 3.1. Distinguir programa, proceso e hilo

**Ubicación** · 1.1, «Del archivo al proceso» e «Hilos, concurrencia y paralelismo», p. 6.

- [ ] Definir el programa almacenado y la instancia que ejecuta el sistema operativo. Incluir el estado de ejecución y los recursos que el sistema asigna al proceso.
- [ ] Usar dos ejecuciones del mismo archivo para mostrar qué memoria tiene cada proceso. Dentro de uno de ellos, indicar qué datos comparten los hilos de descarga y reproducción. Cada hilo mantiene su propia pila y punto de ejecución.
- [ ] Distinguir el hilo que planifica el sistema del núcleo físico que ejecuta instrucciones. Conservar la figura 1 como ejemplo de alternancia y ejecución simultánea.

**Aceptación.** El lector explica cómo un archivo da lugar a dos procesos y cómo dos hilos de uno de ellos pueden avanzar incluso con un solo núcleo.

### 3.2. Corregir la compatibilidad de Java y del ejecutable nativo

**Ubicación** · P2 y cierre. Tema 1.2, «Qué se distribuye», pp. 7–8. Tema 2.2, comprobación del JDK, pp. 20–21. Tema 2.6, primer párrafo tras las definiciones, p. 24.

- [ ] En 1.2 distinguir el código objeto nativo que recibe el enlazador del bytecode que recibe la máquina virtual de Java (JVM). El binario nativo requiere una plataforma compatible y las bibliotecas necesarias.
- [ ] En 1.2 y 2.6 aplicar la misma regla a las clases sueltas y al JAR. La JVM debe admitir el formato de las clases. El entorno debe proporcionar las API y las dependencias utilizadas. El empaquetado no cambia la versión de las clases.
- [ ] En 2.2 conservar la consulta de versiones. Sustituir la exigencia de igualdad por la comprobación del destino de compilación. Usar [javac de Java 21](https://docs.oracle.com/en/java/javase/21/docs/specs/man/javac.html) con `--release 17` sobre `ED/codigo/RA1/Suma.java`. Presentar cada orden por separado.
- [ ] Distinguir la distribución habitual del lanzamiento de un archivo fuente. El [lanzador de Java 21](https://docs.oracle.com/en/java/javase/21/docs/specs/man/java.html) puede compilar ese archivo en memoria antes de ejecutarlo. Identificar el componente que falta si el destinatario solo puede ejecutar bytecode.

Comprobar el mismo programa con dos destinos de compilación. Usar directorios separados y una JVM 17 para ambas ejecuciones.

| Compilador | Destino | Resultado esperado en Java 17 |
|---|---|---|
| JDK 21 | Java 17 | Imprime 5 |
| JDK 21 | Java 21 | Rechazo por `UnsupportedClassVersionError` |

**Aceptación.** El texto explica los dos resultados sin cambiar el compilador. Si la JVM 17 no está disponible, identificar los resultados como previstos. No presentar una salida simulada como observada.

### 3.3. Relacionar abstracción y rendimiento

**Ubicación** · 1.3, «Niveles de abstracción», p. 8. Enlazar las mediciones de 1.6, pp. 13–15.

- [ ] Corregir el comentario de Java bajo la figura 3. En el recorrido mostrado, `javac` genera bytecode. La JVM puede interpretarlo o compilarlo a instrucciones nativas durante la ejecución.
- [ ] Usar la suma de la figura para comparar qué detalles del procesador debe controlar el programador y qué parte depende de la plataforma.
- [ ] Explicar qué habría que mantener constante para comparar tiempos. Usar la misma tarea y los mismos datos en condiciones de ejecución comparables. Los tiempos de 1.6 comparan dos implementaciones en Java.

**Aceptación.** El lector puede justificar una ventaja de portabilidad sin deducir qué programa será más rápido a partir del nivel del lenguaje.

## 4. Depuración paso a paso

### 4.1. Comparar el mismo instante en el depurador y en la traza

**Ubicación** · 2.3, «Ejecutar el proyecto en BlueJ y en Eclipse», pp. 21–23. Conservar la tabla de ocho vueltas y `ED/codigo/RA2/Sesiones.java`.

- [ ] Indicar que la parada en la suma ocurre antes de ejecutar la línea. El índice Java empieza en 0. La tabla manual empieza en 1 y registra el estado al terminar cada vuelta.
- [ ] Comparar los acumulados al inicio de la siguiente vuelta con la fila anterior. No comparar el dato de la nueva vuelta con el de la fila anterior.
- [ ] Para la última fila, detenerse en el cálculo de la media. El índice local del bucle ya queda fuera de alcance.

Los valores de control corresponden a las duraciones originales de la página 19.

| Parada | Índice Java | Fila terminada | Suma | Contador | Máximo |
|---|---:|---:|---:|---:|---:|
| Antes de la primera suma | 0 | Ninguna | 0 | 0 | 8 |
| Antes de la segunda suma | 1 | 1 | 8 | 1 | 8 |
| Antes de la última suma | 7 | 7 | 88 | 2 | 20 |
| Antes de calcular la media | Fuera de alcance | 8 | 96 | 3 | 20 |

**Aceptación.** Se pueden cotejar las ocho filas sin cambiar el código. La sexta duración de 10 minutos deja el contador en 2. La última duración lo eleva a 3.

## 5. Integración y entrega

- [ ] Corregir las instrucciones contradictorias en `ED/NF1.md` y `ED/RA1.md` sobre el 95 %. Revisar la regla de versiones en `ED/RA2.md`. Incorporar las operaciones de Eclipse en `ED/NF2.md` y retirar su carácter opcional en `ED/RA4.md`.
- [ ] Antes de añadir definiciones, generar el registro con `python3 tools/build.py ED --md-only`. Conservar los identificadores existentes. Comprobar los enlaces de 3.1.
- [ ] Guardar los ejemplos completos de refactorización bajo `ED/codigo/RA4/`. Ejecutar solo los bloques nuevos o modificados y sus comprobaciones. Registrar qué resultados se observaron.
- [ ] Exportar la figura 6 con `python3 tools/export_drawio.py`. Revisar el tamaño de las etiquetas y la unión de las flechas. Incluir el editable y su SVG en el mismo commit.
- [ ] Generar el módulo con `python3 tools/build.py ED`. Revisar los saltos y el ancho del código y las tablas. Comprobar los destinos de los enlaces en el PDF.
- [ ] Actualizar las diez entradas de la lista de repaso con evidencia y páginas de la nueva versión. Conservar la referencia de la revisión inicial. No marcar las casillas de progreso personal del estudiante.
- [ ] Contar todas las páginas desde la portada hasta el índice temático. La estimación es de 72 a 74 páginas. El máximo es de 80. Si se supera, eliminar primero las repeticiones entre temas.
- [ ] Mantener el alcance de RA5 y RA6. Aplazar los ejercicios con sus soluciones y las tarjetas de estudio.
