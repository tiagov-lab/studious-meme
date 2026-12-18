public class Perfil {
    private final String nombre;
    private int posicion;           // estado propio de cada instancia

    public Perfil(String nombre) { this.nombre = nombre; }
    public void guardar(int segundos) { posicion = segundos; }
    public String leer() { return nombre + " " + posicion; }
}
