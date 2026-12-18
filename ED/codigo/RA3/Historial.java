import java.util.HashMap;
import java.util.Map;

public class Historial implements RepositorioProgreso {
    private record Clave(String perfil, String episodio) {}
    private final Map<Clave, Integer> segundos = new HashMap<>();

    public void guardar(String perfil, String episodio, int posicion) {
        segundos.put(new Clave(perfil, episodio), posicion);
    }

    public int leer(String perfil, String episodio) {
        return segundos.getOrDefault(new Clave(perfil, episodio), 0);
    }
}
