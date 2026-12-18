# RA2 - Instalación y uso de entornos de desarrollo

El RA1 dejó tres decisiones del caso Faro: la búsqueda de la última reproducción de Ana, la regla del 95 % y la elección del episodio siguiente. Este RA las expresa como algoritmos, las comprueba a mano y las ejecuta en dos entornos de desarrollo: [BlueJ](https://www.bluej.org/) y [Eclipse](https://eclipseide.org/). Un tercer algoritmo resume ocho sesiones de reproducción de Ana, en minutos.

| Sesión | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Duración (min) | 8 | 12 | 20 | 5 | 15 | 10 | 18 | 8 |

La aplicación calcula la media, la sesión más larga y cuántas sesiones duran menos de 10 minutos. Si la media llega a 12 minutos, muestra «Objetivo cumplido». La duración de una sesión mide cuánto tiempo ve Ana la aplicación seguida. Es una magnitud distinta de la posición dentro de un episodio.

El proyecto Java del RA se llama Faro y tiene tres [clases](<../RA1 - Fases y herramientas del desarrollo de software/1.4 - Características de los lenguajes más difundidos.md#def-clase>): `Historial`, `Reproductor` e `Inicial`. Los temas producen tres resultados.

- Una traza manual con los resultados esperados de cada algoritmo (2.1 y 2.3).
- El mismo proyecto abierto en BlueJ y en Eclipse, con el resultado de la traza (2.2 a 2.5).
- Un archivo JAR que se ejecuta fuera del entorno y un script que lo construye (2.6 y 2.7).

Los ejemplos de consola usan el [JDK](<../RA1 - Fases y herramientas del desarrollo de software/1.2 - Código fuente, objeto y ejecutable. Virtualización.md#def-jdk>) de [OpenJDK](https://openjdk.org/) 21.0.13.1.
