#!/usr/bin/env bash
# Ejecutar desde RA3. Admite la ruta del lanzador como primer argumento.
set -eu
junit=${1:-../junit.jar}
dir=$(mktemp -d)
echo "Registros en $dir"

ejecutar() {
    java -jar "$junit" execute --disable-ansi-colors --fail-if-no-tests \
        --class-path "$1" "${@:2}"
}

# Una prueba fallida debe dar el diagnóstico previsto.
comprobar_fallo() {
    local registro=$1 esperado=$2
    shift 2
    if ejecutar "$@" > "$registro" 2>&1; then
        echo "No se detectó el defecto en $registro" >&2
        exit 1
    fi
    grep -F "$esperado" "$registro"
}

javac -cp "$junit" -d "$dir/inicial" RepositorioProgreso.java \
    Historial.java defecto/Inicial.java ReproductorTest.java Banco.java
java -cp "$dir/inicial" Banco
comprobar_fallo "$dir/Inicial.log" 'expected: <480> but was: <0>' \
    "$dir/inicial" -c ReproductorTest

javac -cp "$junit" -d "$dir/out" *.java ../RA1/Exportar*.java
java -cp "$dir/out" Banco
ejecutar "$dir/out" -c ReproductorTest > "$dir/Reproductor.log"

# Reproduce el máximo incorrecto sin editar los fuentes del proyecto.
sed 's/int mayor = datos\[0\]/int mayor = 0/' Medidas.java > "$dir/Medidas.java"
javac -d "$dir/negativos" "$dir/Medidas.java"
comprobar_fallo "$dir/MaximoInicial.log" 'expected: <-2> but was: <0>' \
    "$dir/negativos:$dir/out" -c MedidasTest
ejecutar "$dir/out" -c MedidasTest > "$dir/Medidas.log"
ejecutar "$dir/out" --scan-class-path > "$dir/Regresion.log"
cat "$dir/Regresion.log"
