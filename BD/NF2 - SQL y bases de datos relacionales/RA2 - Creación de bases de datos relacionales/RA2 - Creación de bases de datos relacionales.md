# RA2 - Bases de datos relacionales

La tienda de RA1 necesita guardar los pedidos de sus dos sedes. Cada pedido pertenece a un cliente. La tienda admite clientes sin pedidos y permite registrar el correo más tarde.

| idCliente | nombre | correo |
|---|---|---|
| 7 | Ana | ana@example.org |
| 8 | Luis | NULL |

| idPedido | idCliente | sede | fecha | importe |
|---|---|---|---|---:|
| 101 | 7 | Norte | 2026-03-02 | 40.00 |
| 102 | 8 | Sur | 2026-03-02 | 60.00 |
| 103 | 7 | Sur | 2026-03-03 | 20.00 |

El apartado 2.11 crea las tablas Clientes y Pedidos. Para probar las consultas, crea primero las tablas y carga las filas en el orden indicado.
