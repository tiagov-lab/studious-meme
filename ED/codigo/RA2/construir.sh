#!/usr/bin/env bash
set -e                                  # para en el primer fallo
rm -rf out video.jar                    # 1. limpiar
javac -d out *.java                     # 2. compilar
java -cp out Inicial | grep -q "reanudar(perfil, episodio): 480"   # 2b. comprobar
jar cfe video.jar Inicial -C out .      # 3. empaquetar
java -jar video.jar                     # 4. ejecutar
