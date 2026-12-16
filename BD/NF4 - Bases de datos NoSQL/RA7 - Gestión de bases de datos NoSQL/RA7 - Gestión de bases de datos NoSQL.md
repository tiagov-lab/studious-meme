# RA7 - Uso de bases de datos no relacionales

Una base de datos no relacional guarda los datos sin tablas de estructura fija. Este capítulo describe sus características y sus tipos, y explica cómo se gestionan los datos en MongoDB.

Los ejemplos usan la base de datos Tienda de los capítulos anteriores (figura 1), guardada ahora en MongoDB. En MySQL, los datos de un pedido ocupan filas de Pedidos, Clientes y DetallePedido. En MongoDB, cada pedido es un [documento](<7.3 - Elementos de las bases de datos no relacionales.md#def-documento>) que contiene su cliente y sus líneas. Los documentos están en la colección `pedidos` de la base de datos `tienda`. Los pedidos 101 a 103 coinciden con los de MySQL. Los demás añaden casos para los filtros.

El pedido 101 tiene esta forma.

```javascript
{
  _id: 101,
  cliente: {
    nombre: "Ana",
    correo: "ana@example.org",
    ciudad: "Madrid"
  },
  sede: "Norte",
  fecha: "2026-03-02",
  estado: "entregado",
  lineas: [
    { codigo: "PE1", producto: "Teclado", cantidad: 1, precio: 30 },
    { codigo: "PA1", producto: "Libreta", cantidad: 2, precio: 5 }
  ],
  extras: ["envoltorio"],
  importe: 40
}
```

Cada pedido sigue la misma estructura. `cliente` es un subdocumento, `lineas` tiene un elemento por producto, `extras` lista los servicios del envío y puede estar vacío, y `fecha` es un texto `AAAA-MM-DD`.

La tabla resume los diez pedidos. Luis no tiene correo. Los pedidos 104 y 109 incluyen un campo `nota` con una indicación para el envío.

| `_id` | Cliente | Ciudad | Sede | Fecha | Estado | Importe | Extras |
|---:|---|---|---|---|---|---:|---|
| 101 | Ana | Madrid | Norte | 2026-03-02 | entregado | 40 | envoltorio |
| 102 | Luis | Miami | Sur | 2026-03-02 | entregado | 60 | urgente, seguro |
| 103 | Ana | Madrid | Sur | 2026-03-03 | enviado | 20 | |
| 104 | Eva | Madrid | Norte | 2026-03-10 | pendiente | 50 | |
| 105 | Eva | Madrid | Sur | 2026-04-05 | cancelado | 20 | |
| 106 | Hugo | Sevilla | Norte | 2026-04-12 | entregado | 165 | urgente, seguro, envoltorio |
| 107 | Luis | Miami | Norte | 2026-05-20 | cancelado | 35 | seguro |
| 108 | Ana | Madrid | Norte | 2026-06-03 | pendiente | 60 | urgente |
| 109 | Hugo | Sevilla | Sur | 2026-06-18 | enviado | 140 | seguro, urgente |
| 110 | Eva | Madrid | Norte | 2026-07-01 | pendiente | 15 | envoltorio, seguro, urgente |

El archivo `datos.mongodb` recrea los diez pedidos. Ejecútalo antes de cada ejemplo que modifica datos.

```bash
mongosh --file datos.mongodb
```
