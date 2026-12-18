import java.util.*;

public class Perfil {
    private final String nombre;
    private final List<Reproduccion> reproducciones = new ArrayList<>();

    public Perfil(String nombre) { this.nombre = Objects.requireNonNull(nombre); }
    public String nombre() { return nombre; }
    public List<Reproduccion> reproducciones() { return List.copyOf(reproducciones); }

    void registrar(Reproduccion r) {
        if (r.perfil() != this) throw new IllegalArgumentException();
        reproducciones.add(r);
    }
}
