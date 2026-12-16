# RA7 - Uso de bases de datos no relacionales

Una base de datos no relacional guarda los datos sin tablas de estructura fija. Este capítulo describe sus características y sus tipos, y explica cómo se gestionan los datos en MongoDB.

Los ejemplos usan la base de datos Tienda de los capítulos anteriores (figura 1), guardada ahora en MongoDB. En MySQL, los datos de un pedido ocupan filas de Pedidos, Clientes y DetallePedido. En MongoDB, cada pedido es un [documento](<7.3 - Elementos de las bases de datos no relacionales.md#def-documento>) que contiene su cliente y sus líneas. Los documentos están en la colección `pedidos` de la base de datos `tienda`. Los pedidos 101 a 103 coinciden con los de MySQL. Los pedidos 104 a 110 añaden casos para los filtros.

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

Cada pedido sigue la misma estructura.

- `cliente` agrupa el nombre, el correo y la ciudad del comprador.
- `lineas` contiene un elemento por producto comprado.
- `extras` contiene los servicios del envío. Puede estar vacío.
- `fecha` guarda el texto con el formato `AAAA-MM-DD`.
- `importe` suma las líneas del pedido.

La tabla resume los diez pedidos.

| `_id` | Cliente | Sede | Fecha | Estado | Importe | Extras |
|---:|---|---|---|---|---:|---|
| 101 | Ana | Norte | 2026-03-02 | entregado | 40 | envoltorio |
| 102 | Luis | Sur | 2026-03-02 | entregado | 60 | urgente, seguro |
| 103 | Ana | Sur | 2026-03-03 | enviado | 20 | |
| 104 | Eva | Norte | 2026-03-10 | pendiente | 50 | |
| 105 | Eva | Sur | 2026-04-05 | cancelado | 20 | |
| 106 | Hugo | Norte | 2026-04-12 | entregado | 165 | urgente, seguro, envoltorio |
| 107 | Luis | Norte | 2026-05-20 | cancelado | 35 | seguro |
| 108 | Ana | Norte | 2026-06-03 | pendiente | 60 | urgente |
| 109 | Hugo | Sur | 2026-06-18 | enviado | 140 | seguro, urgente |
| 110 | Eva | Norte | 2026-07-01 | pendiente | 15 | envoltorio, seguro, urgente |

Ana y Eva viven en Madrid. Hugo vive en Sevilla. Luis vive en Miami y no tiene correo. Los pedidos 104 y 109 incluyen un campo `nota` con una indicación para el envío.

El archivo `datos.mongodb` de la carpeta NF4 borra la colección y vuelve a crear los diez pedidos. Ejecútalo antes de cada ejemplo que modifica datos. Cada resultado parte de los datos iniciales.

```bash
mongosh --file datos.mongodb
```
