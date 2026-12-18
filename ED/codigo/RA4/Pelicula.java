public class Pelicula extends ContenidoReproducible {
    public Pelicula(String titulo, int duracion) {
        super(titulo, duracion);
    }

    public boolean completo(long posicion) {
        return alcanzaUmbral(posicion);
    }

    public String ofrecerAlTerminar() {
        return "recomendaciones";
    }
}
