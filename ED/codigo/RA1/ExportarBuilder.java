public class ExportarBuilder {
    // Una línea por registro: episodio;posición
    static String exportar(String[] episodios, int[] posiciones) {
        StringBuilder texto = new StringBuilder();
        for (int i = 0; i < episodios.length; i++) {
            texto.append(episodios[i]).append(';')
                 .append(posiciones[i]).append('\n');
        }
        return texto.toString();
    }

    public static void main(String[] args) {
        int n = args.length > 0 ? Integer.parseInt(args[0]) : 5000;
        String[] episodios = new String[n];
        int[] posiciones = new int[n];
        for (int i = 0; i < n; i++) {    // datos de prueba
            episodios[i] = "T" + (i / 10 + 1) + "E" + (i % 10 + 1);
            posiciones[i] = i * 7 % 1200;
        }
        long inicio = System.nanoTime();
        String texto = exportar(episodios, posiciones);
        long ns = System.nanoTime() - inicio;
        System.out.println("caracteres: " + texto.length());
        System.out.println("ns: " + ns);
    }
}
