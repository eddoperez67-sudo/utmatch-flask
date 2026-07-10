CREATE DATABASE IF NOT EXISTS utmatch
    CHARACTER SET utf8mb4
    COLLATE utf8mb4_unicode_ci;

USE utmatch;

CREATE TABLE IF NOT EXISTS usuarios (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(120) NOT NULL,
    email VARCHAR(160) NOT NULL UNIQUE,
    fecha_nacimiento DATE NOT NULL,
    genero VARCHAR(40) NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    creado_en TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS perfiles (
    id INT AUTO_INCREMENT PRIMARY KEY,
    usuario_id INT NOT NULL,
    carrera VARCHAR(120),
    biografia TEXT,
    intereses TEXT,
    foto VARCHAR(255),
    actualizado_en TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    CONSTRAINT fk_perfiles_usuarios
        FOREIGN KEY (usuario_id) REFERENCES usuarios(id)
        ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS matches (
    id INT AUTO_INCREMENT PRIMARY KEY,
    usuario_a_id INT NOT NULL,
    usuario_b_id INT NOT NULL,
    estado ENUM('pendiente', 'match', 'rechazado') DEFAULT 'pendiente',
    creado_en TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_matches_usuario_a
        FOREIGN KEY (usuario_a_id) REFERENCES usuarios(id)
        ON DELETE CASCADE,
    CONSTRAINT fk_matches_usuario_b
        FOREIGN KEY (usuario_b_id) REFERENCES usuarios(id)
        ON DELETE CASCADE
);
