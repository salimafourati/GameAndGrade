# GAME & GRADE - SAUVEGARDE DES MODELES

from pathlib import Path
import joblib


MODELS_DIR = (
    Path(__file__).resolve().parent.parent
    / "models"
)

MODELS_DIR.mkdir(
    parents=True,
    exist_ok=True
)


def sauvegarder_modeles(modeles):

    for nom, modele in modeles.items():

        chemin = MODELS_DIR / (
            nom.lower() + "_optimise.joblib"
        )

        joblib.dump(modele, chemin)

        print("Modele sauvegarde :", chemin)


def sauvegarder_meilleur_modele(
        modele, nom, variables):

    informations = {
        "nom": nom,
        "pipeline": modele,
        "variables": list(variables)
    }

    chemin = MODELS_DIR / (
        "meilleur_classificateur.joblib"
    )

    joblib.dump(informations, chemin)

    print("Meilleur modele sauvegarde :", chemin)


def charger_meilleur_modele():

    chemin = MODELS_DIR / (
        "meilleur_classificateur.joblib"
    )

    return joblib.load(chemin)
def sauvegarder_regression(modele, variables):

    informations = {

        "nom": "Regression lineaire",

        "pipeline": modele,

        "variables": list(variables)
    }

    chemin = MODELS_DIR / (
        "regression_lineaire.joblib"
    )

    joblib.dump(informations, chemin)

    print("Modele sauvegarde :", chemin)


def charger_regression():

    chemin = MODELS_DIR / (
        "regression_lineaire.joblib"
    )

    return joblib.load(chemin)
from sklearn.pipeline import Pipeline


def sauvegarder_clustering(
        modele, scaler, variables):

    pipeline = Pipeline([
        ("standardisation", scaler),
        ("modele", modele)
    ])

    informations = {
        "nom": "KMeans",
        "pipeline": pipeline,
        "variables": list(variables)
    }

    chemin = MODELS_DIR / "clustering_kmeans.joblib"

    joblib.dump(informations, chemin)

    print("Modele sauvegarde :", chemin)


def charger_clustering():

    chemin = MODELS_DIR / "clustering_kmeans.joblib"

    return joblib.load(chemin)