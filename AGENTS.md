# AGENTS.md

Este repositorio contiene apuntes compartidos para repasar los exámenes finales del segundo semestre de Desarrollo de Aplicaciones Multiplataforma (DAM). Los exámenes son prácticos.

## Fase actual

Redacta y revisa los apuntes de los cuatro módulos. Incluye ejemplos resueltos solo cuando aclaren el contenido. Deja los ejercicios y sus soluciones para una fase posterior. Aplaza también las tarjetas de Anki. Consulta las tareas pendientes en `README.md`.

## Función del agente

- Escribe y revisa los apuntes con el equipo. Sigue el formato que se indica en este archivo.
- Añade las reglas o los ejemplos que falten si el material del curso los respalda. Marca con una línea `TODO:` lo que quede por revisar.
- Marca el texto dudoso con una línea `TODO:` y consérvalo para su revisión.

## Criterio de revisión

Conserva cada elemento que ayude a comprender el tema o a localizar información. Elimina las repeticiones. Conserva el material dudoso con su marca de revisión.

- Antes de redactar, consulta el plan docente y el material del tema. En este equipo están en `~/shared/school/2026-S2/`. Comprueba los términos y el nivel de los ejemplos.
- Al cambiar el formato, genera una muestra representativa. Revisa el resultado antes de aplicar el cambio a otros módulos. Usa el RA1 de BD como referencia para la prosa.
- Durante la revisión de un solo RA, genera y entrega solo las páginas de ese RA si el usuario lo pide. Para la entrega del módulo completo, ejecuta `python3 tools/build.py <MÓDULO>`. Revisa los saltos de página y los destinos de los enlaces en el PDF. Comprueba que las tablas y el código caben en la página.
- Ejecuta solo los bloques de código nuevos o modificados. Si solo cambia el texto o el formato, no vuelvas a ejecutar los bloques.
- Si cambias el generador, ejecuta `python3 -m unittest discover -s tests` y genera los cuatro PDF. Comprueba también la salida con `--no-todos`.

### Revisión de PDF anotados

- Identifica la versión que se anotó y el commit correspondiente. Conserva esa referencia durante la revisión. Si hay cambios posteriores, comprueba qué comentarios ya se han resuelto.
- Lee cada marca junto con el texto o la figura que señala. El comentario escrito tiene prioridad sobre el color.
  - Amarillo. Revisa la nota o reformula el texto.
  - Rojo. Corrige el problema señalado.
  - Verde. Conserva la idea y mejora la explicación.
- Si el usuario interrumpió la revisión en una página, localiza el último apartado revisado. Comprueba los efectos de los cambios en el resto del documento. No des por revisadas las páginas que el usuario dejó pendientes.
- Antes de entregar, comprueba cada marca y aplica la revisión de Claudisms al texto final. Genera un PDF limpio y otro de cambios respecto a la versión anotada. Si la comparación es parcial, indica qué falta.
- En el PDF de cambios, agrupa las diferencias de Git por apartado. Marca las supresiones en rojo con `−` y las adiciones en verde con `+`. Incluye las figuras anteriores y nuevas. Comprueba que se vean completas.
- Indica la página de cada apartado en ambas versiones según el contador del visor. Al entregar, señala dónde retomar la lectura en el PDF limpio.

## Estructura

- Usa los módulos `BD`, `ED`, `DASP` y `LMSGI`.
- Usa la ruta `<MÓDULO>/NF<n> - <tema del NF>/RA<n> - <nombre>/<n.m> - <tema>.md`.
- Cada carpeta de RA tiene un archivo de resumen con el nombre `RA<n> - <nombre>.md`.
- En `DASP` y `LMSGI` hay un solo archivo por RA. No crees archivos por tema.
- No cambies el nombre ni la ubicación de los archivos. Usa nombres nuevos cortos para respetar el límite de longitud de las rutas en Windows.
- Guarda el código completo de los ejemplos en `<MÓDULO>/codigo/RA<n>/`. Cada clase debe compilar y dar la salida que citan los apuntes. La nota `0.1` del NF enlaza la carpeta en GitHub.

## Idioma

- Escribe el texto en español.
- Conserva las palabras clave técnicas tal como aparecen en el curso (`SELECT`, `GROUP BY` y `JOIN`).
- Indica el lenguaje de cada bloque de código delimitado.

## Redacción técnica

- Antes de redactar o revisar texto, lee [Claudisms](vendor/claudisms.md). Usa esta copia local del [catálogo original](https://claudisms.ai/claudisms.md).
- Antes de entregar el texto, busca los patrones del catálogo y sus equivalentes en español. Reescribe las frases afectadas con palabras directas. Conserva los términos técnicos y el formato que exige este proyecto.

Aplica siempre los principios de ASD-STE100 adaptados al español al escribir y revisar los apuntes.

- Empieza por el concepto o la acción. Usa frases cortas y voz activa.
- Expresa una idea por frase. Identifica quién realiza cada acción.
- Usa el mismo término para el mismo concepto. Conserva los nombres técnicos del curso.
- Usa viñetas para enumerar elementos. Explica cada elemento con una frase directa.
- Elimina el relleno y las transiciones que solo anuncian el párrafo siguiente.
- Evita las preguntas retóricas y los contrastes artificiales. No repitas el enunciado ni cierres con una repetición de la respuesta.
- Evita los elogios de apertura y los intensificadores vacíos. Conserva las condiciones que afectan a la precisión técnica.
- Antes de entregar el texto, elimina cada frase que no aporte información. Comprueba que los ejemplos expliquen una regla o una decisión.

### Criterios de las revisiones

- Define qué es cada concepto antes de explicar para qué sirve. Si dos términos se confunden, muestra la diferencia con el mismo caso. Por ejemplo, el modelo conceptual contiene las reglas y el diagrama las expresa con símbolos.
- Usa el indicativo para explicar una regla o interpretar un resultado. Reserva el imperativo para los pasos que el lector debe ejecutar.
- Escribe cada regla como un libro de texto. No menciones el curso, las cápsulas, el material ni las prácticas («según el curso», «la cápsula agrupa»). No marques el contenido que el curso no trata con etiquetas como «Ampliación». Si un dato no está en el material, compruébalo en la documentación oficial y escríbelo igual que el resto.
- Revisa juntos el resumen y los temas. Si el ejemplo ya demuestra una regla, elimina las frases que repiten la misma conclusión. Conserva las condiciones que justifican la decisión.
- Introduce cada tabla con el caso que explica sus datos. Define las siglas en su primer uso. En una comparación, incluye todas las alternativas y distingue las magnitudes que se comparan.
- Para explicar una transformación, muestra el estado inicial y el problema concreto. Sigue los mismos datos en cada paso. Indica qué cambia y por qué. Si un paso no requiere cambios, explica qué condición ya se cumple.
- Cuando una decisión tenga costes, explica sus ventajas y sus límites con consecuencias concretas. Por ejemplo, separar los datos evita corregir el mismo nombre en varias filas y puede exigir reunir varias tablas para una consulta.

### Revisión de explicaciones y ejemplos

- Define el concepto en términos generales. Separa la regla de los nombres y los valores del caso. En una tabla de tipos, distingue el significado de cada tipo del ejemplo de valor.
- Define cada concepto por lo que es. No presentes como parte de la definición una capacidad opcional, como repartir los datos entre muchos servidores.
- Escribe las definiciones y las explicaciones generales sin los datos del caso. Reserva los registros, los clientes y los valores concretos para los ejemplos. En un tema de teoría, un ejemplo basta para cada regla.
- No uses personajes que actúan en una historia, como «Ana pausa un episodio». El sujeto de cada ejemplo es el sistema, la organización o un rol: «la tienda», «el usuario».
- Un nombre propio solo aparece como valor de un conjunto de datos de ejemplo cuando el tema es la estructura de los datos: las tablas de BD o los documentos XML de LMSGI. En ED y DASP, el texto trata de clientes y usuarios. Usa el rol («el cliente», «el usuario») y un código para distinguirlos, como `P1` y `P2`.
- Titula cada apartado con el concepto o la operación que explica. No uses el nombre del caso ni de sus datos en los títulos.
- Antes de cada ejemplo de código, indica qué dato busca o calcula y con qué entrada.
- Elige ejemplos que el sistema del caso haría de verdad. No inventes un recorrido o una búsqueda para un dato que el sistema guarda y consulta directamente.
- Para comparar paradigmas o generaciones de lenguajes, resuelve el mismo problema en cada uno y muestra un bloque por alternativa.
- Muestra cada algoritmo de ejemplo en un solo tema. En los demás temas, enlázalo o usa el ejemplo más sencillo que muestre la regla. Prefiere los ejemplos del material del curso, como «el mayor de dos valores» para un diagrama de flujo.
- Si una frase indica un cambio en un código o en un script, muestra la línea nueva en un bloque.
- Evita las referencias temporales sin término, como «al final». Indica qué hecho marca el momento.
- Si el curso usa un término en español para una instrucción, muestra ambos juntos en el título o en la primera frase. Empieza cada explicación de sintaxis por la palabra clave que el lector debe localizar.
- Sigue el orden de los apartados de BD NF2 (3.3 como referencia). El título nombra la operación y su palabra clave, como «Filtrar los grupos con HAVING». Una frase dice qué hace la palabra clave. Otra plantea una necesidad concreta. Después van el código, la salida si el texto la interpreta y una o dos frases que explican el resultado con los datos que lo causan.
- Muestra la salida de un programa solo si el lector la necesita para comprobar la regla, como un mensaje de error o un resultado que el texto explica. Si una frase basta, no añadas el bloque.
- Para marcar el límite de una regla, cierra con una variante: «Si Luis tuviera una cadena vacía, ambos recuentos darían 3».
- Introduce una operación cada vez. Indica qué dato se busca. Muestra el ejemplo mínimo y su resultado antes de combinarlo con otra operación. Explica qué condición exige cada alternativa.
- Muestra cerca del ejemplo los datos necesarios para comprobarlo. Evita repetir el conjunto completo si basta con dos filas o una figura. Usa otro caso breve si el caso común exige preparar datos que distraen de la regla.
- Si una definición remite a otro apunte, conserva el enlace y destaca el término en negrita. Para comparar reglas, explica el efecto general de cada una y aplica todas al mismo caso.
- Para una orden de diagnóstico, muestra el formato de salida de la herramienta antes de resumir los campos en una tabla. Incluye una salida real o identifica la salida como ilustrativa. Explica los campos que justifican la interpretación. Distingue las estimaciones de los resultados medidos.
- Explica las líneas auxiliares con comentarios breves dentro del código. Elimina las que no aporten información. Revisa que el orden de ejecución conserve los datos que necesitan los ejemplos posteriores.
- Usa una tabla de texto para comparar valores. Reserva los diagramas para mostrar relaciones o transformaciones. Comprueba en el PDF que las etiquetas se leen al mismo tamaño que el texto cercano y que la tipografía es coherente.
- Distingue las opciones obligatorias de las que se pueden omitir. Si el resultado depende del motor o de la configuración, indica qué valor se aplica por defecto y cuándo conviene cambiarlo.
- Al comparar el rendimiento, indica qué se cuenta y cómo crece el coste con el tamaño de los datos. Distingue el peor caso del ejemplo concreto. Una visita a un nodo puede incluir varias comparaciones de claves.
- Comprueba que los apuntes permiten resolver cada operación de la práctica de referencia. Usa datos propios en los ejemplos. Si falta una técnica, intégrala en el tema correspondiente.
- No reproduzcas el planteamiento, los casos ni los encabezados de las prácticas evaluables. Explica la técnica con otro escenario y otra redacción.
- Limita el código a los lenguajes del temario. Si el curso solo menciona otro lenguaje, como Cypher, describe la operación sin código.
- Enlaza la web oficial de cada herramienta o gestor en su primera mención.
- No remitas a otro apartado con un número entre paréntesis, como «(1.4)» o «(RA3)». Enlaza el término a su definición. Si el apartado aún no existe, elimina la referencia.
- Usa en los ejemplos las reglas que el caso ya define, como el 95 % de episodio terminado. Calcula un dato que el sistema muestra al usuario. No inventes criterios sin uso real, como sumar las sesiones de más de 10 minutos.
- Llama a cada límite por lo que mide («1140 s, el 95 % de la duración»). No uses términos vagos como «umbral» sin definirlos.
- Modela cada clase con los atributos que tendría en el sistema real, como el título de un contenido. Indica la unidad de cada cantidad en el nombre o en un comentario: `duracionSegundos`.
- Al explicar las estructuras de un algoritmo, marca en el pseudocódigo cuál es cada una con un comentario: secuencia, selección o repetición.
- Elimina las frases y los pies que recorren un resultado evidente, como «con a = 8 y b = 12 escribe 12», y los datos laterales que la regla no necesita.
- Divide una serie de órdenes en un bloque por paso. Explica cada paso antes de su bloque. Mantén cada línea dentro del ancho del bloque.
- Comprueba los menús, los mensajes y las versiones de BlueJ y Eclipse en el equipo `duni01` (Windows, `ssh duni01`). Las etiquetas de BlueJ están en `lib/english/labels`. Las de Eclipse están en el `plugin.properties` de cada complemento de `~/.p2/pool/plugins`.
- Si una comprobación se puede resolver con documentación accesible, resuélvela antes de entregar. Deja una línea `TODO:` solo para lo que exige una decisión del usuario.

## Formato de los apuntes

Cada apunte de tema sirve como guía de estudio.

- Puedes usar párrafos cortos. Usa viñetas para las listas.
- Define cada término nuevo en el texto la primera vez que aparezca. Integra la definición en la prosa y destaca el término en negrita.
- Si otro apunte ya define un término, enlaza su primera mención en el tema a la definición original. No repitas la definición ni el enlace.
- Antes de definir un término, ejecuta `python3 tools/build.py <MÓDULO> --md-only`. Consulta `build/<MÓDULO>.definitions.json`. Busca el término en `term` y comprueba el contexto en `path` y `line`. Usa la clave del registro como ancla. El archivo solo contiene definiciones explícitas. Si falta un término, revisa los apuntes antes de añadirlo.
- Marca la primera definición con un identificador único en el módulo. Por ejemplo, `<a id="def-registro"></a>**registro**`. Usa un enlace relativo como `[registro](<1.1 - Archivos.md#def-registro>)`.
- Cada vez que menciones código, incluye un bloque con un ejemplo.
- Ordena los apartados para facilitar el aprendizaje.
- Usa un archivo por tema del currículo. Los apuntes sirven para estudiar y como referencia. El examen es sin apuntes. No añadas apéndices.
- Ajusta la extensión a la dificultad del tema. Usa unas 150 líneas como referencia máxima por tema. No alargues un tema para llenar páginas.

### Estructura de un apunte de tema

Empieza el texto debajo del título del tema. Omite los encabezados «Idea clave» y «Explicación». Integra los ejemplos breves en la prosa. Reserva el apartado `## Ejemplo` para casos que necesiten más espacio.

````markdown
Una <a id="def-consulta"></a>**consulta** permite recuperar datos de una base de datos.

## Ejemplo

```sql
SELECT cliente, SUM(importe) AS total
FROM Pedidos
GROUP BY cliente;
```

````

- En temas de teoría, usa una tabla o una figura si facilita la comprensión.

### Archivo de resumen del RA

- El PDF de cada módulo empieza con una tabla de contenidos agrupada por NF. Dentro de cada NF, muestra cada RA con sus temas. Enlaza el título del NF al primer RA del grupo. Termina con un índice temático alfabético con enlaces y números de página. No añadas índices a los resúmenes de RA.
- En el índice temático, selecciona los conceptos que el estudiante buscaría por separado. Agrupa las propiedades que se explican juntas, como las cinco V de Big Data. Deja los títulos del temario en la tabla de contenidos. En BD, actualiza `tools/BD.index.json` al revisar cada tema. Conserva todas las definiciones en los apuntes aunque no aparezcan en el índice.
- No describas qué explica cada tema. La tabla de contenidos ya lo muestra. Empieza cada RA en página nueva. Mantén el flujo de texto entre temas. Deja que el generador inserte los saltos de página.
- No copies los detalles de los apuntes de cada tema.
- Si varios RA usan el mismo programa o la misma base de datos, preséntalo en una nota `0.1` del NF, antes del primer RA. Usa `BD/NF2 - SQL y bases de datos relacionales/0.1 - Tienda.md` como modelo: indica qué hace el sistema, qué datos guarda y cómo se ejecutan los ejemplos. Si solo un RA usa los datos, preséntalos en su resumen. Si el esquema o el documento XML ya se entiende, inclúyelo en el resumen. Si el tema enseña a construirlo, introduce los datos en el primer ejemplo que los necesite. Usa el mismo conjunto en los demás ejemplos. No enlaces los nombres de las tablas ni los datos del ejemplo al resumen del RA.

### RA con un solo archivo (DASP y LMSGI)

- Usa un encabezado de nivel `##` por tema.
- Aplica el formato de los apuntes de tema a cada apartado. Los apartados de la estructura bajan un nivel y son de nivel `###`.

## Lenguajes y dialectos

- En `BD`, usa MySQL/MariaDB por defecto.
- En los apuntes 4.4 y 4.5 de `BD` y en todo el RA5, usa T-SQL.
- En el RA7 de `BD` (NoSQL), usa MongoDB.
- En `ED`, usa Java y JUnit para las pruebas. En los apuntes 4.3 y 4.4, pon los comandos de Git en bloques `bash`.
- En `LMSGI`, usa XML, XSD, XSLT, XPath y JSON. Usa también HTML, CSS y JavaScript cuando el RA los requiera.

## Tablas de texto de BD

- Usa el apartado 3.3 como modelo. Presenta el problema antes de la consulta. Coloca la tabla de resultados debajo del código. Evita repetir los resultados en el texto.
- Mantén una sola columna de lectura. Centra cada encabezado en su celda. Usa negrita sobre gris claro con separadores finos. Alinea el texto y las expresiones a la izquierda. Alinea las cantidades a la derecha con `---:` en Markdown.
- Usa el ancho de la columna para comparar expresiones con sus resultados. Conserva el ancho natural de las tablas breves de datos. No rodees las tablas con texto.
- En una tabla de referencia de operadores o métodos, añade una columna con un ejemplo de uso por fila. La tabla ocupa el ancho del texto.

## Diagramas

- En BD, dibuja los diagramas E/R y los esquemas de tablas con draw.io. Guarda el archivo editable en `figuras/` dentro del RA. Usa nombres cortos sin espacios. Desactiva las etiquetas HTML.
- Ejecuta `python3 tools/export_drawio.py` desde la raíz después de editar los diagramas. Incluye el archivo `.drawio` y su `.svg` en el mismo commit. Inserta cada figura en una línea independiente con `![](figuras/nombre.svg)`.
- Sigue la notación de NF1. Coloca cada par (mínimo, máximo) junto a la entidad que se cuenta. Comprueba los dos sentidos de lectura y el subrayado de los identificadores en el PDF.

- En `ED`, dibuja todas las figuras con draw.io, también los diagramas UML. Sigue las reglas de archivos y exportación de BD.
- Para comparar códigos de varios lenguajes, colócalos en columnas dentro de una figura de draw.io con el aspecto de un bloque de código.
- Coloca todas las columnas en una sola fila. No partas la comparación en una cuadrícula.
- Dibuja como árbol una clasificación con varios niveles, como las familias de paradigmas. Dibuja como diagrama un ciclo o un proceso que el texto escribe con flechas («lista → iteración → incremento»).
- Si el lector necesita reconocer una notación, muestra un ejemplo gráfico con los símbolos correctos. Explica cómo se interpreta cada símbolo en ese caso. Evita sustituir la figura por instrucciones de dibujo.
- En BD, para mostrar las tablas que intervienen en una consulta, usa el esquema del RA3 de NF2 como modelo. Muestra las columnas y marca las claves. Une las filas correspondientes con la notación de pata de gallo. Para el modelo conceptual, conserva la notación E/R de NF1.
- En los diagramas E/R de BD, usa la opción B de la figura 11. Usa Nimbus Sans de unos 9 pt. Centra el nombre de cada entidad en negrita sobre fondo gris claro (`#EEEEEE`). Traza líneas de 0,6 pt. Alinea cada identificador con el centro de su entidad. Para una relación binaria sencilla, centra el diagrama y usa cerca del 56 % del ancho del texto.
- En las figuras de tablas de BD, usa `tablas.drawio` del apartado 6.3 y `referencias.drawio` del 2.8 como modelos. Usa Nimbus Sans. Centra el nombre de cada tabla en negrita sobre una cabecera gris claro. Usa líneas finas y separadores interiores de color gris.
- Ajusta el ancho de cada columna al contenido. Centra el conjunto y deja espacio a ambos lados. Conserva el tamaño de letra de los modelos al reducir el ancho. En el PDF, comprueba que los títulos miden unos 10 pt y las celdas unos 9,5 pt. Evita que las flechas se crucen.
- Presenta los esquemas relacionales escritos en bloques de tipo `text`. Separa las tablas con saltos de línea.
- Si una figura aclara una sola regla, intégrala junto al párrafo que la explica. Evita abrir un apartado solo para la figura. Si las flechas ya muestran el recorrido, usa el pie para interpretar el resultado.
- Comprueba las claves y las cardinalidades del esquema con las restricciones del código. Distingue lo que permite la base de datos de lo que exige la regla de negocio.
- Usa rellenos grises claros para que la figura se lea impresa. Las zonas superpuestas no deben oscurecer el texto.
- Usa solo caracteres que existan en la fuente de la figura. Un símbolo ausente cambia la fuente de toda la etiqueta. Por ejemplo, usa `×` en lugar de `✕`.
- Ajusta el tamaño de cada figura a su contenido. Reduce el espacio vacío entre los nodos.
- En una figura que reproduce código, conserva la sangría y el aspecto de un bloque de código.
- Añade un pie breve a cada diagrama. En el PDF usa la muestra B. Centra el pie bajo la figura en letra con remates de 8 pt. Escribe «Figura n.» en negrita y el resto en redonda. Mantén la figura y su pie en la misma página. Comprueba el tamaño real en el PDF.
- Tras añadir o mover una figura, revisa la numeración y las referencias en el texto. Comprueba que ninguna etiqueta toque una línea o un borde.
- Si la figura usa formas o signos distintos, como cuadros, cilindros, rombos o los signos de visibilidad de UML, añade una clave visual dentro de la figura: cada símbolo junto a su significado, en un recuadro gris fino. No describas las formas en el pie. Usa el pie para interpretar el resultado: «El cliente 9 no tiene pedidos y queda fuera del resultado».
- No añadas a una figura etiquetas que repiten el texto cercano, como el número de fases de un proceso.
- Para generar el PDF, `mmdc` convierte cada bloque Mermaid a SVG.

## Generación de los PDF

El script genera un PDF por módulo a partir de los apuntes (`BD`, `ED`, `DASP` y `LMSGI`). No edites los archivos generados.

- Consulta los requisitos y los comandos de instalación y uso en el apartado «Generar los PDFs» de `README.md`.
- El punto de entrada es `tools/build.py [MODULE ...]`.
- El PDF subraya los enlaces externos para que se vean sin color. Los enlaces internos a definiciones no se subrayan.
- Git ignora `build/` y `dist/`.
- Usa un estilo académico sencillo. Aplica el estilo predeterminado de Typst con texto en tipografía con remates y sin color.
- Escribe los apuntes en Markdown sencillo. Usa solo elementos que Pandoc pueda convertir.
  - Encabezados y viñetas.
  - Tablas y bloques de código delimitados.
  - Enlaces y negrita.
- Las herramientas necesarias son `typst`, `pandoc` y `mmdc`. En el equipo `thinky`, las tres están en `~/.local/bin`.

### Portada del PDF (muestra 01)

- Centra el título en mayúsculas a 50 mm del borde superior. Usa letra con remates de 30 pt con un espaciado de 4 pt. Conserva las palabras completas.
- Centra la versión a 249 mm del borde superior y la fecha a 259 mm. Usa letra de 15 pt en ambas líneas. Escribe el mes en español.
- Omite la firma y el número de página. Consulta «Portada y versión del PDF» en `README.md` antes de publicar.

### Versiones de los módulos

- Calcula la versión de cada módulo por separado con el historial completo de Git. Cada módulo empieza en `0.0.0`.
- El generador aumenta el tercer número por cada commit del módulo. No edites `VERSION` para registrar correcciones ni compilaciones.
- Registra una publicación oficial con `release` en `VERSION`. El segundo número aumenta en uno y el tercero vuelve a cero. Excluye las versiones preliminares.
- Registra `complete` solo cuando el usuario confirme que el módulo está completo. Este evento cambia la versión a `1.0.0`. No deduzcas que el módulo está completo por la ausencia de tareas pendientes.
- Sigue el procedimiento de «Portada y versión del PDF» en `README.md`. Comprueba el número y la fecha antes de publicar.

### Bloques de código del PDF (muestra I)

- Aplica el formato de `tools/contents.typ` a los bloques de código. Conserva el formato del código en línea.
- Usa Noto Sans Mono de 9,4 pt sobre fondo gris claro `#F9F9F9`. Traza un borde gris de 0,5 pt.
- Deja 9 pt de margen interior horizontal y 8 pt de margen interior vertical.
- Numera las líneas de cada bloque desde 1. Cuenta también las líneas vacías. Alinea los números a la derecha y usa gris de 8 pt.
- Conserva la sangría. Destaca en negrita las palabras clave y los tipos de SQL. Mantén los identificadores y los literales en letra normal.
- Usa el apartado 2.11 de BD como referencia visual. Comprueba que las 20 líneas de creación de tablas caben en la misma página.

### Pasos del script

1. Recorre `<MÓDULO>/NF<n> - <tema del NF>/RA<n>` por módulo. Ordena los NF, RA y temas por número. Coloca el resumen de cada RA antes de sus temas.
2. Conserva las marcas `TODO:` por defecto. Si se usa `--no-todos`, quita las marcas actuales y las antiguas.
   El PDF omite los RA que solo contienen títulos y tareas pendientes. Los índices solo incluyen los RA publicados. Si el módulo aún no tiene apuntes, el PDF muestra un aviso en una página.
3. Rechaza las secciones de ejercicios y los bloques de respuestas durante la fase actual.
4. Convierte los bloques Mermaid a SVG en `build/diagrams/` con `mmdc`. El archivo `tools/mermaid.json` desactiva las etiquetas HTML para que Typst pueda mostrar el texto de los SVG. Con `--md-only`, el script omite la conversión a SVG.
5. Ajusta el nivel de los encabezados de los temas para que cada RA sea un capítulo.
6. Comprueba el formato y los enlaces a definiciones. Escribe los apuntes en `build/<MODULE>.md` y el registro de definiciones en `build/<MODULE>.definitions.json`.
7. Ejecuta `pandoc` con el escritor de Typst y la opción `--pdf-engine=typst` para generar `dist/<MODULE>.pdf`. Con `--md-only`, omite este paso.

## Git

- Haz commits pequeños. Haz un commit por apunte.
- Usa el formato `<MÓDULO> <RA.tema>: <cambio>`. Por ejemplo, `BD 3.3: añade un ejemplo de GROUP BY`.
