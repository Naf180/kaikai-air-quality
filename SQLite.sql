CREATE TABLE sensors (
    sensor_id VARCHAR(50) PRIMARY KEY,
    location_name VARCHAR(100) NOT NULL,
    location_type VARCHAR(50),
    latitude DECIMAL(10, 8),
    longitude DECIMAL(11, 8),
    install_date DATE
);

--

CREATE TABLE measurements (
    measurement_id INTEGER PRIMARY KEY AUTOINCREMENT,
    sensor_id VARCHAR(50) NOT NULL,
    timestamp DATETIME NOT NULL,
    pm25 DECIMAL(6, 2),
    temperature DECIMAL(4, 2),
    humidity DECIMAL(5, 2),
    co2 INTEGER,
    FOREIGN KEY (sensor_id) REFERENCES sensors(sensor_id)
        ON DELETE CASCADE
        ON UPDATE CASCADE
);

--

-- Index sur sensor_id dans measurements (recherche par capteur)
CREATE INDEX idx_measurements_sensor_id ON measurements(sensor_id);

-- Index sur timestamp pour les requêtes temporelles (ex: dernières 24h, par jour)
CREATE INDEX idx_measurements_timestamp ON measurements(timestamp);

-- Index combiné sur sensor_id + timestamp (très efficace pour les séries temporelles)
CREATE INDEX idx_measurements_sensor_time ON measurements(sensor_id, timestamp);

-- Index sur pm25 pour les alertes et seuils (ex: PM2.5 > 35)
CREATE INDEX idx_measurements_pm25 ON measurements(pm25);

-- Index sur location_name dans sensors (recherche par lieu)
CREATE INDEX idx_sensors_location_name ON sensors(location_name);

--

INSERT INTO sensors (sensor_id, location_name, location_type, latitude, longitude, install_date) VALUES
('SENS001', 'Dakar - Plateau', 'Urban', 14.6937, -17.4441, '2024-01-15'),
('SENS002', 'Dakar - Almadies', 'Residential', 14.7481, -17.4738, '2024-02-01'),
('SENS003', 'Dakar - Ouakam', 'Outdoor', 14.7256, -17.4710, '2024-01-20'),
('SENS004', 'Thiès - Centre', 'Urban', 14.7869, -16.9254, '2024-03-10'),
('SENS005', 'Saint-Louis - Ville', 'Historic', 16.0076, -16.4829, '2024-02-15');

--

INSERT INTO measurements (sensor_id, timestamp, pm25, temperature, humidity, co2) VALUES
-- SENS001 - Dakar Plateau (zone dense)
('SENS001', '2024-11-01 08:00:00', 42.5, 28.3, 65.2, 412),
('SENS001', '2024-11-01 09:00:00', 38.2, 29.1, 62.8, 408),
('SENS001', '2024-11-01 10:00:00', 35.0, 30.5, 59.4, 395),
('SENS001', '2024-11-01 11:00:00', 39.8, 31.2, 57.1, 420),
('SENS001', '2024-11-01 12:00:00', 45.6, 32.0, 55.3, 435),

-- SENS002 - Almadies (moins dense)
('SENS002', '2024-11-01 08:00:00', 25.4, 27.8, 68.0, 380),
('SENS002', '2024-11-01 09:00:00', 23.1, 28.5, 66.5, 375),
('SENS002', '2024-11-01 10:00:00', 27.3, 29.0, 64.2, 385),
('SENS002', '2024-11-01 11:00:00', 30.7, 30.1, 62.0, 390),
('SENS002', '2024-11-01 12:00:00', 33.2, 30.8, 60.5, 400),

-- SENS003 - Ouakam (près de la mer)
('SENS003', '2024-11-01 08:00:00', 20.1, 26.9, 75.3, 360),
('SENS003', '2024-11-01 09:00:00', 22.8, 27.5, 73.8, 365),
('SENS003', '2024-11-01 10:00:00', 25.6, 28.3, 70.1, 370),
('SENS003', '2024-11-01 11:00:00', 28.4, 29.0, 68.5, 378),
('SENS003', '2024-11-01 12:00:00', 31.2, 29.6, 67.0, 382),

-- SENS004 - Thiès
('SENS004', '2024-11-01 08:00:00', 18.9, 27.2, 60.0, 350),
('SENS004', '2024-11-01 09:00:00', 21.3, 28.0, 58.5, 355),
('SENS004', '2024-11-01 10:00:00', 24.7, 29.3, 56.2, 360),
('SENS004', '2024-11-01 11:00:00', 29.1, 30.5, 54.8, 370),

-- SENS005 - Saint-Louis
('SENS005', '2024-11-01 08:00:00', 15.6, 26.5, 70.0, 340),
('SENS005', '2024-11-01 09:00:00', 17.8, 27.1, 68.5, 345);

--

-- Vérifier les capteurs
SELECT * FROM sensors;

--

-- Vérifier les mesures
SELECT * FROM measurements;

--

-- Compter le nombre de mesures
SELECT COUNT(*) AS total_measurements FROM measurements;
-- Doit retourner : 20

--

-- Sélectionner tous les capteurs installés à Dakar avec leur date d'installation
-- Trier par date d'installation décroissante (du plus récent au plus ancien)

SELECT 
    sensor_id,
    location_name,
    install_date
FROM 
    sensors
WHERE 
    location_name LIKE 'Dakar%'
ORDER BY 
    install_date DESC;