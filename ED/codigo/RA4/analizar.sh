#!/usr/bin/env bash
# Busca las dos variantes de la regla del 95 % en el directorio actual.
awk '/return posicion \* 100 >=? duracion\(\) \* 95;/ {
    lugar[++n] = FILENAME ":" FNR
}
END {
    if (n > 1)
        for (i = 1; i <= n; i++) print lugar[i], "D01 posible lógica duplicada"
}' Episodio.java Pelicula.java
