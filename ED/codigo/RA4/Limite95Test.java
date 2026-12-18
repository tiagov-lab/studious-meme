import org.junit.jupiter.api.Test;
import static org.junit.jupiter.api.Assertions.*;

class Limite95Test {
    private final Episodio episodio = new Episodio("T1E2", 1200, "T2E1");
    private final Pelicula pelicula = new Pelicula("Viaje", 6000);

    @Test void antes() { assertFalse(episodio.completo(1139)); }
    @Test void limite() { assertTrue(episodio.completo(1140)); }
    @Test void despues() { assertTrue(episodio.completo(1141)); }
    @Test void fuera() {
        assertThrows(IllegalArgumentException.class, () -> episodio.completo(1201));
    }

    @Test void pelicula() {
        assertFalse(pelicula.completo(5699));
        assertTrue(pelicula.completo(5700));
        assertTrue(pelicula.completo(5701));
    }

    @Test void alternativas() {
        assertTrue(new Reproduccion(new Perfil("P1"), episodio, 1140).completa());
        assertEquals("T2E1 en 00:00", episodio.ofrecerAlTerminar());
        assertEquals("recomendaciones", pelicula.ofrecerAlTerminar());
    }

    @Test void construccion() {
        int base = ContenidoReproducible.total();
        new Episodio("T1E1", 1200, "T1E2");
        assertEquals(base + 1, ContenidoReproducible.total());
        new Episodio("T1E2", 1200, "T2E1");
        assertEquals(base + 2, ContenidoReproducible.total());
        new Pelicula("Viaje", 6000);
        assertEquals(base + 3, ContenidoReproducible.total());
        new Pelicula("Regreso", 3000);
        assertEquals(base + 4, ContenidoReproducible.total());
    }
}
