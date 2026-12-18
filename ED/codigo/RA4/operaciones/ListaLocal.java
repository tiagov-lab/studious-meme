class ListaLocal {
    int total(int[] duracionesSegundos) {
        int suma = 0;
        for (int segundos : duracionesSegundos) suma += segundos;
        return suma;
    }
}
