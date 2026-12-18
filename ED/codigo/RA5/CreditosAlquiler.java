public class CreditosAlquiler {
    private int disponibles;

    public CreditosAlquiler(int inicial) {
        if (inicial < 0) throw new IllegalArgumentException();
        disponibles = inicial;
    }

    public int disponibles() { return disponibles; }

    public boolean descontar(int importe) {
        if (importe <= 0 || importe > disponibles) return false;
        disponibles -= importe;
        return true;
    }
}
