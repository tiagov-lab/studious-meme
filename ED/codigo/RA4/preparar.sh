#!/usr/bin/env bash
# Crea la revisión inicial fuera de los apuntes. Ejecutar desde RA4.
set -eu
destino=$(mktemp -d)
mkdir "$destino/seguirviendo"
cp ../RA3/{Historial,RepositorioProgreso,PerfilesTest}.java "$destino/seguirviendo"
cp ../RA3/defecto/Inicial.java "$destino/seguirviendo/Reproductor.java"
cp {Episodio,Pelicula,Perfil,Reproduccion}.java "$destino/seguirviendo"
cp UmbralTest.java "$destino"
awk '/Comprueba el 95/ {n=NR-1} {linea[NR]=$0}
     /void validar/ {fin=NR}
     END {for(i=1;i<=NR;i++) if(i<n || i>=fin) print linea[i]}' \
    ContenidoReproducible.java > "$destino/seguirviendo/ContenidoReproducible.java"
cd "$destino/seguirviendo"
sed -i 's/return alcanzaUmbral(posicion);/validar(posicion);\n        return posicion * 100 >= duracion() * 95;/' Pelicula.java Episodio.java
sed -i 's/100 >=/100 >/' Episodio.java
printf '%s\n' "$destino"
