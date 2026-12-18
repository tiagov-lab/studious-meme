import java.util.*;

public class RepositorioEnMemoria implements RepositorioProgreso {
    // En el catálogo de prueba el nombre del perfil y el título de la serie son únicos.
    private final Map<String, Reproduccion> datos = new HashMap<>();

    private String clave(Perfil p, Serie s) {
        return p.nombre().length() + ":" + p.nombre() + s.titulo();
    }

    public void guardar(Reproduccion r) {
        if (!(r.contenido() instanceof Episodio e)) throw new IllegalArgumentException();
        datos.put(clave(r.perfil(), e.temporada().serie()), r);
    }

    public Optional<Reproduccion> ultima(Perfil perfil, Serie serie) {
        return Optional.ofNullable(datos.get(clave(perfil, serie)));
    }
}
