import java.util.Objects;

public class Reproduccion {
    public static final int UMBRAL = 95;
    private final Perfil perfil;
    private final ContenidoReproducible contenido;
    private int posicion; // segundos

    public Reproduccion(Perfil p, ContenidoReproducible c) {
        this(p, c, 0);
    }

    public Reproduccion(Perfil p, ContenidoReproducible c, int s) {
        perfil = Objects.requireNonNull(p);
        contenido = Objects.requireNonNull(c);
        if (!guardarPosicion(s))
            throw new IllegalArgumentException();
        perfil.registrar(this);
    }

    public Perfil perfil() { return perfil; }
    public ContenidoReproducible contenido() { return contenido; }
    public int posicion() { return posicion; }

    public final boolean guardarPosicion(int segundo) {
        if (segundo < 0 || segundo > contenido.duracion()) return false;
        posicion = segundo;
        return true;
    }

    public boolean estaCompleta() {
        return (long) posicion * 100
            >= (long) contenido.duracion() * UMBRAL;
    }
}
