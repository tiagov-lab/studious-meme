import java.util.Arrays;

public class Comunes {
    // Cuenta los identificadores descargados que siguen en el servidor.
    static int comunes(int[] descargados, int[] servidor) {
        int total = 0;
        for (int id : descargados)          // n vueltas
            for (int otro : servidor)       // n comparaciones por vuelta
                if (id == otro) total++;
        return total;
    }

    // El catálogo del servidor está ordenado por identificador.
    static int comunesOrdenado(int[] descargados, int[] servidor) {
        int total = 0;
        for (int id : descargados)                       // n vueltas
            if (Arrays.binarySearch(servidor, id) >= 0)  // O(log n) por vuelta
                total++;
        return total;
    }

    public static void main(String[] args) {
        int n = 1024;
        int[] servidor = new int[n];
        int[] descargados = new int[n];
        for (int i = 0; i < n; i++) {
            servidor[i] = 2 * i;       // identificadores pares
            descargados[i] = i;        // la mitad sigue en el servidor
        }
        int a = comunes(descargados, servidor);
        int b = comunesOrdenado(descargados, servidor);
        if (a != b) throw new AssertionError();
        System.out.println(a);
    }
}
