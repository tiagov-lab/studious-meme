import java.io.IOException;
import java.io.UncheckedIOException;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.Properties;

record HistorialArchivo(Path archivo) implements RepositorioProgreso {
    private Properties cargar() {
        var datos = new Properties();
        if (Files.exists(archivo)) {
            try (var entrada = Files.newInputStream(archivo)) {
                datos.load(entrada);
            } catch (IOException e) {
                throw new UncheckedIOException(e);
            }
        }
        return datos;
    }

    public void guardar(String perfil, String episodio, int posicion) {
        var datos = cargar();
        datos.setProperty(perfil + "/" + episodio, Integer.toString(posicion));
        try (var salida = Files.newOutputStream(archivo)) {
            datos.store(salida, null);
        } catch (IOException e) {
            throw new UncheckedIOException(e);
        }
    }

    public int leer(String perfil, String episodio) {
        return Integer.parseInt(cargar().getProperty(perfil + "/" + episodio, "0"));
    }
}
