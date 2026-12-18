import org.junit.jupiter.api.Test;
import static org.junit.jupiter.api.Assertions.assertEquals;

class PerfilesTest {
    @Test void separaPerfiles() {
        var h = new Historial();
        h.guardar("P1", "T1E1", 1200);
        h.guardar("P1", "T1E2", 480);
        h.guardar("P2", "T1E2", 900);
        var movil = new Reproductor(h, "movil");
        assertEquals(480, movil.reanudar("P1", "T1E2"));
        assertEquals(900, movil.reanudar("P2", "T1E2"));
        assertEquals(1200, movil.reanudar("P1", "T1E1"));
        assertEquals(0, movil.reanudar("P3", "T1E2"));
    }
}
