# Especificación de RA2. Evaluación de entornos integrados de desarrollo

## Alcance

Archivos: el resumen `RA2 - Evaluación de entornos integrados de desarrollo.md` (H1 «RA2 - Instalación y uso de entornos de desarrollo») y los temas 2.1 a 2.7. Tras el RA, el lector expresa un algoritmo en pseudocódigo y diagrama de flujo, lo traza a mano y reproduce el resultado en BlueJ y Eclipse. Genera un JAR ejecutable y automatiza la construcción con Bash. Fuera de alcance: pruebas con JUnit y depuración de fallos lógicos (RA3), Git (RA4), notación UML completa (RA5), exploración completa de los menús de cada IDE.

## Entradas y salidas

| Dirección | Contenido | Apartado |
|---|---|---|
| Entra de RA1 | Programa, proceso, compilador, intérprete, bytecode, JVM | 1.1, 1.2 |
| Entra de RA1 | Código fuente, objeto y ejecutable | 1.2 |
| Entra de RA1 | Clase e instancia (perfiles de Ana y Bruno) | 1.4 |
| Entra de RA1 | Requisito, regla del 95 %, dos búsquedas con la misma salida | 1.5, 1.6 |
| Sale a RA3 | Traza con los resultados esperados | 2.3 |
| Sale a RA3 | IDE, depurador, punto de interrupción, traza | 2.1 |
| Sale a RA3 | Proyecto en dos entornos y secuencia de construcción | 2.6, 2.7 |
| Sale a RA3 | Orden de construcción a la que RA3 añade las pruebas | 2.7 |

## Resumen del RA

- Presentar el caso: la búsqueda de Ana, la decisión del 95 % y las ocho sesiones de reproducción.
- Indicar el producto: una traza manual, el mismo proyecto en BlueJ y Eclipse y un JAR que corre fuera del IDE.
- Enlazar los términos de RA1 (programa, compilador, bytecode, JVM, clase, instancia) en su primera mención.
- Listar los apartados 2.1 a 2.7 con una frase por tema. Enlazar la web oficial de BlueJ, Eclipse y el JDK en su primera mención.

## 2.1 · Funciones de un entorno de desarrollo

- **Términos.** **Entorno integrado de desarrollo (IDE)** `def-ide`. **Algoritmo** `def-algoritmo`. **Pseudocódigo** `def-pseudocodigo`. **Diagrama de flujo** `def-diagrama-de-flujo`. **Traza** `def-traza`. **Acumulador** `def-acumulador`. **Contador** `def-contador`. **Depurador** `def-depurador`. **Punto de interrupción** `def-punto-de-interrupcion`. Enlazar programa y compilador a 1.1 y 1.2.
- **Fuente del curso.** Algoritmo, pseudocódigo y diagrama de flujo salen de la cápsula UF1_3 («Del pseudocódigo al código máquina»: diagrama de flujo en pp.3–6; pseudocódigo = lenguaje simplificado y cercano al humano) y de `Ejercicios_Algoritmica_Resueltos.pdf`. Citarlas como fuentes. Las funciones del IDE y la búsqueda binaria no salen de ellas.
- **Secciones.** `## Qué reúne un IDE` · `## Algoritmo, pseudocódigo y diagrama de flujo` · `## Sesiones de reproducción` · `## Cuatro funciones del IDE`.
- **Ejemplo.** Bloque `text` con el pseudocódigo de la búsqueda de Ana (secuencia, selección, repetición) y de la decisión del 95 %: `posición*100 >= duración*95`. Segundo bloque `text` con las ocho sesiones: leer ocho duraciones; `contador` (<10), `suma` y `maximo` separados; `maximo` empieza con la primera duración y esa lectura se procesa una vez; la división `suma / 8` va tras el bucle; si `media >= 12` imprimir el mensaje de objetivo cumplido, si no el alternativo. Entrada: 8, 12, 20, 5, 15, 10, 18, 8. Resultado: media 12, máximo 20, tres sesiones menores que 10, mensaje de objetivo cumplido. Texto exacto de los dos mensajes: pendiente.
- **Figura.** draw.io (`figuras/flujo-sesiones.drawio`), formas estándar de diagrama de flujo (terminal, proceso, rombo de decisión, paralelogramo de entrada/salida). Nodos: inicio, entrada de las ocho duraciones, `i = 1`, proceso de acumulación, decisión `i <= 8`, decisión `d < 10`, decisión `media >= 12`, dos salidas de mensaje, fin. Ramas rotuladas «sí» y «no». Retorno al bucle visible. Pie: cada forma indica su función; la comparación `d < 10` es estricta y `media >= 12` es inclusiva.
- **Búsqueda binaria en pseudocódigo.** Enlazar búsqueda lineal y binaria a 1.6. Escribir el pseudocódigo de las dos sobre el catálogo `{101, 102, 201, 202}`: la lineal con un índice y una salida al encontrar; la binaria con `inicio`, `fin` y `medio`, un bucle «mientras inicio ≤ fin» y tres ramas (igual, menor, mayor). Dibujar el diagrama de flujo de la binaria con las tres ramas rotuladas. Indicar la precondición: claves en orden creciente.
- **Gráfico.** Ninguno. El apartado define notaciones. El gráfico de las sesiones va en 2.3.
- **Comprobación.** (1) Con 6, 14, 10, 10 el lector escribe el pseudocódigo y obtiene contador 1. (2) Con una lista vacía el lector indica dónde falla la división. (3) El lector elige tres funciones de la tabla para un proyecto largo y justifica la cuarta.

Tabla de cuatro funciones, con acción y resultado observable:

| Necesidad | Demostración | Indicio de éxito |
|---|---|---|
| Localizar una regla entre módulos | Navegar desde `historial.leer(...)` hasta su declaración | Se abre la sobrecarga usada |
| Detectar incompatibilidades | Compilar y abrir el primer diagnóstico | El editor señala archivo y posición |
| Investigar una salida incorrecta | Detener el bucle e inspeccionar el estado | Se identifica la primera vuelta que difiere de la traza |
| Revisar trabajo compartido (Ampliación: no está en el material del curso; ver 4.4) | Abrir el historial y comparar dos revisiones | Se reconoce el cambio que alteró la regla |

## 2.2 · Instalación de un entorno de desarrollo

- **Términos.** Enlazar JDK (`def-jdk`) a 1.2. **Carpeta de fuentes** `def-carpeta-de-fuentes`. **Paquete** `def-paquete`. **Directorio de salida** `def-directorio-de-salida`. Enlazar JVM y compilador a 1.2.
- **Fuente del curso.** Entornos: BlueJ y Eclipse, con JDK (plan docente, p.2). Tutorial de BlueJ (versión 2.0.x) y tutorial de Eclipse Mars 4.5. El texto NF1 usa Visual Studio 2010 y C# en sus ejemplos (NF1 PDF p.5). La depuración de BlueJ está en su tutorial, pp.26–29.
- **Secciones.** `## Instalar y comprobar el JDK` · `## Instalar BlueJ y Eclipse` · `## Fuentes, paquete y salida`.
- **Ejemplo.** Bloque `bash`: `java -version` y `javac -version`. Las dos versiones deben coincidir. Salida: medir (versión del JDK elegido). Proyecto `Faro` con `Historial.java`, `Reproductor.java` e `Inicial.java`. Segundo bloque `bash` con `ls` de la carpeta de fuentes y del directorio de salida con los `.class`. Medir.
- **Figura.** draw.io (`figuras/paquete-compilacion.drawio`), diagrama de flujo de izquierda a derecha: carpeta de fuentes → `javac` → directorio de salida → `java`. Pie: el paquete decide la subcarpeta del `.class`. El proyecto del caso usa el paquete por defecto; el apunte lo dice.
- **Gráfico.** Ninguno. No hay datos numéricos.
- **Comprobación.** (1) El lector verifica que `javac -version` y `java -version` coinciden. (2) El lector dice dónde queda `Reproductor.class` con y sin paquete. (3) El lector nombra la versión que el proyecto selecciona en cada IDE.

## 2.3 · Uso básico de un entorno de desarrollo

- **Términos.** **Banco de objetos** `def-banco-de-objetos`. **Espacio de trabajo** `def-espacio-de-trabajo`. **Punto de entrada** `def-punto-de-entrada`. Enlazar clase e instancia a 1.4, traza, depurador y punto de interrupción a 2.1.
- **Secciones.** `## Trazar el algoritmo a mano` · `## BlueJ: instancia y banco de objetos` · `## Eclipse: espacio de trabajo y consola` · `## Objeto o llamadas`.
- **Ejemplo.** Traza con una fila por vuelta, entrada 8, 12, 20, 5, 15, 10, 18, 8. Tabla en prosa de la nota:

| Índice | Duración | Contador (<10) | Suma | Máximo |
|---:|---:|---:|---:|---:|
| 1 | 8 | 1 | 8 | 8 |
| 2 | 12 | 1 | 20 | 12 |
| 3 | 20 | 1 | 40 | 20 |
| 4 | 5 | 2 | 45 | 20 |
| 5 | 15 | 2 | 60 | 20 |
| 6 | 10 | 2 | 70 | 20 |
| 7 | 18 | 2 | 88 | 20 |
| 8 | 8 | 3 | 96 | 20 |

  Final: media 96 / 8 = 12. Como 12 >= 12, sale el mensaje de objetivo cumplido. Igualdades: la fila 6 (10 no cuenta) y la media 12 (cuenta). Variante con la última sesión en 7: filas 1 a 7 sin cambio; fila 8: duración 7, contador 3, suma 95, máximo 20; media 95 / 8 = 11,875; sale el mensaje alternativo. Cero coincidencias: sesiones 10, 12, 15 dan contador 0. Bloque `java` con `Reproductor` y `Historial` del caso. BlueJ: instancia de `Historial`, `guardar("Ana", "T1E2", 480)`, `leer("Ana", "T1E2")` devuelve 480. `Reproductor` es un `record`: crearlo pide `historial` y `dispositivo`. Eclipse: ejecutar `Inicial`, leer la consola. Salida de consola: medir. Con el defecto original `Inicial` llama `leer(dispositivo, episodio)` y obtiene 0; el apunte lo contrasta con 480 de la traza de Ana y enlaza el RA3. Ambos IDE deben dar el mismo resultado que la traza.
- **Figura.** draw.io (`figuras/bluej-eclipse.drawio`), diagrama de flujo con dos columnas: BlueJ (clase → instancia en el banco → llamada → valor) y Eclipse (proyecto en el espacio de trabajo → punto de entrada → consola). Pie: BlueJ muestra el estado de un objeto; Eclipse sigue las llamadas.
- **Traza de la búsqueda binaria.** Una fila por vuelta con `inicio`, `fin`, `medio`, `claves[medio]` y decisión.
  - Clave 201: (0, 3, 1, 102, menor → inicio 2), (2, 3, 2, 201, igual → posición 2). Dos vueltas. Siguiente episodio: posición 3, T2E2. Coincide con la variante de 1141 s en T2E1.
  - Clave 301 (ausente): (0, 3, 1, 102, menor → inicio 2), (2, 3, 2, 201, menor → inicio 3), (3, 3, 3, 202, menor → inicio 4). Sale con inicio 4 > fin 3 y devuelve −1. Tres vueltas. La lineal hace cuatro comparaciones.
  - Reproducir la traza en el depurador de Eclipse con un punto de interrupción en la comparación (depurador de BlueJ: tutorial de BlueJ, pp.26–29). Comprobar `inicio`, `fin` y `medio` en cada parada.
- **Gráfico.** Línea en draw.io (`figuras/sesiones-umbral.drawio`), dibujada desde la tabla de datos. Eje x: sesión 1 a 8. Eje y: minutos. Series: duración (8, 12, 20, 5, 15, 10, 18, 8), umbral (10 en las ocho sesiones), media (12 en las ocho). Tabla de datos al lado. Pie: tres puntos de la serie quedan por debajo del umbral (sesiones 1, 4 y 8); la sesión 6 toca el umbral y no cuenta; la media 12 toca la línea de la media y sale el mensaje inclusivo. Datos del caso. Comprobar cada punto contra la tabla.
- **Comprobación.** (1) Con 9, 11, 10, 30 el lector traza las cuatro filas y obtiene contador 1, media 15. (2) El lector crea una instancia de `Historial` en BlueJ y consulta una pareja sin guardar: 0. (3) El lector explica qué IDE explora objetos y cuál sigue llamadas. (4) Con el catálogo `{101, 102, 201, 202, 301}`, el lector traza la binaria para 150 y obtiene −1 en tres vueltas.

## 2.4 · Personalización del entorno de desarrollo: temas, estilos de codificación, módulos y extensiones, entre otros

- **Términos.** **Tema visual** `def-tema-visual`. **Estilo de codificación** `def-estilo-de-codificacion`. **Extensión** `def-extension`.
- **Secciones.** `## Tema, estilo y extensión` · `## Activar un complemento` · `## Configuración del equipo`.
- **Ejemplo.** Tabla con tres columnas: cambio, alcance (solo el aspecto, el código del equipo, la función del IDE), cómo se comprueba. Ejemplo: cambiar el tema no altera el `.class`; fijar sangría de cuatro espacios se comparte con un archivo de formato exportado; un complemento añade una función. Elegir un complemento de Eclipse y comprobar su efecto con una acción visible: medir (nombre y versión). BlueJ: ruta de preferencias y extensiones según el tutorial; verificar la versión instalada. Bloque `java`: ninguno.
- **Figura.** Ninguna.
- **Gráfico.** Ninguno. El tema es cualitativo.
- **Comprobación.** (1) El lector clasifica un cambio de color y una regla de sangría. (2) El lector activa un complemento y muestra su efecto. (3) El lector lista qué comparte con el equipo y qué guarda en su equipo.

## 2.5 · Edición de programas

- **Términos.** **Autocompletado** `def-autocompletado`. **Formato de código** `def-formato-de-codigo`. Enlazar punto de interrupción a 2.1.
- **Secciones.** `## Autocompletado` · `## Formato` · `## Diagnóstico durante la edición`.
- **Ejemplo.** Bloque `java`: `Reproductor.reanudar` con la línea `return historial.leer(dispositivo, episodio);`. El lector escribe `historial.l`, acepta `leer(String perfil, String episodio)` y el autocompletado propone los parámetros. Se cambia `dispositivo` por `perfil`. Diagnóstico de la línea con un error inducido (`historial.leer(perfil)`): mensaje exacto del compilador, medir. Formato: antes y después de aplicar el formato automático a un método con sangría irregular. Atajos de Eclipse del tutorial; en BlueJ, formato y sangría desde el editor. Verificar los atajos en la versión instalada.
- **Figura.** Ninguna.
- **Gráfico.** Ninguno. La edición no produce datos.
- **Comprobación.** (1) El lector corrige la línea para devolver 480 con Ana. (2) El lector provoca y lee un diagnóstico de firma. (3) El lector da formato a un método con sangría rota.

## 2.6 · Generación de ejecutables en distintos entornos

- **Términos.** **JAR** `def-jar`. **Clase principal** `def-clase-principal`. **Dependencia** `def-dependencia`. **Binario nativo** `def-binario-nativo`. Enlazar ejecutable a 1.2, bytecode y JVM a 1.2.
- **Secciones.** `## Clase, JAR y binario nativo` · `## Crear el JAR en BlueJ y Eclipse` · `## Ejecutar con java -jar` · `## Dependencia ausente`.
- **Ejemplo.** Bloque `bash` en directorio limpio: `java -jar faro.jar` imprime el resultado de `Inicial`. Con la clase principal sin declarar: «no main manifest attribute» (medir el texto). Con una dependencia retirada: `NoClassDefFoundError` (medir). BlueJ: Project → Create Jar File (tutorial de BlueJ, p.30). Eclipse: Export → Runnable JAR es ampliación: no está en el material del curso (el tutorial de Eclipse no lo trata); verificar con la versión instalada. Comparar los tres productos (`.class`, `.jar`, binario nativo) en una tabla por qué exige cada uno para ejecutarse (JVM, JVM más manifiesto, sistema operativo y arquitectura).
- **Figura.** draw.io (`figuras/jar-binario.drawio`), diagrama de flujo de izquierda a derecha: fuente → `javac` → clase → `jar` → JAR → `java -jar` → JVM; rama aparte: fuente → compilador nativo → binario. Pie: el JAR depende de la JVM, el binario del sistema.
- **Gráfico.** Ninguno. Los tamaños del JAR sirven de dato, pero un gráfico con dos valores no mejora la tabla.
- **Comprobación.** (1) El lector crea el JAR en ambos IDE y lo ejecuta fuera. (2) El lector provoca y lee los dos diagnósticos. (3) El lector responde la pregunta 2 del examen: qué exige cada destino.

## 2.7 · Herramientas y automatización

- **Términos.** **Compilación limpia** `def-compilacion-limpia`. **Empaquetado** `def-empaquetado`. **Código de salida** `def-codigo-de-salida`. Enlazar JAR a 2.6.
- **Secciones.** `## Pasos de la construcción` · `## Script de construcción` · `## Dónde falla` · `## Entradas y archivos generados`.
- **Ejemplo.** Bloque `bash` `construir.sh`: `set -e`, borrar `out`, `javac -d out *.java`, `jar cfe faro.jar Inicial -C out .`, `java -jar faro.jar`. Entradas: los tres `.java`. Generados: `out/*.class`, `faro.jar`. Retirar `Historial.java`: falla el paso `javac` con «cannot find symbol» (medir); el código de salida es distinto de 0. Tabla de pasos con entrada, salida y fallo. Las pruebas no entran; el apunte enlaza el RA3.
- **Figura.** draw.io (`figuras/compilacion-limpia.drawio`), diagrama de flujo de izquierda a derecha: limpiar → compilar → empaquetar → ejecutar, con el paso que falla marcado.
- **Gráfico.** Ninguno. No hay serie de datos.
- **Comprobación.** (1) El lector ejecuta el script en un directorio limpio y obtiene `faro.jar`. (2) El lector retira un archivo y nombra el paso que falla. (3) El lector añade un paso nuevo sin cambiar los anteriores.

## Gráficos

| Apartado | Tipo | Ejes | Series | Fuente |
|---|---|---|---|---|
| 2.3 | línea (draw.io, `figuras/sesiones-umbral.drawio`) | x: sesión 1 a 8; y: minutos | duración; umbral 10; media 12 | Ocho sesiones del caso |

Sin gráfico: 2.1, 2.2, 2.4, 2.5, 2.6 y 2.7 (motivo en cada apartado).

## Evaluación

| Pregunta o criterio | Apartados | Pide |
|---|---|---|
| Examen 2 · 2 | 2.6 (con 1.2) | Reconstruir ambas rutas de distribución y la compatibilidad de cada destino. |
| Examen 3 · 5,5 | 2.1 y 2.3 | Procesar ocho entradas exactas. Obtener media real, máximo y recuento bajo un umbral. Emitir un mensaje según otro umbral inclusivo. Explicar las variables y trazar las igualdades. |
| Examen 4 · 2 | 2.1 a 2.5 | Vincular tres funciones distintas a tres problemas del proyecto. Explicar el trabajo adicional que exigiría un editor sencillo. Justificar la elección del entorno. |
| Cierre | 2.3 | Diferencias entre Eclipse y BlueJ. |

El curso no tiene actividad ni criterios de evaluación propios para el RA2 (la Actividad 1 es del RA1). Las preguntas de examen del RA2 salen solo del examen de ejemplo.

## Pendiente

- Verificar los comandos y menús de BlueJ y Eclipse con las versiones instaladas (2.2 a 2.6).
- Elegir y fijar el JDK; registrar su versión y las salidas marcadas «medir».
- Fijar el texto exacto de los dos mensajes del algoritmo de las sesiones.
- Escribir `construir.sh` y ejecutarlo; medir los diagnósticos de 2.5 a 2.7.
