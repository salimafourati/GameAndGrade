
# GAME & GRADE - OPTIMISATION DES MODELES


import pandas as pd
import time

from sklearn.model_selection import (
    GridSearchCV,
    StratifiedKFold
)

from src.classification import (
    creer_pipelines_classification
)
def definir_grilles_parametres():

    grilles = {

        "KNN": {
            "modele__n_neighbors": list(range(1, 21)),
            "modele__metric": [
                "euclidean",
                "manhattan"
            ]
        },

        "SVM": [
            {
                "modele__kernel": ["linear"],
                "modele__C": [0.1, 1, 10]
            },
            {
                "modele__kernel": ["poly", "rbf"],
                "modele__C": [0.1, 1, 10],
                "modele__gamma": ["scale", "auto"]
            }
        ],

        "MLP": {
            "modele__hidden_layer_sizes": [
                (10,),
                (20,),
                (30,)
            ],
            "modele__activation": [
                "relu",
                "tanh"
            ]
        }
    }

    return grilles
def optimiser_modeles(X_train, y_train):

    pipelines = creer_pipelines_classification(
        X_train.columns.tolist()
    )

    grilles = definir_grilles_parametres()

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

    meilleurs_modeles = {}
    recherches = {}
    resultats = []

    for nom, pipeline in pipelines.items():

        print("\nOptimisation du modele :", nom)

        debut = time.perf_counter()

        grid_search = GridSearchCV(
            estimator=pipeline,
            param_grid=grilles[nom],
            cv=cv,
            scoring=metriques,
            refit="f1",
            n_jobs=-1,
            verbose=1
        )

        grid_search.fit(X_train, y_train)

        duree = time.perf_counter() - debut

        meilleurs_modeles[nom] = (
            grid_search.best_estimator_
        )

        recherches[nom] = grid_search

        indice = grid_search.best_index_
        scores = grid_search.cv_results_

        resultats.append({

            "Modele": nom,

            "Accuracy":
                scores["mean_test_accuracy"][indice],

            "Precision macro":
                scores["mean_test_precision"][indice],

            "Recall macro":
                scores["mean_test_recall"][indice],

            "F1-score macro":
                grid_search.best_score_,

            "Ecart-type F1":
                scores["std_test_f1"][indice],

            "Meilleurs parametres":
                grid_search.best_params_,

            "Temps optimisation (s)":
                duree
        })

        print(
            "Meilleurs parametres :",
            grid_search.best_params_
        )

        print(
            "Meilleur F1-score :",
            round(grid_search.best_score_, 4)
        )

    tableau = pd.DataFrame(resultats)

    tableau = tableau.sort_values(
        by="F1-score macro",
        ascending=False
    ).reset_index(drop=True)

    return meilleurs_modeles, tableau, recherches
def comparer_avant_apres(
        resultats_initiaux,
        resultats_optimises):

    avant = resultats_initiaux[
        ["Modele", "Accuracy", "F1-score macro"]
    ]

    apres = resultats_optimises[
        ["Modele", "Accuracy", "F1-score macro"]
    ]

    comparaison = pd.merge(
        avant,
        apres,
        on="Modele",
        suffixes=(" avant", " apres")
    )

    comparaison["Gain F1 (points)"] = (
        comparaison["F1-score macro apres"] -
        comparaison["F1-score macro avant"]
    ) * 100

    comparaison["Gain Accuracy (points)"] = (
        comparaison["Accuracy apres"] -
        comparaison["Accuracy avant"]
    ) * 100

    return comparaison.sort_values(
        by="F1-score macro apres",
        ascending=False
    ).reset_index(drop=True)