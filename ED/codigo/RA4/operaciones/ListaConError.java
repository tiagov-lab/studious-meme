class ListaConError {
    private int suma = 0; // segundos

    int total(int[] duracionesSegundos) {
        for (int segundos : duracionesSegundos) suma += segundos;
        return suma;
    }
}
