import java.util.List;

public class Pelicula extends ContenidoReproducible implements Titulo {
    private final List<ContenidoReproducible> recomendaciones;

    public Pelicula(String titulo, int duracion, List<ContenidoReproducible> recomendaciones) {
        super(titulo, duracion);
        this.recomendaciones = List.copyOf(recomendaciones);
    }

    public List<ContenidoReproducible> ofrecerAlTerminar() { return recomendaciones; }
}
