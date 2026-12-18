public class Clases {
    // Ejecuta los ejemplos de clase, instancia y herencia
    public static void main(String[] args) {
        Perfil p1 = new Perfil("P1");
        Perfil p2 = new Perfil("P2");
        p1.guardar(480);
        p2.guardar(900);
        System.out.println(p1.leer());              // P1 480
        System.out.println(p2.leer());              // P2 900

        Contenido c = new Episodio("Piloto", 1200, "T1E1");   // un Episodio es un Contenido
        System.out.println(c.titulo + " " + c.duracionSegundos);
    }
}
