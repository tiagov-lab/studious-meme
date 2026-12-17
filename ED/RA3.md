# Especificación de RA3. Diseño y ejecución de pruebas

## Alcance

Ocho archivos de `NF2 - Pruebas, optimización y Git/RA3 - Diseño y ejecución de pruebas/`: el resumen (H1 «RA3 - Diseño y realización de pruebas») y 3.1 a 3.7. Tras el RA3 el lector localiza un fallo de integración, diseña casos por nivel y por límite, escribe una prueba JUnit, documenta una incidencia y sustituye una dependencia por un doble. Quedan fuera la refactorización, el análisis estático y Git (RA4), la notación UML completa (RA5), la herramienta de cobertura y el uso del depurador (RA2).

**Fuentes de pruebas.** El PDF de NF2 no tiene capítulo de pruebas. El RA3 se apoya en la cápsula UF2_1 «Tipos de pruebas de software», en la Actividad 2 (RA3) y en la lista de temas del plan docente (3.1 a 3.7). Lo que el RA3 añade más allá de esas fuentes lleva la marca «Ampliación: no está en el material del curso.».

## Entradas y salidas

| Entrada | De | Se usa en |
|---|---|---|
| Búsqueda de Ana y tabla de tres registros | RA1 · 1.1, 1.6 | Resumen, 3.1 |
| Regla del 95 % con enteros de 64 bits y umbral 1140 s | RA1 · 1.5, 2.1 | 3.1, 3.4 |
| Traza manual con resultados esperados | RA2 · 2.3 | 3.1, 3.3 |
| Depurador y punto de interrupción | RA2 · 2.1, 2.3 | 3.6 (enlazar) |
| Compilación limpia y empaquetado | RA2 · 2.6, 2.7 | 3.5 (añade `javac` y JUnit) |
| Clase, instancia y herencia | RA1 · 1.4 | Resumen (enlazar) |

| Salida | Apartado | Lo usa |
|---|---|---|
| Versión corregida y probada de `Reproductor` | 3.5 | RA4 · 4.1 |
| Límites 1139, 1140, 1141 y 1201 s con resultados esperados | 3.4 | RA4 · 4.1 (prueba de la extracción) |
| Registro de incidencias con evidencia | 3.6 | RA4 · 4.4.3 (registro de la integración continua) |
| `RepositorioProgreso` con doble en memoria | 3.7 | RA5 · 5.3 |
| Figura mínima de cinco tipos | Resumen | RA5 · 5.1, 5.2 |

## Resumen del RA

- Recuperar la consulta de Ana: el móvil abre T1E2 en 00:00, el servidor conserva 480 s.
- Abrir con la figura mínima (draw.io, `figuras/clases-progreso.drawio`): clase abstracta, interfaz, enumerado y dos subclases. Enseñar a leer visibilidad, firmas, miembros estáticos y la llamada al constructor superior. Remitir el diseño al RA5.
- Presentar el plan del RA: planificar (3.1), clasificar (3.2), reproducir y aislar (3.3), cubrir (3.4), automatizar (3.5), documentar (3.6) y sustituir dependencias (3.7).
- Nombrar el producto: una prueba que falla con el defecto y pasa con la corrección.

**Términos.** **Clase abstracta** (`def-clase-abstracta`), **interfaz** (`def-interfaz`), **enumerado** (`def-enumerado`), **constructor superior** (`def-constructor-superior`). Enlazar clase, instancia y herencia a RA1 · 1.4. RA5 · 5.2 enlaza estas anclas y no las redefine.

**Secciones.** `## El fallo de Ana`, `## Figura mínima de cinco tipos`, `## Qué recorre el RA`.

**Ejemplo.** Tabla de tres registros (Ana T1E1 1200 s, Ana T1E2 480 s, Bruno T1E2 900 s) y la consulta que devuelve 0.

**Figura.** draw.io (`figuras/clases-progreso.drawio`), forma de clase UML, con `ContenidoReproducible` (abstracta; `-duracion: int`, `-total: int` estático, `+ofrecerAlTerminar(): String` abstracta), `Episodio` y `Pelicula` (la herencia; cada una llama a `super(duracion)`), interfaz `RepositorioProgreso` (`+guardar(...)`, `+leer(...)`), enumerado `Dispositivo` (`ORDENADOR`, `MOVIL`, `TELEVISOR`). Pie: leer `-`, `+` y subrayado de lo estático, y distinguir qué tipo se hereda y cuál se implementa.

**Gráfico.** Ninguno: el resumen no produce datos.

**Comprobación.** Dada otra figura de cinco tipos, el lector nombra cuál es abstracta, cuál es interfaz y qué miembro es estático.

## 3.1 · Planificación de pruebas

- **Términos.** **Plan de pruebas** (`def-plan-de-pruebas`), **banco de pruebas** (`def-banco-de-pruebas`; UF2_1 p.4). Enlazar requisito, requisito de calidad y criterio de aceptación (`def-criterio-aceptacion`) a RA1 · 1.5.
- **Secciones.** `## Del requisito al riesgo`, `## Qué registra un caso`, `## Resultado esperado antes de ejecutar`.
- **Ejemplo.** Requisito «reanudar por perfil» con riesgo «el móvil abre en 00:00». Tabla con las ocho columnas (columnas del plan: Ampliación: no está en el material del curso.): responsable, entorno, estado inicial, entrada, pasos, esperado, observado, criterio. Fila de Ana: estado inicial `guardar("Ana","T1E2",480)`, esperado 480 s (08:00), derivado de la regla. Observado: «sin ejecutar» (la ejecución llega en 3.3). Segunda fila: Bruno, 900 s (15:00). Tercera: perfil nuevo, `leer` devuelve 0 y Faro no sale en la fila (distinguir de T2E1 en 00:00).
- **Figura.** Ninguna.
- **Gráfico.** Ninguno: las filas caben en una tabla.
- **Comprobación.** El lector completa la tabla para otro perfil con otros datos y deriva el esperado sin ejecutar.

## 3.2 · Tipo de pruebas: funcionales, estructurales y regresión, entre otros.

- **Términos.** **Prueba de integración** (`def-prueba-de-integracion`), **prueba de sistema** (`def-prueba-de-sistema`), **prueba de aceptación** (`def-prueba-de-aceptacion`), **caja negra** (`def-caja-negra`), **caja blanca** (`def-caja-blanca`), **prueba funcional** (`def-prueba-funcional`), **prueba estructural** (`def-prueba-estructural`), **prueba de carga** (`def-prueba-de-carga`), **prueba de seguridad** (`def-prueba-de-seguridad`, tipo dentro de la prueba de sistema), **prueba de regresión** (`def-prueba-de-regresion`), **modelo en V** (`def-modelo-en-v`). La unidad enlaza a 3.5 (`def-prueba-unitaria`).
- **Secciones.** `## Nivel, objetivo y acceso al código`, `## Caja negra y caja blanca`, `## Tipos de prueba en el orden del curso`.
- **Ejemplo.** Tabla de un mismo caso (Ana reanuda T1E2) en cuatro niveles: unidad (`Historial.leer("Ana","T1E2")` = 480), integración (`Reproductor` + `Historial`), sistema (ordenador a móvil), aceptación (Ana ve 08:00). Criterio de clasificación, primero por acceso al código (UF2_1): **caja blanca** «evalúa la estructura interna del código fuente» y «se tiene acceso a la lógica de la aplicación» (p.5); **caja negra**: «no se tiene acceso al código fuente» y se centra en «los flujos de datos de entrada y salida» (p.6). Consecuencia: en caja negra se comparan salidas con datos elegidos de la especificación; en caja blanca se eligen datos al analizar las rutas del código («rutas frente a salidas»). Nota de inconsistencia: el enunciado de la Actividad 2 (p.4) llama «caja blanca» al banco `Empresa.java` y la plantilla (p.2) lo llama «caja negra»; registrarlo y aplicar el criterio de acceso.
  Tipos de prueba en el orden de UF2_1 (pp.7 a 13): unitarias, funcionales, de integración, de carga, de aceptación (alfa en el entorno del desarrollador, beta en el del usuario), de sistema y de regresión. La carga va después del desarrollo y antes de la aceptación (p.10). La de sistema va después de la aceptación (p.12). La seguridad no es un tipo aparte: es una prueba de sistema, junto con rendimiento, resistencia, robustez, usabilidad e instalación (p.12). Cada tipo con riesgo y momento: carga (varios perfiles reanudan a la vez; cifra ilustrativa), seguridad como prueba de sistema (un perfil no lee otro), regresión (tras cada corrección; incluye caja blanca y caja negra, p.13).
- **Figura.** draw.io (`figuras/modelo-v.drawio`), diagrama de flujo del modelo en V (desarrollo a la izquierda, prueba a la derecha, flechas horizontales). El material lo respalda: UF2_1 p.4 y UF1_6 p.6. Pie: cada nivel verifica la fase de su lado.
- **Gráfico.** Ninguno: es una clasificación.
- **Comprobación.** El lector clasifica un banco de pruebas nuevo por nivel y por acceso al código y justifica el criterio.

## 3.3 · Procedimientos y casos de prueba.

- **Términos.** **Caso de prueba** (`def-caso-de-prueba`), **procedimiento de prueba** (`def-procedimiento-de-prueba`), **aislamiento** (`def-aislamiento`).
- **Secciones.** `## Caso y procedimiento`, `## Reproducir el fallo`, `## Aislar y recorrer`, `## Repetir y regresar`.
- **Ejemplo.** Procedimiento en cuatro pasos, cada uno con la causa que descarta: (1) aislar el cálculo: `Historial.leer("Ana","T1E2")` devuelve 480 y descarta el cálculo; (2) comprobar el intercambio: `Inicial.java` envía `dispositivo` en lugar de `perfil` (tabla esperado `Ana` frente a observado `movil`, devuelve 0); (3) flujo completo ordenador a móvil con `Inicial.java`: 0 en lugar de 480; (4) repetir con `Reproductor.java` (480) y ejecutar la regresión (`PerfilesTest`: Ana 480, Bruno 900, Ana T1E1 1200). Bloque `java` con `Inicial.java` (línea 3 defectuosa) y `Reproductor.java`. Salidas: `expected: <480> but was: <0>` y el acierto, ambas en `streaming/Inicial.log` y `streaming/Reproductor.log` (medidas).
- **Figura.** Ninguna.
- **Gráfico.** Ninguno: cuatro pasos con resultado discreto.
- **Comprobación.** El lector escribe el procedimiento para un defecto de otro perfil y justifica el orden por lo que cada paso descarta.

## 3.4 · Pruebas de código: cubrición, valores límite y clases de equivalencia, entre otros.

- **Términos.** (Todo este apartado: Ampliación: no está en el material del curso. El curso no trata cobertura, clases de equivalencia ni valores límite.) **Clase de equivalencia** (`def-clase-de-equivalencia`), **valor límite** (`def-valor-limite`), **cobertura** (`def-cobertura`), **cobertura de sentencias** (`def-cobertura-de-sentencias`), **cobertura de ramas** (`def-cobertura-de-ramas`), **ruta de ejecución** (`def-ruta-de-ejecucion`), **aserción débil** (`def-asercion-debil`). Enlazar la regla de inicialización a RA2 · 2.1 y la regla del 95 % a RA1 · 1.5.
- **Secciones.** `## Clases de equivalencia`, `## Valores límite`, `## Cobertura de sentencias y de ramas`, `## Una ruta ausente y una aserción débil`, `## Máximo inicial`.
- **Ejemplo.** (a) `segundoDeInicio(int posicion, int duracion)`: lanza `IllegalArgumentException` si `posicion < 0` o `posicion > duracion`; si `(long) posicion * 100 >= (long) duracion * 95` devuelve 0; si no, devuelve `posicion`. Clases con 1200 s: inválida baja (< 0), válida «sigue» (0 a 1139), válida «siguiente» (1140 a 1200), inválida alta (> 1200). Valores 1139 (18:59), 1140 (T2E1 en 00:00), 1141 (T2E1 en 00:00), 1201 (se rechaza). (b) Tabla de cobertura, contada a mano sobre cinco sentencias y cuatro salidas de decisión: solo 480 da 3/5 = 60 % de sentencias y 2/4 = 50 % de ramas; añadir 1140 da 80 % y 75 %; añadir 1201 da 100 % y 100 %. La herramienta de cobertura queda sin elegir: marcar «medir». (c) Una prueba con `assertTrue(segundoDeInicio(1140, 1200) >= 0)` alcanza el 100 % y no detecta la comparación estricta (devuelve 1140). (d) `Medidas.maximo` con `{-4, -2, -3}`: con `int mayor = 0` devuelve 0 y falla con `expected: <-2> but was: <0>` (`caso/Inicial.log`, `MedidasTest.java:8`, medido). Con `int mayor = datos[0]` pasa (`caso/Medidas.log`, medido). Relacionar con la regla de 2.1: inicializar con el primer dato.
- **Figura.** Ninguna.
- **Búsqueda binaria.** Enlazar búsqueda binaria (`def-busqueda-binaria`, 1.6). Derivar las clases de `CatalogoBinario.posicion` y una prueba JUnit por clase: catálogo vacío (−1), un elemento presente y ausente, clave primera (101 → 0), última (202 → 3), intermedia (201 → 2), ausente menor que todas (100), mayor que todas (301) y entre dos (150). Contrastar el resultado con `CatalogoLineal` en las mismas entradas. Mostrar el defecto `fin = claves.length` en lugar de `claves.length − 1`: la clave 301 provoca `java.lang.ArrayIndexOutOfBoundsException: Index 4 out of bounds for length 4` (medido con JDK 21). Solo las pruebas de los extremos lo detectan.
- **Gráfico.** Línea en draw.io (`figuras/inicio-umbral.drawio`), dibujada desde la tabla, eje x posición guardada de T1E2 (1137 a 1143 s), eje y segundo de inicio que ofrece el programa. Serie «comparación inclusiva (≥)»: 1137, 1138, 1139, 0, 0, 0, 0. Serie «defecto: comparación estricta (>)»: 1137, 1138, 1139, 1140, 0, 0, 0. Fuente: regla del caso, calculada con la función de (a); verificar con una ejecución («medir»). Tabla al lado. Comprobar cada punto contra la tabla. Pie: las series solo se separan en 1140; ese salto es el límite que cubren las clases de equivalencia. El valor del eje y 0 significa «T2E1 desde el principio».
- **Comprobación.** El lector deriva clases y cuatro valores para otra duración (por ejemplo 1800 s: umbral 1710 s) y calcula la cobertura de dos pruebas dadas.

## 3.5 · Pruebas unitarias; herramientas de automatización.

- **Términos.** **Prueba unitaria** (`def-prueba-unitaria`), **aserción** (`def-asercion`), **JUnit** (`def-junit`; Ampliación: no está en el material del curso. El curso solo nombra NUnit, NF2 PDF p.17, y la prueba de la Actividad 2 es un `main()`; se mantiene JUnit 5 por el lenguaje Java), **desarrollo dirigido por pruebas** (`def-tdd`; definición de la Actividad 2, p.4: «se elaboran las pruebas funcionales antes de generar el código fuente»). Enlazar la web oficial de JUnit en su primera mención. Enlazar la secuencia de compilación a RA2 · 2.6 y 2.7.
- **Secciones.** `## Un banco en main y una prueba`, `## Preparación, llamada, aserción y diagnóstico`, `## Con el fallo y con la corrección`, `## Dos perfiles`, `## Desarrollo dirigido por pruebas`, `## Compilar y ejecutar`.
- **Ejemplo.** Banco en `main` que imprime la posición frente a `ReproductorTest.cambiaDeDispositivo` (guardar 480, `new Reproductor(historial, "movil")`, `assertEquals(480, movil.reanudar("Ana","T1E2"))`). Ejecución con `Inicial.java`: `expected: <480> but was: <0>` en `ReproductorTest.java:11`, 1 prueba fallida (`streaming/Inicial.log`, medido). Con `Reproductor.java`: 1 prueba superada, 0 fallidas (`streaming/Reproductor.log`, medido). `PerfilesTest.separaPerfiles`: Ana 480, Bruno 900, Ana T1E1 1200. TDD en tres pasos sobre un cambio nuevo: fallo inicial, cambio mínimo, refactorización. Bloque `bash` con `javac -cp junit.jar ...` y `java -jar junit.jar execute --class-path . --scan-class-path`, con el JDK de RA1 · 1.6; verificar la orden exacta y marcar «medir». El `junit.jar` del curso es JUnit Platform Console Standalone 1.11.4 (Jupiter y Vintage 5.11.4).
- **Figura.** Ninguna.
- **Gráfico.** Ninguno: dos ejecuciones con resultado discreto, sin serie.
- **Comprobación.** El lector escribe una prueba JUnit para un perfil nuevo (esperado 0), la ejecuta y lee el diagnóstico.

## 3.6 · Documentación de las incidencias.

- **Términos.** (Registro de incidencias: Ampliación: no está en el material del curso. Las cuatro categorías de error vienen de la Actividad 2, p.5: confirmadas.) **Incidencia** (`def-incidencia`), **error de compilación** (`def-error-de-compilacion`), **error lógico** (`def-error-logico`), **diagnóstico derivado** (`def-diagnostico-derivado`). Enlazar depurador y punto de interrupción a RA2 · 2.1 y 2.3 (usar las anclas del registro de RA2).
- **Secciones.** `## Qué registra una incidencia`, `## Cuatro categorías de compilación`, `## Primer error y errores derivados`, `## Un fallo lógico con el depurador`, `## Un contador compartido`.
- **Ejemplo.** Registro: archivo, línea original, causa, corrección, evidencia posterior, salida completa. Incidencia lógica del caso: `Inicial.java`, línea 3, `historial.leer(dispositivo, episodio)`, causa: argumento incorrecto, corrección: `leer(perfil, episodio)`, evidencia: `Reproductor.log`. Segunda lógica: `Medidas.java`, `int mayor = 0` (evidencia `Inicial.log` y `Medidas.log`). Datos propios para las otras cuatro categorías (conversión: `int umbral = duracion * 0.95;`, símbolo: `Dispositivo.MOBIL`, sintaxis: Javadoc sin `*/`, orden y tipo de argumentos de `guardar`): las salidas de `javac` se miden con los archivos de ejemplo escritos y ejecutados («medir»). Compilar todo, corregir el primer error, recompilar y contar cuántos errores desaparecen. Depurador: punto de interrupción antes de `leer`, entrar, avanzar, salir; pila y variables (`perfil = "Ana"`, `dispositivo = "movil"`, valor devuelto 0). Contador `ContenidoReproducible.total`: dos `Episodio` y dos `Pelicula` dan 4; si una subclase no llama a `super(...)`, da 2 («medir»). No reproducir `Empresa.java`.
- **Figura.** Ninguna.
- **Gráfico.** Ninguno: los subtotales del contador (0, 1, 2, 3, 4) caben en una tabla de cinco filas.
- **Comprobación.** El lector registra una incidencia nueva con las seis columnas y clasifica un diagnóstico sin cambiar la categoría para cuadrar un recuento.

## 3.7 · Dobles de prueba. Tipo. Características.

- **Términos.** (Todo este apartado: Ampliación: no está en el material del curso. Los dobles solo figuran en el plan docente.) **Doble de prueba** (`def-doble-de-prueba`), **dummy** (`def-dummy`), **stub** (`def-stub`), **fake** (`def-fake`), **spy** (`def-spy`), **mock** (`def-mock`), **verificación de estado** (`def-verificacion-de-estado`), **verificación de comportamiento** (`def-verificacion-de-comportamiento`). Enlazar dependencia (`def-dependencia`) a RA2 · 2.6.
- **Secciones.** `## Por qué sustituir una dependencia`, `## Cinco dobles por su función`, `## Estado frente a llamada`, `## Repetir con la dependencia real`.
- **Ejemplo.** Extraer la interfaz `RepositorioProgreso` (`guardar(String, String, int)`, `int leer(String, String)`) del `Historial` actual y hacer que `Reproductor` dependa de ella. Código nuevo, a ejecutar: dummy (se pasa y no se usa), stub (`leer` devuelve 480 fijo), fake (el `Historial` en memoria, con `HashMap`), spy (guarda las llamadas recibidas), mock (falla si `guardar("Ana","T1E2",480)` no se llama exactamente una vez). Verificar un valor: `assertEquals(480, ...)`. Verificar una llamada: la lista del spy contiene `guardar("Ana","T1E2",480)`. Repetir la prueba con el `Historial` real y comparar resultados (480 en ambos). Escritos a mano, sin biblioteca, hasta confirmar la del curso.
- **Figura.** draw.io (`figuras/clases-repositorio.drawio`), forma de clase UML, con `RepositorioProgreso` implementada por `Historial` (real), `StubRepositorio` y `EspiaRepositorio`, y `Reproductor` que depende de la interfaz. Pie: el reproductor no distingue el real del doble.
- **Gráfico.** Ninguno: es una comparación de funciones, sin datos numéricos.
- **Comprobación.** El lector clasifica un doble nuevo entre los cinco por lo que hace y decide si verifica un valor o una llamada.

## Gráficos

| Apartado | Tipo | Ejes | Series | Fuente |
|---|---|---|---|---|
| 3.4 | línea (draw.io, `figuras/inicio-umbral.drawio`) | x: posición guardada de T1E2 (1137 a 1143 s). y: segundo de inicio ofrecido | «inclusiva (≥)» y «estricta (>)» | Regla del caso, comprobada con una ejecución (medir) |

Sin gráfico en el resumen ni en 3.1, 3.2, 3.3, 3.5, 3.6 y 3.7 (razón en cada apartado). Cobertura de sentencias y de ramas en tabla, no en gráfico.

## Evaluación

| Origen | Apartados | Criterio |
|---|---|---|
| Pregunta 5 · 3 puntos | 3.1 a 3.5 | Distingue un cálculo correcto de una integración fallida. Propone datos y resultados para cada nivel. Justifica el orden y la regresión posterior. |
| Actividad 2 · RA3 | 3.3 a 3.6 | Compilar, corregir, probar y documentar seis incidencias. Contrastar la previsión (una conversión, una referencia, una sintaxis, tres lógicas) con cada diagnóstico. Comprobar la firma por posición y tipo. Comprobar el acceso heredado. Exigir que dos objetos de cada subtipo sumen cuatro. Probar la compilación desde una extracción limpia del ZIP. |

## Pendiente

- JUnit: cerrado. El curso no lo usa (solo cita NUnit, NF2 PDF p.17; la prueba de la Actividad 2 es un `main()`). Se mantiene JUnit 5 como Ampliación. Falta verificar la orden exacta de `javac` y del lanzador de `junit.jar` y la versión del JDK; las salidas de 3.5 usan el JDK 21 de los logs.
- Medir con ejecuciones reales: las salidas de `javac` de 3.6 (cuatro incidencias propias), el contador de 3.6, la serie de 3.4 y los dobles de 3.7. No existe fuente Java para ninguno.
- Elegir la herramienta de cobertura o confirmar el recuento a mano de 3.4.
- Dobles de prueba: el curso no los trata (solo el plan docente). Clases escritas a mano, como Ampliación.
- Modelo en V: confirmado (UF2_1 p.4, UF1_6 p.6).
