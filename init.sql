-- Crear base de datos si no existe
CREATE DATABASE IF NOT EXISTS catalogodb;
USE catalogodb;

-- Crear tabla de provincias
CREATE TABLE IF NOT EXISTS provincias (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL UNIQUE,
    capital VARCHAR(100) NOT NULL,
    area DECIMAL(10, 2) NOT NULL, -- En kilómetros cuadrados (km²)
    poblacion INT NOT NULL        -- Población estimada
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- Insertar datos de provincias de Ecuador
INSERT INTO provincias (nombre, capital, area, poblacion) VALUES
('Pichincha', 'Quito', 9699.00, 3228233)
ON DUPLICATE KEY UPDATE capital=VALUES(capital), area=VALUES(area), poblacion=VALUES(poblacion);

INSERT INTO provincias (nombre, capital, area, poblacion) VALUES
('Guayas', 'Guayaquil', 15430.00, 4391900)
ON DUPLICATE KEY UPDATE capital=VALUES(capital), area=VALUES(area), poblacion=VALUES(poblacion);

INSERT INTO provincias (nombre, capital, area, poblacion) VALUES
('Azuay', 'Cuenca', 8310.00, 889000)
ON DUPLICATE KEY UPDATE capital=VALUES(capital), area=VALUES(area), poblacion=VALUES(poblacion);

INSERT INTO provincias (nombre, capital, area, poblacion) VALUES
('Manabí', 'Portoviejo', 18940.00, 1562000)
ON DUPLICATE KEY UPDATE capital=VALUES(capital), area=VALUES(area), poblacion=VALUES(poblacion);

INSERT INTO provincias (nombre, capital, area, poblacion) VALUES
('Loja', 'Loja', 11100.00, 521000)
ON DUPLICATE KEY UPDATE capital=VALUES(capital), area=VALUES(area), poblacion=VALUES(poblacion);

INSERT INTO provincias (nombre, capital, area, poblacion) VALUES
('Tungurahua', 'Ambato', 3386.00, 590000)
ON DUPLICATE KEY UPDATE capital=VALUES(capital), area=VALUES(area), poblacion=VALUES(poblacion);

INSERT INTO provincias (nombre, capital, area, poblacion) VALUES
('Imbabura', 'Ibarra', 4611.00, 476000)
ON DUPLICATE KEY UPDATE capital=VALUES(capital), area=VALUES(area), poblacion=VALUES(poblacion);

INSERT INTO provincias (nombre, capital, area, poblacion) VALUES
('Chimborazo', 'Riobamba', 6470.00, 524000)
ON DUPLICATE KEY UPDATE capital=VALUES(capital), area=VALUES(area), poblacion=VALUES(poblacion);

INSERT INTO provincias (nombre, capital, area, poblacion) VALUES
('El Oro', 'Machala', 5767.00, 715000)
ON DUPLICATE KEY UPDATE capital=VALUES(capital), area=VALUES(area), poblacion=VALUES(poblacion);

INSERT INTO provincias (nombre, capital, area, poblacion) VALUES
('Esmeraldas', 'Esmeraldas', 16139.00, 643000)
ON DUPLICATE KEY UPDATE capital=VALUES(capital), area=VALUES(area), poblacion=VALUES(poblacion);

INSERT INTO provincias (nombre, capital, area, poblacion) VALUES
('Santo Domingo de los Tsáchilas', 'Santo Domingo', 3487.00, 458000)
ON DUPLICATE KEY UPDATE capital=VALUES(capital), area=VALUES(area), poblacion=VALUES(poblacion);

INSERT INTO provincias (nombre, capital, area, poblacion) VALUES
('Santa Elena', 'Santa Elena', 3696.00, 400000)
ON DUPLICATE KEY UPDATE capital=VALUES(capital), area=VALUES(area), poblacion=VALUES(poblacion);
