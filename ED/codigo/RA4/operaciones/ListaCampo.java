class ListaCampo {
    private int suma; // segundos

    int total(int[] duracionesSegundos) {
        suma = 0;
        for (int segundos : duracionesSegundos) suma += segundos;
        return suma;
    }
}
