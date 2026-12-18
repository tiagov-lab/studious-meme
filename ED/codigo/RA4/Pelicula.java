public class Pelicula extends ContenidoReproducible {
    public Pelicula(String titulo, int duracion) {
        super(titulo, duracion);
    }

    public boolean completo(long posicion) {
        return alcanza95(posicion);
    }

    public String ofrecerAlTerminar() {
        return "recomendaciones";
    }
}
