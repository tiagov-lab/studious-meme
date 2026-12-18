import java.util.Objects;

public class Reproduccion {
    public static final int UMBRAL = 95;
    private final Perfil perfil;
    private final ContenidoReproducible contenido;
    private int posicion; // segundos

    public Reproduccion(Perfil p, ContenidoReproducible c) {
        throw new UnsupportedOperationException();
    }

    public Reproduccion(Perfil p, ContenidoReproducible c, int segundo) {
        throw new UnsupportedOperationException();
    }

    public Perfil perfil() {
        throw new UnsupportedOperationException();
    }
    public ContenidoReproducible contenido() {
        throw new UnsupportedOperationException();
    }
    public int posicion() {
        throw new UnsupportedOperationException();
    }

    public final boolean guardarPosicion(int segundo) {
        throw new UnsupportedOperationException();
    }

    public boolean estaCompleta() {
        throw new UnsupportedOperationException();
    }
}
