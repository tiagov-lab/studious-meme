import java.util.HashMap;
import java.util.Map;

public class Historial {

    // Clave "perfil/episodio" -> posición en segundos.
    private final Map<String, Integer> posiciones = new HashMap<>();

    public void guardar(String perfil, String episodio, int posicion) {
        posiciones.put(perfil + "/" + episodio, posicion);
    }

    // Devuelve 0 si la pareja perfil-episodio no existe.
    public int leer(String perfil, String episodio) {
        return posiciones.getOrDefault(perfil + "/" + episodio, 0);
    }
}
