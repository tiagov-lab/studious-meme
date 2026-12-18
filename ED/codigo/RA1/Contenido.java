public class Contenido {
    protected final String titulo;
    protected final int duracionSegundos;

    public Contenido(String titulo, int duracionSegundos) {
        this.titulo = titulo;
        this.duracionSegundos = duracionSegundos;
    }
}

class Episodio extends Contenido {
    private final String codigo;    // temporada y episodio: T1E2

    public Episodio(String titulo, int duracionSegundos, String codigo) {
        super(titulo, duracionSegundos);    // constructor de Contenido
        this.codigo = codigo;
    }
}

class Pelicula extends Contenido {
    private final int estreno;      // año de estreno

    public Pelicula(String titulo, int duracionSegundos, int estreno) {
        super(titulo, duracionSegundos);
        this.estreno = estreno;
    }
}
