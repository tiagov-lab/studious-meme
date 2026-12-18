import java.util.*;

public class Temporada {
    private final int numero;
    private final Serie serie;
    private final List<Episodio> episodios = new ArrayList<>();

    Temporada(Serie serie, int numero, int cantidad) {
        if (cantidad < 1) throw new IllegalArgumentException();
        this.serie = Objects.requireNonNull(serie);
        this.numero = numero;
        for (int i = 1; i <= cantidad; i++) {
            episodios.add(new Episodio("T" + numero + "E" + i, 1200, i, this));
        }
    }

    public Serie serie() { return serie; }
    public Episodio primerEpisodio() { return episodios.getFirst(); }

    public Optional<Episodio> siguienteDe(Episodio e) {
        int i = episodios.indexOf(e);
        if (i < 0) throw new IllegalArgumentException();
        return i + 1 < episodios.size() ? Optional.of(episodios.get(i + 1)) : Optional.empty();
    }
}
