# GAME & GRADE - CHARGEMENT DES DONNEES

from pathlib import Path
import pandas as pd

# Chemin vers le dossier principal du projet
BASE_DIR = Path(__file__).resolve().parent.parent

# Chemin vers le dataset
DATA_PATH = BASE_DIR / "data" / "Gaming_Academic_Performance_updated.csv"


def charger_donnees():
    """
    Charge le dataset Gaming vs Academic Performance.

    Returns:
        pd.DataFrame : données des étudiants.
    """
    df = pd.read_csv(DATA_PATH)
    return df