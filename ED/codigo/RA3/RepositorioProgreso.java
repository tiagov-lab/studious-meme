public interface RepositorioProgreso {
    void guardar(String perfil, String episodio, int posicion);
    int leer(String perfil, String episodio);
}
