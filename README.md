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

## Generar los PDFs

Un script genera un PDF por módulo (`BD`, `ED`, `DASP`, `LMSGI`) en `dist/`.

### Requisitos

- Python 3 (solo biblioteca estándar).
- [`typst`](https://github.com/typst/typst/releases) (probado con 0.15.1).
- [`pandoc`](https://github.com/jgm/pandoc/releases) 3.1.2 o superior, con el escritor de typst (probado con 3.14).
- Node.js y [`mmdc`](https://github.com/mermaid-js/mermaid-cli) (mermaid-cli). Solo hace falta para los diagramas Mermaid. `mmdc` descarga su propio Chromium al instalarse.
- Los tres programas deben estar en el `PATH`.

### Instalación (sin sudo, en `~/.local/bin`)

```bash
# pandoc
curl -sL -o pandoc.tgz https://github.com/jgm/pandoc/releases/download/3.14/pandoc-3.14-linux-amd64.tar.gz
tar xzf pandoc.tgz && cp pandoc-3.14/bin/pandoc ~/.local/bin/

# mmdc (mermaid-cli)
npm install -g --prefix ~/.local @mermaid-js/mermaid-cli

# typst: descarga el binario de la página de releases y cópialo a ~/.local/bin/
```

### Uso

```bash
tools/build.py            # los cuatro módulos
tools/build.py BD ED      # solo los módulos indicados
tools/build.py --no-todos # PDFs sin las marcas TODO
tools/build.py --md-only  # solo escribe build/<MÓDULO>.md, sin pandoc ni typst
```

### Pasos del script

1. Recorre `<MÓDULO>/NF<n>/RA<n>`. Orden: NF, RA, tema (por número). El resumen del RA va primero.
2. Mantiene las líneas `TODO:` y las marcas antiguas equivalentes en el PDF. Con `--no-todos` las quita.
3. Mueve cada bloque `<details>` (respuestas) a una sección `Respuestas` al final de su RA.
4. Convierte cada bloque `mermaid` en un SVG con `mmdc` (`build/diagrams/`, configuración en `tools/mermaid.json`).
5. Baja el nivel de los encabezados de los temas, para que cada RA sea un capítulo.
6. Escribe `build/<MÓDULO>.md`.
7. Ejecuta `pandoc` con `--pdf-engine=typst` y escribe `dist/<MÓDULO>.pdf`.

`build/` y `dist/` no se versionan. No edites los archivos generados.

Las reglas completas para agentes están en [AGENTS.md](AGENTS.md).
