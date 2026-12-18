import java.util.*;

public class Episodio extends ContenidoReproducible {
    private final int numero;
    private final Temporada temporada;

    Episodio(String titulo, int duracion, int numero, Temporada temporada) {
        super(titulo, duracion);
        this.numero = numero;
        this.temporada = Objects.requireNonNull(temporada);
    }

    Temporada temporada() { return temporada; }

    public List<ContenidoReproducible> ofrecerAlTerminar() {
        Optional<Episodio> siguiente = temporada.siguienteDe(this);
        if (siguiente.isEmpty()) {
            siguiente = temporada.serie().temporadaSiguiente(temporada)
                                 .map(Temporada::primerEpisodio);
        }
        return siguiente.<List<ContenidoReproducible>>map(List::of).orElse(List.of());
    }
}
