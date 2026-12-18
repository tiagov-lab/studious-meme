# Especificación de NF2. Pruebas, optimización y Git

En esta especificación, «Ampliación» indica que el material del curso no trata el tema. Los apuntes no muestran esa marca, no citan el curso y no usan personajes: los perfiles son `P1` y `P2` (AGENTS.md).

## Alcance y fuentes

Redactar el RA3 en ocho archivos (resumen y 3.1 a 3.7) y el RA4 en ocho (resumen, 4.1 a 4.3, 4.4 y 4.4.1 a 4.4.3). Conservar los títulos del plan docente de MP0487. Usar el castellano técnico de NF1. Limitar el código a Java y JUnit. Usar Bash para Git en 4.3 y 4.4. Excluir ejercicios, soluciones y tarjetas.

- El plan docente fija los apartados 3.1 a 3.7 y 4.1 a 4.4.3.
- El material didáctico de NF2 cubre refactorización (pp.5 a 17) y control de versiones (pp.18 a 19: Subversion, AnkhSVN, Team Foundation Server). El PDF de NF2 no tiene capítulo de pruebas.
- Fuentes del RA3: la cápsula UF2_1 (caja blanca, caja negra y tipos de prueba), la Actividad 2 (RA3) y la lista de temas del plan. Cobertura, clases de equivalencia, valores límite, dobles, JUnit, Git, analizador e integración continua son Ampliación: no está en el material del curso.
- Títulos del plan: NF «Optimización de software»; bloque 3 «Diseño y realización de pruebas»; bloque 4 «Optimización y documentación»; 4.4 «Repositorio. Herramientas de control de versiones. Uso integrado en el entorno de desarrollo»; 4.4.2 «Documentación. Uso de comentarios. Alternativas.» (Plan p.9).
- La especificación del módulo fija los criterios de las preguntas 5 a 7 y de la Actividad 2.
- El caso común «Seguir viendo» aporta los datos: P1, P2, la serie, episodios de 1200 s y la regla del 95 %.

Conflictos de fuentes y decisión:

- El enunciado de la Actividad 2 llama «caja blanca» al banco `Empresa.java`. La plantilla lo llama «caja negra». Decisión: clasificar por el acceso al código (UF2_1): caja blanca = se tiene acceso a la lógica (p.5); caja negra = no se tiene acceso al código fuente y se miran los flujos de entrada y salida (p.6). Consecuencia: si se comparan salidas, es caja negra; si se analizan rutas, es caja blanca. Explicar el criterio en 3.2 y anotar la inconsistencia (enunciado p.4, plantilla p.2).
- El enunciado pide una carpeta «código». La plantilla indica «Parte 1». Decisión: usar «código».
- El modelo de evaluación sitúa la pregunta 4 (IDE) en NF2. El plan docente la trata en RA2. Decisión: explicarla en RA2 y enlazarla desde la depuración de 3.6.
- El material de NF2 usa Visual Studio en 1.5. El curso usa Eclipse. Decisión: usar Eclipse. Citar Visual Studio solo para las refactorizaciones del IDE (NF2 PDF pp.16 y 17).
- Las notas de cierre excluyen los comandos de Git del examen. La especificación del módulo exige Bash. Decisión: mostrar las órdenes como puente con las acciones del IDE.
- El plan docente llama «Optimización de software» al NF2. Los títulos de las carpetas son fijos. Conservarlos.
- La especificación del módulo pide Mermaid. El repositorio usa draw.io para las figuras y los gráficos: decisión del autor (17-12-2026).

## Caso y conocimientos previos

P1 pausa T1E2 en el ordenador a 480 s. Abre el móvil y el vídeo empieza en 00:00. El historial del servidor conserva 480 s. En RA3 se localiza el fallo. En RA4 se unifica el código de películas y episodios.

| Orden | Perfil | Episodio | Dispositivo | Posición |
|---:|---|---|---|---:|
| 1 | P1 | T1E1 | Ordenador | 1200 s · 20:00 |
| 2 | P1 | T1E2 | Ordenador | 480 s · 08:00 |
| 3 | P2 | T1E2 | Televisor | 900 s · 15:00 |

P1 debe reanudar T1E2 en 08:00. P2 debe reanudar T1E2 en 15:00. Un perfil nuevo no ve la serie en la fila.

Origen del defecto: `Inicial.java` llama a `historial.leer(dispositivo, episodio)`. Debe llamar a `historial.leer(perfil, episodio)`. `Historial` devuelve 0 si la pareja no existe. `Reproductor.java` contiene la corrección. `ReproductorTest.java` falla con `expected: <480> but was: <0>`. `PerfilesTest.java` comprueba los tres perfiles de la tabla.

Datos de NF1 que NF2 reutiliza:

- RA1. Las dos búsquedas Java sobre el historial y la comprobación de igualdad de salidas.
- RA2. La traza manual que fija los resultados esperados. La depuración del IDE (Eclipse y BlueJ) se explica en RA2. RA3 enlaza esa explicación.
- 2.6 y 2.7. La secuencia de compilación limpia y empaquetado. RA3 añade a esa secuencia la ejecución de pruebas.

NF2 entrega a NF3 la versión revisada: la regla del 95 % extraída en un método común y probada. RA5 reconstruye sus clases. Entregar `Perfil`, `Reproduccion`, `ContenidoReproducible`, `Episodio` y `Pelicula`.

Antes de redactar, generar el registro con `python3 tools/build.py ED --md-only`. Enlazar la primera mención de cada concepto previo a su definición, con la clave exacta de `build/ED.definitions.json`. Elegir en el registro las claves de RA1 y RA2 que se reutilizan.

## Contenido por tema

El resumen de RA3 recupera la consulta de P1. Antes de compilar varias clases, mostrar una figura mínima con una clase abstracta, una interfaz, un enumerado y dos subclases. Leer visibilidad, firmas, miembros estáticos y la llamada al constructor superior. Aplazar el diseño de la figura al RA5. Dibujarla en draw.io (`figuras/clases-progreso.drawio`, forma de clase UML) y añadir un pie que la interprete.

- **3.1.** Definir plan de pruebas y banco de pruebas. Vincular cada requisito a un riesgo. Registrar responsable, entorno, estado inicial, entrada, pasos, resultado esperado, resultado observado y criterio de aceptación. Derivar el esperado de la regla antes de ejecutar. Usar la fila de P1: 480 s esperados.
- **3.2.** Clasificar un mismo caso por nivel, objetivo y acceso al código. Seguir el orden de UF2_1: unitarias, funcionales, integración, carga, aceptación (alfa y beta), sistema y regresión. Definir caja negra y caja blanca por el acceso al código y dejar «rutas frente a salidas» como consecuencia. La seguridad es una prueba de sistema, no un tipo aparte (p.12). Incluir la figura del modelo en V (UF2_1 p.4, UF1_6 p.6).
- **3.3.** Definir caso de prueba y procedimiento. Reproducir el fallo que aparece al unir componentes: el cálculo de `Historial` es correcto y la integración falla. Aislar el cálculo. Comprobar el intercambio de datos. Recorrer el flujo completo del ordenador al móvil. Repetir el caso fallido y ejecutar la regresión. Justificar cada paso por la causa que descarta.
- **3.4.** Derivar clases de equivalencia válidas e inválidas con la duración de 1200 s. Elegir valores en 1139, 1140, 1141 y 1201 s. Calcular por separado el porcentaje de sentencias y de ramas. Mostrar una ruta ausente y una aserción débil con cobertura alta. Usar `Medidas.maximo` con `{-4, -2, -3}`: un máximo inicial de 0 devuelve 0 y la prueba falla con `expected: <-2> but was: <0>`. Relacionar el máximo inicial con la regla de 2.1: inicializar con el primer dato. Derivar las clases de la búsqueda binaria del catálogo: vacío, primera, última, intermedia y tres ausentes (menor, mayor, entre dos). Mostrar el defecto del límite `fin` que solo detectan los extremos.
- **3.5.** Definir prueba unitaria y aserción. Comparar la salida de un banco en `main` con `ReproductorTest`. Mostrar preparación, llamada, aserción y diagnóstico. Ejecutar la prueba con el fallo y con la corrección. Probar a P1 y a P2 con `PerfilesTest`. En el desarrollo dirigido por pruebas (TDD: «se elaboran las pruebas funcionales antes de generar el código fuente», Actividad 2 p.4) documentar el fallo inicial, el cambio mínimo y la refactorización. Añadir `javac` y la ejecución de JUnit a la secuencia de 2.6 y 2.7. JUnit 5 es Ampliación: el curso solo cita NUnit (NF2 PDF p.17). Pendiente: verificar la versión de JUnit y el lanzador de `junit.jar`.
- **3.6.** Registrar archivo, línea original, causa, corrección y evidencia posterior por incidencia. Conservar la salida completa. Mostrar cuatro categorías del enunciado: conversión, símbolo, sintaxis y lógica. Compilar todo, corregir el primer error y recompilar para separar los derivados. Revisar cierre de comentarios, símbolos del enumerado, orden y tipos de argumentos, acceso heredado y literales decimales. Para un fallo lógico, colocar un punto de interrupción antes de `leer` en `Inicial.java`. Mostrar entrar, avanzar y salir de un método. Consultar pila y variables. Enlazar a RA2 para el uso del depurador. Seguir un contador compartido desde su inicio por todas las rutas de construcción. Verificar cada subtotal y el total. Usar los datos propios del caso. No reproducir la solución de `Empresa.java`.
- **3.7.** Comparar dummy, stub, fake, spy y mock por su función. Sustituir el servidor por un `Historial` en memoria. Usar un repositorio de progreso para distinguir verificar un valor de verificar una llamada. Repetir la integración con la dependencia real. El curso no trata los dobles: Ampliación, con clases escritas a mano.
- **4.1.** Definir refactorización: «transformación al software preservando su comportamiento, modificando su estructura interna» (Opdyke 1992, NF2 PDF p.5). Añadir los dos sombreros (p.6), la tabulación (pp.6 a 8) y los malos olores (pp.14 a 15). Nombrar el catálogo de Fowler (pp.8 a 13): Extraer Método, Separar Variables Temporales, Eliminar Asignaciones a Parámetros, Mover Método, Consolidar Fragmentos Duplicados, Reemplazar Número Mágico, Reemplazar Array con Objeto, Encapsular Atributo, Reemplazar SubClases por Atributos, Extraer SubClase y Extraer Clase. Herramientas: refactorizaciones de Visual Studio (pp.16 y 17), ReSharper y CodeRush (p.17), Eclipse Alt + Shift + R (Tutorial Eclipse p.9). Definir los límites. Mostrar el código duplicado de película y episodio con una comparación del 95 % distinta. Corregir el defecto antes de extraer el método. Calcular con enteros de 64 bits: `posicion * 100 >= duracion * 95`. Probar los límites 1139, 1140 y 1141 s. Extraer un método en Eclipse: selección, menú, vista previa, referencias. Revisar parámetros, retorno y efectos laterales. Conservar la acción propia de cada tipo al terminar. Dar un ejemplo mínimo de renombrar, mover, número mágico y encapsular atributo (de la lista del curso; «insertar en línea» y «convertir variable local en campo» son Ampliación). Pendiente: no hay fuente Java de películas y episodios en el caso. Escribirla y ejecutarla.
- **4.2.** Definir analizador de código. Mostrar un aviso con ubicación, regla y decisión razonada. Distinguir formato y nombres de cambios de diseño. Separar una sospecha de coste de una medición. El curso no nombra ningún analizador: la herramienta del ejemplo es Ampliación.
- **4.3.** Contrastar el sistema centralizado con el distribuido. Distinguir Git de GitHub. Mostrar en Bash `git init`, `status`, `add`, `commit`, `log`, `diff`. Mostrar árbol de trabajo, área de preparación, historial local y remoto. Dibujar en draw.io (`figuras/historial-git.drawio`; commits como círculos en una línea por rama, etiquetados con el mensaje corto, fusiones como líneas que se unen) tres ramas desde la misma revisión: corrección del perfil, extracción del método y mejora «Mi lista».
- **4.4.** Relacionar cada acción del IDE con su orden de consola: clonar, estado, diferencias, preparar, confirmar, cambiar de rama, actualizar, publicar y fusionar. Contenido del curso (NF2 PDF pp.18 y 19): repositorio («servidor de archivos» que recuerda todos los cambios), copia de trabajo, changelog, modo exclusivo (marcar el elemento antes de editar), desarrollo colaborativo, Subversion con AnkhSVN en Visual Studio y Team Foundation Server. Eclipse trae un complemento básico de Git (Tutorial Eclipse p.6). Git y EGit son Ampliación: no está en el material del curso.
- **4.4.1.** Definir repositorio remoto. Mostrar `clone`, `remote`, `fetch`, `pull` y `push`. Revisar una solicitud de incorporación antes de fusionar las dos primeras ramas. Mantener «Mi lista» fuera de la versión estable. Simular dos cambios en la misma línea. Leer ambas intenciones, editar, retirar las marcas, probar y registrar la resolución. Mostrar `revert` de un cambio publicado.
- **4.4.2.** Comparar comentario de línea, de bloque y Javadoc sobre un método del caso. Situar `@author`, `@since` y `@version` en la clase. Relacionar `@param` y `@return` con la firma. Generar el HTML con `javadoc` y comprobar que explica el contrato y los límites. Mostrar un Javadoc sin cierre `*/` como causa de error de compilación. Fuentes: Tutorial BlueJ p.35 y el vídeo «Generar documentación JAVADOC» (Prepárate para las Videoconferencias, «NF2 - Generar documentacion JAVADOC.mp4»). Las etiquetas `@author`, `@since` y `@version` son Ampliación.
- **4.4.3.** Definir integración continua. Mostrar cómo un cambio remoto activa la compilación limpia y las pruebas. Localizar el primer fallo en el registro. Repetir tras la corrección y decidir qué revisión se integra. El curso solo tiene el tema del plan (p.9): Ampliación, sin herramienta del curso.

## Calendario y evaluación

- NF2 va del 21/10 al 12/11/2026. La entrega de la Actividad 2 (RA3) vence el 12/11/2026. Videoconferencias: 28/10 y 04/11 (Cronograma).
- Cada RA tiene su actividad de evaluación continua (EC) y su prueba final. Con la EC aprobada (mínimo 5), la nota del RA es el 70 % de la EC y el 30 % de la prueba final. Con la EC suspensa, el 100 % depende de la prueba final (Plan pp.6 y 7).
- El curso no tiene actividad ni criterios para el RA4. Sus preguntas de examen salen solo del examen de muestra.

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
