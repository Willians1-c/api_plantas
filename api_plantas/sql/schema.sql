-- Esquema MySQL correspondiente al diagrama de la base de datos.
CREATE DATABASE IF NOT EXISTS pochota
  CHARACTER SET utf8mb4
  COLLATE utf8mb4_unicode_ci;

USE pochota;

CREATE TABLE IF NOT EXISTS `Login` (
    id INT AUTO_INCREMENT PRIMARY KEY,
    `Correo` VARCHAR(150) NOT NULL UNIQUE,
    `Nombre` VARCHAR(60) NOT NULL,
    `Contraseña` VARCHAR(250) NOT NULL,
    rol VARCHAR(20) NOT NULL DEFAULT 'usuario',
    fecha_registro DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE IF NOT EXISTS `Usuario` (
    id INT AUTO_INCREMENT PRIMARY KEY,
    login_id INT NOT NULL UNIQUE,
    nombre_usuario VARCHAR(60) NOT NULL UNIQUE,
    foto_perfil VARCHAR(500) NULL,
    biografia VARCHAR(250) NULL,
    token_fcm TEXT NULL,
    CONSTRAINT fk_usuario_login FOREIGN KEY (login_id)
        REFERENCES `Login`(id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE IF NOT EXISTS `Enciclopedia` (
    id INT AUTO_INCREMENT PRIMARY KEY,
    `Nombre_comun` VARCHAR(45) NOT NULL,
    `Nombre_cientifico` VARCHAR(150) NOT NULL UNIQUE,
    imagen VARCHAR(500) NULL,
    habitat VARCHAR(45) NULL,
    `Descripcion` TEXT NOT NULL,
    `Recomendaciones` TEXT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE IF NOT EXISTS `Categoria` (
    id INT AUTO_INCREMENT PRIMARY KEY,
    `Nombre` VARCHAR(45) NOT NULL UNIQUE,
    `Descripcion` TEXT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE IF NOT EXISTS `EnciclopediaCategoria` (
    planta_id INT NOT NULL,
    categoria_id INT NOT NULL,
    PRIMARY KEY (planta_id, categoria_id),
    CONSTRAINT fk_ec_planta FOREIGN KEY (planta_id)
        REFERENCES `Enciclopedia`(id) ON DELETE CASCADE,
    CONSTRAINT fk_ec_categoria FOREIGN KEY (categoria_id)
        REFERENCES `Categoria`(id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE IF NOT EXISTS `Favoritos` (
    usuario_id INT NOT NULL,
    planta_id INT NOT NULL,
    PRIMARY KEY (usuario_id, planta_id),
    CONSTRAINT fk_fav_usuario FOREIGN KEY (usuario_id)
        REFERENCES `Usuario`(id) ON DELETE CASCADE,
    CONSTRAINT fk_fav_planta FOREIGN KEY (planta_id)
        REFERENCES `Enciclopedia`(id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE IF NOT EXISTS `Publicacion` (
    id INT AUTO_INCREMENT PRIMARY KEY,
    `Usuario_id` INT NOT NULL,
    `Contenido` TEXT NOT NULL,
    `Foto_publicacion` VARCHAR(3000) NULL,
    `Fecha_publicacion` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_publicacion_usuario FOREIGN KEY (`Usuario_id`)
        REFERENCES `Usuario`(id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE IF NOT EXISTS `Comentarios` (
    id INT AUTO_INCREMENT PRIMARY KEY,
    `Comentario` VARCHAR(500) NOT NULL,
    id_publicacion INT NOT NULL,
    id_usuario INT NOT NULL,
    fecha_comentario DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_comentario_publicacion FOREIGN KEY (id_publicacion)
        REFERENCES `Publicacion`(id) ON DELETE CASCADE,
    CONSTRAINT fk_comentario_usuario FOREIGN KEY (id_usuario)
        REFERENCES `Usuario`(id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE IF NOT EXISTS `Notificaciones` (
    id INT AUTO_INCREMENT PRIMARY KEY,
    usuario_id INT NOT NULL,
    comentario_id INT NOT NULL,
    leida BOOLEAN NOT NULL DEFAULT FALSE,
    fecha_notificacion DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_notificacion_usuario FOREIGN KEY (usuario_id)
        REFERENCES `Usuario`(id) ON DELETE CASCADE,
    CONSTRAINT fk_notificacion_comentario FOREIGN KEY (comentario_id)
        REFERENCES `Comentarios`(id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE IF NOT EXISTS `Bitacora` (
    id INT AUTO_INCREMENT PRIMARY KEY,
    usuario_id INT NOT NULL,
    planta_id INT NOT NULL,
    anotacion TEXT NOT NULL,
    fecha_registro DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_bitacora_usuario FOREIGN KEY (usuario_id)
        REFERENCES `Usuario`(id) ON DELETE CASCADE,
    CONSTRAINT fk_bitacora_planta FOREIGN KEY (planta_id)
        REFERENCES `Enciclopedia`(id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
