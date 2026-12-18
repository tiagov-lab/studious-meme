record SinAuxiliar(int duracionSegundos) {
    int tiempoPendiente(int posicionSegundos) {
        return duracionSegundos - posicionSegundos;
    }
}
