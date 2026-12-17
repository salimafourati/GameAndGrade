# GAME & GRADE - FEATURE SELECTION

import pandas as pd

from sklearn.model_selection import (
    cross_val_score,
    StratifiedKFold
)

from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import Pipeline

from src.data_preprocessing import creer_preprocesseur


def definir_configurations(X):

    configurations = {

        "A - Toutes les variables":
            X.columns.tolist(),

        "B - Variables pertinentes":
            [
                col for col in X.columns
                if col not in [
                    "age",
                    "social_activity"
                ]
            ],

        "C - Redondance réduite":
            [
                col for col in X.columns
                if col not in [
                    "age",
                    "social_activity",
                    "device_usage",
                    "reaction_time_ms",
                    "addiction_score"
                ]
            ]
    }

    return configurations
def comparer_configurations(X_train, y_train):

    configurations = definir_configurations(X_train)

    resultats = []

    cv = StratifiedKFold(
        n_splits=4,
        shuffle=True,
        random_state=42
    )

    for nom, colonnes in configurations.items():

        X_selection = X_train[colonnes]

        pipeline = Pipeline([
            (
                "pretraitement",
                creer_preprocesseur(colonnes)
            ),
            (
                "modele",
                KNeighborsClassifier(
                    n_neighbors=5,
                    metric="euclidean"
                )
            )
        ])

        scores_accuracy = cross_val_score(
            pipeline,
            X_selection,
            y_train,
            cv=cv,
            scoring="accuracy"
        )

        scores_f1 = cross_val_score(
            pipeline,
            X_selection,
            y_train,
            cv=cv,
            scoring="f1_macro"
        )

        resultats.append({
            "Configuration": nom,
            "Nombre de variables": len(colonnes),
            "Accuracy moyenne": scores_accuracy.mean(),
            "F1-score macro": scores_f1.mean(),
            "Ecart-type F1": scores_f1.std()
        })

    tableau = pd.DataFrame(resultats)

    tableau = tableau.sort_values(
        by="F1-score macro",
        ascending=False
    )

    return tableau.reset_index(drop=True)