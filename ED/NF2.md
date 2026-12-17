# Especificación de NF2. Pruebas, optimización y Git

## Alcance y fuentes

Redactar el RA3 en ocho archivos (resumen y 3.1 a 3.7) y el RA4 en ocho (resumen, 4.1 a 4.3, 4.4 y 4.4.1 a 4.4.3). Conservar los títulos del plan docente de MP0487. Usar el castellano técnico de NF1. Limitar el código a Java y JUnit. Usar Bash para Git en 4.3 y 4.4. Excluir ejercicios, soluciones y tarjetas.

- El plan docente fija los apartados 3.1 a 3.7 y 4.1 a 4.4.3.
- El material didáctico de NF2 cubre refactorización y control de versiones. La cápsula UF2-1 cubre caja blanca, caja negra y tipos de prueba.
- La especificación del módulo fija los criterios de las preguntas 5 a 7 y de la Actividad 2.
- El caso común «Seguir viendo» aporta los datos: Ana, Bruno, la serie Faro, episodios de 1200 s y la regla del 95 %.

Conflictos de fuentes y decisión:

- El enunciado de la Actividad 2 llama «caja blanca» al banco `Empresa.java`. La plantilla lo llama «caja negra». Decisión: clasificar por cómo se eligen los datos. Si se comparan salidas, es caja negra. Si se analizan rutas, es caja blanca. Explicar el criterio en 3.2.
- El enunciado pide una carpeta «código». La plantilla indica «Parte 1». Decisión: usar «código».
- El modelo de evaluación sitúa la pregunta 4 (IDE) en NF2. El plan docente la trata en RA2. Decisión: explicarla en RA2 y enlazarla desde la depuración de 3.6.
- El material de NF2 usa Visual Studio en 1.5. El curso usa Eclipse. Decisión: usar Eclipse y citar Visual Studio solo si se confirma.
- Las notas de cierre excluyen los comandos de Git del examen. La especificación del módulo exige Bash. Decisión: mostrar las órdenes como puente con las acciones del IDE.
- El plan docente llama «Optimización de software» al NF2. Los títulos de las carpetas son fijos. Conservarlos.
- La especificación del módulo pide Mermaid. El repositorio usa draw.io para las figuras y los gráficos: decisión del autor (17-12-2026).

## Caso y conocimientos previos

Ana pausa T1E2 en el ordenador a 480 s. Abre el móvil y el vídeo empieza en 00:00. El historial del servidor conserva 480 s. En RA3 se localiza el fallo. En RA4 se unifica el código de películas y episodios.

| Orden | Perfil | Episodio | Dispositivo | Posición |
|---:|---|---|---|---:|
| 1 | Ana | T1E1 | Ordenador | 1200 s · 20:00 |
| 2 | Ana | T1E2 | Ordenador | 480 s · 08:00 |
| 3 | Bruno | T1E2 | Televisor | 900 s · 15:00 |

Ana debe reanudar T1E2 en 08:00. Bruno debe reanudar T1E2 en 15:00. Un perfil nuevo no ve Faro en la fila.

Origen del defecto: `Inicial.java` llama a `historial.leer(dispositivo, episodio)`. Debe llamar a `historial.leer(perfil, episodio)`. `Historial` devuelve 0 si la pareja no existe. `Reproductor.java` contiene la corrección. `ReproductorTest.java` falla con `expected: <480> but was: <0>`. `PerfilesTest.java` comprueba los tres perfiles de la tabla.

Datos de NF1 que NF2 reutiliza:

- RA1. Las dos búsquedas Java sobre el historial y la comprobación de igualdad de salidas.
- RA2. La traza manual que fija los resultados esperados. La depuración del IDE (Eclipse y BlueJ) se explica en RA2. RA3 enlaza esa explicación.
- 2.6 y 2.7. La secuencia de compilación limpia y empaquetado. RA3 añade a esa secuencia la ejecución de pruebas.

NF2 entrega a NF3 la versión revisada: la regla del 95 % extraída en un método común y probada. RA5 reconstruye sus clases. Entregar `Perfil`, `Reproduccion`, `ContenidoReproducible`, `Episodio` y `Pelicula`.

Antes de redactar, generar el registro con `python3 tools/build.py ED --md-only`. Enlazar la primera mención de cada concepto previo a su definición, con la clave exacta de `build/ED.definitions.json`. Elegir en el registro las claves de RA1 y RA2 que se reutilizan.

## Contenido por tema

El resumen de RA3 recupera la consulta de Ana. Antes de compilar varias clases, mostrar una figura mínima con una clase abstracta, una interfaz, un enumerado y dos subclases. Leer visibilidad, firmas, miembros estáticos y la llamada al constructor superior. Aplazar el diseño de la figura al RA5. Dibujarla en draw.io (`figuras/clases-progreso.drawio`, forma de clase UML) y añadir un pie que la interprete.

- **3.1.** Definir plan de pruebas y banco de pruebas. Vincular cada requisito a un riesgo. Registrar responsable, entorno, estado inicial, entrada, pasos, resultado esperado, resultado observado y criterio de aceptación. Derivar el esperado de la regla antes de ejecutar. Usar la fila de Ana: 480 s esperados.
- **3.2.** Clasificar un mismo caso por nivel, objetivo y acceso al código. Distinguir unidad, integración, sistema y aceptación. Contrastar caja negra y caja blanca según cómo se eligen los datos. Situar pruebas funcionales, de carga, de seguridad y de regresión con un riesgo y un momento. Incluir la figura del modelo en V si el material la respalda.
- **3.3.** Definir caso de prueba y procedimiento. Reproducir el fallo que aparece al unir componentes: el cálculo de `Historial` es correcto y la integración falla. Aislar el cálculo. Comprobar el intercambio de datos. Recorrer el flujo completo del ordenador al móvil. Repetir el caso fallido y ejecutar la regresión. Justificar cada paso por la causa que descarta.
- **3.4.** Derivar clases de equivalencia válidas e inválidas con la duración de 1200 s. Elegir valores en 1139, 1140, 1141 y 1201 s. Calcular por separado el porcentaje de sentencias y de ramas. Mostrar una ruta ausente y una aserción débil con cobertura alta. Usar `Medidas.maximo` con `{-4, -2, -3}`: un máximo inicial de 0 devuelve 0 y la prueba falla con `expected: <-2> but was: <0>`. Relacionar el máximo inicial con la regla de 2.1: inicializar con el primer dato. Derivar las clases de la búsqueda binaria del catálogo: vacío, primera, última, intermedia y tres ausentes (menor, mayor, entre dos). Mostrar el defecto del límite `fin` que solo detectan los extremos.
- **3.5.** Definir prueba unitaria y aserción. Comparar la salida de un banco en `main` con `ReproductorTest`. Mostrar preparación, llamada, aserción y diagnóstico. Ejecutar la prueba con el fallo y con la corrección. Probar a Ana y a Bruno con `PerfilesTest`. En el desarrollo dirigido por pruebas (TDD) documentar el fallo inicial, el cambio mínimo y la refactorización. Añadir `javac` y la ejecución de JUnit a la secuencia de 2.6 y 2.7. Pendiente: verificar la versión de JUnit y el lanzador de `junit.jar`.
- **3.6.** Registrar archivo, línea original, causa, corrección y evidencia posterior por incidencia. Conservar la salida completa. Mostrar cuatro categorías del enunciado: conversión, símbolo, sintaxis y lógica. Compilar todo, corregir el primer error y recompilar para separar los derivados. Revisar cierre de comentarios, símbolos del enumerado, orden y tipos de argumentos, acceso heredado y literales decimales. Para un fallo lógico, colocar un punto de interrupción antes de `leer` en `Inicial.java`. Mostrar entrar, avanzar y salir de un método. Consultar pila y variables. Enlazar a RA2 para el uso del depurador. Seguir un contador compartido desde su inicio por todas las rutas de construcción. Verificar cada subtotal y el total. Usar los datos propios del caso. No reproducir la solución de `Empresa.java`.
- **3.7.** Comparar dummy, stub, fake, spy y mock por su función. Sustituir el servidor por un `Historial` en memoria. Usar un repositorio de progreso para distinguir verificar un valor de verificar una llamada. Repetir la integración con la dependencia real. Pendiente: confirmar con el material si el curso usa una biblioteca de dobles o clases escritas a mano.
- **4.1.** Definir refactorización y sus límites. Mostrar el código duplicado de película y episodio con una comparación del 95 % distinta. Corregir el defecto antes de extraer el método. Calcular con enteros de 64 bits: `posicion * 100 >= duracion * 95`. Probar los límites 1139, 1140 y 1141 s. Extraer un método en Eclipse: selección, menú, vista previa, referencias. Revisar parámetros, retorno y efectos laterales. Conservar la acción propia de cada tipo al terminar. Dar un ejemplo mínimo de renombrar, mover, insertar en línea y convertir variable local en campo. Pendiente: no hay fuente Java de películas y episodios en el caso. Escribirla y ejecutarla.
- **4.2.** Definir analizador de código. Mostrar un aviso con ubicación, regla y decisión razonada. Distinguir formato y nombres de cambios de diseño. Separar una sospecha de coste de una medición. Pendiente: elegir la herramienta (plugin de Eclipse u otra) con la web oficial.
- **4.3.** Contrastar el sistema centralizado con el distribuido. Distinguir Git de GitHub. Mostrar en Bash `git init`, `status`, `add`, `commit`, `log`, `diff`. Mostrar árbol de trabajo, área de preparación, historial local y remoto. Dibujar en draw.io (`figuras/historial-git.drawio`; commits como círculos en una línea por rama, etiquetados con el mensaje corto, fusiones como líneas que se unen) tres ramas desde la misma revisión: corrección del perfil, extracción del método y mejora «Mi lista».
- **4.4.** Relacionar cada acción del IDE con su orden de consola: clonar, estado, diferencias, preparar, confirmar, cambiar de rama, actualizar, publicar y fusionar. Usar Eclipse (EGit). Pendiente: confirmar que el curso usa EGit.
- **4.4.1.** Definir repositorio remoto. Mostrar `clone`, `remote`, `fetch`, `pull` y `push`. Revisar una solicitud de incorporación antes de fusionar las dos primeras ramas. Mantener «Mi lista» fuera de la versión estable. Simular dos cambios en la misma línea. Leer ambas intenciones, editar, retirar las marcas, probar y registrar la resolución. Mostrar `revert` de un cambio publicado.
- **4.4.2.** Comparar comentario de línea, de bloque y Javadoc sobre un método del caso. Situar `@author`, `@since` y `@version` en la clase. Relacionar `@param` y `@return` con la firma. Generar el HTML con `javadoc` y comprobar que explica el contrato y los límites. Mostrar un Javadoc sin cierre `*/` como causa de error de compilación.
- **4.4.3.** Definir integración continua. Mostrar cómo un cambio remoto activa la compilación limpia y las pruebas. Localizar el primer fallo en el registro. Repetir tras la corrección y decidir qué revisión se integra. Pendiente: elegir la herramienta (por ejemplo GitHub Actions) con la fuente del curso y la web oficial.

## Gráficos

Usar un gráfico solo cuando muestre datos que una tabla no deja ver. Dibujarlo en draw.io como gráfico de líneas, a partir de la tabla de datos que va junto al gráfico: ejes con marcas y títulos, una polilínea por serie con un marcador por valor, todas las series en el mismo panel, leyenda arriba. No usar barras. Poner etiquetas de valor solo donde no choquen. Usar un estilo sobrio, sin tintes. Comprobar cada punto contra la tabla. Añadir un pie que interprete el gráfico.

- **3.4.** Dibujar el segundo de inicio que ofrece el programa frente a la posición guardada de T1E2 (eje x: 1137 a 1143 s; eje y: segundo de inicio). La línea sube con la posición hasta 1139 y cae a 0 en 1140, porque se ofrece T2E1. El salto marca el límite que deben cubrir las clases de equivalencia. Añadir una segunda serie con el defecto de la comparación estricta: cae en 1141. Las dos series se separan solo en 1140.
- **4.4.3.** Si se ejecuta la integración continua, dibujar la duración y el número de pruebas superadas de cada ejecución como dos líneas. Usar solo valores del registro real. En otro caso, no añadir gráfico.
- No representar la cobertura de sentencias y de ramas con un gráfico. Dos porcentajes caben en una tabla.

## Evaluación

| Origen | Apartados | El lector debe poder producir |
|---|---|---|
| Pregunta 5 (3 puntos) | 3.1 a 3.5 | Distinguir un cálculo correcto de una integración fallida. Proponer datos y resultados por nivel. Justificar el orden y la regresión. |
| Pregunta 6 (2 puntos) | 4.1 y 4.2 | Identificar la extracción de método. Explicar el beneficio, el riesgo de cambiar una condición y la revisión de todas las llamadas. |
| Pregunta 7 (3 puntos) | 4.3 a 4.4.3 | Seguir tres tareas simultáneas. Registrar, publicar y revisar. Resolver un conflicto. Aislar el trabajo pendiente. |
| Actividad 2 | 3.3 a 3.6 | Compilar, corregir, probar y documentar seis incidencias. Entregar un ZIP con el informe y la carpeta «código». |

Criterios de la Actividad 2 que los apartados deben cubrir:

- Contrastar la previsión del enunciado (una conversión, una referencia, una sintaxis y tres lógicas) con cada diagnóstico. Registrar cada discrepancia sin cambiar la categoría.
- Comprobar la firma por posición y tipo. Java no admite argumentos con nombre.
- Comprobar el acceso a miembros heredados contra el diagrama del enunciado.
- Exigir que dos objetos de cada subtipo contribuyan al total de cuatro. Revisar el valor inicial y los incrementos.
- Probar la compilación desde una extracción limpia del ZIP.

## Criterios de entrega

- Definir cada término nuevo una vez con ancla única y negrita. Enlazar la web oficial de cada herramienta en su primera mención.
- Presentar el problema antes de cada bloque. Mostrar el resultado debajo. Identificar el lenguaje de cada bloque (`java`, `bash`).
- Ejecutar solo el código nuevo o modificado. Distinguir salidas medidas de salidas ilustrativas. Cada paso conserva el estado que necesita el siguiente.
- Dibujar las figuras con draw.io: `figuras/<nombre>.drawio` exportado a SVG con `python3 tools/export_drawio.py`, insertado con `![](figuras/<nombre>.svg)`. Añadir un pie que interprete cada una. Comprobar que la figura de historial y la de clases se ven completas.
- Revisar la prosa con el catálogo local de Claudisms.
- Generar ED con `python3 tools/build.py ED`. Revisar índice, enlaces, cortes de página y anchura de tablas y bloques. Registrar cualquier comprobación pendiente.
