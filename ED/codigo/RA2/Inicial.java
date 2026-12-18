public class Inicial {
    // Guarda la posición de P1 en T1E2 y la lee de dos formas
    public static void main(String[] args) {
        Historial historial = new Historial();
        historial.guardar("P1", "T1E2", 480);   // P1 detiene T1E2
        Reproductor movil = new Reproductor(historial, "movil");
        int leido = historial.leer("movil", "T1E2");   // defecto
        System.out.println("leer(dispositivo, episodio): " + leido);
        System.out.println("reanudar(perfil, episodio): "
                + movil.reanudar("P1", "T1E2"));
    }
}
