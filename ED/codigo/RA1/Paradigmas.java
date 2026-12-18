import java.util.List;
import java.util.stream.IntStream;

public class Paradigmas {
    static int contarTerminados(int[] posiciones, int duracion) {
        int terminados = 0;
        for (int p : posiciones) {
            if (p * 100 >= duracion * 95) {
                terminados = terminados + 1;
            }
        }
        return terminados;
    }

    record Visionado(int posicion, int duracion) {
        boolean terminado() { return posicion * 100 >= duracion * 95; }
    }

    public static void main(String[] args) {
        // Programación imperativa
        int[] posiciones = {1200, 480, 1150, 1139};   // segundos
        int terminados = 0;
        for (int i = 0; i < posiciones.length; i++) {
            if (posiciones[i] >= 1140) {               // 95 % de 1200 s
                terminados = terminados + 1;
            }
        }
        System.out.println("imperativa: " + terminados);

        // Programación procedimental
        System.out.println("procedimental: " + contarTerminados(posiciones, 1200));

        // Programación orientada a objetos
        List<Visionado> visionados = List.of(new Visionado(1200, 1200),
                new Visionado(480, 1200), new Visionado(1150, 1200),
                new Visionado(1139, 1200));
        int t = 0;
        for (Visionado v : visionados) {
            if (v.terminado()) {
                t = t + 1;
            }
        }
        System.out.println("objetos: " + t);

        // Programación funcional
        long f = IntStream.of(posiciones)
                .filter(p -> p >= 1140)
                .count();
        System.out.println("funcional: " + f);
    }
}
