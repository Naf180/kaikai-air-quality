import pandas as pd
import numpy as np
import os
from datetime import datetime

def process_sensor_data(filepath):
    """
    Fonction qui automatise le traitement des données de capteurs.
    
    Paramètre :
        filepath (str) : chemin vers le fichier CSV
    
    Retourne :
        dict : dictionnaire contenant les données nettoyées et métriques clés
    """
    
    print(f"🔄 Démarrage du traitement du fichier : {filepath}")
    
    # --- 1. Chargement du fichier avec gestion d'encodage ---
    encodings = ['utf-8', 'latin1', 'iso-8859-1', 'cp1252']
    df = None
    for enc in encodings:
        try:
            df = pd.read_csv(filepath, encoding=enc)
            print(f"✅ Chargé avec succès en utilisant l'encodage : {enc}")
            break
        except FileNotFoundError:
            print(f"❌ Fichier non trouvé : {filepath}")
            return {"error": "Fichier non trouvé"}
        except UnicodeDecodeError:
            continue
        except Exception as e:
            print(f"❌ Erreur inattendue : {e}")
            return {"error": str(e)}
    
    if df is None:
        print("❌ Impossible de charger le fichier avec les encodages supportés.")
        return {"error": "Échec du chargement (problème d'encodage)"}

    # --- 2. Nettoyage des données (comme dans A1.2) ---
    # Convertir les dates
    df['Local Date/Time'] = pd.to_datetime(df['Local Date/Time'], errors='coerce')
    df['UTC Date/Time'] = pd.to_datetime(df['UTC Date/Time'], errors='coerce')
    
    # Extraire l'heure
    df['Hour'] = df['Local Date/Time'].dt.hour
    
    # Colonnes critiques
    cols_to_fill = ['PM2.5 (μg/m³) raw', 'Temperature (°C) raw', 'Humidity (%) raw']
    
    # Remplacer les outliers (PM2.5 > 500) par NaN
    df.loc[df['PM2.5 (μg/m³) raw'] > 500, 'PM2.5 (μg/m³) raw'] = np.nan
    
    # Remplir les NaN par la médiane par capteur, puis globale
    for col in cols_to_fill:
        median_by_sensor = df.groupby('Sensor ID')[col].transform('median')
        df[col] = df[col].fillna(median_by_sensor)
        # Remplissage global si reste des NaN
        df[col] = df[col].fillna(df[col].median())
    
    print("✅ Nettoyage terminé : valeurs manquantes et outliers traités")

    # --- 3. Calcul des métriques clés ---
    metrics = {}
    
    # PM2.5 moyen global
    metrics['pm25_mean'] = df['PM2.5 (μg/m³) raw'].mean()
    
    # Température moyenne
    metrics['temp_mean'] = df['Temperature (°C) raw'].mean()
    
    # Humidité moyenne
    metrics['humidity_mean'] = df['Humidity (%) raw'].mean()
    
    # Nombre de dépassements du seuil OMS (PM2.5 > 35)
    metrics['high_pollution_count'] = len(df[df['PM2.5 (μg/m³) raw'] > 35])
    
    # Heure moyenne de pic de pollution
    peak_hour = df.loc[df['PM2.5 (μg/m³) raw'] > 35, 'Hour'].mode()
    metrics['peak_pollution_hour'] = peak_hour.iloc[0] if len(peak_hour) > 0 else None
    
    # Localisation la plus polluée
    pollution_by_loc = df.groupby('Location Name')['PM2.5 (μg/m³) raw'].mean().sort_values(ascending=False)
    if len(pollution_by_loc) > 0:
        metrics['most_polluted_location'] = pollution_by_loc.index[0]
        metrics['most_polluted_pm25'] = pollution_by_loc.iloc[0]
    else:
        metrics['most_polluted_location'] = "Inconnu"
        metrics['most_polluted_pm25'] = np.nan
    
    # Nombre total de capteurs uniques
    metrics['unique_sensors'] = df['Sensor ID'].nunique()
    
    # Date de la période analysée
    if 'Local Date/Time' in df.columns and not df['Local Date/Time'].isnull().all():
        metrics['start_date'] = df['Local Date/Time'].min().strftime('%Y-%m-%d')
        metrics['end_date'] = df['Local Date/Time'].max().strftime('%Y-%m-%d')
    else:
        metrics['start_date'] = metrics['end_date'] = "Inconnu"
    
    # Date de traitement
    metrics['processing_date'] = datetime.now().strftime('%Y-%m-%d %H:%M:%S')

    print("✅ Métriques clés calculées")

    # --- 4. Retourner les résultats ---
    return {
        "cleaned_data": df,  # DataFrame nettoyé
        "metrics": metrics,  # Dictionnaire de métriques
        "status": "success"
    }