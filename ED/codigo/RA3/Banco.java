class Banco {
    public static void main(String[] args) {
        var historial = new Historial();
        var ordenador = new Reproductor(historial, "ordenador");
        ordenador.pausar("P1", "T1E2", 480);
        var movil = new Reproductor(historial, "movil");
        System.out.println(historial.leer("P1", "T1E2"));
        System.out.println(movil.reanudar("P1", "T1E2"));
    }
}
