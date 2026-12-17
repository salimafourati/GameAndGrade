# GAME & GRADE - CLASSIFICATION


import pandas as pd
import time

from sklearn.neighbors import KNeighborsClassifier
from sklearn.svm import SVC
from sklearn.neural_network import MLPClassifier

from sklearn.pipeline import Pipeline

from sklearn.model_selection import (
    cross_validate,
    StratifiedKFold
)

from src.data_preprocessing import creer_preprocesseur
def creer_modeles_classification():

    modeles = {

        "KNN": KNeighborsClassifier(
            n_neighbors=5,
            metric="euclidean"
        ),

        "SVM": SVC(
            kernel="rbf",
            C=1.0,
            gamma="scale"
        ),

        "MLP": MLPClassifier(
            hidden_layer_sizes=(20,),
            activation="relu",
            solver="adam",
            max_iter=1000,
            random_state=42
        )
    }

    return modeles
def creer_pipelines_classification(colonnes):

    modeles = creer_modeles_classification()

    pipelines = {}

    for nom, modele in modeles.items():

        pipeline = Pipeline([
            (
                "pretraitement",
                creer_preprocesseur(colonnes)
            ),
            (
                "modele",
                modele
            )
        ])

        pipelines[nom] = pipeline

    return pipelines
def evaluer_modeles_initiaux(X_train, y_train):

    pipelines = creer_pipelines_classification(
        X_train.columns.tolist()
    )

    cv = StratifiedKFold(
        n_splits=4,
        shuffle=True,
        random_state=42
    )

    metriques = {
        "accuracy": "accuracy",
        "precision": "precision_macro",
        "recall": "recall_macro",
        "f1": "f1_macro"
    }

    resultats = []

    for nom, pipeline in pipelines.items():

        print("Evaluation du modele :", nom)

        debut = time.perf_counter()

        scores = cross_validate(
            pipeline,
            X_train,
            y_train,
            cv=cv,
            scoring=metriques,
            n_jobs=-1
        )

        duree = time.perf_counter() - debut

        resultats.append({
            "Modele": nom,

            "Accuracy":
                scores["test_accuracy"].mean(),

            "Precision macro":
                scores["test_precision"].mean(),

            "Recall macro":
                scores["test_recall"].mean(),

            "F1-score macro":
                scores["test_f1"].mean(),

            "Ecart-type F1":
                scores["test_f1"].std(),

            "Temps CV (s)": duree
        })

    tableau = pd.DataFrame(resultats)

    tableau = tableau.sort_values(
        by="F1-score macro",
        ascending=False
    )

    return tableau.reset_index(drop=True)
def entrainer_modeles_initiaux(X_train, y_train):

    pipelines = creer_pipelines_classification(
        X_train.columns.tolist()
    )

    modeles_entraines = {}

    for nom, pipeline in pipelines.items():

        print("Entrainement :", nom)

        pipeline.fit(X_train, y_train)

        modeles_entraines[nom] = pipeline

    return modeles_entraines
