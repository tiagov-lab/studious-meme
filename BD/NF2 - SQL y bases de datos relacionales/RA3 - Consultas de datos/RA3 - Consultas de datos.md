# RA3 - Realización de consultas

La tienda del RA2 vende material de oficina. Cada pedido pertenece a un cliente y contiene una línea por producto. Los ejemplos usan los pedidos del RA2 con datos adicionales en MySQL 8.

**Clientes** incluye a Eva, que aún no ha hecho pedidos.

| idCliente | nombre | ciudad | pais |
|---|---|---|---|
| 7 | Ana | Madrid | España |
| 8 | Luis | Miami | USA |
| 9 | Eva | Madrid | España |

**Pedidos** registra las fechas de entrega. El pedido 103 sigue pendiente.

| idPedido | idCliente | esperada | entrega |
|---|---|---|---|
| 101 | 7 | 2026-03-02 | 2026-03-05 |
| 102 | 8 | 2026-03-04 | 2026-03-04 |
| 103 | 7 | 2026-03-06 | NULL |

**Producto** guarda el precio de venta actual en euros.

| codigo | nombre | gama | precioVenta |
|---|---|---|---:|
| PE1 | Teclado | Periféricos | 35 |
| PE0 | Ratón | Periféricos | 5 |
| PA2 | Libreta | Papel | 5 |

**DetallePedido** conserva el precio unitario que pagó el cliente.

| idPedido | codigo | cantidad | precioUnidad |
|---|---|---:|---:|
| 101 | PE1 | 1 | 30 |
| 101 | PA2 | 2 | 5 |
| 102 | PE1 | 2 | 30 |
| 103 | PE0 | 4 | 5 |
