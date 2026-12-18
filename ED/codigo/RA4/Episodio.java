public class Episodio extends ContenidoReproducible {
    private final String siguiente;

    public Episodio(String titulo, int duracion, String siguiente) {
        super(titulo, duracion);
        this.siguiente = siguiente;
    }

    public boolean completo(long posicion) {
        return alcanzaUmbral(posicion);
    }

    public String ofrecerAlTerminar() {
        return siguiente == null ? "recomendaciones" : siguiente + " en 00:00";
    }
}
