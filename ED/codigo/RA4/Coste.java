class Coste {
    static boolean completo(long posicion, long duracion) {
        return posicion * 100 >= duracion * 95;
    }

    static boolean conLimite(long posicion, long limite) {
        return posicion * 100 >= limite;
    }

    static long medir(boolean precalcular, long duracion) {
        long inicio = System.nanoTime();
        long limite = duracion * 95;
        int completos = 0;
        for (int i = 0; i < 10_000_000; i++) {
            long posicion = i % (duracion + 1);
            if (precalcular ? conLimite(posicion, limite) : completo(posicion, duracion)) {
                completos++;
            }
        }
        long ns = System.nanoTime() - inicio;
        System.out.println(completos + " completos en " + ns + " ns");
        return ns;
    }

    public static void main(String[] args) {
        for (int vuelta = 0; vuelta < 4; vuelta++) {
            medir(false, 1200);
            medir(true, 1200);
        }
    }
}
