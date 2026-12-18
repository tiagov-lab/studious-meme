# ED · Lista de repaso del examen final

**Los apuntes permiten abordar las diez preguntas del modelo.** Antes de estudiar las preguntas 1 y 2 conviene corregir dos explicaciones. La clase de cierre añade dos operaciones de Eclipse que faltan en el tema 4.1.

Revisión del 18 de diciembre de 2026. El PDF de ED tiene 70 páginas en la versión 0.0.252 del commit `ed0516a`. Las páginas corresponden al contador del visor. La revisión incluye los seis resultados de aprendizaje (RA) y los dos casos comunes. Solo cuenta el contenido que recibe el estudiante.

Las diez preguntas del modelo suman 30 puntos. Las notas de cierre describen 90 minutos y dos preguntas de 5 puntos por RA. Usa el modelo para practicar las tareas. La distribución definitiva queda sin confirmar.

- Modelo. `Examen_de_ejemplo_Entornos_de_Desarrollo.pdf` (pp. 1–3).
- Cierre. `VC_CIERRE_ENTORNOS.docx`. Recomienda respuestas breves con una justificación y un ejemplo. Para Git prima explicar el trabajo del equipo.

## Cómo usar la lista

Marca una casilla cuando puedas hacer la tarea sin consultar los apuntes. **P** indica la pregunta del modelo. **C** indica un requisito de la clase de cierre. El PDF permite marcar las casillas y guardar el progreso. Las palabras en negrita indican la cobertura de los apuntes.

- **Cubierto** indica que el texto o la figura permiten resolver la tarea y justificar la respuesta.
- **Revisar** indica que hay material para responder pero una explicación puede inducir a error o falta una parte.
- **Falta** indica que hay que añadir la operación.

## RA1 · Desarrollo de software

- [ ] **Revisar · P1 y C · pp. 12–13.** Pasar de una necesidad a un requisito comprobable. Separar la función pedida de la calidad exigida y de la solución técnica. El 95 % decide qué episodio ofrecer. Es una regla funcional.
- [ ] **Cubierto · P1 · pp. 12–13 y 16–17.** Explicar qué se obtiene antes de programar. Relacionar la entrevista con la especificación de requisitos y el diseño con los modelos y el cuaderno de carga. Indicar quién valida cada decisión.
- [ ] **Revisar · C · pp. 12–13.** Seguir un cambio hasta el mantenimiento. La figura 6 asigna roles por fase. Falta mostrar cómo el analista y el programador resuelven una duda sobre un requisito.
- [ ] **Cubierto · P2 y C · pp. 6–8.** Explicar qué hace el compilador. Seguir el código objeto nativo hasta el ejecutable. Distinguir el trabajo del enlazador del que realiza el procesador. Comparar esta ruta con la interpretación.
- [ ] **Revisar · P2 y C · pp. 7–8 y 20–24.** Explicar qué produce `javac` y cómo ejecuta el bytecode la máquina virtual de Java (JVM). Decidir qué distribuir en cada plataforma. La tabla de la página 8 exige una versión incorrecta en algunos casos.
- [ ] **Revisar · C · p. 6.** Distinguir archivo y proceso en memoria. Explicar qué comparten los hilos y cuándo se ejecutan en paralelo. La figura 1 muestra el reparto entre núcleos. La definición de proceso omite su estado.
- [ ] **Revisar · C · pp. 8–15.** Comparar el esfuerzo de programación y la portabilidad a bajo y alto nivel. Explicar por qué hace falta medir el rendimiento. La comparación de tiempos usa dos versiones en Java y falta relacionarla con el nivel del lenguaje.
- [ ] **Cubierto · C · pp. 10–12 y 55–60.** Distinguir clase e instancia. Justificar qué datos protege la encapsulación y qué comportamiento permite reutilizar la herencia.

# RA2 y RA3 · Programación y pruebas

## RA2 · Algoritmos y entornos de desarrollo

- [ ] **Cubierto · P3 y C · pp. 18–20.** Escribir e interpretar pseudocódigo. Identificar las entradas y salidas. Explicar la secuencia de pasos y señalar dónde se decide y dónde se repite.
- [ ] **Cubierto · P3 · pp. 19–23.** Recorrer una cantidad fija de datos. Distinguir el índice del contador condicional y del acumulador. Inicializar el máximo con el primer dato sin sumar ese dato dos veces.
- [ ] **Cubierto · P3 · pp. 20–23.** Calcular la media sin perder decimales después del bucle. Mostrar los resultados y elegir el mensaje. Comprobar qué ocurre en la igualdad para cada comparación. La traza incluye una variante con media decimal.
- [ ] **Cubierto · C · pp. 18–19.** Dibujar e interpretar un diagrama de flujo. Identificar la entrada y la salida. Seguir las dos ramas de una decisión hasta la unión. La figura 9 muestra una selección sin bucle.
- [ ] **Cubierto · P4 y C · pp. 20 y 23–24.** Justificar cuatro funciones de un entorno integrado de desarrollo (IDE) frente a un editor sencillo. La tabla de la página 20 relaciona cada necesidad con un resultado observable. El modelo pide tres funciones. El cierre pide cuatro.
- [ ] **Cubierto · C · pp. 20–25 y 47–48.** Comparar BlueJ y Eclipse con la misma operación. Distinguir el banco de objetos de la ejecución desde el punto de entrada. Localizar un diagnóstico y revisar cambios del repositorio desde el IDE.

## RA3 · Diseño y ejecución de pruebas

- [ ] **Cubierto · P5 · pp. 26–30 y 33–35.** Reproducir un fallo. Aislar el componente. Comprobar los argumentos que pasan entre componentes. Justificar el orden con la diferencia entre la lectura directa de 480 s y la respuesta de 0 s.
- [ ] **Cubierto · P5 y C · pp. 29–30 y 34–35.** Repetir el caso fallido para confirmar la corrección. Elegir otros casos de regresión y explicar qué fallo detectaría cada uno.
- [ ] **Revisar · C · pp. 12 y 27–29.** Relacionar cada nivel de prueba con una fase y un responsable. La figura 12 permite hacerlo. La página 12 atribuye todas las pruebas a otra persona y promete demostrar la ausencia de errores.
- [ ] **Cubierto · C · pp. 28–29 y 33–34.** Distinguir caja blanca y caja negra. Separar el nivel de prueba de su objetivo. Explicar cuándo se comprueba una función y cuándo se comprueba la integración.
- [ ] **Cubierto · C · pp. 28–29.** Elegir una prueba de sistema o de aceptación. Explicar qué se mide bajo carga y qué acceso se debe impedir en una prueba de seguridad.
- [ ] **Cubierto · C · pp. 31–32.** Calcular la cobertura de sentencias y de ramas. Identificar la salida sin probar. Explicar cómo una comprobación débil deja pasar un error con el 100 % de cobertura.
- [ ] **Revisar · C · pp. 21–23 y 36–37.** Usar un punto de interrupción. Inspeccionar variables y avanzar paso a paso hasta localizar el primer valor incorrecto. El ejemplo de la página 37 sirve de guía. La página 23 compara dos momentos distintos del bucle.

# RA4 a RA6 · Cambios y diagramas

## RA4 · Refactorización y colaboración

- [ ] **Cubierto · P6 y C · pp. 41–44.** Distinguir una corrección de una refactorización. Explicar qué se gana al eliminar una copia. Comprobar que ambas versiones aplican la misma regla antes de extraerla. Revisar llamadas y repetir pruebas de límite.
- [ ] **Revisar · C · pp. 42–44.** Renombrar y extraer un método en Eclipse. Explicar qué referencias actualiza el IDE y cuáles requieren revisión manual. Falta distinguir el traslado general de un método del traslado a una superclase.
- [ ] **Falta · C · 4.1.** Usar `Inline` para sustituir una llamada por el cuerpo del método. Explicar cuándo se perdería la ventaja de tener una sola copia.
- [ ] **Falta · C · 4.1.** Usar `Convert Local Variable to Field`. Explicar cuánto tiempo conserva el objeto el valor y qué riesgo aparece en la llamada siguiente.
- [ ] **Cubierto · P7 y C · pp. 45–49.** Distinguir Git de GitHub. Separar las tareas en ramas. Registrar cambios con mensajes que permitan reconstruir el historial. Explicar por qué publicar una rama conserva la versión estable.
- [ ] **Cubierto · P7 y C · pp. 49–54.** Revisar las diferencias en una solicitud de incorporación. Resolver un conflicto con la intención de los dos cambios. Probar el resultado y dejar fuera la tarea pendiente. La figura 20 muestra el historial.
- [ ] **Cubierto · C · pp. 51–52.** Elegir nombres que indiquen la función o la unidad. Distinguir `//` de `/* … */` y de `/** … */`. Identificar al autor con `@author`. Distinguir la primera versión con `@since` de la versión documentada con `@version`. Documentar el método con `@param` y `@return`. Generar y comprobar el HTML de Javadoc.

## RA5 · Diagramas de clases

- [ ] **Cubierto · P8 y C · pp. 55–60.** Obtener las clases de una descripción. Asignar atributos y operaciones con su visibilidad. Distinguir una clase concreta de una abstracta y de una interfaz.
- [ ] **Cubierto · P8 y C · pp. 58–60.** Elegir entre asociación simple y relación de parte y todo. Justificar la agregación o la composición según el ciclo de vida. Reconocer herencia y realización por sus símbolos.
- [ ] **Cubierto · P8 · pp. 59–60.** Leer las multiplicidades en ambos sentidos. Justificar una relación de muchos a muchos y dos vínculos con roles distintos entre las mismas clases. La figura 29 muestra ambos casos.
- [ ] **Cubierto · P9 y C · pp. 56–58.** Proteger un saldo privado mediante operaciones públicas. Rechazar importes inválidos sin cambiar el saldo. Comprobar también el importe exacto disponible.

## RA6 · Diagramas de comportamiento

- [ ] **Cubierto · C · pp. 63–68.** Elegir el diagrama según el dato buscado. Distinguir el objetivo del actor de los mensajes entre objetos. Diferenciar el flujo de actividades de los cambios de estado. Interpretar las claves de cada figura.
- [ ] **Cubierto · P10 y C · pp. 65–66.** Dibujar al actor y los componentes hasta el acceso a datos. Ordenar las llamadas y los retornos hasta la respuesta visible. Trazar las líneas de vida y las barras de activación. La figura 33 muestra la espera durante una llamada.

# Especificación de los cambios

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
