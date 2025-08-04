-- Crear Base de Datos
CREATE DATABASE IF NOT EXISTS kca_consulting
  CHARACTER SET utf8mb4
  COLLATE utf8mb4_unicode_ci;

USE kca_consulting;

-- ==============================
-- TABLA: clientes
-- ==============================
CREATE TABLE clientes (
    id_cliente INT(11) AUTO_INCREMENT PRIMARY KEY,
    nombre_empresa VARCHAR(255) NOT NULL,
    nombre_titular VARCHAR(255) NOT NULL,
    NIT VARCHAR(50) NOT NULL UNIQUE,
    actividad_economica VARCHAR(255),
    contacto VARCHAR(100),
    direccion VARCHAR(255),
    estado ENUM('Activo','Inactivo') DEFAULT 'Activo',
    INDEX idx_estado (estado)
);

-- ==============================
-- TABLA: posibles_clientes
-- ==============================
CREATE TABLE posibles_clientes (
    id_posible_cliente INT(11) AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(255) NOT NULL,
    contacto VARCHAR(100),
    empresa VARCHAR(255),
    NIT VARCHAR(50) UNIQUE,
    actividad_economica VARCHAR(255),
    fuente_captacion VARCHAR(100)
);

-- ==============================
-- TABLA: usuarios_chat
-- ==============================
CREATE TABLE usuarios_chat (
    id_usuario_chat INT(11) AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(255) NOT NULL,
    contacto VARCHAR(100),
    tipo_usuario ENUM('Cliente','Prospecto') NOT NULL,
    telegram_id VARCHAR(255) UNIQUE,
    id_cliente INT(11),
    id_posible_cliente INT(11),
    FOREIGN KEY (id_cliente) REFERENCES clientes(id_cliente)
        ON UPDATE CASCADE ON DELETE SET NULL,
    FOREIGN KEY (id_posible_cliente) REFERENCES posibles_clientes(id_posible_cliente)
        ON UPDATE CASCADE ON DELETE SET NULL
);

-- ==============================
-- TABLA: mensajes_chat
-- ==============================
CREATE TABLE mensajes_chat (
    id_mensaje INT(11) AUTO_INCREMENT PRIMARY KEY,
    id_usuario_chat INT(11) NOT NULL,
    mensaje TEXT,
    respuesta_chat TEXT,
    fecha DATETIME NOT NULL,
    tipo_usuario ENUM('Cliente','Prospecto'),
    INDEX idx_fecha (fecha),
    FOREIGN KEY (id_usuario_chat) REFERENCES usuarios_chat(id_usuario_chat)
        ON UPDATE CASCADE ON DELETE CASCADE
);

-- ==============================
-- TABLA: ventas_mensuales
-- ==============================
CREATE TABLE ventas_mensuales (
    id_venta INT(11) AUTO_INCREMENT PRIMARY KEY,
    id_cliente INT(11) NOT NULL,
    fecha DATE NOT NULL,
    monto DECIMAL(12,2) NOT NULL,
    INDEX idx_fecha (fecha),
    FOREIGN KEY (id_cliente) REFERENCES clientes(id_cliente)
        ON UPDATE CASCADE ON DELETE CASCADE
);

-- ==============================
-- TABLA: compras_mensuales
-- ==============================
CREATE TABLE compras_mensuales (
    id_compra INT(11) AUTO_INCREMENT PRIMARY KEY,
    id_cliente INT(11) NOT NULL,
    fecha DATE NOT NULL,
    monto DECIMAL(12,2) NOT NULL,
    INDEX idx_fecha (fecha),
    FOREIGN KEY (id_cliente) REFERENCES clientes(id_cliente)
        ON UPDATE CASCADE ON DELETE CASCADE
);

-- ==============================
-- TABLA: facturas
-- ==============================
CREATE TABLE facturas (
    id_factura INT(11) AUTO_INCREMENT PRIMARY KEY,
    id_cliente INT(11) NOT NULL,
    fecha DATE NOT NULL,
    monto_total DECIMAL(10,2) NOT NULL,
    tipo_factura VARCHAR(100),
    INDEX idx_fecha (fecha),
    FOREIGN KEY (id_cliente) REFERENCES clientes(id_cliente)
        ON UPDATE CASCADE ON DELETE CASCADE
);

-- ==============================
-- TABLA: impuestos
-- ==============================
CREATE TABLE impuestos (
    id_impuesto INT(11) AUTO_INCREMENT PRIMARY KEY,
    id_cliente INT(11) NOT NULL,
    fecha DATE NOT NULL,
    tipo_impuesto ENUM('IVA','IT','IUE') NOT NULL,
    monto DECIMAL(10,2) NOT NULL,
    pagado ENUM('Sí','No') DEFAULT 'No',
    INDEX idx_fecha (fecha),
    FOREIGN KEY (id_cliente) REFERENCES clientes(id_cliente)
        ON UPDATE CASCADE ON DELETE CASCADE
);

-- ==============================
-- TABLA: saldo_credito_fiscal
-- ==============================
CREATE TABLE saldo_credito_fiscal (
    id_saldo INT(11) AUTO_INCREMENT PRIMARY KEY,
    id_cliente INT(11) NOT NULL,
    fecha DATE NOT NULL,
    monto DECIMAL(12,2) NOT NULL,
    FOREIGN KEY (id_cliente) REFERENCES clientes(id_cliente)
        ON UPDATE CASCADE ON DELETE CASCADE
);
