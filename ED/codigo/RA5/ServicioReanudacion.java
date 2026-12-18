import java.util.*;

public class ServicioReanudacion {
    private final RepositorioProgreso repositorio;

    public ServicioReanudacion(RepositorioProgreso repositorio) {
        this.repositorio = Objects.requireNonNull(repositorio);
    }

    public Optional<Reproduccion> reanudar(Perfil perfil, Serie serie) {
        Optional<Reproduccion> ultima = repositorio.ultima(perfil, serie);
        if (ultima.isEmpty() || !ultima.get().estaCompleta()) return ultima;
        return ultima.get().contenido().ofrecerAlTerminar().stream().findFirst()
                     .map(c -> new Reproduccion(perfil, c, 0));
    }
}
