import java.util.*;

public class Serie implements Titulo {
    private final String titulo;
    private final List<Temporada> temporadas = new ArrayList<>();

    public Serie(String titulo, int... cantidades) {
        this.titulo = Objects.requireNonNull(titulo);
        if (cantidades.length == 0) throw new IllegalArgumentException();
        for (int n : cantidades) temporadas.add(new Temporada(this, temporadas.size() + 1, n));
    }

    public String titulo() { return titulo; }
    public Temporada primeraTemporada() { return temporadas.getFirst(); }

    public Optional<Temporada> temporadaSiguiente(Temporada t) {
        int i = temporadas.indexOf(t);
        if (i < 0) throw new IllegalArgumentException();
        return i + 1 < temporadas.size() ? Optional.of(temporadas.get(i + 1)) : Optional.empty();
    }
}
