# Apuntes de Desarrollo de Aplicaciones Multiplataforma (DAM)

Apuntes para los exámenes finales del segundo semestre.

## Tareas pendientes

Marca un núcleo formativo (NF) cuando todos sus temas tengan apuntes.

### Bases de datos (BD)

- [x] [NF1. Fundamentos y diseño de BD](<BD/NF1 - Fundamentos y diseño de BD>)
- [x] [NF2. SQL y bases de datos relacionales](<BD/NF2 - SQL y bases de datos relacionales>)
- [x] [NF3. Programación en T-SQL](<BD/NF3 - Programación en T-SQL>)
- [x] [NF4. Bases de datos NoSQL](<BD/NF4 - Bases de datos NoSQL>) (MongoDB)

### Entornos de desarrollo (ED)

- [ ] [NF1. Desarrollo de software e IDE](<ED/NF1 - Desarrollo de software e IDE>) (Java)
- [ ] [NF2. Pruebas, optimización y Git](<ED/NF2 - Pruebas, optimización y Git>)
- [ ] [NF3. Diagramas UML](<ED/NF3 - Diagramas UML>) (draw.io)

### Digitalización aplicada a los sectores productivos (DASP)

- [ ] [NF1. Transformación digital](<DASP/NF1 - Transformación digital>)

### Lenguajes de marcas y sistemas de gestión de información (LMSGI)

- [ ] [NF1. Lenguajes de marcas y web](<LMSGI/NF1 - Lenguajes de marcas y web>)
- [ ] [NF2. Transformación y consulta de datos](<LMSGI/NF2 - Transformación y consulta de datos>)
- [ ] [NF3. Gestión de información empresarial](<LMSGI/NF3 - Gestión de información empresarial>)

## Estructura de los apuntes

Cada NF agrupa uno o más resultados de aprendizaje (RA).

- En BD y ED, cada RA tiene una carpeta con un resumen y un archivo por tema.
- En DASP y LMSGI, cada RA tiene un archivo con un encabezado de nivel `##` por tema.

En BD y ED, guarda cada tema en esta ruta.

```text
<MÓDULO>/NF<n> - <tema del NF>/RA<n> - <nombre>/<n.m> - <tema>.md
```

El generador coloca los archivos `0.x - *.md` del caso común antes del primer NF.

### Lenguajes y formatos de LMSGI

- XML
- XSD
- XSLT
- XPath
- JSON

## Base de datos de la tienda

Los tres primeros NF de BD usan las cinco tablas de `Tienda`. El PDF muestra el esquema antes del RA1. El apartado 2.11 incluye el código de MySQL para crear las tablas y cargar los datos.

Crea una base de datos vacía llamada `Tienda` y selecciónala. Ejecuta primero `schema.sql` y después `datos.sql` de la fila de tu gestor.

| Gestor | Apartados | 1. Crear las tablas | 2. Cargar los datos |
|---|---|---|---|
| MySQL 8 | RA2, RA3 y 4.1 a 4.3 | [schema.sql](<BD/NF2 - SQL y bases de datos relacionales/schema.sql>) | [datos.sql](<BD/NF2 - SQL y bases de datos relacionales/datos.sql>) |
| SQL Server | 4.4, 4.5 y RA5 | [schema.sql](<BD/NF3 - Programación en T-SQL/schema.sql>) | [datos.sql](<BD/NF3 - Programación en T-SQL/datos.sql>) |

Comprueba los importes después de cargar los datos.

- Los tres pedidos suman 120 €.
- Los tres pagos suman 100 €.
- El pedido 101 tiene dos líneas que suman 40 €. Sus dos pagos cubren los 40 €.

Las pruebas comparan las filas de [0.2 - Datos.md](<BD/NF2 - SQL y bases de datos relacionales/0.2 - Datos.md>) con las de `datos.sql`. La marca `<!-- solo-referencia -->` excluye ese apunte del PDF.

### Colección de MongoDB (NF4)

El RA7 guarda los pedidos de la tienda como documentos en la colección `pedidos` de la base de datos `tienda`. Los pedidos 101 a 103 coinciden con los de MySQL. Los pedidos 104 a 110 añaden casos para los filtros.

[datos.mongodb](<BD/NF4 - Bases de datos NoSQL/datos.mongodb>) borra la colección y carga los diez pedidos. Ejecútalo antes de cada ejemplo que modifica datos.

```bash
mongosh --file "BD/NF4 - Bases de datos NoSQL/datos.mongodb"
```

En VS Code, abre el archivo con la extensión MongoDB for VS Code y ejecuta el *playground*.

Comprueba la carga con `db.pedidos.countDocuments()`. Devuelve 10.

## Redactar los apuntes

- Define cada término nuevo la primera vez que aparezca. Escribe el término en negrita.
- Si mencionas código, incluye un bloque con un ejemplo.
- Usa ejemplos resueltos para explicar reglas o decisiones.

### Localizar una definición en BD

Genera el registro de definiciones desde la raíz del repositorio.

```bash
python3 tools/build.py BD --md-only
```

Busca el término en el campo `term` de `build/BD.definitions.json`. La clave del registro identifica el ancla de la definición.

- `path` indica el archivo de origen.
- `line` indica la línea de la definición.

El registro contiene todas las definiciones explícitas. En `tools/BD.index.json`, cada ancla seleccionada tiene un texto para el índice temático.

## Comprobar los apuntes

Ejecuta ambos comandos desde la raíz del repositorio con Python 3.

```bash
python3 tools/build.py --md-only
python3 -m unittest discover -s tests
```

El generador comprueba los encabezados y los bloques de código. Detecta definiciones duplicadas y enlaces incorrectos a definiciones. Indica el archivo y la línea de cada error.

Compara los ejemplos con el material del curso. Antes de aplicar un cambio de formato a otros módulos, revisa una muestra del PDF.

- Comprueba que cada RA empiece en una página nueva.
- Comprueba que no haya saltos de página forzados entre temas.
- Verifica los enlaces de la tabla de contenidos y del índice temático.

## Consultar los apuntes en el navegador

Quartz genera el sitio HTML de los cuatro módulos. Admite enlaces Markdown y referencias de Obsidian.

| Destino | Sintaxis de Obsidian |
|---|---|
| Nota | `[[Nota]]` |
| Nota con texto de enlace | `[[carpeta/Nota\|Texto del enlace]]` |
| Sección | `[[Nota#Encabezado]]` |
| Bloque | `[[Nota#^id]]` |
| Sección incrustada | `![[Nota#Encabezado]]` |
| Imagen incrustada | `![[imagen.png]]` |

### Descargar desde GitHub

Si tienes acceso de lectura al repositorio, puedes descargar el sitio desde GitHub Actions.

1. En **Actions**, abre la última ejecución correcta de **Generar los apuntes en HTML**.
2. Descarga el archivo **apuntes-web** de **Artifacts**.
3. Extrae el ZIP y abre una terminal en la carpeta que contiene `index.html`.
4. Con Node.js 24, ejecuta `npx --yes serve@14.2.8 --listen tcp://127.0.0.1:8080 .`.
5. Abre <http://localhost:8080>.

### Publicar el sitio en GitHub Pages

Al publicar en GitHub Pages, los apuntes quedan accesibles al público. Para usar Pages con un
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

Genera o actualiza el sitio desde la raíz del repositorio.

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

## Generar los PDF

`tools/build.py` guarda un PDF por módulo en `dist/`. La tabla de contenidos agrupa los temas por NF y RA. El índice temático al final del PDF ordena los conceptos alfabéticamente.

El generador excluye del PDF y de ambos índices los RA que solo contienen títulos y tareas pendientes. Si el módulo aún no tiene apuntes, genera una página con un aviso.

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
- Incluye `typst` y `pandoc` en el `PATH`.

### Instalación en Linux x86_64 (sin sudo, en `~/.local/bin`)

```bash
mkdir -p ~/.local/bin

# pandoc
curl -sL -o pandoc.tgz https://github.com/jgm/pandoc/releases/download/3.14/pandoc-3.14-linux-amd64.tar.gz
tar xzf pandoc.tgz && cp pandoc-3.14/bin/pandoc ~/.local/bin/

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

Cierra PowerShell y vuelve a abrirlo para cargar el `PATH` actualizado.

### Portada y versión del PDF

La portada 01 muestra el título del módulo en mayúsculas. Al pie aparecen la versión y la fecha del último cambio. La portada no lleva firma ni número de página.

Cada módulo empieza en `0.0.0`. La versión tiene tres números.

- El primero pasa a `1` solo cuando el responsable confirma que el módulo está completo. La versión pasa a `1.0.0`.
- El segundo aumenta en uno con cada publicación oficial del módulo. El tercero vuelve a cero. Las versiones preliminares no cuentan como publicaciones oficiales.
- El tercero cuenta los commits desde la última publicación o desde la confirmación de que el módulo está completo. Si aún no hay ninguna de las dos, cuenta desde el primer commit del módulo.

Cada commit cuenta una vez si cambia la carpeta del módulo o un archivo propio en `tools/`, como `tools/BD.index.json`. Los cambios del generador común no afectan a la versión. El generador usa `git rev-list --count` para contar los commits. La portada muestra la fecha que Git guardó para el último commit contado (`%cs`). La hora del equipo y las etiquetas de Git no cambian el resultado.

Con el mismo historial completo y el mismo archivo `VERSION`, cada compilación produce el mismo número y la misma fecha. Si el tercer número es cero, muestra la fecha del evento registrado. Los cambios locales añaden «borrador» sin aumentar el contador.

El archivo `VERSION` registra los eventos en orden cronológico. Para registrar una publicación, guarda primero los cambios del módulo en Git. Obtén el identificador completo con `git rev-parse HEAD`. Añade una línea a `VERSION` con estos campos separados por espacios.

- Código del módulo.
- `release` para una publicación oficial o `complete` para la primera publicación completa. Usa un solo evento por publicación.
- Identificador del commit que contiene los apuntes.
- Fecha de publicación en formato `AAAA-MM-DD`.

Guarda el cambio de `VERSION` en un commit separado y genera el PDF. La primera publicación oficial de BD corresponde a la etiqueta histórica `v0.1.3` y cuenta como `0.1.0` en este sistema.

Sin Git o con un clon superficial, la portada muestra la última versión registrada con la marca «sin historial». Si el módulo aún no tiene publicaciones, muestra `0.0.0` y «Fecha desconocida». Usa el historial completo para publicar.

### Uso en Linux

```bash
tools/build.py             # los cuatro módulos
tools/build.py BD ED       # solo los módulos indicados
tools/build.py --no-todos   # PDFs sin las marcas TODO
tools/build.py --md-only    # genera el Markdown sin compilar los PDF
```

### Uso en Windows (PowerShell)

Abre la carpeta del repositorio en la misma ventana de PowerShell.

```powershell
python .\tools\build.py             # los cuatro módulos
python .\tools\build.py BD ED       # solo los módulos indicados
python .\tools\build.py --no-todos  # PDFs sin las marcas TODO
python .\tools\build.py --md-only   # genera el Markdown sin compilar los PDF
```
