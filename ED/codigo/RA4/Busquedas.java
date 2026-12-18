public class Busquedas {
    record Resultado(int indice, int visitas) {}

    static Resultado lineal(int[] ids, int clave) {
        int visitas = 0;
        for (int i = 0; i < ids.length; i++) {
            visitas++;
            if (ids[i] == clave) return new Resultado(i, visitas);
        }
        return new Resultado(-1, visitas);
    }

    // Los identificadores son únicos y están en orden creciente.
    static Resultado binaria(int[] ids, int clave) {
        int inicio = 0;
        int fin = ids.length - 1;
        int visitas = 0;
        while (inicio <= fin) {
            int centro = inicio + (fin - inicio) / 2;
            int id = ids[centro];
            visitas++;
            if (id == clave) return new Resultado(centro, visitas);
            if (id < clave) inicio = centro + 1;
            else fin = centro - 1;
        }
        return new Resultado(-1, visitas);
    }

    public static void main(String[] args) {
        int[] catalogo = {10, 20, 30, 40, 50, 60, 70, 80};
        for (int clave : new int[]{10, 40, 70, 80, 85}) {
            Resultado a = lineal(catalogo, clave);
            Resultado b = binaria(catalogo, clave);
            if (a.indice() != b.indice()) throw new AssertionError(clave);
            System.out.printf("%d %d %d %d%n", clave, a.indice(),
                              a.visitas(), b.visitas());
        }
        for (int n = 1; n <= 1024; n *= 2) {
            int[] ids = new int[n];
            for (int i = 0; i < n; i++) ids[i] = i;
            System.out.printf("n=%d %d %d%n", n, lineal(ids, n).visitas(),
                              binaria(ids, n).visitas());
        }
    }
}
