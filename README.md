# studious-meme

Apuntes para los exámenes finales del segundo semestre de DAM.

## Fase actual

Preparamos los apuntes de los cuatro módulos. Incluimos ejemplos resueltos cuando ayudan a comprender una regla o una decisión. Dejamos los ejercicios y las tarjetas de Anki para una fase posterior.

## Tareas pendientes

- [ ] TODO: Añadir ejercicios de nivel de examen que usen los datos de cada RA.
- [ ] TODO: Revisar las soluciones y agruparlas al final de cada RA.
- [ ] TODO: Crear tarjetas de Anki a partir de las definiciones revisadas. Incluir una referencia al apunte de origen.

## Módulos

- `BD`: Bases de datos (MySQL, T-SQL, MongoDB).
- `ED`: Entornos de desarrollo (Java, Git, UML con Mermaid).
- `DASP`: Digitalización aplicada a los sectores productivos.
- `LMSGI`: Lenguajes de marcas y sistemas de gestión de información (XML, XSD, XSLT, XPath, JSON).

## Base de datos de la tienda

En BD, el NF1 y los dos NF siguientes comparten cinco tablas. El PDF presenta el esquema antes del RA1. El apartado 2.11 contiene el código de MySQL y los datos iniciales. Las pruebas comparan las filas de `0.2 - Datos.md` con las de `datos.sql`. La marca `<!-- solo-referencia -->` excluye ese archivo del PDF.

Crea una base vacía llamada `Tienda` en el gestor que corresponda. Selecciónala y ejecuta los dos archivos de la misma fila en orden.

| Gestor | Apartados | 1. Crear las tablas | 2. Cargar los datos |
|---|---|---|---|
| MySQL 8 | RA2, RA3 y 4.1 a 4.3 | [schema.sql](<BD/NF2 - SQL y bases de datos relacionales/schema.sql>) | [datos.sql](<BD/NF2 - SQL y bases de datos relacionales/datos.sql>) |
| SQL Server | 4.4, 4.5 y RA5 | [schema.sql](<BD/NF3 - Programación en T-SQL/schema.sql>) | [datos.sql](<BD/NF3 - Programación en T-SQL/datos.sql>) |

El pedido 101 tiene dos líneas y dos pagos. Cada conjunto suma 40 €. La base completa contiene tres pedidos por 120 € y tres pagos por 100 €.

## Estructura

- `<MÓDULO>/NF<n> - <tema del NF>/RA<n> - <nombre>/<n.m> - <tema>.md`: un archivo por tema.
- Cada carpeta de RA tiene un resumen. El generador sitúa los archivos `0.x - *.md` del caso común antes del primer NF.
- Cada PDF empieza con la tabla de contenidos organizada por núcleo formativo (NF), resultado de aprendizaje (RA) y tema. El índice temático final ordena los conceptos de consulta por orden alfabético. En BD, `tools/BD.index.json` asocia cada ancla seleccionada con el texto del índice. El registro de definiciones conserva todos los términos.
- Para localizar una definición en los apuntes de BD, ejecuta `python3 tools/build.py BD --md-only`. Consulta `build/BD.definitions.json`. Cada clave identifica el ancla de la definición. El campo `path` indica el archivo y `line` indica la línea de origen.
- `DASP` y `LMSGI`: un archivo por RA, con una sección `##` por tema.

## Formato de cada apunte

- Cada término nuevo se define en negrita la primera vez que aparece.
- Cada vez que se menciona código, hay un bloque de código de ejemplo.

## Comprobar los apuntes

Ejecuta estas comprobaciones desde la raíz del repositorio. Solo requieren Python 3.

```bash
python3 tools/build.py --md-only
python3 -m unittest discover -s tests
```

El generador indica el archivo y la línea de cada error detectado. Comprueba los encabezados y los bloques de código. Detecta definiciones duplicadas y enlaces incorrectos a definiciones. Rechaza los apartados de ejercicios durante la fase actual.

Antes de extender un cambio de formato, revisa una muestra del PDF. Comprueba que cada RA empieza en una página nueva y que los temas fluyen sin saltos forzados. Verifica los enlaces de ambos índices. Revisa la utilidad de cada ejemplo con el material del curso.

## Consultar los apuntes en el navegador

Quartz genera un sitio HTML con los apuntes de `BD`, `ED`, `DASP` y `LMSGI`.
Admite enlaces Markdown y referencias de Obsidian.

- Nota: `[[Nota]]` o `[[carpeta/Nota|Texto del enlace]]`.
- Sección o bloque: `[[Nota#Encabezado]]` o `[[Nota#^id]]`.
- Contenido incrustado: `![[Nota#Encabezado]]` o `![[imagen.png]]`.

### Descargar desde GitHub

GitHub Actions genera el sitio con cada cambio en `main`. Las personas con
acceso de lectura al repositorio pueden descargar el sitio.

1. En **Actions**, abre la última ejecución correcta de **Generar los apuntes en HTML**.
2. Descarga el archivo **apuntes-web** de **Artifacts**.
3. Extrae el ZIP y abre una terminal en la carpeta que contiene `index.html`.
4. Con Node.js 24, ejecuta `npx --yes serve@14.2.8 --listen tcp://127.0.0.1:8080 .`.
5. Abre <http://localhost:8080>.

### Publicar el sitio en GitHub Pages

En este repositorio, el sitio de Pages será público. Para usar Pages con un
repositorio personal privado, la cuenta necesita GitHub Pro.
Consulta las [reglas de visibilidad de GitHub Pages](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site).

En **Settings → Pages**, elige **GitHub Actions** como origen. Cada push a
`main` genera el sitio y lo publica si la generación termina con éxito.
El sitio está disponible en <https://tiagov-lab.github.io/studious-meme/>.

Para publicar de forma manual, abre **Actions → Generar los apuntes en HTML**,
pulsa **Run workflow** en `main` y marca **Publicar los apuntes en GitHub Pages
con acceso público**. Si dejas la opción desmarcada, el flujo solo genera el
artefacto `apuntes-web`.

### Vista previa local

Usa Python 3, Git y Node.js 24. Añade a Git los apuntes y los adjuntos nuevos.
Instala Quartz una vez desde la raíz del repositorio.

```bash
git clone --depth 1 --branch v5.5.0 https://github.com/jackyzha0/quartz.git build/quartz
(cd build/quartz && npm ci)
```

Para generar o actualizar el sitio, ejecuta lo siguiente desde la raíz.

```bash
(
  content="$(mktemp -d)"
  trap 'rm -rf -- "$content"' EXIT
  python3 tools/stage_pages.py "$content" &&
    cd build/quartz &&
    node quartz/bootstrap-cli.mjs build --config ../../quartz.config.yaml --directory "$content" --output ../pages
)
npx --yes serve@14.2.8 --listen tcp://127.0.0.1:8080 build/pages
```

Abre <http://localhost:8080>.

## Generar los PDFs

Un script genera un PDF por módulo (`BD`, `ED`, `DASP`, `LMSGI`) en `dist/`.

El PDF omite los RA que solo contienen títulos y tareas pendientes. Los índices solo incluyen los RA publicados. Si el módulo aún no tiene apuntes, el PDF muestra un aviso en una página.

### Diagramas de BD

El PDF usa los SVG guardados junto a los apuntes. Solo necesitas draw.io Desktop para editar y exportar los diagramas.

- Abre el archivo `.drawio` del directorio `figuras/` del RA. Usa texto sin formato HTML.
- Añade `drawio` al `PATH`. En Linux sin pantalla, instala también `xvfb-run`.
- Desde la raíz, ejecuta `python3 tools/export_drawio.py` para actualizar todos los SVG. Para actualizar uno, añade la ruta del archivo `.drawio` al comando.
- Guarda el original y el SVG juntos. Usa `![](figuras/nombre.svg)` en el apunte y comprueba el resultado en el PDF.

### Requisitos

- Python 3 (solo biblioteca estándar).
- Noto Sans Mono en los estilos normal y negrita para los bloques de código. Si falta esta fuente, Typst usa DejaVu Sans Mono.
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
