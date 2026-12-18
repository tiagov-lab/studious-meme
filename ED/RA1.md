# Especificación de RA1. Fases y herramientas del desarrollo de software

## Alcance

Redactar el resumen y los apartados 1.1 a 1.7 en `ED/NF1 - Desarrollo de software e IDE/RA1 - Fases y herramientas del desarrollo de software/`. El lector debe poder explicar qué se ejecuta, cómo se obtiene, cómo se expresa y cómo se decide un programa. Debe poder comparar dos programas con la misma salida mediante cuatro medidas. Quedan fuera algoritmo, pseudocódigo, diagrama de flujo y IDE (RA2), pruebas (RA3) y la notación UML completa (RA5).

## Entradas y salidas

| Dirección | Dato | Apartado |
|---|---|---|
| Entra | Nada. El RA1 es el primero y no supone conocimientos previos. | |
| Sale a RA2 | Requisito, regla del 95 % y umbral de 1140 s | 2.1, 2.3 |
| Sale a RA2 | Las dos búsquedas con la misma salida (T1E2 08:00) | 2.1 (traza de P1) |
| Sale a RA2 | JDK, `javac`, `java`, `javap`, clase compilada y JVM | 2.2, 2.6, 2.7 |
| Sale a RA2 | Clase, instancia y herencia | 2.3 (BlueJ, banco de objetos) |
| Sale a RA3 | Criterio de aceptación y requisito de calidad medible | 3.1 |
| Sale a RA3 | Igualdad de salidas antes de medir | 3.5 |
| Sale a RA5 | Clase, instancia, herencia con P1 y P2 | 5.1, 5.2 |
| Sale a RA4 | Scrum, iteración e incremento | 4.3, 4.4 |

## Resumen del RA

- Presentar el cambio de dispositivo de P1 y la pregunta «¿qué episodio y qué segundo?».
- Enlazar cada apartado con una instrucción: 1.1 qué se ejecuta, 1.2 qué archivos lo permiten, 1.3 y 1.4 cómo se expresa, 1.5 y 1.7 cómo se decide y se organiza, 1.6 cómo se comparan dos versiones.
- Dar la tabla de tres registros y el umbral de 1140 s una sola vez. Los temas la reutilizan con enlace.
- Anunciar que el lector no necesita un IDE todavía. Indicar el JDK usado (21.0.13.1 en la máquina de redacción; registrar el definitivo).

## 1.1 · Concepto de programa informático

- **Términos.** **programa** `def-programa`, **proceso** `def-proceso`, **hilo** `def-hilo`, **concurrencia** `def-concurrencia`, **paralelismo** `def-paralelismo`, **perfil** `def-perfil`, **historial de reproducción** `def-historial-reproduccion`.
- **Fuente del curso.** Programa: «conjunto de instrucciones que se ejecutan de manera secuencial» (NF1 PDF p.7). Software: conjunto de programas, no un programa (NF1 PDF p.7). Proceso: «código máquina ejecutándose en la memoria» creado «a partir del código fuente» de un programa (cápsula UF1_2, p.4). Usar estas tres formulaciones en las definiciones.
- **Ampliación.** Hilo, concurrencia y paralelismo. El curso solo tiene la diapositiva «Diferencia entre procesos e hilos de ejecución» (cápsula UF1_2, p.6), sin texto. Explicarlas sin marca ni referencia al curso (AGENTS.md).
- **Secciones.** Del archivo a la memoria · Un programa, dos procesos · Hilos de un proceso · Concurrencia y paralelismo · La búsqueda de P1.
- **Ejemplo.** Abrir con el móvil de P1. Dos procesos del mismo archivo: P1 y P2 abren la aplicación. Descarga de vídeo y reproducción de audio como dos hilos del mismo proceso. Tabla de tres registros (P1 T1E1 1200 s, P1 T1E2 480 s, P2 T1E2 900 s). La búsqueda desde el final descarta el 3 (P2) y elige el 2. Explicar por qué el registro 3, el más reciente, no sirve a P1. Bloque: tabla, sin código.
- **Figura.** draw.io (`figuras/carga-programa.drawio`), diagrama de flujo de izquierda a derecha: almacenamiento → cargador → memoria principal → proceso A y proceso B, con el hilo de descarga y el hilo de audio dentro de A. Pie: un archivo, dos procesos, hilos que comparten los recursos de su proceso.
- **Gráfico.** Línea de tiempo en draw.io (`figuras/concurrencia-nucleos.drawio`) con un carril por hilo (descarga, audio) y dos bloques: un núcleo con tramos alternos de 2 s (descarga 0–2, audio 2–4, descarga 4–6, audio 6–8) y dos núcleos con tramos simultáneos 0–8. Duraciones ilustrativas: declararlo en el pie. Pie: concurrencia = progreso intercalado; paralelismo = ejecución a la vez.
- **Comprobación.** Con otro par de perfiles, explicar qué registro elige la búsqueda y por qué ignora el más reciente. Dado un navegador con tres pestañas, nombrar procesos e hilos y decir si hay paralelismo con un núcleo.

## 1.2 · Código fuente, código objeto y código ejecutable; tecnologías de virtualización

- **Términos.** **código fuente** `def-codigo-fuente`, **código objeto** `def-codigo-objeto`, **código ejecutable** `def-codigo-ejecutable`, **compilador** `def-compilador`, **ensamblador** `def-ensamblador`, **enlazador** `def-enlazador`, **biblioteca** `def-biblioteca`, **intérprete** `def-interprete`, **bytecode** `def-bytecode`, **máquina virtual de Java (JVM)** `def-jvm`, **compilación en tiempo de ejecución (JIT)** `def-compilacion-jit`, **máquina virtual de sistema** `def-maquina-virtual-sistema`, **JDK** `def-jdk`. Enlazar `def-programa` (1.1).
- **Fuente del curso.** Tres formas de ejecución, con los nombres del curso: lenguajes **compilados**, **interpretados** y **virtuales** (bytecode) (NF1 PDF p.10). La compilación son dos programas: el compilador y el enlazador (NF1 PDF p.11). Fases del compilador: análisis lexicográfico, análisis sintáctico-semántico, generación de código intermedio, optimización de código, generación de código; después el enlazador de librerías (NF1 PDF pp.11–12). La ruta nativa no tiene etapa de ensamblador. `def-ensamblador` queda para el lenguaje ensamblador de 1.3.
- **Ampliación.** JIT (compilación en tiempo de ejecución) y máquina virtual de sistema. Ampliación: no está en el material del curso.
- **Secciones.** Tres tipos de código · Ruta compilada · Ruta interpretada · Ruta virtual (Java) · JVM y máquina virtual de sistema · Qué se distribuye.
- **Ejemplo.** Una misma función (la búsqueda de 1.6) por tres rutas. Ruta de lenguajes compilados: fuente → compilador (cinco fases) → objeto → enlazador (+ bibliotecas) → ejecutable → carga. Ruta de lenguajes interpretados: fuente → intérprete → ejecución línea a línea. Ruta de lenguajes virtuales (Java): `.java` → `javac` → `.class` (bytecode) → JVM (interpreta; la compilación de los fragmentos calientes es ampliación). Tabla de distribución: nativo (ejecutable por sistema y arquitectura), Java (`.class` o JAR + JVM instalada). Bloque Bash corto: `javac Suma.java` y `java Suma`. Salida: nombre del archivo, sin tamaño (se mide en 1.6).
- **Figura.** draw.io (`figuras/compilacion-carriles.drawio`), diagrama de flujo de arriba abajo con tres carriles (compilada, interpretada, virtual con Java). Nodos: archivo en rectángulo, herramienta en rombo o rotulado, destino en cilindro. Pie: quién transforma cada entrada y quién ejecuta el resultado.
- **Gráfico.** Ninguno. No hay datos medibles: el tema describe rutas.
- **Comprobación.** Responder la pregunta 2 del examen (rol de la JVM, por qué no basta con copiar el fuente, comparación con el ejecutable nativo) con otra aplicación. Decir qué necesita cada destino para ejecutar.

## 1.3 · Tipo de lenguajes de programación. Paradigmas

- **Términos.** **nivel de abstracción** `def-nivel-abstraccion`, **lenguaje máquina** `def-lenguaje-maquina`, **lenguaje ensamblador** `def-lenguaje-ensamblador`, **lenguaje de alto nivel** `def-lenguaje-alto-nivel`, **paradigma** `def-paradigma`, **programación imperativa** `def-programacion-imperativa`, **programación procedimental** `def-programacion-procedimental`, **programación orientada a objetos** `def-programacion-oo`, **programación funcional** `def-programacion-funcional`, **programación declarativa** `def-programacion-declarativa`, **programación lógica** `def-programacion-logica`, **lenguaje de cuarta generación** `def-lenguaje-4g`. Enlazar `def-compilador` e `def-interprete` (1.2).
- **Fuente del curso.** Niveles: lenguajes de bajo, medio y alto nivel (NF1 PDF p.9) y cinco generaciones (NF1 PDF p.9): 1.ª código máquina; 2.ª ensamblador; 3.ª la gran mayoría de los lenguajes de alto nivel actuales; 4.ª lenguajes de propósito específico; 5.ª lenguajes naturales. Forma de ejecución: compilados, interpretados, virtuales (NF1 PDF p.10). Paradigmas: imperativo, declarativo, procedimental, orientado a objetos, funcional y lógico (NF1 PDF p.10). Agrupación de la cápsula UF1_4 (pp.2 y 4–10): declarativa = funcional + lógica; imperativa = estructurada + orientada a objetos + orientada a eventos + orientada a aspectos. Un lenguaje puede usar varios paradigmas (cápsula UF1_4, p.3).
- **Secciones.** Tres ejes · Niveles de abstracción · Paradigmas · Forma de ejecución.
- **Ejemplo.** Generaciones: la suma `c = a + b` en código máquina x86, ensamblador, Java y SQL (cuarta generación), en una figura draw.io de 2 × 2 bloques de código (`figuras/generaciones.drawio`). Paradigmas: un bloque por paradigma del curso con el mismo problema: sumar los minutos de las sesiones de 10 o más (8, 12, 20, 5, 15, 10, 18, 8 → 75). Imperativo, procedimental, orientado a objetos y funcional en Java; declarativo en SQL; lógico en Prolog. Ejecutar cada bloque.
- **Figura.** `figuras/generaciones.drawio`.
- **Gráfico.** Ninguno.
- **Comprobación.** Clasificar un lenguaje y una herramienta (p. ej. Python y SQL) por los tres ejes y justificar sin deducir velocidad.

## 1.4 · Características de los lenguajes más difundidos

- **Términos.** **clase** `def-clase`, **instancia** `def-instancia`, **herencia** `def-herencia`. Nombrar la protección del estado sin definir encapsulación: RA5 · 5.2 la define. Enlazar `def-paradigma` y `def-programacion-oo` (1.3).
- **Secciones.** Java, C y Python · Clase e instancia · Estado propio y operación compartida · Herencia.
- **Ejemplo.** Clase `Perfil` con dos instancias, P1 y P2. Cada instancia protege su posición. Ambas comparten la operación de guardar y leer. Herencia: `Episodio` y `Pelicula` especializan un contenido. Bloque Java de ≤15 líneas, sin `Reproduccion` ni catálogo. Resultado: `P1 480` y `P2 900` (medir con la ejecución). Tabla comparativa Java, C, Python (tipado, ejecución, gestión de memoria) sin cifras de velocidad.
- **Figura.** draw.io (`figuras/clase-instancia.drawio`), de arriba abajo: nodo `Perfil` con dos flechas «instancia de» hacia `P1` y `P2`; segundo bloque `Contenido` con flechas «es un» desde `Episodio` y `Pelicula`. Pie: no es UML completo, queda para 5.1.
- **Gráfico.** Ninguno. No hay serie ni umbral.
- **Comprobación.** Crear otra clase con dos instancias y mostrar que cambiar una no cambia la otra. Explicar herencia con otro par de tipos.

## 1.5 · Fases del desarrollo de una aplicación

- **Términos.** **necesidad** `def-necesidad`, **requisito** `def-requisito`, **requisito funcional** `def-requisito-funcional`, **requisito de calidad** `def-requisito-calidad`, **criterio de aceptación** `def-criterio-aceptacion`, **análisis** `def-analisis`, **diseño de software** `def-diseno-software`, **codificación** `def-codificacion`, **documentación** `def-documentacion`, **explotación** `def-explotacion`, **informe ERS** (Especificación de Requisitos del Sistema) `def-ers`, **cuaderno de carga** `def-cuaderno-carga`, **mantenimiento** `def-mantenimiento`, **ciclo de vida** `def-ciclo-vida`. El curso fija siete fases en este orden: análisis, diseño, codificación, pruebas, documentación, explotación, mantenimiento (NF1 PDF pp.13–14). El despliegue no es fase aparte: `def-despliegue` se define dentro de explotación («se implementa el software en el sistema elegido», NF1 PDF p.14). Las pruebas llevan una fila corta (confirman que la codificación es correcta y que el software hace lo que debe, NF1 PDF p.14); el detalle queda en RA3: enlazar a 3.1.
- **Fuente del curso.** Análisis: entrevista al cliente e informe ERS con diagrama de clases o entidad/relación (NF1 PDF p.13). Diseño: diagramas de casos de uso y de secuencia, formato de entrada y salida, estructuras de datos y división modular; con todo ello se obtiene el cuaderno de carga (NF1 PDF p.13). Codificación: traducir el cuaderno de carga al lenguaje elegido (NF1 PDF p.13). Roles (NF1 PDF p.15): analista de sistemas (análisis); diseñador de software (diseño); analista programador (diseño y codificación); programador (codificación); arquitecto de software (análisis, diseño, documentación y explotación). El curso no asigna rol a pruebas, documentación, explotación ni mantenimiento: dejar la celda como «sin rol fijo en el curso». Los roles no son rígidos (NF1 PDF p.15).
- **Secciones.** De la petición al requisito · Criterio de aceptación · Fases, rol y producto · Un cambio del umbral · Necesidad y decisión técnica.
- **Ejemplo.** Petición: «quiero seguir viendo donde lo dejé». Reanudar por perfil es una función. Otra regla funcional determina que al llegar al 95 % (`posición × 100 ≥ duración × 95`, enteros de 64 bits, 1140 s en 1200 s) se ofrece el siguiente. El objetivo de calidad exige responder en 2 s como máximo con 1000 consultas simultáneas. Criterio de aceptación: dos perfiles, un episodio; P1 08:00 y P2 15:00 tras cambiar de dispositivo. Tabla de fases con rol y producto, de análisis a mantenimiento, solo con lo que da el curso (producto: ERS en análisis, cuaderno de carga en diseño, código fuente en codificación). Una columna «entrada» o «responsable» más allá de esto es ampliación: Ampliación: no está en el material del curso. Cambio: pasar el umbral de 95 % a 90 % (60 s antes, 1080 s), revisar el requisito y el diseño. Decisión técnica separada: guardar en servidor. Resultado: tabla de variantes con T1E2 en 1139 s → 18:59 y en 1140 s → T2E1 00:00.
- **Figura.** draw.io (`figuras/fases-ciclo-vida.drawio`), diagrama de flujo de las siete fases con el rol del curso donde exista. Pie: cada flecha lleva el producto de la fase.
- **Gráfico.** Ninguno. Las fuentes no dan datos del coste del cambio.
- **Comprobación.** Responder la pregunta 1 del examen (reservas de aulas): separar necesidades de decisiones técnicas, nombrar productos y quién valida. Derivar un criterio de aceptación para otro requisito.

## 1.6 · Proceso de obtención de código ejecutable a partir del código fuente; herramientas implicadas

- **Términos.** **archivo `.class`** `def-archivo-class`, **código de operación** `def-codigo-operacion`, **desensamblado** `def-desensamblado`, **calentamiento** `def-calentamiento`, **tamaño de entrada** `def-tamano-entrada`. Enlazar `def-jdk`, `def-bytecode` (1.2).
- **Secciones.** Comprobar que dos programas dan la misma salida · Medir el tamaño con wc, grep y javap · Medir el tiempo con System.nanoTime · Crecimiento del coste con el tamaño de entrada.
- **Ejemplo.** La aplicación descarga el historial de un perfil como texto, una línea `episodio;posición` por registro. El dato que se guarda y se consulta no exige búsqueda: no usar recorridos inventados.
  - `ExportarConcatenacion.java`: `static String exportar(String[] episodios, int[] posiciones)` une cada línea con `+`.
  - `ExportarBuilder.java`: misma firma con `StringBuilder.append` y `toString`.
  - `main` igual en las dos: genera n registros (5000 por defecto, o el argumento), mide `exportar` con `System.nanoTime()` e imprime `caracteres:` y `ns:`.
  - Medido con OpenJDK 21.0.13.1 en un Intel Core i5-9500T: 1622 y 1767 bytes; 24 y 25 líneas no vacías; 21 y 29 instrucciones en `exportar`; medias de diez ejecuciones 62 919 966,8 y 1 806 362,8 ns. Con 3 registros, unos 10 millones de ns frente a 30 000 (calentamiento de `invokedynamic`).
  - Fuentes y medidas en el directorio de trabajo de la sesión (`java/exportar`); el script de la figura es `figs/escala.py`.
- **Figura.** Gráfico de líneas en draw.io (`figuras/escala-exportar.drawio`): x registros (1000 a 32 000), y millones de ns, mediana de cinco ejecuciones por tamaño. Pie: al duplicar de 16 000 a 32 000, 3,2 veces frente a 1,6 veces.
- **Comprobación.** Explicar por qué más líneas e instrucciones no implican más tiempo. Predecir el tiempo de `ExportarConcatenacion` con 64 000 registros.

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
- 1.6 · línea (draw.io, `figuras/escala-exportar.drawio`) · x: registros (1000 a 32 000); y: millones de ns · series `ExportarConcatenacion` y `ExportarBuilder` · mediana medida.
- 1.2, 1.3, 1.4, 1.5, 1.7: ninguno, razones en cada apartado. (El gráfico de las ocho sesiones es de 2.3.)

## Evaluación

| Pregunta o criterio | Apartados | Criterio |
|---|---|---|
| Examen 1 · 2,5 | 1.5 y 1.7 | Clasifica lo que se decide antes de programar. Relaciona necesidades con requisitos verificables y decisiones técnicas con modelos. Identifica quién valida cada resultado. |
| Examen 2 · 2 | 1.2 | Reconstruye ambas rutas de distribución. Explica qué falta para ejecutar un fuente y qué compatibilidad exige cada destino. |
| Actividad 1 · «Se compila adecuadamente el código fuente de una aplicación y se verifica el resultado» | 1.6 | Dos compilaciones y la comprobación de la misma salida. |
| Actividad 1 · «Se analiza el código fuente de la aplicación y se reconoce la estructura del mismo» | 1.6 (y 1.2) | Identifica en el código de cada versión la clase, el método, el bucle y la condición. Relaciona esa estructura con el trabajo de cada versión. Fuente: enunciado de la Actividad 1 (RA1), p.3. |
| Actividad 1 a y b | 1.6 | Dos compilaciones, tamaños en bytes y recuentos de líneas no vacías. |
| Actividad 1 c y d | 1.6 | Dos desensamblados y veinte mediciones. Dos medias y la unidad antes de ordenar. |
| Actividad 1 e | 1.6 | Relaciona las cuatro mediciones con los recorridos reales. Limita la conclusión a los datos. |
| Cierre | 1.2, 1.4 | Qué significa compilar, qué hace un intérprete, qué usa la JVM, la herencia. |

## Pendiente

- Generar `build/ED.definitions.json` y comprobar que las anclas de este RA no chocan con las de RA2 a RA6.
