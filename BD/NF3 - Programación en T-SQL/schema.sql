-- SQL Server. Selecciona la base Tienda vacía antes de ejecutar este archivo.
SET XACT_ABORT ON;
SET ANSI_NULLS ON;
SET ANSI_PADDING ON;
SET ANSI_WARNINGS ON;
SET ARITHABORT ON;
SET CONCAT_NULL_YIELDS_NULL ON;
SET NUMERIC_ROUNDABORT OFF;
SET QUOTED_IDENTIFIER ON;
BEGIN TRANSACTION;

CREATE TABLE Clientes (
    idCliente INT IDENTITY(1,1) PRIMARY KEY,
    nombre NVARCHAR(80) NOT NULL,
    correo NVARCHAR(120) NULL,
    ciudad NVARCHAR(60) NOT NULL,
    pais NVARCHAR(60) NOT NULL
);

CREATE UNIQUE INDEX uq_correo ON Clientes(correo) WHERE correo IS NOT NULL;

CREATE TABLE Pedidos (
    idPedido INT IDENTITY(1,1) PRIMARY KEY,
    idCliente INT NOT NULL,
    sede NVARCHAR(5) NOT NULL DEFAULT 'Norte',
    fecha DATE NOT NULL,
    importe DECIMAL(8,2) NOT NULL,
    esperada DATE NULL,
    entrega DATE NULL,
    CONSTRAINT ck_sede CHECK (sede IN ('Norte', 'Sur')),
    CONSTRAINT ck_importe CHECK (importe > 0),
    CONSTRAINT ck_entrega CHECK (entrega >= fecha),
    CONSTRAINT fk_pedidos_cliente
        FOREIGN KEY (idCliente) REFERENCES Clientes (idCliente)
        ON DELETE NO ACTION ON UPDATE CASCADE
);

CREATE INDEX ix_cliente ON Pedidos(idCliente);

CREATE TABLE Productos (
    codigo NVARCHAR(10) PRIMARY KEY,
    nombre NVARCHAR(80) NOT NULL,
    gama NVARCHAR(40) NOT NULL,
    precioVenta DECIMAL(8,2) NOT NULL CHECK (precioVenta >= 0)
);

CREATE TABLE DetallePedido (
    idPedido INT NOT NULL,
    codigo NVARCHAR(10) NOT NULL,
    cantidad INT NOT NULL CHECK (cantidad > 0),
    precioUnidad DECIMAL(8,2) NOT NULL CHECK (precioUnidad >= 0),
    PRIMARY KEY (idPedido, codigo),
    FOREIGN KEY (idPedido) REFERENCES Pedidos (idPedido)
        ON DELETE NO ACTION ON UPDATE CASCADE,
    FOREIGN KEY (codigo) REFERENCES Productos (codigo)
        ON DELETE NO ACTION ON UPDATE CASCADE
);

CREATE TABLE Pagos (
    idPago INT PRIMARY KEY CHECK (idPago >= 0),
    idPedido INT NOT NULL,
    fecha DATE NOT NULL,
    forma NVARCHAR(20) NOT NULL,
    importe DECIMAL(8,2) NOT NULL CHECK (importe > 0),
    FOREIGN KEY (idPedido) REFERENCES Pedidos (idPedido)
        ON DELETE NO ACTION ON UPDATE CASCADE
);

CREATE TABLE dbo.Centros (
    id INT PRIMARY KEY, sede NVARCHAR(5) NOT NULL,
    activo BIT NOT NULL, capacidad INT NOT NULL CHECK (capacidad > 0),
    ocupados INT NOT NULL CHECK (ocupados >= 0),
    tarifa DECIMAL(6,2) NOT NULL,
    CHECK (ocupados <= capacidad)
);

CREATE TABLE dbo.Reservas (
    pedido INT PRIMARY KEY REFERENCES dbo.Pedidos(idPedido),
    centro INT NOT NULL REFERENCES dbo.Centros(id),
    inicio DATE NOT NULL, tarifa DECIMAL(6,2) NOT NULL,
    manual BIT NOT NULL, estado CHAR(1) NOT NULL,
    nota DECIMAL(4,2) NULL, fin DATE NULL,
    CHECK (nota BETWEEN 0 AND 10),
    CHECK ((estado = 'A' AND nota IS NULL AND fin IS NULL)
        OR (estado = 'C' AND nota IS NOT NULL AND fin IS NOT NULL))
);
CREATE TABLE dbo.Espera (
    turno INT IDENTITY PRIMARY KEY, pedido INT NOT NULL REFERENCES dbo.Pedidos(idPedido),
    centro INT NOT NULL REFERENCES dbo.Centros(id),
    alta DATE NOT NULL, posicion INT NOT NULL, atendido BIT NOT NULL
);

CREATE TABLE dbo.Cuentas (
    cliente INT PRIMARY KEY REFERENCES dbo.Clientes(idCliente),
    saldo INT NOT NULL CHECK (saldo BETWEEN 0 AND 20),
    casos INT NOT NULL DEFAULT 0,
    coste DECIMAL(10,2) NOT NULL DEFAULT 0
);
CREATE TABLE dbo.Incidencias (
    cliente INT NOT NULL REFERENCES dbo.Cuentas(cliente),
    descuento INT NOT NULL CHECK (descuento >= 0),
    coste DECIMAL(8,2) NOT NULL
);

COMMIT TRANSACTION;
