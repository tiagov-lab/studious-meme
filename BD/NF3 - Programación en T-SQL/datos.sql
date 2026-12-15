-- SQL Server. Ejecuta este archivo tras schema.sql en la misma base Tienda.
SET XACT_ABORT ON;
BEGIN TRANSACTION;
SET IDENTITY_INSERT Clientes ON;
INSERT INTO Clientes (idCliente, nombre, correo, ciudad, pais) VALUES
    (7, N'Ana', N'ana@example.org', N'Madrid', N'España'),
    (8, N'Luis', NULL, N'Miami', N'USA'),
    (9, N'Eva', N'eva@example.org', N'Madrid', N'España');
SET IDENTITY_INSERT Clientes OFF;

SET IDENTITY_INSERT Pedidos ON;
INSERT INTO Pedidos (idPedido, idCliente, sede, fecha, importe, esperada, entrega) VALUES
    (101, 7, N'Norte', N'2026-03-02', 40.00, N'2026-03-02', N'2026-03-05'),
    (102, 8, N'Sur', N'2026-03-02', 60.00, N'2026-03-04', N'2026-03-04'),
    (103, 7, N'Sur', N'2026-03-03', 20.00, N'2026-03-06', NULL);
SET IDENTITY_INSERT Pedidos OFF;

INSERT INTO Productos VALUES
    (N'PE1', N'Teclado', N'Periféricos', 35.00),
    (N'PE10', N'Ratón', N'Periféricos', 20.00),
    (N'PA1', N'Libreta', N'Papel', 5.00);

INSERT INTO DetallePedido VALUES
    (101, N'PE1', 1, 30.00),
    (101, N'PA1', 2, 5.00),
    (102, N'PE1', 2, 30.00),
    (103, N'PE10', 1, 20.00);

INSERT INTO Pagos VALUES
    (1, 101, N'2026-03-02', N'Tarjeta', 25.00),
    (2, 102, N'2026-03-04', N'Cheque', 60.00),
    (3, 101, N'2026-03-06', N'Efectivo', 15.00);
INSERT INTO dbo.Centros VALUES
    (1, N'Norte', 1, 3, 1, 4), (2, N'Norte', 1, 2, 0, 5),
    (3, N'Sur',   1, 1, 1, 3), (4, N'Sur',   0, 8, 0, 2);

INSERT INTO dbo.Reservas VALUES
    (101, 1, GETDATE(), 4, 1, 'A', NULL, NULL),
    (102, 3, GETDATE(), 3, 1, 'A', NULL, NULL);
INSERT INTO dbo.Espera (pedido, centro, alta, posicion, atendido)
VALUES (102, 3, GETDATE(), 1, 1), (103, 3, GETDATE(), 2, 0);

INSERT INTO dbo.Cuentas (cliente, saldo) VALUES (7, 2), (8, 18);
COMMIT TRANSACTION;
