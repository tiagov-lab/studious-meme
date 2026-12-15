# RA3 - Realización de consultas

Los pedidos del RA2 contienen artículos de oficina. Ana y Eva viven en Madrid. Luis vive en Miami. Eva aún no ha hecho pedidos.

![](figuras/modelo.svg)

**Figura 11.** *Las líneas unen cada clave foránea con la clave primaria a la que apunta.*

Las dos barras junto a Clientes indican que cada pedido pertenece a un solo cliente. El círculo y la pata de gallo junto a Pedidos indican que un cliente puede tener cero o más pedidos.

En DetallePedido, idPedido y codigo forman la clave primaria. Cada columna también es una clave foránea. Cada fila guarda la cantidad y el precio unitario de un producto en un pedido. Producto guarda el precio actual. Pagos registra el dinero recibido de cada cliente.
