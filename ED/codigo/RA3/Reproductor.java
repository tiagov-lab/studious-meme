record Reproductor(RepositorioProgreso historial, String dispositivo) {
    public int reanudar(String perfil, String episodio) {
        return historial.leer(perfil, episodio);
    }

    void pausar(String perfil, String episodio, int segundos) {
        historial.guardar(perfil, episodio, segundos);
    }
}
