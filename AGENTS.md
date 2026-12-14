# AGENTS.md

Este repositorio contiene apuntes compartidos para repasar los exámenes finales del segundo semestre de Desarrollo de Aplicaciones Multiplataforma (DAM). Los exámenes son prácticos.

## Función del agente

- Escribe y revisa los apuntes con el equipo. Sigue el formato que se indica en este archivo.
- Añade las reglas o los ejemplos que falten si el material del curso los respalda. Marca con una línea `TODO:` lo que quede por revisar.
- Marca el texto dudoso con una línea `TODO:` y consérvalo para su revisión.

## Estructura

- Usa los módulos `BD`, `ED`, `DASP` y `LMSGI`.
- Usa la ruta `<MÓDULO>/NF<n> - <tema del NF>/RA<n> - <nombre>/<n.m> - <tema>.md`.
- Cada carpeta de RA tiene un archivo de resumen con el nombre `RA<n> - <nombre>.md`.
- En `DASP` y `LMSGI` hay un solo archivo por RA. No crees archivos por tema.
- No cambies el nombre ni la ubicación de los archivos. Usa nombres nuevos cortos para respetar el límite de longitud de las rutas en Windows.

## Idioma

- Escribe el texto en español.
- Conserva las palabras clave técnicas tal como aparecen en el curso (`SELECT`, `GROUP BY` y `JOIN`).
- Indica el lenguaje de cada bloque de código delimitado.

## Formato de los apuntes

Cada apunte de tema sirve como guía de estudio.

- Puedes usar párrafos cortos. Usa viñetas para las listas.
- Define cada término nuevo en el texto la primera vez que aparezca. Escribe el término en negrita con el formato `**Término**: definición en una frase.`
- Si otro apunte ya define el término, enlaza a ese apunte con un enlace relativo de Markdown. Por ejemplo, `[Consultas de resumen](../RA3 - Consultas de datos/3.3 - Consultas de resumen.md)`. No repitas la definición.
- Cada vez que menciones código, incluye un bloque con un ejemplo.
- Ordena los apartados para facilitar el aprendizaje.
- Usa un archivo por tema del currículo. Los apuntes sirven para estudiar y como referencia. El examen es sin apuntes. No añadas apéndices.
- Limita cada apunte de tema a unas 150 líneas (3 o 4 páginas de PDF).

### Estructura de un apunte de tema

Todos los módulos usan los mismos apartados, en este orden. Cada apartado es un encabezado de nivel `##`.

- `Idea clave`: obligatorio. Contiene las definiciones en negrita con el formato `**Término**: definición en una frase.`
- `Ejemplo`: opcional. Inclúyelo solo si el tema lo necesita. Muestra un caso resuelto en un bloque de código con su lenguaje.
- `Práctica`: opcional. Inclúyelo solo si el tema lo necesita. Contiene 2 ejercicios de nivel de examen, para resolver desde cero. Pon cada respuesta en un bloque `<details>`.

````markdown
## Idea clave

**Término**: definición en una frase.

## Ejemplo

```sql
SELECT ...;
```

## Práctica

1. Enunciado del ejercicio.

<details>
<summary>Respuesta</summary>

```sql
SELECT ...;
```

</details>
````

- Un tema solo de teoría no lleva bloques de código. Usa una tabla o un diagrama Mermaid como ejemplo. Escribe las preguntas de `Práctica` con respuesta corta.
- Un compañero lee cada respuesta antes del commit. No hace falta ejecutarla en un motor real. Marca con `TODO:` la respuesta dudosa.

### Archivo de resumen del RA

- Incluye un índice de temas con enlaces relativos.
- Resume cada tema en 2 o 3 líneas.
- No copies los detalles de los apuntes de cada tema.
- Define aquí el conjunto de datos del RA (un esquema o un documento XML). Los ejemplos y los ejercicios de los temas usan ese conjunto y enlazan a este archivo. No lo redefinas en los temas.

### RA con un solo archivo (DASP y LMSGI)

- Usa un encabezado de nivel `##` por tema.
- Aplica el formato de los apuntes de tema a cada apartado. Los apartados de la estructura bajan un nivel y son de nivel `###`.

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

- Consulta los requisitos y los comandos de instalación y uso en el apartado «Generar los PDFs» de `README.md`.
- El punto de entrada es `tools/build.py [MODULE ...]`.
- Git ignora `build/` y `dist/`.
- Usa un estilo académico sencillo. Aplica el estilo predeterminado de Typst con texto en tipografía con remates y sin color.
- Escribe los apuntes en Markdown sencillo. Usa solo elementos que Pandoc pueda convertir.
  - Encabezados y viñetas.
  - Tablas y bloques de código delimitados.
  - Enlaces, negrita y bloques `<details>`.
- Las herramientas necesarias son `typst`, `pandoc` y `mmdc`. En el equipo `thinky`, las tres están en `~/.local/bin`.

### Pasos del script

1. Recorre `<MÓDULO>/NF<n> - <tema del NF>/RA<n>` por módulo. Ordena los NF, RA y temas por número. Coloca el resumen de cada RA antes de sus temas.
2. Conserva las marcas `TODO:` por defecto. Si se usa `--no-todos`, quita las marcas actuales y las antiguas.
3. Mueve las respuestas de cada bloque `<details>` a un apartado `Respuestas` al final de su RA. Las preguntas quedan al final de cada apunte.
4. Convierte los bloques Mermaid a SVG en `build/diagrams/` con `mmdc`. El archivo `tools/mermaid.json` desactiva las etiquetas HTML para que Typst pueda mostrar el texto de los SVG. Con `--md-only`, el script omite la conversión a SVG.
5. Ajusta el nivel de los encabezados de los temas para que cada RA sea un capítulo.
6. Escribe `build/<MODULE>.md`.
7. Ejecuta `pandoc` con el escritor de Typst y la opción `--pdf-engine=typst` para generar `dist/<MODULE>.pdf`. Con `--md-only`, omite este paso.

## Git

- Haz commits pequeños. Haz un commit por apunte.
- Usa el formato `<MÓDULO> <RA.tema>: <cambio>`. Por ejemplo, `BD 3.3: añade un ejemplo de GROUP BY`.
