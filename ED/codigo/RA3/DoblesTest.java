import java.nio.file.Path;
import java.util.ArrayList;
import java.util.List;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.io.TempDir;
import static org.junit.jupiter.api.Assertions.*;

class DoblesTest {
    static class Dummy implements RepositorioProgreso {
        public void guardar(String p, String e, int s) { fail(); }
        public int leer(String p, String e) { return fail(); }
    }

    static class StubRepositorio extends Dummy {
        public int leer(String p, String e) { return 480; }
    }

    record Pausa(String perfil, String episodio, int segundos) {}

    static class EspiaRepositorio extends Dummy {
        final List<Pausa> llamadas = new ArrayList<>();
        public void guardar(String p, String e, int s) {
            llamadas.add(new Pausa(p, e, s));
        }
    }

    static class Mock extends Dummy {
        private final Pausa esperada;
        private int veces;

        Mock(Pausa esperada) { this.esperada = esperada; }

        public void guardar(String p, String e, int s) {
            assertEquals(esperada, new Pausa(p, e, s));
            assertEquals(1, ++veces);
        }

        void verificar() { assertEquals(1, veces); }
    }

    @Test void dispositivo() {
        assertEquals("movil", new Reproductor(new Dummy(), "movil").dispositivo());
    }

    @Test void respuestaFija() {
        var movil = new Reproductor(new StubRepositorio(), "movil");
        assertEquals(480, movil.reanudar("P1", "T1E2"));
    }

    @Test void registro() {
        var espia = new EspiaRepositorio();
        new Reproductor(espia, "ordenador").pausar("P1", "T1E2", 480);
        assertEquals(List.of(new Pausa("P1", "T1E2", 480)), espia.llamadas);
    }

    @Test void expectativa() {
        var mock = new Mock(new Pausa("P1", "T1E2", 480));
        new Reproductor(mock, "ordenador").pausar("P1", "T1E2", 480);
        mock.verificar();
    }

    @Test void memoriaYDisco(@TempDir Path carpeta) {
        var archivo = carpeta.resolve("historial.properties");
        var memoria = new Historial();
        comprobar(memoria, memoria);
        comprobar(new HistorialArchivo(archivo), new HistorialArchivo(archivo));
    }

    private void comprobar(RepositorioProgreso origen, RepositorioProgreso destino) {
        new Reproductor(origen, "ordenador").pausar("P1", "T1E2", 480);
        var movil = new Reproductor(destino, "movil");
        assertEquals(480, movil.reanudar("P1", "T1E2"));
    }
}
