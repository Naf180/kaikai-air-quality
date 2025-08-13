-- Étape 1 : Trouver les capteurs avec PM2.5 > 35 dans plus de 50% du temps
SELECT 
    sensor_id,
    (SUM(CASE WHEN pm25 > 35 THEN 1 ELSE 0 END) * 1.0 / COUNT(*)) AS proportion_alerte,
    'haut_pm25' AS type_probleme
FROM 
    measurements
GROUP BY 
    sensor_id
HAVING 
    proportion_alerte > 0.5

UNION

-- Étape 2 : Trouver les capteurs inactifs (dernière mesure avant 12:00)
SELECT 
    s.sensor_id,
    0 AS proportion_alerte,
    'inactif' AS type_probleme
FROM sensors s
WHERE 
    s.sensor_id NOT IN (SELECT DISTINCT sensor_id FROM measurements WHERE timestamp >= '2024-11-01 12:00:00')

ORDER BY sensor_id;

--

