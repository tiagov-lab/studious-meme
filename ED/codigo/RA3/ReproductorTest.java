import org.junit.jupiter.api.Test;
import static org.junit.jupiter.api.Assertions.assertEquals;

class ReproductorTest {
    @Test
    void cambiaDeDispositivo() {
        var historial = new Historial();
        historial.guardar("P1", "T1E2", 480);
        var movil = new Reproductor(historial, "movil");

        assertEquals(480, movil.reanudar("P1", "T1E2"));
    }
}
