import java.util.*;

public abstract class ContenidoReproducible {
    protected final String titulo;
    protected final int duracion; // segundos

    protected ContenidoReproducible(String titulo, int duracion) {
        if (duracion <= 0) throw new IllegalArgumentException();
        this.titulo = Objects.requireNonNull(titulo);
        this.duracion = duracion;
    }

    public String titulo() { return titulo; }
    public int duracion() { return duracion; }
    public abstract List<ContenidoReproducible> ofrecerAlTerminar();
}
