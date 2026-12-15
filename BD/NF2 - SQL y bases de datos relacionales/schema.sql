-- Ejecuta este archivo en una base de datos vacía de MySQL 8.
SET NAMES utf8mb4;

CREATE TABLE Clientes (
    idCliente INT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(80) NOT NULL,
    correo VARCHAR(120) UNIQUE,
    ciudad VARCHAR(60) NOT NULL,
    pais VARCHAR(60) NOT NULL
) ENGINE=InnoDB;

CREATE TABLE Pedidos (
    idPedido INT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
    idCliente INT UNSIGNED NOT NULL,
    sede VARCHAR(5) NOT NULL DEFAULT 'Norte',
    fecha DATE NOT NULL,
    importe DECIMAL(8,2) NOT NULL,
    esperada DATE,
    entrega DATE,
    CONSTRAINT ck_sede CHECK (sede IN ('Norte', 'Sur')),
    CONSTRAINT ck_importe CHECK (importe > 0),
    CONSTRAINT ck_entrega CHECK (entrega >= fecha),
    INDEX fk_pedidos_cliente (idCliente),
    CONSTRAINT fk_pedidos_cliente
        FOREIGN KEY (idCliente) REFERENCES Clientes (idCliente)
        ON UPDATE CASCADE ON DELETE RESTRICT
) ENGINE=InnoDB;

CREATE TABLE Productos (
    codigo VARCHAR(10) PRIMARY KEY,
    nombre VARCHAR(80) NOT NULL,
    gama VARCHAR(40) NOT NULL,
    precioVenta DECIMAL(8,2) NOT NULL CHECK (precioVenta >= 0)
) ENGINE=InnoDB;

CREATE TABLE DetallePedido (
    idPedido INT UNSIGNED NOT NULL,
    codigo VARCHAR(10) NOT NULL,
    cantidad INT UNSIGNED NOT NULL CHECK (cantidad > 0),
    precioUnidad DECIMAL(8,2) NOT NULL CHECK (precioUnidad >= 0),
    PRIMARY KEY (idPedido, codigo),
    FOREIGN KEY (idPedido) REFERENCES Pedidos (idPedido)
        ON UPDATE CASCADE ON DELETE RESTRICT,
    FOREIGN KEY (codigo) REFERENCES Productos (codigo)
        ON UPDATE CASCADE ON DELETE RESTRICT
) ENGINE=InnoDB;

CREATE TABLE Pagos (
    idPago INT UNSIGNED PRIMARY KEY,
    idPedido INT UNSIGNED NOT NULL,
    fecha DATE NOT NULL,
    forma VARCHAR(20) NOT NULL,
    importe DECIMAL(8,2) NOT NULL CHECK (importe > 0),
    FOREIGN KEY (idPedido) REFERENCES Pedidos (idPedido)
        ON UPDATE CASCADE ON DELETE RESTRICT
) ENGINE=InnoDB;
