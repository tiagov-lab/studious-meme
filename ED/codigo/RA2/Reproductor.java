public record Reproductor(Historial historial, String dispositivo) {

    public int reanudar(String perfil, String episodio) {
        return historial.leer(perfil, episodio);
    }
}
