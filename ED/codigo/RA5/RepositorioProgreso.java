import java.util.Optional;

public interface RepositorioProgreso {
    void guardar(Reproduccion r);
    Optional<Reproduccion> ultima(Perfil perfil, Serie serie);
}
