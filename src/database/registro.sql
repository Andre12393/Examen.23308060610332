-- Configuración inicial
SET NAMES utf8mb4;
SET TIME_ZONE = '+00:00';
SET FOREIGN_KEY_CHECKS = 0;
SET SQL_MODE = 'NO_AUTO_VALUE_ON_ZERO';

-- Crear base de datos
CREATE DATABASE IF NOT EXISTS registro
  DEFAULT CHARACTER SET utf8mb4
  COLLATE utf8mb4_spanish_ci;
USE registro;

-- Crear tabla usuario primero
CREATE TABLE IF NOT EXISTS usuario (
  id_usuario INT(11) NOT NULL AUTO_INCREMENT,
  nombre VARCHAR(100) DEFAULT NULL,
  apellido VARCHAR(100) DEFAULT NULL,
  email VARCHAR(150) DEFAULT NULL,
  contraseña VARCHAR(300) DEFAULT NULL,
  telefono VARCHAR(20) DEFAULT NULL,
  fecha_registro TIMESTAMP NULL DEFAULT CURRENT_TIMESTAMP,
  ultimo_ingreso TIMESTAMP NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  activo TINYINT(1) DEFAULT 1,
  foto VARCHAR(255) DEFAULT NULL,
  PRIMARY KEY (id_usuario)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_spanish_ci;

-- Crear tabla tareas después
CREATE TABLE IF NOT EXISTS tareas (
  id_tarea INT(11) NOT NULL AUTO_INCREMENT,
  id_usuario INT(11) DEFAULT NULL,
  titulo VARCHAR(200) DEFAULT NULL,
  descripcion TEXT DEFAULT NULL,
  fecha_creacion TIMESTAMP NULL DEFAULT CURRENT_TIMESTAMP,
  fecha_limite DATE DEFAULT NULL,
  hora_limite TIME DEFAULT NULL,
  prioridad VARCHAR(100) DEFAULT NULL,
  clasificacion VARCHAR(100) DEFAULT NULL,
  estado VARCHAR(50) DEFAULT NULL,
  PRIMARY KEY (id_tarea),
  KEY fk_usuario_tarea (id_usuario),
  CONSTRAINT fk_usuario_tarea FOREIGN KEY (id_usuario) REFERENCES usuario (id_usuario)
    ON DELETE CASCADE ON UPDATE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_spanish_ci;

-- Insertar datos de ejemplo
INSERT INTO usuario (nombre, apellido, email, contraseña, telefono, fecha_registro, ultimo_ingreso, activo)
VALUES ('Admin', 'Admins', 'Admin@gmail.com', 'Admin#19', '6562321212', NOW(), NOW(), 1);

INSERT INTO tareas (id_usuario, titulo, descripcion, fecha_creacion, prioridad, clasificacion, estado)
VALUES (1, 'hola', '', NOW(), 'media', 'trabajo', 'pendiente');

-- Restaurar configuraciones
SET FOREIGN_KEY_CHECKS = 1;
