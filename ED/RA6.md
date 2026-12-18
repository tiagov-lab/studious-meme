# Especificación de RA6. Diagramas de comportamiento

## Alcance
Redactar seis archivos: el resumen y 6.1 a 6.5. Tras el RA, el lector elige la vista adecuada, dibuja las cinco vistas de comportamiento con draw.io y las lee. El caso es la reanudación de P1. Quedan fuera la estructura estable (RA5), el código Java y los diagramas de despliegue o de componentes.

## Entradas y salidas

| Entrada de | Apartado | Se usa en |
|---|---|---|
| RA5 | 5.1 Operaciones de `Perfil`, `Reproduccion`, `ContenidoReproducible`, `Episodio`, `Pelicula`, `Serie`, `Temporada`, `RepositorioProgreso` | 6.3 a 6.5: cada mensaje nombra una de ellas |
| RA5 | 5.2 Validación de la posición y comprobación del 95 % | 6.3 (guarda), 6.5 (estados) |
| RA5 | 5.4 «Mi lista» como muchos a muchos | 6.2 |
| RA2 | Diagrama de flujo y pseudocódigo de la búsqueda de P1 | 6.1, 6.5 |
| RA3 | Casos de límite 1139 s, 1140 s, 1201 s | 6.5 |
| **Salida** | Fin del módulo. Lo reutilizan la evaluación final y la Actividad 3 RA6 | 6.2 |

Operaciones del «Modelo fijo» de RA5 que usan los mensajes de RA6. Los nombres, parámetros y retornos son los de RA5:

- `ServicioReanudacion.reanudar(perfil, serie): Optional<Reproduccion>`: el servicio es el componente de control.
- `RepositorioProgreso.ultima(perfil, serie): Optional<Reproduccion>` y `RepositorioProgreso.guardar(r)`.
- `Reproduccion.estaCompleta()`: evalúa `posición * 100 >= duración * 95` con `long`.
- `Reproduccion.guardarPosicion(segundo): boolean`: rechaza signo negativo o mayor que la duración sin cambiar el estado.
- `Reproduccion.posicion()` y `Reproduccion.contenido()`.
- `ContenidoReproducible.ofrecerAlTerminar()`: abstracta. `Episodio` devuelve el siguiente episodio o ninguno; `Pelicula` devuelve las recomendaciones.
- `Temporada.siguienteDe(episodio)`, `Serie.temporadaSiguiente(temporada)` y `Temporada.primerEpisodio()`: el cambio de temporada.

## Resumen del RA
- Presentar el caso: P1 pulsa «Seguir viendo» en el móvil y la aplicación consulta el historial.
- Elegir una vista según la pregunta: quién hace qué, en qué orden, con qué mensajes, por qué camino, en qué estado.
- Dibujar las cinco vistas con la misma petición y conservar los participantes entre secuencia y comunicación.
- Ligar cada mensaje a una operación del RA5.
- Datos del caso: episodio de 1200 s, pausa en 480 s (08:00), umbral en 1140 s (19:00).

## 6.1 · Tipo. Campo de aplicación.
- **Fuente del curso.** Los diagramas de comportamiento muestran la estructura dinámica; los de clases, la estructura estática (cápsulas VC5 p.3, VC6 p.3, UF3_1 p.4). Representan procesos y formas de uso, no estructura: «No son diagramas estructurales, son diagramas conceptuales de manejo, de flujo y de la secuencia de un programa» (NF3 PDF p.15). Un diagrama de comportamiento puede no nombrar ninguna clase del diagrama de clases. Se usan de modo jerárquico: primero uno sencillo con pocas etapas.
- **Términos.** **Diagrama de comportamiento** (`def-diagrama-de-comportamiento`); **vista** (`def-vista-uml`). Enlazar «diagrama de clases» y «diagrama de flujo» a RA5 y RA2.
- **Ampliación: no está en el material del curso.** Las «cinco vistas» (casos de uso, secuencia, comunicación, actividad, estados) son la organización de esta especificación. El curso reparte los diagramas en estático y dinámico (arriba) y el plan docente lista los diagramas en 6.2 a 6.5 (actividad y estados comparten 6.5).
- **Secciones.** Qué describe un diagrama de comportamiento · Cinco vistas, una petición · Qué se pierde en cada paso · Cuándo usar cada vista.
- **Ejemplo.** Tabla con la reanudación de la serie en las cinco vistas: casos de uso (objetivo «Seguir viendo»), secuencia (orden de las llamadas), comunicación (quién habla con quién), actividad (decisión del 95 %), estados (reproducción en pausa). Columna «se pierde»: casos de uso pierde el orden; secuencia pierde la vista de enlaces; comunicación pierde el tiempo visual; actividad pierde los objetos; estados pierde otros participantes. Sin bloque de código.
- **Figura.** Ninguna. La tabla basta.
- **Gráfico.** Ninguno: no hay datos numéricos.
- **Comprobación.** Dada la pregunta «¿en qué orden responde cada componente?», el lector elige la secuencia y justifica. Con «¿qué estados tiene una pausa?», elige estados.

## 6.2 · Diagrama de casos de uso. Actores, escenario, relación de comunicación.
- **Términos.** **Caso de uso** (`def-caso-de-uso`); **actor** (`def-actor`); **límite del sistema** (`def-limite-del-sistema`); **escenario** (`def-escenario`); **relación de comunicación** (`def-relacion-de-comunicacion`); **«include»** (`def-include`); **«extend»** (`def-extend`); **punto de extensión** (`def-punto-de-extension`); **precondición** (`def-precondicion`).
- **Relaciones del curso (NF3 PDF p.17).** Comunicación, extensión, inclusión, generalización y límite del sistema. La extensión y la inclusión solo se dan entre casos de uso. El curso escribe `<<extends>>`; en la figura se usa `«extend»` (ver «Alcance y fuentes» de NF3).
- **Ampliación: no está en el material del curso.** «Escenario» (`def-escenario`, plan docente 6.2) no está definido en el texto del curso.
- **Secciones.** Actores y objetivos · Tabla de permisos · «Mi lista» · Control parental · Escenario de un caso.
- **Ejemplo 1, «Mi lista».** Actor `Titular de perfil`. Casos: Añadir título, Quitar título, Recuperar título. Todos incluyen «Identificarse» (`«include»`, discontinua, desde el caso base). Quitar conserva el historial. Recuperar restaura la pertenencia. Recuperar requiere un título quitado antes (precondición).
- **Ejemplo 2, control parental.** Actores `Perfil infantil` (solicita acceso) y `Persona responsable`. Casos: Solicitar acceso, Resolver solicitud, Verificar perfil, Verificar clasificación, Verificar plan, Añadir observación, Autorizar, Denegar. Resolver solicitud incluye las tres verificaciones. Añadir observación es `«extend»` de Resolver solicitud, con punto de extensión «revisión» y condición «la persona responsable decide comentar». Autorizar y Denegar son alternativas excluyentes (nota, sin `«extend»`).
- **Tabla de permisos.** Filas: seis casos más Identificarse. Columnas: dos actores. Marcar una vez por actor aunque dos casos compartan objetivo.
- **Figura.** Dos figuras en draw.io (`figuras/casos-mi-lista.drawio`, `figuras/casos-control-parental.drawio`). Rectángulo con título = límite del sistema. Actores (figura de palo) fuera del rectángulo. Casos como elipses. Asociaciones con línea continua. `«include»` como flecha discontinua de punta abierta con la etiqueta «include», desde el caso base; `«extend»` como flecha discontinua de punta abierta con la etiqueta «extend», desde la extensión al caso base. Pie: nombrar el punto de extensión y la condición.
- **Gráfico.** Ninguno: recuentos de actores se leen en la tabla.
- **Comprobación.** Con la Actividad 3 (plataforma de cursos, dos actores) el lector cuenta 4 asociaciones del estudiante y 7 del profesor, coloca Identificarse como inclusión de los demás, y marca tres entregas como condición de Aprobar y Suspender. No se reproduce el enunciado en la nota.

## 6.3 · Diagrama de secuencia.
- **Términos.** **Diagrama de secuencia** (`def-diagrama-de-secuencia`); **línea de vida** (`def-linea-de-vida`); **activación** (`def-activacion`); **mensaje** (`def-mensaje`); **retorno** (`def-retorno`); **fragmento alternativo** (`def-fragmento-alternativo`).
- **Notación del curso (NF3 PDF p.18).** Mensajes síncronos: llamada a un método; el emisor queda bloqueado hasta que termina; flecha con cabeza llena. Mensajes asíncronos: terminan al instante y crean un hilo nuevo; flecha con cabeza abierta. La respuesta se dibuja con flecha discontinua. Cada participante tiene su línea de vida; la activación (hilo de ejecución) es un rectángulo sombreado sobre la línea de vida. Ingeniería inversa: Visual Studio genera el diagrama de secuencia de un método (NF3 PDF 7.1, pp.18–20).
- **Ampliación: no está en el material del curso.** El fragmento `alt`.
- **Secciones.** Participantes y justificación · Recorrido correcto · Perfil nuevo y serie sin datos · Cómo leer el diagrama.
- **Ejemplo.** Mensajes en orden (flujo fijado en «De la pantalla al historial»):
  1. `P1 → Pantalla`: pulsar «Seguir viendo».
  2. `Pantalla → Servicio`: `reanudar(perfil, serie)`.
  3. `Servicio → RepositorioProgreso`: `ultima(perfil, serie)`. Retorno: la `Reproduccion` (T1E2, 480 s).
  4. `Servicio → Reproduccion`: `estaCompleta()`. Retorno: falso.
  5. Si falso: el servicio devuelve T1E2 en 08:00.
  - Segunda figura, T1E2 guardado en 1140 s: `estaCompleta()` devuelve verdadero. `Servicio → Reproduccion`: `contenido()`, retorno T1E2. `Servicio → T1E2 : Episodio`: `ofrecerAlTerminar()`. `T1E2 → T1 : Temporada`: `siguienteDe(T1E2)`, retorno vacío (último de la temporada). `T1E2 → T1`: `serie()`. `T1E2 → serie : Serie`: `temporadaSiguiente(T1)`, retorno T2. `T1E2 → T2 : Temporada`: `primerEpisodio()`, retorno T2E1. `Servicio`: crea `Reproduccion(perfil, T2E1, 0)` con un mensaje «create». Retorno a la pantalla: T2E1 en 00:00.
  6. `Servicio → Pantalla`: título y posición. `Pantalla → P1`: presenta.
- **Alternativa.** Perfil nuevo: `ultima` devuelve ausente. El servicio omite `estaCompleta()` y devuelve «la serie fuera de la fila». Una `alt` con dos ramas.
- **Figura.** Diagrama de secuencia en draw.io (`figuras/secuencia-reanudacion.drawio`): participantes y actor, líneas de vida con barras de activación, retornos con flecha discontinua, fragmento `alt` con su `else`. Caso del 95 % en una segunda figura (`figuras/secuencia-95.drawio`) con 1140 s. Pie: indicar que las barras cubren el trabajo de cada participante y que cada llamada al dominio es una operación del RA5.
- **Gráfico.** Ninguno: el orden no es una serie de datos.
- **Comprobación.** Con P2 (T1E2, 900 s, `estaCompleta()` falso) el lector dibuja la secuencia con retorno 15:00. Con una película al 95 % sustituye `Episodio` por `Pelicula`.

## 6.4 · Diagrama de comunicación. Objetos, mensajes.
- **Términos.** **Diagrama de comunicación** (`def-diagrama-de-comunicacion`); **numeración jerárquica** (`def-numeracion-jerarquica`). Enlazar mensaje y línea de vida a 6.3.
- **Fuente del curso.** Solo la cápsula VC6 p.18: «Indica quién habla con quién y en qué orden».
- **Ampliación: no está en el material del curso.** La numeración jerárquica (1, 1.1, 1.1.1) y la figura con enlaces.
- **Secciones.** Mismos participantes, otra vista · Mensajes numerados · Reconstruir el orden · Qué se gana y qué se pierde.
- **Ejemplo.** Mismos participantes y mensajes que la segunda figura de 6.3 (1140 s): `1: reanudar(perfil, serie)` a `Servicio`, `1.1: ultima(perfil, serie)` a `RepositorioProgreso`, `1.2: estaCompleta()` y `1.3: contenido()` a `Reproduccion`, `1.4: ofrecerAlTerminar()` a `T1E2`, `1.4.1: siguienteDe(T1E2)` y `1.4.2: serie()` a `T1`, `1.4.3: temporadaSiguiente(T1)` a `video`, `1.4.4: primerEpisodio()` a `T2`, `1.5: «create»` a la nueva `Reproduccion`. El lector reconstruye el orden desde los números.
- **Figura.** draw.io (`figuras/comunicacion-reanudacion.drawio`): objetos como rectángulos `nombre : Tipo`, enlaces continuos entre ellos, mensajes numerados (1, 1.1, 1.1.1) con el nombre de la operación y una flecha pequeña de sentido a lo largo del enlace. Revisar los números legibles en el PDF.
- **Gráfico.** Ninguno.
- **Comprobación.** Dados los números 1, 1.1, 1.2, 1.2.1, 1.3 en una figura nueva, el lector reconstruye el orden y dice quién llama a quién.

## 6.5 · Diagrama de actividad. Diagrama de estados.
- **Términos.** **Diagrama de actividad** (`def-diagrama-de-actividad`); **decisión** (`def-decision`); **guarda** (`def-guarda`); **bifurcación y sincronización** (`def-bifurcacion`); **diagrama de estados** (`def-diagrama-de-estados`); **estado** de un diagrama de estados (`def-estado-uml`; distinto del estado de un objeto, `def-estado`, RA5 · 5.2); **transición** (`def-transicion`); **evento** (`def-evento`).
- **Términos del curso (NF3 PDF p.16).** Nodo inicial (punto), nodo final (punto con circunferencia), transición (flecha entre estados), nodo de decisión (rombo), barras de sincronización (línea gruesa negra) y nodo de fusión (Merge Node, recibe varias transiciones y emite una). Las barras separan y unen el flujo; en inglés, fork y join. Siempre hay un único estado inicial y un único estado final.
- **Ampliación: no está en el material del curso.** El diagrama de estados: solo lo nombran el plan docente 6.5 y el artículo UML p.3 (lista de diagramas).
- **Secciones.** Actividad: autorización · Elección frente a paralelismo · Estados de una reproducción · Comprobar pausa y 95 %.
- **Ejemplo actividad.** Control parental: nodo inicial → Recibir solicitud → barra de sincronización que separa (fork) en Verificar perfil, Verificar clasificación, Verificar plan → barra que une (join) → nodo de decisión `[las tres correctas]` → Autorizar / `[alguna falla]` → Denegar → nodo de fusión → Notificar → nodo final. Añadir observación opcional dentro de la revisión.
- **Ejemplo estados.** Una reproducción de P1 en T1E2: `[*] → EnCurso` (iniciar); `EnCurso → EnPausa` (pausar, `guardarPosicion(480)`); `EnPausa → EnCurso` (reanudar en 480 s); `EnCurso → Completa` (guardar con `estaCompleta()` verdadero, 1140 s); `EnPausa → Completa` (guardar con 1140 s); `Completa → [*]`. Rechazo de 1201 s: sin transición, estado intacto (nota).
- **Figura.** Dos en draw.io: diagrama de actividad (`figuras/actividad-autorizacion.drawio`; rombo para decisión, barras de sincronización (línea gruesa) rotuladas `fork` y `join`, guardas en las aristas) y diagrama de estados (`figuras/estados-reproduccion.drawio`) con evento `[condición]` en cada transición. Pie: indicar que 1139 s deja `EnPausa` y 1140 s da `Completa`.
- **Gráfico.** Ninguno: ambos diagramas son de proceso, sin serie de datos.
- **Comprobación.** Con la posición 1139 s y luego 1140 s el lector recorre el diagrama de estados y da el estado final. Con tres comprobaciones y una fallida marca la decisión.

## Gráficos
Ninguno. Las cinco vistas son figuras UML bajo **Figura**. Los datos del RA (480 s, 1139 s, 1140 s, 1201 s) son puntos de prueba, no series. Un gráfico de líneas no aporta nada que la tabla de 6.1 o 6.5 no diga.

## Evaluación
- Pregunta 10 del examen de ejemplo: apartado 6.3, mensajes con operaciones del RA5.
- Actividad 3 RA6: apartado 6.2. Criterios del módulo:
  - Cuatro participaciones de un actor y siete del otro, contadas por actor.
  - Identificación previa para cualquier caso.
  - Envío previo para eliminar, recuperar o calificar.
  - Tres entregas obligatorias antes de aprobar o suspender.
  - Comunicación del resultado y evaluación.
  - Imagen con nombres completos y extremos de flecha visibles.
- Resultado de aprendizaje RA6 (módulo): «Genera diagramas de comportamiento valorando su importancia».

## Pendiente
- Verificar los símbolos UML y los extremos de flecha en el SVG exportado y en el PDF a tamaño real.
- Fijar con RA5 los nombres de la lista de operaciones.
