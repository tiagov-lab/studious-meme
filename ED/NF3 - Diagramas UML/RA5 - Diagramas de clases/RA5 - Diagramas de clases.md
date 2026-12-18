# RA5 - Elaboración de diagramas de clases

El lenguaje unificado de modelado (<a id="def-uml"></a>**UML**, Unified Modeling Language) representa la estructura y el comportamiento de un sistema. El [Object Management Group](https://www.omg.org/spec/UML/About-UML) (OMG) mantiene la especificación. Tras UML 1.0, las revisiones 1.x precisaron la notación. UML 2.0 amplió la representación de las interacciones.

Un <a id="def-diagrama-de-clases"></a>**diagrama de clases** muestra los tipos de datos del sistema y las relaciones estables entre ellos. Un diagrama de casos de uso muestra qué quiere conseguir el usuario. Uno de secuencia ordena las llamadas que atienden su petición.

## Del requisito a las clases

El móvil debe reanudar T1E2 en 08:00 para el [perfil](<../../NF1 - Desarrollo de software e IDE/0.1 - Aplicación de vídeo.md#def-perfil>) P1. El ordenador guardó 480 s para P1 y 900 s para P2. Si la aplicación guardara la posición en el episodio, la última pausa de P2 sustituiría a la de P1.

![](figuras/nucleo.svg)

**Figura 23.** *Cada reproducción enlaza un perfil con un contenido. Dos perfiles pueden compartir el episodio y conservar posiciones distintas.*

El modelo amplía el de la [figura 11](<../../NF2 - Pruebas, optimización y Git/RA3 - Diseño y ejecución de pruebas/RA3 - Diseño y ejecución de pruebas.md#def-clase-abstracta>). El repositorio devuelve la última reproducción de una serie para un perfil. Así, el móvil obtiene el episodio y la posición en una sola consulta.
