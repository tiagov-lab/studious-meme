# Especificación de NF1. Desarrollo de software e IDE

En esta especificación, «Ampliación» indica que el material del curso no trata el tema. Los apuntes no muestran esa marca, no citan el curso y no usan personajes: los perfiles son `P1` y `P2` (AGENTS.md).

## Alcance y fuentes

Redactar el RA1 y el RA2 en los dieciséis archivos existentes (catorce temas y dos resúmenes). Conservar los títulos de archivo del plan docente de MP0487. Usar la especificación del módulo (`ed.typ`) como base y el caso común «Seguir viendo». Excluir ejercicios, soluciones y tarjetas. Limitar el código a Java y JUnit. Usar Bash para la consola. Dibujar las figuras y los gráficos con draw.io (`figuras/<nombre>.drawio`, exportado a SVG con `python3 tools/export_drawio.py`, etiquetas en texto plano, Nimbus Sans, líneas finas).

- El plan docente fija los apartados 1.1 a 1.7 y 2.1 a 2.7 (plan p.8). Títulos de los bloques: NF1 «Análisis de entornos integrados de desarrollo» (plan p.6); bloque 1 «Desarrollo de software»; bloque 2 «Instalación y uso de entornos de desarrollo» (plan p.8).
- El material didáctico de NF1 (Planeta, ejemplos en Visual Studio y C#) fija los términos. Los ejemplos del curso usan Java, BlueJ y Eclipse.
- Las cápsulas UF1 1 a 6 fijan programa y proceso, pseudocódigo, paradigmas, compilación y ciclo de vida. Los tutoriales de BlueJ y de Eclipse fijan el recorrido de 2.2 a 2.5.
- La Actividad 1 y el examen de ejemplo (preguntas 1 a 3) fijan qué debe producir el lector.

- Fuera de alcance: patrones de diseño y arquitectura (NF1 PDF cap. 6, pp.16–28: patrones creacionales, estructurales, de comportamiento, antipatrones, tres capas) no están en los contenidos del plan.
- Fuera del material del curso: hilos, JIT, roles y ceremonias de Scrum, Eclipse Runnable JAR y comparar revisiones. Los apuntes los explican sin marca ni referencia al curso (AGENTS.md).

Calendario y evaluación:

- NF1 va del 29/09 al 20/10/2026. Entrega de la Actividad 1 (RA1): 20/10/2026. Notas: 03/11. Videoconferencias de NF1: 07/10 y 14/10 (17:00) (cronograma p.1).
- Cada RA = 70 % evaluación continua (EC) + 30 % examen final cuando la EC es ≥ 5. Con la EC < 5, el examen final vale el 100 % (plan pp.6–7).
- En primera convocatoria se exige ≥ 5 en el examen final de cada RA para aplicar la ponderación (plan p.6). Suspender el examen de un RA lleva a segunda convocatoria de ese RA (plan p.7).
- El curso no tiene actividad ni criterios propios para el RA2 (RA2 · evaluación).

Conflictos entre fuentes y decisión:

- El plan nombra NF1 «Análisis de entornos integrados de desarrollo». El examen lo nombra «Desarrollo de software». La carpeta dice «Desarrollo de software e IDE». Conservar la carpeta.
- El plan titula el RA2 «Instalación y uso de entornos de desarrollo». El archivo dice «Evaluación de entornos integrados de desarrollo». Conservar el archivo.
- El plan titula 1.6 «Obtención de código ejecutable». La especificación lo trata como comparación de dos versiones. Mantener el título y desarrollar la comparación dentro.
- La especificación agrupa 2.1 y 2.3 como algoritmo en la página RA1-RA2. El plan titula 2.1 «Funciones de un entorno» y 2.3 «Uso básico». Repartir: 2.1 presenta las funciones del IDE y expresa el algoritmo en pseudocódigo y diagrama de flujo. 2.3 traza el algoritmo y lo reproduce en BlueJ y Eclipse.
- El examen de ejemplo da 10 puntos a NF1 con las preguntas 1 a 3 (2,5 + 2 + 5,5). La pregunta 4 (IDE, 2 puntos) figura en NF2. El plan trata el IDE en RA2. Mantener el IDE en RA2.
- Las notas de cierre dan dos preguntas de 5 puntos por RA. El modelo da 30 puntos en diez preguntas. No deducir la distribución del examen.
- La Actividad 1 pide `javac`, `javap -c` y diez ejecuciones por versión. Las dos versiones no existen en la carpeta del caso. Pendiente: escribir `Busqueda` completa y `Busqueda` desde el final con la misma salida, y verificarlas en el JDK elegido.
- La especificación del módulo pide Mermaid. El repositorio usa draw.io para las figuras y los gráficos: decisión del autor (17-12-2026).

## Caso y conocimientos previos

No hay conocimientos previos. El RA1 entrega al RA2 el requisito, los dos programas con la misma salida y las reglas del 95 %. El RA2 entrega al NF2 la traza con los resultados esperados, el proyecto en dos entornos y la secuencia de construcción. El RA3 añade a esa secuencia la ejecución de pruebas.

La serie tiene dos temporadas de dos episodios. Cada episodio dura 1200 s. Los registros van del más antiguo al más reciente.

| Orden | Perfil | Episodio | Dispositivo | Posición |
|---:|---|---|---|---:|
| 1 | P1 | T1E1 | Ordenador | 1200 s · 20:00 |
| 2 | P1 | T1E2 | Ordenador | 480 s · 08:00 |
| 3 | P2 | T1E2 | Televisor | 900 s · 15:00 |

La búsqueda de P1 desde el final descarta el registro 3 y elige el 2. La búsqueda desde el principio lee los tres y conserva el 2. Ambas ofrecen T1E2 en 08:00. P2 debe ver 15:00. Un perfil nuevo no ve la serie en la fila. Distinguir esa ausencia de un episodio siguiente que empieza en 00:00.

El umbral es 1140 s (19:00). Comprobar `posición × 100 ≥ duración × 95` con enteros de 64 bits. Las variantes que usa NF1:

| Cambio | Resultado esperado |
|---|---|
| T1E2 en 1139 s | T1E2 en 18:59 |
| T1E2 en 1140 s | T2E1 en 00:00 |
| T2E2 en 1200 s | la serie sale de la fila |
| T1E2 en 1201 s | Se rechaza. Sigue en 08:00 |

Las ocho sesiones del algoritmo (minutos): 8, 12, 20, 5, 15, 10, 18, 8. Suman 96. La media real es 12. El máximo es 20. Tres sesiones duran menos de 10 minutos (la de 10 no cuenta). La media cumple el objetivo inclusivo de 12. Con 7 en la última sesión la suma es 95, la media es 11,875 y sale el mensaje alternativo. La duración de una sesión y la posición dentro del episodio son magnitudes distintas.

## Contenido por tema

- **1.1.** Definir programa y proceso con las formulaciones del curso y el caso del móvil. Hilo, concurrencia y paralelismo: ampliación. Seguir el programa del almacenamiento a la memoria. Distinguir el archivo de dos procesos que lo ejecutan. Comparar descarga de vídeo y reproducción de audio en hilos distintos. Separar concurrencia de paralelismo. Mostrar la tabla de tres registros y la búsqueda de P1. Producto: el lector explica por qué el registro 3 no sirve a P1.
- **1.2.** Definir código fuente, objeto y ejecutable. Comparar los lenguajes compilados (compilador con sus cinco fases, objeto, enlazador, bibliotecas, carga), interpretados y virtuales (fuente, bytecode, JVM). Distinguir interpretación y compilación en tiempo de ejecución (JIT: ampliación). Separar la JVM de una máquina virtual de sistema. Indicar qué se distribuye y qué exige cada destino. Producto: responder la pregunta 2 del examen.
- **1.3.** Separar nivel de abstracción, paradigma y forma de ejecución. Comparar bajo, medio y alto nivel y las cinco generaciones por esfuerzo, control y portabilidad. Nombrar los paradigmas del curso (imperativo, declarativo, procedimental, orientado a objetos, funcional, lógico). Contrastar el cálculo por pasos con objetos que tienen responsabilidades. Incluir la alternativa declarativa.
- **1.4.** Situar Java frente a C y Python sin deducir la velocidad del lenguaje. Presentar clase e instancia con los perfiles de P1 y P2: cada uno protege su estado y comparte la operación. Explicar la herencia. Reservar la notación completa para el RA5.
- **1.5.** Partir de «quiero seguir viendo donde lo dejé». Clasificar la reanudación por perfil y la elección al llegar al 95 % como requisitos funcionales. Medir la calidad con un máximo de 2 s por respuesta para 1000 consultas simultáneas. Asociar un criterio de aceptación: dos perfiles, un episodio, cada uno conserva su posición. Seguir las siete fases del curso (análisis, diseño, codificación, pruebas, documentación, explotación, mantenimiento) con el rol y el producto que da el curso (ERS, cuaderno de carga; analista, diseñador, analista programador, programador, arquitecto). Seguir un cambio del umbral hasta la revisión del requisito. Separar la elección técnica (guardar en servidor). Producto: responder la pregunta 1 del examen con otro caso.
- **1.6.** Comparar dos búsquedas de la última reproducción del perfil: una recorre todo el historial, otra busca desde el final. Fijar la entrada y comprobar las salidas antes del tiempo. Registrar la versión del JDK. Mostrar las cuatro evidencias de la tabla de la especificación: compilación con `javac` y archivos nuevos, bytes de cada `.class` y líneas no vacías, `javap -c` con el recuento por código de operación, diez ejecuciones en nanosegundos con su media. Concluir con las cuatro magnitudes. Comparar después la búsqueda lineal con la búsqueda binaria en el catálogo ordenado de la serie (claves 101, 102, 201, 202): contar comparaciones con n de 4 a 1024. Explicar por qué el historial, ordenado por guardado y no por perfil, solo admite la búsqueda lineal. Distinguir instrucciones presentes de ejecutadas. Explicar tamaño de entrada y calentamiento. Con un perfil ausente ambas recorren todo. Producto: la conclusión de la Actividad 1 e.
- **1.7.** Comparar el coste de introducir el cambio del umbral en cascada y en entrega incremental. Presentar los modelos y metodologías del curso (cascada, en V, iterativo, incremental, espiral, componentes, prototipos, RAD; Scrum, Kanban, XP, RUP). En Scrum (roles y ceremonias: ampliación) nombrar quién prioriza, qué entra en la iteración y cómo se revisa el incremento. Distinguir revisión del producto y retrospectiva. Cerrar con quién valida cada resultado (pregunta 1 del examen).
- **2.1.** Definir algoritmo, pseudocódigo y diagrama de flujo. Trazar la búsqueda de P1 y la decisión del 95 %: secuencia, selección y repetición. Con las ocho sesiones: índice, contador y suma separados, máximo inicializado con la primera duración y procesada una vez, comparación estricta (menor que 10) por lectura, comparación inclusiva sobre la media (al menos 12), división tras el bucle, ambos mensajes. Escribir en pseudocódigo la búsqueda lineal y la binaria sobre el catálogo ordenado. Dibujar el flujo con inicio y fin, entrada y salida, proceso, decisión y retorno, ramas rotuladas. Presentar también la tabla de cuatro funciones del IDE: navegar a la declaración, compilar y abrir el primer diagnóstico, detener el bucle e inspeccionar el estado, comparar dos revisiones (esta última, ampliación: ver 4.4). Fuentes de algoritmo, pseudocódigo y diagrama de flujo: cápsula UF1_3 y `Ejercicios_Algoritmica_Resueltos.pdf`. Producto: pregunta 3 y pregunta 4 del examen.
- **2.2.** Instalar y comprobar el JDK. Verificar la versión activa en consola (`java -version`, `javac -version`) y la del proyecto. Instalar BlueJ y Eclipse desde su web oficial. Distinguir carpeta de fuentes, paquete y directorio de salida.
- **2.3.** Trazar la búsqueda binaria de 2.1 sobre el catálogo (claves 201 y 301). Trazar el algoritmo de 2.1 con una fila por vuelta para las ocho sesiones. Incluir la igualdad del 10 y del 12, la última lectura y el caso de cero coincidencias. Abrir fuentes existentes y crear una clase en ambos entornos. En BlueJ crear una instancia en el banco de objetos y consultar la posición de P1 (480). En Eclipse localizar el proyecto en el espacio de trabajo, ejecutar el punto de entrada y leer la consola. Comparar la exploración de un objeto con el seguimiento de llamadas. Usar la traza de 2.1 para comprobar que ambos dan el mismo resultado.
- **2.4.** Separar tema visual, estilo compartido y extensión funcional. Documentar cómo activar un complemento y comprobar su efecto. Indicar qué configuración requiere el equipo.
- **2.5.** Modificar el código con autocompletado y formato. Mostrar la edición asistida de una línea del reproductor y su diagnóstico.
- **2.6.** Generar las clases en ambos entornos. Distinguir clase compilada, archivo JAR ejecutable y binario nativo. Verificar la clase principal y las dependencias en un directorio limpio. Ejecutar con `java -jar` y mostrar el diagnóstico por dependencia ausente. Producto: pregunta 2 del examen.
- **2.7.** Automatizar una compilación limpia y el empaquetado con una orden de Bash. Indicar qué paso falla si falta un archivo. Mostrar entradas y archivos generados. Dejar la ejecución de pruebas al RA3.

## Gráficos

Usar un gráfico solo cuando muestre datos que una tabla no deja ver. Dibujarlo en draw.io como gráfico de líneas, a partir de la tabla de datos que va junto al gráfico: ejes con marcas y títulos, una polilínea por serie con un marcador por valor, todas las series en el mismo panel, leyenda arriba. No usar barras. Poner etiquetas de valor solo donde no choquen. Usar un estilo sobrio, sin tintes. Usar datos medidos o de la tabla del caso. Comprobar cada punto contra la tabla. Añadir un pie que interprete el gráfico.

- **1.6.** Dibujar las diez ejecuciones de cada versión como dos líneas (eje x: ejecución 1 a 10; eje y: nanosegundos). Cada ejecución arranca una JVM nueva: no suponer calentamiento acumulado. El gráfico muestra la dispersión de cada serie. Usar solo valores medidos.
- **1.6.** Dibujar las comparaciones en el peor caso de la búsqueda lineal y la binaria (eje x: n de 4 a 1024; eje y: comparaciones). Contarlas con el programa y comprobarlas con n y ⌊log₂ n⌋ + 1.
- **1.1.** Mostrar la concurrencia de descarga y reproducción con una línea de tiempo en draw.io (`figuras/concurrencia-nucleos.drawio`) con un carril por hilo (dos carriles). Contrastar un núcleo (tramos alternos) con dos núcleos (tramos simultáneos). Indicar que las duraciones son ilustrativas.
- **2.3.** Dibujar las ocho sesiones como una línea (eje x: sesión 1 a 8; eje y: minutos). Añadir el umbral de 10 minutos y la media de 12 como dos líneas horizontales. El lector debe contar en el gráfico las tres sesiones por debajo de 10 y comprobar el resultado con la traza.
- No añadir gráficos a 1.5 y 1.7. Las fuentes no dan datos del coste del cambio.

## Evaluación

| Pregunta o criterio | Apartados | Pide |
|---|---|---|
| Examen 1 · 2,5 | 1.5 y 1.7 | Clasificar necesidades y decisiones técnicas. Nombrar quién valida. |
| Examen 2 · 2 | 1.2 y 2.6 | Reconstruir ambas rutas de distribución y la compatibilidad de cada destino. |
| Examen 3 · 5,5 | 2.1 y 2.3 | Ocho entradas, media, máximo, recuento, mensaje inclusivo, variables y traza. |
| Actividad 1 · «Se analiza el código fuente… y se reconoce la estructura del mismo» | 1.6 | Reconocer clase, método, bucle y condición en ambas versiones. |
| Actividad 1 a y b | 1.6 | Dos compilaciones, bytes y líneas no vacías. |
| Actividad 1 c y d | 1.6 | Dos desensamblados, veinte mediciones, medias y unidad. |
| Actividad 1 e | 1.6 | Relacionar las cuatro magnitudes. Limitar la conclusión a los datos. |

Las preguntas del cierre «imperdonables» exigen decir qué significa compilar, qué hace un intérprete, qué usa la JVM, la herencia y las diferencias entre Eclipse y BlueJ. Cubrirlas en 1.2, 1.4 y 2.3.

## Criterios de entrega

- Abrir cada RA con un resumen breve. Definir cada término nuevo una vez, en negrita y con ancla única. Enlazar la web oficial de cada herramienta en su primera mención.
- Presentar el problema antes del código o la tabla. Mostrar los datos suficientes para verificar el resultado. Distinguir salidas medidas de salidas ilustrativas.
- Ejecutar los bloques Java y Bash nuevos. Registrar la versión del JDK. Pendiente: verificar los comandos de BlueJ y Eclipse con las versiones instaladas.
- Revisar la prosa con `vendor/claudisms.md` y las normas de `style.md`. Generar ED con `python3 tools/build.py ED`. Revisar índice, enlaces, figuras y anchura de tablas.
- Pendiente: generar el registro de definiciones de ED antes de redactar y fijar las anclas compartidas entre RA1 y RA2.
