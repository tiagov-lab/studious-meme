# Especificación de RA4. Optimización de código

## Alcance

Redactar ocho archivos: resumen, 4.1, 4.2, 4.3, 4.4 y 4.4.1 a 4.4.3. Conservar los nombres de archivo y los H1 de los marcadores (el H1 del resumen es «RA4 - Optimización y documentación»). Tras el RA, el lector debe poder extraer un método común con pruebas de límite, leer un aviso de análisis, trabajar con tres ramas, resolver un conflicto, revertir un cambio publicado, documentar con Javadoc y leer un registro de integración continua. Quedan fuera los patrones de diseño, las pruebas de rendimiento y el despliegue.

## Entradas y salidas

| Entrada | Origen | Se usa en |
|---|---|---|
| Regla del 95 %: `posicion * 100 >= duracion * 95`, enteros de 64 bits | Caso común, 1.1 | 4.1 |
| Límites 1139, 1140 y 1141 s con episodios de 1200 s | RA3, 3.4 | 4.1 |
| Definición de prueba unitaria y aserción (`def-prueba-unitaria`) | RA3, 3.5 | 4.1 |
| Prueba de regresión (`def-prueba-de-regresion`) | RA3, 3.2 y 3.3 | 4.1, 4.4.3 |
| Desarrollo dirigido por pruebas (`def-tdd`) | RA3, 3.5 | 4.1 |
| Secuencia de compilación limpia y empaquetado | RA1, 2.6 y 2.7 | 4.4.3 |
| Corrección `leer(perfil, episodio)` en `Reproductor.java` | RA3, 3.5 | 4.3, 4.4.1 |
| Eclipse como IDE | RA2 | 4.1, 4.4 |

| Salida | Apartado | Lo usa |
|---|---|---|
| `ContenidoReproducible.alcanzaUmbral(long)` probado | 4.1 | RA5, 5.x (clases) |
| `Perfil`, `Reproduccion`, `ContenidoReproducible`, `Episodio`, `Pelicula` | 4.1 | RA5 |
| Historial de decisiones en Git | 4.3 y 4.4.1 | RA5 (versión revisada) |
| Javadoc de `ContenidoReproducible` | 4.4.2 | RA5 y RA6 |

## Resumen del RA

- Presentar el caso: dos copias de la regla del 95 % y una de ellas con `>`.
- Enunciar el orden: probar, corregir, extraer, volver a probar, revisar, integrar.
- Indicar qué hace cada apartado: 4.1 y 4.2 cambian el código. 4.3 y 4.4 registran y comparten el cambio. 4.4.2 y 4.4.3 lo documentan y lo comprueban.
- Entregar la tabla de los tres cambios en paralelo (corrección del perfil, extracción del método, mejora «Mi lista») y cuál llega a la versión estable.

## 4.1 · Refactorización. Concepto. Limitaciones. Patrones de refactorización más usuales. Refactorización y pruebas. Herramientas de ayuda a la refactorización.

- **Términos.** **refactorización** (`def-refactorizacion`), **código duplicado** (`def-codigo-duplicado`), **mal olor** (`def-mal-olor`), **extracción de método** (`def-extraccion-de-metodo`), **efecto lateral** (`def-efecto-lateral`). Enlazar prueba unitaria (3.5), regresión (3.2) y TDD (3.5).
- **Definición del curso.** Refactorización: «transformación al software preservando su comportamiento, modificando su estructura interna para mejorarlo» (Opdyke, 1992; NF2 PDF p.5). Metáfora de los dos sombreros: añadir función y refactorizar son trabajos distintos que no se mezclan (p.6). Tabulación: sangrado que aclara el código, práctica de apoyo que no modifica código (pp.6 a 8). Malos olores: indicadores de malas prácticas, no son un problema por sí mismos (pp.14 a 15).
- **Secciones.** Qué es y qué no es (preserva el comportamiento; no corrige defectos). Los dos sombreros, la tabulación y los malos olores. Un defecto antes de extraer. Extraer el método en Eclipse. Otras operaciones. Límites y riesgos.
- **Ejemplo.** Fuente Java nueva (no existe en el caso). Escribirla y ejecutarla. Cada clase en su archivo; bloques `java`.
  - `ContenidoReproducible`: clase abstracta con `long duracion` y `abstract String ofrecerAlTerminar()`.
  - `Episodio extends ContenidoReproducible`: `boolean completo(long posicion)` con `return posicion * 100 > duracion() * 95;` (el defecto). `ofrecerAlTerminar()` devuelve «T2E1 en 00:00» para T1E2.
  - `Pelicula extends ContenidoReproducible`: `boolean completo(long posicion)` con `>=`. `ofrecerAlTerminar()` devuelve «recomendaciones». Datos derivados, no del caso: película de 6000 s, límites 5699, 5700 y 5701 s. Marcar como tales.
  - `Reproduccion(Perfil perfil, ContenidoReproducible contenido, long posicion)` con `completa()` que llama a `contenido.completo(posicion)`.
  - Mostrar las dos copias lado a lado y señalar `>` frente a `>=`.
  - Prueba `UmbralTest` (JUnit) con episodio de 1200 s: 1139 → `false`, 1140 → `true`, 1141 → `true`. Primera ejecución contra el defecto: falla 1140 con `expected: <true> but was: <false>` (medir). Productos: 113900, 114000, 114100 frente a 114000.
  - Orden: (1) prueba en rojo, (2) commit de la corrección `>=`, prueba en verde, (3) extracción. La extracción crea `alcanzaUmbral(long posicion)` en `Episodio`, la sube a `ContenidoReproducible` (Pull Up) y `Pelicula` borra su copia. Resultado: `protected final boolean alcanzaUmbral(long posicion) { return posicion * 100 >= duracion * 95; }`. `completo` de ambos tipos llama a ese método. `ofrecerAlTerminar` no se toca.
  - Ejecutar `UmbralTest` y `PerfilesTest` otra vez: sin fallos (medir).
  - Eclipse (describir con texto, sin captura): seleccionar la expresión, Refactor > Extract Method, nombre y visibilidad, Preview, comprobar las referencias. Revisar parámetros (`posicion`), retorno (`boolean`) y efectos laterales (ninguno: método puro).
  - Catálogo del curso, según Fowler (NF2 PDF pp.8 a 13): Extraer Método, Separar Variables Temporales, Eliminar Asignaciones a Parámetros, Mover Método, Consolidar Fragmentos Duplicados en Condicionales, Reemplazar Número Mágico con Constante Simbólica, Reemplazar Array con Objeto, Encapsular Atributo, Reemplazar SubClases por Atributos, Extraer SubClase y Extraer Clase. Una frase por operación con el mismo código, al menos: Extraer Método (la extracción del caso), Mover Método (`alcanzaUmbral` a la superclase), Reemplazar Número Mágico (el `95` como constante), Encapsular Atributo (`duracion` privado con acceso).
  - Herramientas del IDE (NF2 PDF p.17): Renombrar, Extraer método, Encapsular campo, Extraer interfaz, Promocionar variable local a parámetro, Quitar parámetros y Reordenar parámetros. Visual Studio ofrece sus refactorizaciones en pp.16 y 17; ReSharper y CodeRush son extensiones (p.17). En Eclipse: Alt + Shift + R refactoriza la palabra resaltada en todos los archivos (Tutorial Eclipse p.9).
  - Ampliación: no está en el material del curso. «Insertar en línea» y «convertir variable local en campo» no figuran en el curso: solo como ejemplo mínimo opcional.
  - Límite: el IDE no actualiza referencias externas (reflexión, texto, otros proyectos).
- **Figura.** draw.io (`figuras/clases-umbral.drawio`), forma de clase UML: `ContenidoReproducible` (abstracta, `alcanzaUmbral`), `Episodio`, `Pelicula`. Pie: antes cada subclase tenía su `completo`; después ambas heredan la regla. Sin atributos de RA5.
- **Gráfico.** Ninguno. Los tres límites caben en una tabla y la línea de 1137 a 1143 s ya está en RA3, 3.4. Enlazarla en el pie de la tabla.
- **Comprobación.** (1) Con una película de 3000 s, el lector deriva 2849, 2850 y 2851 s y el producto 285000 frente a 284999. (2) Indica qué prueba falla si `Pelicula` conserva `>`. (3) Explica por qué la corrección va en un commit aparte de la extracción.

## 4.2 · Analizadores de código

- **Términos.** (El curso no nombra ningún analizador; 4.2 es solo un tema del plan. La herramienta del ejemplo es Ampliación: no está en el material del curso.) **analizador de código** (`def-analizador-de-codigo`), **análisis estático** (`def-analisis-estatico`), **aviso de análisis** (`def-aviso-de-analisis`).
- **Secciones.** Qué analiza y qué no. Anatomía de un aviso. Estilo frente a diseño. Sospecha de coste frente a medición.
- **Ejemplo.** Código con dos copias de `completo` (antes de 4.1). Aviso modelo en un bloque `bash`: archivo `Episodio.java`, línea de `return posicion * 100 > duracion() * 95;`, regla «lógica duplicada», decisión: aceptar y extraer en 4.1. Texto exacto del aviso: medir con la herramienta elegida. Dos avisos de estilo (nombre, formato) con decisión «cambiar sin pruebas nuevas». Un aviso de coste (multiplicar dos veces) con decisión «no cambiar sin medir»: medir con `System.nanoTime` sobre 10 000 000 llamadas (medir; sin valores inventados).
- **Figura.** Ninguna.
- **Gráfico.** Ninguno. La medición produce un solo valor por variante; dos cifras caben en una tabla.
- **Comprobación.** (1) El lector clasifica un aviso nuevo como formato, nombre o diseño. (2) Redacta la decisión razonada en una línea. (3) Distingue «sospecha» de «medido».

## 4.3 · Control de versiones. Estructura de las herramientas de control de versiones.

- **Contenido del curso.** Ver 4.4: repositorio, copia de trabajo, changelog, modo exclusivo y desarrollo colaborativo (NF2 PDF pp.18 a 19). Git, GitHub, ramas, `git init` y las demás órdenes de este apartado: Ampliación, no está en el material del curso.
- **Términos.** **control de versiones** (`def-control-de-versiones`), **sistema centralizado** (`def-sistema-centralizado`), **sistema distribuido** (`def-sistema-distribuido`), **Git** (`def-git`), **GitHub** (`def-github`), **repositorio** (`def-repositorio`), **árbol de trabajo** (`def-arbol-de-trabajo`), **área de preparación** (`def-area-de-preparacion`), **confirmación** (`def-confirmacion`), **rama** (`def-rama`), **revisión** (`def-revision`). Enlazar la web oficial de Git y de GitHub en la primera mención.
- **Secciones.** Qué resuelve el control de versiones. Centralizado y distribuido. Las cuatro zonas. Primeras órdenes. Tres ramas desde una revisión.
- **Ejemplo.** Carpeta `seguirviendo` con `Inicial.java`, `Historial.java`, `Episodio.java`, `Pelicula.java` y `UmbralTest.java`. Un bloque `bash`: `git init`, `git status`, `git add .`, `git commit -m "versión inicial (C1)"`, `git log --oneline`, edición de una línea, `git diff`. Hashes y salidas: medir. Tabla de zonas: árbol de trabajo → `git add` → área de preparación → `git commit` → historial local → `git push` → remoto.
- **Figura.** draw.io (`figuras/historial-git.drawio`; commits como círculos en una línea por rama, etiquetados con el mensaje corto, fusiones como líneas que se unen; el mismo de 4.4.1, completo):
  - `C1` en `main`. Tres ramas desde `C1`: `fix-perfil` (F1 `leer(perfil)`), `extraer-umbral` (E1 pruebas, E2 corrige `>=`, E3 extrae `alcanzaUmbral`), `mi-lista` (M1 clase `MiLista`).
  - `main` fusiona `fix-perfil`, luego `extraer-umbral`, luego H1 (cambio con error) y `revert H1`. `mi-lista` termina sin fusión.
  - Pie: dos ramas llegan a la versión estable tras la revisión; `mi-lista` queda fuera. Comprobar que el diagrama se ve completo.
- **Gráfico.** Ninguno. El historial es un grafo, no una serie.
- **Comprobación.** (1) El lector sitúa un cambio en las cuatro zonas. (2) Explica por qué un clon distribuido sigue trabajando sin servidor. (3) Dibuja tres ramas para otra tarea.

## 4.4 · Repositorio. Herramientas de control de versiones. Uso integrado en el entorno de desarrollo:

- **Términos.** **EGit** (`def-egit`) con la web oficial: Ampliación, no está en el material del curso. El curso solo dice que Eclipse trae un complemento básico de Git (Tutorial Eclipse p.6). Enlazar rama y confirmación (4.3).
- **Contenido del curso (NF2 PDF pp.18 a 19).** **Repositorio**: «un servidor de archivos típico» que «recuerda todos los cambios». **Copia de trabajo**: la que está en el disco local. **Changelog** de versiones en el propio repositorio. **Modo exclusivo**: marcar el elemento antes de editarlo, para que nadie más lo cambie. **Desarrollo colaborativo**: trabajo asíncrono y simultáneo sobre el repositorio. Herramientas nombradas: Subversion con el cliente AnkhSVN en Visual Studio, y Team Foundation Server (exclusivo de Microsoft). Git es Ampliación: no está en el material del curso.
- **Secciones.** IDE y consola. Tabla de equivalencias. Qué enseña cada vista.
- **Ejemplo.** Tabla de nueve filas: acción de Eclipse → orden Bash: clonar → `git clone`; estado → `git status`; diferencias → `git diff`; preparar → `git add`; confirmar → `git commit`; cambiar de rama → `git switch`; actualizar → `git pull`; publicar → `git push`; fusionar → `git merge`. Nombres de menú de EGit: medir en Eclipse. Una frase indica que los comandos de Git no entran en el examen y son el puente con el IDE.
- **Figura.** Ninguna.
- **Gráfico.** Ninguno. La tabla es una correspondencia.
- **Comprobación.** (1) Dada una acción del IDE, el lector da la orden. (2) Dada una orden, nombra la vista. (3) Indica cuándo la consola es mejor.

## 4.4.1 · Repositorios remotos.

- **Términos.** **repositorio remoto** (`def-repositorio-remoto`), **solicitud de incorporación** (`def-solicitud-de-incorporacion`), **fusión** (`def-fusion`), **conflicto de fusión** (`def-conflicto-de-fusion`), **reversión** (`def-reversion`).
- **Secciones.** Clonar y publicar. Revisar antes de fusionar. Conflicto en la misma línea. Revertir un cambio publicado.
- **Ejemplo.** Un bloque `bash` por paso; salidas: medir. Secuencia completa:
  - `git clone <url> seguirviendo`, `git remote -v`, `git fetch`.
  - `git switch -c fix-perfil`; cambiar en `Reproductor.java` la línea `return historial.leer(dispositivo, episodio);` por `leer(perfil, episodio)`; `git commit -am "F1 leer(perfil, episodio)"`; `git push -u origin fix-perfil`.
  - `git switch main`, `git switch -c extraer-umbral main`; E1 `git add UmbralTest.java`, commit; E2 `>=` en `Episodio.java`, commit; E3 extraer `alcanzaUmbral`, commit. En E3 renombrar también el parámetro `episodio` a `idEpisodio` en `Reproductor.java`, incluida la misma línea de `leer`. `git push -u origin extraer-umbral`.
  - `git switch main`, `git switch -c mi-lista main`; M1 con `MiLista.java`; `git push -u origin mi-lista`. No se fusiona.
  - Revisión: `git log --oneline main..extraer-umbral`, `git diff main...extraer-umbral`. En GitHub la solicitud se abre con las dos primeras ramas; `mi-lista` no.
  - `git switch main`; `git merge --no-ff fix-perfil`; `git merge --no-ff extraer-umbral` → conflicto en `Reproductor.java`. Marcas: `<<<<<<< HEAD` con `leer(perfil, episodio)`, `=======`, `leer(dispositivo, idEpisodio)`, `>>>>>>> extraer-umbral`. Leer ambas intenciones: F1 cambia el argumento, E3 cambia el nombre. Resultado: `return historial.leer(perfil, idEpisodio);`. Retirar las tres marcas. Compilar y ejecutar `UmbralTest` y `PerfilesTest` (verde, medir). `git add Reproductor.java`; `git commit` con mensaje que cita la resolución.
  - `git push origin main`.
  - Cambio publicado con error H1: `git commit -am "H1 umbral al 90 %"` con `* 90` (derivado, no del caso); `git push`. 1139 s pasa a `true`: `UmbralTest` falla (medir). `git revert <hash H1>` crea un commit nuevo; `git push`; prueba en verde; `git log --oneline --graph` conserva H1 y su reversión.
- **Figura.** Ninguna (la figura `figuras/historial-git.drawio` está en 4.3). Enlazarlo.
- **Gráfico.** Ninguno.
- **Comprobación.** (1) El lector resuelve un conflicto nuevo en la línea `return posicion * 100 >= duracion * 95;`. (2) Explica por qué `revert` no reescribe el historial. (3) Indica por qué `mi-lista` no se fusiona.

## 4.4.2 · Documentación. Uso de comentarios. Alternativas.

- **Fuentes.** Tutorial BlueJ p.35 y el vídeo «Generar documentación JAVADOC» (Prepárate para las Videoconferencias, «NF2 - Generar documentacion JAVADOC.mp4»). Las etiquetas `@author`, `@since`, `@version`: Ampliación, no está en el material del curso.
- **Términos.** **comentario** (`def-comentario`), **Javadoc** (`def-javadoc`), **contrato** (`def-contrato`).
- **Secciones.** Tres formas de comentar. Etiquetas de clase y de método. Generar el HTML. Un cierre ausente.
- **Ejemplo.** Método `alcanzaUmbral(long posicion)` de `ContenidoReproducible`. Mostrar `// …`, `/* … */` y `/** … */` sobre el mismo método. Clase con `@author`, `@since 1.1` y `@version 1.1`. Método con `@param posicion segundos guardados, de 0 a duración` y `@return true si posicion * 100 >= duracion * 95`. Bloque `bash`: `javadoc -d docs -protected ContenidoReproducible.java` (medir; la clase debe ser `public`). Comprobar que la página muestra el contrato y el límite: 1140 s es `true`. Bloque `java` con `/**` sin `*/`: `javac` falla; mensaje esperado `unterminated comment` (medir).
- **Figura.** Ninguna.
- **Gráfico.** Ninguno.
- **Comprobación.** (1) El lector documenta otro método con `@param` y `@return`. (2) Indica qué comentario sobra. (3) Localiza un `*/` ausente.

## 4.4.3 · Integración continua. Herramientas.

- **Fuentes.** El curso solo tiene el tema del plan (p.9). Todo el apartado: Ampliación: no está en el material del curso.
- **Términos.** **integración continua** (`def-integracion-continua`), **registro de ejecución** (`def-registro-de-ejecucion`). Enlazar compilación limpia (2.6) y regresión (3.2).
- **Secciones.** Qué dispara la ejecución. Qué ejecuta. Leer el registro. Decidir la revisión.
- **Ejemplo.** Un `push` de `extraer-umbral` activa tres pasos en `bash`: `javac -d out *.java`, ejecución de JUnit (comando según RA3, 3.5), código de salida. Caso: la ejecución con `>` falla en `UmbralTest`; localizar el primer error en el registro; tras E2 la ejecución pasa; integrar esa revisión. Registros y duraciones: medir. No mostrar YAML (solo Java y Bash): describir el disparador en una frase.
- **Figura.** Ninguna.
- **Gráfico.** Condicional. Si se ejecutan al menos tres corridas reales: línea en draw.io (`figuras/ejecuciones-ci.drawio`), dibujada desde la tabla, eje x = número de ejecución, eje y = valor; series «duración (s)» y «pruebas superadas». Datos: medir. Comprobar cada punto contra la tabla. Sin corridas reales, ninguno.
- **Comprobación.** (1) El lector localiza el primer fallo en un registro nuevo. (2) Decide qué revisión integrar. (3) Explica qué detecta la integración continua que la prueba local no detecta.

## Gráficos

- Ninguno obligatorio. 4.1 enlaza el gráfico de RA3, 3.4 (1137 a 1143 s; defecto en 1141) en lugar de repetirlo.
- 4.4.3: condicional, con valores del registro real (ver arriba).
- 4.2: la medición de tiempo no se grafica; son dos valores.

## Evaluación

El curso no tiene actividad ni criterios de evaluación para el RA4. Las preguntas de examen salen solo del examen de muestra.

| Origen | Apartados | El lector debe poder producir |
|---|---|---|
| Pregunta 6 (2 puntos) | 4.1 y 4.2 | Identificar la extracción de método. Explicar el beneficio, el riesgo de cambiar una condición y la comprobación de todas las llamadas. |
| Pregunta 7 (3 puntos) | 4.3 a 4.4.3 | Seguir tres tareas simultáneas. Registrar y publicar cambios. Revisar antes de fusionar. Resolver un conflicto. Mantener aislado el trabajo pendiente. |

La Actividad 2 no cubre el RA4. El RA4 reutiliza 3.5 para las pruebas.

## Pendiente

- EGit: cerrado. El curso no lo usa. Eclipse solo trae un complemento básico de Git (Tutorial Eclipse p.6). EGit y los nombres de menú quedan como Ampliación (medir en Eclipse).
- Analizador (4.2): cerrado. El curso no nombra ninguno; la herramienta del ejemplo es Ampliación.
- Integración continua (4.4.3): cerrado. El curso solo tiene el tema del plan; todo el apartado es Ampliación.
- Medir todas las salidas marcadas: JUnit, `javac`, `javadoc`, `git`.
- Confirmar con RA3 las claves `def-prueba-unitaria`, `def-prueba-de-regresion` y `def-tdd` tras `python3 tools/build.py ED --md-only`.
- Decidir si 4.1 conserva la película de 6000 s (dato derivado).
