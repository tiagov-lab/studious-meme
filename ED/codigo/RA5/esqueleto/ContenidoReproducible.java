import java.util.*;

public abstract class ContenidoReproducible {
    protected final String titulo;
    protected final int duracion; // segundos

    protected ContenidoReproducible(String titulo, int duracion) {
        throw new UnsupportedOperationException();
    }

    public String titulo() {
        throw new UnsupportedOperationException();
    }
    public int duracion() {
        throw new UnsupportedOperationException();
    }
    public abstract List<ContenidoReproducible> ofrecerAlTerminar();
}
