# Especificación de RA1. Fases y herramientas del desarrollo de software

## Alcance

Redactar el resumen y los apartados 1.1 a 1.7 en `ED/NF1 - Desarrollo de software e IDE/RA1 - Fases y herramientas del desarrollo de software/`. El lector debe poder explicar qué se ejecuta, cómo se obtiene, cómo se expresa y cómo se decide un programa. Debe poder comparar dos programas con la misma salida mediante cuatro medidas. Quedan fuera algoritmo, pseudocódigo, diagrama de flujo y IDE (RA2), pruebas (RA3) y la notación UML completa (RA5).

## Entradas y salidas

| Dirección | Dato | Apartado |
|---|---|---|
| Entra | Nada. El RA1 es el primero y no supone conocimientos previos. | |
| Sale a RA2 | Requisito, regla del 95 % y umbral de 1140 s | 2.1, 2.3 |
| Sale a RA2 | Las dos búsquedas con la misma salida (T1E2 08:00) | 2.1 (traza de Ana) |
| Sale a RA2 | JDK, `javac`, `java`, `javap`, clase compilada y JVM | 2.2, 2.6, 2.7 |
| Sale a RA2 | Clase, instancia y herencia | 2.3 (BlueJ, banco de objetos) |
| Sale a RA3 | Criterio de aceptación y requisito de calidad medible | 3.1 |
| Sale a RA3 | Igualdad de salidas antes de medir | 3.5 |
| Sale a RA5 | Clase, instancia, herencia con Ana y Bruno | 5.1, 5.2 |
| Sale a RA4 | Scrum, iteración e incremento | 4.3, 4.4 |

## Resumen del RA

- Presentar el cambio de dispositivo de Ana y la pregunta «¿qué episodio y qué segundo?».
- Enlazar cada apartado con una instrucción: 1.1 qué se ejecuta, 1.2 qué archivos lo permiten, 1.3 y 1.4 cómo se expresa, 1.5 y 1.7 cómo se decide y se organiza, 1.6 cómo se comparan dos versiones.
- Dar la tabla de tres registros y el umbral de 1140 s una sola vez. Los temas la reutilizan con enlace.
- Anunciar que el lector no necesita un IDE todavía. Indicar el JDK usado (21.0.13.1 en la máquina de redacción; registrar el definitivo).

## 1.1 · Concepto de programa informático

- **Términos.** **programa** `def-programa`, **proceso** `def-proceso`, **hilo** `def-hilo`, **concurrencia** `def-concurrencia`, **paralelismo** `def-paralelismo`, **perfil** `def-perfil`, **historial de reproducción** `def-historial-reproduccion`.
- **Fuente del curso.** Programa: «conjunto de instrucciones que se ejecutan de manera secuencial» (NF1 PDF p.7). Software: conjunto de programas, no un programa (NF1 PDF p.7). Proceso: «código máquina ejecutándose en la memoria» creado «a partir del código fuente» de un programa (cápsula UF1_2, p.4). Usar estas tres formulaciones en las definiciones.
- **Ampliación.** Hilo, concurrencia y paralelismo. El curso solo tiene la diapositiva «Diferencia entre procesos e hilos de ejecución» (cápsula UF1_2, p.6), sin texto. Marcar esas secciones una vez con «Ampliación: no está en el material del curso.».
- **Secciones.** Del archivo a la memoria · Un programa, dos procesos · Hilos de un proceso · Concurrencia y paralelismo · La búsqueda de Ana.
- **Ejemplo.** Abrir con el móvil de Ana. Dos procesos del mismo archivo: Ana y Bruno abren la aplicación. Descarga de vídeo y reproducción de audio como dos hilos del mismo proceso. Tabla de tres registros (Ana T1E1 1200 s, Ana T1E2 480 s, Bruno T1E2 900 s). La búsqueda desde el final descarta el 3 (Bruno) y elige el 2. Explicar por qué el registro 3, el más reciente, no sirve a Ana. Bloque: tabla, sin código.
- **Figura.** draw.io (`figuras/carga-programa.drawio`), diagrama de flujo de izquierda a derecha: almacenamiento → cargador → memoria principal → proceso A y proceso B, con el hilo de descarga y el hilo de audio dentro de A. Pie: un archivo, dos procesos, hilos que comparten los recursos de su proceso.
- **Gráfico.** Línea de tiempo en draw.io (`figuras/concurrencia-nucleos.drawio`) con un carril por hilo (descarga, audio) y dos bloques: un núcleo con tramos alternos de 2 s (descarga 0–2, audio 2–4, descarga 4–6, audio 6–8) y dos núcleos con tramos simultáneos 0–8. Duraciones ilustrativas: declararlo en el pie. Pie: concurrencia = progreso intercalado; paralelismo = ejecución a la vez.
- **Comprobación.** Con otro par de perfiles, explicar qué registro elige la búsqueda y por qué ignora el más reciente. Dado un navegador con tres pestañas, nombrar procesos e hilos y decir si hay paralelismo con un núcleo.

## 1.2 · Código fuente, código objeto y código ejecutable; tecnologías de virtualización

- **Términos.** **código fuente** `def-codigo-fuente`, **código objeto** `def-codigo-objeto`, **código ejecutable** `def-codigo-ejecutable`, **compilador** `def-compilador`, **ensamblador** `def-ensamblador`, **enlazador** `def-enlazador`, **biblioteca** `def-biblioteca`, **intérprete** `def-interprete`, **bytecode** `def-bytecode`, **máquina virtual de Java (JVM)** `def-jvm`, **compilación en tiempo de ejecución (JIT)** `def-compilacion-jit`, **máquina virtual de sistema** `def-maquina-virtual-sistema`, **JDK** `def-jdk`. Enlazar `def-programa` (1.1).
- **Fuente del curso.** Tres formas de ejecución, con los nombres del curso: lenguajes **compilados**, **interpretados** y **virtuales** (bytecode) (NF1 PDF p.10). La compilación son dos programas: el compilador y el enlazador (NF1 PDF p.11). Fases del compilador: análisis lexicográfico, análisis sintáctico-semántico, generación de código intermedio, optimización de código, generación de código; después el enlazador de librerías (NF1 PDF pp.11–12). La ruta nativa no tiene etapa de ensamblador. `def-ensamblador` queda para el lenguaje ensamblador de 1.3.
- **Ampliación.** JIT (compilación en tiempo de ejecución) y máquina virtual de sistema. Ampliación: no está en el material del curso.
- **Secciones.** Tres tipos de código · Ruta compilada · Ruta interpretada · Ruta virtual (Java) · JVM y máquina virtual de sistema · Qué se distribuye.
- **Ejemplo.** Una misma función (la búsqueda de 1.6) por tres rutas. Ruta de lenguajes compilados: fuente → compilador (cinco fases) → objeto → enlazador (+ bibliotecas) → ejecutable → carga. Ruta de lenguajes interpretados: fuente → intérprete → ejecución línea a línea. Ruta de lenguajes virtuales (Java): `.java` → `javac` → `.class` (bytecode) → JVM (interpreta; la compilación de los fragmentos calientes es ampliación). Tabla de distribución: nativo (ejecutable por sistema y arquitectura), Java (`.class` o JAR + JVM instalada). Bloque Bash corto: `javac BusquedaCompleta.java` y `ls` que muestra el `.class` nuevo. Salida: nombre del archivo, sin tamaño (se mide en 1.6).
- **Figura.** draw.io (`figuras/compilacion-carriles.drawio`), diagrama de flujo de arriba abajo con tres carriles (compilada, interpretada, virtual con Java). Nodos: archivo en rectángulo, herramienta en rombo o rotulado, destino en cilindro. Pie: quién transforma cada entrada y quién ejecuta el resultado.
- **Gráfico.** Ninguno. No hay datos medibles: el tema describe rutas.
- **Comprobación.** Responder la pregunta 2 del examen (rol de la JVM, por qué no basta con copiar el fuente, comparación con el ejecutable nativo) con otra aplicación. Decir qué necesita cada destino para ejecutar.

## 1.3 · Tipo de lenguajes de programación. Paradigmas

- **Términos.** **nivel de abstracción** `def-nivel-abstraccion`, **lenguaje máquina** `def-lenguaje-maquina`, **lenguaje ensamblador** `def-lenguaje-ensamblador`, **lenguaje de alto nivel** `def-lenguaje-alto-nivel`, **paradigma** `def-paradigma`, **programación imperativa** `def-programacion-imperativa`, **programación orientada a objetos** `def-programacion-oo`, **programación declarativa** `def-programacion-declarativa`. Enlazar `def-compilador` e `def-interprete` (1.2).
- **Fuente del curso.** Niveles: lenguajes de bajo, medio y alto nivel (NF1 PDF p.9) y cinco generaciones (NF1 PDF p.9): 1.ª código máquina; 2.ª ensamblador; 3.ª la gran mayoría de los lenguajes de alto nivel actuales; 4.ª lenguajes de propósito específico; 5.ª lenguajes naturales. Forma de ejecución: compilados, interpretados, virtuales (NF1 PDF p.10). Paradigmas: imperativo, declarativo, procedimental, orientado a objetos, funcional y lógico (NF1 PDF p.10). Agrupación de la cápsula UF1_4 (pp.2 y 4–10): declarativa = funcional + lógica; imperativa = estructurada + orientada a objetos + orientada a eventos + orientada a aspectos. Un lenguaje puede usar varios paradigmas (cápsula UF1_4, p.3).
- **Secciones.** Tres ejes · Niveles de abstracción · Paradigmas · Forma de ejecución.
- **Ejemplo.** La misma decisión de Ana en tres paradigmas. Imperativo: pasos sobre el historial. Orientado a objetos: `Perfil` y `Reproduccion` con responsabilidades. Declarativo: «la última reproducción del perfil Ana». Bloque Java de 3–5 líneas solo para la versión imperativa. La versión declarativa va en prosa. Tabla de niveles: esfuerzo, control, portabilidad. Resultado: el tema reconoce que paradigma y ejecución son ejes distintos.
- **Figura.** Ninguna. La tabla de tres ejes basta.
- **Gráfico.** Ninguno. No hay datos del ejemplo que varíen con una entrada.
- **Comprobación.** Clasificar un lenguaje y una herramienta (p. ej. Python y SQL) por los tres ejes y justificar sin deducir velocidad.

## 1.4 · Características de los lenguajes más difundidos

- **Términos.** **clase** `def-clase`, **instancia** `def-instancia`, **herencia** `def-herencia`. Nombrar la protección del estado sin definir encapsulación: RA5 · 5.2 la define. Enlazar `def-paradigma` y `def-programacion-oo` (1.3).
- **Secciones.** Java, C y Python · Clase e instancia · Estado propio y operación compartida · Herencia.
- **Ejemplo.** Clase `Perfil` con dos instancias, Ana y Bruno. Cada instancia protege su posición. Ambas comparten la operación de guardar y leer. Herencia: `Episodio` y `Pelicula` especializan un contenido. Bloque Java de ≤15 líneas, sin `Reproduccion` ni catálogo. Resultado: `Ana 480` y `Bruno 900` (medir con la ejecución). Tabla comparativa Java, C, Python (tipado, ejecución, gestión de memoria) sin cifras de velocidad.
- **Figura.** draw.io (`figuras/clase-instancia.drawio`), de arriba abajo: nodo `Perfil` con dos flechas «instancia de» hacia `Ana` y `Bruno`; segundo bloque `Contenido` con flechas «es un» desde `Episodio` y `Pelicula`. Pie: no es UML completo, queda para 5.1.
- **Gráfico.** Ninguno. No hay serie ni umbral.
- **Comprobación.** Crear otra clase con dos instancias y mostrar que cambiar una no cambia la otra. Explicar herencia con otro par de tipos.

## 1.5 · Fases del desarrollo de una aplicación

- **Términos.** **necesidad** `def-necesidad`, **requisito** `def-requisito`, **requisito funcional** `def-requisito-funcional`, **requisito de calidad** `def-requisito-calidad`, **criterio de aceptación** `def-criterio-aceptacion`, **análisis** `def-analisis`, **diseño de software** `def-diseno-software`, **codificación** `def-codificacion`, **documentación** `def-documentacion`, **explotación** `def-explotacion`, **informe ERS** (Especificación de Requisitos del Sistema) `def-ers`, **cuaderno de carga** `def-cuaderno-carga`, **mantenimiento** `def-mantenimiento`, **ciclo de vida** `def-ciclo-vida`. El curso fija siete fases en este orden: análisis, diseño, codificación, pruebas, documentación, explotación, mantenimiento (NF1 PDF pp.13–14). El despliegue no es fase aparte: `def-despliegue` se define dentro de explotación («se implementa el software en el sistema elegido», NF1 PDF p.14). Las pruebas llevan una fila corta (confirman que la codificación es correcta y que el software hace lo que debe, NF1 PDF p.14); el detalle queda en RA3: enlazar a 3.1.
- **Fuente del curso.** Análisis: entrevista al cliente e informe ERS con diagrama de clases o entidad/relación (NF1 PDF p.13). Diseño: diagramas de casos de uso y de secuencia, formato de entrada y salida, estructuras de datos y división modular; con todo ello se obtiene el cuaderno de carga (NF1 PDF p.13). Codificación: traducir el cuaderno de carga al lenguaje elegido (NF1 PDF p.13). Roles (NF1 PDF p.15): analista de sistemas (análisis); diseñador de software (diseño); analista programador (diseño y codificación); programador (codificación); arquitecto de software (análisis, diseño, documentación y explotación). El curso no asigna rol a pruebas, documentación, explotación ni mantenimiento: dejar la celda como «sin rol fijo en el curso». Los roles no son rígidos (NF1 PDF p.15).
- **Secciones.** De la petición al requisito · Criterio de aceptación · Fases, rol y producto · Un cambio del umbral · Necesidad y decisión técnica.
- **Ejemplo.** Petición: «quiero seguir viendo donde lo dejé». Regla funcional: reanudar por perfil. Requisito de calidad medible: al llegar al 95 % (`posición × 100 ≥ duración × 95`, enteros de 64 bits, 1140 s en 1200 s) se ofrece el siguiente. Criterio de aceptación: dos perfiles, un episodio; Ana 08:00 y Bruno 15:00 tras cambiar de dispositivo. Tabla de fases con rol y producto, de análisis a mantenimiento, solo con lo que da el curso (producto: ERS en análisis, cuaderno de carga en diseño, código fuente en codificación). Una columna «entrada» o «responsable» más allá de esto es ampliación: Ampliación: no está en el material del curso. Cambio: pasar el umbral de 95 % a 90 % (108 s antes, 1080 s), revisar el requisito y el diseño. Decisión técnica separada: guardar en servidor. Resultado: tabla de variantes con T1E2 en 1139 s → 18:59 y en 1140 s → T2E1 00:00.
- **Figura.** draw.io (`figuras/fases-ciclo-vida.drawio`), diagrama de flujo de las siete fases con el rol del curso donde exista. Pie: cada flecha lleva el producto de la fase.
- **Gráfico.** Ninguno. Las fuentes no dan datos del coste del cambio.
- **Comprobación.** Responder la pregunta 1 del examen (reservas de aulas): separar necesidades de decisiones técnicas, nombrar productos y quién valida. Derivar un criterio de aceptación para otro requisito.

## 1.6 · Proceso de obtención de código ejecutable a partir del código fuente; herramientas implicadas

- **Términos.** **archivo `.class`** `def-archivo-class`, **código de operación** `def-codigo-operacion`, **desensamblado** `def-desensamblado`, **calentamiento** `def-calentamiento`, **tamaño de entrada** `def-tamano-entrada`. Enlazar `def-jdk`, `def-bytecode`, `def-jvm`, `def-compilador` (1.2).
- **Secciones.** Dos programas, una salida · Compilación · Tamaño y líneas · Instrucciones · Tiempo · Conclusión.
- **Ejemplo.** Especificar dos clases para escribirlas. Sin paquete, un archivo cada una.
  - `BusquedaCompleta.java`: `static String ultima(String[] perfiles, String[] episodios, int[] posiciones, String perfil)`. Recorre los `n` registros de 0 a n−1. Guarda el índice de cada coincidencia con `perfil`. Al terminar el bucle devuelve la última coincidencia. Si no hay coincidencia devuelve `"sin Faro"`.
  - `BusquedaFinal.java`: misma firma. Recorre de n−1 a 0 y devuelve en la primera coincidencia. Mismo valor de ausencia.
  - Formato del resultado: `episodio + " " + String.format("%02d:%02d", posicion / 60, posicion % 60)`.
  - Entrada fija en `main` de ambas: `perfiles = {"Ana","Ana","Bruno"}`, `episodios = {"T1E1","T1E2","T1E2"}`, `posiciones = {1200,480,900}`, `perfil = "Ana"`.
  - Salida de `main`: línea 1 `T1E2 08:00` (exacta); línea 2 `ns: <valor>` con `System.nanoTime()` solo alrededor de la llamada a `ultima` (medir).
  - Variantes de salida a comprobar antes del tiempo: Bruno → `T1E2 15:00`; perfil nuevo → `sin Faro`. En el perfil ausente ambas recorren los tres registros.
  - Procedimiento de las cuatro evidencias, por versión y con la misma entrada:
    - Compilación. Mostrar el directorio (`pwd`, `ls`), `javac BusquedaCompleta.java` y `javac BusquedaFinal.java`, `ls` con los dos `.class` nuevos, `java BusquedaCompleta` y `java BusquedaFinal`. Registrar `javac -version`.
    - Tamaño y líneas. `wc -c BusquedaCompleta.class BusquedaFinal.class` (bytes de contenido, no `du`, que da espacio asignado). `grep -c -v '^[[:space:]]*$' BusquedaCompleta.java` (líneas no vacías; los comentarios cuentan, declararlo; las dos versiones llevan el mismo número de comentarios).
    - Instrucciones. `javap -c -p BusquedaCompleta` y `javap -c -p BusquedaFinal`. Delimitar solo el método `ultima`. Contar por código de operación con `awk` sobre las líneas `N: opcode`, excluir firmas y etiquetas. Usar el desplazamiento (columna 1) solo para ubicar, nunca como número de orden. Tabla de recuento por opcode y total.
    - Tiempo. Diez ejecuciones con `for i in $(seq 10); do java BusquedaCompleta; done`, y lo mismo con la otra. Tomar la línea `ns:`. Sumar y dividir por 10. Mismo tramo medido en ambas. Cada ejecución arranca una JVM nueva: el arranque queda fuera del tramo.
  - Resultados: todos *medir* (bytes, líneas, opcodes, nanosegundos). No inventar ninguno.
- **Búsqueda lineal y búsqueda binaria.** Añadir una sección «Lineal frente a binaria» tras «Tiempo». Definir **búsqueda lineal** `def-busqueda-lineal` (compara los elementos uno a uno) y **búsqueda binaria** `def-busqueda-binaria` (compara con el elemento central de un intervalo ordenado y descarta la mitad en cada vuelta). Las dos búsquedas del historial son lineales. El historial está ordenado por orden de guardado, no por perfil, y por eso no admite búsqueda binaria por perfil.
  - Caso. El catálogo de Faro sí está ordenado. Clave entera `temporada × 100 + episodio`: `{101, 102, 201, 202}`. Al alcanzar el 95 % el programa localiza el episodio actual y ofrece el de la posición siguiente: T1E2 (102, posición 1) → posición 2 → T2E1 (201) en 00:00. Coincide con la variante de 1140 s.
  - Clases. `CatalogoLineal.java` y `CatalogoBinario.java`, sin paquete, con `static int posicion(int[] claves, int clave)`: devuelve la posición o −1. La binaria usa `inicio`, `fin` y `medio = (inicio + fin) >>> 1`. Cada clase cuenta las comparaciones en un campo estático `comparaciones`.
  - Resultados exactos con Faro: clave 201 → posición 2, lineal 3 comparaciones, binaria 2. Clave 101 → posición 0, lineal 1, binaria 2: la lineal gana al principio. Clave ausente 301 → −1, lineal 4, binaria 3.
  - Crecimiento. Ejecutar ambas con catálogos ordenados de n = 4, 8, 16, 32, 64, 128, 256, 512 y 1024 claves y una clave ausente mayor que todas (peor caso). Esperado: lineal n comparaciones, binaria ⌊log₂ n⌋ + 1 (3, 4, 5, 6, 7, 8, 9, 10, 11). Mostrar la tabla medida y compararla con la fórmula.
  - Coste del orden. Ordenar cuesta más que una búsqueda lineal. La binaria compensa cuando se busca muchas veces en los mismos datos ordenados, como el catálogo.
- **Figura.** draw.io (`figuras/javac-javap.drawio`), diagrama de flujo de izquierda a derecha: `.java` → `javac` → `.class` → `javap -c` (instrucciones) y `.class` → `java` (tiempo). Pie: de cada archivo salen tres magnitudes.
- **Gráfico.** Dos gráficos de líneas.
  - Tiempo: series `BusquedaCompleta` y `BusquedaFinal`, eje x ejecución 1 a 10, eje y nanosegundos. Tabla de datos y fila de media al lado. Todos los valores *medir*. Cada ejecución arranca una JVM nueva, así que no hay calentamiento acumulado entre ejecuciones. El pie describe la dispersión medida. Con tres registros la diferencia puede quedar dentro del ruido; el pie lo dice según lo medido.
  - Comparaciones: series `CatalogoLineal` y `CatalogoBinario`, eje x n (4 a 1024), eje y comparaciones en el peor caso. Datos contados por el programa (*medir*) y comprobados con la fórmula. Pie: la lineal crece con n; la binaria suma una comparación cada vez que n se duplica.
- **Comprobación.** Con el catálogo `{101, 102, 201, 202, 301}`, el lector traza la binaria para 202 y para 150 y cuenta las comparaciones de ambas búsquedas. Con un historial de cinco registros, repetir las cuatro evidencias y decir qué magnitud cambia. Explicar por qué más líneas no implica más tiempo y por qué instrucciones presentes no son ejecutadas.

## 1.7 · Metodologías ágiles. Técnicas. Características

- **Términos.** **modelo en cascada** `def-cascada`, **entrega incremental** `def-entrega-incremental`, **metodología ágil** `def-metodologia-agil`, **Scrum** `def-scrum`, **propietario del producto** `def-propietario-producto`, **equipo de desarrollo** `def-equipo-desarrollo`, **lista del producto** `def-lista-producto`, **iteración (sprint)** `def-sprint`, **incremento** `def-incremento`, **revisión del producto** `def-revision-producto`, **retrospectiva** `def-retrospectiva`. Enlazar `def-ciclo-vida` y `def-criterio-aceptacion` (1.5).
- **Fuente del curso.** Modelos de desarrollo (cápsula UF1_6, p.2): cascada, en V, iterativo, iterativo incremental, en espiral, basado en componentes, de prototipos y de desarrollo rápido (RAD). Metodologías (cápsula UF1_6, p.12): Scrum, Kanban, XP (Extreme Programming) y RUP (Rational Unified Process). El curso solo titula el caso Scrum (cápsula UF1_6, p.13) y muestra el modelo en cascada en NF1 PDF p.11. Presentar los ocho modelos en una tabla de una línea cada uno y desarrollar cascada e incremental.
- **Ampliación.** Roles y ceremonias de Scrum (propietario del producto, equipo, lista, iteración, incremento, revisión, retrospectiva). El texto del curso no los define. Ampliación: no está en el material del curso.
- **Secciones.** Cascada · Entrega incremental · Scrum: roles, lista, iteración · Revisión y retrospectiva · Quién valida.
- **Ejemplo.** Cambio del umbral 95 % → 90 % en dos modelos. Cascada: el cambio vuelve a análisis y rehace diseño y pruebas de todo el proyecto. Incremental: el cambio entra en la iteración siguiente como un elemento de la lista. Scrum: el propietario prioriza, el equipo selecciona los elementos para la iteración, la revisión enseña el incremento y la retrospectiva revisa el proceso. Tabla comparativa de dos columnas (coste, retorno de información). Sin cifras de coste.
- **Figura.** draw.io (`figuras/ciclo-scrum.drawio`), diagrama de flujo cíclico: lista del producto → iteración → incremento → revisión → retrospectiva → lista. Pie: la revisión mira el producto, la retrospectiva mira el trabajo del equipo.
- **Gráfico.** Ninguno. Las fuentes no dan datos del coste del cambio.
- **Comprobación.** Responder la pregunta 1 del examen: nombrar quién valida cada resultado. Distinguir con un ejemplo qué se discute en la revisión y qué en la retrospectiva.

## Gráficos

- 1.1 · línea de tiempo (draw.io, `figuras/concurrencia-nucleos.drawio`) · carriles «descarga» y «audio», un núcleo frente a dos núcleos · duraciones ilustrativas (2 s por tramo).
- 1.6 · línea (draw.io, `figuras/tiempos-busqueda.drawio`) · x: ejecución 1 a 10; y: nanosegundos · series `BusquedaCompleta` y `BusquedaFinal` · datos medidos.
- 1.6 · línea (draw.io, `figuras/comparaciones-busqueda.drawio`) · x: n (4 a 1024); y: comparaciones en el peor caso · series `CatalogoLineal` y `CatalogoBinario` · contadas por el programa y comprobadas con n y ⌊log₂ n⌋ + 1.
- 1.2, 1.3, 1.4, 1.5, 1.7: ninguno, razones en cada apartado. (El gráfico de las ocho sesiones es de 2.3.)

## Evaluación

| Pregunta o criterio | Apartados | Criterio |
|---|---|---|
| Examen 1 · 2,5 | 1.5 y 1.7 | Clasifica lo que se decide antes de programar. Relaciona necesidades con requisitos verificables y decisiones técnicas con modelos. Identifica quién valida cada resultado. |
| Examen 2 · 2 | 1.2 | Reconstruye ambas rutas de distribución. Explica qué falta para ejecutar un fuente y qué compatibilidad exige cada destino. |
| Actividad 1 · «Se compila adecuadamente el código fuente de una aplicación y se verifica el resultado» | 1.6 | Dos compilaciones y la comprobación de la misma salida. |
| Actividad 1 · «Se analiza el código fuente de la aplicación y se reconoce la estructura del mismo» | 1.6 (y 1.2) | Identifica en el código de cada versión la clase, el método, el bucle y la condición. Relaciona esa estructura con el recorrido real de cada búsqueda. Fuente: enunciado de la Actividad 1 (RA1), p.3. |
| Actividad 1 a y b | 1.6 | Dos compilaciones, tamaños en bytes y recuentos de líneas no vacías. |
| Actividad 1 c y d | 1.6 | Dos desensamblados y veinte mediciones. Dos medias y la unidad antes de ordenar. |
| Actividad 1 e | 1.6 | Relaciona las cuatro mediciones con los recorridos reales. Limita la conclusión a los datos. |
| Cierre | 1.2, 1.4 | Qué significa compilar, qué hace un intérprete, qué usa la JVM, la herencia. |

## Pendiente

- Escribir `BusquedaCompleta.java` y `BusquedaFinal.java` según 1.6 y ejecutarlas. Medir bytes, líneas, opcodes y nanosegundos. Registrar el JDK (21.0.13.1 en esta máquina).
- Decidir con la medición si tres registros bastan o si 1.6 añade una entrada mayor. La Actividad 1 pide los dos programas con la misma salida, no el tamaño.
- Medir el efecto del arranque: cada `java` abre una JVM nueva, el calentamiento no se acumula entre ejecuciones. Confirmar qué pie lleva el gráfico.
- Generar `build/ED.definitions.json` y comprobar que las anclas de este RA no chocan con las de RA2 a RA6.
