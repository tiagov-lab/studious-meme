# RA3 - Realización de consultas

Los pedidos del RA2 contienen artículos de oficina. Ana y Eva viven en Madrid. Luis vive en Miami. Eva aún no ha hecho pedidos.

![](figuras/modelo.svg)

**Figura 11.** *Cada pedido pertenece a un cliente y contiene uno o más productos.*

La relación «incluye» se guarda en DetallePedido. Cada fila indica cuántas unidades de un producto contiene el pedido y a qué precio se vendieron. Producto guarda el precio actual. Pagos registra el dinero recibido de cada cliente.
