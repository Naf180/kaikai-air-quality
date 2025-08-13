import pytest
from process_sensor_data import process_sensor_data

def test_process_sensor_data_function_exists():
    """Vérifie que la fonction principale est définie"""
    assert callable(process_sensor_data)

def test_missing_file():
    """Teste le comportement avec un fichier inexistant"""
    result = process_sensor_data("data/missing.csv")
    assert result["error"] == "Fichier non trouvé"