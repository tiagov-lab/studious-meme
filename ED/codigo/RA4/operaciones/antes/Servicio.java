package antes;

public class Servicio {
    public int restantes(Contenido video, int posicionSegundos) {
        return video.duracionSegundos() - posicionSegundos;
    }
}
