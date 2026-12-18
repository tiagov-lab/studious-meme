# RA1 - Desarrollo de software

Ana pausa un episodio de la serie Faro en el ordenador y lo retoma en el móvil. La aplicación de vídeo decide qué episodio le ofrece y en qué segundo empieza. El RA sigue esa decisión desde el programa que se ejecuta hasta la forma de trabajar del equipo que lo construye.

- 1.1 explica qué se ejecuta: el programa, sus procesos y sus hilos.
- 1.2 explica qué archivos permiten ejecutar un programa y qué hace la máquina virtual de Java.
- 1.3 y 1.4 explican cómo se expresa un programa: niveles, paradigmas y lenguajes.
- 1.5 y 1.7 explican cómo se decide qué construir y cómo se organiza el trabajo.
- 1.6 compara dos programas con la misma salida mediante cuatro medidas.

Faro tiene dos temporadas de dos episodios: T1E1, T1E2, T2E1 y T2E2. Cada episodio dura 1200 s (20:00). La aplicación guarda un registro cada vez que un perfil deja de ver un episodio. Los registros van del más antiguo al más reciente.

| Orden | Perfil | Episodio | Dispositivo | Posición |
|---:|---|---|---|---:|
| 1 | Ana | T1E1 | Ordenador | 1200 s · 20:00 |
| 2 | Ana | T1E2 | Ordenador | 480 s · 08:00 |
| 3 | Bruno | T1E2 | Televisor | 900 s · 15:00 |

En el móvil, la fila «Seguir viendo» ofrece a Ana T1E2 en 08:00. Bruno ve T1E2 en 15:00. Un episodio cuenta como terminado al llegar al 95 % de su duración, es decir, a 1140 s (19:00). Desde ese segundo, la aplicación ofrece el episodio siguiente en 00:00.

Los ejemplos usan la consola (Bash) y el kit de desarrollo de Java de [OpenJDK](https://openjdk.org/), versión 21.0.13.1. El RA no necesita un entorno de desarrollo integrado. El RA2 los presenta.
