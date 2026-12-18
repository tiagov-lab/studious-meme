# RA3 - Diseño y realización de pruebas

## Fallo de integración

El [historial de reproducción](<../../NF1 - Desarrollo de software e IDE/0.1 - Aplicación de vídeo.md#def-historial-reproduccion>) del servidor contiene tres registros en orden de llegada.

| Orden | Perfil | Episodio | Dispositivo | Posición |
|---:|---|---|---|---:|
| 1 | P1 | T1E1 | Ordenador | 1200 s · 20:00 |
| 2 | P1 | T1E2 | Ordenador | 480 s · 08:00 |
| 3 | P2 | T1E2 | Televisor | 900 s · 15:00 |

El móvil de `P1` abre T1E2 en 00:00 aunque el servidor conserva 480 s. En los ejemplos, la clase `Historial` guarda en memoria los registros que la aplicación guarda en el servidor.

## Lectura de las clases

El diagrama usa el lenguaje unificado de modelado (UML). Cada recuadro identifica un tipo y sus miembros.

![](figuras/clases-progreso.svg)

**Figura 11.** *Episodio y Pelicula heredan duracion y total de ContenidoReproducible. RepositorioProgreso declara operaciones sin implementarlas.*

- Una <a id="def-clase-abstracta"></a>**clase abstracta** es una [clase](<../../NF1 - Desarrollo de software e IDE/RA1 - Fases y herramientas del desarrollo de software/1.4 - Características de los lenguajes más difundidos.md#def-clase>) de la que no se pueden crear [instancias](<../../NF1 - Desarrollo de software e IDE/RA1 - Fases y herramientas del desarrollo de software/1.4 - Características de los lenguajes más difundidos.md#def-instancia>) directas. Las subclases concretas definen qué ofrecer cuando termina la reproducción.
- Una <a id="def-interfaz"></a>**interfaz** declara las operaciones que debe proporcionar una implementación. La operación `leer` recibe dos cadenas y devuelve un entero. `guardar` recibe además la posición y no devuelve ningún valor (`void`).
- Un <a id="def-enumerado"></a>**enumerado** define un conjunto cerrado de constantes. `Dispositivo` admite tres valores.
- El <a id="def-constructor-superior"></a>**constructor superior** es el constructor de la clase base que inicializa la parte común del objeto.

La [herencia](<../../NF1 - Desarrollo de software e IDE/RA1 - Fases y herramientas del desarrollo de software/1.4 - Características de los lenguajes más difundidos.md#def-herencia>) permite inicializar la duración y el título de cada episodio con `super`. La subclase guarda el código del episodio siguiente.

```java
public Episodio(String titulo, int duracion, String siguiente) {
    super(titulo, duracion);
    this.siguiente = siguiente;
}
```

El atributo privado `duracion` pertenece a cada contenido. El subrayado de `total` indica que es estático (`static`). Todas las instancias comparten el mismo contador.

La prueba del móvil debe detectar la versión que devuelve 0 y aceptar la que devuelve 480.
