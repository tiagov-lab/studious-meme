record ConAuxiliar(int duracionSegundos) {
    int tiempoPendiente(int posicionSegundos) {
        return restantes(posicionSegundos);
    }

    private int restantes(int posicionSegundos) {
        return duracionSegundos - posicionSegundos;
    }
}
