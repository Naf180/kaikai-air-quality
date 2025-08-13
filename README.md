# 🌍 Projet Kaikai : Analyse de données & DevOps

Ce projet analyse les données de capteurs IoT de qualité de l'air à Dakar, avec une approche complète : Python, SQL, DevOps, API.

---

## 🧪 1. Exécuter l'analyse (Google Colab)

1. Ouvrir le notebook
2. Exécuter les cellules dans l'ordre :
   - Monter Google Drive
   - Charger le CSV
   - Nettoyer et analyser les données
   - Générer les insights

> ✅ Aucune installation requise.

---

## 🐳 2. Exécuter avec Docker

### Prérequis :
- Docker et Docker Compose installés

### Étapes :

# 1. Cloner le dépôt
git clone https://github.com/Naf180/kaikai-air-quality.git
cd kaikai-air-quality

# 2. Placer le fichier CSV
mkdir data
# → Mettre capteur_temp.csv dans le dossier data/

# 3. Construire et lancer
docker-compose up --build