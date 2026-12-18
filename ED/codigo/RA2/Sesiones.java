public class Sesiones {

    public static void main(String[] args) {
        int[] duraciones = {8, 12, 20, 5, 15, 10, 18, 8};  // minutos
        int contador = 0;                        // sesiones < 10 min
        int suma = 0;
        int maximo = duraciones[0];              // la primera duración
        for (int i = 0; i < duraciones.length; i++) {
            int d = duraciones[i];
            suma = suma + d;
            if (d > maximo) {
                maximo = d;
            }
            if (d < 10) {                      // estricta: 10 no cuenta
                contador = contador + 1;
            }
        }
        double media = (double) suma / 8;
        System.out.println("Media: " + media + " min");
        System.out.println("Máximo: " + maximo + " min");
        System.out.println("Sesiones de menos de 10 min: " + contador);
        if (media >= 12) {                       // inclusiva: 12 cumple
            System.out.println("Objetivo cumplido");
        } else {
            System.out.println("Objetivo no cumplido");
        }
    }
}
