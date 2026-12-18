# ED · Lista de repaso del examen final

La versión 0.0.265 cubre las 34 competencias. Las referencias cuentan las 72 páginas desde la portada hasta el índice temático.

Revisión inicial del 18 de diciembre de 2026. El PDF de ED tenía 70 páginas en la versión 0.0.252 del commit `ed0516a`. Las páginas corresponden al contador del visor. La revisión incluye los seis resultados de aprendizaje (RA) y los dos casos comunes. Solo cuenta el contenido que recibe el estudiante.

Las diez preguntas del modelo suman 30 puntos. Las notas de cierre describen 90 minutos y dos preguntas de 5 puntos por RA. Usa el modelo para practicar las tareas. La distribución definitiva queda sin confirmar.

- Modelo. `Examen_de_ejemplo_Entornos_de_Desarrollo.pdf` (pp. 1–3).
- Cierre. `VC_CIERRE_ENTORNOS.docx`. Recomienda respuestas breves con una justificación y un ejemplo. Para Git prima explicar el trabajo del equipo.

## Cómo usar la lista

Marca una casilla cuando puedas hacer la tarea sin consultar los apuntes. **P** indica la pregunta del modelo. **C** indica un requisito de la clase de cierre. El PDF permite marcar las casillas y guardar el progreso. Las palabras en negrita indican la cobertura de los apuntes.

- **Cubierto** indica que el texto o la figura permiten resolver la tarea y justificar la respuesta.

## RA1 · Desarrollo de software

- [ ] **Cubierto · P1 y C · pp. 12–14 y 28–30.** Separar función y calidad. El 95 % determina qué episodio ofrecer. Una respuesta correcta en 3 s supera el objetivo de 2 s con 1000 consultas simultáneas. Guardar el historial en el servidor es una decisión de diseño.
- [ ] **Cubierto · P1 · pp. 12–14 y 16–17.** Explicar qué se obtiene antes de programar. Relacionar la entrevista con la especificación de requisitos y el diseño con los modelos y el cuaderno de carga. Indicar quién valida cada decisión.
- [ ] **Cubierto · C · pp. 13–14.** Resolver la duda sobre la igualdad. El analista confirma la regla con el cliente y la registra en la ERS. El programador incluye el segundo 1140. El equipo comprueba también 1139 y 1141 s antes de estudiar el cambio al 90 %.
- [ ] **Cubierto · P2 y C · pp. 6–8.** Explicar qué hace el compilador. Seguir el código objeto nativo hasta el ejecutable. Distinguir el trabajo del enlazador del que realiza el procesador. Comparar esta ruta con la interpretación.
- [ ] **Cubierto · P2 y C · pp. 7–8, 21 y 25.** Elegir qué distribuir. Con el JDK 21, la JVM 17 ejecuta la clase de destino 17 y rechaza la de destino 21. El JAR conserva el formato de clase. El entorno debe aportar las API y las dependencias.
- [ ] **Cubierto · C · p. 6.** Distinguir dos procesos del mismo archivo. Cada uno tiene estado y recursos propios. Los hilos de un proceso comparten datos y conservan pilas distintas. La figura 1 muestra la alternancia y el paralelismo.
- [ ] **Cubierto · C · pp. 8–9 y 14–16.** Comparar la suma en ensamblador y en Java. La JVM adapta la ejecución al procesador. Los dos programas que exportan el mismo historial tardan tiempos distintos aunque ambos usan Java.
- [ ] **Cubierto · C · pp. 10–12 y 57–62.** Distinguir clase e instancia. Justificar qué datos protege la encapsulación y qué comportamiento permite reutilizar la herencia.

# RA2 y RA3 · Programación y pruebas

## RA2 · Algoritmos y entornos de desarrollo

- [ ] **Cubierto · P3 y C · pp. 18–20.** Escribir e interpretar pseudocódigo. Identificar las entradas y salidas. Explicar la secuencia de pasos y señalar dónde se decide y dónde se repite.
- [ ] **Cubierto · P3 · pp. 19–23.** Recorrer una cantidad fija de datos. Distinguir el índice del contador condicional y del acumulador. Inicializar el máximo con el primer dato sin sumar ese dato dos veces.
- [ ] **Cubierto · P3 · pp. 20–23.** Calcular la media sin perder decimales después del bucle. Mostrar los resultados y elegir el mensaje. Comprobar qué ocurre en la igualdad para cada comparación. La traza incluye una variante con media decimal.
- [ ] **Cubierto · C · pp. 18–19.** Dibujar e interpretar un diagrama de flujo. Identificar la entrada y la salida. Seguir las dos ramas de una decisión hasta la unión. La figura 9 muestra una selección sin bucle.
- [ ] **Cubierto · P4 y C · pp. 20 y 23–24.** Justificar cuatro funciones de un entorno integrado de desarrollo (IDE) frente a un editor sencillo. La tabla de la página 20 relaciona cada necesidad con un resultado observable. El modelo pide tres funciones. El cierre pide cuatro.
- [ ] **Cubierto · C · pp. 20–26 y 49–50.** Comparar BlueJ y Eclipse con la misma operación. Distinguir el banco de objetos de la ejecución desde el punto de entrada. Localizar un diagnóstico y revisar cambios del repositorio desde el IDE.

## RA3 · Diseño y ejecución de pruebas

- [ ] **Cubierto · P5 · pp. 27–31 y 34–36.** Reproducir un fallo. Aislar el componente. Comprobar los argumentos que pasan entre componentes. Justificar el orden con la diferencia entre la lectura directa de 480 s y la respuesta de 0 s.
- [ ] **Cubierto · P5 y C · pp. 30–31 y 35–36.** Repetir el caso fallido para confirmar la corrección. Elegir otros casos de regresión y explicar qué fallo detectaría cada uno.
- [ ] **Cubierto · C · pp. 13 y 28–31.** Asignar responsables a cada nivel de prueba. Las figuras 6 y 12 relacionan las fases con las pruebas. La unidad puede pasar aunque el reproductor envíe al historial una clave incorrecta.
- [ ] **Cubierto · C · pp. 29–30 y 34–35.** Distinguir caja blanca y caja negra. Separar el nivel de prueba de su objetivo. Explicar cuándo se comprueba una función y cuándo se comprueba la integración.
- [ ] **Cubierto · C · pp. 29–30.** Elegir una prueba de sistema o de aceptación. Explicar qué se mide bajo carga y qué acceso se debe impedir en una prueba de seguridad.
- [ ] **Cubierto · C · pp. 32–33.** Calcular la cobertura de sentencias y de ramas. Identificar la salida sin probar. Explicar cómo una comprobación débil deja pasar un error con el 100 % de cobertura.
- [ ] **Cubierto · C · pp. 22–23 y 37–38.** Comparar los acumulados antes de cada suma con la vuelta terminada. Antes de calcular la media, la suma es 96 y el contador vale 3. El índice del bucle queda fuera de alcance.

# RA4 a RA6 · Cambios y diagramas

## RA4 · Refactorización y colaboración

- [ ] **Cubierto · P6 y C · pp. 42–45.** Distinguir una corrección de una refactorización. Explicar qué se gana al eliminar una copia. Comprobar que ambas versiones aplican la misma regla antes de extraerla. Revisar llamadas y repetir pruebas de límite.
- [ ] **Cubierto · C · pp. 43–45.** Aplicar Rename y Extract Method. Move cambia el receptor del cálculo de segundos. Pull Up permite que las dos subclases hereden la regla del 95 %. Revisar las referencias guardadas como texto.
- [ ] **Cubierto · C · pp. 45–46.** Aplicar Inline a la llamada privada. Las dos versiones devuelven 720 s en la posición 480 s y 0 s al terminar. Insertar el cuerpo de `alcanza95` en ambas subclases duplicaría la regla.
- [ ] **Cubierto · C · pp. 46–47.** Aplicar Convert Local Variable to Field. Al reiniciar el campo, la segunda llamada devuelve 300 s. Sin reinicio acumula 2100 s. Explicar por qué conviene la variable local.
- [ ] **Cubierto · P7 y C · pp. 47–51.** Distinguir Git de GitHub. Separar las tareas en ramas. Registrar cambios con mensajes que permitan reconstruir el historial. Explicar por qué publicar una rama conserva la versión estable.
- [ ] **Cubierto · P7 y C · pp. 51–56.** Revisar las diferencias en una solicitud de incorporación. Resolver un conflicto con la intención de los dos cambios. Probar el resultado y dejar fuera la tarea pendiente. La figura 21 muestra el historial.
- [ ] **Cubierto · C · pp. 53–54.** Elegir nombres que indiquen la función o la unidad. Distinguir `//` de `/* … */` y de `/** … */`. Identificar al autor con `@author`. Distinguir la primera versión con `@since` de la versión documentada con `@version`. Documentar el método con `@param` y `@return`. Generar y comprobar el HTML de Javadoc.

## RA5 · Diagramas de clases

- [ ] **Cubierto · P8 y C · pp. 57–62.** Obtener las clases de una descripción. Asignar atributos y operaciones con su visibilidad. Distinguir una clase concreta de una abstracta y de una interfaz.
- [ ] **Cubierto · P8 y C · pp. 60–62.** Elegir entre asociación simple y relación de parte y todo. Justificar la agregación o la composición según el ciclo de vida. Reconocer herencia y realización por sus símbolos.
- [ ] **Cubierto · P8 · pp. 61–62.** Leer las multiplicidades en ambos sentidos. Justificar una relación de muchos a muchos y dos vínculos con roles distintos entre las mismas clases. La figura 30 muestra ambos casos.
- [ ] **Cubierto · P9 y C · pp. 58–60.** Proteger un saldo privado mediante operaciones públicas. Rechazar importes inválidos sin cambiar el saldo. Comprobar también el importe exacto disponible.

## RA6 · Diagramas de comportamiento

- [ ] **Cubierto · C · pp. 65–70.** Elegir el diagrama según el dato buscado. Distinguir el objetivo del actor de los mensajes entre objetos. Diferenciar el flujo de actividades de los cambios de estado. Interpretar las claves de cada figura.
- [ ] **Cubierto · P10 y C · pp. 67–68.** Dibujar al actor y los componentes hasta el acceso a datos. Ordenar las llamadas y los retornos hasta la respuesta visible. Trazar las líneas de vida y las barras de activación. La figura 34 muestra la espera durante una llamada.

# Comprobación de la versión 0.0.265

- El JDK 21.0.13.1 compiló `Suma.java` para los dos destinos. Java 17.0.21.1 imprimió `5` con el formato 61 y rechazó el formato 65 con `UnsupportedClassVersionError`. El lanzador de Java 21 imprimió `5` al recibir el fuente.
- JUnit ejecutó las siete pruebas de `Limite95Test` y las tres de `OperacionesTest`. Las diez pasaron. Al aplicar la aserción de 300 s a la variante defectuosa se obtuvo el fallo esperado de 2100 s.
- La [especificación original](Especificacion-final.md) conserva los criterios de aceptación. Las páginas del plan siguiente corresponden a la revisión inicial de 70 páginas.

# Especificación de los cambios de la revisión inicial

**Estimación de 72 a 74 páginas.** Reservar hasta dos páginas para 4.1 y hasta dos para el resto. El máximo aceptado es de 80 páginas con los índices. Conservar los ejemplos de RA5 y RA6.

## 1. Completar las operaciones de Eclipse

En **4.1** ampliar «Herramientas y límites». Actualizar también `ED/RA4.md` para retirar el carácter opcional de las dos operaciones que exige el cierre. Usar los nombres del [menú Refactor de Eclipse](https://help.eclipse.org/latest/topic/org.eclipse.jdt.doc.user/reference/ref-menu-refactor.htm).

- Añadir `Rename` al atajo existente. Comparar `Move` con `Pull Up`. Indicar la clase de destino y mostrar qué llamada cambia. Conservar el ejemplo de `Extract Method`.
- Mostrar un método auxiliar de un solo uso antes y después de `Inline`. Comprobar que devuelve el mismo valor. Explicar por qué insertar la regla común en las dos subclases volvería a duplicarla.
- Mostrar la conversión de una variable local en un campo privado de instancia. Indicar dónde se inicializa. Comparar dos llamadas con datos distintos sobre el mismo objeto. Si la segunda conserva un valor indebido de la primera, descartar el cambio. Distinguir un campo de un parámetro.
- **Aceptación.** Para cada operación el lector puede elegir la orden y anticipar el cambio en el código. Los ejemplos muestran las referencias afectadas y una comprobación del comportamiento.

## 2. Corregir la ejecución y distribución

- **1.1.** Definir el proceso como una instancia en ejecución con estado y recursos propios. Identificar el hilo como unidad de ejecución que el sistema puede planificar. Distinguirlo del núcleo físico con la figura 1.
- **1.2 y 2.2.** Corregir la tabla y la comprobación de versiones. El destino necesita una JVM compatible con el formato de clase y las dependencias. Mostrar el caso de un JDK 21 que genera clases para Java 17 mediante [javac](https://docs.oracle.com/en/java/javase/21/docs/specs/man/javac.html). Explicar que el [lanzador de Java 21](https://docs.oracle.com/en/java/javase/21/docs/specs/man/java.html) también puede compilar un archivo fuente en memoria. Para un binario nativo exigir una plataforma compatible.
- **1.3.** Corregir la lectura de la figura 3. Separar el bytecode que genera el compilador de Java de las instrucciones nativas que produce la compilación en tiempo de ejecución. Relacionar el nivel de abstracción con el esfuerzo de programación. Remitir a las mediciones de 1.6 para justificar por qué el nivel por sí solo no determina la velocidad.
- **Aceptación.** El lector identifica qué recibe cada equipo y qué componente hace cada traducción. Puede explicar por qué dos versiones distintas pueden funcionar juntas.

## 3. Corregir los requisitos y las pruebas

- **1.5 y 3.1.** Clasificar el 95 % como regla funcional en ambos temas. Usar como requisito de calidad un tiempo máximo de respuesta con una carga definida. Indicar que el objetivo es ilustrativo. Mostrar cómo el programador consulta el caso de igualdad y el analista confirma el criterio que se prueba en 1140 s.
- **1.5.** Explicar que las pruebas detectan fallos en los casos ejecutados. Distinguir la prueba unitaria del desarrollador de la revisión independiente y de la aceptación del cliente.
- **2.3.** Alinear la traza con `Sesiones.java`. Antes de la primera suma el índice Java vale 0 y la suma vale 0. Tras completar esa vuelta la fila 1 muestra suma 8 y contador 1. Indicar dónde detenerse para comparar el estado tras la última vuelta.
- **Aceptación.** Las páginas 12 y 27 clasifican igual el requisito. El lector reproduce las ocho filas sin desplazar una vuelta los resultados.

## Comprobación de la entrega

Ejecutar solo los ejemplos nuevos o modificados. Generar ED con `python3 tools/build.py ED`. Revisar los enlaces y los saltos de página. Comprobar el ancho de las tablas y del código. Actualizar las referencias de esta lista con las páginas definitivas.
