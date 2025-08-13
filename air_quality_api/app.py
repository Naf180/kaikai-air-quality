from flask import Flask, jsonify, abort
from flasgger import Swagger, swag_from
import pandas as pd
import os

# --- Initialisation de l'application ---
app = Flask(__name__)

# --- Configuration de Swagger ---
app.config['SWAGGER'] = {
    'title': 'API Qualité de l’Air - Kaikai',
    'uiversion': 3
}

swagger_template = {
    "info": {
        "title": "API Qualité de l’Air",
        "description": "API REST pour consulter la qualité de l'air par localisation",
        "version": "1.0.0"
    },
    "host": "localhost:5000",
    "basePath": "/",
    "schemes": ["http"]
}

swagger = Swagger(app, template=swagger_template)

# --- Chargement des données ---
# Remplace par le bon chemin si nécessaire
CSV_PATH = os.path.join("data", "capteur_temp.csv")

if not os.path.exists(CSV_PATH):
    raise FileNotFoundError(f"Le fichier {CSV_PATH} est manquant.")

df = pd.read_csv(CSV_PATH)

# Convertir les colonnes de date
df['Local Date/Time'] = pd.to_datetime(df['Local Date/Time'], errors='coerce')

# Renommer pour simplifier
df.rename(columns={
    'Location Name': 'location_name',
    'Local Date/Time': 'timestamp',
    'PM2.5 (μg/m³) raw': 'pm25',
    'Temperature (°C) raw': 'temperature',
    'Humidity (%) raw': 'humidity'
}, inplace=True)

# Garder les colonnes utiles
df = df[['location_name', 'timestamp', 'pm25', 'temperature', 'humidity']].dropna()


# --- Fonction utilitaire : déterminer la qualité de l'air ---
def get_air_quality_level(pm25):
    if pd.isna(pm25):
        return "Inconnu"
    elif pm25 <= 10:
        return "Excellent"
    elif pm25 <= 25:
        return "Bon"
    elif pm25 <= 35:
        return "Moyen"
    elif pm25 <= 50:
        return "Mauvais"
    else:
        return "Très mauvais"


# --- Route API ---
@app.route('/api/air-quality/<path:location>', methods=['GET'])
@swag_from({
    'parameters': [
        {
            'name': 'location',
            'in': 'path',
            'type': 'string',
            'required': True,
            'description': 'Nom de la localisation (ex: Dakar - Plateau)',
            'example': 'Dakar - Plateau'
        }
    ],
    'responses': {
        '200': {
            'description': 'Dernière mesure trouvée',
            'examples': {
                'application/json': {
                    "location": "Dakar - Plateau",
                    "last_measurement": {
                        "timestamp": "2024-11-01T12:00:00",
                        "pm25": 45.6,
                        "temperature": 32.0,
                        "humidity": 55.3
                    },
                    "air_quality_level": "Très mauvais"
                }
            }
        },
        '404': {
            'description': 'Localisation non trouvée'
        }
    }
})
def get_air_quality(location):
    """
    Obtenir la dernière mesure de qualité de l'air pour une localisation
    """
    # Filtrer par localisation (insensible à la casse)
    location_data = df[df['location_name'].str.lower() == location.lower()]

    if location_data.empty:
        abort(404, description=f"Localisation '{location}' non trouvée.")

    # Trier par timestamp décroissant et prendre la plus récente
    latest = location_data.sort_values('timestamp', ascending=False).iloc[0]

    result = {
        "location": latest['location_name'],
        "last_measurement": {
            "timestamp": latest['timestamp'].strftime('%Y-%m-%d %H:%M:%S'),
            "pm25": round(float(latest['pm25']), 2),
            "temperature": round(float(latest['temperature']), 2),
            "humidity": round(float(latest['humidity']), 2)
        },
        "air_quality_level": get_air_quality_level(latest['pm25'])
    }

    return jsonify(result)


# --- Page d'accueil ---
@app.route('/')
def home():
    return """
    <h1>🌍 API Qualité de l’Air - Kaikai</h1>
    <p>Utilisez <a href="/apidocs/">/apidocs/</a> pour voir la documentation Swagger.</p>
    <p>Exemple : <code>/api/air-quality/Dakar - Plateau</code></p>
    """


# --- Démarrer l'application ---
if __name__ == '__main__':
    print("🌍 Démarrage de l'API Qualité de l'Air...")
    print("👉 Documentation Swagger : http://localhost:5000/apidocs/")
    app.run(debug=True, host='0.0.0.0', port=5000)