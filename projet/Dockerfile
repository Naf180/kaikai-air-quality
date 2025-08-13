# Utilise une image légère de Python 3.10
FROM python:3.10-slim

# Définir un répertoire de travail dans le conteneur
WORKDIR /app

# Copier le fichier de dépendances (requirements.txt) dans le conteneur
COPY requirements.txt .

# Installer les dépendances Python
# Utilisation de --no-cache-dir pour réduire la taille de l'image
RUN pip install --no-cache-dir -r requirements.txt

# Copier le script Python d'analyse dans le conteneur
COPY process_sensor_data.py .

# (Optionnel) Si tu veux copier aussi les données d'exemple pour tests
# COPY data/capteur_temp.csv ./data/

# Commande par défaut à exécuter quand le conteneur démarre
# Ici : exécuter le script Python
CMD ["python", "process_sensor_data.py"]
