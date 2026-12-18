class Medidas {
    static int segundoDeInicio(int posicion, int duracion) { // segundos
        if (posicion < 0 || posicion > duracion) {
            throw new IllegalArgumentException();
        }
        if ((long) posicion * 100 >= (long) duracion * 95) {
            return 0;
        }
        return posicion;
    }

    static int maximo(int[] datos) {
        int mayor = datos[0]; // La entrada tiene al menos un dato.
        for (int dato : datos) {
            if (dato > mayor) mayor = dato;
        }
        return mayor;
    }

    static int buscar(int[] ids, int clave) {
        int inicio = 0;
        int fin = ids.length - 1;
        while (inicio <= fin) {
            int centro = inicio + (fin - inicio) / 2;
            if (clave == ids[centro]) return centro;
            if (clave < ids[centro]) fin = centro - 1;
            else inicio = centro + 1;
        }
        return -1;
    }
}
