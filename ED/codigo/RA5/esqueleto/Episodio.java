import java.util.*;

public class Episodio extends ContenidoReproducible {
    private final int numero;
    private final Temporada temporada;

    Episodio(String titulo, int duracion, int numero, Temporada temporada) {
        super(titulo, duracion);
        throw new UnsupportedOperationException();
    }

    Temporada temporada() {
        throw new UnsupportedOperationException();
    }

    public List<ContenidoReproducible> ofrecerAlTerminar() {
        throw new UnsupportedOperationException();
    }
}
