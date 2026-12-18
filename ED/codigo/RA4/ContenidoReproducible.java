/**
 * Contenido con título y duración en segundos.
 * @author Equipo de vídeo
 * @since 1.1
 * @version 1.1
 */
public abstract class ContenidoReproducible {
    private static int total;
    private final String titulo;
    private final long duracion; // segundos

    /**
     * Crea un contenido y lo cuenta una vez.
     * @param titulo nombre del contenido
     * @param duracion duración positiva en segundos
     */
    protected ContenidoReproducible(String titulo, int duracion) {
        if (duracion <= 0) throw new IllegalArgumentException();
        this.titulo = titulo;
        this.duracion = duracion;
        total++;
    }

    /** Cuenta los objetos creados.
     * @return número de contenidos creados en esta ejecución
     */
    public static int total() { return total; }

    /** Consulta el título.
     * @return título del contenido
     */
    public String titulo() { return titulo; }

    /** Consulta la duración.
     * @return duración en segundos
     */
    public long duracion() { return duracion; }

    /**
     * Comprueba el 95 % de la duración. Para 1200 s acepta desde 1140 s.
     * @param posicion segundos guardados, de 0 a la duración
     * @return true si {@code posicion * 100 >= duracion * 95}
     * @throws IllegalArgumentException si la posición queda fuera del intervalo
     */
    protected final boolean alcanza95(long posicion) {
        validar(posicion);
        return posicion * 100 >= duracion * 95;
    }

    void validar(long posicion) {
        if (posicion < 0 || posicion > duracion) throw new IllegalArgumentException();
    }

    /**
     * Indica si se ha alcanzado el 95 %.
     * @param posicion segundos guardados
     * @return true si el contenido cuenta como terminado
     */
    public abstract boolean completo(long posicion);

    /** Elige la propuesta posterior.
     * @return propuesta para el usuario al terminar
     */
    public abstract String ofrecerAlTerminar();
}
