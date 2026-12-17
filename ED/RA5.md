# Especificación de RA5. Diagramas de clases

## Alcance

Redactar `RA5 - Diagramas de clases.md` (H1 «RA5 - Elaboración de diagramas de clases») y los temas 5.1 a 5.6. Tras el RA, el lector lee y escribe un diagrama de clases con clases, firmas, visibilidad, relaciones y multiplicidades. Construye el modelo desde requisitos y lo reconstruye desde cuatro archivos Java. Quedan fuera los diagramas de comportamiento (RA6) y los patrones de diseño.

## Modelo fijo

Todos los temas usan este modelo. RA6 llama a estas operaciones sin cambiar nombre, parámetros ni retorno. Posiciones y duraciones en segundos (`int`). La comparación del 95 % usa `long`.

| Clase | Miembros |
|---|---|
| `Perfil` | `-nombre: String`, `-reproducciones: List<Reproduccion>`, `+Perfil(nombre: String)`, `+nombre(): String`, `+reproducciones(): List<Reproduccion>` |
| `Reproduccion` | `+UMBRAL: int = 95` (estático), `-perfil: Perfil`, `-contenido: ContenidoReproducible`, `-posicion: int`, `+Reproduccion(perfil, contenido)`, `+Reproduccion(perfil, contenido, posicion: int)`, `+perfil(): Perfil`, `+contenido(): ContenidoReproducible`, `+posicion(): int`, `+guardarPosicion(segundo: int): boolean`, `+estaCompleta(): boolean` |
| `ContenidoReproducible` (abstracta) | `#titulo: String`, `#duracion: int`, `+titulo(): String`, `+duracion(): int`, `+ofrecerAlTerminar(): List<ContenidoReproducible>` (abstracta) |
| `Episodio` | `-numero: int`, `-temporada: Temporada`, `+ofrecerAlTerminar()`: el episodio siguiente o ninguno |
| `Pelicula` | `-recomendaciones: List<ContenidoReproducible>`, `+ofrecerAlTerminar()`: las recomendaciones |
| `Serie` | `-titulo: String`, `-temporadas: List<Temporada>`, `+primeraTemporada(): Temporada`, `+temporadaSiguiente(t: Temporada): Optional<Temporada>` |
| `Temporada` | `-numero: int`, `-serie: Serie`, `-episodios: List<Episodio>`, `+serie(): Serie`, `+primerEpisodio(): Episodio`, `+siguienteDe(e: Episodio): Optional<Episodio>` |
| `RepositorioProgreso` (interfaz) | `+guardar(r: Reproduccion): void`, `+ultima(perfil: Perfil, serie: Serie): Optional<Reproduccion>` |
| `RepositorioEnMemoria` | Realiza `RepositorioProgreso`. `-datos: Map<String, Reproduccion>` |
| `ServicioReanudacion` | `-repositorio: RepositorioProgreso`, `+reanudar(perfil: Perfil, serie: Serie): Optional<Reproduccion>` |

Reglas: `guardarPosicion` rechaza `segundo < 0` o `segundo > duracion` y devuelve `false` sin cambiar el estado. `estaCompleta` evalúa `(long) posicion * 100 >= (long) duracion * UMBRAL`. `reanudar` llama a `ultima`, luego `estaCompleta` y luego `ofrecerAlTerminar`. Si no hay reproducción, devuelve `Optional.empty()`. Si la reproducción está completa, devuelve una reproducción nueva del contenido ofrecido en 0 s. `Episodio.ofrecerAlTerminar` pide a su temporada `siguienteDe(this)`. Si falta, pide a la serie `temporadaSiguiente(temporada)` y de ella `primerEpisodio()`. Si tampoco hay temporada, devuelve la lista vacía: la serie sale de «Seguir viendo».

## Entradas y salidas

| Dirección | Apartado | Qué |
|---|---|---|
| Entra de | 1.4 | Clase, instancia y herencia con Ana y Bruno. Enlazar, no repetir. |
| Entra de | 3.1 a 3.5 | Figura mínima (abstracta, interfaz, enumerado, subclases). 5.1 la amplía con el enlace a la figura. |
| Entra de | 3.7 | Doble de prueba de `RepositorioProgreso`. 5.3 lo dibuja como `RepositorioEnMemoria` (realización). |
| Entra de | 4.1 y 4.2 | Versión con el método común del 95 %. 5.5 y 5.6 reconstruyen sus clases. |
| Sale a | 6.3 | Las operaciones del modelo fijo. Cada mensaje de la secuencia nombra una. |
| Sale a | 6.2 | `Mi lista` y el pase compartido (5.4). |
| Sale a | 6.5 | `estaCompleta` y `guardarPosicion` (5.2). |

## Resumen del RA

- Presentar UML y el caso: Ana pausa Faro T1E2 en 480 s y reanuda en 08:00.
- Distinguir la estructura estable (clases) de los objetos de una ejecución.
- Anunciar los dos sentidos: de requisitos a diagrama (5.1 a 5.4) y de Java a diagrama (5.5 y 5.6).
- Mostrar la figura 1 con las ocho clases del núcleo y remitir a cada apartado.
- Situar UML (NF3 PDF p.7): tres etapas (UML 1.0, UML 1.x y UML 2.0). OMG (Object Management Group) respalda la versión actual y decide las características y notaciones. En la práctica se usan pocos diagramas: «la tríada diagrama de clases, de secuencia y de casos de uso». El curso reparte los diagramas en estructura estática (clases, RA5) y estructura dinámica (comportamiento, RA6) (cápsulas VC5 p.3 y UF3_1 p.4).

## 5.1 · Clases. Atributos, métodos y visibilidad.

- **Términos.** **UML** (`def-uml`, desarrollar la sigla), **diagrama de clases** (`def-diagrama-de-clases`), **atributo** (`def-atributo`), **operación** (`def-operacion`), **firma** (`def-firma`), **visibilidad** (`def-visibilidad`), **constructor** (`def-constructor`), **sobrecarga** (`def-sobrecarga`), **miembro estático** (`def-miembro-estatico`), **operación abstracta** (`def-operacion-abstracta`). Enlazar clase (1.4).
- **Secciones.** De la clase al compartimento. Atributos y operaciones. Visibilidad y Java. Constructor, sobrecarga y estático.
- **Ejemplo.** Dos clases `Perfil` y `Reproduccion` con los miembros del modelo fijo. Tabla de visibilidad con las tres del curso: `+` público, `-` privado, `#` protegido (NF3 PDF p.9; cápsula UF3_1 p.8). Ampliación: no está en el material del curso: `~` paquete, la visibilidad por defecto de Java (sin modificador). Firma leída: `+guardarPosicion(segundo: int): boolean` es «pública, recibe un entero, devuelve un booleano». Sobrecarga: los dos constructores de `Reproduccion`. Estático: `UMBRAL` (subrayado en UML). Abstracta: `ofrecerAlTerminar()` en cursiva. Bloque `java` con la clase `Reproduccion` (campos y constructores). Compilar con `javac`: sin salida.
- **Figura.** draw.io (`figuras/clases-perfil-reproduccion.drawio`), clases UML de tres compartimentos. Nodos `Perfil` y `Reproduccion`, asociación `Perfil` 1 → 0..* `Reproduccion`. Pie: nombra el compartimento de cada bloque y el signo de cada miembro.
- **Gráfico.** Ninguno: no hay datos que varíen.
- **Comprobación.** Dada la firma `-sumar(a: int, b: int): int`, escribir la línea Java. Dada una línea Java `protected String titulo;`, escribir el miembro UML (`#titulo: String`). Nombrar dos constructores con la misma lista de parámetros que no se pueden sobrecargar.

## 5.2 · Objetos. Instanciación.

- **Términos.** **objeto** (`def-objeto`), **instanciación** (`def-instanciacion`), **estado** (`def-estado`), **clase concreta** (`def-clase-concreta`), **encapsulación** (`def-encapsulacion`), **ocultación** (`def-ocultacion`), **invariante** (`def-invariante`). Enlazar instancia y herencia (1.4). Enlazar clase abstracta (`def-clase-abstracta`) e interfaz (`def-interfaz`) al resumen de RA3. La protección del estado de 1.4 se formaliza aquí como encapsulación.
- **Secciones.** Clase, objeto e instancia. Abstracta, interfaz y concreta. Estado propio y dato compartido. Encapsulación y ocultación. Proteger el estado.
- **Ejemplo.**
  - Operación común «qué ofrecer al terminar»: abstracta en `ContenidoReproducible`, concreta en `Episodio` (devuelve T2E1 tras T1E2 al 95 %) y en `Pelicula` (devuelve las recomendaciones). Solo se instancian las concretas. `new ContenidoReproducible()` no compila.
  - Dos objetos `Reproduccion`: Ana (T1E2, `posicion` 480) y Bruno (T1E2, `posicion` 900). Mismo `Episodio` (`duracion` 1200) y mismo `UMBRAL` 95. Estado propio: `posicion`. Dato compartido: `duracion` y `UMBRAL`.
  - Diferencia: encapsulación agrupa dato y operaciones; ocultación impide el acceso directo (`-posicion`).
  - Bloque `java` de `guardarPosicion`. Casos con duración 1200 y posición 480: `guardarPosicion(600)` → `true`, 600. `guardarPosicion(1200)` → `true`, 1200. `guardarPosicion(1201)` → `false`, sigue en 600. `guardarPosicion(-1)` → `false`, sigue en 600. Con `public int posicion` un `r.posicion = 1201` anula la regla.
  - Créditos de alquiler: clase `CreditosAlquiler` (`-disponibles: int`, `+CreditosAlquiler(inicial: int)`, `+disponibles(): int`, `+descontar(importe: int): boolean`). Con 5 créditos: `descontar(5)` → `true`, 0. `descontar(6)` → `false`, 5. `descontar(0)` y `descontar(-1)` → `false`, 5. Medir la salida de un `main` de comprobación.
- **Figura.** draw.io (`figuras/clases-contenido.drawio`), clases UML: `ContenidoReproducible` (abstracta, «abstract»), `Episodio`, `Pelicula`, `RepositorioProgreso` («interface»). Pie: señala qué se instancia y qué figura el contrato.
- **Gráfico.** Ninguno: la validación se lee en una tabla de cinco filas.
- **Comprobación.** Diseñar un contador de sesiones con `-activas: int` y `+abrir()`/`+cerrar()` que nunca baje de 0 ni pase de un máximo (pregunta 9). Indicar el estado antes y después de una petición inválida. Justificar cada validación.

## 5.3 · Relaciones. Asociación, navegabilidad y multiplicidad. Herencia, Composición, Agregación. Realización y Dependencia.

- **Términos.** **asociación** (`def-asociacion`), **navegabilidad** (`def-navegabilidad`), **relación reflexiva** (`def-relacion-reflexiva`), **agregación** (`def-agregacion`), **composición** (`def-composicion`), **generalización** (`def-generalizacion`), **realización** (`def-realizacion`), **relación de dependencia** (`def-relacion-de-dependencia`). Distinguirla de la dependencia de ejecución de RA2 · 2.6 (`def-dependencia`). Enlazar herencia (1.4). Multiplicidad y rol: forward a 5.4. El curso trata siete relaciones: asociación, reflexiva, composición, agregación, dependencia, generalización y realización (cápsula UF3_2 pp.6–11; NF3 PDF pp.9–10). Frase del curso: la composición y la agregación «son solo una versión más fuerte y específica de las relaciones de asociación» (NF3 PDF p.10). Ampliación: no está en el material del curso. La navegabilidad (`def-navegabilidad`) no está definida en el texto del curso.
- **Secciones.** Asociación y navegación. Agregación y composición. Generalización y realización. Dependencia. Cantidad y dirección.
- **Ejemplo.** Una figura por familia, con una frase por sentido bajo cada una:
  - Asociación: `Perfil` (1) — (0..*) `Reproduccion`, línea continua. «Un perfil tiene de cero a muchas reproducciones.» «Cada reproducción pertenece a un perfil.» Reflexiva: `Episodio` ... `Episodio` con rol `siguiente` (0..1). Dos relaciones entre las mismas clases: `Reproduccion`–`Perfil` y pase en 5.4.
  - Composición: `Serie` (1) ◆— (1..*) `Temporada` y `Temporada` (1) ◆— (1..*) `Episodio`, rombo relleno en el todo. Regla: cada parte pertenece a un único todo y desaparece con él. Agregación: justificar con una regla del dominio, por ejemplo `Perfil` y `Reproduccion` no es composición porque el historial se conserva. Mostrar el rombo vacío con un caso propio marcado como «contraste».
  - Generalización: `Episodio` y `Pelicula` con triángulo hueco hacia `ContenidoReproducible`, trazo continuo. Realización: `RepositorioEnMemoria` con triángulo hueco hacia `RepositorioProgreso`, trazo discontinuo.
  - Dependencia: `ServicioReanudacion` ⇢ `Reproduccion`, flecha abierta discontinua (uso temporal en `reanudar`, no hay campo). Contraste: `ServicioReanudacion` → `RepositorioProgreso`, asociación navegable (campo `-repositorio`).
- **Figura.** Cuatro figuras de clases en draw.io, una por familia (`figuras/rel-asociacion.drawio`, `figuras/rel-composicion.drawio`, `figuras/rel-generalizacion.drawio`, `figuras/rel-dependencia.drawio`), con triángulo hueco para la generalización, triángulo hueco discontinuo para la realización y rombos llenos o huecos. Pie de cada una: nombra la flecha y el extremo.
- **Gráfico.** Ninguno: relaciones sin datos numéricos.
- **Comprobación.** Dado `Temporada` y `Episodio`, elegir composición y justificar con la regla. Dar las dos frases de `Perfil`–`Reproduccion`. Distinguir la dependencia `ServicioReanudacion` ⇢ `Reproduccion` de un campo.

## 5.4 · Notación de los diagramas de clases.

- **Términos.** **multiplicidad** (`def-multiplicidad`), **rol** (`def-rol`), **estereotipo** (`def-estereotipo`), **nota** (`def-nota`), **relación muchos a muchos** (`def-muchos-a-muchos`), **restricción de UML** (`def-restriccion-uml`). Enlazar navegabilidad y asociación (5.3).
- **Secciones.** Multiplicidad y roles. Navegabilidad en la figura. Estereotipos y notas. Mi lista. Pase compartido.
- **Ejemplo.**
  - Tabla de multiplicidades: `1`, `0..1`, `0..*`, `1..*`, `2`. Lectura en ambos sentidos para cada vínculo del núcleo.
  - Mi lista: `Perfil "*" -- "*" Titulo` con rol `lista`. `Titulo` es una interfaz nueva (`+titulo(): String`) que realizan `Serie` y `Pelicula`. Quitar un título de la lista conserva sus `Reproduccion`. Recuperarlo restaura la pertenencia. Nota UML (rectángulo con esquina doblada) unida a `Perfil`.
  - Pase compartido: clase `PaseCompartido` con `anfitrion` e `invitado`. `Perfil` (1, rol `anfitrion`) — (0..*) `PaseCompartido` y `Perfil` (1, rol `invitado`) — (0..*) `PaseCompartido`. Restricción `{anfitrion != invitado}` en nota. Dos instancias distintas: Ana (anfitrión) y Bruno (invitado).
  - Ejercicio guía de cinco tipos: `Perfil`, `Reproduccion`, `ContenidoReproducible`, `Episodio`, `Pelicula`, con atributos y multiplicidades en ambos sentidos (pregunta 8).
- **Figura.** draw.io (`figuras/mi-lista.drawio`), clases UML, de Mi lista y pase compartido. Pie: lee cada extremo en ambos sentidos y señala los dos roles.
- **Gráfico.** Ninguno: las multiplicidades no son datos numéricos.
- **Comprobación.** Modelar «un perfil ve muchas series y una serie la ven muchos perfiles» con rol y multiplicidad. Dibujar un pase entre Ana y Bruno y explicar por qué no admite el mismo perfil dos veces. Escribir las dos frases de cada vínculo.

## 5.5 · Herramientas.

- **Términos.** **herramienta de modelado** (`def-herramienta-de-modelado`), **exportación** (`def-exportacion`). Enlazar diagrama de clases (5.1).
- **Secciones.** Qué ofrece una herramienta. Comparación. draw.io en este curso. Exportar y comprobar.
- **Ejemplo.** Tabla de comparación por edición, exportación y generación de código: modelador de Visual Studio (menú Arquitectura > Nuevo diagrama; genera código desde el diagrama de clases, 3.1.1, y hace ingeniería inversa, 3.1.2; NF3 PDF pp.11–13), UMLPad (portable, sin instalación, edición por menú contextual), Lucidchart (plan docente p.2 y Actividad 3), ArgoUML y Draw de LibreOffice (plan docente p.2), draw.io (archivo `.drawio` editable, exportación a SVG). Fuentes: material NF3 apartados 3.1 y 3.2 y enunciado de la Actividad 3. Enlazar la web oficial de cada herramienta solo si se verifica. Figura `figuras/clases-perfil-reproduccion.drawio` de `Perfil` y `Reproduccion` exportada a SVG y a PDF. Comprobar en el PDF: nombres completos, signos de visibilidad, extremos de flecha y multiplicidades.
- **Figura.** La figura `figuras/clases-perfil-reproduccion.drawio` del ejemplo. Pie: lista lo que debe verse en el PDF.
- **Gráfico.** Ninguno: la comparación es cualitativa.
- **Comprobación.** Elegir una herramienta para un equipo y justificar con tres criterios de la tabla. Exportar un diagrama propio y listar tres defectos que revisar.

## 5.6 · Generación automática de código. Ingeniería inversa.

- **Términos.** **generación de código** (`def-generacion-de-codigo`), **ingeniería inversa** (`def-ingenieria-inversa`), **esqueleto** (`def-esqueleto`). Enlazar herramienta de modelado (5.5).
- **Secciones.** Inventario antes de dibujar. Del código al diagrama. Del diagrama al esqueleto. Qué falta.
- **Ejemplo.** Cuatro archivos: `Perfil.java`, `Reproduccion.java`, `ContenidoReproducible.java`, `Episodio.java` (versión de 4.1 y 4.2). Tabla de inventario por clase: modificador, campos con tipo, constructores sobrecargados, accesores, firmas exactas. Comprobaciones: referencias nulas (`temporada` de `Episodio`), roles recíprocos (`Perfil.reproducciones` y `Reproduccion.perfil`), autorreferencia (`siguiente` en `Episodio`), dependencias del método de entrada (`reanudar`). Columna «inferido» y «supuesto». Esqueleto inverso en bloque `java`: firmas con cuerpo vacío o `throw new UnsupportedOperationException()`. Reglas ausentes del esqueleto: validación de `guardarPosicion` y comparación del 95 %. Medir: compilar el esqueleto y el diagrama revertido de los cuatro archivos.
- **Figura.** draw.io (`figuras/clases-reconstruidas.drawio`), clases UML reconstruidas de los cuatro archivos. Pie: indica lo inferido y lo supuesto.
- **Gráfico.** Ninguno: el inventario es una tabla de declaraciones.
- **Comprobación.** Con otros cuatro archivos, construir inventario, diagrama y esqueleto. Marcar abstractas, interfaces, visibilidad y relaciones sin inventar tipos. Listar tres reglas que el esqueleto no recupera.

## Gráficos

Ninguno. El RA describe estructura. Multiplicidades, firmas y relaciones no son series de datos. NF3 excluye gráficos de datos.

## Evaluación

| Origen | Apartados | Criterio (módulo) |
|---|---|---|
| Pregunta 8 · 4 | 5.1 a 5.4 | Modela cinco tipos con sus atributos. Para cada vínculo identifica extremos, tipo y multiplicidad en ambos sentidos. Justifica las relaciones múltiples y el par de instancias distintas. |
| Pregunta 9 · 2,5 | 5.1 y 5.2 | Protege el estado inicial y posterior. Define operaciones públicas de aumento y reducción. Justifica las validaciones y conserva el valor ante una petición inválida. |
| Actividad 3 RA5 | 5.6 | Cotejar las cuatro clases con la imagen. Verificar abstracción e interfaces sin inventar tipos. Revisar autorreferencia, roles y dependencias del método de entrada. |
| Actividad 3 RA5 | 5.1 a 5.6 | Todas las clases, abstractas e interfaces, visibilidad correcta, relaciones identificadas. |

## Pendiente

- Definir en el ED si 3.1 a 3.5 ya definen clase abstracta, interfaz o visibilidad. Si es así, enlazar y retirar las anclas de 5.1 y 5.2.
- Verificar con una ejecución las salidas de `guardarPosicion` y `descontar` y la compilación del esqueleto de 5.6.
- Confirmar las versiones de cuatro archivos Java de 5.6 (no existen en la carpeta del caso).
- Verificar la web oficial de UMLPad y de Lucidchart antes de enlazarlas.
- Verificar los símbolos UML y los extremos de flecha en el SVG exportado y en el PDF a tamaño real.
