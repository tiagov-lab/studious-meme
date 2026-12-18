import org.junit.jupiter.api.Test;
import static org.junit.jupiter.api.Assertions.assertEquals;

class OperacionesTest {
    @Test void mover() {
        var servicio = new antes.Servicio();
        var video = new antes.Contenido(1200);
        assertEquals(720, servicio.restantes(video, 480));
        var destino = new Contenido(1200);
        assertEquals(720, destino.restantes(480));
        assertEquals(servicio.restantes(video, 1200), destino.restantes(1200));
    }

    @Test void insertar() {
        var antes = new ConAuxiliar(1200);
        var despues = new SinAuxiliar(1200);
        assertEquals(720, antes.tiempoPendiente(480));
        assertEquals(720, despues.tiempoPendiente(480));
        assertEquals(0, antes.tiempoPendiente(1200));
        assertEquals(0, despues.tiempoPendiente(1200));
    }

    @Test void dosListas() {
        var local = new ListaLocal();
        var campo = new ListaCampo();
        var error = new ListaConError();
        int[] primera = {1200, 600};
        int[] segunda = {300};
        assertEquals(1800, local.total(primera));
        assertEquals(1800, campo.total(primera));
        assertEquals(1800, error.total(primera));
        assertEquals(300, local.total(segunda));
        assertEquals(300, campo.total(segunda));
        assertEquals(2100, error.total(segunda)); // Reproduce el defecto.
    }
}
