-- Ejecuta este archivo después de schema.sql en la misma base de datos.
SET NAMES utf8mb4;
START TRANSACTION;
INSERT INTO Clientes VALUES
    (7, 'Ana', 'ana@example.org', 'Madrid', 'España'),
    (8, 'Luis', NULL, 'Miami', 'USA'),
    (9, 'Eva', 'eva@example.org', 'Madrid', 'España');

INSERT INTO Pedidos VALUES
    (101, 7, 'Norte', '2026-03-02', 40.00, '2026-03-02', '2026-03-05'),
    (102, 8, 'Sur', '2026-03-02', 60.00, '2026-03-04', '2026-03-04'),
    (103, 7, 'Sur', '2026-03-03', 20.00, '2026-03-06', NULL);

INSERT INTO Productos VALUES
    ('PE1', 'Teclado', 'Periféricos', 35.00),
    ('PE10', 'Ratón', 'Periféricos', 20.00),
    ('PA1', 'Libreta', 'Papel', 5.00);

INSERT INTO DetallePedido VALUES
    (101, 'PE1', 1, 30.00),
    (101, 'PA1', 2, 5.00),
    (102, 'PE1', 2, 30.00),
    (103, 'PE10', 1, 20.00);

INSERT INTO Pagos VALUES
    (1, 101, '2026-03-02', 'Tarjeta', 25.00),
    (2, 102, '2026-03-04', 'Cheque', 60.00),
    (3, 101, '2026-03-06', 'Efectivo', 15.00);
COMMIT;
