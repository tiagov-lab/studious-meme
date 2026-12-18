public record Reproduccion(Perfil perfil, ContenidoReproducible contenido,
                           long posicion) { // segundos
    public boolean completa() {
        return contenido.completo(posicion);
    }
}
