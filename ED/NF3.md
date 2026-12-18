# Especificación de NF3. Diagramas UML

En esta especificación, «Ampliación» indica que el material del curso no trata el tema. Los apuntes no muestran esa marca, no citan el curso y no usan personajes: los perfiles son `P1` y `P2` (AGENTS.md).

## Alcance y fuentes

Redactar RA5 y RA6 en los once archivos existentes. Conservar los títulos del plan docente de MP0487. Usar el castellano técnico de NF1 y NF2. Excluir ejercicios, soluciones y tarjetas. Usar Java solo para código y draw.io para todas las figuras (`figuras/<nombre>.drawio` exportado a SVG con `python3 tools/export_drawio.py`).

- El plan docente fija los apartados 5.1 a 5.6 y 6.1 a 6.5.
- Títulos del plan docente: NF3 «Introducción al diseño orientado a objetos»; bloque 5 «Elaboración de diagramas de clases»; bloque 6 «Elaboración de diagramas de comportamiento».
- El material didáctico de NF3 y las cápsulas VC5 y VC6 fijan los términos y el alcance.
- La Actividad 3 (RA5 y RA6) y el examen de ejemplo (preguntas 8 a 10) sirven para comprobar el nivel. Usar datos de «Seguir viendo». No reproducir sus enunciados ni sus soluciones.
- Conflictos entre fuentes y decisión:
  - El enunciado de RA6 y el material NF3 (p.17) escriben `<<extends>>`. Usar `«extend»` en la figura.
  - La plantilla de RA6 pide una imagen. El enunciado detalla cuatro participaciones de un actor y siete del otro. Contar las asociaciones por actor aunque compartan objetivo.
  - El enunciado de RA5 pide un diagrama desde cuatro clases Java. El módulo pide además construir desde requisitos. Cubrir ambos sentidos en 5.1 a 5.6.
  - El examen de ejemplo usa competiciones y cuentas. Los apuntes usan el caso común. Conservar la forma de cada pregunta.
  - La especificación del módulo pide Mermaid. El repositorio usa draw.io para las figuras y los gráficos: decisión del autor (17-12-2026).

## Caso y conocimientos previos

El caso es «Seguir viendo». P1 pausa la serie en el ordenador. Al día siguiente reanuda en el móvil. El modelo fija ocho tipos.

| Tipo | Papel en el modelo |
|---|---|
| `Perfil` | Cero a muchas reproducciones. |
| `Reproduccion` | Asocia un perfil con un contenido. Protege la posición. Comprueba el 95 %. |
| `ContenidoReproducible` | Clase abstracta. Conserva la duración. Declara qué ofrecer al terminar. |
| `Episodio`, `Pelicula` | Especializan el contenido. |
| `Serie`, `Temporada` | Serie contiene una o más temporadas. Temporada contiene uno o más episodios. Cada parte depende de su todo. |
| `RepositorioProgreso` | Interfaz. Una implementación en memoria sirve de doble de prueba. |

Los datos de P1 son: episodio de 1200 s, pausa en el segundo 480, reanudación en 08:00, siguiente episodio al 95 %.

| Origen | Qué se da por aprendido | Uso en NF3 |
|---|---|---|
| 1.3 y 1.4 | Clase, instancia, herencia con dos perfiles | Aquí se define la notación completa (5.1, 5.2) |
| 3.1 a 3.5 | Figura mínima: clase abstracta, interfaz, enumerado, subclases | 5.1 la amplía |
| 4.1 y 4.2 | Versión tras extraer el método común | 5.5 y 5.6 la reconstruyen |
| 3.7 | Doble de prueba de `RepositorioProgreso` | Realización en 5.3 |
| RA5 | Operaciones del modelo | Los mensajes de RA6 deben coincidir |

Antes de redactar, generar el registro de definiciones de ED. Enlazar la primera mención de cada concepto previo con la clave exacta. No repetir NF1 ni NF2.

## Contenido por tema

- **5.1.** Definir clase con nombre, atributos y operaciones. Indicar tipo, parámetros y retorno. Relacionar `+` público, `-` privado y `#` protegido con Java (NF3 PDF p.9). `~` paquete es Ampliación: no está en el material del curso. Situar UML: versiones 1.0, 1.x y 2.0, OMG, y la tríada clases, secuencia y casos de uso (NF3 PDF p.7). Incluir constructor, sobrecarga, miembro estático y operación abstracta. Mostrar `Reproduccion` y `Perfil` en un diagrama de clases (draw.io, `figuras/clases-perfil-reproduccion.drawio`). El lector debe leer y escribir una firma.
- **5.2.** Distinguir clase abstracta, interfaz y clase concreta con la operación «qué ofrecer al terminar». Mostrar dos objetos `Reproduccion` con estado propio y un dato compartido. Separar encapsulación y ocultación. Proteger la posición: validar signo y límite, rechazar sin cambiar el estado. Para practicar descuentos, usar los créditos de alquiler. Validar signo y disponibilidad antes de descontar. Comprobar el límite exacto. Mostrar que un modificador libre anularía la regla. El lector debe diseñar una clase con estado protegido (pregunta 9).
- **5.3.** Presentar las cuatro familias de relaciones (el curso trata siete: asociación, reflexiva, composición, agregación, dependencia, generalización, realización; UF3_2 pp.6–11). Composición y agregación son formas más fuertes de asociación (NF3 PDF p.10). La navegabilidad es Ampliación: el texto del curso no la define. Mostrar una figura por familia. Bajo cada una, traducir los dos sentidos de lectura a frases. Separar la dirección de navegación de la cantidad de instancias.
- **5.4.** Fijar la notación: multiplicidad, roles, navegabilidad (Ampliación), estereotipos, notas. Modelar «Mi lista» como muchos a muchos entre `Perfil` y título. Modelar el pase compartido (dos perfiles distintos, anfitrión e invitado). El lector debe modelar cinco tipos con vínculos y multiplicidades en ambos sentidos (pregunta 8).
- **5.5.** Comparar herramientas de modelado por edición, exportación y generación de código. El material de NF3 usa el modelador de Visual Studio y UMLPad. El plan docente (p.2) recomienda Draw de LibreOffice, Lucidchart y ArgoUML. Los enunciados de la Actividad 3 citan Lucidchart. Los apuntes usan draw.io. El modelador de Visual Studio genera código desde el diagrama de clases y hace ingeniería inversa (NF3 PDF 3.1.1 y 3.1.2, pp.11–13). Exportar la figura de clases a SVG y comprobarla en el PDF.
- **5.6.** Inventariar las declaraciones de cuatro archivos Java antes de dibujar: modificadores, constructores sobrecargados, accesores, firmas. Comprobar referencias nulas y roles recíprocos. Separar lo inferido de lo supuesto. Generar el esqueleto inverso. Identificar qué reglas y cuerpos faltan. Comprobar la autorreferencia, los dos roles entre clases y las dependencias de un método de entrada (Actividad 3).
- **6.1.** Partir del reparto del curso: estructura estática (clases) y dinámica (comportamiento); los diagramas de comportamiento «no son estructurales» (NF3 PDF p.15). Las «cinco vistas» son Ampliación: no están en el material del curso. Comparar cinco vistas con la reanudación de la serie: casos de uso, secuencia, comunicación, actividad, estados. Indicar qué información se pierde en cada paso. Reservar la estructura estable para RA5.
- **6.2.** Construir la tabla de permisos con dos actores. Dibujar los actores fuera del límite del sistema y los objetivos en elipses. Mostrar `«include»` con flecha discontinua desde el caso base. Mostrar `«extend»` desde la extensión al caso base, con punto de extensión y condición. Relaciones del curso: comunicación, extensión, inclusión, generalización y límite del sistema (NF3 PDF p.17). «Escenario» es Ampliación: el curso no lo define. Aplicar a «Mi lista» (añadir, quitar, recuperar) y al control parental (tres comprobaciones, observación opcional, autorizar o denegar excluyentes). Usar alternativas si ambas salidas son obligatorias. Vincular cada restricción con su caso.
- **6.3.** Dibujar la secuencia pantalla, servicio, repositorio, contenido con un diagrama de secuencia de draw.io (`figuras/secuencia-reanudacion.drawio`). Justificar cada participante. Ordenar las llamadas de arriba abajo. Distinguir petición y retorno. Usar mensajes síncronos (cabeza llena, el emisor queda bloqueado), asíncronos (cabeza abierta) y respuesta discontinua; la activación es un rectángulo sombreado (NF3 PDF p.18). El fragmento `alt` es Ampliación. Ingeniería inversa de secuencias: NF3 PDF 7.1. Mostrar parámetros, líneas de vida y barras de activación. Separar el recorrido correcto del perfil nuevo y de la serie sin datos. Cada llamada al dominio es una operación de RA5 (pregunta 10).
- **6.4.** El curso solo dice «Indica quién habla con quién y en qué orden» (VC6 p.18). Reutilizar los participantes y mensajes de 6.3. La numeración es Ampliación. Numerar las llamadas anidadas (1, 1.1, 1.1.1). Reconstruir el orden desde los números. Dibujarlo en draw.io (`figuras/comunicacion-reanudacion.drawio`): objetos como rectángulos unidos por enlaces, mensajes numerados con una flecha pequeña de sentido a lo largo del enlace. Revisar la figura en el PDF.
- **6.5.** Dibujar el flujo de autorización con formas de actividad de draw.io (`figuras/actividad-autorizacion.drawio`) con los términos del curso: nodo inicial, nodo final, transición, nodo de decisión (rombo), barras de sincronización (línea gruesa) y nodo de fusión (NF3 PDF p.16). Distinguir elección de bifurcación y sincronización. El diagrama de estados es Ampliación: no está en el material del curso. Dibujar los estados de una reproducción de P1 con formas de estado de draw.io (`figuras/estados-reproduccion.drawio`). Indicar evento y condición de cada transición. Comprobar la pausa y el 95 %.

## Figuras de casos de uso

Dibujar los casos de uso en draw.io con formas UML reales: actor (figura de palo) fuera de un rectángulo que marca el límite del sistema, cada caso como elipse. Marcar `«include»` y `«extend»` con flechas discontinuas de punta abierta y la etiqueta del estereotipo. Comprobar los símbolos UML y los extremos de flecha en el SVG exportado y en el PDF a tamaño real.

## Calendario y evaluación

- NF3: del 13/11 al 03/12/2026 (Cronograma).
- Actividad 3 (RA5 y RA6): entrega el 03/12/2026. Notas el 17/12.
- Videoconferencias de NF3: 19/11 y 26/11 a las 17:00.
- Cierre: la videoconferencia de cierre es el 17/12/2026 a las 17:00 (VC Cierre; Cronograma). El Cronograma también escribe «Cierre 18 de diciembre»: conflicto sin resolver. Usar el 17/12 de la videoconferencia.
- Cada RA tiene su evaluación continua (EC) y su prueba final. Con la EC superada (mínimo 5), la nota es 70 % EC y 30 % prueba final. Con la EC menor de 5, el 100 % depende de la prueba final (Plan docente p.6).

## Gráficos

NF3 no necesita gráficos de datos. Las figuras de UML transmiten el contenido. No convertir multiplicidades ni recuentos de actores en gráficos.

## Evaluación

- Pregunta 8: apartados 5.1 a 5.4.
- Pregunta 9: apartados 5.1 y 5.2.
- Pregunta 10: apartado 6.3.
- Actividad 3 RA5: 5.6, con la comprobación de abstractas, interfaces, visibilidad y relaciones.
- Actividad 3 RA6: 6.2, con identificación previa, envío antes de borrar, recuperar o calificar, y tres entregas antes de aprobar o suspender.

## Criterios de entrega

- Definir cada término nuevo una vez con ancla única y negrita. Desarrollar cada sigla al introducirla.
- Presentar el problema antes de cada figura. Añadir un pie que interprete la figura. Numerar las figuras.
- Generar cada figura con draw.io (`figuras/<nombre>.drawio` y su `.svg`, exportado con `python3 tools/export_drawio.py`). Comprobar símbolos UML, extremos de flecha y nombres completos en el SVG exportado y en el PDF a tamaño real.
- Mantener coherencia entre RA5 y RA6: cada mensaje de 6.3 nombra una operación de 5.1.
- Revisar la prosa con el catálogo local de Claudisms. Compilar el código Java nuevo. Registrar cualquier comprobación pendiente.
- Generar ED con `python3 tools/build.py ED`. Revisar índice, enlaces y cortes de página.
