import org.junit.jupiter.api.Test;
import static org.junit.jupiter.api.Assertions.*;

class MedidasTest {
    @Test
    void negativos() {
        int[] datos = {-4, -2, -3};
        assertEquals(-2, Medidas.maximo(datos));
    }

    @Test void limites() {
        for (int p : new int[]{0, 480, 1139, 1140, 1141, 1200}) {
            assertEquals(p < 1140 ? p : 0, Medidas.segundoDeInicio(p, 1200));
        }
        for (int p : new int[]{-1, 1201}) {
            assertThrows(IllegalArgumentException.class,
                    () -> Medidas.segundoDeInicio(p, 1200));
        }
    }

    @Test void catalogo() {
        int[] ids = {10, 20, 30};
        assertEquals(-1, Medidas.buscar(new int[0], 10));
        for (int i = 0; i < ids.length; i++) {
            assertEquals(i, Medidas.buscar(ids, ids[i]));
        }
        for (int clave : new int[]{5, 25, 35}) {
            assertEquals(-1, Medidas.buscar(ids, clave));
        }
    }

    @Test void exportacion() {
        String[] episodios = {"T1E1", "T1E2", "T1E2"};
        int[] posiciones = {1200, 480, 900};
        comprobar(new String[0], new int[0], "");
        comprobar(new String[]{"T1E2"}, new int[]{480}, "T1E2;480\n");
        comprobar(episodios, posiciones, "T1E1;1200\nT1E2;480\nT1E2;900\n");
    }

    private void comprobar(String[] e, int[] p, String esperado) {
        assertEquals(esperado, ExportarBuilder.exportar(e, p));
        assertEquals(esperado, ExportarConcatenacion.exportar(e, p));
    }
}
