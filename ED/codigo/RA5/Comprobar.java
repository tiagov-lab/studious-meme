import java.util.List;

public class Comprobar {
    private static void verificar(boolean resultado) {
        if (!resultado) throw new AssertionError();
    }

    public static void main(String[] args) {
        Perfil p = new Perfil("P1");
        Perfil otro = new Perfil("P2");
        Serie video = new Serie("Vídeo", 2, 1);
        Temporada t = video.primeraTemporada();
        Episodio e = t.siguienteDe(t.primerEpisodio()).orElseThrow();
        Reproduccion r = new Reproduccion(p, e, 480);
        RepositorioProgreso repo = new RepositorioEnMemoria();
        ServicioReanudacion servicio = new ServicioReanudacion(repo);
        verificar(servicio.reanudar(p, video).isEmpty());
        repo.guardar(r);
        repo.guardar(new Reproduccion(otro, e, 900));
        verificar(servicio.reanudar(p, video).orElseThrow().posicion() == 480);
        verificar(servicio.reanudar(otro, video).orElseThrow().posicion() == 900);
        verificar(servicio.reanudar(p, new Serie("Otra", 1)).isEmpty());
        for (int s : new int[]{600, 1201, -1, 1200, 1139, 1140}) {
            boolean aceptada = r.guardarPosicion(s);
            verificar(aceptada == (s >= 0 && s <= 1200));
            verificar(r.posicion() == (aceptada ? s : 600));
            verificar(r.estaCompleta() == (r.posicion() >= 1140));
            System.out.println(s + " " + aceptada + " " + r.posicion());
        }
        Reproduccion nueva = servicio.reanudar(p, video).orElseThrow();
        verificar(nueva.contenido().titulo().equals("T2E1") && nueva.posicion() == 0);
        verificar(t.primerEpisodio().ofrecerAlTerminar().equals(List.of(e)));
        nueva.guardarPosicion(1140);
        repo.guardar(nueva);
        verificar(servicio.reanudar(p, video).isEmpty());
        verificar(new Pelicula("Cine", 3600, List.of(e)).ofrecerAlTerminar().equals(List.of(e)));
        for (int n : new int[]{5, 6, 0, -1}) {
            CreditosAlquiler c = new CreditosAlquiler(5);
            boolean aceptado = c.descontar(n);
            verificar(aceptado == (n == 5) && c.disponibles() == (aceptado ? 0 : 5));
            System.out.println(n + " " + aceptado + " " + c.disponibles());
        }
        try {
            new Reproduccion(p, e, -1);
            throw new AssertionError();
        } catch (IllegalArgumentException esperada) {
            verificar(p.reproducciones().size() == 2);
        }
    }
}
