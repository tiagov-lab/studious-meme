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

### Instalación en Linux x86_64 (sin sudo, en `~/.local/bin`)

```bash
mkdir -p ~/.local/bin

# pandoc
curl -sL -o pandoc.tgz https://github.com/jgm/pandoc/releases/download/3.14/pandoc-3.14-linux-amd64.tar.gz
tar xzf pandoc.tgz && cp pandoc-3.14/bin/pandoc ~/.local/bin/

# mmdc (mermaid-cli)
npm install -g --prefix ~/.local @mermaid-js/mermaid-cli

# typst
(
  typst_tmp=$(mktemp -d) || exit 1
  trap 'rm -rf -- "$typst_tmp"' EXIT
  curl -fLSs -o "$typst_tmp/typst.tar.xz" https://github.com/typst/typst/releases/download/v0.15.1/typst-x86_64-unknown-linux-musl.tar.xz &&
    tar -xJf "$typst_tmp/typst.tar.xz" -C "$typst_tmp" &&
    install -m 755 "$typst_tmp/typst-x86_64-unknown-linux-musl/typst" ~/.local/bin/typst
)
```

### Instalación en Windows (PowerShell)

```powershell
winget install --exact --id Python.Python.3.14
winget install --exact --id Typst.Typst
winget install --exact --id JohnMacFarlane.Pandoc
winget install --exact --id OpenJS.NodeJS.LTS
```

Cierra PowerShell y vuelve a abrirlo para cargar el `PATH` actualizado. Instala Mermaid CLI en la nueva ventana.

```powershell
npm.cmd install --global @mermaid-js/mermaid-cli
$env:Path += ";$(npm.cmd config get prefix)"
```

### Uso en Linux

```bash
tools/build.py             # los cuatro módulos
tools/build.py BD ED       # solo los módulos indicados
tools/build.py --no-todos   # PDFs sin las marcas TODO
tools/build.py --md-only    # genera el Markdown sin compilar los PDF
```

### Uso en Windows (PowerShell)

En la misma ventana de PowerShell, abre la carpeta del repositorio y ejecuta el comando que necesites.

```powershell
python .\tools\build.py             # los cuatro módulos
python .\tools\build.py BD ED       # solo los módulos indicados
python .\tools\build.py --no-todos  # PDFs sin las marcas TODO
python .\tools\build.py --md-only   # genera el Markdown sin compilar los PDF
```
