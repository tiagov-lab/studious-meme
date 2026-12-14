# AGENTS.md

Este repositorio contiene apuntes compartidos para repasar los exámenes finales del segundo semestre de Desarrollo de Aplicaciones Multiplataforma (DAM). Los exámenes son prácticos.

## Función del agente

- Escribe y revisa los apuntes con el equipo. Sigue el formato que se indica en este archivo.
- Añade las reglas o los ejemplos que falten si el material del curso los respalda. Marca con una línea `TODO:` lo que quede por revisar.
- Marca el texto dudoso con una línea `TODO:` y consérvalo para su revisión.

## Estructura

- Usa los módulos `BD`, `ED`, `DASP` y `LMSGI`.
- Usa la ruta `<MÓDULO>/NF<n>/RA<n> - <nombre>/<n.m> - <tema>.md`.
- Cada carpeta de RA tiene un archivo de resumen con el nombre `RA<n> - <nombre>.md`.
- En `DASP` y `LMSGI` hay un solo archivo por RA. No crees archivos por tema.
- No cambies el nombre ni la ubicación de los archivos. Usa nombres nuevos cortos para respetar el límite de longitud de las rutas en Windows.

## Idioma

- Escribe el texto en español.
- Conserva las palabras clave técnicas tal como aparecen en el curso (`SELECT`, `GROUP BY` y `JOIN`).
- Indica el lenguaje de cada bloque de código delimitado.

## Formato de los apuntes

Cada apunte de tema sirve como guía de estudio. Después de leerlo, el lector puede superar una autoevaluación sobre el tema.

- Puedes usar párrafos cortos. Usa viñetas para las listas.
- Define cada término nuevo en el texto la primera vez que aparezca. Escribe el término en negrita con el formato `**Término**: definición en una frase.`
- Si otro apunte ya define el término, enlaza a ese apunte con un enlace relativo de Markdown. Por ejemplo, `[Consultas de resumen](../RA3 - Consultas de datos/3.3 - Consultas de resumen.md)`. No repitas la definición.
- Cada vez que menciones código, incluye un bloque con un ejemplo.
- Ordena los apartados para facilitar el aprendizaje.
- Termina cada apunte con un apartado `## Autoevaluación`.
  - Incluye de 3 a 5 preguntas prácticas.
  - Oculta las respuestas en un bloque `<details>`.

### Archivo de resumen del RA

- Incluye un índice de temas con enlaces relativos.
- Resume cada tema en 2 o 3 líneas.
- No copies los detalles de los apuntes de cada tema.

### RA con un solo archivo (DASP y LMSGI)

- Usa un encabezado de nivel `##` por tema.
- Aplica el formato de los apuntes de tema a cada apartado e incluye su propia `Autoevaluación`.

## Lenguajes y dialectos

- En `BD`, usa MySQL/MariaDB por defecto.
- En los apuntes 4.4 y 4.5 de `BD` y en todo el RA5, usa T-SQL.
- En el RA7 de `BD` (NoSQL), usa MongoDB.
- En `ED`, usa Java y JUnit para las pruebas. En los apuntes 4.3 y 4.4, pon los comandos de Git en bloques `bash`.
- En `LMSGI`, usa XML, XSD, XSLT, XPath y JSON. Usa también HTML, CSS y JavaScript cuando el RA los requiera.

## Diagramas

- En `ED`, usa bloques Mermaid para los diagramas UML de clases, secuencia, casos de uso, actividad y estados.
- Añade un pie de una línea a cada diagrama.
- Para generar el PDF, `mmdc` convierte cada bloque Mermaid a SVG.

## Generación de los PDF

El script genera un PDF por módulo a partir de los apuntes (`BD`, `ED`, `DASP` y `LMSGI`). No edites los archivos generados.

- Consulta los requisitos y los pasos de instalación, uso y generación en el apartado «Generar los PDFs» de `README.md`.
- Ejecuta `tools/build.py [MODULE ...]`. El script prepara los apuntes y después ejecuta `pandoc` con el escritor y el motor de Typst. La opción `--md-only` solo escribe `build/<MODULE>.md`.
- El script guarda el resultado en `dist/<MODULE>.pdf`. Git ignora `dist/`.
- Usa un estilo académico sencillo. Aplica el estilo predeterminado de Typst con texto en tipografía con remates y sin color.
- Ordena el contenido de cada PDF por módulo, NF, RA y tema. Usa el número en cada nivel.
- `mmdc` convierte cada bloque Mermaid a SVG en `build/diagrams/`. Typst inserta los archivos SVG.
- `tools/build.py` mueve las respuestas de cada bloque `<details>` a un apartado al final de su RA. Las preguntas quedan al final de su apunte.
- Las líneas `TODO:` se incluyen en el PDF. Ejecuta `tools/build.py --no-todos` para quitar las marcas actuales y las antiguas.
- Escribe los apuntes en Markdown sencillo. Usa solo elementos que Pandoc pueda convertir.
  - Encabezados y viñetas.
  - Tablas y bloques de código delimitados.
  - Enlaces, negrita y bloques `<details>`.
- Las herramientas necesarias son `typst`, `pandoc` y `mmdc`. En el equipo `thinky`, las tres están en `~/.local/bin`.
- `tools/mermaid.json` desactiva las etiquetas HTML para que Typst pueda mostrar el texto de los SVG.

## Git

- Haz commits pequeños. Haz un commit por apunte.
- Usa el formato `<MÓDULO> <RA.tema>: <cambio>`. Por ejemplo, `BD 3.3: añade un ejemplo de GROUP BY`.
