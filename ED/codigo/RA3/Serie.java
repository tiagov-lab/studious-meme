class Serie {
    public static void main(String[] args) {
        for (int p = 1137; p <= 1143; p++) {
            int estricta = p * 100L > 1200L * 95 ? 0 : p;
            System.out.printf("%d %d %d%n", p, Medidas.segundoDeInicio(p, 1200), estricta);
        }
    }
}
