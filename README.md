# studious-meme

Apuntes para los exámenes finales del segundo semestre de DAM.

## Módulos

- `BD`: Bases de datos (MySQL, T-SQL, MongoDB).
- `ED`: Entornos de desarrollo (Java, Git, UML con Mermaid).
- `DASP`: Digitalización aplicada a los sectores productivos.
- `LMSGI`: Lenguajes de marcas y sistemas de gestión de información (XML, XSD, XSLT, XPath, JSON).

## Estructura

- `<MÓDULO>/NF<n>/RA<n> - <nombre>/<n.m> - <tema>.md`: un archivo por tema.
- Cada carpeta de RA tiene un archivo resumen con el índice de temas.
- `DASP` y `LMSGI`: un archivo por RA, con una sección `##` por tema.

## Formato de cada apunte

- Cada término nuevo se define en negrita la primera vez que aparece.
- Cada vez que se menciona código, hay un bloque de código de ejemplo.
- Al final, una sección `Autoevaluación` con preguntas prácticas y respuestas ocultas.

## PDFs

Un script genera un PDF por módulo en `dist/` (`tools/build.py`: `pandoc` + `typst`, diagramas Mermaid con `mmdc`). Las respuestas de las autoevaluaciones van al final de cada RA.

Las reglas completas para agentes están en [AGENTS.md](AGENTS.md).
